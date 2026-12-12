# VMS summary — results/vms5_k4

cells: 48, seeds/cell: 20

- **vms_1se vs best_fixed**: mean Δ -0.43 pts; higher mean in 4/48, lower in 44; Holm wins 0, Holm losses 3; min Δ -1.17
- **vms_1se vs verified_only**: mean Δ +6.78 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +0.81
- **vms_lite vs best_fixed**: mean Δ -0.70 pts; higher mean in 1/48, lower in 46; Holm wins 0, Holm losses 6; min Δ -2.13
- **vms_lite vs verified_only**: mean Δ +6.51 pts; higher mean in 48/48, lower in 0; Holm wins 45, Holm losses 0; min Δ +0.69
- **vms_max vs best_fixed**: mean Δ -0.41 pts; higher mean in 4/48, lower in 44; Holm wins 0, Holm losses 3; min Δ -1.17
- **vms_max vs verified_only**: mean Δ +6.80 pts; higher mean in 48/48, lower in 0; Holm wins 47, Holm losses 0; min Δ +0.69
- **vms_stack vs best_fixed**: mean Δ -0.35 pts; higher mean in 16/48, lower in 32; Holm wins 0, Holm losses 4; min Δ -1.79
- **vms_stack vs verified_only**: mean Δ +6.86 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +0.94
- **vms_stack_cal vs best_fixed**: mean Δ +0.29 pts; higher mean in 36/48, lower in 12; Holm wins 0, Holm losses 0; min Δ -0.50
- **vms_stack_cal vs verified_only**: mean Δ +7.50 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.30

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 8.11 | 20.16 |
| naive | 7.64 | 14.82 |
| verifier_corrected | 5.93 | 11.60 |
| source_prior | 2.68 | 5.50 |
| ctx_eb | 2.43 | 6.07 |
| ca_eb | 3.63 | 9.09 |
| small_loss | 1.90 | 3.50 |
| coteach | 2.37 | 5.78 |
| glc | 1.02 | 2.41 |
| ptft | 2.45 | 4.48 |
| vms_1se | 1.33 | 2.60 |
| vms_max | 1.32 | 2.40 |
| vms_lite | 1.61 | 3.43 |
| vms_stack | 1.26 | 2.93 |
| vms_stack_cal | 0.61 | 1.04 |

## Per cell (vms_1se)

