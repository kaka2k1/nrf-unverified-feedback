"""VMS-LTT (Learn-then-Test style certified fallback), synthetic grids.

The clean pool (seed + verified) is split once into a training part and a holdout (fraction --holdout). Every candidate
is fitted on the training part only (reliability re-estimated on the reduced view) and scored on the holdout. For each
candidate c != verified_only we test H0_c: E[1{c correct} - 1{VO correct}] <= 0 with a one-sided exact McNemar /
sign test on discordant holdout pairs at level alpha / (M - 1) (Bonferroni). Among rejected candidates the one with the
highest holdout accuracy is deployed (its full-data fit); if none is rejected, verified-only is deployed.
Guarantee (holdout i.i.d. from the deployment distribution, conditional on the training part): P(deploy a candidate
whose holdout-model expected accuracy is below VO's) <= alpha.

python vms_ltt_cpu.py --learners bge_small tfidf --seeds 20 --out results/vms_ltt_k4
Rows: every candidate's full-data accuracy + vms_ltt (pick) + oracle_select; reuse scripts/vms_analyze.py RULES.
"""
from __future__ import annotations

import argparse
import os
import time
from multiprocessing import Pool

import numpy as np
import pandas as pd
from scipy.stats import binom

from breakeven_cpu import CONDS, EMB, embed_texts, featurize, fit, proba4, stack
from nrf import make_benchmark, observable_view
from nrf.glc import glc_fit, ptft_fit
from vms3_cpu import RHOS, candidates, weights_for


def job(args):
    kind, nt, nz, s, n_labels, holdout, alpha = args
    rows = []
    creg = 5.0 if kind == "tfidf" else 10.0
    cands = candidates()
    for rho in RHOS:
        b = make_benchmark(seed=1000 + s, noise=nz, noise_type=nt, verify_rate=rho, n_labels=n_labels)
        seed_df, adapt, test = b["seed"], b["adapt"], b["test"]
        obs = observable_view(adapt).reset_index(drop=True)
        Xs, Xa, Xt = featurize(kind, seed_df, adapt, test)
        ys, yt = seed_df.y_true.to_numpy(), test.y_true.to_numpy()
        ver = obs.verified.to_numpy().astype(bool)

        def mk_fs(Xs_, ys_, Xa_):
            def fs(tr, ytr, wtr, ev, yev):
                clf = fit(kind, stack(Xs_, Xa_[tr]), np.r_[ys_, ytr], np.r_[np.ones(len(ys_)), wtr])
                return proba4(clf, Xa_[ev], n_labels)[np.arange(len(ev)), yev]
            return fs

        def preds(Xs_, ys_, Xa_, obs_, Xe):
            ver_ = obs_.verified.to_numpy().astype(bool)
            p_seed = proba4(fit(kind, Xs_, ys_), Xa_, n_labels)
            out, cache = {}, {}
            for m, lam in cands:
                if m == "glc":
                    out[(m, lam)] = glc_fit(Xs_, ys_, Xa_, obs_, n_labels, creg).predict(Xe)
                    continue
                if m == "ptft":
                    out[(m, lam)] = ptft_fit(Xs_, ys_, Xa_, obs_, n_labels, creg).predict(Xe)
                    continue
                if m not in cache:
                    cache[m] = weights_for(m, obs_, p_seed, mk_fs(Xs_, ys_, Xa_), s)
                lab, w = cache[m]
                w = np.where(ver_, w, lam * w)
                keep = w > 0
                clf = fit(kind, stack(Xs_, Xa_[keep]), np.r_[ys_, lab[keep]], np.r_[np.ones(len(ys_)), w[keep]])
                out[(m, lam)] = clf.predict(Xe)
            return out

        full = {c: float((p == yt).mean()) for c, p in preds(Xs, ys, Xa, obs, Xt).items()}
        rng = np.random.default_rng(20_000 + s)
        vi = np.flatnonzero(ver)
        n_pool = len(ys) + len(vi)
        hold = rng.random(n_pool) < holdout
        hs = np.flatnonzero(hold[:len(ys)])
        ha = vi[hold[len(ys):]]
        ks = np.setdiff1d(np.arange(len(ys)), hs)
        ka = np.setdiff1d(np.arange(len(obs)), ha)
        Xe = stack(Xs[hs], Xa[ha]) if len(ha) else Xs[hs]
        ye = np.r_[ys[hs], obs.y_ver.to_numpy()[ha]]
        P = preds(Xs[ks], ys[ks], Xa[ka], obs.iloc[ka].reset_index(drop=True), Xe)
        vo = ("verified_only", 1.0)
        cvo = P[vo] == ye
        level = alpha / (len(cands) - 1)
        passed = []
        for c in cands:
            if c == vo:
                continue
            cc = P[c] == ye
            wins, losses = int((cc & ~cvo).sum()), int((~cc & cvo).sum())
            n = wins + losses
            p = binom.sf(wins - 1, n, 0.5) if n > 0 else 1.0  # P(X >= wins | n, 1/2), one-sided
            if p <= level:
                passed.append((cc.mean(), c))
        pick = max(passed)[1] if passed else vo
        base = dict(learner=kind, noise_type=nt, noise=nz, seed=s, rho=rho, n_ver=int(ver.sum()), n_hold=len(ye))
        for (m, lam), a_ in full.items():
            rows.append(dict(base, method=m if lam == 1.0 else f"{m}@{lam}", acc=a_))
        rows.append(dict(base, method="vms_ltt", acc=full[pick], pick=f"{pick[0]}@{pick[1]}", n_pass=len(passed)))
        rows.append(dict(base, method="oracle_select", acc=max(full.values())))
    return rows


def _init(emb):
    EMB.update(emb)
    os.environ["OMP_NUM_THREADS"] = "1"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--learners", nargs="+", default=["bge_small", "tfidf"])
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--seed-start", type=int, default=20)
    ap.add_argument("--n-labels", type=int, default=4)
    ap.add_argument("--holdout", type=float, default=0.3)
    ap.add_argument("--alpha", type=float, default=0.1)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--cache", default="results/v2_synth_k4/cache")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    texts = set()
    for s in range(a.seed_start, a.seed_start + a.seeds):
        b = make_benchmark(seed=1000 + s, noise=0.4, noise_type="context", verify_rate=0.1, n_labels=a.n_labels)
        texts |= set(b["seed"].text) | set(b["adapt"].text) | set(b["test"].text)
    emb = {k: embed_texts(texts, k, a.cache) for k in a.learners if k != "tfidf"}
    jobs = [(k, nt, nz, s, a.n_labels, a.holdout, a.alpha) for k in a.learners for nt, nz in CONDS
            for s in range(a.seed_start, a.seed_start + a.seeds)]
    rows, t0 = [], time.time()
    with Pool(a.workers, initializer=_init, initargs=(emb,)) as pool:
        for i, r in enumerate(pool.imap_unordered(job, jobs)):
            rows += r
            if i % 10 == 0:
                print(f"{i + 1}/{len(jobs)} {time.time() - t0:.0f}s", flush=True)
                pd.DataFrame(rows).to_csv(f"{a.out}/raw.csv", index=False)
    pd.DataFrame(rows).to_csv(f"{a.out}/raw.csv", index=False)
    print("done", time.time() - t0)


if __name__ == "__main__":
    main()
