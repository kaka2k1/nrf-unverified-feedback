"""Pooled paired contrasts (rule A minus rule B, accuracy points) with the same seed-cluster bootstrap as
scripts/vms_pooled.py (B=4000, rng seed 7; seeds resampled jointly across cells). Also per-cell (learner x noise)
breakdown CIs. Used for paper numbers that are not in pooled.csv (Global-T vs Stack-Cal, No-GLC vs GLC, ...).

python scripts/contrast_ci.py results/abl_k4 results/abl_k16 ... --pairs abl_global_T:vms_stack_cal abl_noglc:glc
Writes results/contrast_ci.csv (pooled) and results/contrast_ci_cells.csv (per learner and per noise cell).
"""
import argparse

import numpy as np
import pandas as pd


def boot(M, B=4000, seed=7):
    rng = np.random.default_rng(seed)
    est = np.nanmean(M)
    bs = [np.nanmean(M[rng.choice(M.shape[0], M.shape[0])]) for _ in range(B)]
    lo, hi = np.percentile(bs, [2.5, 97.5])
    return est, lo, hi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dirs", nargs="+")
    ap.add_argument("--pairs", nargs="+", required=True)
    ap.add_argument("--out", default="results/contrast_ci")
    a = ap.parse_args()
    pooled, cells = [], []
    for dp in a.dirs:
        d = pd.read_csv(f"{dp}/raw.csv")
        keys = [k for k in ["learner", "noise_type", "noise", "rho"] if k in d.columns]
        piv = d.pivot_table(index=keys + ["seed"], columns="method", values="acc").reset_index()
        for pr in a.pairs:
            A, B_ = pr.split(":")
            if A not in piv or B_ not in piv:
                continue
            piv["_d"] = (piv[A] - piv[B_]) * 100
            M = piv.pivot_table(index="seed", columns=keys, values="_d").to_numpy()
            est, lo, hi = boot(M)
            pooled.append(dict(testbed=dp, a=A, b=B_, cells=M.shape[1], seeds=M.shape[0], delta=est, lo=lo, hi=hi))
            for by in (["learner"], ["noise_type", "noise"]):
                for g, sub in piv.groupby(by):
                    Mg = sub.pivot_table(index="seed", columns=keys, values="_d").to_numpy()
                    e, l, h = boot(Mg)
                    cells.append(dict(testbed=dp, a=A, b=B_, group="/".join(map(str, np.atleast_1d(g))),
                                      by="+".join(by), seeds=Mg.shape[0], delta=e, lo=l, hi=h))
    p = pd.DataFrame(pooled)
    p.to_csv(f"{a.out}.csv", index=False)
    pd.DataFrame(cells).to_csv(f"{a.out}_cells.csv", index=False)
    print(p.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
