# v2_synth_k4 CPU grid

Seeds 20–39. Accuracy and paired differences use 10,000 percentile seed bootstrap replicates.
Holm adjusts all 720 exact two-sided sign-flip comparisons of hybrid against individual baselines.
The best baseline maximizes observed cell accuracy, excluding the oracle. The displayed CIs are pointwise.
Exchange rates use the running-maximum verified-only curve. Infinity denotes an upper-censored rate.
Zero denotes accuracy at or below the no-verification floor.

Hybrid strictly leads in 20/48 cells and trails in 28/48. Holm-significant wins and losses were 0 and 0, respectively.

| Condition | ρ | Best baseline | Hybrid % | Best % | Δ pp [95% CI] | Holm p |
|---|---:|---|---:|---:|---|---:|
| bge_base, context, 0.2 | 0.02 | small_loss | 87.85 | 87.39 | +0.46 [-0.10, +0.98] | 1 |
| bge_base, context, 0.2 | 0.05 | small_loss | 88.44 | 88.27 | +0.17 [-0.43, +0.86] | 1 |
| bge_base, context, 0.2 | 0.1 | small_loss | 88.93 | 89.18 | -0.25 [-0.76, +0.25] | 1 |
| bge_base, context, 0.2 | 0.25 | coteach | 89.60 | 89.47 | +0.13 [-0.46, +0.80] | 1 |
| bge_base, context, 0.4 | 0.02 | ctx_crowd | 83.44 | 84.15 | -0.71 [-2.07, +0.56] | 1 |
| bge_base, context, 0.4 | 0.05 | coteach | 84.74 | 84.48 | +0.26 [-0.75, +1.27] | 1 |
| bge_base, context, 0.4 | 0.1 | coteach | 85.89 | 86.38 | -0.49 [-1.18, +0.23] | 1 |
| bge_base, context, 0.4 | 0.25 | ctx_eb | 88.25 | 88.18 | +0.07 [-0.64, +0.73] | 1 |
| bge_base, source, 0.4 | 0.02 | crowd_seed | 84.19 | 85.25 | -1.06 [-2.47, +0.27] | 1 |
| bge_base, source, 0.4 | 0.05 | coteach | 85.81 | 86.27 | -0.46 [-1.18, +0.19] | 1 |
| bge_base, source, 0.4 | 0.1 | coteach | 86.59 | 86.42 | +0.17 [-0.65, +0.97] | 1 |
| bge_base, source, 0.4 | 0.25 | source_prior | 88.31 | 88.25 | +0.06 [-0.48, +0.57] | 1 |
| bge_base, uniform, 0.2 | 0.02 | rgpo_style | 88.32 | 88.07 | +0.25 [-0.55, +0.95] | 1 |
| bge_base, uniform, 0.2 | 0.05 | small_loss | 89.29 | 88.53 | +0.76 [+0.25, +1.24] | 1 |
| bge_base, uniform, 0.2 | 0.1 | small_loss | 89.60 | 89.31 | +0.29 [-0.15, +0.74] | 1 |
| bge_base, uniform, 0.2 | 0.25 | small_loss | 90.00 | 89.70 | +0.30 [-0.05, +0.66] | 1 |
| bge_small, context, 0.2 | 0.02 | rgpo_style | 86.01 | 85.86 | +0.15 [-0.53, +0.81] | 1 |
| bge_small, context, 0.2 | 0.05 | small_loss | 86.89 | 86.92 | -0.03 [-0.55, +0.47] | 1 |
| bge_small, context, 0.2 | 0.1 | coteach | 87.55 | 88.07 | -0.52 [-1.04, -0.03] | 1 |
| bge_small, context, 0.2 | 0.25 | coteach | 88.11 | 88.09 | +0.02 [-0.46, +0.49] | 1 |
| bge_small, context, 0.4 | 0.02 | ctx_crowd | 81.54 | 81.95 | -0.41 [-1.59, +0.77] | 1 |
| bge_small, context, 0.4 | 0.05 | coteach | 82.81 | 82.54 | +0.27 [-1.02, +1.60] | 1 |
| bge_small, context, 0.4 | 0.1 | coteach | 84.48 | 84.83 | -0.35 [-1.31, +0.57] | 1 |
| bge_small, context, 0.4 | 0.25 | ctx_eb | 86.67 | 86.93 | -0.26 [-0.94, +0.38] | 1 |
| bge_small, source, 0.4 | 0.02 | coteach | 83.24 | 83.48 | -0.24 [-1.26, +0.83] | 1 |
| bge_small, source, 0.4 | 0.05 | coteach | 84.02 | 84.53 | -0.51 [-1.24, +0.20] | 1 |
| bge_small, source, 0.4 | 0.1 | coteach | 84.86 | 84.69 | +0.17 [-0.40, +0.72] | 1 |
| bge_small, source, 0.4 | 0.25 | coteach | 86.95 | 86.91 | +0.04 [-0.57, +0.65] | 1 |
| bge_small, uniform, 0.2 | 0.02 | rgpo_style | 86.54 | 86.35 | +0.19 [-0.48, +0.86] | 1 |
| bge_small, uniform, 0.2 | 0.05 | small_loss | 87.85 | 86.93 | +0.92 [+0.37, +1.46] | 1 |
| bge_small, uniform, 0.2 | 0.1 | small_loss | 88.29 | 87.80 | +0.49 [-0.02, +1.03] | 1 |
| bge_small, uniform, 0.2 | 0.25 | small_loss | 88.47 | 88.64 | -0.17 [-0.46, +0.14] | 1 |
| tfidf, context, 0.2 | 0.02 | rgpo_style | 79.05 | 81.82 | -2.77 [-4.12, -1.48] | 0.2766 |
| tfidf, context, 0.2 | 0.05 | rgpo_style | 81.08 | 81.84 | -0.76 [-1.71, +0.09] | 1 |
| tfidf, context, 0.2 | 0.1 | rgpo_style | 81.28 | 82.49 | -1.21 [-2.07, -0.41] | 1 |
| tfidf, context, 0.2 | 0.25 | ctx_eb | 82.81 | 83.61 | -0.80 [-1.32, -0.28] | 1 |
| tfidf, context, 0.4 | 0.02 | rgpo_style | 72.27 | 72.50 | -0.23 [-1.86, +1.28] | 1 |
| tfidf, context, 0.4 | 0.05 | ctx_eb | 74.49 | 74.26 | +0.23 [-1.54, +2.05] | 1 |
| tfidf, context, 0.4 | 0.1 | ctx_eb | 76.66 | 78.56 | -1.90 [-2.89, -0.93] | 0.518 |
| tfidf, context, 0.4 | 0.25 | ctx_eb | 80.33 | 82.07 | -1.74 [-2.42, -1.03] | 0.08792 |
| tfidf, source, 0.4 | 0.02 | rgpo_style | 72.20 | 73.38 | -1.18 [-2.93, +0.33] | 1 |
| tfidf, source, 0.4 | 0.05 | source_prior | 75.04 | 76.44 | -1.40 [-2.64, -0.26] | 1 |
| tfidf, source, 0.4 | 0.1 | source_prior | 76.39 | 78.10 | -1.71 [-2.72, -0.70] | 1 |
| tfidf, source, 0.4 | 0.25 | ctx_eb | 79.84 | 81.12 | -1.28 [-2.11, -0.48] | 1 |
| tfidf, uniform, 0.2 | 0.02 | rgpo_style | 79.10 | 81.78 | -2.68 [-4.07, -1.43] | 0.1634 |
| tfidf, uniform, 0.2 | 0.05 | rgpo_style | 81.44 | 82.19 | -0.75 [-1.39, -0.12] | 1 |
| tfidf, uniform, 0.2 | 0.1 | rgpo_style | 82.10 | 82.76 | -0.66 [-1.26, -0.06] | 1 |
| tfidf, uniform, 0.2 | 0.25 | source_prior | 83.35 | 83.68 | -0.33 [-0.93, +0.26] | 1 |
