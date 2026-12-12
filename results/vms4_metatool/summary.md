# VMS summary — results/vms4_metatool

cells: 12, seeds/cell: 20

- **vms_1se vs best_fixed**: mean Δ -0.17 pts; higher mean in 1/12, lower in 11; Holm wins 0, Holm losses 0; min Δ -0.48
- **vms_1se vs verified_only**: mean Δ +0.20 pts; higher mean in 8/12, lower in 4; Holm wins 0, Holm losses 0; min Δ -0.27
- **vms_lite vs best_fixed**: mean Δ -0.16 pts; higher mean in 2/12, lower in 10; Holm wins 0, Holm losses 1; min Δ -0.40
- **vms_lite vs verified_only**: mean Δ +0.21 pts; higher mean in 6/12, lower in 6; Holm wins 0, Holm losses 0; min Δ -0.23
- **vms_max vs best_fixed**: mean Δ -0.10 pts; higher mean in 2/12, lower in 10; Holm wins 0, Holm losses 1; min Δ -0.38
- **vms_max vs verified_only**: mean Δ +0.27 pts; higher mean in 7/12, lower in 5; Holm wins 0, Holm losses 0; min Δ -0.15
- **vms_stack vs best_fixed**: mean Δ +0.07 pts; higher mean in 7/12, lower in 5; Holm wins 0, Holm losses 0; min Δ -0.10
- **vms_stack vs verified_only**: mean Δ +0.44 pts; higher mean in 12/12, lower in 0; Holm wins 1, Holm losses 0; min Δ +0.00
- **vms_stack_cal vs best_fixed**: mean Δ +0.04 pts; higher mean in 5/12, lower in 7; Holm wins 0, Holm losses 0; min Δ -0.22
- **vms_stack_cal vs verified_only**: mean Δ +0.40 pts; higher mean in 11/12, lower in 1; Holm wins 2, Holm losses 0; min Δ -0.08

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 1.27 | 2.02 |
| naive | 1.38 | 2.30 |
| verifier_corrected | 1.12 | 1.70 |
| source_prior | 1.02 | 1.80 |
| ctx_eb | 0.99 | 1.75 |
| ca_eb | 1.17 | 1.92 |
| small_loss | 1.08 | 1.97 |
| coteach | 1.15 | 2.15 |
| vms_1se | 1.07 | 1.85 |
| vms_max | 1.00 | 1.73 |
| vms_lite | 1.06 | 1.82 |
| vms_stack | 0.83 | 1.33 |
| vms_stack_cal | 0.86 | 1.48 |

## Per cell (vms_1se)

