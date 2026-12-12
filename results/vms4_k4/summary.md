# VMS summary — results/vms4_k4

cells: 48, seeds/cell: 20

- **vms_1se vs best_fixed**: mean Δ -0.68 pts; higher mean in 3/48, lower in 45; Holm wins 0, Holm losses 3; min Δ -1.84
- **vms_1se vs verified_only**: mean Δ +6.77 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +0.80
- **vms_lite vs best_fixed**: mean Δ -0.99 pts; higher mean in 1/48, lower in 47; Holm wins 0, Holm losses 15; min Δ -2.39
- **vms_lite vs verified_only**: mean Δ +6.47 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.07
- **vms_max vs best_fixed**: mean Δ -0.60 pts; higher mean in 5/48, lower in 43; Holm wins 0, Holm losses 3; min Δ -1.84
- **vms_max vs verified_only**: mean Δ +6.85 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +0.98
- **vms_stack vs best_fixed**: mean Δ -0.49 pts; higher mean in 9/48, lower in 38; Holm wins 0, Holm losses 3; min Δ -2.10
- **vms_stack vs verified_only**: mean Δ +6.96 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +0.94
- **vms_stack_cal vs best_fixed**: mean Δ +0.17 pts; higher mean in 30/48, lower in 17; Holm wins 1, Holm losses 0; min Δ -0.49
- **vms_stack_cal vs verified_only**: mean Δ +7.62 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.53

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 8.27 | 20.54 |
| naive | 7.71 | 15.24 |
| verifier_corrected | 6.02 | 11.67 |
| source_prior | 2.91 | 6.48 |
| ctx_eb | 2.60 | 6.25 |
| ca_eb | 3.66 | 8.68 |
| small_loss | 2.16 | 3.62 |
| coteach | 2.51 | 5.98 |
| glc | 0.96 | 2.41 |
| ptft | 2.42 | 4.40 |
| vms_1se | 1.49 | 2.75 |
| vms_max | 1.42 | 2.37 |
| vms_lite | 1.80 | 3.50 |
| vms_stack | 1.31 | 2.62 |
| vms_stack_cal | 0.64 | 1.22 |

## Per cell (vms_1se)

