"""V10 review controls (post-review V10). Same benchmark, candidates, folds and seeds (default 80-99) as vms_glob_cpu.py,
so vms_stack_cal / glc rows reproduce glob_* exactly. Rows added per (learner, cond, seed, rho):

  glc_C0.3 / glc_C3 / glc_C10   GLC with Creg multiplied by 0.3 / 3 / 10 (glc = x1)
  glc_oracleC        best of the four GLC Creg values ON TEST (oracle upper bound for any C-tuning of GLC)
  glc_bag2           proper bagged GLC: verified adapt rows kept once (never resampled), only UNVERIFIED rows
                     bootstrapped, 5 bags (rng 70_000+s), mean probability
  gce                generalized cross-entropy (Zhang & Sabuncu 2018, q=0.7) softmax regression on seed + adapt
                     (verified label where available, else feedback), same features and L2 scale as the base
                     learners (objective C*sum loss + 0.5||W||^2), L-BFGS from the cross-entropy solution
  g_indiv            ONE shared temperature chosen by the pooled INDIVIDUAL candidate NLL (sum over candidates),
                     weights 2000 EG steps -- the missing cell of the global-T factorial (tying without the
                     mixture-NLL criterion)
  g_T41_eg2000       shared T chosen by mixture NLL (reference, as in vms_glob_cpu.py)
  logit_stack        multinomial logistic meta-learner on concatenated log tempered OOF probabilities (Stack-Cal
                     temperatures), C chosen from {0.01,0.1,1} by 3-fold CV on the OOF pool (fallback C=0.1)
  unif3_cal          uniform average of tempered {glc, small_loss, coteach} (reference)

With --ltt (holdout h=0.3 only): Stack-LTT as in vms_mech_cpu.py (ltt_full_h0.3, ltt_tested_h0.3) plus a PLACEBO
test: on the same holdout, each item's (Stack-Cal, VO) correctness pair is randomly swapped (rng 80_000+s), so the
two "predictors" have identical expected accuracy by construction (an exact null); meta["placebo"] logs its p-value
and pass flag (pass rate should be <= alpha).

python vms_ctrl_cpu.py --learners bge_small bge_base tfidf --n-labels 4 --out results/ctrl_k4
python vms_ctrl_cpu.py --learners bge_small bge_base tfidf --n-labels 16 --cache results/v2_synth_k16/cache --out results/ctrl_k16
python vms_ctrl_cpu.py --learners bge_small bge_base tfidf --conds uninformative:1.0 context:0.4 --ltt --out results/ctrl_ltt_k4
"""
from __future__ import annotations

import argparse
import json
import os
import time
import warnings
from multiprocessing import Pool

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.sparse import issparse
from scipy.stats import binom
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold

from breakeven_cpu import CONDS, embed_texts, featurize, fit, proba4, stack
from nrf import make_benchmark, observable_view
from nrf.glc import glc_fit, ptft_fit
from vms3_cpu import RHOS, TEMPS, candidates, stack_weights, temper, weights_for
from vms_glob_cpu import global_T, true_cols, uninformative
from vms_mech_cpu import _init, calstack, lexical_noise, mix

CMULT = (0.3, 3.0, 10.0)
NBAG = 5


def _softmax(Z):
    Z = Z - Z.max(1, keepdims=True)
    E = np.exp(Z)
    return E / E.sum(1, keepdims=True)


class GCE:
    """Softmax regression with the generalized cross-entropy loss (1 - p_y^q)/q, objective C*sum + 0.5||W||^2."""

    def __init__(self, K, C, q=0.7):
        self.K, self.C, self.q = K, C, q

    def fit(self, X, y):
        n, d = X.shape
        K, q, C = self.K, self.q, self.C
        lr = LogisticRegression(C=C, max_iter=3000).fit(X, y)
        W0 = np.zeros((d, K))
        b0 = np.zeros(K)
        W0[:, lr.classes_] = lr.coef_.T if len(lr.classes_) > 2 else np.c_[-lr.coef_.T, lr.coef_.T]
        b0[lr.classes_] = lr.intercept_ if len(lr.classes_) > 2 else np.r_[-lr.intercept_, lr.intercept_]
        Y = np.zeros((n, K))
        Y[np.arange(n), y] = 1.0

        def f(theta):
            W = theta[: d * K].reshape(d, K)
            b = theta[d * K:]
            P = _softmax(np.asarray(X @ W) + b)
            py = np.clip(P[np.arange(n), y], 1e-12, 1)
            loss = ((1 - py ** q) / q).sum()
            G = -(py ** q)[:, None] * (Y - P)  # d/dz_k of (1-p_y^q)/q
            gW = C * np.asarray(X.T @ G) + W
            gb = C * G.sum(0)
            return C * loss + 0.5 * (W ** 2).sum(), np.r_[gW.ravel(), gb]
        r = minimize(f, np.r_[W0.ravel(), b0], jac=True, method="L-BFGS-B", options=dict(maxiter=2000))
        self.W, self.b = r.x[: d * K].reshape(d, K), r.x[d * K:]
        return self

    def predict_proba(self, X):
        return _softmax(np.asarray(X @ self.W) + self.b)


