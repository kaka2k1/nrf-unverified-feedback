"""Prototype: Validated Mixture Selection (VMS).

Choose how to use the unverified pool by K-fold cross-validation on the CLEAN pool only (seed + verified items).
Candidates = fixed weighting rules (verified_only, naive, source_prior, ctx_eb, ca_eb) and shrunken versions
(lambda * unverified weights).  Held-out clean items are removed from training in each fold, and reliability
estimates are recomputed on the reduced observable view, so selection never sees test labels or held-out labels.

Rules reported:
  vms_max   argmax mean CV accuracy (ties -> verified_only)
  vms_1se   pick verified_only unless best candidate beats it by more than one SE of the paired fold difference

python vms_cpu.py --learners bge_small tfidf --seeds 10 --out results/vms_proto
"""
from __future__ import annotations

import argparse
import os
import time
from multiprocessing import Pool

import numpy as np
import pandas as pd

from breakeven_cpu import CONDS, EMB, embed_texts, featurize, fit, proba4, stack
from nrf import make_benchmark, method_weights, observable_view
from nrf.baselines import small_loss_select
from nrf.glc import glc_fit

USE_GLC = os.environ.get("VMS_NO_GLC") != "1"

RHOS = [0.02, 0.05, 0.1, 0.25]
BASE = ["verified_only", "naive", "verifier_corrected", "source_prior", "ctx_eb", "ca_eb", "small_loss", "coteach"]
LAMBDAS = [0.25, 0.5]
TAU, GAMMA = 0.5, 2.0


def weights_for(m, obs, p_seed, fit_score=None, rng_seed=0):
    if m in ("small_loss", "coteach"):
        lab, w, _ = small_loss_select(obs, fit_score, rounds=0 if m == "small_loss" else 2, rng_seed=rng_seed)
        return np.asarray(lab), np.asarray(w, float)
    if m == "verified_only":
        ver = obs.verified.to_numpy().astype(bool)
        return np.where(ver, obs.y_ver.to_numpy(), 0), ver.astype(float)
    lab, w, _ = method_weights(m, obs, p_seed, tau=TAU, gamma=GAMMA)
    return np.asarray(lab), np.asarray(w, float)


def candidates():
    c = [(m, 1.0) for m in BASE] + ([("glc", 1.0)] if USE_GLC else [])
    c += [(m, l) for m in ("naive", "ctx_eb", "source_prior") for l in LAMBDAS]
    return c


def train_eval(kind, Xs, ys, Xa, lab, w, Xe, n_labels):
    keep = w > 0
    clf = fit(kind, stack(Xs, Xa[keep]), np.r_[ys, lab[keep]], np.r_[np.ones(len(ys)), w[keep]])
    return clf.predict(Xe)


def scale(w, ver, lam):
    return np.where(ver, w, lam * w)


