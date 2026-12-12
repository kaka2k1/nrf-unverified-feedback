"""Agent Office routing feedback as a NATURAL-noise testbed (export of agent_office/orchestrator/route_feedback_export.py).

Each JSONL line = one routed task: text (title + done criteria), domain, routed_agent, fb_agent (user accepted ->
routed agent; corrected -> chosen agent; null = no feedback), source_hash (anonymised user), verified_agent (expert
label or null). Labels = agent ids (K = agents seen in verified labels or feedback).

Per seed: the expert-verified items are shuffled and split into  TEST (--test-frac, gold, never used for training),
SEED (--n-seed clean examples) and a verified POOL; ADAPT = every item with user feedback that is not in TEST/SEED.
For a budget rho, round(rho * |ADAPT|) adapt items whose expert label exists are marked verified (y_ver = expert label);
budgets larger than the available expert labels are skipped. Noise is whatever users did (accepting wrong routes,
mis-correcting) -- not designed by the authors. `source` = user hash, `domain` = task domain.

From one clean-pool K-fold pass (same code path as vms_glob_cpu.py): every candidate, vms_stack_cal, vms_max,
g_T41_eg2000 (shared T), unif3_cal, router (the deployed router's own choice), oracle_select.  Features: tfidf (word
1-2 grams) and/or me5_small (intfloat/multilingual-e5-small, mean-pooled, cached; Vietnamese-capable).

python vms_ao_cpu.py --data data/ao_route/export.jsonl --learners tfidf me5_small --out results/ao_route
"""
from __future__ import annotations

import argparse
import json
import os
import time
from multiprocessing import Pool

import numpy as np
import pandas as pd

from breakeven_cpu import EMB, featurize, fit, proba4, stack
from nrf import observable_view
from nrf.glc import glc_fit, ptft_fit
from vms3_cpu import TEMPS, candidates, temper, weights_for
from vms_glob_cpu import global_T
from vms_mech_cpu import _init, calstack, mix

ME5 = "intfloat/multilingual-e5-small"


def embed_me5(texts, cache_dir, bs=64):
    path = os.path.join(cache_dir, "emb_me5_small.npz")
    have = {}
    if os.path.exists(path):
        z = np.load(path, allow_pickle=True)
        have = dict(zip(z["texts"].tolist(), z["emb"]))
    todo = sorted(set(texts) - set(have))
    if todo:
        import torch
        from transformers import AutoModel, AutoTokenizer
        torch.set_num_threads(2)
        tok, mod = AutoTokenizer.from_pretrained(ME5), AutoModel.from_pretrained(ME5).eval()
        with torch.no_grad():
            for i in range(0, len(todo), bs):
                b = tok(["query: " + t for t in todo[i:i + bs]], padding=True, truncation=True, max_length=128,
                        return_tensors="pt")
                h = mod(**b).last_hidden_state
                m = b["attention_mask"].unsqueeze(-1).float()
                e = torch.nn.functional.normalize((h * m).sum(1) / m.sum(1), dim=-1).numpy()
                have.update(zip(todo[i:i + bs], e))
        os.makedirs(cache_dir, exist_ok=True)
        keys = list(have)
        np.savez(path, texts=np.array(keys, dtype=object), emb=np.stack([have[k] for k in keys]))
    return have


def load_items(path):
    rows = [json.loads(line) for line in open(path, encoding="utf-8") if line.strip()]
    df = pd.DataFrame(rows)
    df = df[df.text.notna() & (df.text.str.len() > 0)].reset_index(drop=True)
    agents = sorted(set(df.verified_agent.dropna()) | set(df.fb_agent.dropna()) | set(df.routed_agent.dropna()))
    lab = {a: i for i, a in enumerate(agents)}
    for c in ("verified_agent", "fb_agent", "routed_agent"):
        df[c + "_y"] = df[c].map(lab).fillna(-1).astype(int)
    return df, agents


