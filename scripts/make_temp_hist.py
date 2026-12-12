"""Plot learned temperature histograms for VMS-Stack-Cal from ablation CSV logs.

Reads results/abl_{k4,k16,lex_k4,lex_k16}/raw.csv (column `meta` on `vms_stack_cal` rows)
and writes paper_q1_v3/figures/temp_hist.pdf.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "paper_q1_v3/figures/temp_hist.pdf"
COHORTS = [
    ("abl_k4", "Synthetic 4 actions (K4)"),
    ("abl_k16", "Synthetic 16 actions (K16)"),
    ("abl_lex_k4", "Lexical 4 actions (Lex K4)"),
    ("abl_lex_k16", "Lexical 16 actions (Lex K16)"),
]


def main():
    fig, axes = plt.subplots(2, 2, figsize=(7.2, 4.8), sharex=True, sharey=False, constrained_layout=True)
    grid_edges = np.linspace(-1.025, 1.025, 42)  # centers match 10^(-1 + q/20), q=0..40

    for ax, (directory, title) in zip(axes.flat, COHORTS):
        df = pd.read_csv(ROOT / f"results/{directory}/raw.csv")
        rows = df[df.method == "vms_stack_cal"]
        temps, globals_t = [], []
        for raw_meta in rows.meta.dropna():
            meta = json.loads(raw_meta)
            temps.extend(float(v) for v in meta["temps"].values())
            globals_t.append(float(meta["global_T"]))
        arr = np.asarray(temps, float)
        garr = np.asarray(globals_t, float)
        log_t = np.log10(arr)

        ax.hist(log_t, bins=grid_edges, density=True, color="#2b5c8f", alpha=0.85, edgecolor="white", linewidth=0.3)
        ax.axvline(0.0, color="#b22222", linestyle="--", linewidth=1.1, label="$T=1$")
        med_t = float(np.median(arr))
        med_g = float(np.median(garr))
        ax.axvline(np.log10(med_t), color="#1b7837", linestyle="-", linewidth=1.1, label=f"Med. $T={med_t:.2f}$")
        ax.axvline(np.log10(med_g), color="#d95f02", linestyle=":", linewidth=1.3, label=f"Global $T={med_g:.2f}$")

        pct_lt1 = 100.0 * np.mean(arr < 1.0)
        ax.set_title(f"{title}\n({pct_lt1:.1f}% < 1, $n={len(arr):,}$)", fontsize=8.5)
        ax.legend(loc="upper right", fontsize=7.0, frameon=True, framealpha=0.9)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(labelsize=7.5)

    ticks = [0.1, 0.25, 0.5, 1.0, 2.5, 10.0]
    for ax in axes[1]:
        ax.set_xticks([np.log10(t) for t in ticks])
        ax.set_xticklabels([f"{t:g}" for t in ticks])
        ax.set_xlabel("Learned temperature $T$ (log scale)", fontsize=8.5)
    for ax in axes[:, 0]:
        ax.set_ylabel("Density", fontsize=8.5)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, format="pdf")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
