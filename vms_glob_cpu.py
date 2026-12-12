"""V10 experiments (post-review V9), synthetic grid, fresh seeds (default 80-99). Derived from vms_mech_cpu.py
(the frozen scripts vms3_cpu.py / vms_ablate_cpu.py / vms_mech_cpu.py are imported, never modified).

From ONE clean-pool K-fold pass and the same full-data test predictions, every (learner, cond, seed, rho) writes:

Reference rows: every candidate, vms_stack_cal (per-candidate T by each candidate's own OOF NLL, 41-point grid,
2000 EG steps; the registered method), vms_max (CV-tuned single rule), oracle_select.

Disentangling the "global temperature" effect (the V9 ablation abl_global_T differed from Stack-Cal in grid size,
EG steps AND criterion):
  g_T11_eg500       exact replica of abl_global_T: shared T on TEMPS[::4] (11 pts), weights by 500 EG steps per T,
                    T chosen by mixture OOF NLL, final weights = those of the chosen T
  g_T41_eg500       same, full 41-point grid
  g_T11_eg2000      11-point grid, 2000 EG steps per T
  g_T41_eg2000      41-point grid, 2000 EG steps per T
  g_T11_refit2000   T chosen as g_T11_eg500, then weights refit with 2000 EG steps
  pc_T11            per-candidate T by individual NLL (as Stack-Cal) but on the 11-point grid
  pc_mixnll         per-candidate T chosen by the MIXTURE OOF NLL: init = individual-NLL temps; 2 coordinate-descent
                    sweeps over all candidates, each trying TEMPS[::4] with weights refit by 500 EG steps; final
                    weights 2000 EG steps.  (Same criterion as global T, but per-candidate freedom.)

Stronger baselines (not in the stack library unless stated):
  glc_tuned         GLC with Creg in {0.3,1,3,10} x default chosen by OOF accuracy on the same folds
  glc_bag           mean probability of 5 GLC fits on bootstrap resamples of the adapt pool (rng 50_000+s+b)
  unif3_raw         uniform average of raw {glc, small_loss, coteach} probabilities
  unif3_cal         same, each member tempered with its Stack-Cal temperature
  stack_cal_glcbag  Stack-Cal with the glc candidate replaced by glc_bag
  stack_cal_plus    Stack-Cal on the library + glc_bag + the three extra-Creg GLC fits

Null cells for Stack-LTT (--ltt): condition `uninformative:1.0` replaces every feedback label by a uniform random
label (rng 60_000+s), independent of the truth, so feedback carries no information (verified labels stay correct).
With --ltt, the Stack-LTT block of vms_mech_cpu.py is run for holdout fractions 0.2/0.3/0.5, deploying the full-data
refit (ltt_full_h*) or the tested holdout-trained predictor (ltt_tested_h*); meta["ltt"] logs p, pass, accuracies.
`--no-extras` skips the GLC extras (faster null runs).

python vms_glob_cpu.py --learners bge_small bge_base tfidf --out results/glob_k4
python vms_glob_cpu.py --learners bge_small bge_base tfidf --n-labels 16 --cache results/v2_synth_k16/cache --out results/glob_k16
python vms_glob_cpu.py --learners bge_small bge_base tfidf --conds uninformative:1.0 context:0.2 --ltt --no-extras \
    --out results/lttnull_k4
"""
from __future__ import annotations

import argparse
import json
import os
import time
from multiprocessing import Pool

import numpy as np
import pandas as pd
from scipy.stats import binom

from breakeven_cpu import CONDS, EMB, embed_texts, featurize, fit, proba4, stack
from nrf import make_benchmark, observable_view
from nrf.glc import glc_fit, ptft_fit
from vms3_cpu import BASE, RHOS, TEMPS, candidates, stack_weights, temper, weights_for
from vms_mech_cpu import _init, calstack, fit_T, lexical_noise, mix  # noqa: F401  (frozen helpers)

T11 = TEMPS[::4]
CMULT = (0.3, 3.0, 10.0)  # extra GLC Creg multipliers (1.0 = the default glc candidate)
NBAG = 5


def uninformative(adapt, seed, n_labels):
    out = adapt.copy()
    out["y_fb"] = np.random.default_rng(60_000 + seed).integers(0, n_labels, len(out))
    return out


def _nll(q):
    return float(-np.log(np.clip(q, 1e-9, 1)).mean())


def true_cols(oofP, y, cands, temps):
    n = len(y)
    return np.column_stack([temper(oofP[c], temps[c])[np.arange(n), y] for c in cands])


