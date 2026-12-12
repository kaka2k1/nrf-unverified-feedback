# WP3C GPU coverage

**Complete.** 0 seed-condition blocks remain.

Coverage requires every planned method to finish on a seed. Archived rows retain their provenance.

| Model | Noise | ρ | Complete / Planned | Archived |
|---|---|---:|---:|---:|
| Qwen3-0.6B | context | .05 | 5/5 | 0 |
| Qwen3-0.6B | context | .25 | 5/5 | 0 |

## Measured accuracy

Intervals are paired seed-bootstrap percentile intervals, and Holm adjusts measured two-sided sign-flip
comparisons within this job. Historical rows list their sources in coverage.csv.
Where a completed grid mixes historical and local cohorts, cohort and hardware may affect the estimate.

| Model | Noise | ρ | Method | n | Accuracy [95% CI] | Δ vs verified-only [95% CI] | Holm p |
|---|---|---:|---|---:|---|---|---:|
| Qwen3-0.6B | context | 0.05 | ctx_eb | 5 | 17.60 [7.64, 27.56] | -27.60 [-43.12, -12.08] | 0.625 |
| Qwen3-0.6B | context | 0.05 | ctx_eb_smallloss | 5 | 26.20 [23.36, 29.76] | -19.00 [-24.08, -14.40] | 0.625 |
| Qwen3-0.6B | context | 0.05 | naive | 5 | 11.20 [1.92, 20.48] | -34.00 [-45.64, -23.64] | 0.625 |
| Qwen3-0.6B | context | 0.05 | small_loss | 5 | 17.48 [7.96, 27.00] | -27.72 [-40.36, -15.76] | 0.625 |
| Qwen3-0.6B | context | 0.05 | source_prior | 5 | 18.84 [9.04, 26.88] | -26.36 [-39.64, -15.60] | 0.625 |
| Qwen3-0.6B | context | 0.05 | verified_only | 5 | 45.20 [39.56, 51.04] | — | — |
| Qwen3-0.6B | context | 0.25 | ctx_eb | 5 | 20.20 [14.36, 26.04] | -31.68 [-36.40, -26.36] | 0.625 |
| Qwen3-0.6B | context | 0.25 | ctx_eb_smallloss | 5 | 28.36 [25.68, 31.04] | -23.52 [-27.32, -20.16] | 0.625 |
| Qwen3-0.6B | context | 0.25 | naive | 5 | 9.08 [3.32, 16.41] | -42.80 [-52.44, -31.44] | 0.625 |
| Qwen3-0.6B | context | 0.25 | small_loss | 5 | 27.40 [26.20, 28.56] | -24.48 [-29.68, -20.32] | 0.625 |
| Qwen3-0.6B | context | 0.25 | source_prior | 5 | 9.56 [3.20, 18.56] | -42.32 [-53.20, -29.96] | 0.625 |
| Qwen3-0.6B | context | 0.25 | verified_only | 5 | 51.88 [47.72, 57.72] | — | — |
