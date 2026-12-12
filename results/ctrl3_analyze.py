"""Round-3 controls: fair GCE tuning (clean-pool OOF) and GCE inside the Stack-Cal library. Seeds 80-99.
Run from repo root after copying results/ctrl3_k{4,16}/raw.csv. Prints contrasts, regret, selection stats."""
import json
import subprocess

import pandas as pd

subprocess.run(["python", "scripts/contrast_ci.py", "results/ctrl3_k4", "results/ctrl3_k16", "--pairs",
                "vms_stack_cal:gce_cv_acc", "vms_stack_cal:gce_cv_nll", "stack_cal_gce1:vms_stack_cal",
                "stack_cal_gce12:vms_stack_cal", "stack_cal_gce12:gce_oracle", "stack_cal_gce12:gce_q0.9_C3",
                "gce_cv_acc:gce_q0.7_C1", "--out", "results/ctrl3_contrast"], check=True)
M = ["vms_stack_cal", "stack_cal_gce1", "stack_cal_gce12", "gce_cv_acc", "gce_cv_nll", "gce_oracle", "gce_q0.7_C1"]
for K in (4, 16):
    d = pd.read_csv(f"results/ctrl3_k{K}/raw.csv")
    p = d.pivot_table(index=["learner", "noise_type", "noise", "rho", "seed"], columns="method", values="acc")
    cells = p.groupby(level=["learner", "noise_type", "noise", "rho"])
    print(f"K={K} cells {cells.ngroups}; regret vs oracle_select (library) | vs oracle_select_gce (extended)")
    for m in M:
        r = cells.apply(lambda g: (g["oracle_select"] - g[m]).mean() * 100)
        r2 = cells.apply(lambda g: (g["oracle_select_gce"] - g[m]).mean() * 100)
        print(f"  {m:16s} {r.mean():.2f} / {r.max():.2f}   | {r2.mean():.2f} / {r2.max():.2f}")
    meta = d[d.method == "vms_stack_cal"].meta.map(json.loads)
    print("  cv_acc picks:", meta.map(lambda x: x["cv_acc"]).value_counts().head(4).to_dict())
    print("  cv_nll picks:", meta.map(lambda x: x["cv_nll"]).value_counts().head(4).to_dict())
    print(f"  mean GCE weight: gce1 {meta.map(lambda x: x['w_gce1']).mean():.3f}, gce12 {meta.map(lambda x: x['w_gce12']).mean():.3f}")
