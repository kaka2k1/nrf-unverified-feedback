"""DPO v3 (fixes reviewer F3 of T_NRF_Q1_REVIEW): pairs for EVERY kept item, not only seed-policy disagreements.

chosen = method label; rejected = highest-scoring seed-policy candidate different from the chosen label (hard
negative).  Loss = weighted DPO + alpha * weighted NLL(chosen) (RPO-style anchor), lr 5e-5.  Also records seed_only.
"""
import argparse
from contextlib import nullcontext
import json
from pathlib import Path
import time

import numpy as np
import torch

from breakeven_cpu import featurize, fit, proba4, stack
from kaggle_qlora import Encoder, add_lora, collate, evaluate, load_model, score_candidates, seq_logprob, train_lora
from nrf import make_benchmark, method_weights, observable_view
from nrf.baselines import small_loss_select

METHODS = ("verified_only", "naive", "source_prior", "ctx_eb", "small_loss", "ctx_eb_smallloss")


def get_pairs(obs, prediction, labels, weights):
    verified = obs.verified.to_numpy(bool)
    weights = np.where(verified, 1.0, weights)
    return weights, np.flatnonzero(weights > 0)


def rejected_for(p_seed, chosen):
    p = p_seed.copy()
    p[chosen] = -1
    return int(p.argmax())


def pair_logratio(model, tokenizer, pairs, device):
    prompts, chosen, rejected = zip(*pairs)
    seqs = list(zip(prompts, chosen)) + list(zip(prompts, rejected))
    ids, att, lab = collate(seqs, tokenizer.pad_token_id, device)
    amp = torch.autocast("cuda", dtype=torch.float16) if device.type == "cuda" else nullcontext()
    with amp:
        lp, _ = seq_logprob(model, ids, att, lab)
    good, bad = lp.chunk(2)
    n_tok = (lab[: len(prompts)] != -100).sum(1).clamp(min=1)
    return good - bad, good / n_tok


def train_dpo(model, tok, pairs, ref, weights, args, device):
    if not pairs:
        return []
    model.train()
    params = [p for p in model.parameters() if p.requires_grad]
    opt = torch.optim.AdamW(params, lr=args.lr, weight_decay=0.0)
    scaler = torch.amp.GradScaler("cuda", enabled=device.type == "cuda")
    ref = ref.to(device)
    weights = torch.as_tensor(weights / weights.mean(), device=device, dtype=torch.float32)
    rng = np.random.default_rng(args.seed)
    torch.manual_seed(args.seed)
    losses = []
    for _ in range(args.steps):
        idx = rng.choice(len(pairs), size=min(args.batch, len(pairs)), replace=False)
        opt.zero_grad(set_to_none=True)
        ratio, lp_good = pair_logratio(model, tok, [pairs[i] for i in idx], device)
        loss = -(weights[idx] * (torch.nn.functional.logsigmoid(args.beta * (ratio - ref[idx]))
                                 + args.alpha * lp_good)).mean()
        if not torch.isfinite(loss):
            raise FloatingPointError("Non-finite DPO loss")
        scaler.scale(loss).backward()
        scaler.unscale_(opt)
        torch.nn.utils.clip_grad_norm_(params, 1.0)
        scaler.step(opt)
        scaler.update()
        losses.append(float(loss.detach()))
    return losses