| learner   |   rho | rule    | ref           | ref_method         |   n |    acc |   ref_acc |   delta |     lo |     hi |     p |   regret |   p_holm |
|:----------|------:|:--------|:--------------|:-------------------|----:|-------:|----------:|--------:|-------:|-------:|------:|---------:|---------:|
| bge_base  |  0.02 | vms_1se | verified_only | verified_only      |  20 | 49.833 |    49.567 |   0.267 | -0.133 |  0.667 | 0.242 |    1.467 |    1     |
| bge_base  |  0.02 | vms_1se | best_fixed    | ctx_eb             |  20 | 49.833 |    50.317 |  -0.483 | -0.917 | -0.05  | 0.061 |    1.467 |    0.676 |
| bge_base  |  0.05 | vms_1se | verified_only | verified_only      |  20 | 50.317 |    49.683 |   0.633 |  0.1   |  1.2   | 0.049 |    1.167 |    0.537 |
| bge_base  |  0.05 | vms_1se | best_fixed    | source_prior       |  20 | 50.317 |    50.6   |  -0.283 | -0.733 |  0.167 | 0.257 |    1.167 |    1     |
| bge_base  |  0.1  | vms_1se | verified_only | verified_only      |  20 | 50.483 |    50.45  |   0.033 | -0.517 |  0.667 | 0.961 |    1.217 |    1     |
| bge_base  |  0.1  | vms_1se | best_fixed    | source_prior       |  20 | 50.483 |    50.633 |  -0.15  | -0.6   |  0.317 | 0.602 |    1.217 |    1     |
| bge_base  |  0.25 | vms_1se | verified_only | verified_only      |  20 | 50.55  |    50.3   |   0.25  | -0.167 |  0.833 | 0.5   |    1.2   |    1     |
| bge_base  |  0.25 | vms_1se | best_fixed    | source_prior       |  20 | 50.55  |    50.633 |  -0.083 | -0.683 |  0.5   | 0.834 |    1.2   |    1     |
| bge_small |  0.02 | vms_1se | verified_only | verified_only      |  20 | 46.133 |    45.7   |   0.433 | -0     |  0.917 | 0.102 |    1.5   |    1     |
| bge_small |  0.02 | vms_1se | best_fixed    | verifier_corrected |  20 | 46.133 |    46.367 |  -0.233 | -0.983 |  0.45  | 0.575 |    1.5   |    1     |
| bge_small |  0.05 | vms_1se | verified_only | verified_only      |  20 | 46.75  |    46     |   0.75  |  0.167 |  1.367 | 0.032 |    1.267 |    0.387 |
| bge_small |  0.05 | vms_1se | best_fixed    | ctx_eb             |  20 | 46.75  |    46.483 |   0.267 | -0.317 |  0.833 | 0.405 |    1.267 |    1     |
| bge_small |  0.1  | vms_1se | verified_only | verified_only      |  20 | 46.567 |    46.133 |   0.433 | -0.267 |  1.15  | 0.275 |    1.583 |    1     |
| bge_small |  0.1  | vms_1se | best_fixed    | verifier_corrected |  20 | 46.567 |    46.583 |  -0.017 | -0.567 |  0.5   | 1     |    1.583 |    1     |
| bge_small |  0.25 | vms_1se | verified_only | verified_only      |  20 | 46.05  |    46.317 |  -0.267 | -0.95  |  0.4   | 0.503 |    1.85  |    1     |
| bge_small |  0.25 | vms_1se | best_fixed    | ctx_eb             |  20 | 46.05  |    46.483 |  -0.433 | -1.083 |  0.233 | 0.24  |    1.85  |    1     |
| tfidf     |  0.02 | vms_1se | verified_only | verified_only      |  20 | 29.983 |    30.033 |  -0.05  | -0.1   |  0     | 0.25  |    0.483 |    1     |
| tfidf     |  0.02 | vms_1se | best_fixed    | coteach            |  20 | 29.983 |    30.267 |  -0.283 | -0.45  | -0.133 | 0.006 |    0.483 |    0.072 |
| tfidf     |  0.05 | vms_1se | verified_only | verified_only      |  20 | 30.2   |    30.267 |  -0.067 | -0.2   |  0     | 1     |    0.367 |    1     |
| tfidf     |  0.05 | vms_1se | best_fixed    | coteach            |  20 | 30.2   |    30.267 |  -0.067 | -0.233 |  0.1   | 0.549 |    0.367 |    1     |
| tfidf     |  0.1  | vms_1se | verified_only | verified_only      |  20 | 30.067 |    30.1   |  -0.033 | -0.1   |  0     | 1     |    0.383 |    1     |
| tfidf     |  0.1  | vms_1se | best_fixed    | ctx_eb             |  20 | 30.067 |    30.2   |  -0.133 | -0.283 |  0     | 0.141 |    0.383 |    1     |
| tfidf     |  0.25 | vms_1se | verified_only | verified_only      |  20 | 30.067 |    30.05  |   0.017 |  0     |  0.05  | 1     |    0.3   |    1     |
| tfidf     |  0.25 | vms_1se | best_fixed    | verifier_corrected |  20 | 30.067 |    30.167 |  -0.1   | -0.267 |  0.067 | 0.359 |    0.3   |    1     |

## Picks (vms_1se)

|                     | pick                                                            |
|:--------------------|:----------------------------------------------------------------|
| ('bge_base', 0.02)  | verified_only@1.0:8, naive@0.25:3, small_loss@1.0:3             |
| ('bge_base', 0.05)  | verified_only@1.0:7, ca_eb@1.0:3, ctx_eb@0.25:2                 |
| ('bge_base', 0.1)   | verified_only@1.0:10, verifier_corrected@1.0:2, ctx_eb@0.25:1   |
| ('bge_base', 0.25)  | verified_only@1.0:8, small_loss@1.0:2, verifier_corrected@1.0:2 |
| ('bge_small', 0.02) | verified_only@1.0:8, ctx_eb@0.5:2, naive@1.0:2                  |
| ('bge_small', 0.05) | verified_only@1.0:8, verifier_corrected@1.0:3, naive@0.25:3     |
| ('bge_small', 0.1)  | verified_only@1.0:3, source_prior@1.0:3, naive@0.25:2           |
| ('bge_small', 0.25) | verified_only@1.0:6, verifier_corrected@1.0:3, ctx_eb@0.5:2     |
| ('tfidf', 0.02)     | verified_only@1.0:14, naive@1.0:2, verifier_corrected@1.0:2     |
| ('tfidf', 0.05)     | verified_only@1.0:16, small_loss@1.0:2, ca_eb@1.0:2             |
| ('tfidf', 0.1)      | verified_only@1.0:17, coteach@1.0:1, source_prior@1.0:1         |
| ('tfidf', 0.25)     | verified_only@1.0:16, ctx_eb@0.5:1, coteach@1.0:1               |