| learner   | noise_type   |   noise |   rho | rule    | ref           | ref_method    |   n |   acc |   ref_acc |   delta |    lo |    hi |     p |   regret |   p_holm |
|:----------|:-------------|--------:|------:|:--------|:--------------|:--------------|----:|------:|----------:|--------:|------:|------:|------:|---------:|---------:|
| bge_base  | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 87.95 |     80.29 |    7.66 |  6.02 |  9.43 | 0     |     1.58 |    0.002 |
| bge_base  | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 87.95 |     88.66 |   -0.71 | -1.51 |  0.03 | 0.106 |     1.58 |    1     |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 88.37 |     81.85 |    6.52 |  5.14 |  7.97 | 0     |     1.28 |    0.002 |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 88.37 |     88.9  |   -0.53 | -1.12 |  0.04 | 0.107 |     1.28 |    1     |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 89.01 |     83.82 |    5.19 |  4.26 |  6.2  | 0     |     0.96 |    0.002 |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | best_fixed    | small_loss    |  20 | 89.01 |     89.18 |   -0.17 | -0.58 |  0.26 | 0.466 |     0.96 |    1     |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 89.54 |     87.43 |    2.11 |  1.42 |  2.8  | 0     |     0.9  |    0.002 |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 89.54 |     89.64 |   -0.1  | -0.56 |  0.36 | 0.716 |     0.9  |    1     |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 83.52 |     80.29 |    3.23 |  1.44 |  5.18 | 0.003 |     2.6  |    0.013 |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | best_fixed    | coteach       |  20 | 83.52 |     84.55 |   -1.03 | -2.56 |  0.38 | 0.213 |     2.6  |    1     |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 85.14 |     82.04 |    3.1  |  1.85 |  4.39 | 0     |     1.59 |    0.002 |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | best_fixed    | coteach       |  20 | 85.14 |     85.12 |    0.02 | -0.64 |  0.81 | 0.98  |     1.59 |    1     |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 86.15 |     84.41 |    1.74 |  0.57 |  2.89 | 0.009 |     1.53 |    0.017 |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | best_fixed    | coteach       |  20 | 86.15 |     86.12 |    0.03 | -0.83 |  0.89 | 0.969 |     1.53 |    1     |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 87.94 |     87.13 |    0.81 |  0.26 |  1.35 | 0.012 |     1.12 |    0.017 |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | best_fixed    | coteach       |  20 | 87.94 |     88.03 |   -0.09 | -0.52 |  0.33 | 0.724 |     1.12 |    1     |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 86.2  |     80.34 |    5.86 |  4.1  |  7.81 | 0     |     0.88 |    0.002 |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 86.2  |     85.67 |    0.53 | -0.09 |  1.14 | 0.126 |     0.88 |    1     |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 86.22 |     81.84 |    4.38 |  3.03 |  5.77 | 0     |     1.21 |    0.002 |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | best_fixed    | coteach       |  20 | 86.22 |     86.23 |   -0.01 | -0.64 |  0.7  | 1     |     1.21 |    1     |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 86.52 |     83.99 |    2.53 |  1.61 |  3.53 | 0     |     1.92 |    0.002 |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | best_fixed    | coteach       |  20 | 86.52 |     87.15 |   -0.63 | -1.48 |  0.27 | 0.188 |     1.92 |    1     |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 88.57 |     86.87 |    1.7  |  0.95 |  2.5  | 0     |     0.96 |    0.002 |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 88.57 |     88.6  |   -0.03 | -0.65 |  0.61 | 0.951 |     0.96 |    1     |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 88.22 |     80.45 |    7.77 |  6.24 |  9.53 | 0     |     1.17 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 88.22 |     88.85 |   -0.63 | -1.23 | -0.12 | 0.039 |     1.17 |    1     |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 88.56 |     82.53 |    6.03 |  4.66 |  7.81 | 0     |     1.14 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 88.56 |     88.98 |   -0.42 | -0.97 |  0.03 | 0.135 |     1.14 |    1     |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 88.74 |     84.44 |    4.3  |  3.07 |  5.53 | 0     |     1.22 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 88.74 |     89.27 |   -0.53 | -1.26 |  0.15 | 0.177 |     1.22 |    1     |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 89.63 |     87.29 |    2.34 |  1.44 |  3.15 | 0     |     0.95 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | small_loss    |  20 | 89.63 |     89.88 |   -0.25 | -0.85 |  0.27 | 0.479 |     0.95 |    1     |
| bge_small | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 86.54 |     75.86 |   10.68 |  8.93 | 12.59 | 0     |     0.95 |    0.002 |
| bge_small | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 86.54 |     87.03 |   -0.49 | -1.01 | -0.01 | 0.082 |     0.95 |    1     |
| bge_small | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 86.77 |     77.95 |    8.82 |  7.41 | 10.24 | 0     |     1.04 |    0.002 |
| bge_small | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 86.77 |     87.31 |   -0.54 | -1.08 | -0.02 | 0.069 |     1.04 |    1     |
| bge_small | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 87.41 |     80.08 |    7.33 |  6.01 |  8.72 | 0     |     0.67 |    0.002 |
| bge_small | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 87.41 |     87.5  |   -0.09 | -0.57 |  0.39 | 0.751 |     0.67 |    1     |
| bge_small | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 87.54 |     84.97 |    2.57 |  2.03 |  3.09 | 0     |     0.9  |    0.002 |
| bge_small | context      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 87.54 |     88.03 |   -0.49 | -0.79 | -0.19 | 0.008 |     0.9  |    0.338 |
| bge_small | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 81.33 |     76.56 |    4.77 |  2.74 |  6.94 | 0     |     2.22 |    0.002 |
| bge_small | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 81.33 |     82.06 |   -0.73 | -1.98 |  0.5  | 0.283 |     2.22 |    1     |
| bge_small | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 81.87 |     77.94 |    3.93 |  2.31 |  5.81 | 0     |     2.4  |    0.002 |
| bge_small | context      |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 81.87 |     82.82 |   -0.95 | -1.62 | -0.26 | 0.015 |     2.4  |    0.603 |
| bge_small | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 83.82 |     80.98 |    2.84 |  1.68 |  4.09 | 0     |     1.41 |    0.002 |
| bge_small | context      |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 83.82 |     84.02 |   -0.2  | -0.89 |  0.52 | 0.609 |     1.41 |    1     |
| bge_small | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 85.9  |     84.42 |    1.48 |  0.62 |  2.29 | 0.004 |     1.17 |    0.013 |
| bge_small | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 85.9  |     85.99 |   -0.09 | -0.73 |  0.49 | 0.807 |     1.17 |    1     |
| bge_small | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 83.23 |     76.13 |    7.1  |  4.92 |  9.5  | 0     |     1.55 |    0.002 |
| bge_small | source       |     0.4 |  0.02 | vms_1se | best_fixed    | coteach       |  20 | 83.23 |     83.39 |   -0.16 | -1.46 |  1.18 | 0.828 |     1.55 |    1     |
| bge_small | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 83.41 |     78.44 |    4.97 |  3.56 |  6.56 | 0     |     1.88 |    0.002 |
| bge_small | source       |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 83.41 |     83.74 |   -0.33 | -1.18 |  0.44 | 0.472 |     1.88 |    1     |
| bge_small | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 84.8  |     80.43 |    4.37 |  3.2  |  5.67 | 0     |     1.22 |    0.002 |
| bge_small | source       |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 84.8  |     84.91 |   -0.11 | -0.89 |  0.65 | 0.795 |     1.22 |    1     |
| bge_small | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 86.33 |     84.13 |    2.2  |  1.44 |  3.03 | 0     |     0.71 |    0.002 |
| bge_small | source       |     0.4 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 86.33 |     86.33 |   -0    | -0.38 |  0.37 | 1     |     0.71 |    1     |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 86.14 |     76.4  |    9.74 |  7.71 | 12.01 | 0     |     1.4  |    0.002 |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 86.14 |     87.22 |   -1.08 | -1.86 | -0.4  | 0.007 |     1.4  |    0.308 |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 86.95 |     78.38 |    8.57 |  6.75 | 10.64 | 0     |     0.89 |    0.002 |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 86.95 |     87.4  |   -0.45 | -0.9  | -0.06 | 0.064 |     0.89 |    1     |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 86.89 |     81.03 |    5.86 |  4.64 |  7.13 | 0     |     1.06 |    0.002 |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 86.89 |     87.65 |   -0.76 | -1.32 | -0.22 | 0.017 |     1.06 |    0.671 |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 87.82 |     84.79 |    3.03 |  2.41 |  3.68 | 0     |     0.85 |    0.002 |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 87.82 |     88.14 |   -0.32 | -0.71 |  0.05 | 0.139 |     0.85 |    1     |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 81.21 |     63.72 |   17.49 | 15.45 | 19.4  | 0     |     1.36 |    0.002 |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 81.21 |     82.38 |   -1.17 | -1.81 | -0.64 | 0     |     1.36 |    0.012 |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 81.9  |     66.37 |   15.53 | 13.74 | 17.36 | 0     |     1.13 |    0.002 |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 81.9  |     82.54 |   -0.64 | -1.31 | -0.02 | 0.08  |     1.13 |    1     |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 81.79 |     69.25 |   12.54 | 11.17 | 13.89 | 0     |     1.49 |    0.002 |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 81.79 |     82.64 |   -0.85 | -1.41 | -0.34 | 0.007 |     1.49 |    0.295 |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 84.05 |     77.47 |    6.58 |  5.59 |  7.65 | 0     |     0.75 |    0.002 |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 84.05 |     84.19 |   -0.14 | -0.58 |  0.33 | 0.633 |     0.75 |    1     |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 73.86 |     63.66 |   10.2  |  8.47 | 11.94 | 0     |     2.07 |    0.002 |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 73.86 |     74.63 |   -0.77 | -1.75 |  0.24 | 0.16  |     2.07 |    1     |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 75.49 |     66.41 |    9.08 |  7.35 | 10.88 | 0     |     1.67 |    0.002 |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 75.49 |     75.9  |   -0.41 | -1.21 |  0.52 | 0.406 |     1.67 |    1     |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 77.64 |     70.33 |    7.31 |  6.16 |  8.5  | 0     |     1.42 |    0.002 |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 77.64 |     78    |   -0.36 | -0.84 |  0.07 | 0.162 |     1.42 |    1     |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 81.64 |     77    |    4.64 |  3.64 |  5.53 | 0     |     0.85 |    0.002 |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 81.64 |     82.17 |   -0.53 | -1.04 | -0.12 | 0.031 |     0.85 |    1     |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 74.94 |     63.76 |   11.18 |  9.6  | 12.78 | 0     |     2.34 |    0.002 |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 74.94 |     75.26 |   -0.32 | -1.73 |  1.04 | 0.687 |     2.34 |    1     |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 76.13 |     66.13 |   10    |  8.62 | 11.27 | 0     |     1.93 |    0.002 |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 76.13 |     76.05 |    0.08 | -0.93 |  1.04 | 0.897 |     1.93 |    1     |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 76.98 |     69.8  |    7.18 |  6.09 |  8.24 | 0     |     1.8  |    0.002 |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | best_fixed    | source_prior  |  20 | 76.98 |     77.44 |   -0.46 | -1.33 |  0.34 | 0.325 |     1.8  |    1     |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 80.84 |     76.28 |    4.56 |  3.79 |  5.29 | 0     |     1.19 |    0.002 |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 80.84 |     81.04 |   -0.2  | -0.7  |  0.27 | 0.471 |     1.19 |    1     |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 81.68 |     62.85 |   18.83 | 17.09 | 20.58 | 0     |     1.33 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 81.68 |     82.68 |   -1    | -1.61 | -0.37 | 0.007 |     1.33 |    0.297 |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 81.94 |     64.98 |   16.96 | 15.22 | 18.84 | 0     |     1.31 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 81.94 |     82.93 |   -0.99 | -1.55 | -0.45 | 0.004 |     1.31 |    0.165 |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 82.56 |     69.52 |   13.04 | 11.52 | 14.62 | 0     |     0.96 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 82.56 |     83.31 |   -0.75 | -1.08 | -0.41 | 0.001 |     0.96 |    0.042 |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 83.59 |     76.78 |    6.81 |  5.99 |  7.65 | 0     |     1.12 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 83.59 |     84.37 |   -0.78 | -1.28 | -0.4  | 0     |     1.12 |    0.012 |

