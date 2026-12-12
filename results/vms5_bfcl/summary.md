# VMS summary — results/vms5_bfcl

cells: 4, seeds/cell: 20

- **vms_1se vs best_fixed**: mean Δ -0.31 pts; higher mean in 0/4, lower in 4; Holm wins 0, Holm losses 0; min Δ -0.57
- **vms_1se vs verified_only**: mean Δ +0.44 pts; higher mean in 3/4, lower in 1; Holm wins 0, Holm losses 0; min Δ -0.08
- **vms_lite vs best_fixed**: mean Δ -0.43 pts; higher mean in 0/4, lower in 4; Holm wins 0, Holm losses 0; min Δ -0.50
- **vms_lite vs verified_only**: mean Δ +0.32 pts; higher mean in 3/4, lower in 1; Holm wins 0, Holm losses 0; min Δ -0.40
- **vms_max vs best_fixed**: mean Δ -0.17 pts; higher mean in 0/4, lower in 4; Holm wins 0, Holm losses 0; min Δ -0.37
- **vms_max vs verified_only**: mean Δ +0.59 pts; higher mean in 3/4, lower in 1; Holm wins 0, Holm losses 0; min Δ -0.07
- **vms_stack vs best_fixed**: mean Δ -0.52 pts; higher mean in 0/4, lower in 4; Holm wins 0, Holm losses 3; min Δ -0.70
- **vms_stack vs verified_only**: mean Δ +0.23 pts; higher mean in 3/4, lower in 1; Holm wins 0, Holm losses 0; min Δ -0.43
- **vms_stack_cal vs best_fixed**: mean Δ +0.06 pts; higher mean in 3/4, lower in 1; Holm wins 0, Holm losses 0; min Δ -0.03
- **vms_stack_cal vs verified_only**: mean Δ +0.81 pts; higher mean in 4/4, lower in 0; Holm wins 3, Holm losses 0; min Δ +0.07

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 1.75 | 2.13 |
| naive | 1.39 | 1.65 |
| verifier_corrected | 1.20 | 1.50 |
| source_prior | 1.09 | 1.13 |
| ctx_eb | 1.03 | 1.12 |
| ca_eb | 1.85 | 2.22 |
| small_loss | 1.59 | 1.70 |
| coteach | 1.94 | 2.17 |
| vms_1se | 1.30 | 1.45 |
| vms_max | 1.16 | 1.25 |
| vms_lite | 1.42 | 1.47 |
| vms_stack | 1.51 | 1.58 |
| vms_stack_cal | 0.93 | 0.98 |

## Per cell (vms_1se)

| learner   |   rho | rule    | ref           | ref_method         |   n |    acc |   ref_acc |   delta |     lo |    hi |     p |   regret |   p_holm |
|:----------|------:|:--------|:--------------|:-------------------|----:|-------:|----------:|--------:|-------:|------:|------:|---------:|---------:|
| bge_small |  0.02 | vms_1se | verified_only | verified_only      |  20 | 86.667 |    85.983 |   0.683 |  0.2   | 1.217 | 0.023 |    1.45  |    0.094 |
| bge_small |  0.02 | vms_1se | best_fixed    | verifier_corrected |  20 | 86.667 |    87.233 |  -0.567 | -1.367 | 0.117 | 0.188 |    1.45  |    0.751 |
| bge_small |  0.05 | vms_1se | verified_only | verified_only      |  20 | 86.917 |    86.183 |   0.733 |  0     | 1.467 | 0.084 |    1.35  |    0.252 |
| bge_small |  0.05 | vms_1se | best_fixed    | ctx_eb             |  20 | 86.917 |    87.25  |  -0.333 | -1     | 0.267 | 0.379 |    1.35  |    1     |
| bge_small |  0.1  | vms_1se | verified_only | verified_only      |  20 | 87.083 |    86.65  |   0.433 | -0.067 | 0.967 | 0.149 |    1.283 |    0.299 |
| bge_small |  0.1  | vms_1se | best_fixed    | ctx_eb             |  20 | 87.083 |    87.25  |  -0.167 | -0.667 | 0.283 | 0.567 |    1.283 |    1     |
| bge_small |  0.25 | vms_1se | verified_only | verified_only      |  20 | 87.467 |    87.55  |  -0.083 | -0.417 | 0.283 | 0.734 |    1.133 |    0.734 |
| bge_small |  0.25 | vms_1se | best_fixed    | ctx_eb             |  20 | 87.467 |    87.65  |  -0.183 | -0.717 | 0.35  | 0.553 |    1.133 |    1     |

## Picks (vms_1se)

|                     | pick                                                       |
|:--------------------|:-----------------------------------------------------------|
| ('bge_small', 0.02) | verified_only@1.0:9, naive@1.0:6, source_prior@1.0:2       |
| ('bge_small', 0.05) | verified_only@1.0:8, ctx_eb@1.0:3, source_prior@1.0:3      |
| ('bge_small', 0.1)  | verified_only@1.0:9, naive@1.0:3, verifier_corrected@1.0:2 |
| ('bge_small', 0.25) | verified_only@1.0:11, source_prior@0.25:4, ctx_eb@1.0:2    |