"""Mechanism tests + LTT redesign (derived from vms_ablate_cpu.py). Adds: mech_wvote (stack_cal weights on hard votes),
mech_topk_cv (uniform calibrated average of the 3 best-CV candidates), mech_topk_vote, mech_accstack (weights chosen to
maximise OOF accuracy, local Dirichlet search from the stack_cal weights), mech_shrinkw (0.8 w + 0.2 uniform);
Stack-LTT for holdout fractions 0.2/0.3/0.5 deploying either the full-data refit (ltt_full_h*) or the tested
holdout-trained predictor itself (ltt_tested_h*); false-switch statistics in meta.

Original docstring: Ablations of VMS-Stack-Cal (synthetic) + Stack-LTT + an instance-dependent ("lexical") noise generator.

One clean-pool K-fold pass produces out-of-fold (OOF) class distributions for every candidate; all aggregators are then
computed from the same OOF predictions and the same full-data test predictions:
  vms_stack            log-loss stacking, no calibration
  vms_stack_cal        per-candidate temperature + stacking (the method)
  abl_uniform_cal      uniform average of temperature-scaled candidates
  abl_global_T         one shared temperature (chosen with weights refit per T, min OOF NLL of the mixture)
  abl_noglc            stack_cal with GLC removed from the library
  abl_base_only        stack_cal on the 8 base rules only (no lambda variants, no GLC, no ptft)
  abl_top3             stack_cal weights refit on the 3 largest-weight members
  abl_coarseT          temperature grid logspace(-1,1,9)
  abl_eg200            200 exponentiated-gradient steps instead of 2000
  vms_max              CV-tuned single rule (argmax CV accuracy)
  stack_ltt            certified fallback: split the clean pool (holdout 30%); fit Stack-Cal with an inner K-fold on
                       the training part; one-sided exact sign test on discordant holdout pairs vs verified-only at
                       level alpha; deploy full-data Stack-Cal if rejected, verified-only otherwise.
Temperatures and weights of every run are logged (column `meta`, JSON) for histograms.

Lexical noise (--conds lexical:0.4 ...): each word w has difficulty d_w ~ Beta(0.5, 2) (seeded); an item's error
probability is noise * mean_w d_w / E[d] (clipped at .95); when wrong, the feedback label is a fixed confusion chosen by
hash(hardest word, true label). Noise therefore depends on query wording, not on (source, domain), and is not
class-conditional.

python vms_ablate_cpu.py --learners bge_small tfidf --seeds 20 --out results/abl_k4
"""
from __future__ import annotations

import argparse
import json
import os
import time
import zlib
from multiprocessing import Pool

import numpy as np
import pandas as pd
from scipy.stats import binom

from breakeven_cpu import CONDS, EMB, embed_texts, featurize, fit, proba4, stack
from nrf import make_benchmark, observable_view
from nrf.glc import glc_fit, ptft_fit
from vms3_cpu import BASE, RHOS, TEMPS, candidates, stack_weights, temper, weights_for


def lexical_noise(adapt, seed, noise, n_labels):
    rng = np.random.default_rng(777_000 + seed)
    words = sorted({w for t in adapt.text for w in t.lower().split()})
    d = dict(zip(words, rng.beta(0.5, 2.0, size=len(words))))
    mean_d = 0.5 / 2.5
    y = adapt.y_true.to_numpy().copy()
    for i, t in enumerate(adapt.text):
        ws = t.lower().split()
        ds = np.array([d[w] for w in ws])
        p = min(0.95, noise * ds.mean() / mean_d)
        if rng.random() < p:
            hard = ws[int(ds.argmax())]
            choices = [u for u in range(n_labels) if u != y[i]]
            y[i] = choices[zlib.crc32(f"{hard}|{y[i]}".encode()) % len(choices)]
    out = adapt.copy()
    out["y_fb"] = y
    return out


def fit_T(P, y, grid):
    nll = [-np.log(np.clip(temper(P, T)[np.arange(len(y)), y], 1e-9, 1)).mean() for T in grid]
    return float(grid[int(np.argmin(nll))])


def calstack(oofP, y, cands, grid=TEMPS, iters=2000):
    temps = {c: fit_T(oofP[c], y, grid) for c in cands}
    w = stack_weights(np.column_stack([temper(oofP[c], temps[c])[np.arange(len(y)), y] for c in cands]), iters=iters)
    return temps, dict(zip(cands, w))


