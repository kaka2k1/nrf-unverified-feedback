"""VMS for QLoRA SFT (WP3a protocol): K-fold CV on the clean pool (seed + verified) only.

The final full-data model of every candidate already exists in WP3a (same seed -> same benchmark split, same
training recipe), so this script only computes the CV selection statistics; scripts/vms_sft_analyze.py maps the
pick to the archived test accuracy in results/v2_wp3a/coverage.csv.  Training recipe = WP3a low-budget protocol
(batch 2, grad checkpointing, 150 steps, seed model 60 steps, r=8, lr 2e-4, fp16).

python vms_sft.py --model Qwen/Qwen3-0.6B --noise-type context --verify-rate .02 --seeds 0 1 --out results/vms_sft/...
"""
import argparse
import json
import os
import time

import numpy as np
import torch

import kaggle_qlora as kq
from nrf import make_benchmark, method_weights, observable_view

CANDS = ["verified_only", "source_prior", "ctx_eb", "ca_eb"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="Qwen/Qwen3-0.6B")
    ap.add_argument("--noise-type", default="context")
    ap.add_argument("--verify-rate", type=float, default=0.02)
    ap.add_argument("--seeds", type=int, nargs="+", default=[0])
    ap.add_argument("--kfold", type=int, default=3)
    ap.add_argument("--out", required=True)
    cli = ap.parse_args()
    args = argparse.Namespace(model=cli.model, max_steps=150, seed_steps=60, lr=2e-4, rank=8,
                              targets=["q_proj", "v_proj"], no_4bit=False, tau=.5, gamma=2.0, eval_bs=4,
                              batch=2 if cli.verify_rate <= .05 else 8, grad_ckpt=cli.verify_rate <= .05)
    kq.AMP_DTYPE = torch.float16
    device = torch.device("cuda:0")
    os.makedirs(cli.out, exist_ok=True)
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(args.model)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    tok.padding_side = "right"
    enc = kq.Encoder(tok)
    out = open(f"{cli.out}/cv.jsonl", "a")
    done = set()
    if os.path.exists(f"{cli.out}/cv.jsonl"):
        for l in open(f"{cli.out}/cv.jsonl"):
            r = json.loads(l)
            done.add((r["seed"], r["fold"], r["method"]))
    for s in cli.seeds:
        b = make_benchmark(seed=1000 + s, noise=0.4, noise_type=cli.noise_type, verify_rate=cli.verify_rate,
                           n_test_seen=300, n_test_held=200)
        seed_df, adapt = b["seed"].reset_index(drop=True), b["adapt"].reset_index(drop=True)
        obs = observable_view(adapt).reset_index(drop=True)
        ver = obs.verified.to_numpy().astype(bool)
        rng = np.random.default_rng(10_000 + s)
        pool = [("s", i) for i in range(len(seed_df))] + [("a", i) for i in np.flatnonzero(ver)]
        fold = rng.permutation(len(pool)) % cli.kfold
        for f in range(cli.kfold):
            if all((s, f, m) in done for m in CANDS):
                continue
            t0 = time.time()
            hs = np.array([i for (t, i), ff in zip(pool, fold) if t == "s" and ff == f], int)
            ha = np.array([i for (t, i), ff in zip(pool, fold) if t == "a" and ff == f], int)
            sd_f = seed_df.drop(index=hs).reset_index(drop=True)
            ad_f = adapt.drop(index=ha).reset_index(drop=True)
            ob_f = obs.drop(index=ha).reset_index(drop=True)
            ev = __import__("pandas").concat([seed_df.iloc[hs], adapt.iloc[ha]]).reset_index(drop=True)
            seed_items = [(enc.prompt_ids(d, t), enc.completion_ids(d, y), 1.0)
                          for d, t, y in zip(sd_f.domain, sd_f.text, sd_f.y_true)]
            model, gpm = kq.load_model(args, device)
            model = kq.add_lora(model, gpm, args)
            kq.train_lora(model, enc, seed_items, args, device, args.seed_steps, run_seed=s)
            p_adapt = kq.score_candidates(model, enc, ad_f, device, bs=args.eval_bs)
            del model
            kq.free()
            for m in CANDS:
                if (s, f, m) in done:
                    continue
                lab, w, _ = method_weights(m, ob_f, p_adapt, tau=args.tau, gamma=args.gamma)
                items = seed_items + [(enc.prompt_ids(d, t), enc.completion_ids(d, int(y)), float(wi))
                                      for d, t, y, wi in zip(ad_f.domain, ad_f.text, lab, w) if wi > 0]
                model, gpm = kq.load_model(args, device)
                model = kq.add_lora(model, gpm, args)
                kq.train_lora(model, enc, items, args, device, args.max_steps, run_seed=s)
                p = kq.score_candidates(model, enc, ev, device, bs=args.eval_bs)
                acc = float((p.argmax(1) == ev.y_true.to_numpy()).mean())
                out.write(json.dumps(dict(model=cli.model, noise_type=cli.noise_type, rho=cli.verify_rate, seed=s,
                                          fold=f, method=m, n_eval=len(ev), cv_acc=acc)) + "\n")
                out.flush()
                del model
                kq.free()
            print(f"seed {s} fold {f} {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
