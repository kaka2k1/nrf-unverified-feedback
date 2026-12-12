# VMS summary — results/vms2_k4

cells: 48, seeds/cell: 20

- **vms_1se vs best_fixed**: mean Δ -0.66 pts; higher mean in 4/48, lower in 44; Holm wins 0, Holm losses 3; min Δ -1.84
- **vms_1se vs verified_only**: mean Δ +6.79 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +0.88
- **vms_max vs best_fixed**: mean Δ -0.57 pts; higher mean in 4/48, lower in 44; Holm wins 0, Holm losses 3; min Δ -1.84
- **vms_max vs verified_only**: mean Δ +6.88 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.12

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 8.24 | 20.52 |
| naive | 7.68 | 15.23 |
| verifier_corrected | 6.00 | 11.64 |
| source_prior | 2.88 | 6.48 |
| ctx_eb | 2.57 | 6.25 |
| ca_eb | 3.63 | 8.68 |
| small_loss | 2.13 | 3.59 |
| coteach | 2.49 | 5.98 |
| glc | 0.93 | 2.40 |
| vms_1se | 1.45 | 2.87 |
| vms_max | 1.36 | 2.29 |

## Per cell (vms_1se)

| learner   | noise_type   |   noise |   rho | rule    | ref           | ref_method    |   n |   acc |   ref_acc |   delta |    lo |    hi |     p |   regret |   p_holm |
|:----------|:-------------|--------:|------:|:--------|:--------------|:--------------|----:|------:|----------:|--------:|------:|------:|------:|---------:|---------:|
| bge_base  | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 88.12 |     80    |    8.12 |  6.85 |  9.21 | 0     |     1.11 |    0     |
| bge_base  | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 88.12 |     88.81 |   -0.69 | -1.44 | -0    | 0.084 |     1.11 |    1     |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 88.75 |     82.15 |    6.6  |  5.56 |  7.55 | 0     |     0.76 |    0     |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 88.75 |     89.02 |   -0.27 | -0.81 |  0.23 | 0.366 |     0.76 |    1     |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 89.02 |     84.09 |    4.93 |  4.02 |  5.76 | 0     |     1.11 |    0     |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 89.02 |     89.4  |   -0.38 | -1.06 |  0.24 | 0.306 |     1.11 |    1     |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 89.31 |     86.9  |    2.41 |  1.57 |  3.29 | 0     |     1.12 |    0     |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 89.31 |     89.84 |   -0.53 | -0.96 | -0.1  | 0.031 |     1.12 |    0.963 |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 83.05 |     80.07 |    2.98 |  1.85 |  4.21 | 0     |     2.87 |    0     |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 83.05 |     84.87 |   -1.82 | -3.25 | -0.55 | 0.013 |     2.87 |    0.465 |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 85.37 |     81.19 |    4.18 |  3.12 |  5.2  | 0     |     1.2  |    0     |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 85.37 |     85.25 |    0.12 | -1.09 |  1.39 | 0.866 |     1.2  |    1     |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 86.02 |     83.15 |    2.87 |  2.13 |  3.62 | 0     |     1.72 |    0     |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | best_fixed    | coteach       |  20 | 86.02 |     86.38 |   -0.36 | -0.99 |  0.24 | 0.296 |     1.72 |    1     |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 87.77 |     86.74 |    1.03 |  0.58 |  1.47 | 0.001 |     1.44 |    0.001 |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 87.77 |     88.18 |   -0.41 | -1.2  |  0.36 | 0.345 |     1.44 |    1     |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 84.34 |     79.54 |    4.8  |  3.66 |  5.94 | 0     |     2.25 |    0     |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 84.34 |     85.25 |   -0.91 | -1.66 | -0.17 | 0.035 |     2.25 |    1     |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 85.81 |     81.99 |    3.82 |  2.65 |  5.05 | 0     |     1.45 |    0     |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | best_fixed    | coteach       |  20 | 85.81 |     86.27 |   -0.46 | -1.11 |  0.25 | 0.226 |     1.45 |    1     |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 86.61 |     84.03 |    2.58 |  2.08 |  3.16 | 0     |     1.3  |    0     |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 86.61 |     86.81 |   -0.2  | -0.87 |  0.5  | 0.603 |     1.3  |    1     |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 88.55 |     87.2  |    1.35 |  0.84 |  1.85 | 0     |     0.87 |    0     |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 88.55 |     88.48 |    0.07 | -0.37 |  0.5  | 0.796 |     0.87 |    1     |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 88.56 |     80.36 |    8.2  |  7.06 |  9.28 | 0     |     1.21 |    0     |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 88.56 |     89.4  |   -0.84 | -1.49 | -0.18 | 0.026 |     1.21 |    0.896 |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 88.41 |     82.18 |    6.23 |  5    |  7.41 | 0     |     1.61 |    0     |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 88.41 |     89.3  |   -0.89 | -1.46 | -0.35 | 0.006 |     1.61 |    0.25  |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 89.41 |     84.69 |    4.72 |  3.72 |  5.76 | 0     |     0.73 |    0     |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 89.41 |     89.57 |   -0.16 | -0.57 |  0.24 | 0.495 |     0.73 |    1     |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 90.04 |     87.46 |    2.58 |  1.83 |  3.39 | 0     |     0.58 |    0     |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 90.04 |     90.11 |   -0.07 | -0.37 |  0.25 | 0.718 |     0.58 |    1     |
| bge_small | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 87.12 |     76.72 |   10.4  |  9.13 | 11.65 | 0     |     0.94 |    0     |
| bge_small | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 87.12 |     87.78 |   -0.66 | -1.18 | -0.17 | 0.026 |     0.94 |    0.896 |
| bge_small | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 86.76 |     79.22 |    7.54 |  6.13 |  8.99 | 0     |     1.51 |    0     |
| bge_small | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 86.76 |     87.86 |   -1.1  | -1.81 | -0.46 | 0.004 |     1.51 |    0.168 |
| bge_small | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 87.56 |     81.87 |    5.69 |  4.82 |  6.69 | 0     |     1.23 |    0     |
| bge_small | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 87.56 |     88.19 |   -0.63 | -1.18 | -0.11 | 0.043 |     1.23 |    1     |
| bge_small | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 87.91 |     85.24 |    2.67 |  1.53 |  3.83 | 0     |     1.11 |    0.001 |
| bge_small | context      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 87.91 |     88.64 |   -0.73 | -1.2  | -0.26 | 0.007 |     1.11 |    0.298 |
| bge_small | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 81.05 |     76.57 |    4.48 |  3.43 |  5.55 | 0     |     2.68 |    0     |
| bge_small | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 81.05 |     82.66 |   -1.61 | -2.94 | -0.32 | 0.028 |     2.68 |    0.896 |
| bge_small | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 83.38 |     78.1  |    5.28 |  4.48 |  6.07 | 0     |     1.28 |    0     |
| bge_small | context      |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 83.38 |     83.21 |    0.17 | -1.14 |  1.45 | 0.818 |     1.28 |    1     |
| bge_small | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 84.15 |     81.09 |    3.06 |  2.24 |  3.89 | 0     |     1.99 |    0     |
| bge_small | context      |     0.4 |  0.1  | vms_1se | best_fixed    | coteach       |  20 | 84.15 |     84.83 |   -0.68 | -1.51 |  0.1  | 0.126 |     1.99 |    1     |
| bge_small | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 86.3  |     84.66 |    1.64 |  1.02 |  2.32 | 0     |     1.64 |    0     |
| bge_small | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 86.3  |     86.93 |   -0.63 | -1.21 | -0.09 | 0.053 |     1.64 |    1     |
| bge_small | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 83.63 |     75.96 |    7.67 |  6.27 |  9.09 | 0     |     1.75 |    0     |
| bge_small | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 83.63 |     84.36 |   -0.73 | -1.92 |  0.42 | 0.264 |     1.75 |    1     |
| bge_small | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 84.16 |     78.91 |    5.25 |  4.33 |  6.2  | 0     |     1.35 |    0     |
| bge_small | source       |     0.4 |  0.05 | vms_1se | best_fixed    | coteach       |  20 | 84.16 |     84.53 |   -0.37 | -1.04 |  0.28 | 0.312 |     1.35 |    1     |
| bge_small | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 85.03 |     81.51 |    3.52 |  2.72 |  4.33 | 0     |     1.42 |    0     |
| bge_small | source       |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 85.03 |     85.65 |   -0.62 | -1.37 |  0.21 | 0.156 |     1.42 |    1     |
| bge_small | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 86.4  |     85.52 |    0.88 |  0.18 |  1.56 | 0.03  |     1.56 |    0.03  |
| bge_small | source       |     0.4 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 86.4  |     86.94 |   -0.54 | -1.16 |  0.01 | 0.1   |     1.56 |    1     |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 86.84 |     76.51 |   10.33 |  9.14 | 11.5  | 0     |     1.2  |    0     |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 86.84 |     87.83 |   -0.99 | -1.64 | -0.39 | 0.008 |     1.2  |    0.305 |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 86.69 |     79.06 |    7.63 |  6.41 |  8.76 | 0     |     1.65 |    0     |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 86.69 |     88    |   -1.31 | -2.15 | -0.59 | 0.002 |     1.65 |    0.082 |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 87.67 |     82.13 |    5.54 |  4.52 |  6.55 | 0     |     1.16 |    0     |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 87.67 |     88.31 |   -0.64 | -1.12 | -0.22 | 0.014 |     1.16 |    0.492 |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 88.61 |     85.74 |    2.87 |  1.75 |  3.91 | 0     |     0.7  |    0     |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 88.61 |     88.68 |   -0.07 | -0.45 |  0.31 | 0.768 |     0.7  |    1     |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 81.11 |     62.73 |   18.38 | 16.4  | 20.37 | 0     |     2.14 |    0     |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 81.11 |     82.95 |   -1.84 | -2.8  | -1.03 | 0     |     2.14 |    0.003 |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 81.36 |     65.3  |   16.06 | 14.5  | 17.65 | 0     |     2.12 |    0     |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 81.36 |     83.16 |   -1.8  | -2.68 | -0.98 | 0     |     2.12 |    0.006 |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 82.36 |     69.66 |   12.7  | 11.17 | 14.16 | 0     |     1.56 |    0     |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 82.36 |     83.35 |   -0.99 | -1.79 | -0.11 | 0.036 |     1.56 |    1     |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 83.7  |     76.6  |    7.1  |  5.8  |  8.43 | 0     |     1.17 |    0     |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 83.7  |     84.33 |   -0.63 | -1.04 | -0.26 | 0.003 |     1.17 |    0.129 |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 73.34 |     63.23 |   10.11 |  8.39 | 11.8  | 0     |     2.43 |    0     |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 73.34 |     74.51 |   -1.17 | -3.03 |  0.55 | 0.249 |     2.43 |    1     |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 74.87 |     66.05 |    8.82 |  7.18 | 10.34 | 0     |     2.11 |    0     |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 74.87 |     75.6  |   -0.73 | -2.18 |  0.5  | 0.343 |     2.11 |    1     |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 77.41 |     69.82 |    7.59 |  5.86 |  9.26 | 0     |     2.17 |    0     |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 77.41 |     78.56 |   -1.15 | -2.64 |  0.13 | 0.143 |     2.17 |    1     |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 81.93 |     76.35 |    5.58 |  4.81 |  6.34 | 0     |     0.63 |    0     |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 81.93 |     82.07 |   -0.14 | -0.49 |  0.19 | 0.484 |     0.63 |    1     |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 74.56 |     62.39 |   12.17 | 10.5  | 13.84 | 0     |     2.19 |    0     |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 74.56 |     74.77 |   -0.21 | -1.38 |  0.86 | 0.753 |     2.19 |    1     |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 75.61 |     65.92 |    9.69 |  8.28 | 11.15 | 0     |     2.29 |    0     |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | best_fixed    | source_prior  |  20 | 75.61 |     76.44 |   -0.83 | -1.77 |  0.12 | 0.11  |     2.29 |    1     |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 78.2  |     70.58 |    7.62 |  6.35 |  8.95 | 0     |     1.14 |    0     |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | best_fixed    | source_prior  |  20 | 78.2  |     78.1  |    0.1  | -0.75 |  1    | 0.854 |     1.14 |    1     |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 80.87 |     76.37 |    4.5  |  3.68 |  5.33 | 0     |     0.81 |    0     |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 80.87 |     81.12 |   -0.25 | -0.68 |  0.12 | 0.286 |     0.81 |    1     |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 81.62 |     63.16 |   18.46 | 16.61 | 20.3  | 0     |     1.45 |    0     |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 81.62 |     82.82 |   -1.2  | -1.98 | -0.51 | 0.004 |     1.45 |    0.168 |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 82.57 |     66.34 |   16.23 | 14.65 | 17.85 | 0     |     0.79 |    0     |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 82.57 |     83.05 |   -0.48 | -0.89 | -0.12 | 0.025 |     0.79 |    0.889 |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 82.53 |     70.59 |   11.94 | 10.78 | 13.05 | 0     |     1.29 |    0     |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 82.53 |     83.54 |   -1.01 | -1.48 | -0.58 | 0     |     1.29 |    0.011 |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 83.91 |     76.91 |    7    |  6.1  |  7.95 | 0     |     0.9  |    0     |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 83.91 |     84.45 |   -0.54 | -0.92 | -0.21 | 0.008 |     0.9  |    0.305 |