def make_split(df, s, rho, n_seed, test_frac):
    rng = np.random.default_rng(5_000 + s)
    gold = np.flatnonzero(df.verified_agent_y.to_numpy() >= 0)
    gold = gold[rng.permutation(len(gold))]
    n_test = int(round(test_frac * len(gold)))
    te, sd = gold[:n_test], gold[n_test:n_test + n_seed]
    used = set(te) | set(sd)
    ad = np.array([i for i in np.flatnonzero(df.fb_agent_y.to_numpy() >= 0) if i not in used], int)
    has_gold = df.verified_agent_y.to_numpy()[ad] >= 0
    budget = int(round(rho * len(ad)))
    if budget > has_gold.sum() or len(ad) == 0:
        return None
    vsel = rng.permutation(np.flatnonzero(has_gold))[:budget]
    verified = np.zeros(len(ad), bool)
    verified[vsel] = True

    def frame(idx, ycol):
        return pd.DataFrame(dict(text=df.text.to_numpy()[idx], y_true=df[ycol].to_numpy()[idx],
                                 domain=df.domain.fillna("na").to_numpy()[idx]))
    seed_df, test = frame(sd, "verified_agent_y"), frame(te, "verified_agent_y")
    adapt = frame(ad, "verified_agent_y")  # y_true = expert label where known, else -1 (never observed)
    adapt["source"] = pd.factorize(df.source_hash.fillna("anon").to_numpy()[ad])[0]
    adapt["y_fb"] = df.fb_agent_y.to_numpy()[ad]
    adapt["verified"] = verified
    router = df.routed_agent_y.to_numpy()[te]
    return seed_df, adapt, test, router


def job(args):
    kind, s, rho, n_labels, kfold, data, n_seed, test_frac = args
    df, _ = DATA[data]
    sp = make_split(df, s, rho, n_seed, test_frac)
    if sp is None:
        return []
    seed_df, adapt, test, router = sp
    creg = 5.0 if kind == "tfidf" else 10.0
    cands = candidates()
    obs = observable_view(adapt).reset_index(drop=True)
    Xs, Xa, Xt = featurize(kind, seed_df, adapt, test)
    ys, yt = seed_df.y_true.to_numpy(), test.y_true.to_numpy()
    ver = obs.verified.to_numpy().astype(bool)

    def probas(Xs_, ys_, Xa_, obs_, Xe):
        ver_ = obs_.verified.to_numpy().astype(bool)
        p_seed = proba4(fit(kind, Xs_, ys_), Xa_, n_labels)

        def fs(tr, ytr, wtr, ev, yev):
            clf = fit(kind, stack(Xs_, Xa_[tr]), np.r_[ys_, ytr], np.r_[np.ones(len(ys_)), wtr])
            return proba4(clf, Xa_[ev], n_labels)[np.arange(len(ev)), yev]
        out, cache = {}, {}
        for m, lam in cands:
            if m == "glc":
                out[(m, lam)] = glc_fit(Xs_, ys_, Xa_, obs_, n_labels, creg).predict_proba(Xe)
                continue
            if m == "ptft":
                out[(m, lam)] = ptft_fit(Xs_, ys_, Xa_, obs_, n_labels, creg).predict_proba(Xe)
                continue
            if m not in cache:
                cache[m] = weights_for(m, obs_, p_seed, fs, s)
            lab, w = cache[m]
            w = np.where(ver_, w, lam * w)
            keep = w > 0
            clf = fit(kind, stack(Xs_, Xa_[keep]), np.r_[ys_, lab[keep]], np.r_[np.ones(len(ys_)), w[keep]])
            out[(m, lam)] = proba4(clf, Xe, n_labels)
        return out

    si, ai = np.arange(len(ys)), np.flatnonzero(ver)
    pool = [("s", i) for i in si] + [("a", i) for i in ai]
    fold = np.random.default_rng(10_000 + s).permutation(len(pool)) % kfold
    oofP = {c: np.zeros((len(pool), n_labels)) for c in cands}
    cvacc = {c: np.zeros(kfold) for c in cands}
    ypool = np.zeros(len(pool), int)
    for f in range(kfold):
        pos = np.flatnonzero(fold == f)
        hs = np.array([pool[p][1] for p in pos if pool[p][0] == "s"], int)
        ha = np.array([pool[p][1] for p in pos if pool[p][0] == "a"], int)
        ks = np.setdiff1d(si, hs)
        ka = np.setdiff1d(np.arange(len(obs)), ha)
        Xe = stack(Xs[hs], Xa[ha]) if len(ha) else Xs[hs]
        ye = np.r_[ys[hs], obs.y_ver.to_numpy()[ha]]
        P = probas(Xs[ks], ys[ks], Xa[ka], obs.iloc[ka].reset_index(drop=True), Xe)
        ypool[pos] = ye
        for c in cands:
            oofP[c][pos] = P[c]
            cvacc[c][f] = (P[c].argmax(1) == ye).mean()
    cvm = {c: v.mean() for c, v in cvacc.items()}
    full = probas(Xs, ys, Xa, obs, Xt)
    acc = {c: float((p.argmax(1) == yt).mean()) for c, p in full.items()}
    A = lambda P: float((P.argmax(1) == yt).mean())  # noqa: E731
    res = {}
    temps, w = calstack(oofP, ypool, cands)
    res["vms_stack_cal"] = A(mix(full, temps, w))
    vo = ("verified_only", 1.0)
    res["vms_max"] = acc[max(cands, key=lambda c: (cvm[c], c == vo))]
    tg, wg, _ = global_T(oofP, ypool, cands, TEMPS, 2000)
    res["g_T41_eg2000"] = A(mix(full, tg, wg))
    u3 = [("glc", 1.0), ("small_loss", 1.0), ("coteach", 1.0)]
    res["unif3_cal"] = A(mix(full, temps, {c: 1 / 3 for c in u3}))
    res["router"] = float((router == yt).mean())
    yv = adapt.y_true.to_numpy()
    known = yv >= 0
    base = dict(learner=kind, seed=s, rho=rho, n_seed=len(ys), n_adapt=len(adapt), n_ver=int(ver.sum()),
                n_test=len(yt), K=n_labels, n_sources=int(adapt.source.nunique()),
                realized_noise_known=float((adapt.y_fb.to_numpy()[known] != yv[known]).mean()) if known.any() else None)
    rows = [dict(base, method=m if lam == 1.0 else f"{m}@{lam}", acc=a_, cv_acc=cvm[(m, lam)])
            for (m, lam), a_ in acc.items()]
    rows += [dict(base, method=k, acc=v, meta=json.dumps(dict(temps={f"{c[0]}@{c[1]}": temps[c] for c in cands},
                                                              w={f"{c[0]}@{c[1]}": round(w[c], 4) for c in cands}))
                  if k == "vms_stack_cal" else None) for k, v in res.items()]
    rows.append(dict(base, method="oracle_select", acc=max(acc.values())))
    return rows


