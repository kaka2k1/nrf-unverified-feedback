# WP3B GPU coverage

**Complete.** 0 seed-condition blocks remain.

Coverage requires every planned method to finish on a seed. Archived rows retain their provenance.

| Model | Noise | ρ | Complete / Planned | Archived |
|---|---|---:|---:|---:|
| Qwen3-4B | context | .05 | 5/5 | 0 |
| Qwen3-4B | context | .25 | 5/5 | 0 |

## Measured accuracy

Intervals are paired seed-bootstrap percentile intervals, and Holm adjusts measured two-sided sign-flip
comparisons within this job. Archived rows are historical evidence; see coverage.csv for provenance.
Where a completed grid mixes historical and local cohorts, cohort and hardware may affect the estimate.

| Model | Noise | ρ | Method | n | Accuracy [95% CI] | Δ vs verified-only [95% CI] | Holm p |
|---|---|---:|---|---:|---|---|---:|
| Qwen3-4B | context | 0.05 | ca_eb | 5 | 85.84 [79.76, 89.48] | -3.36 [-9.64, +0.92] | 1 |
| Qwen3-4B | context | 0.05 | ctx_eb | 5 | 89.24 [88.48, 89.88] | +0.04 [-1.32, +1.48] | 1 |
| Qwen3-4B | context | 0.05 | source_prior | 5 | 85.08 [81.28, 88.64] | -4.12 [-7.40, -1.00] | 0.375 |
| Qwen3-4B | context | 0.05 | verified_only | 5 | 89.20 [88.16, 90.20] | — | — |
| Qwen3-4B | context | 0.25 | ca_eb | 5 | 85.88 [79.92, 89.96] | -3.48 [-8.52, +1.08] | 1 |
| Qwen3-4B | context | 0.25 | ctx_eb | 5 | 89.36 [88.28, 90.56] | +0.00 [-2.48, +2.36] | 1 |
| Qwen3-4B | context | 0.25 | source_prior | 5 | 88.60 [87.68, 89.16] | -0.76 [-2.80, +1.24] | 1 |
| Qwen3-4B | context | 0.25 | verified_only | 5 | 89.36 [87.72, 91.28] | — | — |
