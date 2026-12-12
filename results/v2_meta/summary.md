# Tool-selection meta-analysis

Effects are accuracy percentage points relative to verified-only. BFCL and MetaTool each contribute 20
paired seed effects from bge-small. DerSimonian–Laird uses their within-task seed SEs and normal 95% CIs.
Holm is applied to 48 pooled p-values. The CIs are pointwise.
With two tasks, heterogeneity is weakly estimated. The intervals condition on the available items and source pools.
Separate CSV files report each synthetic setting.
MetaTool CSV includes every learner and uses paired seed-bootstrap CIs and exact sign-flip tests with Holm.

Pooled comparisons excluding zero after Holm: 3/48.

| ρ | Method | BFCL Δ | MetaTool Δ | Pooled Δ [95% CI] | τ² | Holm p | Excludes zero |
|---:|---|---:|---:|---|---:|---:|---|
| 0.02 | ca_eb | +0.58 | -0.08 | +0.21 [-0.44, +0.86] | 0.11 | 1 | no |
| 0.02 | conf_filter | -0.63 | -0.67 | -0.65 [-1.06, -0.25] | 0.00 | 0.06895 | no |
| 0.02 | coteach | +0.08 | +0.23 | +0.17 [-0.38, +0.72] | 0.00 | 1 | no |
| 0.02 | ctx_eb | +1.12 | +0.55 | +0.72 [+0.21, +1.23] | 0.03 | 0.2223 | no |
| 0.02 | ctx_eb_smallloss | +0.63 | -0.08 | +0.23 [-0.46, +0.93] | 0.10 | 1 | no |
| 0.02 | mace | +0.97 | +0.75 | +0.82 [+0.32, +1.33] | 0.00 | 0.06114 | no |
| 0.02 | naive | +0.97 | +0.17 | +0.53 [-0.25, +1.32] | 0.17 | 1 | no |
| 0.02 | rgpo_style | +1.07 | +0.38 | +0.64 [-0.01, +1.29] | 0.13 | 1 | no |
| 0.02 | self_train | -0.70 | -0.52 | -0.59 [-0.95, -0.23] | 0.00 | 0.05833 | no |
| 0.02 | small_loss | +0.43 | -0.12 | +0.11 [-0.44, +0.67] | 0.00 | 1 | no |
| 0.02 | source_prior | +1.15 | +0.17 | +0.64 [-0.32, +1.60] | 0.31 | 1 | no |
| 0.02 | verifier_corrected | +1.25 | +0.05 | +0.61 [-0.56, +1.78] | 0.57 | 1 | no |
| 0.05 | ca_eb | -0.08 | +0.03 | -0.01 [-0.54, +0.51] | 0.00 | 1 | no |
| 0.05 | conf_filter | -0.57 | -0.20 | -0.38 [-0.75, -0.00] | 0.00 | 1 | no |
| 0.05 | coteach | -0.08 | +0.17 | +0.05 [-0.57, +0.68] | 0.00 | 1 | no |
| 0.05 | ctx_eb | +1.07 | +0.68 | +0.80 [+0.29, +1.31] | 0.00 | 0.08804 | no |
| 0.05 | ctx_eb_smallloss | +0.27 | +0.13 | +0.19 [-0.46, +0.84] | 0.00 | 1 | no |
| 0.05 | mace | +0.97 | +0.35 | +0.57 [-0.01, +1.16] | 0.02 | 1 | no |
| 0.05 | naive | +0.77 | +0.18 | +0.45 [-0.15, +1.06] | 0.00 | 1 | no |
| 0.05 | rgpo_style | +0.90 | +0.22 | +0.50 [-0.16, +1.16] | 0.08 | 1 | no |
| 0.05 | self_train | -0.48 | -0.33 | -0.40 [-0.83, +0.03] | 0.00 | 1 | no |
| 0.05 | small_loss | +0.47 | -0.05 | +0.14 [-0.50, +0.79] | 0.00 | 1 | no |
| 0.05 | source_prior | +0.95 | +0.47 | +0.69 [+0.10, +1.29] | 0.00 | 0.859 | no |
| 0.05 | verifier_corrected | +0.88 | +0.38 | +0.63 [-0.00, +1.26] | 0.00 | 1 | no |
| 0.1 | ca_eb | -0.50 | -0.20 | -0.35 [-0.77, +0.06] | 0.00 | 1 | no |
| 0.1 | conf_filter | -0.68 | -0.30 | -0.59 [-0.91, -0.26] | 0.00 | 0.02225 | yes |
| 0.1 | coteach | -0.25 | -0.13 | -0.20 [-0.76, +0.37] | 0.00 | 1 | no |
| 0.1 | ctx_eb | +0.60 | +0.52 | +0.54 [+0.21, +0.87] | 0.00 | 0.06101 | no |
| 0.1 | ctx_eb_smallloss | +0.07 | -0.20 | -0.06 [-0.59, +0.48] | 0.00 | 1 | no |
| 0.1 | mace | +0.42 | +0.05 | +0.22 [-0.23, +0.66] | 0.00 | 1 | no |
| 0.1 | naive | +0.30 | -0.12 | +0.10 [-0.44, +0.63] | 0.00 | 1 | no |
| 0.1 | rgpo_style | +0.42 | +0.62 | +0.55 [+0.22, +0.88] | 0.00 | 0.0471 | yes |
| 0.1 | self_train | -0.63 | -0.28 | -0.50 [-0.88, -0.11] | 0.00 | 0.4436 | no |
| 0.1 | small_loss | +0.15 | -0.30 | -0.08 [-0.60, +0.44] | 0.00 | 1 | no |
| 0.1 | source_prior | +0.58 | +0.40 | +0.48 [+0.04, +0.93] | 0.00 | 1 | no |
| 0.1 | verifier_corrected | +0.52 | -0.55 | +0.01 [-1.03, +1.05] | 0.44 | 1 | no |
| 0.25 | ca_eb | -0.42 | -0.02 | -0.25 [-0.68, +0.17] | 0.00 | 1 | no |
| 0.25 | conf_filter | -1.10 | -0.13 | -0.62 [-1.57, +0.33] | 0.41 | 1 | no |
| 0.25 | coteach | -0.52 | -0.00 | -0.29 [-0.79, +0.21] | 0.03 | 1 | no |
| 0.25 | ctx_eb | +0.10 | +0.22 | +0.18 [-0.20, +0.56] | 0.00 | 1 | no |
| 0.25 | ctx_eb_smallloss | -0.70 | -0.13 | -0.46 [-1.01, +0.09] | 0.06 | 1 | no |
| 0.25 | mace | -0.13 | +0.17 | +0.04 [-0.39, +0.46] | 0.00 | 1 | no |
| 0.25 | naive | -0.60 | -0.25 | -0.42 [-0.87, +0.03] | 0.00 | 1 | no |
| 0.25 | rgpo_style | +0.00 | +0.08 | +0.05 [-0.32, +0.42] | 0.00 | 1 | no |
| 0.25 | self_train | -1.02 | -0.63 | -0.83 [-1.20, -0.45] | 0.03 | 0.0007401 | yes |
| 0.25 | small_loss | -0.42 | -0.12 | -0.30 [-0.75, +0.15] | 0.00 | 1 | no |
| 0.25 | source_prior | -0.05 | +0.35 | +0.17 [-0.22, +0.56] | 0.01 | 1 | no |
| 0.25 | verifier_corrected | -0.45 | -0.03 | -0.27 [-0.80, +0.27] | 0.00 | 1 | no |
