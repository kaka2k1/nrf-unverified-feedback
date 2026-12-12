"""V11 review controls, round 2 (post Q1 review 2026-12-09). Same benchmark, candidates, folds and seeds (80-99) as
vms_ctrl_cpu.py / vms_glob_cpu.py, so vms_stack_cal / glc / verified_only rows reproduce them exactly.
Rows added per (learner, cond, seed, rho):

  logpool_M          M-parameter stacker: log-linear pooling P ~ exp(sum_m a_m log p_m), a_m >= 0, fitted by
                     L-BFGS-B on the clean OOF pool NLL (Stack-Cal temperatures; one weight per candidate)
  logit_stack_wide   the KM-feature multinomial logistic stacker of vms_ctrl_cpu.py with C from
                     {1e-4,1e-3,1e-2,1e-1,1} by 3-fold CV (stronger regularization grid)
  gce_q{q}_C{c}      GCE softmax regression, q in {0.3,0.5,0.7,0.9} x C-multiplier {0.3,1,3}
  gce_oracle         best of that 12-point grid ON TEST (oracle upper bound for any GCE tuning)
  l2rw               Learning to Reweight (Ren et al. 2018) for the linear softmax learner: full-batch gradient
                     descent from zero (500 steps); at each step unverified items get weight max(0, <grad_i,
                     grad_clean>) from a one-step look-ahead on the clean seed+verified loss, normalized to sum 1
  l2rw_uniform       same optimizer with uniform weights 1/n_u (sanity check; total unverified weight equals the mean
                     clean loss weight, so it down-weights feedback relative to the naive learner)
  unif_all_cal       uniform average of ALL library candidates with Stack-Cal temperatures (blind comparator)
  unif_all_raw       uniform average of all library candidates, untempered

Learner tfidf_sv = tfidf whose vocabulary is fitted on SEED text only (default tfidf uses seed + adaptation text), to
test whether the uninformative-feedback gain over VO comes from adaptation-pool vocabulary.

python vms_ctrl2_cpu.py --n-labels 4 --out results/ctrl2_k4
python vms_ctrl2_cpu.py --n-labels 16 --cache results/v2_synth_k16/cache --out results/ctrl2_k16
python vms_ctrl2_cpu.py --learners tfidf tfidf_sv --conds uninformative:1.0 --n-labels 16 --out results/ctrl2_sv_k16
"""
from __future__ import annotations

import argparse
import os
import time
import warnings
from multiprocessing import Pool

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold

from breakeven_cpu import CONDS, featurize, fit, proba4, stack
from nrf import make_benchmark, observable_view
from nrf.glc import glc_fit, ptft_fit
from vms3_cpu import RHOS, candidates, temper, weights_for
from vms_ctrl_cpu import GCE, _softmax, cached_or_embed
from vms_glob_cpu import uninformative
from vms_mech_cpu import _init, calstack, lexical_noise, mix

GCE_Q = (0.3, 0.5, 0.7, 0.9)
GCE_CM = (0.3, 1.0, 3.0)
L2RW_STEPS = 500


def logpool_M(oofP, y, cands, temps, full):
    L = np.stack([np.log(np.clip(temper(oofP[c], temps[c]), 1e-9, 1)) for c in cands])   # M x n x K
    Lf = np.stack([np.log(np.clip(temper(full[c], temps[c]), 1e-9, 1)) for c in cands])
    n = len(y)
    M = len(cands)

    def f(a):
        Z = np.tensordot(a, L, 1)
        Z = Z - Z.max(1, keepdims=True)
        lse = np.log(np.exp(Z).sum(1))
        P = np.exp(Z - lse[:, None])
        nll = (lse - Z[np.arange(n), y]).mean()
        # d nll / d a_m = mean_i ( sum_k P_ik L_mik - L_m,i,y_i )
        g = (np.einsum("mik,ik->m", L, P) - L[:, np.arange(n), y].sum(1)) / n
        return nll, g
    r = minimize(f, np.full(M, 1.0 / M), jac=True, method="L-BFGS-B", bounds=[(0, None)] * M)
    return _softmax(np.tensordot(r.x, Lf, 1)), r.x


