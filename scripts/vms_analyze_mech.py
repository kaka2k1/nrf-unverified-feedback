"""Analyse VMS runs: paired comparisons per cell, Holm, regret.

python scripts/vms_analyze.py results/vms_k4 [results/vms_k16 ...]
Writes <dir>/summary.md and <dir>/cells.csv.
"""
import itertools
import sys

import numpy as np
import pandas as pd

FIXED = ["verified_only", "naive", "verifier_corrected", "source_prior", "ctx_eb", "ca_eb", "small_loss", "coteach", "glc", "ptft"]
RULES = ["vms_max", "vms_stack_cal", "abl_global_T", "mech_wvote", "mech_topk_cv", "mech_topk_vote", "mech_accstack", "mech_shrinkw", "ltt_full_h0.2", "ltt_full_h0.3", "ltt_full_h0.5", "ltt_tested_h0.2", "ltt_tested_h0.3", "ltt_tested_h0.5"]


def signflip_p(d, n_mc=20000, rng=np.random.default_rng(0)):
    d = np.asarray(d, float)
    d = d[d != 0]
    n = len(d)
    if n == 0:
        return 1.0
    obs = abs(d.mean())
    if n <= 16:
        signs = np.array(list(itertools.product([-1, 1], repeat=n)))
    else:
        signs = rng.choice([-1, 1], size=(n_mc, n))
        b = int((np.abs((signs * d).mean(1)) >= obs - 1e-12).sum())
        return (b + 1) / (n_mc + 1)  # valid Monte-Carlo p-value (never 0)
    return float((np.abs((signs * d).mean(1)) >= obs - 1e-12).mean())  # exact enumeration


def holm(p):
    p = np.asarray(p)
    o = np.argsort(p)
    adj = np.empty_like(p)
    run = 0
    for k, i in enumerate(o):
        run = max(run, min(1, (len(p) - k) * p[i]))
        adj[i] = run
    return adj


def boot_ci(d, B=10000, rng=np.random.default_rng(1)):
    d = np.asarray(d, float)
    m = rng.choice(d, size=(B, len(d))).mean(1)
    return np.percentile(m, [2.5, 97.5])


def analyse(dirpath):
    d = pd.read_csv(f"{dirpath}/raw.csv")
    keys = [k for k in ["learner", "noise_type", "noise", "rho"] if k in d.columns]
    piv = d.pivot_table(index=keys + ["seed"], columns="method", values="acc").reset_index()
    rows = []
    for cell, g in piv.groupby(keys):
        cell = dict(zip(keys, cell if isinstance(cell, tuple) else (cell,)))
        fx = [m for m in FIXED if m in g]
        means = {m: g[m].mean() for m in fx}
        best_fixed = max((m for m in fx if m != "verified_only"), key=lambda m: means[m])
        for rule in [r for r in RULES if r in g]:
            for ref in ["verified_only", "best_fixed"]:
                r = best_fixed if ref == "best_fixed" else ref
                diff = (g[rule] - g[r]).to_numpy() * 100
                lo, hi = boot_ci(diff)
                rows.append(dict(cell, rule=rule, ref=ref, ref_method=r, n=len(diff), acc=g[rule].mean() * 100,
                                 ref_acc=g[r].mean() * 100, delta=diff.mean(), lo=lo, hi=hi, p=signflip_p(diff),
                                 regret=(g["oracle_select"] - g[rule]).mean() * 100))
    out = pd.DataFrame(rows)
    out["p_holm"] = np.nan
    for (rule, ref), idx in out.groupby(["rule", "ref"]).groups.items():
        out.loc[idx, "p_holm"] = holm(out.loc[idx, "p"].to_numpy())
    out.to_csv(f"{dirpath}/cells.csv", index=False)

    # regret of every fixed method vs oracle_select, averaged over cells (robustness)
    reg = {}
    for m in [m for m in FIXED if m in piv] + [r for r in RULES if r in piv]:
        reg[m] = (piv["oracle_select"] - piv[m]).mean() * 100
    worst = {m: piv.groupby(keys).apply(lambda g: (g["oracle_select"] - g[m]).mean() * 100).max()
             for m in [m for m in FIXED if m in piv] + [r for r in RULES if r in piv]}
    lines = [f"# VMS summary — {dirpath}", "", f"cells: {piv.groupby(keys).ngroups}, seeds/cell: {piv.groupby(keys).size().min()}", ""]
    for (rule, ref), g in out.groupby(["rule", "ref"]):
        w = ((g.delta > 0) & (g.p_holm < .05)).sum()
        l = ((g.delta < 0) & (g.p_holm < .05)).sum()
        lines.append(f"- **{rule} vs {ref}**: mean Δ {g.delta.mean():+.2f} pts; higher mean in {(g.delta > 0).sum()}/{len(g)}, "
                     f"lower in {(g.delta < 0).sum()}; Holm wins {w}, Holm losses {l}; min Δ {g.delta.min():+.2f}")
    lines += ["", "## Mean / worst-cell regret vs per-seed oracle selection (pts)", "", "| method | mean regret | worst cell |", "|---|---:|---:|"]
    for m in reg:
        lines.append(f"| {m} | {reg[m]:.2f} | {worst[m]:.2f} |")
    lines += ["", "## Per cell (vms_1se)", "", out[out.rule == "vms_1se"].round(3).to_markdown(index=False)]
    if "pick" in d.columns:
        lines += ["", "## Picks (vms_1se)", "", d[d.method == "vms_1se"].groupby(keys)["pick"].agg(
            lambda s: ", ".join(f"{k}:{v}" for k, v in s.value_counts().head(3).items())).to_markdown()]
    open(f"{dirpath}/summary.md", "w").write("\n".join(lines))
    print("\n".join(lines[:14 + len(reg)]))


if __name__ == "__main__":
    for p in sys.argv[1:]:
        analyse(p)
