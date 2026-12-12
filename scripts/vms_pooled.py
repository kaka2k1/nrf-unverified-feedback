"""Pooled comparisons across cells: mean paired difference (points) of each rule vs a reference, averaged over cells,
with a cluster bootstrap that resamples seeds within every cell (seeds shared across rho/conditions are kept together
by resampling seed ids per (learner, noise) block). Non-inferiority vs verified-only with a pre-specified margin of
1 accuracy point: claim holds when the lower 95% bound of the pooled difference exceeds -1.

python scripts/vms_pooled.py results/vms4_k4 results/vms4_k16 results/vms4_bfcl results/vms4_metatool
Writes <dir>/pooled.csv and prints a table.
"""
import sys

import numpy as np
import pandas as pd

RULES = ["vms_1se", "vms_max", "vms_stack", "vms_stack_cal"]
MARGIN = 1.0


def pooled(dirpath, B=4000, rng=np.random.default_rng(7)):
    d = pd.read_csv(f"{dirpath}/raw.csv")
    keys = [k for k in ["learner", "noise_type", "noise", "rho"] if k in d.columns]
    piv = d.pivot_table(index=keys + ["seed"], columns="method", values="acc").reset_index()
    refs = ["verified_only"] + (["glc"] if "glc" in piv else [])
    seeds = piv.seed.unique()
    out = []
    for ref in refs:
        for rule in [r for r in RULES if r in piv]:
            piv["_d"] = (piv[rule] - piv[ref]) * 100
            cell_seed = piv.pivot_table(index="seed", columns=keys, values="_d")  # seeds x cells
            M = cell_seed.to_numpy()
            est = np.nanmean(M)
            boots = []
            for _ in range(B):  # resample seed ids jointly across cells (keeps cross-cell dependence)
                idx = rng.choice(len(seeds), len(seeds))
                boots.append(np.nanmean(M[idx]))
            lo, hi = np.percentile(boots, [2.5, 97.5])
            out.append(dict(testbed=dirpath, rule=rule, ref=ref, cells=M.shape[1], seeds=M.shape[0], delta=est,
                            lo=lo, hi=hi, noninferior_1pt=(lo > -MARGIN) if ref == "verified_only" else np.nan,
                            cells_higher=int((np.nanmean(M, 0) > 0).sum())))
    out = pd.DataFrame(out)
    out.to_csv(f"{dirpath}/pooled.csv", index=False)
    return out


if __name__ == "__main__":
    allr = pd.concat([pooled(p) for p in sys.argv[1:]])
    print(allr.round(3).to_string(index=False))
