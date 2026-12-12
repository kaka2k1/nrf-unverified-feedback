# WP3A GPU coverage

**Complete.** 0 seed-condition blocks remain.

Coverage requires every planned method to finish on a seed. Archived rows retain their provenance.
Historical .1/.25 T4 cohorts use batch 8 and no gradient checkpointing. Local low-budget cohorts
use batch 2 with checkpointing. Each archived seed is reused as a whole paired block.

| Model | Noise | ρ | Complete / Planned | Archived |
|---|---|---:|---:|---:|
| Qwen3-0.6B | context | .02 | 10/10 | 5 |
| Qwen3-0.6B | context | .05 | 10/10 | 5 |
| Qwen3-0.6B | context | .1 | 10/10 | 0 |
| Qwen3-0.6B | context | .25 | 10/10 | 0 |
| Qwen3-0.6B | source | .02 | 10/10 | 5 |
| Qwen3-0.6B | source | .05 | 10/10 | 5 |
| Qwen3-0.6B | source | .1 | 10/10 | 0 |
| Qwen3-0.6B | source | .25 | 10/10 | 0 |
| Qwen3-1.7B | context | .02 | 10/10 | 0 |
| Qwen3-1.7B | context | .05 | 10/10 | 0 |
| Qwen3-1.7B | context | .1 | 10/10 | 0 |
| Qwen3-1.7B | context | .25 | 10/10 | 0 |
| Qwen3-1.7B | source | .02 | 10/10 | 0 |
| Qwen3-1.7B | source | .05 | 10/10 | 0 |
| Qwen3-1.7B | source | .1 | 10/10 | 0 |
| Qwen3-1.7B | source | .25 | 10/10 | 0 |

## Measured accuracy

Intervals are paired seed-bootstrap percentile intervals, and Holm adjusts measured two-sided sign-flip
comparisons within this job. Archived rows are historical evidence; see coverage.csv for provenance.
Where a completed grid mixes historical and local cohorts, cohort and hardware may affect the estimate.