| learner   | noise_type   |   noise |   rho | rule    | ref           | ref_method    |   n |   acc |   ref_acc |   delta |    lo |    hi |     p |   regret |   p_holm |
|:----------|:-------------|--------:|------:|:--------|:--------------|:--------------|----:|------:|----------:|--------:|------:|------:|------:|---------:|---------:|
| bge_base  | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 88.12 |     80    |    8.12 |  6.85 |  9.21 | 0     |     1.15 |    0.002 |
| bge_base  | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 88.12 |     88.81 |   -0.69 | -1.44 | -0    | 0.084 |     1.15 |    1     |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 88.75 |     82.15 |    6.6  |  5.56 |  7.58 | 0     |     0.81 |    0.002 |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 88.75 |     89.02 |   -0.27 | -0.83 |  0.23 | 0.366 |     0.81 |    1     |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 89.07 |     84.09 |    4.98 |  4.12 |  5.77 | 0     |     1.1  |    0.002 |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 89.07 |     89.4  |   -0.33 | -1.02 |  0.28 | 0.372 |     1.1  |    1     |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 89.32 |     86.9  |    2.42 |  1.6  |  3.27 | 0     |     1.13 |    0.002 |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 89.32 |     89.84 |   -0.52 | -0.95 | -0.11 | 0.033 |     1.13 |    0.92  |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 83.17 |     80.07 |    3.1  |  1.98 |  4.25 | 0     |     2.75 |    0.002 |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 83.17 |     84.87 |   -1.7  | -2.95 | -0.56 | 0.012 |     2.75 |    0.461 |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 85.29 |     81.19 |    4.1  |  3.07 |  5.09 | 0     |     1.33 |    0.002 |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 85.29 |     85.25 |    0.04 | -1.23 |  1.39 | 0.967 |     1.33 |    1     |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 86.16 |     83.15 |    3.01 |  2.25 |  3.79 | 0     |     1.7  |    0.002 |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | best_fixed    | coteach       |  20 | 86.16 |     86.38 |   -0.22 | -0.96 |  0.54 | 0.603 |     1.7  |    1     |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 87.77 |     86.74 |    1.03 |  0.58 |  1.48 | 0.001 |     1.45 |    0.003 |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 87.77 |     88.18 |   -0.41 | -1.22 |  0.36 | 0.347 |     1.45 |    1     |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 84.26 |     79.54 |    4.72 |  3.59 |  5.83 | 0     |     2.36 |    0.002 |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 84.26 |     85.25 |   -0.99 | -1.75 | -0.2  | 0.026 |     2.36 |    0.836 |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 85.82 |     81.99 |    3.83 |  2.65 |  5.02 | 0     |     1.45 |    0.002 |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | best_fixed    | coteach       |  20 | 85.82 |     86.27 |   -0.45 | -1.12 |  0.25 | 0.232 |     1.45 |    1     |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 86.47 |     84.03 |    2.44 |  1.94 |  3.03 | 0     |     1.49 |    0.002 |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 86.47 |     86.81 |   -0.34 | -1    |  0.37 | 0.374 |     1.49 |    1     |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 88.46 |     87.2  |    1.26 |  0.7  |  1.81 | 0.001 |     0.97 |    0.003 |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 88.46 |     88.48 |   -0.02 | -0.53 |  0.47 | 0.97  |     0.97 |    1     |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 88.56 |     80.36 |    8.2  |  7.05 |  9.3  | 0     |     1.22 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 88.56 |     89.4  |   -0.84 | -1.51 | -0.17 | 0.026 |     1.22 |    0.836 |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 88.41 |     82.18 |    6.23 |  5.02 |  7.4  | 0     |     1.64 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 88.41 |     89.3  |   -0.89 | -1.47 | -0.36 | 0.006 |     1.64 |    0.25  |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 89.47 |     84.69 |    4.78 |  3.82 |  5.81 | 0     |     0.68 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 89.47 |     89.57 |   -0.1  | -0.5  |  0.28 | 0.669 |     0.68 |    1     |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 90.04 |     87.46 |    2.58 |  1.83 |  3.4  | 0     |     0.6  |    0.002 |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 90.04 |     90.11 |   -0.07 | -0.38 |  0.24 | 0.718 |     0.6  |    1     |
| bge_small | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 87.12 |     76.72 |   10.4  |  9.15 | 11.71 | 0     |     0.97 |    0.002 |
| bge_small | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 87.12 |     87.78 |   -0.66 | -1.21 | -0.17 | 0.026 |     0.97 |    0.836 |
| bge_small | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 86.77 |     79.22 |    7.55 |  6.18 |  9    | 0     |     1.5  |    0.002 |
| bge_small | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 86.77 |     87.86 |   -1.09 | -1.82 | -0.47 | 0.004 |     1.5  |    0.168 |
| bge_small | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 87.61 |     81.87 |    5.74 |  4.84 |  6.68 | 0     |     1.22 |    0.002 |
| bge_small | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 87.61 |     88.19 |   -0.58 | -1.14 | -0.07 | 0.062 |     1.22 |    1     |
| bge_small | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 87.8  |     85.24 |    2.56 |  1.46 |  3.72 | 0.001 |     1.22 |    0.003 |
| bge_small | context      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 87.8  |     88.64 |   -0.84 | -1.3  | -0.38 | 0.003 |     1.22 |    0.113 |
| bge_small | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 81.29 |     76.57 |    4.72 |  3.77 |  5.67 | 0     |     2.52 |    0.002 |
| bge_small | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 81.29 |     82.66 |   -1.37 | -2.53 | -0.23 | 0.032 |     2.52 |    0.92  |
| bge_small | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 83.38 |     78.1  |    5.28 |  4.46 |  6.06 | 0     |     1.3  |    0.002 |
| bge_small | context      |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 83.38 |     83.21 |    0.17 | -1.16 |  1.46 | 0.818 |     1.3  |    1     |
| bge_small | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 84.22 |     81.09 |    3.13 |  2.34 |  3.93 | 0     |     1.92 |    0.002 |
| bge_small | context      |     0.4 |  0.1  | vms_1se | best_fixed    | coteach       |  20 | 84.22 |     84.83 |   -0.61 | -1.45 |  0.24 | 0.198 |     1.92 |    1     |
| bge_small | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 86.12 |     84.66 |    1.46 |  0.71 |  2.21 | 0.002 |     1.86 |    0.003 |
| bge_small | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 86.12 |     86.93 |   -0.81 | -1.38 | -0.27 | 0.014 |     1.86 |    0.492 |
| bge_small | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 83.14 |     75.96 |    7.18 |  5.94 |  8.45 | 0     |     2.24 |    0.002 |
| bge_small | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 83.14 |     84.36 |   -1.22 | -2.28 | -0.25 | 0.035 |     2.24 |    0.936 |
| bge_small | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 84.17 |     78.91 |    5.26 |  4.36 |  6.18 | 0     |     1.36 |    0.002 |
| bge_small | source       |     0.4 |  0.05 | vms_1se | best_fixed    | coteach       |  20 | 84.17 |     84.53 |   -0.36 | -1.04 |  0.27 | 0.326 |     1.36 |    1     |
| bge_small | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 85.03 |     81.51 |    3.52 |  2.7  |  4.34 | 0     |     1.45 |    0.002 |
| bge_small | source       |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 85.03 |     85.65 |   -0.62 | -1.37 |  0.18 | 0.156 |     1.45 |    1     |
| bge_small | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 86.32 |     85.52 |    0.8  |  0.09 |  1.47 | 0.049 |     1.7  |    0.049 |
| bge_small | source       |     0.4 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 86.32 |     86.94 |   -0.62 | -1.27 | -0.03 | 0.073 |     1.7  |    1     |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 86.84 |     76.51 |   10.33 |  9.13 | 11.5  | 0     |     1.23 |    0.002 |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 86.84 |     87.83 |   -0.99 | -1.64 | -0.39 | 0.008 |     1.23 |    0.312 |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 86.69 |     79.06 |    7.63 |  6.41 |  8.77 | 0     |     1.73 |    0.002 |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 86.69 |     88    |   -1.31 | -2.16 | -0.59 | 0.002 |     1.73 |    0.082 |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 87.65 |     82.13 |    5.52 |  4.52 |  6.52 | 0     |     1.21 |    0.002 |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 87.65 |     88.31 |   -0.66 | -1.13 | -0.23 | 0.014 |     1.21 |    0.492 |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 88.47 |     85.74 |    2.73 |  1.81 |  3.62 | 0     |     0.85 |    0.002 |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 88.47 |     88.68 |   -0.21 | -0.83 |  0.31 | 0.54  |     0.85 |    1     |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 81.11 |     62.73 |   18.38 | 16.46 | 20.36 | 0     |     2.16 |    0.002 |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 81.11 |     82.95 |   -1.84 | -2.8  | -1.03 | 0     |     2.16 |    0.003 |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 81.32 |     65.3  |   16.02 | 14.46 | 17.6  | 0     |     2.23 |    0.002 |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 81.32 |     83.16 |   -1.84 | -2.72 | -1.03 | 0     |     2.23 |    0.006 |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 82.27 |     69.66 |   12.61 | 11.14 | 14.08 | 0     |     1.68 |    0.002 |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 82.27 |     83.35 |   -1.08 | -1.82 | -0.35 | 0.011 |     1.68 |    0.428 |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 83.76 |     76.6  |    7.16 |  5.89 |  8.44 | 0     |     1.16 |    0.002 |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 83.76 |     84.33 |   -0.57 | -1    | -0.16 | 0.021 |     1.16 |    0.709 |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 73.34 |     63.23 |   10.11 |  8.37 | 11.76 | 0     |     2.47 |    0.002 |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 73.34 |     74.51 |   -1.17 | -3.01 |  0.55 | 0.249 |     2.47 |    1     |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 74.87 |     66.05 |    8.82 |  7.15 | 10.37 | 0     |     2.11 |    0.002 |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 74.87 |     75.6  |   -0.73 | -2.15 |  0.51 | 0.343 |     2.11 |    1     |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 77.41 |     69.82 |    7.59 |  5.96 |  9.25 | 0     |     2.17 |    0.002 |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 77.41 |     78.56 |   -1.15 | -2.65 |  0.12 | 0.143 |     2.17 |    1     |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 81.93 |     76.35 |    5.58 |  4.82 |  6.33 | 0     |     0.63 |    0.002 |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 81.93 |     82.07 |   -0.14 | -0.49 |  0.18 | 0.484 |     0.63 |    1     |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 74.56 |     62.39 |   12.17 | 10.5  | 13.84 | 0     |     2.19 |    0.002 |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 74.56 |     74.77 |   -0.21 | -1.39 |  0.85 | 0.753 |     2.19 |    1     |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 75.54 |     65.92 |    9.62 |  8.2  | 11.08 | 0     |     2.37 |    0.002 |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | best_fixed    | source_prior  |  20 | 75.54 |     76.44 |   -0.9  | -1.84 |  0.06 | 0.091 |     2.37 |    1     |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 78.2  |     70.58 |    7.62 |  6.32 |  8.95 | 0     |     1.14 |    0.002 |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | best_fixed    | source_prior  |  20 | 78.2  |     78.1  |    0.1  | -0.74 |  1.02 | 0.854 |     1.14 |    1     |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 80.87 |     76.37 |    4.5  |  3.65 |  5.31 | 0     |     0.81 |    0.002 |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 80.87 |     81.12 |   -0.25 | -0.67 |  0.13 | 0.286 |     0.81 |    1     |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 81.67 |     63.16 |   18.51 | 16.66 | 20.33 | 0     |     1.4  |    0.002 |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 81.67 |     82.82 |   -1.15 | -1.94 | -0.46 | 0.004 |     1.4  |    0.185 |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 82.52 |     66.34 |   16.18 | 14.57 | 17.78 | 0     |     0.84 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 82.52 |     83.05 |   -0.53 | -0.95 | -0.17 | 0.014 |     0.84 |    0.492 |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 82.48 |     70.59 |   11.89 | 10.72 | 13.01 | 0     |     1.36 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 82.48 |     83.54 |   -1.06 | -1.54 | -0.61 | 0     |     1.36 |    0.011 |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 83.93 |     76.91 |    7.02 |  6.14 |  7.96 | 0     |     0.92 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 83.93 |     84.45 |   -0.52 | -0.91 | -0.17 | 0.012 |     0.92 |    0.445 |

