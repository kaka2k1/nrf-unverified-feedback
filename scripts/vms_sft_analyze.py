"""VMS on QLoRA SFT: map CV picks (results/vms_sft/<model>/<noise>/<rho>/cv.jsonl) to the archived WP3a full-data
test accuracies of the same seed (results/v2_wp3a/coverage.csv) and compare with verified_only / best fixed.

python scripts/vms_sft_analyze.py [--root results/vms_sft] [--coverage results/v2_wp3a/coverage.csv]
Writes <root>/summary.md, <root>/raw.csv (vms_analyze.py format) and <root>/cells.csv.
"""
import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from vms_analyze import boot_ci, holm, signflip_p  # noqa: E402

CANDS = ["verified_only", "source_prior", "ctx_eb", "ca_eb"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="results/vms_sft")
    ap.add_argument("--coverage", default="results/v2_wp3a/coverage.csv")
    a = ap.parse_args()
    files = [os.path.join(d, "cv.jsonl") for d, _, fs in os.walk(a.root) if "cv.jsonl" in fs]  # rho dirs start with "."
    cv = pd.DataFrame([json.loads(l) for f in files for l in open(f)])
    cv["model"] = cv.model.map(lambda m: os.path.basename(str(m).rstrip("/")))
    cv["rho"] = cv.rho.astype(float).round(3)
    cov = pd.read_csv(a.coverage)
    cov["rho"] = cov.rho.astype(float).round(3)
    acc = cov.set_index(["model", "noise", "rho", "seed", "method"]).acc

    rows = []
    for (model, nt, rho, s), g in cv.groupby(["model", "noise_type", "rho", "seed"]):
        tab = g.pivot_table(index="fold", columns="method", values="cv_acc")
        if not set(CANDS) <= set(tab.columns) or tab[CANDS].isna().any().any():
            continue  # incomplete seed
        k = len(tab)
        means = tab[CANDS].mean()
        best = max(CANDS, key=lambda m: (means[m], m == "verified_only"))
        d = tab[best] - tab["verified_only"]
        se = d.std(ddof=1) / np.sqrt(k) if k > 1 else 0.0
        p1 = best if d.mean() > se else "verified_only"
        try:
            full = {m: acc[(model, nt, rho, s, m)] for m in CANDS}
        except KeyError:
            print("missing WP3a accuracy for", model, nt, rho, s, file=sys.stderr)
            continue
        base = dict(learner=model, noise_type=nt, rho=rho, seed=s, kfold=k)
        rows += [dict(base, method=m, acc=v) for m, v in full.items()]
        rows.append(dict(base, method="vms_max", acc=full[best], pick=best))
        rows.append(dict(base, method="vms_1se", acc=full[p1], pick=p1))
        rows.append(dict(base, method="oracle_select", acc=max(full.values())))
    raw = pd.DataFrame(rows)
    raw.to_csv(f"{a.root}/raw.csv", index=False)

    keys = ["learner", "noise_type", "rho"]
    piv = raw.pivot_table(index=keys + ["seed"], columns="method", values="acc").reset_index()
    out = []
    for cell, g in piv.groupby(keys):
        cell = dict(zip(keys, cell))
        bf = max(CANDS[1:], key=lambda m: g[m].mean())
        for rule in ["vms_1se", "vms_max"]:
            for ref, r in [("verified_only", "verified_only"), ("best_fixed", bf)]:
                diff = (g[rule] - g[r]).to_numpy() * 100
                lo, hi = boot_ci(diff)
                out.append(dict(cell, rule=rule, ref=ref, ref_method=r, n=len(diff), acc=g[rule].mean() * 100,
                                ref_acc=g[r].mean() * 100, delta=diff.mean(), lo=lo, hi=hi, p=signflip_p(diff),
                                regret=(g["oracle_select"] - g[rule]).mean() * 100))
    out = pd.DataFrame(out)
    out["p_holm"] = np.nan
    for _, idx in out.groupby(["rule", "ref"]).groups.items():
        out.loc[idx, "p_holm"] = holm(out.loc[idx, "p"].to_numpy())
    out.to_csv(f"{a.root}/cells.csv", index=False)

    L = [f"# VMS-SFT summary ({a.root}; final accuracies from {a.coverage})", "",
         f"cells: {piv.groupby(keys).ngroups}; seeds/cell: min {piv.groupby(keys).size().min()}, "
         f"max {piv.groupby(keys).size().max()}", ""]
    for (rule, ref), g in out.groupby(["rule", "ref"]):
        w = ((g.delta > 0) & (g.p_holm < .05)).sum()
        l_ = ((g.delta < 0) & (g.p_holm < .05)).sum()
        L.append(f"- **{rule} vs {ref}**: mean Δ {g.delta.mean():+.2f} pts; higher in {(g.delta > 0).sum()}/{len(g)}, "
                 f"lower in {(g.delta < 0).sum()}; Holm wins {w}, losses {l_}; min Δ {g.delta.min():+.2f}")
    L += ["", "## Regret vs per-seed oracle selection (pts)", "", "| method | mean | worst cell |", "|---|---:|---:|"]
    for m in CANDS + ["vms_1se", "vms_max"]:
        per = piv.groupby(keys).apply(lambda g: (g["oracle_select"] - g[m]).mean() * 100)
        L.append(f"| {m} | {per.mean():.2f} | {per.max():.2f} |")
    L += ["", "## Per cell", "", out.round(3).to_markdown(index=False), "", "## Picks (vms_1se)", "",
          raw[raw.method == "vms_1se"].groupby(keys)["pick"].agg(
              lambda s: ", ".join(f"{k}:{v}" for k, v in s.value_counts().items())).to_markdown()]
    open(f"{a.root}/summary.md", "w").write("\n".join(L))
    print("\n".join(L[:20]))


if __name__ == "__main__":
    main()