## Picks (vms_1se)

|                                     | pick                                                       |
|:------------------------------------|:-----------------------------------------------------------|
| ('bge_base', 'context', 0.2, 0.02)  | glc@1.0:7, ctx_eb@1.0:4, coteach@1.0:2                     |
| ('bge_base', 'context', 0.2, 0.05)  | glc@1.0:7, small_loss@1.0:5, coteach@1.0:3                 |
| ('bge_base', 'context', 0.2, 0.1)   | coteach@1.0:7, glc@1.0:4, source_prior@0.5:3               |
| ('bge_base', 'context', 0.2, 0.25)  | coteach@1.0:5, small_loss@1.0:4, glc@1.0:4                 |
| ('bge_base', 'context', 0.4, 0.02)  | coteach@1.0:5, small_loss@1.0:4, ptft@1.0:2                |
| ('bge_base', 'context', 0.4, 0.05)  | coteach@1.0:5, small_loss@1.0:3, ctx_eb@0.5:3              |
| ('bge_base', 'context', 0.4, 0.1)   | coteach@1.0:7, ctx_eb@0.5:3, glc@1.0:2                     |
| ('bge_base', 'context', 0.4, 0.25)  | glc@1.0:5, ctx_eb@1.0:4, coteach@1.0:4                     |
| ('bge_base', 'source', 0.4, 0.02)   | glc@1.0:7, small_loss@1.0:5, coteach@1.0:4                 |
| ('bge_base', 'source', 0.4, 0.05)   | coteach@1.0:6, glc@1.0:4, ca_eb@1.0:4                      |
| ('bge_base', 'source', 0.4, 0.1)    | coteach@1.0:6, glc@1.0:6, small_loss@1.0:3                 |
| ('bge_base', 'source', 0.4, 0.25)   | coteach@1.0:5, glc@1.0:5, small_loss@1.0:3                 |
| ('bge_base', 'uniform', 0.2, 0.02)  | glc@1.0:9, small_loss@1.0:4, coteach@1.0:3                 |
| ('bge_base', 'uniform', 0.2, 0.05)  | small_loss@1.0:7, glc@1.0:6, coteach@1.0:2                 |
| ('bge_base', 'uniform', 0.2, 0.1)   | coteach@1.0:7, glc@1.0:5, small_loss@1.0:2                 |
| ('bge_base', 'uniform', 0.2, 0.25)  | coteach@1.0:8, small_loss@1.0:5, glc@1.0:4                 |
| ('bge_small', 'context', 0.2, 0.02) | glc@1.0:11, ctx_eb@1.0:2, naive@1.0:2                      |
| ('bge_small', 'context', 0.2, 0.05) | glc@1.0:5, small_loss@1.0:4, ca_eb@1.0:3                   |
| ('bge_small', 'context', 0.2, 0.1)  | glc@1.0:8, small_loss@1.0:5, ctx_eb@1.0:2                  |
| ('bge_small', 'context', 0.2, 0.25) | small_loss@1.0:7, coteach@1.0:4, glc@1.0:3                 |
| ('bge_small', 'context', 0.4, 0.02) | glc@1.0:5, small_loss@1.0:4, coteach@1.0:4                 |
| ('bge_small', 'context', 0.4, 0.05) | coteach@1.0:4, glc@1.0:4, ctx_eb@1.0:3                     |
| ('bge_small', 'context', 0.4, 0.1)  | coteach@1.0:6, glc@1.0:3, ctx_eb@0.25:2                    |
| ('bge_small', 'context', 0.4, 0.25) | ctx_eb@1.0:5, ca_eb@1.0:4, ctx_eb@0.5:4                    |
| ('bge_small', 'source', 0.4, 0.02)  | coteach@1.0:7, glc@1.0:5, small_loss@1.0:4                 |
| ('bge_small', 'source', 0.4, 0.05)  | glc@1.0:8, coteach@1.0:5, ctx_eb@0.25:2                    |
| ('bge_small', 'source', 0.4, 0.1)   | coteach@1.0:5, glc@1.0:5, small_loss@1.0:3                 |
| ('bge_small', 'source', 0.4, 0.25)  | coteach@1.0:9, glc@1.0:3, small_loss@1.0:2                 |
| ('bge_small', 'uniform', 0.2, 0.02) | glc@1.0:7, small_loss@1.0:5, coteach@1.0:2                 |
| ('bge_small', 'uniform', 0.2, 0.05) | glc@1.0:9, small_loss@1.0:5, ctx_eb@1.0:2                  |
| ('bge_small', 'uniform', 0.2, 0.1)  | glc@1.0:6, small_loss@1.0:5, coteach@1.0:4                 |
| ('bge_small', 'uniform', 0.2, 0.25) | glc@1.0:9, small_loss@1.0:4, coteach@1.0:3                 |
| ('tfidf', 'context', 0.2, 0.02)     | glc@1.0:7, naive@1.0:3, naive@0.5:2                        |
| ('tfidf', 'context', 0.2, 0.05)     | glc@1.0:9, small_loss@1.0:2, ptft@1.0:1                    |
| ('tfidf', 'context', 0.2, 0.1)      | glc@1.0:6, ptft@1.0:3, ctx_eb@1.0:3                        |
| ('tfidf', 'context', 0.2, 0.25)     | glc@1.0:7, ptft@1.0:4, ctx_eb@0.5:3                        |
| ('tfidf', 'context', 0.4, 0.02)     | glc@1.0:7, naive@0.5:3, naive@0.25:3                       |
| ('tfidf', 'context', 0.4, 0.05)     | glc@1.0:8, ctx_eb@1.0:3, ptft@1.0:3                        |
| ('tfidf', 'context', 0.4, 0.1)      | ctx_eb@1.0:6, ctx_eb@0.5:5, small_loss@1.0:3               |
| ('tfidf', 'context', 0.4, 0.25)     | ctx_eb@1.0:11, ctx_eb@0.5:6, ptft@1.0:1                    |
| ('tfidf', 'source', 0.4, 0.02)      | coteach@1.0:4, source_prior@0.5:3, glc@1.0:3               |
| ('tfidf', 'source', 0.4, 0.05)      | ctx_eb@0.5:4, glc@1.0:4, source_prior@1.0:3                |
| ('tfidf', 'source', 0.4, 0.1)       | small_loss@1.0:4, source_prior@1.0:3, ctx_eb@1.0:2         |
| ('tfidf', 'source', 0.4, 0.25)      | source_prior@0.5:5, glc@1.0:5, coteach@1.0:3               |
| ('tfidf', 'uniform', 0.2, 0.02)     | ctx_eb@1.0:4, source_prior@1.0:4, verifier_corrected@1.0:3 |
| ('tfidf', 'uniform', 0.2, 0.05)     | glc@1.0:5, ptft@1.0:2, verifier_corrected@1.0:2            |
| ('tfidf', 'uniform', 0.2, 0.1)      | ctx_eb@0.5:6, small_loss@1.0:4, glc@1.0:3                  |
| ('tfidf', 'uniform', 0.2, 0.25)     | glc@1.0:7, ctx_eb@0.5:2, small_loss@1.0:2                  |