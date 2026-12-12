"""VMS on real LLM feedback (BFCL / MetaTool), same splits as q1_e4_cpu.run_bfcl.

python vms_real.py --items data/bfcl_items.jsonl --annot-dir data/bfcl_annot --cache results/cpu_bfcl_breakeven \
    --learners bge_small --out results/vms_bfcl
"""
from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np
import pandas as pd

from bfcl_breakeven_cpu import SOURCES, PairLearner, make_split
from breakeven_cpu import embed_texts
from nrf import method_weights, observable_view
from nrf.baselines import small_loss_select

RHOS = [0.02, 0.05, 0.1, 0.25]
BASE = ["verified_only", "naive", "verifier_corrected", "source_prior", "ctx_eb", "ca_eb", "small_loss", "coteach"]
LAMBDAS = [0.25, 0.5]
TAU, GAMMA = 0.5, 2.0


def cands():
    return [(m, 1.0) for m in BASE] + [(m, l) for m in ("naive", "ctx_eb", "source_prior") for l in LAMBDAS]


def weights_for(m, obs, p_fb, fit_score=None, rng_seed=0):
    if m in ("small_loss", "coteach"):
        lab, w, _ = small_loss_select(obs, fit_score, rounds=0 if m == "small_loss" else 2, rng_seed=rng_seed)
        return np.asarray(lab), np.asarray(w, float)
    ver = obs.verified.to_numpy().astype(bool)
    if m == "verified_only":
        return np.where(ver, obs.y_ver.to_numpy(), 0), ver.astype(float)
    lab, w, _ = method_weights(m, obs, p_fb, tau=TAU, gamma=GAMMA)
    return np.asarray(lab), np.asarray(w, float)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", default="data/bfcl_items.jsonl")
    ap.add_argument("--annot-dir", default="data/bfcl_annot")
    ap.add_argument("--learners", nargs="+", default=["bge_small"])
    ap.add_argument("--cache", default="results/cpu_bfcl_breakeven")
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--seed-start", type=int, default=0)
    ap.add_argument("--n-test", type=int, default=300)
    ap.add_argument("--n-seed", type=int, default=64)
    ap.add_argument("--kfold", type=int, default=5)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    items = [json.loads(line) for line in open(a.items)]
    ids = [it["id"] for it in items]
    preds = {}
    for s in SOURCES:
        d = {json.loads(l)["id"]: json.loads(l)["pred"] for l in open(os.path.join(a.annot_dir, f"annot_{s}.jsonl"))}
        preds[s] = np.array([d[i] for i in ids])
    gold = np.array([it["gold"] for it in items])
    texts = {it["query"] for it in items} | {PairLearner.ctext(c, "names") for it in items for c in it["candidates"]}
    rows, t0 = [], time.time()
    for kind in a.learners:
        if kind != "tfidf":
            E = embed_texts(sorted(texts), kind, a.cache)
            L = PairLearner(items, E, "names", 1000.0)
            del E
        for s in range(a.seed_start, a.seed_start + a.seeds):
            for rho in RHOS:
                te, sd, ad, adapt = make_split(items, preds, s, a.n_test, a.n_seed, rho, SOURCES, None)
                if kind == "tfidf":
                    train = [items[i] for i in np.r_[sd, ad]]
                    vocab = {it["query"] for it in train} | {PairLearner.tfidf_name(c["name"]) for it in train
                                                             for c in it["candidates"]}
                    L = PairLearner(items, sorted(vocab), "names", 1000.0, tfidf=True)
                obs = observable_view(adapt).reset_index(drop=True)
                obs["n_cand"] = [len(items[i]["candidates"]) for i in ad]
                ver = obs.verified.to_numpy().astype(bool)

                def acc_of(sd_i, ad_i, obs_i, ev_idx, ev_y, m, lam):
                    L.fit(sd_i, gold[sd_i], np.ones(len(sd_i)))
                    p_fb = np.array([p[y] for p, y in zip(L.proba(ad_i), obs_i.y_fb)])
                    def fs(tr, ytr, wtr, ev, yev):
                        L.fit(np.r_[sd_i, ad_i[tr]], np.r_[gold[sd_i], ytr], np.r_[np.ones(len(sd_i)), wtr])
                        return np.array([p[y] for p, y in zip(L.proba(ad_i[ev]), yev)])
                    lab, w = weights_for(m, obs_i, p_fb, fs, s)
                    v = obs_i.verified.to_numpy().astype(bool)
                    w = np.where(v, w, lam * w)
                    L.fit(np.r_[sd_i, ad_i], np.r_[gold[sd_i], lab], np.r_[np.ones(len(sd_i)), w])
                    pred = np.array([int(np.argmax(p)) for p in L.proba(ev_idx)])
                    return float((pred == ev_y).mean())

                full = {c: acc_of(sd, ad, obs, te, gold[te], *c) for c in cands()}
                rng = np.random.default_rng(10_000 + s)
                vi = np.flatnonzero(ver)
                pool = [("s", i) for i in range(len(sd))] + [("a", i) for i in vi]
                fold = rng.permutation(len(pool)) % a.kfold
                cv = {c: np.zeros(a.kfold) for c in cands()}
                for f in range(a.kfold):
                    hs = np.array([i for (t, i), ff in zip(pool, fold) if t == "s" and ff == f], int)
                    ha = np.array([i for (t, i), ff in zip(pool, fold) if t == "a" and ff == f], int)
                    ks = np.setdiff1d(np.arange(len(sd)), hs)
                    ka = np.setdiff1d(np.arange(len(ad)), ha)
                    ev = np.r_[sd[hs], ad[ha]]
                    for c in cands():
                        cv[c][f] = acc_of(sd[ks], ad[ka], obs.iloc[ka].reset_index(drop=True), ev, gold[ev], *c)
                means = {c: v.mean() for c, v in cv.items()}
                vo = ("verified_only", 1.0)
                best = max(cands(), key=lambda c: (means[c], c == vo))
                d = cv[best] - cv[vo]
                se = d.std(ddof=1) / np.sqrt(a.kfold)
                p1 = best if d.mean() > se else vo
                base = dict(learner=kind, seed=s, rho=rho, n_ver=int(ver.sum()))
                for (m, lam), acc in full.items():
                    rows.append(dict(base, method=m if lam == 1.0 else f"{m}@{lam}", acc=acc))
                rows.append(dict(base, method="vms_max", acc=full[best], pick=f"{best[0]}@{best[1]}"))
                rows.append(dict(base, method="vms_1se", acc=full[p1], pick=f"{p1[0]}@{p1[1]}"))
                rows.append(dict(base, method="oracle_select", acc=max(full.values())))
            print(f"{kind} seed {s} {time.time() - t0:.0f}s", flush=True)
            pd.DataFrame(rows).to_csv(f"{a.out}/raw.csv", index=False)
    pd.DataFrame(rows).to_csv(f"{a.out}/raw.csv", index=False)
    print("done", time.time() - t0)


if __name__ == "__main__":
    main()
