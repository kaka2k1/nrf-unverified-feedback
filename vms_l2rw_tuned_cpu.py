"""Tune the existing full-batch L2RW optimizer on the ctrl4 confirmation folds."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from breakeven_cpu import EMB, featurize, stack
from nrf import make_benchmark, observable_view
from vms_ctrl4_cpu import l2rw_gd

OUT = Path("results/v13_l2rw_tuned")
KEY = ["learner", "noise_type", "noise", "seed", "rho"]
RATES = (0.3, 1.0, 3.0)


def evaluate(row, k):
    kind, nt, nz, seed, rho = (getattr(row, key) for key in KEY)
    b = make_benchmark(seed=1000 + seed, noise=nz, noise_type=nt, verify_rate=rho, n_labels=k)
    obs = observable_view(b["adapt"]).reset_index(drop=True)
    xs, xa, xt = featurize(kind, b["seed"], b["adapt"], b["test"])
    # l2rw_gd uses double-precision weights. Cast once outside its gradient loop.
    if kind != "tfidf":
        xs, xa = xs.astype(float), xa.astype(float)
    ys = b["seed"].y_true.to_numpy()
    verified = np.flatnonzero(obs.verified)
    labels = np.r_[ys, obs.y_ver.to_numpy()[verified]]
    folds = np.random.default_rng(10000 + seed).permutation(len(labels)) % 5
    c = 5 if kind == "tfidf" else 10
    losses = np.zeros(len(RATES))
    for fold in range(5):
        hs = np.flatnonzero(folds[:len(ys)] == fold)
        ha = verified[folds[len(ys):] == fold]
        ks = np.setdiff1d(np.arange(len(ys)), hs)
        ka = np.setdiff1d(np.arange(len(obs)), ha)
        xev = stack(xs[hs], xa[ha])
        yev = labels[folds == fold]
        for j, rate in enumerate(RATES):
            predict, _ = l2rw_gd(xs[ks], ys[ks], xa[ka], obs.iloc[ka], k, c, lr=rate)
            losses[j] -= np.log(predict(xev)[np.arange(len(yev)), yev].clip(1e-15)).sum()
    rate = RATES[np.argmin(losses)]
    predict, _ = l2rw_gd(xs, ys, xa, obs, k, c, lr=rate)
    result = {key: getattr(row, key) for key in KEY}
    return dict(result, K=k, lr=rate, **{f"nll_{r}": n / len(labels) for r, n in zip(RATES, losses)},
                acc=(predict(xt).argmax(1) == b["test"].y_true).mean(), stack_acc=row.acc)


def main():
    OUT.mkdir(exist_ok=True)
    parser = argparse.ArgumentParser()
    parser.add_argument("--grid", type=int, nargs="+", choices=[4, 16], default=[4, 16])
    args = parser.parse_args()
    for k in args.grid:
        archive = pd.read_csv(f"results/ctrl4_k{k}/raw.csv").query("method == 'vms_stack_cal'")
        assert not archive.duplicated(KEY).any() and set(archive.seed) == set(range(100, 120))
        path = OUT / f"k{k}.csv"
        done = set(pd.read_csv(path)[KEY].itertuples(index=False, name=None)) if path.exists() else set()
        for kind, group in archive.groupby("learner"):
            EMB.clear()
            if kind != "tfidf":
                with np.load(OUT / f"cache_k{k}/emb_{kind}.npz", allow_pickle=True) as cache:
                    EMB[kind] = dict(zip(cache["texts"].tolist(), cache["emb"]))
            for row in group.itertuples():
                if tuple(getattr(row, key) for key in KEY) in done:
                    continue
                result = evaluate(row, k)
                pd.DataFrame([result]).to_csv(path, mode="a", header=not path.exists(), index=False)


if __name__ == "__main__":
    main()