DATA = {}


def _init2(emb, data_path):
    _init(emb)
    DATA[data_path] = load_items(data_path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--learners", nargs="+", default=["tfidf", "me5_small"])
    ap.add_argument("--rhos", nargs="+", type=float, default=[0.02, 0.05, 0.1, 0.25])
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--seed-start", type=int, default=0)
    ap.add_argument("--n-seed", type=int, default=40)
    ap.add_argument("--test-frac", type=float, default=0.4)
    ap.add_argument("--kfold", type=int, default=5)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--cache", default="results/ao_route/cache")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    df, agents = load_items(a.data)
    print(f"{len(df)} items, K={len(agents)} agents, feedback={int((df.fb_agent_y >= 0).sum())}, "
          f"expert={int((df.verified_agent_y >= 0).sum())}, users={df.source_hash.nunique()}", flush=True)
    emb = {"me5_small": embed_me5(set(df.text), a.cache)} if "me5_small" in a.learners else {}
    jobs = [(k, s, r, len(agents), a.kfold, a.data, a.n_seed, a.test_frac) for k in a.learners
            for s in range(a.seed_start, a.seed_start + a.seeds) for r in a.rhos]
    rows, t0 = [], time.time()
    with Pool(a.workers, initializer=_init2, initargs=(emb, a.data)) as pool:
        for i, r in enumerate(pool.imap_unordered(job, jobs)):
            rows += r
            if i % 5 == 0:
                print(f"{i + 1}/{len(jobs)} {time.time() - t0:.0f}s", flush=True)
                pd.DataFrame(rows).to_csv(f"{a.out}/raw.csv", index=False)
    pd.DataFrame(rows).to_csv(f"{a.out}/raw.csv", index=False)
    json.dump(dict(agents=agents), open(f"{a.out}/agents.json", "w"))
    print("done", time.time() - t0)


if __name__ == "__main__":
    main()