def global_T(oofP, y, cands, grid, iters, refit=None):
    best = None
    for T in grid:
        tg = {c: T for c in cands}
        Pc = true_cols(oofP, y, cands, tg)
        w = stack_weights(Pc, iters=iters)
        nll = _nll(Pc @ w)
        if best is None or nll < best[0]:
            best = (nll, float(T), w)
    _, T, w = best
    if refit:
        w = stack_weights(true_cols(oofP, y, cands, {c: T for c in cands}), iters=refit)
    return {c: T for c in cands}, dict(zip(cands, w)), T


def pc_mixnll(oofP, y, cands, sweeps=2, grid=T11, iters=500):
    temps = {c: fit_T(oofP[c], y, TEMPS) for c in cands}
    cols = {c: temper(oofP[c], temps[c])[np.arange(len(y)), y] for c in cands}

    def score(cl):
        Pc = np.column_stack([cl[c] for c in cands])
        return _nll(Pc @ stack_weights(Pc, iters=iters))
    cur = score(cols)
    for _ in range(sweeps):
        for c in cands:
            for T in grid:
                trial = dict(cols)
                trial[c] = temper(oofP[c], T)[np.arange(len(y)), y]
                sc = score(trial)
                if sc < cur - 1e-9:
                    cur, cols, temps[c] = sc, trial, float(T)
    w = stack_weights(np.column_stack([cols[c] for c in cands]), iters=2000)
    return temps, dict(zip(cands, w))


