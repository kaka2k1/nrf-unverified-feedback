"""Shared clean-pool folds and candidate prediction for the V10 synthetic drivers."""
from __future__ import annotations

import os
import time
from multiprocessing import Pool

import numpy as np
import pandas as pd

from breakeven_cpu import CONDS, EMB, embed_texts, fit, proba4, stack
from nrf import make_benchmark
from nrf.glc import glc_fit, ptft_fit
from vms3_cpu import weights_for


def candidate_predictor(kind, n_labels, seed, candidates, creg):
    """Build the same set of candidate fits used by the mechanism driver."""
    def probas(Xs, ys, Xa, obs, Xe):
        ver = obs.verified.to_numpy().astype(bool)
        p_seed = proba4(fit(kind, Xs, ys), Xa, n_labels)

        def fit_score(tr, ytr, wtr, ev, yev):
            clf = fit(kind, stack(Xs, Xa[tr]), np.r_[ys, ytr], np.r_[np.ones(len(ys)), wtr])
            return proba4(clf, Xa[ev], n_labels)[np.arange(len(ev)), yev]

        output, cache = {}, {}
        for m, lam in candidates:
            if m == "glc":
                output[m, lam] = glc_fit(Xs, ys, Xa, obs, n_labels, creg).predict_proba(Xe)
                continue
            if m == "ptft":
                output[m, lam] = ptft_fit(Xs, ys, Xa, obs, n_labels, creg).predict_proba(Xe)
                continue
            if m not in cache:
                cache[m] = weights_for(m, obs, p_seed, fit_score, seed)
            labels, weights = cache[m]
            weights = np.where(ver, weights, lam * weights)
            keep = weights > 0
            clf = fit(kind, stack(Xs, Xa[keep]), np.r_[ys, labels[keep]], np.r_[np.ones(len(ys)), weights[keep]])
            output[m, lam] = proba4(clf, Xe, n_labels)
        return output
    return probas


def oof_pass(probas, Xs, ys, Xa, obs, si, ai, kfold, rng):
    """Hold out clean folds from the given seed and verified adapt index arrays."""
    pool = [("s", i) for i in si] + [("a", i) for i in ai]
    fold = rng.permutation(len(pool)) % kfold
    oof, cvacc = {}, {}
    labels = np.zeros(len(pool), dtype=int)
    excluded_a = np.setdiff1d(np.flatnonzero(obs.verified.to_numpy()), ai)
    for f in range(kfold):
        pos = np.flatnonzero(fold == f)
        hs = np.array([pool[p][1] for p in pos if pool[p][0] == "s"], dtype=int)
        ha = np.array([pool[p][1] for p in pos if pool[p][0] == "a"], dtype=int)
        ks = np.setdiff1d(si, hs)
        ka = np.setdiff1d(np.arange(len(obs)), np.r_[ha, excluded_a])
        Xe = stack(Xs[hs], Xa[ha]) if len(ha) else Xs[hs]
        ye = np.r_[ys[hs], obs.y_ver.to_numpy()[ha]]
        predictions = probas(Xs[ks], ys[ks], Xa[ka], obs.iloc[ka].reset_index(drop=True), Xe)
        labels[pos] = ye
        for c, p in predictions.items():
            if c not in oof:
                oof[c] = np.zeros((len(pool), p.shape[1]))
                cvacc[c] = np.zeros(kfold)
            oof[c][pos] = p
            cvacc[c][f] = (p.argmax(1) == ye).mean()
    return oof, labels, {c: scores.mean() for c, scores in cvacc.items()}


def add_synthetic_args(parser):
    parser.add_argument("--learners", nargs="+", default=["bge_small", "tfidf"])
    parser.add_argument("--conds", nargs="+", help="e.g. context:0.4 lexical:0.2")
    parser.add_argument("--seeds", type=int, default=20)
    parser.add_argument("--seed-start", type=int, default=80)
    parser.add_argument("--n-labels", type=int, choices=(4, 16), default=4)
    parser.add_argument("--kfold", type=int, default=5)
    parser.add_argument("--alpha", type=float, default=0.1)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--cache", default="results/v2_synth_k4/cache")
    parser.add_argument("--smoke", action="store_true", help="use the first condition only, as in vms_mech_cpu")
    parser.add_argument("--out", required=True)


def parse_conditions(parser, values, default=CONDS, allow_null=False):
    if not values:
        return default
    conditions = []
    for value in values:
        try:
            kind, noise = value.split(":")
            noise = float(noise)
        except ValueError:
            parser.error(f"invalid condition {value!r}, expected type:probability")
        if kind == "uninformative" and allow_null and noise == 1.0:
            conditions.append((kind, noise))
        elif kind in {"context", "source", "uniform", "lexical"} and 0 <= noise <= 1:
            conditions.append((kind, noise))
        else:
            parser.error(f"invalid condition {value!r}")
    return conditions


def _init(embeddings):
    EMB.update(embeddings)
    os.environ["OMP_NUM_THREADS"] = "1"


def run_synthetic(args, job, conditions, *job_options):
    os.makedirs(args.out, exist_ok=True)
    if args.smoke:
        conditions = conditions[:1]
    seeds = range(args.seed_start, args.seed_start + args.seeds)
    embedding_learners = [kind for kind in args.learners if kind != "tfidf"]
    texts = set()
    if embedding_learners:
        os.makedirs(args.cache, exist_ok=True)
        for s in seeds:
            b = make_benchmark(seed=1000 + s, noise=0.4, noise_type="context", verify_rate=0.1,
                               n_labels=args.n_labels)
            texts.update(b["seed"].text, b["adapt"].text, b["test"].text)
    embeddings = {kind: embed_texts(texts, kind, args.cache) for kind in embedding_learners}
    jobs = [(kind, nt, nz, s, args.n_labels, args.kfold, *job_options) for kind in args.learners
            for nt, nz in conditions for s in seeds]
    rows, t0 = [], time.time()
    path = os.path.join(args.out, "raw.csv")
    with Pool(args.workers, initializer=_init, initargs=(embeddings,)) as pool:
        for i, result in enumerate(pool.imap_unordered(job, jobs)):
            rows.extend(result)
            if i % 5 == 0:
                print(f"{i + 1}/{len(jobs)} {time.time() - t0:.0f}s", flush=True)
                pd.DataFrame(rows).to_csv(path, index=False)
    pd.DataFrame(rows).to_csv(path, index=False)
    print("done", time.time() - t0)