def logit_stack_wide(oofP, y, cands, temps, full, K):
    def feats(P):
        return np.column_stack([np.log(np.clip(temper(P[c], temps[c]), 1e-9, 1)) for c in cands])
    Xo, Xf = feats(oofP), feats(full)
    best_c = 0.1
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            skf = StratifiedKFold(3, shuffle=True, random_state=0)
            sc = {}
            for c in (1e-4, 1e-3, 1e-2, 1e-1, 1.0):
                accs = []
                for tr, te in skf.split(Xo, y):
                    m = LogisticRegression(C=c, max_iter=2000).fit(Xo[tr], y[tr])
                    accs.append((m.predict(Xo[te]) == y[te]).mean())
                sc[c] = np.mean(accs)
            best_c = max(sc, key=lambda c: (sc[c], -c))
        except ValueError:
            pass
        m = LogisticRegression(C=best_c, max_iter=2000).fit(Xo, y)
    P = np.zeros((Xf.shape[0], K))
    P[:, m.classes_] = m.predict_proba(Xf)
    return P, best_c


def l2rw_gd(Xs, ys, Xa, obs, K, C, steps=L2RW_STEPS, lr=1.0, reweight=True):
    """Learning to Reweight (Ren et al., 2018) for a linear softmax model, full-batch gradient descent from zero.
    At every step each unverified item's weight is max(0, <grad of its feedback-label loss, grad of the mean clean
    loss>) (one-step look-ahead on the clean seed+verified set), normalized to sum 1; the step then descends
    mean clean loss + weighted unverified loss + L2 (lambda = 1/(C n), matching LogisticRegression(C)).
    reweight=False uses uniform weights 1/n_u (optimizer sanity check, should approach the naive learner)."""
    ver = obs.verified.to_numpy().astype(bool)
    yv, yf = obs.y_ver.to_numpy(), obs.y_fb.to_numpy()
    Xc, yc = stack(Xs, Xa[ver]), np.r_[ys, yv[ver]]
    ui = np.flatnonzero(~ver)
    Xu, yu = Xa[ui], yf[ui]
    nc, nu, d = len(yc), len(ui), Xc.shape[1]
    Yc = np.eye(K)[yc]
    Yu = np.eye(K)[yu] if nu else np.zeros((0, K))
    lam = 1.0 / (C * (nc + nu))
    W, b = np.zeros((d, K)), np.zeros(K)
    kept = []
    for _ in range(steps):
        Rc = _softmax(np.asarray(Xc @ W) + b) - Yc
        GcW, Gcb = np.asarray(Xc.T @ Rc) / nc, Rc.mean(0)
        if nu:
            Ru = _softmax(np.asarray(Xu @ W) + b) - Yu
            if reweight:
                eps = np.maximum(0.0, (np.asarray(Xu @ GcW) * Ru).sum(1) + Ru @ Gcb)
                tot = eps.sum()
                eps = eps / tot if tot > 0 else eps
                kept.append(float((eps > 0).mean()))
            else:
                eps = np.full(nu, 1.0 / nu)
            GuW, Gub = np.asarray(Xu.T @ (Ru * eps[:, None])), (Ru * eps[:, None]).sum(0)
        else:
            GuW, Gub = 0.0, 0.0
        W -= lr * (GcW + GuW + lam * W)
        b -= lr * (Gcb + Gub)
    return (lambda X: _softmax(np.asarray(X @ W) + b)), (float(np.mean(kept)) if kept else 0.0)


