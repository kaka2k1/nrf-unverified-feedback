"""Validate and summarize the preregistered NRF V2 CPU grids."""
from argparse import ArgumentParser
from pathlib import Path

import numpy as np
import pandas as pd

from q1_e4_cpu import NEW, REPRO, RHO_CURVE, RHOS
from scripts.analyze_breakeven import inv_curve
from scripts.q1_stats import exact_signflip_p, holm

HYBRID = "ctx_eb_smallloss"
SEEDS = list(range(20, 40))
INAPPLICABLE = {"ds_source", "crowd_seed", "ctx_crowd"}
ROOT = Path("results")


def interval(draws):
    return np.quantile(draws, [0.025, 0.975], axis=0, method="inverted_cdf")


def invert_boot_curves(rhos, curves, target):
    """Vectorized equivalent of inv_curve, retaining both reference-curve endpoints."""
    rhos = np.asarray(rhos)
    curves = np.maximum.accumulate(curves, axis=1)
    upper = (curves < target[:, None]).sum(axis=1)
    result = np.where(upper == len(rhos), np.inf, rhos[0])
    valid = (upper > 0) & (upper < len(rhos))
    i = np.flatnonzero(valid)
    j = upper[valid]
    a0, a1 = curves[i, j - 1], curves[i, j]
    result[valid] = rhos[j - 1] + (target[valid] - a0) * (rhos[j] - rhos[j - 1]) / (a1 - a0)
    return result


