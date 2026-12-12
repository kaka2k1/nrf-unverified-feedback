# VMS summary — results/vms5_metatool

cells: 12, seeds/cell: 20

- **vms_1se vs best_fixed**: mean Δ -0.35 pts; higher mean in 0/12, lower in 12; Holm wins 0, Holm losses 1; min Δ -0.72
- **vms_1se vs verified_only**: mean Δ +0.13 pts; higher mean in 9/12, lower in 2; Holm wins 0, Holm losses 0; min Δ -0.07
- **vms_lite vs best_fixed**: mean Δ -0.34 pts; higher mean in 0/12, lower in 12; Holm wins 0, Holm losses 1; min Δ -0.70
- **vms_lite vs verified_only**: mean Δ +0.13 pts; higher mean in 7/12, lower in 5; Holm wins 0, Holm losses 0; min Δ -0.18
- **vms_max vs best_fixed**: mean Δ -0.33 pts; higher mean in 0/12, lower in 12; Holm wins 0, Holm losses 1; min Δ -0.75
- **vms_max vs verified_only**: mean Δ +0.15 pts; higher mean in 8/12, lower in 4; Holm wins 1, Holm losses 0; min Δ -0.23
- **vms_stack vs best_fixed**: mean Δ -0.05 pts; higher mean in 3/12, lower in 9; Holm wins 0, Holm losses 0; min Δ -0.28
- **vms_stack vs verified_only**: mean Δ +0.43 pts; higher mean in 12/12, lower in 0; Holm wins 1, Holm losses 0; min Δ +0.08
- **vms_stack_cal vs best_fixed**: mean Δ -0.01 pts; higher mean in 6/12, lower in 6; Holm wins 0, Holm losses 0; min Δ -0.18
- **vms_stack_cal vs verified_only**: mean Δ +0.47 pts; higher mean in 12/12, lower in 0; Holm wins 0, Holm losses 0; min Δ +0.05

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 1.35 | 2.08 |
| naive | 1.23 | 2.15 |
| verifier_corrected | 1.24 | 2.37 |
| source_prior | 0.99 | 1.92 |
| ctx_eb | 1.01 | 1.68 |
| ca_eb | 1.18 | 2.17 |
| small_loss | 1.18 | 2.20 |
| coteach | 1.16 | 1.95 |
| vms_1se | 1.22 | 1.85 |
| vms_max | 1.19 | 2.05 |
| vms_lite | 1.21 | 2.05 |
| vms_stack | 0.91 | 1.60 |
| vms_stack_cal | 0.88 | 1.68 |

## Per cell (vms_1se)

