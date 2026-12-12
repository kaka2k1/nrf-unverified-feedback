"""Mean / worst-cell regret (points) vs oracle_select for the control runs (seeds 80-99)."""
import pandas as pd
M=["vms_stack_cal","glc","glc_oracleC","glc_bag2","gce","g_indiv","g_T41_eg2000","logit_stack","unif3_cal","verified_only"]
for k in ("ctrl_k4","ctrl_k16"):
    d=pd.read_csv(f"results/{k}/raw.csv"); d=d[d.method.isin(M+["oracle_select"])]
    p=d.pivot_table(index=["learner","noise_type","noise","rho","seed"],columns="method",values="acc")
    cells=p.groupby(level=["learner","noise_type","noise","rho"])
    print(k, "cells", cells.ngroups)
    for m in M:
        r=cells.apply(lambda g:(g["oracle_select"]-g[m]).mean()*100)
        print(f"  {m:14s} {r.mean():.2f} / {r.max():.2f}")
