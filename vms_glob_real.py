"""V10 global-temperature disentangling on real LLM feedback (BFCL / MetaTool). Copy of the frozen vms3_real.py main
loop (same splits, same candidate library, M=14, no GLC) with extra aggregators computed from the same OOF
distributions; default seeds 40-59 (fresh: 0-39 were used before).
Rows added (see vms_glob_cpu.py for definitions): g_T11_eg500, g_T41_eg2000, g_T11_refit2000, pc_T11, pc_mixnll,
unif_top3cv_cal (uniform average of the 3 best-CV candidates, each with its Stack-Cal temperature; GLC is not in the
real library, so the synthetic unif3 baseline is replaced by this).

python vms_glob_real.py --items data/bfcl_items.jsonl --annot-dir data/bfcl_annot --cache results/cpu_bfcl_breakeven \
    --learners bge_small --out results/glob_bfcl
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
from vms3_cpu import TEMPS, stack_weights

T11 = TEMPS[::4]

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

def _nll(q):
    return float(-np.log(np.clip(q, 1e-9, 1)).mean())


def glob_aggs(oofP, ypool, cs, temps):
    """Return dict name -> (temps dict, weights dict). Columns are cached per (candidate, T)."""
    def tl(pp, T):
        z = np.log(np.clip(pp, 1e-9, 1)) / T
        z = np.exp(z - z.max())
        return z / z.sum()
    cache = {}

    def col(c, T):
        k = (c, float(T))
        if k not in cache:
            cache[k] = np.array([tl(pp, T)[t] for pp, t in zip(oofP[c], ypool)])
        return cache[k]

    def gsearch(grid, iters, refit=None):
        best = None
        for T in grid:
            Pc = np.column_stack([col(c, T) for c in cs])
            w = stack_weights(Pc, iters=iters)
            nll = _nll(Pc @ w)
            if best is None or nll < best[0]:
                best = (nll, float(T), w)
        _, T, w = best
        if refit:
            w = stack_weights(np.column_stack([col(c, T) for c in cs]), iters=refit)
        return {c: T for c in cs}, dict(zip(cs, w))
    out = {"g_T11_eg500": gsearch(T11, 500), "g_T41_eg2000": gsearch(TEMPS, 2000),
           "g_T11_refit2000": gsearch(T11, 500, 2000)}
    t11 = {}
    for c in cs:
        nll = [_nll(col(c, T)) for T in T11]
        t11[c] = float(T11[int(np.argmin(nll))])
    out["pc_T11"] = (t11, dict(zip(cs, stack_weights(np.column_stack([col(c, t11[c]) for c in cs])))))
    tp = dict(temps)

    def score(tt):
        Pc = np.column_stack([col(c, tt[c]) for c in cs])
        return _nll(Pc @ stack_weights(Pc, iters=500))
    cur = score(tp)
    for _ in range(2):
        for c in cs:
            for T in T11:
                trial = dict(tp)
                trial[c] = float(T)
                sc = score(trial)
                if sc < cur - 1e-9:
                    cur, tp = sc, trial
    out["pc_mixnll"] = (tp, dict(zip(cs, stack_weights(np.column_stack([col(c, tp[c]) for c in cs]), iters=2000))))
    return out, tl


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", default="data/bfcl_items.jsonl")
    ap.add_argument("--annot-dir", default="data/bfcl_annot")
    ap.add_argument("--learners", nargs="+", default=["bge_small"])
    ap.add_argument("--cache", default="results/cpu_bfcl_breakeven")
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--seed-start", type=int, default=40)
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

                def probs_of(sd_i, ad_i, obs_i, ev_idx, m, lam):
                    L.fit(sd_i, gold[sd_i], np.ones(len(sd_i)))
                    p_fb = np.array([p[y] for p, y in zip(L.proba(ad_i), obs_i.y_fb)])
                    def fs(tr, ytr, wtr, ev, yev):
                        L.fit(np.r_[sd_i, ad_i[tr]], np.r_[gold[sd_i], ytr], np.r_[np.ones(len(sd_i)), wtr])
                        return np.array([p[y] for p, y in zip(L.proba(ad_i[ev]), yev)])
                    lab, w = weights_for(m, obs_i, p_fb, fs, s)
                    v = obs_i.verified.to_numpy().astype(bool)
                    w = np.where(v, w, lam * w)
                    L.fit(np.r_[sd_i, ad_i], np.r_[gold[sd_i], lab], np.r_[np.ones(len(sd_i)), w])
                    return L.proba(ev_idx)  # list of per-item candidate distributions

                def acc_list(P, y):
                    return float(np.mean([int(np.argmax(p)) == t for p, t in zip(P, y)]))

                full = {c: probs_of(sd, ad, obs, te, *c) for c in cands()}
                acc = {c: acc_list(P, gold[te]) for c, P in full.items()}
                rng = np.random.default_rng(10_000 + s)
                vi = np.flatnonzero(ver)
                pool = [("s", i) for i in range(len(sd))] + [("a", i) for i in vi]
                fold = rng.permutation(len(pool)) % a.kfold
                cv = {c: np.zeros(a.kfold) for c in cands()}
                oof = {c: np.zeros(len(pool)) for c in cands()}
                oofP = {c: [None] * len(pool) for c in cands()}
                ypool = np.zeros(len(pool), int)
                for f in range(a.kfold):
                    hs = np.array([i for (t, i), ff in zip(pool, fold) if t == "s" and ff == f], int)
                    ha = np.array([i for (t, i), ff in zip(pool, fold) if t == "a" and ff == f], int)
                    pos = np.flatnonzero(fold == f)
                    ks = np.setdiff1d(np.arange(len(sd)), hs)
                    ka = np.setdiff1d(np.arange(len(ad)), ha)
                    ev = np.r_[sd[hs], ad[ha]]
                    for c in cands():
                        P = probs_of(sd[ks], ad[ka], obs.iloc[ka].reset_index(drop=True), ev, *c)
                        cv[c][f] = acc_list(P, gold[ev])
                        oof[c][pos] = [p[t] for p, t in zip(P, gold[ev])]
                        for j, pp in zip(pos, P):
                            oofP[c][j] = pp
                    ypool[pos] = gold[ev]
                means = {c: v.mean() for c, v in cv.items()}
                vo = ("verified_only", 1.0)
                best = max(cands(), key=lambda c: (means[c], c == vo))
                d = cv[best] - cv[vo]
                se = d.std(ddof=1) / np.sqrt(a.kfold)
                p1 = best if d.mean() > se else vo
                lite = [c for c in cands() if c[1] == 1.0]
                pl = max(lite, key=lambda c: (means[c], c == vo))
                cs = cands()
                wst = stack_weights(np.column_stack([oof[c] for c in cs]))
                pst = [sum(wi * full[c][j] for wi, c in zip(wst, cs)) for j in range(len(te))]
                top = sorted(zip(wst, cs), reverse=True)[:3]

                def tl(pp, T):  # temper one candidate distribution
                    z = np.log(np.clip(pp, 1e-9, 1)) / T
                    z = np.exp(z - z.max())
                    return z / z.sum()
                temps = {}
                for c in cs:
                    nll = [-np.mean([np.log(max(tl(pp, T)[t], 1e-9)) for pp, t in zip(oofP[c], ypool)]) for T in TEMPS]
                    temps[c] = float(TEMPS[int(np.argmin(nll))])
                wc = stack_weights(np.column_stack([[tl(pp, temps[c])[t] for pp, t in zip(oofP[c], ypool)] for c in cs]))
                pcal = [sum(wi * tl(full[c][j], temps[c]) for wi, c in zip(wc, cs)) for j in range(len(te))]
                top_c = sorted(zip(wc, cs), reverse=True)[:3]
                base = dict(learner=kind, seed=s, rho=rho, n_ver=int(ver.sum()))
                for (m, lam), a_ in acc.items():
                    rows.append(dict(base, method=m if lam == 1.0 else f"{m}@{lam}", acc=a_, cv_acc=means[(m, lam)]))
                rows.append(dict(base, method="vms_max", acc=acc[best], pick=f"{best[0]}@{best[1]}"))
                rows.append(dict(base, method="vms_1se", acc=acc[p1], pick=f"{p1[0]}@{p1[1]}"))
                rows.append(dict(base, method="vms_lite", acc=acc[pl], pick=f"{pl[0]}@{pl[1]}"))
                rows.append(dict(base, method="vms_stack", acc=acc_list(pst, gold[te]),
                                 pick=";".join(f"{c[0]}@{c[1]}:{wi:.2f}" for wi, c in top)))
                rows.append(dict(base, method="vms_stack_cal", acc=acc_list(pcal, gold[te]),
                                 pick=";".join(f"{c[0]}@{c[1]}:{wi:.2f}(T{temps[c]:.2f})" for wi, c in top_c)))
                aggs, _ = glob_aggs(oofP, ypool, cs, temps)
                top3 = sorted(cs, key=lambda c: -means[c])[:3]
                aggs["unif_top3cv_cal"] = (temps, {c: 1 / 3 for c in top3})
                for name, (tt, ww) in aggs.items():
                    pm = [sum(wi * tl(full[c][j], tt[c]) for c, wi in ww.items() if wi > 0) for j in range(len(te))]
                    rows.append(dict(base, method=name, acc=acc_list(pm, gold[te]),
                                     pick=json.dumps({f"{c[0]}@{c[1]}": [round(ww[c], 4), tt[c]] for c in ww})))
                rows.append(dict(base, method="oracle_select", acc=max(acc.values())))
            print(f"{kind} seed {s} {time.time() - t0:.0f}s", flush=True)
            pd.DataFrame(rows).to_csv(f"{a.out}/raw.csv", index=False)
    pd.DataFrame(rows).to_csv(f"{a.out}/raw.csv", index=False)
    print("done", time.time() - t0)


if __name__ == "__main__":
    main()