| learner   |   rho | rule    | ref           | ref_method    |   n |    acc |   ref_acc |   delta |     lo |     hi |     p |   regret |   p_holm |
|:----------|------:|:--------|:--------------|:--------------|----:|-------:|----------:|--------:|-------:|-------:|------:|---------:|---------:|
| bge_base  |  0.02 | vms_1se | verified_only | verified_only |  20 | 49.467 |    49.367 |   0.1   | -0.25  |  0.433 | 0.656 |    1.75  |    1     |
| bge_base  |  0.02 | vms_1se | best_fixed    | naive         |  20 | 49.467 |    50.183 |  -0.717 | -1.333 | -0.15  | 0.033 |    1.75  |    0.364 |
| bge_base  |  0.05 | vms_1se | verified_only | verified_only |  20 | 49.95  |    49.567 |   0.383 |  0.1   |  0.7   | 0.031 |    1.433 |    0.375 |
| bge_base  |  0.05 | vms_1se | best_fixed    | source_prior  |  20 | 49.95  |    50.367 |  -0.417 | -0.983 |  0.167 | 0.205 |    1.433 |    1     |
| bge_base  |  0.1  | vms_1se | verified_only | verified_only |  20 | 49.917 |    49.85  |   0.067 | -0.3   |  0.45  | 0.807 |    1.533 |    1     |
| bge_base  |  0.1  | vms_1se | best_fixed    | source_prior  |  20 | 49.917 |    50.45  |  -0.533 | -1.017 | -0.1   | 0.043 |    1.533 |    0.432 |
| bge_base  |  0.25 | vms_1se | verified_only | verified_only |  20 | 50.7   |    50.383 |   0.317 |  0.05  |  0.6   | 0.047 |    1.083 |    0.516 |
| bge_base  |  0.25 | vms_1se | best_fixed    | source_prior  |  20 | 50.7   |    50.75  |  -0.05  | -0.517 |  0.333 | 0.883 |    1.083 |    1     |
| bge_small |  0.02 | vms_1se | verified_only | verified_only |  20 | 45.9   |    45.667 |   0.233 | -0.2   |  0.717 | 0.383 |    1.85  |    1     |
| bge_small |  0.02 | vms_1se | best_fixed    | ctx_eb        |  20 | 45.9   |    46.217 |  -0.317 | -0.85  |  0.25  | 0.315 |    1.85  |    1     |
| bge_small |  0.05 | vms_1se | verified_only | verified_only |  20 | 45.9   |    45.65  |   0.25  | -0.5   |  0.983 | 0.557 |    1.75  |    1     |
| bge_small |  0.05 | vms_1se | best_fixed    | ctx_eb        |  20 | 45.9   |    46.333 |  -0.433 | -1.05  |  0.183 | 0.215 |    1.75  |    1     |
| bge_small |  0.1  | vms_1se | verified_only | verified_only |  20 | 46.083 |    45.95  |   0.133 | -0.217 |  0.517 | 0.568 |    1.683 |    1     |
| bge_small |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 46.083 |    46.467 |  -0.383 | -0.8   |  0.017 | 0.105 |    1.683 |    0.737 |
| bge_small |  0.25 | vms_1se | verified_only | verified_only |  20 | 46.133 |    46.083 |   0.05  | -0.517 |  0.567 | 0.906 |    1.85  |    1     |
| bge_small |  0.25 | vms_1se | best_fixed    | source_prior  |  20 | 46.133 |    46.433 |  -0.3   | -0.883 |  0.233 | 0.358 |    1.85  |    1     |
| tfidf     |  0.02 | vms_1se | verified_only | verified_only |  20 | 30.417 |    30.483 |  -0.067 | -0.2   |  0     | 1     |    0.383 |    1     |
| tfidf     |  0.02 | vms_1se | best_fixed    | coteach       |  20 | 30.417 |    30.65  |  -0.233 | -0.45  | -0.017 | 0.081 |    0.383 |    0.648 |
| tfidf     |  0.05 | vms_1se | verified_only | verified_only |  20 | 30.3   |    30.3   |   0     | -0.05  |  0.05  | 1     |    0.567 |    1     |
| tfidf     |  0.05 | vms_1se | best_fixed    | small_loss    |  20 | 30.3   |    30.733 |  -0.433 | -0.683 | -0.183 | 0.004 |    0.567 |    0.045 |
| tfidf     |  0.1  | vms_1se | verified_only | verified_only |  20 | 30.45  |    30.35  |   0.1   |  0.033 |  0.183 | 0.062 |    0.383 |    0.625 |
| tfidf     |  0.1  | vms_1se | best_fixed    | coteach       |  20 | 30.45  |    30.683 |  -0.233 | -0.467 | -0.033 | 0.07  |    0.383 |    0.628 |
| tfidf     |  0.25 | vms_1se | verified_only | verified_only |  20 | 30.467 |    30.517 |  -0.05  | -0.15  |  0.033 | 0.531 |    0.367 |    1     |
| tfidf     |  0.25 | vms_1se | best_fixed    | ca_eb         |  20 | 30.467 |    30.65  |  -0.183 | -0.4   |  0     | 0.122 |    0.367 |    0.737 |

## Picks (vms_1se)

|                     | pick                                                               |
|:--------------------|:-------------------------------------------------------------------|
| ('bge_base', 0.02)  | verified_only@1.0:12, ctx_eb@1.0:3, naive@1.0:2                    |
| ('bge_base', 0.05)  | verified_only@1.0:10, ca_eb@1.0:2, naive@1.0:2                     |
| ('bge_base', 0.1)   | verified_only@1.0:7, verifier_corrected@1.0:4, source_prior@0.25:2 |
| ('bge_base', 0.25)  | verified_only@1.0:8, source_prior@1.0:3, ctx_eb@0.5:3              |
| ('bge_small', 0.02) | verified_only@1.0:9, ctx_eb@0.5:2, naive@0.25:2                    |
| ('bge_small', 0.05) | verified_only@1.0:5, small_loss@1.0:3, ca_eb@1.0:2                 |
| ('bge_small', 0.1)  | verified_only@1.0:9, ctx_eb@0.5:3, naive@0.5:2                     |
| ('bge_small', 0.25) | verified_only@1.0:6, naive@0.5:4, naive@1.0:2                      |
| ('tfidf', 0.02)     | verified_only@1.0:18, naive@1.0:2                                  |
| ('tfidf', 0.05)     | verified_only@1.0:17, naive@1.0:2, ca_eb@1.0:1                     |
| ('tfidf', 0.1)      | verified_only@1.0:15, naive@1.0:3, verifier_corrected@1.0:2        |
| ('tfidf', 0.25)     | verified_only@1.0:12, naive@1.0:3, ctx_eb@0.25:1                   |