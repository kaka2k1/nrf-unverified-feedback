# v2_synth_k16 CPU grid

Seeds 20–39. Accuracy and paired differences use 10,000 percentile seed bootstrap replicates.
Holm adjusts all 720 exact two-sided sign-flip comparisons of hybrid against individual baselines.
The best baseline maximizes observed cell accuracy, excluding the oracle. The displayed CIs are pointwise.
Exchange rates use the running-maximum verified-only curve. Infinity denotes an upper-censored rate.
Zero denotes accuracy at or below the no-verification floor.

Hybrid strictly leads in 20/48 cells and trails in 27/48. Holm-significant wins and losses were 0 and 0, respectively.

| Condition | ρ | Best baseline | Hybrid % | Best % | Δ pp [95% CI] | Holm p |
|---|---:|---|---:|---:|---|---:|
| bge_base, context, 0.2 | 0.02 | verifier_corrected | 91.33 | 91.49 | -0.16 [-1.15, +0.74] | 1 |
| bge_base, context, 0.2 | 0.05 | small_loss | 92.65 | 92.15 | +0.50 [+0.04, +0.96] | 1 |
| bge_base, context, 0.2 | 0.1 | small_loss | 92.76 | 92.52 | +0.24 [-0.18, +0.66] | 1 |
| bge_base, context, 0.2 | 0.25 | small_loss | 93.20 | 93.12 | +0.08 [-0.30, +0.44] | 1 |
| bge_base, context, 0.4 | 0.02 | small_loss | 85.43 | 87.21 | -1.78 [-4.27, +0.40] | 1 |
| bge_base, context, 0.4 | 0.05 | small_loss | 89.18 | 89.22 | -0.04 [-0.74, +0.64] | 1 |
| bge_base, context, 0.4 | 0.1 | small_loss | 90.14 | 90.04 | +0.10 [-0.37, +0.61] | 1 |
| bge_base, context, 0.4 | 0.25 | coteach | 91.99 | 91.99 | +0.00 [-0.44, +0.44] | 1 |
| bge_base, source, 0.4 | 0.02 | small_loss | 85.90 | 87.83 | -1.93 [-4.24, -0.22] | 1 |
| bge_base, source, 0.4 | 0.05 | small_loss | 89.12 | 89.05 | +0.07 [-0.45, +0.57] | 1 |
| bge_base, source, 0.4 | 0.1 | coteach | 89.81 | 89.65 | +0.16 [-0.62, +0.96] | 1 |
| bge_base, source, 0.4 | 0.25 | small_loss | 91.41 | 91.58 | -0.17 [-0.47, +0.17] | 1 |
| bge_base, uniform, 0.2 | 0.02 | source_prior | 91.09 | 91.35 | -0.26 [-1.09, +0.48] | 1 |
| bge_base, uniform, 0.2 | 0.05 | source_prior | 92.14 | 91.64 | +0.50 [+0.03, +0.95] | 1 |
| bge_base, uniform, 0.2 | 0.1 | small_loss | 92.38 | 92.30 | +0.08 [-0.37, +0.52] | 1 |
| bge_base, uniform, 0.2 | 0.25 | coteach | 93.26 | 93.16 | +0.10 [-0.34, +0.51] | 1 |
| bge_small, context, 0.2 | 0.02 | verifier_corrected | 87.06 | 88.56 | -1.50 [-2.74, -0.36] | 1 |
| bge_small, context, 0.2 | 0.05 | source_prior | 89.42 | 89.09 | +0.33 [-0.11, +0.78] | 1 |
| bge_small, context, 0.2 | 0.1 | small_loss | 89.38 | 89.29 | +0.09 [-0.44, +0.73] | 1 |
| bge_small, context, 0.2 | 0.25 | ctx_eb | 90.42 | 90.39 | +0.03 [-0.38, +0.47] | 1 |
| bge_small, context, 0.4 | 0.02 | small_loss | 78.94 | 82.50 | -3.56 [-7.05, -0.41] | 1 |
| bge_small, context, 0.4 | 0.05 | coteach | 84.93 | 84.33 | +0.60 [-0.51, +1.87] | 1 |
| bge_small, context, 0.4 | 0.1 | coteach | 85.97 | 85.58 | +0.39 [-0.58, +1.58] | 1 |
| bge_small, context, 0.4 | 0.25 | small_loss | 88.35 | 88.69 | -0.34 [-0.81, +0.12] | 1 |
| bge_small, source, 0.4 | 0.02 | small_loss | 80.51 | 83.25 | -2.74 [-5.50, -0.62] | 1 |
| bge_small, source, 0.4 | 0.05 | small_loss | 84.55 | 84.30 | +0.25 [-0.37, +0.81] | 1 |
| bge_small, source, 0.4 | 0.1 | small_loss | 85.65 | 85.63 | +0.02 [-0.61, +0.67] | 1 |
| bge_small, source, 0.4 | 0.25 | coteach | 87.63 | 88.21 | -0.58 [-1.04, -0.09] | 1 |
| bge_small, uniform, 0.2 | 0.02 | verifier_corrected | 87.48 | 88.04 | -0.56 [-1.75, +0.47] | 1 |
| bge_small, uniform, 0.2 | 0.05 | verifier_corrected | 89.01 | 88.53 | +0.48 [-0.22, +1.16] | 1 |
| bge_small, uniform, 0.2 | 0.1 | small_loss | 89.46 | 89.29 | +0.17 [-0.54, +0.89] | 1 |
| bge_small, uniform, 0.2 | 0.25 | small_loss | 90.12 | 90.52 | -0.40 [-0.71, -0.08] | 1 |
| tfidf, context, 0.2 | 0.02 | verifier_corrected | 89.23 | 91.09 | -1.86 [-3.15, -0.67] | 1 |
| tfidf, context, 0.2 | 0.05 | source_prior | 91.46 | 91.61 | -0.15 [-0.76, +0.42] | 1 |
| tfidf, context, 0.2 | 0.1 | ctx_eb | 91.60 | 91.98 | -0.38 [-0.93, +0.14] | 1 |
| tfidf, context, 0.2 | 0.25 | ctx_eb | 92.35 | 92.70 | -0.35 [-0.73, +0.00] | 1 |
| tfidf, context, 0.4 | 0.02 | small_loss | 80.80 | 84.15 | -3.35 [-6.52, -0.59] | 1 |
| tfidf, context, 0.4 | 0.05 | small_loss | 86.48 | 86.64 | -0.16 [-1.16, +0.90] | 1 |
| tfidf, context, 0.4 | 0.1 | ctx_eb | 87.88 | 87.99 | -0.11 [-1.19, +1.10] | 1 |
| tfidf, context, 0.4 | 0.25 | ctx_eb | 90.68 | 91.47 | -0.79 [-1.50, -0.09] | 1 |
| tfidf, source, 0.4 | 0.02 | small_loss | 82.45 | 85.09 | -2.64 [-5.56, -0.24] | 1 |
| tfidf, source, 0.4 | 0.05 | source_prior | 86.92 | 86.12 | +0.80 [+0.05, +1.57] | 1 |
| tfidf, source, 0.4 | 0.1 | source_prior | 87.89 | 87.93 | -0.04 [-0.83, +0.76] | 1 |
| tfidf, source, 0.4 | 0.25 | small_loss | 90.64 | 91.14 | -0.50 [-0.94, -0.01] | 1 |
| tfidf, uniform, 0.2 | 0.02 | source_prior | 89.98 | 91.37 | -1.39 [-2.82, -0.18] | 1 |
| tfidf, uniform, 0.2 | 0.05 | source_prior | 91.28 | 91.62 | -0.34 [-0.84, +0.11] | 1 |
| tfidf, uniform, 0.2 | 0.1 | ctx_eb | 92.04 | 91.93 | +0.11 [-0.31, +0.55] | 1 |
| tfidf, uniform, 0.2 | 0.25 | ctx_eb | 92.47 | 92.70 | -0.23 [-0.63, +0.16] | 1 |
