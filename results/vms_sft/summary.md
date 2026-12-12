# VMS-SFT summary (results/vms_sft; final accuracies from results/v2_wp3a/coverage.csv)

cells: 16; seeds/cell: min 10, max 10

- **vms_1se vs best_fixed**: mean Δ +1.19 pts; higher in 10/16, lower in 6; Holm wins 2, losses 0; min Δ -1.10
- **vms_1se vs verified_only**: mean Δ +0.06 pts; higher in 7/16, lower in 3; Holm wins 0, losses 0; min Δ -0.26
- **vms_max vs best_fixed**: mean Δ +0.97 pts; higher in 11/16, lower in 5; Holm wins 0, losses 0; min Δ -0.64
- **vms_max vs verified_only**: mean Δ -0.16 pts; higher in 6/16, lower in 8; Holm wins 0, losses 0; min Δ -1.30

## Regret vs per-seed oracle selection (pts)

| method | mean | worst cell |
|---|---:|---:|
| verified_only | 0.79 | 1.46 |
| source_prior | 4.02 | 10.90 |
| ctx_eb | 2.98 | 7.08 |
| ca_eb | 2.20 | 3.98 |
| vms_1se | 0.73 | 1.70 |
| vms_max | 0.94 | 2.00 |

## Per cell

| learner    | noise_type   |   rho | rule    | ref           | ref_method    |   n |   acc |   ref_acc |   delta |    lo |    hi |     p |   regret |   p_holm |
|:-----------|:-------------|------:|:--------|:--------------|:--------------|----:|------:|----------:|--------:|------:|------:|------:|---------:|---------:|
| Qwen3-0.6B | context      |  0.02 | vms_1se | verified_only | verified_only |  10 | 88.3  |     88.3  |    0    |  0    |  0    | 1     |     0.52 |    1     |
| Qwen3-0.6B | context      |  0.02 | vms_1se | best_fixed    | ca_eb         |  10 | 88.3  |     85.74 |    2.56 |  1.48 |  3.9  | 0.002 |     0.52 |    0.031 |
| Qwen3-0.6B | context      |  0.02 | vms_max | verified_only | verified_only |  10 | 87.82 |     88.3  |   -0.48 | -1.16 |  0    | 0.5   |     1    |    1     |
| Qwen3-0.6B | context      |  0.02 | vms_max | best_fixed    | ca_eb         |  10 | 87.82 |     85.74 |    2.08 |  0.9  |  3.54 | 0.008 |     1    |    0.125 |
| Qwen3-0.6B | context      |  0.05 | vms_1se | verified_only | verified_only |  10 | 88.7  |     88.7  |    0    |  0    |  0    | 1     |     0.5  |    1     |
| Qwen3-0.6B | context      |  0.05 | vms_1se | best_fixed    | ca_eb         |  10 | 88.7  |     86.74 |    1.96 |  0.46 |  3.36 | 0.039 |     0.5  |    0.391 |
| Qwen3-0.6B | context      |  0.05 | vms_max | verified_only | verified_only |  10 | 88.3  |     88.7  |   -0.4  | -1.08 |  0    | 0.5   |     0.9  |    1     |
| Qwen3-0.6B | context      |  0.05 | vms_max | best_fixed    | ca_eb         |  10 | 88.3  |     86.74 |    1.56 |  0.1  |  3.04 | 0.109 |     0.9  |    1     |
| Qwen3-0.6B | context      |  0.1  | vms_1se | verified_only | verified_only |  10 | 91.28 |     91.2  |    0.08 | -0.66 |  0.7  | 0.938 |     1.38 |    1     |
| Qwen3-0.6B | context      |  0.1  | vms_1se | best_fixed    | ca_eb         |  10 | 91.28 |     91.3  |   -0.02 | -0.84 |  0.9  | 1     |     1.38 |    1     |
| Qwen3-0.6B | context      |  0.1  | vms_max | verified_only | verified_only |  10 | 91.2  |     91.2  |    0    | -0.74 |  0.64 | 1     |     1.46 |    1     |
| Qwen3-0.6B | context      |  0.1  | vms_max | best_fixed    | ca_eb         |  10 | 91.2  |     91.3  |   -0.1  | -0.9  |  0.84 | 0.875 |     1.46 |    1     |
| Qwen3-0.6B | context      |  0.25 | vms_1se | verified_only | verified_only |  10 | 92.74 |     93    |   -0.26 | -0.96 |  0.34 | 0.5   |     1.7  |    1     |
| Qwen3-0.6B | context      |  0.25 | vms_1se | best_fixed    | ca_eb         |  10 | 92.74 |     93.84 |   -1.1  | -2.16 | -0.1  | 0.094 |     1.7  |    0.844 |
| Qwen3-0.6B | context      |  0.25 | vms_max | verified_only | verified_only |  10 | 93.3  |     93    |    0.3  | -0.84 |  1.48 | 0.66  |     1.14 |    1     |
| Qwen3-0.6B | context      |  0.25 | vms_max | best_fixed    | ca_eb         |  10 | 93.3  |     93.84 |   -0.54 | -1.46 |  0.24 | 0.344 |     1.14 |    1     |
| Qwen3-0.6B | source       |  0.02 | vms_1se | verified_only | verified_only |  10 | 87.9  |     87.9  |    0    |  0    |  0    | 1     |     0.36 |    1     |
| Qwen3-0.6B | source       |  0.02 | vms_1se | best_fixed    | ca_eb         |  10 | 87.9  |     85.18 |    2.72 |  1.32 |  4.16 | 0.008 |     0.36 |    0.102 |
| Qwen3-0.6B | source       |  0.02 | vms_max | verified_only | verified_only |  10 | 87.9  |     87.9  |    0    |  0    |  0    | 1     |     0.36 |    1     |
| Qwen3-0.6B | source       |  0.02 | vms_max | best_fixed    | ca_eb         |  10 | 87.9  |     85.18 |    2.72 |  1.32 |  4.14 | 0.008 |     0.36 |    0.125 |
| Qwen3-0.6B | source       |  0.05 | vms_1se | verified_only | verified_only |  10 | 88.62 |     88.56 |    0.06 |  0    |  0.18 | 1     |     0    |    1     |
| Qwen3-0.6B | source       |  0.05 | vms_1se | best_fixed    | ca_eb         |  10 | 88.62 |     85.66 |    2.96 |  1.9  |  4.04 | 0.002 |     0    |    0.031 |
| Qwen3-0.6B | source       |  0.05 | vms_max | verified_only | verified_only |  10 | 87.78 |     88.56 |   -0.78 | -2.24 |  0.12 | 0.5   |     0.84 |    1     |
| Qwen3-0.6B | source       |  0.05 | vms_max | best_fixed    | ca_eb         |  10 | 87.78 |     85.66 |    2.12 | -0.26 |  3.94 | 0.102 |     0.84 |    1     |
| Qwen3-0.6B | source       |  0.1  | vms_1se | verified_only | verified_only |  10 | 91.64 |     91.52 |    0.12 | -0.62 |  0.9  | 0.781 |     1.06 |    1     |
| Qwen3-0.6B | source       |  0.1  | vms_1se | best_fixed    | ca_eb         |  10 | 91.64 |     92.06 |   -0.42 | -1.3  |  0.48 | 0.414 |     1.06 |    1     |
| Qwen3-0.6B | source       |  0.1  | vms_max | verified_only | verified_only |  10 | 91.8  |     91.52 |    0.28 | -0.5  |  1.08 | 0.547 |     0.9  |    1     |
| Qwen3-0.6B | source       |  0.1  | vms_max | best_fixed    | ca_eb         |  10 | 91.8  |     92.06 |   -0.26 | -1.16 |  0.62 | 0.594 |     0.9  |    1     |
| Qwen3-0.6B | source       |  0.25 | vms_1se | verified_only | verified_only |  10 | 93.98 |     94.04 |   -0.06 | -0.6  |  0.42 | 1     |     1.02 |    1     |
| Qwen3-0.6B | source       |  0.25 | vms_1se | best_fixed    | ca_eb         |  10 | 93.98 |     94.2  |   -0.22 | -1.24 |  0.82 | 0.721 |     1.02 |    1     |
| Qwen3-0.6B | source       |  0.25 | vms_max | verified_only | verified_only |  10 | 93.56 |     94.04 |   -0.48 | -1.28 |  0.26 | 0.297 |     1.44 |    1     |
| Qwen3-0.6B | source       |  0.25 | vms_max | best_fixed    | ca_eb         |  10 | 93.56 |     94.2  |   -0.64 | -1.56 |  0.4  | 0.281 |     1.44 |    1     |
| Qwen3-1.7B | context      |  0.02 | vms_1se | verified_only | verified_only |  10 | 88.86 |     88.36 |    0.5  |  0    |  1.5  | 1     |     0.68 |    1     |
| Qwen3-1.7B | context      |  0.02 | vms_1se | best_fixed    | ctx_eb        |  10 | 88.86 |     87.68 |    1.18 | -0.24 |  2.82 | 0.203 |     0.68 |    1     |
| Qwen3-1.7B | context      |  0.02 | vms_max | verified_only | verified_only |  10 | 88.48 |     88.36 |    0.12 | -1.18 |  1.54 | 0.875 |     1.06 |    1     |
| Qwen3-1.7B | context      |  0.02 | vms_max | best_fixed    | ctx_eb        |  10 | 88.48 |     87.68 |    0.8  | -1.2  |  2.8  | 0.492 |     1.06 |    1     |
| Qwen3-1.7B | context      |  0.05 | vms_1se | verified_only | verified_only |  10 | 88.8  |     88.8  |    0    |  0    |  0    | 1     |     0.7  |    1     |
| Qwen3-1.7B | context      |  0.05 | vms_1se | best_fixed    | ctx_eb        |  10 | 88.8  |     85.98 |    2.82 |  1.58 |  4.1  | 0.004 |     0.7  |    0.055 |
| Qwen3-1.7B | context      |  0.05 | vms_max | verified_only | verified_only |  10 | 87.5  |     88.8  |   -1.3  | -3.44 |  0    | 0.5   |     2    |    1     |
| Qwen3-1.7B | context      |  0.05 | vms_max | best_fixed    | ctx_eb        |  10 | 87.5  |     85.98 |    1.52 |  0.04 |  2.94 | 0.086 |     2    |    1     |
| Qwen3-1.7B | context      |  0.1  | vms_1se | verified_only | verified_only |  10 | 91.36 |     91.16 |    0.2  | -0.08 |  0.6  | 0.5   |     1.08 |    1     |
| Qwen3-1.7B | context      |  0.1  | vms_1se | best_fixed    | ctx_eb        |  10 | 91.36 |     91.38 |   -0.02 | -1.86 |  1.56 | 1     |     1.08 |    1     |
| Qwen3-1.7B | context      |  0.1  | vms_max | verified_only | verified_only |  10 | 91.84 |     91.16 |    0.68 | -0.12 |  1.7  | 0.219 |     0.6  |    1     |
| Qwen3-1.7B | context      |  0.1  | vms_max | best_fixed    | ctx_eb        |  10 | 91.84 |     91.38 |    0.46 | -0.64 |  1.72 | 0.5   |     0.6  |    1     |
| Qwen3-1.7B | context      |  0.25 | vms_1se | verified_only | verified_only |  10 | 93.52 |     93.26 |    0.26 |  0    |  0.52 | 0.25  |     0.3  |    1     |
| Qwen3-1.7B | context      |  0.25 | vms_1se | best_fixed    | ctx_eb        |  10 | 93.52 |     92.98 |    0.54 | -0.28 |  1.34 | 0.25  |     0.3  |    1     |
| Qwen3-1.7B | context      |  0.25 | vms_max | verified_only | verified_only |  10 | 93.22 |     93.26 |   -0.04 | -0.72 |  0.52 | 1     |     0.6  |    1     |
| Qwen3-1.7B | context      |  0.25 | vms_max | best_fixed    | ctx_eb        |  10 | 93.22 |     92.98 |    0.24 | -0.48 |  0.96 | 0.625 |     0.6  |    1     |
| Qwen3-1.7B | source       |  0.02 | vms_1se | verified_only | verified_only |  10 | 89.22 |     89.22 |    0    |  0    |  0    | 1     |     0.42 |    1     |
| Qwen3-1.7B | source       |  0.02 | vms_1se | best_fixed    | source_prior  |  10 | 89.22 |     86.3  |    2.92 |  1.18 |  4.72 | 0.021 |     0.42 |    0.236 |
| Qwen3-1.7B | source       |  0.02 | vms_max | verified_only | verified_only |  10 | 89.32 |     89.22 |    0.1  |  0    |  0.3  | 1     |     0.32 |    1     |
| Qwen3-1.7B | source       |  0.02 | vms_max | best_fixed    | source_prior  |  10 | 89.32 |     86.3  |    3.02 |  1.18 |  4.9  | 0.021 |     0.32 |    0.301 |
| Qwen3-1.7B | source       |  0.05 | vms_1se | verified_only | verified_only |  10 | 89.34 |     89.34 |    0    |  0    |  0    | 1     |     0.44 |    1     |
| Qwen3-1.7B | source       |  0.05 | vms_1se | best_fixed    | ca_eb         |  10 | 89.34 |     86.46 |    2.88 |  1.2  |  4.46 | 0.018 |     0.44 |    0.211 |
| Qwen3-1.7B | source       |  0.05 | vms_max | verified_only | verified_only |  10 | 88.68 |     89.34 |   -0.66 | -1.98 |  0    | 1     |     1.1  |    1     |
| Qwen3-1.7B | source       |  0.05 | vms_max | best_fixed    | ca_eb         |  10 | 88.68 |     86.46 |    2.22 |  0.1  |  4.16 | 0.082 |     1.1  |    1     |
| Qwen3-1.7B | source       |  0.1  | vms_1se | verified_only | verified_only |  10 | 91.9  |     91.64 |    0.26 | -0.16 |  0.68 | 0.359 |     0.56 |    1     |
| Qwen3-1.7B | source       |  0.1  | vms_1se | best_fixed    | ctx_eb        |  10 | 91.9  |     91.62 |    0.28 | -0.32 |  1.14 | 0.75  |     0.56 |    1     |
| Qwen3-1.7B | source       |  0.1  | vms_max | verified_only | verified_only |  10 | 92.12 |     91.64 |    0.48 | -0.02 |  0.98 | 0.125 |     0.34 |    1     |
| Qwen3-1.7B | source       |  0.1  | vms_max | best_fixed    | ctx_eb        |  10 | 92.12 |     91.62 |    0.5  | -0.06 |  1.3  | 0.312 |     0.34 |    1     |
| Qwen3-1.7B | source       |  0.25 | vms_1se | verified_only | verified_only |  10 | 93.44 |     93.66 |   -0.22 | -0.74 |  0.22 | 0.5   |     0.96 |    1     |
| Qwen3-1.7B | source       |  0.25 | vms_1se | best_fixed    | ctx_eb        |  10 | 93.44 |     93.5  |   -0.06 | -0.84 |  0.9  | 0.973 |     0.96 |    1     |
| Qwen3-1.7B | source       |  0.25 | vms_max | verified_only | verified_only |  10 | 93.34 |     93.66 |   -0.32 | -1.3  |  0.52 | 0.578 |     1.06 |    1     |
| Qwen3-1.7B | source       |  0.25 | vms_max | best_fixed    | ctx_eb        |  10 | 93.34 |     93.5  |   -0.16 | -0.54 |  0.22 | 0.594 |     1.06 |    1     |