| Model | Noise | ρ | Method | n | Accuracy [95% CI] | Δ vs verified-only [95% CI] | Holm p |
|---|---|---:|---|---:|---|---|---:|
| Qwen3-0.6B | context | 0.02 | ca_eb | 10 | 85.74 [83.40, 87.70] | -2.56 [-3.88, -1.50] | 0.09375 |
| Qwen3-0.6B | context | 0.02 | ctx_eb | 10 | 83.76 [80.40, 86.56] | -4.54 [-8.20, -1.56] | 0.625 |
| Qwen3-0.6B | context | 0.02 | source_prior | 10 | 77.92 [71.94, 83.54] | -10.38 [-16.00, -5.04] | 0.3203 |
| Qwen3-0.6B | context | 0.02 | verified_only | 10 | 88.30 [86.82, 89.74] | — | — |
| Qwen3-0.6B | context | 0.05 | ca_eb | 10 | 86.74 [84.78, 88.64] | -1.96 [-3.36, -0.48] | 1 |
| Qwen3-0.6B | context | 0.05 | ctx_eb | 10 | 83.32 [79.22, 86.76] | -5.38 [-8.50, -2.30] | 0.5469 |
| Qwen3-0.6B | context | 0.05 | source_prior | 10 | 82.44 [79.66, 84.98] | -6.26 [-9.02, -3.68] | 0.09375 |
| Qwen3-0.6B | context | 0.05 | verified_only | 10 | 88.70 [86.38, 90.84] | — | — |
| Qwen3-0.6B | context | 0.1 | ca_eb | 10 | 91.30 [89.50, 93.00] | +0.10 [-1.02, +1.10] | 1 |
| Qwen3-0.6B | context | 0.1 | ctx_eb | 10 | 90.98 [88.80, 93.00] | -0.22 [-1.58, +1.14] | 1 |
| Qwen3-0.6B | context | 0.1 | source_prior | 10 | 89.34 [86.60, 91.90] | -1.86 [-3.74, +0.08] | 1 |
| Qwen3-0.6B | context | 0.1 | verified_only | 10 | 91.20 [89.26, 92.88] | — | — |
| Qwen3-0.6B | context | 0.25 | ca_eb | 10 | 93.84 [92.38, 95.14] | +0.84 [-0.28, +1.96] | 1 |
| Qwen3-0.6B | context | 0.25 | ctx_eb | 10 | 92.72 [91.12, 94.22] | -0.28 [-1.36, +0.78] | 1 |
| Qwen3-0.6B | context | 0.25 | source_prior | 10 | 91.80 [89.44, 93.74] | -1.20 [-3.10, +0.62] | 1 |
| Qwen3-0.6B | context | 0.25 | verified_only | 10 | 93.00 [91.60, 94.36] | — | — |
| Qwen3-0.6B | source | 0.02 | ca_eb | 10 | 85.18 [82.70, 87.20] | -2.72 [-4.16, -1.30] | 0.3203 |
| Qwen3-0.6B | source | 0.02 | ctx_eb | 10 | 81.18 [76.34, 85.54] | -6.72 [-10.40, -3.16] | 0.3809 |
| Qwen3-0.6B | source | 0.02 | source_prior | 10 | 81.92 [77.22, 85.96] | -5.98 [-9.56, -2.70] | 0.4453 |
| Qwen3-0.6B | source | 0.02 | verified_only | 10 | 87.90 [86.02, 89.58] | — | — |
| Qwen3-0.6B | source | 0.05 | ca_eb | 10 | 85.66 [83.04, 88.02] | -2.90 [-3.96, -1.84] | 0.09375 |
| Qwen3-0.6B | source | 0.05 | ctx_eb | 10 | 83.20 [80.74, 85.66] | -5.36 [-8.00, -2.70] | 0.4453 |
| Qwen3-0.6B | source | 0.05 | source_prior | 10 | 83.78 [80.18, 86.88] | -4.78 [-7.80, -2.10] | 0.4453 |
| Qwen3-0.6B | source | 0.05 | verified_only | 10 | 88.56 [86.10, 90.62] | — | — |
| Qwen3-0.6B | source | 0.1 | ca_eb | 10 | 92.06 [90.54, 93.32] | +0.54 [-0.72, +1.86] | 1 |
| Qwen3-0.6B | source | 0.1 | ctx_eb | 10 | 90.62 [88.10, 92.70] | -0.90 [-2.56, +0.64] | 1 |
| Qwen3-0.6B | source | 0.1 | source_prior | 10 | 90.44 [87.80, 92.56] | -1.08 [-3.02, +0.66] | 1 |
| Qwen3-0.6B | source | 0.1 | verified_only | 10 | 91.52 [89.66, 93.18] | — | — |
| Qwen3-0.6B | source | 0.25 | ca_eb | 10 | 94.20 [92.82, 95.48] | +0.16 [-0.74, +1.02] | 1 |
| Qwen3-0.6B | source | 0.25 | ctx_eb | 10 | 92.84 [90.96, 94.54] | -1.20 [-2.76, +0.24] | 1 |
| Qwen3-0.6B | source | 0.25 | source_prior | 10 | 92.96 [91.16, 94.58] | -1.08 [-2.60, +0.20] | 1 |
| Qwen3-0.6B | source | 0.25 | verified_only | 10 | 94.04 [93.18, 94.84] | — | — |
| Qwen3-1.7B | context | 0.02 | ca_eb | 10 | 86.42 [83.62, 88.72] | -1.94 [-3.78, +0.06] | 1 |
| Qwen3-1.7B | context | 0.02 | ctx_eb | 10 | 87.68 [85.80, 89.64] | -0.68 [-2.64, +1.18] | 1 |
| Qwen3-1.7B | context | 0.02 | source_prior | 10 | 82.22 [77.44, 86.90] | -6.14 [-9.62, -2.26] | 0.5977 |
| Qwen3-1.7B | context | 0.02 | verified_only | 10 | 88.36 [86.70, 89.94] | — | — |
| Qwen3-1.7B | context | 0.05 | ca_eb | 10 | 85.52 [82.72, 88.16] | -3.28 [-5.06, -1.56] | 0.2461 |
| Qwen3-1.7B | context | 0.05 | ctx_eb | 10 | 85.98 [83.58, 88.22] | -2.82 [-4.10, -1.64] | 0.1719 |
| Qwen3-1.7B | context | 0.05 | source_prior | 10 | 85.50 [82.94, 88.02] | -3.30 [-5.66, -0.80] | 1 |
| Qwen3-1.7B | context | 0.05 | verified_only | 10 | 88.80 [86.98, 90.52] | — | — |
| Qwen3-1.7B | context | 0.1 | ca_eb | 10 | 90.98 [89.32, 92.36] | -0.18 [-1.18, +0.88] | 1 |
| Qwen3-1.7B | context | 0.1 | ctx_eb | 10 | 91.38 [89.24, 93.38] | +0.22 [-1.40, +2.02] | 1 |
| Qwen3-1.7B | context | 0.1 | source_prior | 10 | 89.92 [87.58, 91.98] | -1.24 [-2.92, +0.50] | 1 |
| Qwen3-1.7B | context | 0.1 | verified_only | 10 | 91.16 [89.90, 92.40] | — | — |
| Qwen3-1.7B | context | 0.25 | ca_eb | 10 | 92.50 [90.74, 94.04] | -0.76 [-1.52, -0.06] | 1 |
| Qwen3-1.7B | context | 0.25 | ctx_eb | 10 | 92.98 [91.40, 94.36] | -0.28 [-1.10, +0.58] | 1 |
| Qwen3-1.7B | context | 0.25 | source_prior | 10 | 91.36 [89.60, 93.00] | -1.90 [-2.54, -1.14] | 0.1719 |
| Qwen3-1.7B | context | 0.25 | verified_only | 10 | 93.26 [91.82, 94.72] | — | — |
| Qwen3-1.7B | source | 0.02 | ca_eb | 10 | 85.74 [83.70, 87.76] | -3.48 [-5.62, -1.20] | 0.8203 |
| Qwen3-1.7B | source | 0.02 | ctx_eb | 10 | 85.78 [83.16, 87.92] | -3.44 [-4.84, -2.04] | 0.09375 |
| Qwen3-1.7B | source | 0.02 | source_prior | 10 | 86.30 [83.24, 88.70] | -2.92 [-4.74, -1.16] | 0.666 |
| Qwen3-1.7B | source | 0.02 | verified_only | 10 | 89.22 [87.36, 90.78] | — | — |
| Qwen3-1.7B | source | 0.05 | ca_eb | 10 | 86.46 [84.14, 88.62] | -2.88 [-4.46, -1.20] | 0.5977 |
| Qwen3-1.7B | source | 0.05 | ctx_eb | 10 | 86.10 [84.30, 87.80] | -3.24 [-5.88, -0.82] | 1 |
| Qwen3-1.7B | source | 0.05 | source_prior | 10 | 86.32 [84.56, 88.08] | -3.02 [-5.38, -0.84] | 1 |
| Qwen3-1.7B | source | 0.05 | verified_only | 10 | 89.34 [87.72, 90.80] | — | — |
| Qwen3-1.7B | source | 0.1 | ca_eb | 10 | 91.44 [90.04, 92.80] | -0.20 [-1.04, +0.58] | 1 |
| Qwen3-1.7B | source | 0.1 | ctx_eb | 10 | 91.62 [90.30, 92.80] | -0.02 [-0.94, +0.74] | 1 |
| Qwen3-1.7B | source | 0.1 | source_prior | 10 | 91.52 [90.06, 92.84] | -0.12 [-1.18, +0.82] | 1 |
| Qwen3-1.7B | source | 0.1 | verified_only | 10 | 91.64 [90.48, 92.72] | — | — |
| Qwen3-1.7B | source | 0.25 | ca_eb | 10 | 92.26 [90.48, 93.68] | -1.40 [-3.12, -0.18] | 1 |
| Qwen3-1.7B | source | 0.25 | ctx_eb | 10 | 93.50 [92.30, 94.76] | -0.16 [-1.26, +0.86] | 1 |
| Qwen3-1.7B | source | 0.25 | source_prior | 10 | 93.30 [91.76, 94.76] | -0.36 [-1.40, +0.56] | 1 |
| Qwen3-1.7B | source | 0.25 | verified_only | 10 | 93.66 [92.84, 94.52] | — | — |