def run(args):
    from peft import get_peft_model, get_peft_model_state_dict, set_peft_model_state_dict
    from transformers import AutoTokenizer, Qwen3Config, Qwen3ForCausalLM

    device = torch.device("cpu" if args.smoke else "cuda:0")
    if args.smoke:
        torch.set_num_threads(1)
    else:
        torch.cuda.reset_peak_memory_stats()
    torch.manual_seed(args.seed)
    tok = AutoTokenizer.from_pretrained(args.model, local_files_only=True)
    if tok.pad_token_id is None:
        tok.pad_token = tok.eos_token
    encoder = Encoder(tok)
    if args.smoke:
        cfg = Qwen3Config(vocab_size=len(tok), hidden_size=16, intermediate_size=32, num_hidden_layers=1,
                          num_attention_heads=2, num_key_value_heads=1, head_dim=8, tie_word_embeddings=True)
        model = add_lora(Qwen3ForCausalLM(cfg), get_peft_model, args)
        args.seed_steps, args.steps = 1, 2
        sizes = dict(n_seed=24, n_adapt=24, n_test_seen=8, n_test_held=8)
    else:
        model, constructor = load_model(args, device)
        model = add_lora(model, constructor, args)
        sizes = {}
    model.config.use_cache = False
    bench = make_benchmark(1000 + args.seed, noise=.4, noise_type="context", verify_rate=args.rho, **sizes)
    seed, adapt, test = (bench[k] for k in ("seed", "adapt", "test"))
    seed_items = [(encoder.prompt_ids(d, t), encoder.completion_ids(d, y), 1.)
                  for d, t, y in zip(seed.domain, seed.text, seed.y_true)]
    train_lora(model, encoder, seed_items, args, device, args.seed_steps, args.seed)
    p_seed = score_candidates(model, encoder, adapt, device, bs=args.eval_bs)
    prediction = p_seed.argmax(axis=1)
    observed = observable_view(adapt)
    Xs, Xa, _ = featurize("tfidf", seed, adapt, test.iloc[:1])
    ys = seed.y_true.to_numpy()

    def fit_score(tr, ytr, wtr, ev, yev):
        clf = fit("tfidf", stack(Xs, Xa[tr]), np.r_[ys, ytr], np.r_[np.ones(len(ys)), wtr])
        return proba4(clf, Xa[ev])[np.arange(len(ev)), yev]

    verified = observed.verified.to_numpy(bool)
    feedback = observed.y_fb.to_numpy()
    corrected = np.where(verified, observed.y_ver, feedback)
    # Preserve the naive arm's raw label and cache the verifier-corrected alternative as well.
    edits = [(i, int(c)) for i in range(len(adapt)) for c in range(p_seed.shape[1])]
    pairs = {
        (i, chosen): (encoder.prompt_ids(adapt.domain[i], adapt.text[i]),
                      encoder.completion_ids(adapt.domain[i], chosen),
                      encoder.completion_ids(adapt.domain[i], rejected_for(p_seed[i], chosen)))
        for i, chosen in edits
    }
    # reference log-ratios are only needed for pairs some method can use: feedback / verifier / seed labels
    usable = {(i, int(c)) for i in range(len(adapt)) for c in {feedback[i], corrected[i], prediction[i]}}
    edits = [e for e in edits if e in usable]
    reference = {}
    model.eval()
    with torch.no_grad():
        for start in range(0, len(edits), args.eval_bs):
            idx = edits[start:start + args.eval_bs]
            ref = pair_logratio(model, tok, [pairs[i] for i in idx], device)[0].cpu()
            reference.update(zip(idx, ref.tolist()))
    seed_adapter = {k: v.detach().cpu().clone() for k, v in get_peft_model_state_dict(model).items()}
    args.out.mkdir(parents=True, exist_ok=True)
    tmp = args.out / "results.jsonl.tmp"
    with tmp.open("w") as out:
        seed_row = dict(seed=args.seed, method="seed_only", rho=args.rho, noise_type="context", model=args.model,
                        pair_label_protocol="all_items_hardneg_rpo_v3", **evaluate(model, encoder, test, device, args))
        out.write(json.dumps(seed_row) + "\n")
        for method in METHODS:
            set_peft_model_state_dict(model, seed_adapter)
            start = time.monotonic()
            if method == "small_loss":
                y, w, _ = small_loss_select(observed, fit_score, rng_seed=args.seed)
            else:
                y, w, _ = method_weights(method, observed, p_seed, fit_score=fit_score, rng_seed=args.seed)
            w, keep = get_pairs(observed, prediction, y, w)
            accepted = [(i, int(y[i])) for i in keep if (i, int(y[i])) in reference]
            losses = train_dpo(model, tok, [pairs[key] for key in accepted],
                               torch.tensor([reference[key] for key in accepted]), w[keep], args, device)
            result = dict(seed=args.seed, method=method, rho=args.rho, noise_type="context", model=args.model,
                          smoke=args.smoke, pair_label_protocol="all_items_hardneg_rpo_v3",
                          gpu=torch.cuda.get_device_name(device) if device.type == "cuda" else None,
                          n_pairs=len(keep), n_verified_pairs=int(verified[keep].sum()),
                          verified_weight=float(w[keep][verified[keep]].sum()), sum_weights=float(w[keep].sum()),
                          beta=args.beta, losses=losses, sec=time.monotonic() - start,
                          peak_vram_gb=torch.cuda.max_memory_allocated() / 2**30 if device.type == "cuda" else None,
                          **evaluate(model, encoder, test, device, args))
            if args.smoke and len(keep):
                updated = get_peft_model_state_dict(model)
                assert any(not torch.equal(v.cpu(), seed_adapter[k]) for k, v in updated.items())
            print(json.dumps(result), flush=True)
            out.write(json.dumps(result) + "\n")
    tmp.replace(args.out / "results.jsonl")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model", default="Qwen/Qwen3-0.6B")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--rho", type=float, choices=[.05, .25], default=.25)
    p.add_argument("--steps", type=int, default=150)
    p.add_argument("--seed-steps", type=int, default=60)
    p.add_argument("--beta", type=float, default=.1)
    p.add_argument("--batch", type=int, default=2)
    p.add_argument("--eval-bs", type=int, default=4)
    p.add_argument("--rank", type=int, default=8)
    p.add_argument("--lr", type=float, default=5e-5)
    p.add_argument("--alpha", type=float, default=1.0)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--smoke", action="store_true")
    p.set_defaults(targets=["q_proj", "v_proj"], grad_ckpt=True, no_4bit=False, n_gen=0)
    run(p.parse_args())


if __name__ == "__main__":
    main()