## Picks (vms_1se)

|                                 | pick                                               |
|:--------------------------------|:---------------------------------------------------|
| ('Qwen3-0.6B', 'context', 0.02) | verified_only:10                                   |
| ('Qwen3-0.6B', 'context', 0.05) | verified_only:10                                   |
| ('Qwen3-0.6B', 'context', 0.1)  | verified_only:5, ca_eb:4, ctx_eb:1                 |
| ('Qwen3-0.6B', 'context', 0.25) | verified_only:6, ctx_eb:3, ca_eb:1                 |
| ('Qwen3-0.6B', 'source', 0.02)  | verified_only:10                                   |
| ('Qwen3-0.6B', 'source', 0.05)  | verified_only:9, ctx_eb:1                          |
| ('Qwen3-0.6B', 'source', 0.1)   | verified_only:4, source_prior:2, ca_eb:2, ctx_eb:2 |
| ('Qwen3-0.6B', 'source', 0.25)  | verified_only:8, source_prior:1, ctx_eb:1          |
| ('Qwen3-1.7B', 'context', 0.02) | verified_only:9, ctx_eb:1                          |
| ('Qwen3-1.7B', 'context', 0.05) | verified_only:10                                   |
| ('Qwen3-1.7B', 'context', 0.1)  | verified_only:7, ctx_eb:3                          |
| ('Qwen3-1.7B', 'context', 0.25) | verified_only:6, ctx_eb:3, ca_eb:1                 |
| ('Qwen3-1.7B', 'source', 0.02)  | verified_only:10                                   |
| ('Qwen3-1.7B', 'source', 0.05)  | verified_only:10                                   |
| ('Qwen3-1.7B', 'source', 0.1)   | ctx_eb:4, source_prior:3, verified_only:2, ca_eb:1 |
| ('Qwen3-1.7B', 'source', 0.25)  | verified_only:6, source_prior:3, ca_eb:1           |