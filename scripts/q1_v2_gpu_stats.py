"""Paired GPU accuracy analysis from validated complete seed blocks."""
from pathlib import Path
import sys

import numpy as np
import pandas as pd

from scripts.q1_stats import bootstrap_means, exact_signflip_p, holm


def main(root):
    data = pd.read_csv(root / "coverage.csv")
    rng = np.random.default_rng(0)
    rows = []
    for (model, noise, rho), group in data.groupby(["model", "noise", "rho"]):
        matrix = group.pivot(index="seed", columns="method", values="acc") * 100
        for method in matrix:
            accuracy = matrix[method].to_numpy()
            ci = np.quantile(bootstrap_means(accuracy, rng), [.025, .975])
            delta = accuracy - matrix.verified_only.to_numpy()
            diff_ci = np.quantile(bootstrap_means(delta, rng), [.025, .975])
            p = exact_signflip_p(delta[:, None])[0] if method != "verified_only" and len(delta) > 1 else np.nan
            rows.append(dict(model=model, noise=noise, rho=rho, method=method, n=len(delta),
                             n_archived=group[group.archived].seed.nunique(), acc=accuracy.mean(),
                             acc_lo=ci[0], acc_hi=ci[1], diff=delta.mean(),
                             ci_lo=diff_ci[0], ci_hi=diff_ci[1], p=p))
    result = pd.DataFrame(rows)
    valid = result.p.notna()
    result.loc[valid, "p_holm"] = holm(result.loc[valid, "p"])
    result.to_csv(root / "paired.csv", index=False)
    lines = ["", "## Measured accuracy", "",
             "Intervals are paired seed-bootstrap percentile intervals, and Holm adjusts measured two-sided sign-flip",
             "comparisons within this job. Historical rows list their sources in coverage.csv.",
             "Where a completed grid mixes historical and local cohorts, cohort and hardware may affect the estimate.",
             "", "| Model | Noise | ρ | Method | n | Accuracy [95% CI] | Δ vs verified-only [95% CI] | Holm p |",
             "|---|---|---:|---|---:|---|---|---:|"]
    for r in result.itertuples():
        a = f"{r.acc:.2f} [{r.acc_lo:.2f}, {r.acc_hi:.2f}]"
        d = f"{r.diff:+.2f} [{r.ci_lo:+.2f}, {r.ci_hi:+.2f}]" if r.method != "verified_only" else "—"
        p = f"{r.p_holm:.4g}" if np.isfinite(r.p_holm) else "—"
        lines.append(f"| {r.model} | {r.noise} | {r.rho:g} | {r.method} | {r.n} | {a} | {d} | {p} |")
    with (root / "summary.md").open("a") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