def analyze(path, learners, n_labels=None):
    raw = pd.read_csv(path / "raw_results.csv")
    synthetic = n_labels is not None
    columns = ["learner", "noise_type", "noise"] if synthetic else ["learner"]
    grouped = raw.groupby(columns)
    assert set(raw.learner) == set(learners), (path, raw.learner.unique())
    assert grouped.ngroups == len(learners) * (4 if synthetic else 1), path
    roster = set(REPRO + NEW + [HYBRID])
    if not synthetic:
        roster -= INAPPLICABLE
    boot = np.random.default_rng(0).integers(len(SEEDS), size=(10_000, len(SEEDS)))
    comparisons, deltas, rates, accuracy = [], [], [], []
    for key, group in grouped:
        condition = dict(zip(columns, key))
        curve = group.loc[group.method == "verified_only"].pivot(index="seed", columns="rho", values="acc")
        assert curve.index.tolist() == SEEDS and curve.columns.tolist() == RHO_CURVE, (path, key)
        values = curve.to_numpy()
        assert np.isfinite(values).all()
        curve_boot = values[boot].mean(axis=1)
        for rho in RHOS:
            pivot = group.loc[group.rho == rho].pivot(index="seed", columns="method", values="acc")
            assert set(pivot) == roster and pivot.index.tolist() == SEEDS and np.isfinite(pivot).all().all(), (path, key, rho)
            values = pivot.to_numpy()
            method_boot = values[boot].mean(axis=1)
            means = pivot.mean()
            baselines = sorted(roster - {HYBRID, "oracle_clean"})
            best = max(baselines, key=means.get)
            for method, draws in zip(pivot, method_boot.T):
                row = dict(condition, rho=rho, n=len(SEEDS), method=method)
                lo, hi = interval(draws * 100)
                accuracy.append(dict(row, acc=means[method] * 100, acc_lo=lo, acc_hi=hi))
                if method != "verified_only":
                    rate = inv_curve(RHO_CURVE, curve.mean(), means[method]) / rho
                    boot_rates = invert_boot_curves(RHO_CURVE, curve_boot, draws) / rho
                    lo, hi = interval(boot_rates)
                    rates.append(dict(row, rate=rate, rate_lo=lo, rate_hi=hi))
            for baseline in baselines:
                delta = 100 * (pivot[HYBRID] - pivot[baseline]).to_numpy()
                lo, hi = interval(delta[boot].mean(axis=1))
                comparisons.append(dict(condition, rho=rho, n=len(SEEDS), baseline=baseline, best=baseline == best,
                                        hybrid_acc=100 * means[HYBRID], baseline_acc=100 * means[baseline],
                                        diff=delta.mean(), ci_lo=lo, ci_hi=hi))
                deltas.append(delta)

    comp = pd.DataFrame(comparisons)
    comp["p"] = exact_signflip_p(np.stack(deltas, axis=1))
    comp["p_holm"] = holm(comp.p)
    best = comp[comp.best]
    best.to_csv(path / "hybrid_vs_best.csv", index=False)
    comp.to_csv(path / "hybrid_comparisons.csv", index=False)
    pd.DataFrame(accuracy).to_csv(path / "accuracy.csv", index=False)
    pd.DataFrame(rates).to_csv(path / "exchange_rates.csv", index=False)
    lines = [f"# {path.name} CPU grid", "",
             "Seeds 20–39. Accuracy and paired differences use 10,000 percentile seed bootstrap replicates.",
             f"Holm adjusts all {len(comp)} exact two-sided sign-flip comparisons of hybrid against individual baselines.",
             "The best baseline maximizes observed cell accuracy, excluding the oracle. The displayed CIs are pointwise.",
             "Exchange rates use the running-maximum verified-only curve. Infinity denotes an upper-censored rate.",
             "Zero denotes accuracy at or below the no-verification floor.", "",
             f"Hybrid strictly leads in {(best['diff'] > 1e-10).sum()}/{len(best)} cells and "
             f"trails in {(best['diff'] < -1e-10).sum()}/{len(best)}. "
             f"Holm-significant wins and losses were {((best.p_holm < .05) & (best['diff'] > 0)).sum()} and "
             f"{((best.p_holm < .05) & (best['diff'] < 0)).sum()}, respectively.", "",
             "| Condition | ρ | Best baseline | Hybrid % | Best % | Δ pp [95% CI] | Holm p |",
             "|---|---:|---|---:|---:|---|---:|"]
    for row in best.to_dict("records"):
        cond = ", ".join(str(row[c]) for c in columns)
        lines.append(f"| {cond} | {row['rho']:g} | {row['baseline']} | {row['hybrid_acc']:.2f} | "
                     f"{row['baseline_acc']:.2f} | {row['diff']:+.2f} [{row['ci_lo']:+.2f}, {row['ci_hi']:+.2f}] | "
                     f"{row['p_holm']:.4g} |")
    (path / "summary.md").write_text("\n".join(lines) + "\n")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("grid", choices=["synth_k4", "synth_k16", "bfcl", "metatool", "strong"])
    grid = parser.parse_args().grid
    if grid == "strong":
        combined = ROOT / "v2_strong"
        lines = ["# Strong-source CPU grids", ""]
        for task in ("bfcl", "metatool"):
            for mix in ("uniform", "half"):
                path = combined / task / mix
                learners = ["bge_small"] if task == "bfcl" else ["tfidf", "bge_small", "bge_base"]
                analyze(path, learners)
                raw = pd.read_csv(path / "raw_results.csv")
                draws = raw.dropna(subset=["strong_share", "realized_noise"]).drop_duplicates(["learner", "seed", "rho"])
                lines.append(f"- [{task}, {mix}]({task}/{mix}/summary.md) "
                             f"Qwen3-8B share was {draws.strong_share.mean():.1%} and "
                             f"feedback error was {draws.realized_noise.mean():.1%}.")
        (combined / "summary.md").write_text("\n".join(lines) + "\n")
        return
    n_labels = {"synth_k4": 4, "synth_k16": 16}.get(grid)
    learners = ["bge_small"] if grid == "bfcl" else ["tfidf", "bge_small", "bge_base"]
    analyze(ROOT / f"v2_{grid}", learners, n_labels)


if __name__ == "__main__":
    main()
