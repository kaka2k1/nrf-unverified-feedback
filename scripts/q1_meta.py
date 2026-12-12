"""Pool seed-paired BFCL/MetaTool differences using DerSimonian–Laird."""
from argparse import ArgumentParser
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm

from q1_e4_cpu import RHOS
from scripts.q1_stats import bootstrap_means, exact_signflip_p, holm


def dersimonian_laird(effect, var):
    """Inverse-variance DL estimate and normal Wald SE, with a numerical floor for zero variance."""
    w = 1 / np.maximum(var, 1e-12)  # effects and variances are in percentage-point units
    fixed = np.dot(w, effect) / w.sum()
    q = np.dot(w, (effect - fixed) ** 2)
    c = w.sum() - np.dot(w, w) / w.sum()
    tau2 = max(0.0, (q - (len(w) - 1)) / c)
    random = 1 / (1 / w + tau2)
    return np.dot(random, effect) / random.sum(), np.sqrt(1 / random.sum()), tau2


def load(path, learner=None):
    raw = pd.read_csv(path)
    if learner:
        raw = raw[raw.learner == learner]
    return raw[raw.rho.isin(RHOS) & (raw.method != "oracle_clean")]


def paired(raw):
    p = raw.pivot(index="seed", columns="method", values="acc")
    if len(p) != 20 or p.isna().any().any():
        raise ValueError("Expected 20 complete paired seeds")
    return 100 * p.drop(columns="verified_only").subtract(p["verified_only"], axis=0)


def pool(bfcl, metatool):
    rows = []
    for rho in RHOS:
        left = paired(bfcl[bfcl.rho == rho])
        right = paired(metatool[metatool.rho == rho])
        if not left.columns.equals(right.columns):
            raise ValueError("BFCL and MetaTool method rosters differ")
        for method in left:
            d = np.stack([left[method], right[method]])
            effect = d.mean(axis=1)
            g, se, tau2 = dersimonian_laird(effect, d.var(axis=1, ddof=1) / d.shape[1])
            rows.append(dict(rho=rho, method=method, n_bfcl=len(left), n_metatool=len(right),
                             bfcl=effect[0], metatool=effect[1], pooled=g, tau2=tau2,
                             ci_lo=g - norm.ppf(.975) * se, ci_hi=g + norm.ppf(.975) * se,
                             p=2 * norm.sf(abs(g / se))))
    out = pd.DataFrame(rows)
    out["p_holm"] = holm(out.p)
    out["holm_excludes_zero"] = out.p_holm < .05
    return out


def by_cell(raw, cols):
    rows, deltas = [], []
    rng = np.random.default_rng(0)
    for key, group in raw.groupby([*cols, "rho"]):
        d = paired(group)
        draws = bootstrap_means(d.to_numpy(), rng)
        for i, method in enumerate(d):
            lo, hi = np.quantile(draws[:, i], [.025, .975])
            rows.append(dict(zip([*cols, "rho"], key), method=method, n=len(d), diff=d[method].mean(),
                             ci_lo=lo, ci_hi=hi))
            deltas.append(d[method].to_numpy())
    out = pd.DataFrame(rows)
    out["p"] = exact_signflip_p(np.stack(deltas, axis=1))
    out["p_holm"] = holm(out.p)
    return out


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--bfcl", type=Path, default=Path("results/v2_bfcl/raw_results.csv"))
    parser.add_argument("--metatool", type=Path, default=Path("results/v2_metatool/raw_results.csv"))
    parser.add_argument("--synthetic", type=Path, nargs="*", default=[
        Path("results/v2_synth_k4/raw_results.csv"), Path("results/v2_synth_k16/raw_results.csv")])
    parser.add_argument("--out", type=Path, default=Path("results/v2_meta"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    bfcl, metatool = load(args.bfcl, "bge_small"), load(args.metatool, "bge_small")
    result = pool(bfcl, metatool)
    result.to_csv(args.out / "pooled.csv", index=False)
    meta = by_cell(load(args.metatool), ["learner"])
    meta.to_csv(args.out / "metatool_differences.csv", index=False)
    for path in args.synthetic:
        synth = by_cell(load(path), ["learner", "noise_type", "noise"])
        synth.to_csv(args.out / f"{path.parent.name}_differences.csv", index=False)
    significant = result[result.holm_excludes_zero]
    lines = [
        "# Tool-selection meta-analysis",
        "",
        "Effects are accuracy percentage points relative to verified-only. BFCL and MetaTool each contribute 20",
        "paired seed effects from bge-small. DerSimonian–Laird uses their within-task seed SEs and normal 95% CIs.",
        f"Holm is applied to {len(result)} pooled p-values. The CIs are pointwise.",
        "With two tasks, heterogeneity is weakly estimated. The intervals condition on the available items and source pools.",
        "Separate CSV files report each synthetic setting.",
        "MetaTool CSV includes every learner and uses paired seed-bootstrap CIs and exact sign-flip tests with Holm.",
        "",
        f"Pooled comparisons excluding zero after Holm: {len(significant)}/{len(result)}.",
        "",
        "| ρ | Method | BFCL Δ | MetaTool Δ | Pooled Δ [95% CI] | τ² | Holm p | Excludes zero |",
        "|---:|---|---:|---:|---|---:|---:|---|",
    ]
    for r in result.itertuples():
        lines.append(f"| {r.rho:g} | {r.method} | {r.bfcl:+.2f} | {r.metatool:+.2f} | "
                     f"{r.pooled:+.2f} [{r.ci_lo:+.2f}, {r.ci_hi:+.2f}] | {r.tau2:.2f} | "
                     f"{r.p_holm:.4g} | {'yes' if r.holm_excludes_zero else 'no'} |")
    (args.out / "summary.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