def job(args):
    kind, nt, nz, s, n_labels, kfold, alpha, do_ltt, extras = args
    rows = []
    creg = 5.0 if kind == "tfidf" else 10.0
    cands = candidates()
    xkeys = ([("glcC", m) for m in CMULT] + [("glc_bag", 1.0)]) if extras else []
    allk = cands + xkeys
    vo, glc = ("verified_only", 1.0), ("glc", 1.0)
    for rho in RHOS:
        b = make_benchmark(seed=1000 + s, noise=nz if nt not in ("uninformative",) else 0.4,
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
            if extras:
                for mlt in CMULT:
                    out[("glcC", mlt)] = glc_fit(Xs_, ys_, Xa_, obs_, n_labels, creg * mlt).predict_proba(Xe)
                rb = np.random.default_rng(50_000 + s)
                acc_p = 0
                for _ in range(NBAG):
                    idx = rb.choice(Xa_.shape[0], Xa_.shape[0])
                    acc_p = acc_p + glc_fit(Xs_, ys_, Xa_[idx], obs_.iloc[idx].reset_index(drop=True), n_labels,
                                            creg).predict_proba(Xe)
                out[("glc_bag", 1.0)] = acc_p / NBAG
            return out

        def oof_pass(si, ai, rng):
            """Same fold construction as vms_mech_cpu.oof_pass (clean pool = seed rows si + verified adapt rows ai;
            verified rows outside ai belong to an outer holdout and are excluded from training)."""
            pool = [("s", i) for i in si] + [("a", i) for i in ai]
            fold = rng.permutation(len(pool)) % kfold
            oofP = {c: np.zeros((len(pool), n_labels)) for c in allk}
            ypool = np.zeros(len(pool), int)
            cvacc = {c: np.zeros(kfold) for c in allk}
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
                    cvacc[c][f] = (P[c].argmax(1) == ye).mean()
            return oofP, ypool, {c: v.mean() for c, v in cvacc.items()}

        full = probas(Xs, ys, Xa, obs, Xt)
        acc = {c: float((p.argmax(1) == yt).mean()) for c, p in full.items()}
        A = lambda P: float((P.argmax(1) == yt).mean())  # noqa: E731
        oofP, ypool, cvm = oof_pass(np.arange(len(ys)), np.flatnonzero(ver), np.random.default_rng(10_000 + s))
        res, meta = {}, {}
        temps, w = calstack(oofP, ypool, cands)
        res["vms_stack_cal"] = A(mix(full, temps, w))
        meta["temps"] = {f"{c[0]}@{c[1]}": temps[c] for c in cands}
        meta["w"] = {f"{c[0]}@{c[1]}": round(w[c], 4) for c in cands}
        bsel = max(cands, key=lambda c: (cvm[c], c == vo))
        res["vms_max"] = acc[bsel]
        # ---- global-T disentangling
        meta["gT"] = {}
        for name, grid, it, rf in [("g_T11_eg500", T11, 500, None), ("g_T41_eg500", TEMPS, 500, None),
                                   ("g_T11_eg2000", T11, 2000, None), ("g_T41_eg2000", TEMPS, 2000, None),
                                   ("g_T11_refit2000", T11, 500, 2000)]:
            tg, wg, T = global_T(oofP, ypool, cands, grid, it, rf)
            res[name] = A(mix(full, tg, wg))
            meta["gT"][name] = T
        t_, w_ = calstack(oofP, ypool, cands, grid=T11)
        res["pc_T11"] = A(mix(full, t_, w_))
        t_, w_ = pc_mixnll(oofP, ypool, cands)
        res["pc_mixnll"] = A(mix(full, t_, w_))
        meta["pc_mixnll_temps"] = {f"{c[0]}@{c[1]}": t_[c] for c in cands}
        meta["pc_mixnll_w"] = {f"{c[0]}@{c[1]}": round(w_[c], 4) for c in cands}
        # ---- stronger baselines
        u3 = [glc, ("small_loss", 1.0), ("coteach", 1.0)]
        res["unif3_raw"] = A(sum(full[c] for c in u3) / 3)
        res["unif3_cal"] = A(mix(full, temps, {c: 1 / 3 for c in u3}))
        if extras:
            copts = [(1.0, glc)] + [(m, ("glcC", m)) for m in CMULT]
            mbest, kbest = max(copts, key=lambda t: (cvm[t[1]], t[0] == 1.0))
            res["glc_tuned"] = acc[kbest]
            meta["glc_tuned_mult"] = mbest
            res["glc_bag"] = acc[("glc_bag", 1.0)]
            for name, lib in [("stack_cal_glcbag", [c for c in cands if c != glc] + [("glc_bag", 1.0)]),
                              ("stack_cal_plus", cands + xkeys)]:
                t_, w_ = calstack(oofP, ypool, lib)
                res[name] = A(mix(full, t_, w_))
        # ---- Stack-LTT (copied from vms_mech_cpu.py)
        if do_ltt:
            vi = np.flatnonzero(ver)
            meta["ltt"] = {}
            for h in (0.2, 0.3, 0.5):
                rng = np.random.default_rng(20_000 + s)
                hold_s = rng.random(len(ys)) < h
                hold_a = rng.random(len(vi)) < h
                si, ai = np.flatnonzero(~hold_s), vi[~hold_a]
                hs, ha = np.flatnonzero(hold_s), vi[hold_a]
                oofP2, y2, _ = oof_pass(si, ai, np.random.default_rng(30_000 + s))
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
                wins, losses = int((cst & ~cvo).sum()), int((~cst & cvo).sum())
                p = binom.sf(wins - 1, wins + losses, 0.5) if wins + losses > 0 else 1.0
                passed = bool(p <= alpha)
                tested_stack, tested_vo = A(mix(Pts, t2, w2)), A(Pts[vo])
                res[f"ltt_full_h{h}"] = res["vms_stack_cal"] if passed else acc[vo]
                res[f"ltt_tested_h{h}"] = tested_stack if passed else tested_vo
                meta["ltt"][str(h)] = dict(p=float(p), passed=passed, n_hold=int(nh), wins=wins, losses=losses,
                                           tested_stack=tested_stack, tested_vo=tested_vo,
                                           full_stack=res["vms_stack_cal"], full_vo=acc[vo])

        base = dict(learner=kind, noise_type=nt, noise=nz, seed=s, rho=rho, n_ver=int(ver.sum()),
                    realized_noise=float((adapt.y_fb != adapt.y_true).mean()))
        for (m, lam), a_ in acc.items():
            if (m, lam) in xkeys:
                continue
            rows.append(dict(base, method=m if lam == 1.0 else f"{m}@{lam}", acc=a_, cv_acc=cvm[(m, lam)]))
        for k, v in res.items():
            rows.append(dict(base, method=k, acc=v, meta=json.dumps(meta) if k == "vms_stack_cal" else None))
        rows.append(dict(base, method="oracle_select", acc=max(acc[c] for c in cands)))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--learners", nargs="+", default=["bge_small", "bge_base", "tfidf"])
    ap.add_argument("--conds", nargs="+", default=None, help="e.g. uninformative:1.0 lexical:0.4 (default: CONDS)")
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--seed-start", type=int, default=80)
    ap.add_argument("--n-labels", type=int, default=4)
    ap.add_argument("--kfold", type=int, default=5)
    ap.add_argument("--alpha", type=float, default=0.1)
    ap.add_argument("--ltt", action="store_true")
    ap.add_argument("--no-extras", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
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
    emb = {k: embed_texts(texts, k, a.cache) for k in a.learners if k != "tfidf"}
    jobs = [(k, nt, nz, s, a.n_labels, a.kfold, a.alpha, a.ltt, not a.no_extras) for k in a.learners
            for nt, nz in conds for s in seeds]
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
