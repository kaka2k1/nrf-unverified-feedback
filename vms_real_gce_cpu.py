"""Matched exploratory BGE-small comparison on BFCL and MetaTool, seeds 40--44."""
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import logsumexp

from bfcl_breakeven_cpu import SOURCES, PairLearner, make_split
from nrf import observable_view

OUT = Path("results/v13_real_gce")
GRID = list(itertools.product((0.3, 0.7, 0.9), (300., 1000.)))


def fit_gce(features, indices, labels, q, c):
    """Linear query/candidate pair scorer, normalized over each item's candidate set."""
    sizes = np.array([len(features[i]) for i in indices])
    starts = np.r_[0, sizes.cumsum()[:-1]]
    x = np.vstack([features[i] for i in indices]).astype(float)
    if np.any(labels < 0) or np.any(labels >= sizes):
        raise ValueError("Observed label outside its candidate set")
    target = starts + labels

    def objective(w):
        z = x @ w
        scores = np.exp(z - np.repeat(np.maximum.reduceat(z, starts), sizes))
        p = scores / np.repeat(np.add.reduceat(scores, starts), sizes)
        scale = p[target] ** q
        grad = p * np.repeat(scale, sizes)
        grad[target] -= scale
        return (1 - scale).sum() / q + w @ w / (2*c), x.T @ grad + w/c

    opt = minimize(objective, np.zeros(x.shape[1]), jac=True, method="L-BFGS-B",
                   options={"maxiter": 600, "ftol": 1e-9})
    if not opt.success:
        raise RuntimeError(opt.message)
    return opt.x


def run(dataset):
    items = [json.loads(line) for line in Path(f"data/{dataset}_items.jsonl").read_text().splitlines()]
    gold = np.array([it["gold"] for it in items])
    ann, cache = (("data/bfcl_annot", "results/cpu_bfcl_breakeven") if dataset == "bfcl" else
                  ("results/q1_e1/annotations", "results/v2_metatool/cache"))
    preds = {}
    for source in SOURCES:
        records = map(json.loads, Path(ann, f"annot_{source}.jsonl").read_text().splitlines())
        by_id = {r["id"]: r["pred"] for r in records}
        preds[source] = np.array([by_id[it["id"]] for it in items])
    with np.load(Path(cache, "emb_bge_small.npz"), allow_pickle=True) as z:
        features = PairLearner(items, dict(zip(z["texts"].tolist(), z["emb"])), "names", 1000).feat
    archive = pd.read_csv(f"results/glob_{dataset}/raw.csv").query("learner == 'bge_small'")
    path = OUT / f"{dataset}.csv"
    rows = pd.read_csv(path).to_dict("records") if path.exists() else []
    done = {row["seed"] for row in rows}
    for seed in range(40, 45):
        if seed in done:
            continue
        rho = 0.1
        te, sd, ad, adapt = make_split(items, preds, seed, 300, 64, rho)
        obs = observable_view(adapt)
        clean = np.r_[sd, ad[obs.verified]]
        yc = np.r_[gold[sd], obs.y_ver[obs.verified]]
        noisy = ad[~obs.verified]
        yn = obs.y_fb[~obs.verified].to_numpy()
        folds = np.random.default_rng(10000 + seed).permutation(len(clean)) % 5
        losses = []
        for q, c in GRID:
            loss = 0.
            for f in range(5):
                w = fit_gce(features, np.r_[clean[folds != f], noisy], np.r_[yc[folds != f], yn], q, c)
                for i, y in zip(clean[folds == f], yc[folds == f]):
                    z = features[i] @ w
                    loss += logsumexp(z) - z[y]
            losses.append(loss / len(clean))
        q, c = GRID[np.argmin(losses)]
        w = fit_gce(features, np.r_[clean, noisy], np.r_[yc, yn], q, c)
        score = np.mean([np.argmax(features[i] @ w) == gold[i] for i in te])
        block = archive.query("seed == @seed and rho == @rho").set_index("method")
        if not (block.n_ver == obs.verified.sum()).all():
            raise ValueError("Verification mask differs from archived comparison")
        rows.append(dict(seed=seed, rho=rho, q=q, C=c, oof_nll=min(losses), acc=score,
                         stack_acc=block.loc["vms_stack_cal", "acc"],
                         source_acc=block.loc["source_prior@0.5", "acc"]))
        temporary = path.with_suffix(".tmp")
        pd.DataFrame(rows).to_csv(temporary, index=False)
        temporary.replace(path)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for benchmark in ("bfcl", "metatool"):
        run(benchmark)
