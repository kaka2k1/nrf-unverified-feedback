"""results/v13_holm/holm_family.csv -> paper_q1_v3/tables/holm_primary.tex"""
import pandas as pd

d = pd.read_csv("results/v13_holm/holm_family.csv")
NAME = {"verified_only": "Verified-only", "glc": "GLC (default $C$)", "glc_tuned": "GLC (CV-tuned $C$)",
        "glc_bag": "GLC (bagged, $V{+}U$)", "unif3_cal": "Uniform-3 (cal.)", "unif3_raw": "Uniform-3 (raw)",
        "vms_max": "VMS-max", "glc_oracleC": "GLC (oracle $C$)$^\\dagger$", "glc_bag2": "GLC (bagged, $U$-only)",
        "gce": "GCE ($q=0.7$)", "logit_stack": "Logistic stacker", "gce_oracle": "GCE (oracle $(q,C)$)$^\\dagger$",
        "gce_q0.9_C3": "GCE ($q{=}0.9$, $3\\times C$)$^\\dagger$", "gce_q0.9_C1": "GCE ($q{=}0.9$, $1\\times C$)$^\\dagger$",
        "logpool_M": "$M$-param.\\ log-linear pool", "logit_stack_wide": "Logistic stacker (wide $C$)", "l2rw": "L2RW",
        "unif_all_cal": "Uniform-all (cal.)", "gce_cv_acc": "GCE (OOF-acc.\\ tuned)", "gce_cv_nll": "GCE (OOF-NLL tuned)"}


def fp(p):
    if pd.isna(p):
        return "---"
    return "$<\\!.001$" if p < 0.001 else ("1" if p >= 1 else f"{p:.3f}".lstrip("0"))


def cell(r):
    return f"${r.delta:+.2f}$ & {fp(r.p_boot)} & {fp(r.p_holm)}"


L = []
for b in d.sort_values("primary", ascending=False, kind="stable").baseline.unique():
    if b == d.loc[~d.primary, "baseline"].iloc[0]:
        L.append(r"\midrule \multicolumn{7}{l}{Test-selected references (outside the family)} \\")
    r4, r16 = (d[(d.baseline == b) & (d.K == K)].iloc[0] for K in (4, 16))
    L.append(f"{NAME[b]} & {cell(r4)} & {cell(r16)} \\\\")
m = int(d.primary.sum())
tex = r"""\begin{table}[!htbp]
\centering
\footnotesize
\setlength{\tabcolsep}{3.0pt}
\caption{Primary synthetic contrast family on fresh seeds 80--99: \texttt{Stack-Cal} minus each baseline (points; positive favors \texttt{Stack-Cal}), with two-sided seed-cluster bootstrap $p$-values ($B=100{,}000$, floored at $1/B$) and Holm adjustment over all $m=""" + str(m) + r"""$ contrasts (""" + str(m // 2) + r""" baselines $\times$ two grids). Rows marked $^\dagger$ select hyperparameters on test accuracy. Source: \nolinkurl{results/v13_holm/holm_family.csv}.}\label{tab:holm_primary}
\begin{tabular}{lrrrrrr}
\toprule
 & \multicolumn{3}{c}{$K=4$} & \multicolumn{3}{c}{$K=16$} \\
\cmidrule(lr){2-4}\cmidrule(lr){5-7}
Baseline & $\Delta$ & $p$ & $p_{\rm H}$ & $\Delta$ & $p$ & $p_{\rm H}$ \\
\midrule
""" + "\n".join(L) + r"""
\bottomrule
\end{tabular}
\end{table}
"""
open("paper_q1_v3/tables/holm_primary.tex", "w").write(tex)
print(m, "contrasts;", (d.p_holm <= .05).sum(), "sig;", ((d.p_holm <= .05) & (d.delta > 0)).sum(), "favor Stack-Cal")
