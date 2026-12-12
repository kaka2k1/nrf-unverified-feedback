"""Plot Stack-Cal accuracy gains vs. verification rate rho from replication CSVs.

Reads results/vms5_k4/raw.csv and results/vms5_k16/raw.csv and writes
paper_q1_v3/figures/delta_vs_rho.pdf (mean +/- SE across the 20 seeds,
averaging over the 12 cells per rho; no bootstrap).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "paper_q1_v3/figures/delta_vs_rho.pdf"


def compute_curve(csv_path: Path, ref: str) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    df = pd.read_csv(csv_path)
    piv = df.pivot_table(
        index=["learner", "noise_type", "noise", "rho", "seed"],
        columns="method",
        values="acc",
    )
    rhos = np.array(sorted(df["rho"].unique()), dtype=float)
    means, ses = [], []
    for rho in rhos:
        sub = piv.xs(rho, level="rho")
        seed_diff = ((sub["vms_stack_cal"] - sub[ref]) * 100.0).groupby(level="seed").mean()
        means.append(float(seed_diff.mean()))
        ses.append(float(seed_diff.std(ddof=1) / np.sqrt(len(seed_diff))))
    return rhos, np.array(means), np.array(ses)


def main() -> None:
    cohorts = [
        ("K=4 actions", ROOT / "results/vms5_k4/raw.csv", "#1f77b4", "o"),
        ("K=16 actions", ROOT / "results/vms5_k16/raw.csv", "#d95f02", "s"),
    ]
    panels = [
        ("glc", r"$\Delta$ vs. GLC (pp)", True),
        ("verified_only", r"$\Delta$ vs. verified-only (pp)", False),
    ]

    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.75), constrained_layout=True)
    x_pos = np.arange(4, dtype=float)
    offsets = [-0.04, 0.04]

    for ax, (ref, ylabel, zero_line) in zip(axes, panels):
        if zero_line:
            ax.axhline(0.0, color="#666666", linestyle="--", linewidth=0.9, zorder=1)
        for (label, path, color, marker), off in zip(cohorts, offsets):
            rhos, means, ses = compute_curve(path, ref)
            ax.errorbar(
                x_pos + off,
                means,
                yerr=ses,
                color=color,
                marker=marker,
                markersize=4.5,
                linewidth=1.5,
                capsize=3,
                label=label,
                zorder=3,
            )
        ax.set_xticks(x_pos)
        ax.set_xticklabels([f"{r:g}" for r in rhos], fontsize=8.5)
        ax.set_xlabel(r"Verification rate $\rho$", fontsize=9)
        ax.set_ylabel(ylabel, fontsize=9)
        ax.tick_params(axis="y", labelsize=8.5)
        ax.grid(axis="y", linestyle=":", alpha=0.5)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    axes[0].set_title("Gain over GLC across budgets", fontsize=9.5)
    axes[1].set_title("Gain over verified-only across budgets", fontsize=9.5)
    axes[1].legend(loc="upper right", fontsize=8, frameon=True, framealpha=0.9)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, format="pdf")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