def job(args):
    kind0, nt, nz, s, n_labels, kfold = args
    kind = "tfidf" if kind0 == "tfidf_sv" else kind0
    rows = []
    creg = 5.0 if kind == "tfidf" else 10.0
    cands = candidates()
    vo, glc = ("verified_only", 1.0), ("glc", 1.0)
    for rho in RHOS:
        b = make_benchmark(seed=1000 + s, noise=nz if nt != "uninformative" else 0.4,
                           noise_type="context" if nt in ("lexical", "uninformative") else nt,
                           verify_rate=rho, n_labels=n_labels)
        seed_df, adapt, test = b["seed"], b["adapt"], b["test"]
        if nt == "lexical":
            adapt = lexical_noise(adapt, s, nz, n_labels)
        elif nt == "uninformative":
            adapt = uninformative(adapt, s, n_labels)
        obs = observable_view(adapt).reset_index(drop=True)
        if kind0 == "tfidf_sv":
            vec = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, min_df=1).fit(seed_df.text)
            Xs, Xa, Xt = vec.transform(seed_df.text), vec.transform(adapt.text), vec.transform(test.text)
        else:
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

        def oof_pass(si, ai, rng):
            pool = [("s", i) for i in si] + [("a", i) for i in ai]
            fold = rng.permutation(len(pool)) % kfold
            oofP = {c: np.zeros((len(pool), n_labels)) for c in cands}
            ypool = np.zeros(len(pool), int)
            excluded_a = np.setdiff1d(np.flatnonzero(ver), ai)
            for f in range(kfold):
                pos = np.flatnonzero(fold == f)
                hs = np.array([pool[p][1] for p in pos if pool[p][0] == "s"], int)
                ha = np.array([pool[p][1] for p in pos if pool[p][0] == "a"], int)
                ks = np.setdiff1d(si, hs)
                ka = np.setdiff1d(np.arange(len(obs)), np.r_[ha, excluded_a])
                Xe = stack(Xs[hs], Xa[ha]) if len(ha) else Xs[hs]
                ye = np.r_[ys[hs], obs.y_ver.to_numpy()[ha]]
                P = probas(Xs[ks], ys[ks], Xa[ka], obs.iloc[ka].reset_index(drop=True), Xe)
                ypool[pos] = ye
                for c in cands:
                    oofP[c][pos] = P[c]
            return oofP, ypool

        full = probas(Xs, ys, Xa, obs, Xt)
        acc = {c: float((p.argmax(1) == yt).mean()) for c, p in full.items()}
        A = lambda P: float((P.argmax(1) == yt).mean())  # noqa: E731
        oofP, ypool = oof_pass(np.arange(len(ys)), np.flatnonzero(ver), np.random.default_rng(10_000 + s))
        res = {}
        temps, w = calstack(oofP, ypool, cands)
        res["vms_stack_cal"] = A(mix(full, temps, w))
        res["glc"], res["verified_only"] = acc[glc], acc[vo]
        Pm, _ = logpool_M(oofP, ypool, cands, temps, full)
        res["logpool_M"] = A(Pm)
        Pw, cw = logit_stack_wide(oofP, ypool, cands, temps, full, n_labels)
        res["logit_stack_wide"] = A(Pw)
        res["unif_all_cal"] = A(mix(full, temps, {c: 1 / len(cands) for c in cands}))
        res["unif_all_raw"] = A(sum(full[c] for c in cands) / len(cands))
        ylab = np.where(ver, obs.y_ver.to_numpy(), obs.y_fb.to_numpy())
        Xsa = stack(Xs, Xa)
        gacc = {}
        for q in GCE_Q:
            for cm in GCE_CM:
                gacc[(q, cm)] = A(GCE(n_labels, creg * cm, q=q).fit(Xsa, np.r_[ys, ylab]).predict_proba(Xt))
                res[f"gce_q{q:g}_C{cm:g}"] = gacc[(q, cm)]
        res["gce_oracle"] = max(gacc.values())
        pl, frac = l2rw_gd(Xs, ys, Xa, obs, n_labels, creg)
        res["l2rw"] = A(pl(Xt))
        pu, _ = l2rw_gd(Xs, ys, Xa, obs, n_labels, creg, reweight=False)
        res["l2rw_uniform"] = A(pu(Xt))
        base = dict(learner=kind0, noise_type=nt, noise=nz, seed=s, rho=rho, n_ver=int(ver.sum()),
                    realized_noise=float((adapt.y_fb != adapt.y_true).mean()))
        for k, v in res.items():
            rows.append(dict(base, method=k, acc=v,
                             meta=f'{{"logit_wide_C": {cw}, "l2rw_kept": {frac:.4f}}}' if k == "vms_stack_cal" else None))
        rows.append(dict(base, method="oracle_select", acc=max(acc[c] for c in cands)))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--learners", nargs="+", default=["bge_small", "bge_base", "tfidf"])
    ap.add_argument("--conds", nargs="+", default=None)
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--seed-start", type=int, default=80)
    ap.add_argument("--n-labels", type=int, default=4)
    ap.add_argument("--kfold", type=int, default=5)
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--cache", default="results/v2_synth_k4/cache")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    conds = [(c.split(":")[0], float(c.split(":")[1])) for c in a.conds] if a.conds else CONDS
    seeds = range(a.seed_start, a.seed_start + (1 if a.smoke else a.seeds))
    if a.smoke:
        conds = conds[:1]
    texts = set()
    for s in seeds:
        b = make_benchmark(seed=1000 + s, noise=0.4, noise_type="context", verify_rate=0.1, n_labels=a.n_labels)
        texts |= set(b["seed"].text) | set(b["adapt"].text) | set(b["test"].text)
    emb = {k: cached_or_embed(texts, k, a.cache) for k in a.learners if not k.startswith("tfidf")}
    jobs = [(k, nt, nz, s, a.n_labels, a.kfold) for k in a.learners for nt, nz in conds for s in seeds]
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
