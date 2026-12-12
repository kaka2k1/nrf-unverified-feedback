"""Holm-adjusted primary contrast family: VMS-Stack-Cal minus each baseline on fresh synthetic seeds 80-99, K=4 and
K=16 (one family across both grids). Two-sided seed-cluster bootstrap p-values from the same resampling as
scripts/contrast_ci.py (B=100000, rng seed 7, seeds resampled jointly across cells): p = min(1, 2 min(P*(D<=0), P*(D>=0))),
floored at 1/B. Writes results/v13_holm/holm_family.csv.

python scripts/holm_family.py
"""
import os

import numpy as np
import pandas as pd

B, SEED = 100000, 7
REFERENCE = {"glc_oracleC", "gce_oracle", "gce_q0.9_C3", "gce_q0.9_C1"}
KEYS = ["learner", "noise_type", "noise", "rho"]
# (source dir per K, baseline method)
FAMILY = {
    "glob": ["verified_only", "glc", "glc_tuned", "glc_bag", "unif3_cal", "unif3_raw", "vms_max"],
    "ctrl": ["glc_oracleC", "glc_bag2", "gce", "logit_stack"],
    "ctrl2": ["gce_oracle", "gce_q0.9_C3", "gce_q0.9_C1", "logpool_M", "logit_stack_wide", "l2rw", "unif_all_cal"],
    "ctrl3": ["gce_cv_acc", "gce_cv_nll"],
}


def boot_p(M):
    rng = np.random.default_rng(SEED)
    if M.shape != (20, 48) or not np.isfinite(M).all():
        raise ValueError("Incomplete paired seed grid")
    seed_means = M.mean(axis=1)
    est = seed_means.mean()
    bs = seed_means[rng.integers(len(M), size=(B, len(M)))].mean(axis=1)
    lo, hi = np.percentile(bs, [2.5, 97.5])
    p = min(1.0, 2 * min((bs <= 0).mean(), (bs >= 0).mean()))
    return est, lo, hi, max(p, 1.0 / B)


def holm(p):
    p = np.asarray(p)
    order = np.argsort(p)
    adj = np.empty_like(p)
    run = 0.0
    for r, i in enumerate(order):
        run = max(run, (len(p) - r) * p[i])
        adj[i] = min(1.0, run)
    return adj


def main():
    rows = []
    for src, methods in FAMILY.items():
        for K in (4, 16):
            path = f"results/{src}_k{K}/raw.csv"
            if not os.path.exists(path):
                raise FileNotFoundError(path)
            d = pd.read_csv(path)
            if "learner" in d:
                d = d[d.learner.isin(["bge_small", "bge_base", "tfidf"])]
            if set(d.seed) != set(range(80, 100)):
                raise ValueError(f"Unexpected seeds in {path}")
            piv = d.pivot_table(index=KEYS + ["seed"], columns="method", values="acc").reset_index()
            for m in methods:
                if m not in piv:
                    raise KeyError(m)
                piv["_d"] = (piv["vms_stack_cal"] - piv[m]) * 100
                M = piv.pivot_table(index="seed", columns=KEYS, values="_d").to_numpy()
                est, lo, hi, p = boot_p(M)
                rows.append(dict(source=src, K=K, baseline=m, cells=M.shape[1], seeds=M.shape[0],
                                 delta=est, lo=lo, hi=hi, p_boot=p))
    out = pd.DataFrame(rows)
    primary = ~out.baseline.isin(REFERENCE)
    out["primary"] = primary
    out.loc[primary, "p_holm"] = holm(out.loc[primary, "p_boot"].to_numpy())
    os.makedirs("results/v13_holm", exist_ok=True)
    out["sig_holm_05"] = (out.p_holm <= 0.05).astype("boolean").where(primary)
    out.to_csv("results/v13_holm/holm_family.csv", index=False)
    print(f"primary contrasts {primary.sum()}, descriptive references {(~primary).sum()}")
    print(out.round(4).to_string(index=False))


if __name__ == "__main__":
    main()