def job(args):
    kind, nt, nz, s, n_labels, kfold = args
    rows = []
    for rho in RHOS:
        b = make_benchmark(seed=1000 + s, noise=nz, noise_type=nt, verify_rate=rho, n_labels=n_labels)
        seed_df, adapt, test = b["seed"], b["adapt"], b["test"]
        obs = observable_view(adapt).reset_index(drop=True)
        Xs, Xa, Xt = featurize(kind, seed_df, adapt, test)
        ys, yt = seed_df.y_true.to_numpy(), test.y_true.to_numpy()
        ver = obs.verified.to_numpy().astype(bool)
        cands = candidates()

        # ---- full-data accuracy of every candidate (for oracle-in-hindsight + fixed baselines)
        seed_model = fit(kind, Xs, ys)
        p_seed = proba4(seed_model, Xa, n_labels)
        full = {}
        cache = {}

        def mk_fs(Xs_, ys_, Xa_):
            def fs(tr, ytr, wtr, ev, yev):
                clf = fit(kind, stack(Xs_, Xa_[tr]), np.r_[ys_, ytr], np.r_[np.ones(len(ys_)), wtr])
                return proba4(clf, Xa_[ev], n_labels)[np.arange(len(ev)), yev]
            return fs
        creg = 5.0 if kind == "tfidf" else 10.0
        for m, lam in cands:
            if m == "glc":
                pred = glc_fit(Xs, ys, Xa, obs, n_labels, creg).predict(Xt)
                full[(m, lam)] = float((pred == yt).mean())
                continue
            if m not in cache:
                cache[m] = weights_for(m, obs, p_seed, mk_fs(Xs, ys, Xa), s)
            lab, w = cache[m]
            pred = train_eval(kind, Xs, ys, Xa, lab, scale(w, ver, lam), Xt, n_labels)
            full[(m, lam)] = float((pred == yt).mean())

        # ---- K-fold CV on the clean pool (seed rows + verified adapt rows)
        rng = np.random.default_rng(10_000 + s)
        vi = np.flatnonzero(ver)
        pool = [("s", i) for i in range(len(ys))] + [("a", i) for i in vi]
        fold = rng.permutation(len(pool)) % kfold
        cv = {c: np.zeros(kfold) for c in cands}
        for f in range(kfold):
            hs = np.array([i for (t, i), ff in zip(pool, fold) if t == "s" and ff == f], int)
            ha = np.array([i for (t, i), ff in zip(pool, fold) if t == "a" and ff == f], int)
            ks = np.setdiff1d(np.arange(len(ys)), hs)
            ka = np.setdiff1d(np.arange(len(obs)), ha)
            Xs_f, ys_f = Xs[ks], ys[ks]
            Xa_f = Xa[ka]
            obs_f = obs.iloc[ka].reset_index(drop=True)
            ver_f = obs_f.verified.to_numpy().astype(bool)
            Xe = stack(Xs[hs], Xa[ha]) if len(ha) else Xs[hs]
            ye = np.r_[ys[hs], obs.y_ver.to_numpy()[ha]]
            sm = fit(kind, Xs_f, ys_f)
            ps = proba4(sm, Xa_f, n_labels)
            cache_f = {}
            for m, lam in cands:
                if m == "glc":
                    pred = glc_fit(Xs_f, ys_f, Xa_f, obs_f, n_labels, creg).predict(Xe)
                    cv[(m, lam)][f] = (pred == ye).mean()
                    continue
                if m not in cache_f:
                    cache_f[m] = weights_for(m, obs_f, ps, mk_fs(Xs_f, ys_f, Xa_f), s)
                lab, w = cache_f[m]
                pred = train_eval(kind, Xs_f, ys_f, Xa_f, lab, scale(w, ver_f, lam), Xe, n_labels)
                cv[(m, lam)][f] = (pred == ye).mean()

        means = {c: v.mean() for c, v in cv.items()}
        vo = ("verified_only", 1.0)
        best = max(cands, key=lambda c: (means[c], c == vo))
        d = cv[best] - cv[vo]
        se = d.std(ddof=1) / np.sqrt(kfold) if kfold > 1 else 0.0
        pick_1se = best if d.mean() > se else vo
        base = dict(learner=kind, noise_type=nt, noise=nz, seed=s, rho=rho, n_ver=int(ver.sum()))
        for (m, lam), acc in full.items():
            rows.append(dict(base, method=m if lam == 1.0 else f"{m}@{lam}", acc=acc))
        rows.append(dict(base, method="vms_max", acc=full[best], pick=f"{best[0]}@{best[1]}"))
        rows.append(dict(base, method="vms_1se", acc=full[pick_1se], pick=f"{pick_1se[0]}@{pick_1se[1]}"))
        rows.append(dict(base, method="oracle_select", acc=max(full.values())))
    return rows


def _init(emb):
    EMB.update(emb)
    os.environ["OMP_NUM_THREADS"] = "1"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--learners", nargs="+", default=["bge_small", "tfidf"])
    ap.add_argument("--seeds", type=int, default=10)
    ap.add_argument("--seed-start", type=int, default=20)
    ap.add_argument("--n-labels", type=int, default=4)
    ap.add_argument("--kfold", type=int, default=5)
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--cache", default="results/v2_synth_k4/cache")
    ap.add_argument("--out", default="results/vms_proto")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    global USE_GLC
    if USE_GLC:
        import subprocess
        import sys
        r = subprocess.run([sys.executable, "-m", "scripts.glc_gradcheck"], capture_output=True, text=True)
        print(r.stdout, r.stderr[-2000:], flush=True)
        if r.returncode != 0:
            print("GLC self-test FAILED -> running without glc", flush=True)
            USE_GLC = False
    texts = set()
    for s in range(a.seed_start, a.seed_start + a.seeds):
        b = make_benchmark(seed=1000 + s, noise=0.4, noise_type="context", verify_rate=0.1, n_labels=a.n_labels)
        texts |= set(b["seed"].text) | set(b["adapt"].text) | set(b["test"].text)
    emb = {k: embed_texts(texts, k, a.cache) for k in a.learners if k != "tfidf"}
    jobs = [(k, nt, nz, s, a.n_labels, a.kfold) for k in a.learners for nt, nz in CONDS
            for s in range(a.seed_start, a.seed_start + a.seeds)]
    rows, t0 = [], time.time()
    with Pool(a.workers, initializer=_init, initargs=(emb,)) as pool:
        for i, r in enumerate(pool.imap_unordered(job, jobs)):
            rows += r
            if i % 5 == 0:
                print(f"{i + 1}/{len(jobs)} {time.time() - t0:.0f}s", flush=True)
                pd.DataFrame(rows).to_csv(f"{a.out}/raw.csv", index=False)
    pd.DataFrame(rows).to_csv(f"{a.out}/raw.csv", index=False)
    print("done", time.time() - t0)


if __name__ == "__main__":
    main()