## Picks (vms_1se)

|                                     | pick                                                  |
|:------------------------------------|:------------------------------------------------------|
| ('bge_base', 'context', 0.2, 0.02)  | glc@1.0:9, coteach@1.0:3, small_loss@1.0:2            |
| ('bge_base', 'context', 0.2, 0.05)  | glc@1.0:6, small_loss@1.0:6, coteach@1.0:4            |
| ('bge_base', 'context', 0.2, 0.1)   | coteach@1.0:7, glc@1.0:6, small_loss@1.0:2            |
| ('bge_base', 'context', 0.2, 0.25)  | coteach@1.0:8, small_loss@1.0:5, glc@1.0:2            |
| ('bge_base', 'context', 0.4, 0.02)  | glc@1.0:5, small_loss@1.0:3, ctx_eb@0.5:3             |
| ('bge_base', 'context', 0.4, 0.05)  | coteach@1.0:4, small_loss@1.0:3, ctx_eb@0.25:3        |
| ('bge_base', 'context', 0.4, 0.1)   | coteach@1.0:6, ctx_eb@0.25:3, ctx_eb@1.0:3            |
| ('bge_base', 'context', 0.4, 0.25)  | ctx_eb@0.5:5, coteach@1.0:4, ctx_eb@1.0:3             |
| ('bge_base', 'source', 0.4, 0.02)   | glc@1.0:5, coteach@1.0:5, small_loss@1.0:3            |
| ('bge_base', 'source', 0.4, 0.05)   | coteach@1.0:6, glc@1.0:5, source_prior@1.0:2          |
| ('bge_base', 'source', 0.4, 0.1)    | glc@1.0:6, coteach@1.0:3, ca_eb@1.0:2                 |
| ('bge_base', 'source', 0.4, 0.25)   | glc@1.0:3, coteach@1.0:3, source_prior@0.5:2          |
| ('bge_base', 'uniform', 0.2, 0.02)  | small_loss@1.0:5, glc@1.0:4, coteach@1.0:2            |
| ('bge_base', 'uniform', 0.2, 0.05)  | small_loss@1.0:6, glc@1.0:5, coteach@1.0:4            |
| ('bge_base', 'uniform', 0.2, 0.1)   | glc@1.0:7, coteach@1.0:5, small_loss@1.0:3            |
| ('bge_base', 'uniform', 0.2, 0.25)  | small_loss@1.0:7, coteach@1.0:6, glc@1.0:5            |
| ('bge_small', 'context', 0.2, 0.02) | glc@1.0:8, small_loss@1.0:4, naive@0.5:2              |
| ('bge_small', 'context', 0.2, 0.05) | glc@1.0:8, small_loss@1.0:3, ctx_eb@1.0:3             |
| ('bge_small', 'context', 0.2, 0.1)  | glc@1.0:7, small_loss@1.0:4, coteach@1.0:4            |
| ('bge_small', 'context', 0.2, 0.25) | small_loss@1.0:6, ptft@1.0:4, glc@1.0:4               |
| ('bge_small', 'context', 0.4, 0.02) | coteach@1.0:5, glc@1.0:4, ptft@1.0:3                  |
| ('bge_small', 'context', 0.4, 0.05) | glc@1.0:6, coteach@1.0:6, ca_eb@1.0:4                 |
| ('bge_small', 'context', 0.4, 0.1)  | ctx_eb@0.5:4, coteach@1.0:3, glc@1.0:3                |
| ('bge_small', 'context', 0.4, 0.25) | ctx_eb@0.5:5, small_loss@1.0:4, ctx_eb@1.0:3          |
| ('bge_small', 'source', 0.4, 0.02)  | glc@1.0:7, small_loss@1.0:4, coteach@1.0:3            |
| ('bge_small', 'source', 0.4, 0.05)  | coteach@1.0:7, glc@1.0:5, source_prior@0.25:2         |
| ('bge_small', 'source', 0.4, 0.1)   | glc@1.0:5, coteach@1.0:5, source_prior@0.25:3         |
| ('bge_small', 'source', 0.4, 0.25)  | glc@1.0:5, ptft@1.0:4, coteach@1.0:3                  |
| ('bge_small', 'uniform', 0.2, 0.02) | glc@1.0:8, small_loss@1.0:5, naive@0.25:3             |
| ('bge_small', 'uniform', 0.2, 0.05) | glc@1.0:6, small_loss@1.0:4, naive@0.25:3             |
| ('bge_small', 'uniform', 0.2, 0.1)  | glc@1.0:9, small_loss@1.0:4, coteach@1.0:2            |
| ('bge_small', 'uniform', 0.2, 0.25) | glc@1.0:7, ptft@1.0:4, coteach@1.0:4                  |
| ('tfidf', 'context', 0.2, 0.02)     | glc@1.0:5, source_prior@1.0:3, naive@1.0:2            |
| ('tfidf', 'context', 0.2, 0.05)     | glc@1.0:4, ctx_eb@1.0:3, naive@0.5:2                  |
| ('tfidf', 'context', 0.2, 0.1)      | glc@1.0:6, source_prior@0.5:4, small_loss@1.0:3       |
| ('tfidf', 'context', 0.2, 0.25)     | glc@1.0:7, ctx_eb@0.5:3, ctx_eb@1.0:3                 |
| ('tfidf', 'context', 0.4, 0.02)     | glc@1.0:5, ctx_eb@0.25:3, small_loss@1.0:2            |
| ('tfidf', 'context', 0.4, 0.05)     | glc@1.0:6, small_loss@1.0:4, ctx_eb@0.5:3             |
| ('tfidf', 'context', 0.4, 0.1)      | ctx_eb@1.0:9, ctx_eb@0.5:4, ca_eb@1.0:2               |
| ('tfidf', 'context', 0.4, 0.25)     | ctx_eb@1.0:12, ctx_eb@0.5:4, ctx_eb@0.25:2            |
| ('tfidf', 'source', 0.4, 0.02)      | glc@1.0:6, source_prior@0.5:3, ctx_eb@0.5:3           |
| ('tfidf', 'source', 0.4, 0.05)      | source_prior@1.0:4, coteach@1.0:3, small_loss@1.0:3   |
| ('tfidf', 'source', 0.4, 0.1)       | source_prior@1.0:6, small_loss@1.0:4, glc@1.0:3       |
| ('tfidf', 'source', 0.4, 0.25)      | ctx_eb@0.5:5, source_prior@0.5:3, ctx_eb@1.0:3        |
| ('tfidf', 'uniform', 0.2, 0.02)     | glc@1.0:7, naive@1.0:3, ptft@1.0:2                    |
| ('tfidf', 'uniform', 0.2, 0.05)     | glc@1.0:8, small_loss@1.0:5, source_prior@1.0:2       |
| ('tfidf', 'uniform', 0.2, 0.1)      | glc@1.0:7, small_loss@1.0:2, verifier_corrected@1.0:2 |
| ('tfidf', 'uniform', 0.2, 0.25)     | glc@1.0:7, coteach@1.0:4, source_prior@1.0:3          |