# VMS summary — results/vms4_bfcl

cells: 4, seeds/cell: 20

- **vms_1se vs best_fixed**: mean Δ +0.18 pts; higher mean in 2/4, lower in 2; Holm wins 0, Holm losses 0; min Δ -0.40
- **vms_1se vs verified_only**: mean Δ +0.36 pts; higher mean in 3/4, lower in 1; Holm wins 0, Holm losses 0; min Δ -0.20
- **vms_lite vs best_fixed**: mean Δ +0.05 pts; higher mean in 2/4, lower in 2; Holm wins 0, Holm losses 0; min Δ -0.23
- **vms_lite vs verified_only**: mean Δ +0.23 pts; higher mean in 2/4, lower in 2; Holm wins 0, Holm losses 0; min Δ -0.50
- **vms_max vs best_fixed**: mean Δ +0.20 pts; higher mean in 3/4, lower in 1; Holm wins 0, Holm losses 0; min Δ -0.12
- **vms_max vs verified_only**: mean Δ +0.39 pts; higher mean in 2/4, lower in 2; Holm wins 1, Holm losses 0; min Δ -0.47
- **vms_stack vs best_fixed**: mean Δ -0.55 pts; higher mean in 0/4, lower in 4; Holm wins 0, Holm losses 2; min Δ -0.68
- **vms_stack vs verified_only**: mean Δ -0.37 pts; higher mean in 2/4, lower in 2; Holm wins 0, Holm losses 1; min Δ -1.37
- **vms_stack_cal vs best_fixed**: mean Δ +0.19 pts; higher mean in 4/4, lower in 0; Holm wins 0, Holm losses 0; min Δ +0.03
- **vms_stack_cal vs verified_only**: mean Δ +0.37 pts; higher mean in 2/4, lower in 2; Holm wins 2, Holm losses 0; min Δ -0.60

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 1.52 | 2.42 |
| naive | 2.07 | 2.57 |
| verifier_corrected | 1.46 | 1.62 |
| source_prior | 1.36 | 1.57 |
| ctx_eb | 1.38 | 1.52 |
| ca_eb | 1.78 | 2.02 |
| small_loss | 1.77 | 1.82 |
| coteach | 2.04 | 2.22 |
| vms_1se | 1.16 | 1.67 |
| vms_max | 1.13 | 1.45 |
| vms_lite | 1.29 | 1.50 |
| vms_stack | 1.89 | 1.95 |
| vms_stack_cal | 1.15 | 1.23 |

## Per cell (vms_1se)

| learner   |   rho | rule    | ref           | ref_method         |   n |    acc |   ref_acc |   delta |     lo |    hi |     p |   regret |   p_holm |
|:----------|------:|:--------|:--------------|:-------------------|----:|-------:|----------:|--------:|-------:|------:|------:|---------:|---------:|
| bge_small |  0.02 | vms_1se | verified_only | verified_only      |  20 | 85.933 |    85.183 |   0.75  |  0.067 | 1.55  | 0.082 |    1.667 |    0.246 |
| bge_small |  0.02 | vms_1se | best_fixed    | source_prior       |  20 | 85.933 |    86.333 |  -0.4   | -1.033 | 0.267 | 0.29  |    1.667 |    0.724 |
| bge_small |  0.05 | vms_1se | verified_only | verified_only      |  20 | 86.467 |    85.7   |   0.767 |  0.233 | 1.383 | 0.02  |    1.267 |    0.08  |
| bge_small |  0.05 | vms_1se | best_fixed    | ctx_eb             |  20 | 86.467 |    86.483 |  -0.017 | -0.517 | 0.45  | 1     |    1.267 |    1     |
| bge_small |  0.1  | vms_1se | verified_only | verified_only      |  20 | 86.85  |    86.717 |   0.133 | -0.367 | 0.7   | 0.688 |    1     |    0.688 |
| bge_small |  0.1  | vms_1se | best_fixed    | ctx_eb             |  20 | 86.85  |    86.517 |   0.333 | -0.167 | 0.833 | 0.241 |    1     |    0.724 |
| bge_small |  0.25 | vms_1se | verified_only | verified_only      |  20 | 87.683 |    87.883 |  -0.2   | -0.533 | 0.1   | 0.312 |    0.7   |    0.625 |
| bge_small |  0.25 | vms_1se | best_fixed    | verifier_corrected |  20 | 87.683 |    86.883 |   0.8   |  0.25  | 1.4   | 0.018 |    0.7   |    0.07  |

## Picks (vms_1se)

|                     | pick                                                       |
|:--------------------|:-----------------------------------------------------------|
| ('bge_small', 0.02) | verified_only@1.0:9, naive@1.0:3, ctx_eb@0.25:2            |
| ('bge_small', 0.05) | verified_only@1.0:8, naive@0.25:4, coteach@1.0:2           |
| ('bge_small', 0.1)  | verified_only@1.0:6, verifier_corrected@1.0:4, naive@1.0:2 |
| ('bge_small', 0.25) | verified_only@1.0:10, source_prior@0.25:3, ctx_eb@0.25:1   |