def logit_stack(oofP, y, cands, temps, full, K):
    def feats(P, n):
        return np.column_stack([np.log(np.clip(temper(P[c], temps[c]), 1e-9, 1)) for c in cands])
    Xo, Xf = feats(oofP, len(y)), feats(full, None)
    best_c = 0.1
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            skf = StratifiedKFold(3, shuffle=True, random_state=0)
            sc = {}
            for c in (0.01, 0.1, 1.0):
                accs = []
                for tr, te in skf.split(Xo, y):
                    m = LogisticRegression(C=c, max_iter=2000).fit(Xo[tr], y[tr])
                    accs.append((m.predict(Xo[te]) == y[te]).mean())
                sc[c] = np.mean(accs)
            best_c = max(sc, key=lambda c: (sc[c], -c))
        except ValueError:  # a class with < 3 members in the pool
            pass
        m = LogisticRegression(C=best_c, max_iter=2000).fit(Xo, y)
    P = np.zeros((Xf.shape[0], K))
    P[:, m.classes_] = m.predict_proba(Xf)
    return P, best_c


def job(args):
    kind, nt, nz, s, n_labels, kfold, alpha, do_ltt = args
    rows = []
    creg = 5.0 if kind == "tfidf" else 10.0
    cands = candidates()
    xkeys = [("glcC", m) for m in CMULT] + [("glc_bag2", 1.0), ("gce", 1.0)]
    allk = cands + xkeys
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
            for mlt in CMULT:
                out[("glcC", mlt)] = glc_fit(Xs_, ys_, Xa_, obs_, n_labels, creg * mlt).predict_proba(Xe)
            vi_, ui_ = np.flatnonzero(ver_), np.flatnonzero(~ver_)
            rb = np.random.default_rng(70_000 + s)
            acc_p = 0
            for _ in range(NBAG):
                idx = np.r_[vi_, rb.choice(ui_, len(ui_))] if len(ui_) else vi_
                acc_p = acc_p + glc_fit(Xs_, ys_, Xa_[idx], obs_.iloc[idx].reset_index(drop=True), n_labels,
                                        creg).predict_proba(Xe)
            out[("glc_bag2", 1.0)] = acc_p / NBAG
            ylab = np.where(ver_, obs_.y_ver.to_numpy(), obs_.y_fb.to_numpy())
            out[("gce", 1.0)] = GCE(n_labels, creg).fit(stack(Xs_, Xa_), np.r_[ys_, ylab]).predict_proba(Xe)
            return out

        def oof_pass(si, ai, rng):
            pool = [("s", i) for i in si] + [("a", i) for i in ai]
            fold = rng.permutation(len(pool)) % kfold
            oofP = {c: np.zeros((len(pool), n_labels)) for c in allk}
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
                for c in allk:
                    oofP[c][pos] = P[c]
            return oofP, ypool

        full = probas(Xs, ys, Xa, obs, Xt)
        acc = {c: float((p.argmax(1) == yt).mean()) for c, p in full.items()}
        A = lambda P: float((P.argmax(1) == yt).mean())  # noqa: E731
        oofP, ypool = oof_pass(np.arange(len(ys)), np.flatnonzero(ver), np.random.default_rng(10_000 + s))
        res, meta = {}, {}
        temps, w = calstack(oofP, ypool, cands)
        res["vms_stack_cal"] = A(mix(full, temps, w))
        for mlt in CMULT:
            res[f"glc_C{mlt:g}"] = acc[("glcC", mlt)]
        res["glc_oracleC"] = max([acc[glc]] + [acc[("glcC", m)] for m in CMULT])
        res["glc_bag2"] = acc[("glc_bag2", 1.0)]
        res["gce"] = acc[("gce", 1.0)]
        # shared T by pooled individual NLL
        n = len(ypool)
        tot = [sum(-np.log(np.clip(temper(oofP[c], T)[np.arange(n), ypool], 1e-9, 1)).mean() for c in cands)
               for T in TEMPS]
        Ti = float(TEMPS[int(np.argmin(tot))])
        ti = {c: Ti for c in cands}
        wi = stack_weights(true_cols(oofP, ypool, cands, ti), iters=2000)
        res["g_indiv"] = A(mix(full, ti, dict(zip(cands, wi))))
        tg, wg, Tg = global_T(oofP, ypool, cands, TEMPS, 2000)
        res["g_T41_eg2000"] = A(mix(full, tg, wg))
        meta.update(T_indiv=Ti, T_mix=Tg)
        Pl, cl = logit_stack(oofP, ypool, cands, temps, full, n_labels)
        res["logit_stack"] = A(Pl)
        meta["logit_C"] = cl
        u3 = [glc, ("small_loss", 1.0), ("coteach", 1.0)]
        res["unif3_cal"] = A(mix(full, temps, {c: 1 / 3 for c in u3}))
        if do_ltt:
            vi = np.flatnonzero(ver)
            h = 0.3
            rng = np.random.default_rng(20_000 + s)
            hold_s = rng.random(len(ys)) < h
            hold_a = rng.random(len(vi)) < h
            si, ai = np.flatnonzero(~hold_s), vi[~hold_a]
            hs, ha = np.flatnonzero(hold_s), vi[hold_a]
            oofP2, y2 = oof_pass(si, ai, np.random.default_rng(30_000 + s))
            t2, w2 = calstack(oofP2, y2, cands)
            ka = np.setdiff1d(np.arange(len(obs)), ha)
            Xe = stack(Xs[hs], Xa[ha]) if len(ha) else Xs[hs]
            ye = np.r_[ys[hs], obs.y_ver.to_numpy()[ha]]
            nh = len(ye)
            Pb = probas(Xs[si], ys[si], Xa[ka], obs.iloc[ka].reset_index(drop=True), stack(Xe, Xt))
            Ph = {c: P[:nh] for c, P in Pb.items()}
            Pts = {c: P[nh:] for c, P in Pb.items()}
            cst = mix(Ph, t2, w2).argmax(1) == ye
            cvo = Ph[vo].argmax(1) == ye

            def sign_p(a, b_):
                wins, losses = int((a & ~b_).sum()), int((~a & b_).sum())
                return (binom.sf(wins - 1, wins + losses, 0.5) if wins + losses > 0 else 1.0), wins, losses
            p, wn, ls = sign_p(cst, cvo)
            passed = bool(p <= alpha)
            swap = np.random.default_rng(80_000 + s).random(nh) < 0.5
            pa, pb = np.where(swap, cvo, cst), np.where(swap, cst, cvo)
            pp, pw, pl = sign_p(pa, pb)
            tested_stack, tested_vo = A(mix(Pts, t2, w2)), A(Pts[vo])
            res["ltt_full_h0.3"] = res["vms_stack_cal"] if passed else acc[vo]
            res["ltt_tested_h0.3"] = tested_stack if passed else tested_vo
            meta["ltt"] = dict(p=float(p), passed=passed, wins=wn, losses=ls, n_hold=int(nh),
                               tested_stack=tested_stack, tested_vo=tested_vo, full_stack=res["vms_stack_cal"],
                               full_vo=acc[vo])
            meta["placebo"] = dict(p=float(pp), passed=bool(pp <= alpha), wins=pw, losses=pl)
        base = dict(learner=kind, noise_type=nt, noise=nz, seed=s, rho=rho, n_ver=int(ver.sum()),
                    realized_noise=float((adapt.y_fb != adapt.y_true).mean()))
        for (m, lam), a_ in acc.items():
            if (m, lam) in xkeys:
                continue
            rows.append(dict(base, method=m if lam == 1.0 else f"{m}@{lam}", acc=a_))
        for k, v in res.items():
            rows.append(dict(base, method=k, acc=v, meta=json.dumps(meta) if k == "vms_stack_cal" else None))
        rows.append(dict(base, method="oracle_select", acc=max(acc[c] for c in cands)))
    return rows


def cached_or_embed(texts, name, cache_dir):
    """Load embeddings from the on-disk cache when it covers every text (no torch needed); else embed_texts."""
    path = os.path.join(cache_dir, f"emb_{name}.npz")
    if os.path.exists(path):
        z = np.load(path, allow_pickle=True)
        have = dict(zip(z["texts"].tolist(), z["emb"]))
        if set(texts) <= set(have):
            return have
    return embed_texts(texts, name, cache_dir)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--learners", nargs="+", default=["bge_small", "bge_base", "tfidf"])
    ap.add_argument("--conds", nargs="+", default=None)
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--seed-start", type=int, default=80)
    ap.add_argument("--n-labels", type=int, default=4)
    ap.add_argument("--kfold", type=int, default=5)
    ap.add_argument("--alpha", type=float, default=0.1)
    ap.add_argument("--ltt", action="store_true")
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
    emb = {k: cached_or_embed(texts, k, a.cache) for k in a.learners if k != "tfidf"}
    jobs = [(k, nt, nz, s, a.n_labels, a.kfold, a.alpha, a.ltt) for k in a.learners for nt, nz in conds for s in seeds]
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
