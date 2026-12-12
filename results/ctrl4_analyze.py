"""Preregistered confirmation (docs/prereg_v12_confirm.md, sha256 in docs/prereg_v12_confirm.sha256): fresh seeds
100-119. Primary: H1a/b stack_cal_gce12 - gce_cv_acc, H2a/b stack_cal_gce12 - vms_stack_cal (K=4, 16), Holm over 4.
Writes results/ctrl4_primary.csv and results/ctrl4_secondary.csv."""
import sys

import pandas as pd

sys.path.insert(0, "scripts")
from holm_family import boot_p, holm  # noqa: E402

KEYS = ["learner", "noise_type", "noise", "rho"]
PRIMARY = [("stack_cal_gce12", "gce_cv_acc"), ("stack_cal_gce12", "vms_stack_cal")]
SECONDARY = [("vms_stack_cal", "gce_cv_acc"), ("vms_stack_cal", "gce_cv_nll"), ("stack_cal_gce12", "gce_cv_nll"),
             ("stack_cal_gce12", "stack_gce_only"), ("stack_cal_gce12", "stack_glc_gce"),
             ("stack_cal_gce12", "select_cv_ext"), ("stack_cal_gce12", "gce_oracle"), ("stack_cal_gce1", "vms_stack_cal"),
             ("vms_stack_cal", "glc"), ("vms_stack_cal", "verified_only"), ("stack_gce_only", "gce_cv_acc")]


def contrasts(pairs):
    rows = []
    for K in (4, 16):
        d = pd.read_csv(f"results/ctrl4_k{K}/raw.csv")
        piv = d.pivot_table(index=KEYS + ["seed"], columns="method", values="acc").reset_index()
        for a, b in pairs:
            piv["_d"] = (piv[a] - piv[b]) * 100
            M = piv.pivot_table(index="seed", columns=KEYS, values="_d").to_numpy()
            est, lo, hi, p = boot_p(M)
            rows.append(dict(K=K, a=a, b=b, cells=M.shape[1], seeds=M.shape[0], delta=est, lo=lo, hi=hi, p_boot=p))
    return pd.DataFrame(rows)


P = contrasts(PRIMARY)
P["p_holm"] = holm(P.p_boot.to_numpy())
P["confirmed"] = (P.p_holm <= 0.05) & (P.delta > 0)
P.to_csv("results/ctrl4_primary.csv", index=False)
print("PRIMARY (Holm over 4)\n", P.round(4).to_string(index=False))
S = contrasts(SECONDARY)
S.to_csv("results/ctrl4_secondary.csv", index=False)
print("SECONDARY\n", S.round(3).to_string(index=False))
for K in (4, 16):
    d = pd.read_csv(f"results/ctrl4_k{K}/raw.csv")
    p = d.pivot_table(index=KEYS + ["seed"], columns="method", values="acc")
    cells = p.groupby(level=KEYS)
    print(f"K={K} regret vs oracle_select (library):")
    for m in ["vms_stack_cal", "stack_cal_gce12", "stack_gce_only", "stack_glc_gce", "select_cv_ext", "gce_cv_acc",
              "gce_oracle", "glc"]:
        r = cells.apply(lambda g: (g["oracle_select"] - g[m]).mean() * 100)
        print(f"  {m:16s} {r.mean():.2f} / {r.max():.2f}")