## Picks (vms_1se)

|                                     | pick                                                |
|:------------------------------------|:----------------------------------------------------|
| ('bge_base', 'context', 0.2, 0.02)  | glc@1.0:9, coteach@1.0:3, small_loss@1.0:2          |
| ('bge_base', 'context', 0.2, 0.05)  | glc@1.0:6, small_loss@1.0:6, coteach@1.0:4          |
| ('bge_base', 'context', 0.2, 0.1)   | coteach@1.0:7, glc@1.0:6, small_loss@1.0:2          |
| ('bge_base', 'context', 0.2, 0.25)  | coteach@1.0:8, small_loss@1.0:5, glc@1.0:2          |
| ('bge_base', 'context', 0.4, 0.02)  | glc@1.0:5, ctx_eb@0.5:4, small_loss@1.0:3           |
| ('bge_base', 'context', 0.4, 0.05)  | coteach@1.0:4, small_loss@1.0:3, ctx_eb@0.5:3       |
| ('bge_base', 'context', 0.4, 0.1)   | coteach@1.0:6, ctx_eb@0.25:3, ctx_eb@1.0:3          |
| ('bge_base', 'context', 0.4, 0.25)  | ctx_eb@0.5:5, coteach@1.0:4, ctx_eb@1.0:3           |
| ('bge_base', 'source', 0.4, 0.02)   | glc@1.0:5, coteach@1.0:5, small_loss@1.0:3          |
| ('bge_base', 'source', 0.4, 0.05)   | coteach@1.0:6, glc@1.0:5, source_prior@1.0:2        |
| ('bge_base', 'source', 0.4, 0.1)    | glc@1.0:7, coteach@1.0:4, ca_eb@1.0:2               |
| ('bge_base', 'source', 0.4, 0.25)   | glc@1.0:4, coteach@1.0:4, source_prior@0.5:3        |
| ('bge_base', 'uniform', 0.2, 0.02)  | small_loss@1.0:5, glc@1.0:4, coteach@1.0:2          |
| ('bge_base', 'uniform', 0.2, 0.05)  | small_loss@1.0:6, glc@1.0:5, coteach@1.0:4          |
| ('bge_base', 'uniform', 0.2, 0.1)   | glc@1.0:7, coteach@1.0:5, small_loss@1.0:3          |
| ('bge_base', 'uniform', 0.2, 0.25)  | small_loss@1.0:7, coteach@1.0:6, glc@1.0:5          |
| ('bge_small', 'context', 0.2, 0.02) | glc@1.0:8, small_loss@1.0:4, naive@0.5:2            |
| ('bge_small', 'context', 0.2, 0.05) | glc@1.0:8, small_loss@1.0:3, ctx_eb@1.0:3           |
| ('bge_small', 'context', 0.2, 0.1)  | glc@1.0:7, small_loss@1.0:4, coteach@1.0:4          |
| ('bge_small', 'context', 0.2, 0.25) | small_loss@1.0:6, glc@1.0:4, ctx_eb@0.5:3           |
| ('bge_small', 'context', 0.4, 0.02) | coteach@1.0:5, glc@1.0:4, small_loss@1.0:4          |
| ('bge_small', 'context', 0.4, 0.05) | glc@1.0:6, coteach@1.0:6, ca_eb@1.0:4               |
| ('bge_small', 'context', 0.4, 0.1)  | ctx_eb@0.5:4, glc@1.0:3, coteach@1.0:3              |
| ('bge_small', 'context', 0.4, 0.25) | ctx_eb@0.5:5, small_loss@1.0:4, ctx_eb@1.0:3        |
| ('bge_small', 'source', 0.4, 0.02)  | glc@1.0:7, small_loss@1.0:4, coteach@1.0:4          |
| ('bge_small', 'source', 0.4, 0.05)  | coteach@1.0:7, glc@1.0:5, source_prior@0.25:2       |
| ('bge_small', 'source', 0.4, 0.1)   | glc@1.0:5, coteach@1.0:5, source_prior@0.25:3       |
| ('bge_small', 'source', 0.4, 0.25)  | glc@1.0:6, coteach@1.0:3, verified_only@1.0:3       |
| ('bge_small', 'uniform', 0.2, 0.02) | glc@1.0:8, small_loss@1.0:5, naive@0.25:3           |
| ('bge_small', 'uniform', 0.2, 0.05) | glc@1.0:6, small_loss@1.0:4, naive@0.25:3           |
| ('bge_small', 'uniform', 0.2, 0.1)  | glc@1.0:9, small_loss@1.0:4, coteach@1.0:2          |
| ('bge_small', 'uniform', 0.2, 0.25) | glc@1.0:9, coteach@1.0:4, small_loss@1.0:4          |
| ('tfidf', 'context', 0.2, 0.02)     | glc@1.0:5, source_prior@1.0:3, naive@1.0:2          |
| ('tfidf', 'context', 0.2, 0.05)     | glc@1.0:4, ctx_eb@1.0:3, naive@0.5:2                |
| ('tfidf', 'context', 0.2, 0.1)      | glc@1.0:6, source_prior@0.5:4, small_loss@1.0:3     |
| ('tfidf', 'context', 0.2, 0.25)     | glc@1.0:7, small_loss@1.0:4, ctx_eb@0.5:3           |
| ('tfidf', 'context', 0.4, 0.02)     | glc@1.0:5, ctx_eb@0.25:3, small_loss@1.0:2          |
| ('tfidf', 'context', 0.4, 0.05)     | glc@1.0:6, small_loss@1.0:4, ctx_eb@0.5:3           |
| ('tfidf', 'context', 0.4, 0.1)      | ctx_eb@1.0:9, ctx_eb@0.5:4, ca_eb@1.0:2             |
| ('tfidf', 'context', 0.4, 0.25)     | ctx_eb@1.0:12, ctx_eb@0.5:4, ctx_eb@0.25:2          |
| ('tfidf', 'source', 0.4, 0.02)      | glc@1.0:6, source_prior@0.5:3, ctx_eb@0.5:3         |
| ('tfidf', 'source', 0.4, 0.05)      | source_prior@1.0:4, coteach@1.0:3, small_loss@1.0:3 |
| ('tfidf', 'source', 0.4, 0.1)       | source_prior@1.0:6, small_loss@1.0:4, glc@1.0:3     |
| ('tfidf', 'source', 0.4, 0.25)      | ctx_eb@0.5:5, source_prior@0.5:3, ctx_eb@1.0:3      |
| ('tfidf', 'uniform', 0.2, 0.02)     | glc@1.0:8, naive@1.0:3, source_prior@0.5:2          |
| ('tfidf', 'uniform', 0.2, 0.05)     | glc@1.0:9, small_loss@1.0:5, source_prior@1.0:2     |
| ('tfidf', 'uniform', 0.2, 0.1)      | glc@1.0:7, ctx_eb@0.5:3, verifier_corrected@1.0:2   |
| ('tfidf', 'uniform', 0.2, 0.25)     | glc@1.0:8, coteach@1.0:4, source_prior@1.0:3        |