"""VMS v3 (synthetic): adds VMS-Stack (Super-Learner-style convex combination of candidate probabilities, weights
fitted on out-of-fold clean-pool predictions), VMS-lite (selection among the base rules only), a noisy-pretrain /
clean-finetune baseline (L2-SP, `ptft`), and logs each candidate's mean CV accuracy.

Selection never touches test labels: the clean pool (seed + verified) is split into K folds; held-out clean items are
removed from training and reliability is re-estimated on the reduced observable view.

python vms3_cpu.py --learners bge_small tfidf --seeds 20 --out results/vms3_k4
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
from nrf.glc import glc_fit, ptft_fit

RHOS = [0.02, 0.05, 0.1, 0.25]
BASE = ["verified_only", "naive", "verifier_corrected", "source_prior", "ctx_eb", "ca_eb", "small_loss", "coteach"]
EXTRA = ["glc", "ptft"]
LAMBDAS = [0.25, 0.5]
TAU, GAMMA = 0.5, 2.0


def candidates():
    return ([(m, 1.0) for m in BASE + EXTRA]
            + [(m, l) for m in ("naive", "ctx_eb", "source_prior") for l in LAMBDAS])


def weights_for(m, obs, p_seed, fit_score=None, rng_seed=0):
    if m in ("small_loss", "coteach"):
        lab, w, _ = small_loss_select(obs, fit_score, rounds=0 if m == "small_loss" else 2, rng_seed=rng_seed)
        return np.asarray(lab), np.asarray(w, float)
    if m == "verified_only":
        ver = obs.verified.to_numpy().astype(bool)
        return np.where(ver, obs.y_ver.to_numpy(), 0), ver.astype(float)
    lab, w, _ = method_weights(m, obs, p_seed, tau=TAU, gamma=GAMMA)
    return np.asarray(lab), np.asarray(w, float)


def stack_weights(P, iters=2000, lr=0.5):
    """P: (n, M) probability each candidate assigns to the true label of each OOF item.
    Minimise mean -log(P @ w) over the simplex by exponentiated gradient (convex problem)."""
    n, M = P.shape
    P = np.clip(P, 1e-6, 1.0)
    w = np.full(M, 1.0 / M)
    for _ in range(iters):
        q = P @ w
        g = -(P / q[:, None]).mean(0)
        w = w * np.exp(-lr * (g - g.min()))
        w /= w.sum()
    return w


TEMPS = np.logspace(-1, 1, 41)


def temper(P, T):
    """P: (n, K) probabilities -> softmax(log P / T)."""
    Z = np.log(np.clip(P, 1e-9, 1.0)) / T
    Z -= Z.max(1, keepdims=True)
    E = np.exp(Z)
    return E / E.sum(1, keepdims=True)


def fit_temp(P, y):
    """Scalar temperature minimising OOF NLL (grid on [0.1, 10])."""
    nll = [-np.log(np.clip(temper(P, T)[np.arange(len(y)), y], 1e-9, 1)).mean() for T in TEMPS]
    return float(TEMPS[int(np.argmin(nll))])


def job(args):
    kind, nt, nz, s, n_labels, kfold = args
    rows = []
    creg = 5.0 if kind == "tfidf" else 10.0
    for rho in RHOS:
        b = make_benchmark(seed=1000 + s, noise=nz, noise_type=nt, verify_rate=rho, n_labels=n_labels)
        seed_df, adapt, test = b["seed"], b["adapt"], b["test"]
        obs = observable_view(adapt).reset_index(drop=True)
        Xs, Xa, Xt = featurize(kind, seed_df, adapt, test)
        ys, yt = seed_df.y_true.to_numpy(), test.y_true.to_numpy()
        ver = obs.verified.to_numpy().astype(bool)
        cands = candidates()

        def mk_fs(Xs_, ys_, Xa_):
            def fs(tr, ytr, wtr, ev, yev):
                clf = fit(kind, stack(Xs_, Xa_[tr]), np.r_[ys_, ytr], np.r_[np.ones(len(ys_)), wtr])
                return proba4(clf, Xa_[ev], n_labels)[np.arange(len(ev)), yev]
            return fs

        def probas(Xs_, ys_, Xa_, obs_, Xe):
            """test-set class probabilities of every candidate trained on (Xs_, Xa_, obs_)."""
            ver_ = obs_.verified.to_numpy().astype(bool)
            p_seed = proba4(fit(kind, Xs_, ys_), Xa_, n_labels)
            out, cache = {}, {}
            for m, lam in cands:
                if m == "glc":
                    out[(m, lam)] = glc_fit(Xs_, ys_, Xa_, obs_, n_labels, creg).predict_proba(Xe)
                    continue
                if m == "ptft":
                    out[(m, lam)] = ptft_fit(Xs_, ys_, Xa_, obs_, n_labels, creg).predict_proba(Xe)
                    continue
                if m not in cache:
                    cache[m] = weights_for(m, obs_, p_seed, mk_fs(Xs_, ys_, Xa_), s)
                lab, w = cache[m]
                w = np.where(ver_, w, lam * w)
                keep = w > 0
                clf = fit(kind, stack(Xs_, Xa_[keep]), np.r_[ys_, lab[keep]], np.r_[np.ones(len(ys_)), w[keep]])
                out[(m, lam)] = proba4(clf, Xe, n_labels)
            return out

        full = probas(Xs, ys, Xa, obs, Xt)
        acc = {c: float((p.argmax(1) == yt).mean()) for c, p in full.items()}

        rng = np.random.default_rng(10_000 + s)
        vi = np.flatnonzero(ver)
        pool = [("s", i) for i in range(len(ys))] + [("a", i) for i in vi]
        fold = rng.permutation(len(pool)) % kfold
        cv = {c: np.zeros(kfold) for c in cands}
        oof = {c: np.zeros(len(pool)) for c in cands}  # prob of the true label, out of fold
        oofP = {c: np.zeros((len(pool), n_labels)) for c in cands}  # full OOF distributions (for calibration)
        ypool = np.zeros(len(pool), int)
        for f in range(kfold):
            hs = np.array([i for (t, i), ff in zip(pool, fold) if t == "s" and ff == f], int)
            ha = np.array([i for (t, i), ff in zip(pool, fold) if t == "a" and ff == f], int)
            pos = np.flatnonzero(fold == f)  # positions in pool, ordered: seed items first, then verified
            ks = np.setdiff1d(np.arange(len(ys)), hs)
            ka = np.setdiff1d(np.arange(len(obs)), ha)
            Xe = stack(Xs[hs], Xa[ha]) if len(ha) else Xs[hs]
            ye = np.r_[ys[hs], obs.y_ver.to_numpy()[ha]]
            P = probas(Xs[ks], ys[ks], Xa[ka], obs.iloc[ka].reset_index(drop=True), Xe)
            ypool[pos] = ye
            for c in cands:
                cv[c][f] = (P[c].argmax(1) == ye).mean()
                oof[c][pos] = P[c][np.arange(len(ye)), ye]
                oofP[c][pos] = P[c]

        means = {c: v.mean() for c, v in cv.items()}
        vo = ("verified_only", 1.0)
        best = max(cands, key=lambda c: (means[c], c == vo))
        d = cv[best] - cv[vo]
        se = d.std(ddof=1) / np.sqrt(kfold)
        pick_1se = best if d.mean() > se else vo
        lite = [c for c in cands if c[1] == 1.0 and c[0] in BASE]
        pick_lite = max(lite, key=lambda c: (means[c], c == vo))
        w = stack_weights(np.column_stack([oof[c] for c in cands]))
        p_stack = sum(wi * full[c] for wi, c in zip(w, cands))
        acc_stack = float((p_stack.argmax(1) == yt).mean())
        top = sorted(zip(w, cands), reverse=True)[:3]
        temps = {c: fit_temp(oofP[c], ypool) for c in cands}
        wc = stack_weights(np.column_stack([temper(oofP[c], temps[c])[np.arange(len(pool)), ypool] for c in cands]))
        p_cal = sum(wi * temper(full[c], temps[c]) for wi, c in zip(wc, cands))
        acc_cal = float((p_cal.argmax(1) == yt).mean())
        top_c = sorted(zip(wc, cands), reverse=True)[:3]

        base = dict(learner=kind, noise_type=nt, noise=nz, seed=s, rho=rho, n_ver=int(ver.sum()))
        for (m, lam), a_ in acc.items():
            rows.append(dict(base, method=m if lam == 1.0 else f"{m}@{lam}", acc=a_, cv_acc=means[(m, lam)]))
        rows.append(dict(base, method="vms_max", acc=acc[best], pick=f"{best[0]}@{best[1]}"))
        rows.append(dict(base, method="vms_1se", acc=acc[pick_1se], pick=f"{pick_1se[0]}@{pick_1se[1]}"))
        rows.append(dict(base, method="vms_lite", acc=acc[pick_lite], pick=f"{pick_lite[0]}@{pick_lite[1]}"))
        rows.append(dict(base, method="vms_stack", acc=acc_stack,
                         pick=";".join(f"{c[0]}@{c[1]}:{wi:.2f}" for wi, c in top)))
        rows.append(dict(base, method="vms_stack_cal", acc=acc_cal,
                         pick=";".join(f"{c[0]}@{c[1]}:{wi:.2f}(T{temps[c]:.2f})" for wi, c in top_c)))
        rows.append(dict(base, method="oracle_select", acc=max(acc.values())))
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
    ap.add_argument("--kfold", type=int, default=5)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--cache", default="results/v2_synth_k4/cache")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    texts = set()
    for s in range(a.seed_start, a.seed_start + a.seeds):
        b = make_benchmark(seed=1000 + s, noise=0.4, noise_type="context", verify_rate=0.1, n_labels=a.n_labels)
        texts |= set(b["seed"].text) | set(b["adapt"].text) | set(b["test"].text)
    emb = {k: embed_texts(texts, k, a.cache) for k in a.learners if k != "tfidf"}
    conds = CONDS[:1] if a.smoke else CONDS
    jobs = [(k, nt, nz, s, a.n_labels, a.kfold) for k in a.learners for nt, nz in conds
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