def mix(Pfull, temps, w):
    return sum(wi * temper(Pfull[c], temps[c]) for c, wi in w.items() if wi > 0)


def job(args):
    kind, nt, nz, s, n_labels, kfold, holdout, alpha = args
    rows = []
    creg = 5.0 if kind == "tfidf" else 10.0
    cands = candidates()
    for rho in RHOS:
        b = make_benchmark(seed=1000 + s, noise=nz, noise_type="context" if nt == "lexical" else nt,
                           verify_rate=rho, n_labels=n_labels)
        seed_df, adapt, test = b["seed"], b["adapt"], b["test"]
        if nt == "lexical":
            adapt = lexical_noise(adapt, s, nz, n_labels)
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

        def oof_pass(si, ai, rng):
            """K-fold over the clean pool restricted to seed rows si and verified adapt rows ai (index arrays).
            Training for each fold = all seed rows in si minus held-out + all adapt rows except held-out verified
            ones and except verified rows outside ai (those belong to an outer holdout and must not be used)."""
            pool = [("s", i) for i in si] + [("a", i) for i in ai]
            fold = rng.permutation(len(pool)) % kfold
            oofP = {c: np.zeros((len(pool), n_labels)) for c in cands}
            ypool = np.zeros(len(pool), int)
            cvacc = {c: np.zeros(kfold) for c in cands}
            excluded_a = np.setdiff1d(np.flatnonzero(ver), ai)  # outer-holdout verified rows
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
                    cvacc[c][f] = (P[c].argmax(1) == ye).mean()
            return oofP, ypool, {c: v.mean() for c, v in cvacc.items()}

        full = probas(Xs, ys, Xa, obs, Xt)
        acc = {c: float((p.argmax(1) == yt).mean()) for c, p in full.items()}
        A = lambda P: float((P.argmax(1) == yt).mean())  # noqa: E731
        oofP, ypool, cvm = oof_pass(np.arange(len(ys)), np.flatnonzero(ver), np.random.default_rng(10_000 + s))
        n = len(ypool)
        res, meta = {}, {}
        # uncalibrated stack
        w0 = stack_weights(np.column_stack([oofP[c][np.arange(n), ypool] for c in cands]))
        res["vms_stack"] = A(sum(wi * full[c] for wi, c in zip(w0, cands)))
        temps, w = calstack(oofP, ypool, cands)
        res["vms_stack_cal"] = A(mix(full, temps, w))
        meta["temps"] = {f"{c[0]}@{c[1]}": temps[c] for c in cands}
        meta["w"] = {f"{c[0]}@{c[1]}": round(w[c], 4) for c in cands}
        res["abl_uniform_cal"] = A(mix(full, temps, {c: 1 / len(cands) for c in cands}))
        best = None
        for T in TEMPS[::4]:
            tg = {c: T for c in cands}
            wg = stack_weights(np.column_stack([temper(oofP[c], T)[np.arange(n), ypool] for c in cands]), iters=500)
            q = sum(wi * temper(oofP[c], T)[np.arange(n), ypool] for wi, c in zip(wg, cands))
            nll = -np.log(np.clip(q, 1e-9, 1)).mean()
            if best is None or nll < best[0]:
                best = (nll, tg, dict(zip(cands, wg)))
        res["abl_global_T"] = A(mix(full, best[1], best[2]))
        meta["global_T"] = list(best[1].values())[0]
        for name, lib in [("abl_noglc", [c for c in cands if c[0] != "glc"]),
                          ("abl_base_only", [c for c in cands if c[1] == 1.0 and c[0] in BASE])]:
            t_, w_ = calstack(oofP, ypool, lib)
            res[name] = A(mix(full, t_, w_))
        top3 = [c for c, _ in sorted(w.items(), key=lambda x: -x[1])[:3]]
        t_, w_ = calstack(oofP, ypool, top3)
        res["abl_top3"] = A(mix(full, t_, w_))
        t_, w_ = calstack(oofP, ypool, cands, grid=np.logspace(-1, 1, 9))
        res["abl_coarseT"] = A(mix(full, t_, w_))
        t_, w_ = calstack(oofP, ypool, cands, iters=200)
        res["abl_eg200"] = A(mix(full, t_, w_))
        vo = ("verified_only", 1.0)
        bsel = max(cands, key=lambda c: (cvm[c], c == vo))
        res["vms_max"] = acc[bsel]
        # ---- mechanism tests (same OOF predictions)
        oneh = lambda P: np.eye(n_labels)[P.argmax(1)]  # noqa: E731
        res["mech_wvote"] = A(sum(w[c] * oneh(full[c]) for c in cands) + 1e-9 * full[bsel])
        topcv = sorted(cands, key=lambda c: -cvm[c])[:3]
        res["mech_topk_cv"] = A(mix(full, temps, {c: 1 / 3 for c in topcv}))
        res["mech_topk_vote"] = A(sum(oneh(full[c]) for c in topcv) + 1e-6 * full[topcv[0]])
        Pt = {c: temper(oofP[c], temps[c]) for c in cands}
        def oof_acc(wd):
            q = sum(wd[c] * Pt[c] for c in cands)
            return (q.argmax(1) == ypool).mean(), -np.log(np.clip(q[np.arange(n), ypool], 1e-9, 1)).mean()
        rs = np.random.default_rng(40_000 + s)
        wv = np.array([w[c] for c in cands])
        best_w, best_sc = wv, oof_acc(w)
        best_sc = (best_sc[0], -best_sc[1])
        for _ in range(300):
            cand_w = rs.dirichlet(1 + 50 * best_w)
            a_, l_ = oof_acc(dict(zip(cands, cand_w)))
            if (a_, -l_) > best_sc:
                best_w, best_sc = cand_w, (a_, -l_)
        res["mech_accstack"] = A(mix(full, temps, dict(zip(cands, best_w))))
        res["mech_shrinkw"] = A(mix(full, temps, {c: 0.8 * w[c] + 0.2 / len(cands) for c in cands}))

        # ---- Stack-LTT, holdout fractions; deploy full refit or the tested predictor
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
            meta["ltt"][str(h)] = dict(p=float(p), passed=passed, n_hold=int(nh), tested_stack=tested_stack,
                                       tested_vo=tested_vo, full_stack=res["vms_stack_cal"], full_vo=acc[vo])
        res["stack_ltt"] = res["ltt_full_h0.3"]

        base = dict(learner=kind, noise_type=nt, noise=nz, seed=s, rho=rho, n_ver=int(ver.sum()),
                    realized_noise=float((adapt.y_fb != adapt.y_true).mean()))
        for (m, lam), a_ in acc.items():
            rows.append(dict(base, method=m if lam == 1.0 else f"{m}@{lam}", acc=a_, cv_acc=cvm[(m, lam)]))
        for k, v in res.items():
            rows.append(dict(base, method=k, acc=v, meta=json.dumps(meta) if k == "vms_stack_cal" else None))
        rows.append(dict(base, method="oracle_select", acc=max(acc.values())))
    return rows


