# VMS summary — results/vms_bfcl

cells: 4, seeds/cell: 18

- **vms_1se vs best_fixed**: mean Δ +0.28 pts; higher mean in 3/4, lower in 1; Holm wins 1, Holm losses 0; min Δ -0.17
- **vms_1se vs verified_only**: mean Δ +0.43 pts; higher mean in 4/4, lower in 0; Holm wins 0, Holm losses 0; min Δ +0.02
- **vms_max vs best_fixed**: mean Δ +0.30 pts; higher mean in 3/4, lower in 1; Holm wins 0, Holm losses 0; min Δ -0.26
- **vms_max vs verified_only**: mean Δ +0.45 pts; higher mean in 2/4, lower in 2; Holm wins 1, Holm losses 0; min Δ -0.37

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 1.49 | 2.33 |
| naive | 1.93 | 2.46 |
| source_prior | 1.34 | 1.50 |
| ctx_eb | 1.35 | 1.52 |
| ca_eb | 1.73 | 1.94 |
| vms_1se | 1.06 | 1.54 |
| vms_max | 1.04 | 1.54 |

## Per cell (vms_1se)

| learner   |   rho | rule    | ref           | ref_method    |   n |    acc |   ref_acc |   delta |     lo |    hi |     p |   regret |   p_holm |
|:----------|------:|:--------|:--------------|:--------------|----:|-------:|----------:|--------:|-------:|------:|------:|---------:|---------:|
| bge_small |  0.02 | vms_1se | verified_only | verified_only |  18 | 86.074 |    85.278 |   0.796 |  0.074 | 1.649 | 0.082 |    1.537 |    0.246 |
| bge_small |  0.02 | vms_1se | best_fixed    | source_prior  |  18 | 86.074 |    86.241 |  -0.167 | -0.87  | 0.537 | 0.695 |    1.537 |    1     |
| bge_small |  0.05 | vms_1se | verified_only | verified_only |  18 | 86.519 |    85.704 |   0.815 |  0.222 | 1.5   | 0.029 |    1.148 |    0.117 |
| bge_small |  0.05 | vms_1se | best_fixed    | source_prior  |  18 | 86.519 |    86.463 |   0.056 | -0.481 | 0.537 | 0.893 |    1.148 |    1     |
| bge_small |  0.1  | vms_1se | verified_only | verified_only |  18 | 86.667 |    86.593 |   0.074 | -0.426 | 0.648 | 0.849 |    1.093 |    1     |
| bge_small |  0.1  | vms_1se | best_fixed    | source_prior  |  18 | 86.667 |    86.481 |   0.185 | -0.241 | 0.648 | 0.484 |    1.093 |    1     |
| bge_small |  0.25 | vms_1se | verified_only | verified_only |  18 | 87.926 |    87.907 |   0.019 | -0.278 | 0.241 | 1     |    0.463 |    1     |
| bge_small |  0.25 | vms_1se | best_fixed    | source_prior  |  18 | 87.926 |    86.889 |   1.037 |  0.519 | 1.574 | 0.002 |    0.463 |    0.008 |

## Picks (vms_1se)

|                     | pick                                                     |
|:--------------------|:---------------------------------------------------------|
| ('bge_small', 0.02) | verified_only@1.0:8, naive@1.0:2, ctx_eb@0.25:2          |
| ('bge_small', 0.05) | verified_only@1.0:8, naive@0.25:4, ctx_eb@0.25:2         |
| ('bge_small', 0.1)  | verified_only@1.0:5, naive@1.0:4, ctx_eb@0.5:2           |
| ('bge_small', 0.25) | verified_only@1.0:11, source_prior@0.25:3, ctx_eb@0.25:1 |