def _init(emb):
    EMB.update(emb)
    os.environ["OMP_NUM_THREADS"] = "1"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--learners", nargs="+", default=["bge_small", "tfidf"])
    ap.add_argument("--conds", nargs="+", default=None, help="e.g. lexical:0.4 lexical:0.2 (default: CONDS)")
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--seed-start", type=int, default=60)
    ap.add_argument("--n-labels", type=int, default=4)
    ap.add_argument("--kfold", type=int, default=5)
    ap.add_argument("--holdout", type=float, default=0.3)
    ap.add_argument("--alpha", type=float, default=0.1)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--cache", default="results/v2_synth_k4/cache")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    conds = [(c.split(":")[0], float(c.split(":")[1])) for c in a.conds] if a.conds else CONDS
    if a.smoke:
        conds = conds[:1]
    texts = set()
    for s in range(a.seed_start, a.seed_start + a.seeds):
        b = make_benchmark(seed=1000 + s, noise=0.4, noise_type="context", verify_rate=0.1, n_labels=a.n_labels)
        texts |= set(b["seed"].text) | set(b["adapt"].text) | set(b["test"].text)
    emb = {k: embed_texts(texts, k, a.cache) for k in a.learners if k != "tfidf"}
    jobs = [(k, nt, nz, s, a.n_labels, a.kfold, a.holdout, a.alpha) for k in a.learners for nt, nz in conds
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
