# VMS summary — results/vms2_k16

cells: 48, seeds/cell: 20

- **vms_1se vs best_fixed**: mean Δ -0.35 pts; higher mean in 6/48, lower in 42; Holm wins 0, Holm losses 0; min Δ -1.23
- **vms_1se vs verified_only**: mean Δ +18.81 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.13
- **vms_max vs best_fixed**: mean Δ -0.35 pts; higher mean in 6/48, lower in 42; Holm wins 0, Holm losses 0; min Δ -1.23
- **vms_max vs verified_only**: mean Δ +18.81 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.13

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 19.95 | 35.82 |
| naive | 4.46 | 10.30 |
| verifier_corrected | 3.05 | 5.65 |
| source_prior | 2.38 | 10.20 |
| ctx_eb | 2.31 | 9.33 |
| ca_eb | 6.18 | 17.12 |
| small_loss | 1.44 | 2.88 |
| coteach | 2.03 | 6.17 |
| glc | 0.93 | 3.16 |
| vms_1se | 1.14 | 2.33 |
| vms_max | 1.14 | 2.33 |

## Per cell (vms_1se)

| learner   | noise_type   |   noise |   rho | rule    | ref           | ref_method    |   n |   acc |   ref_acc |   delta |    lo |    hi |     p |   regret |   p_holm |
|:----------|:-------------|--------:|------:|:--------|:--------------|:--------------|----:|------:|----------:|--------:|------:|------:|------:|---------:|---------:|
| bge_base  | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 91.78 |     64.55 |   27.23 | 25.23 | 29.24 | 0     |     0.95 |    0     |
| bge_base  | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 91.78 |     92.12 |   -0.34 | -0.87 |  0.16 | 0.248 |     0.95 |    1     |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 92.19 |     70.68 |   21.51 | 19.27 | 23.72 | 0     |     0.8  |    0     |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 92.19 |     92.35 |   -0.16 | -0.67 |  0.29 | 0.562 |     0.8  |    1     |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 92.41 |     77.76 |   14.65 | 13.34 | 15.99 | 0     |     0.75 |    0     |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 92.41 |     92.58 |   -0.17 | -0.5  |  0.14 | 0.362 |     0.75 |    1     |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 92.85 |     87.03 |    5.82 |  5.09 |  6.45 | 0     |     0.76 |    0     |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | best_fixed    | small_loss    |  20 | 92.85 |     93.12 |   -0.27 | -0.58 |  0.03 | 0.121 |     0.76 |    1     |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 87.59 |     65.02 |   22.57 | 20.08 | 24.97 | 0     |     1.34 |    0     |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 87.59 |     87.54 |    0.05 | -0.9  |  0.95 | 0.938 |     1.34 |    1     |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 88.34 |     71.8  |   16.54 | 14.52 | 18.5  | 0     |     1.78 |    0     |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | best_fixed    | small_loss    |  20 | 88.34 |     89.22 |   -0.88 | -1.52 | -0.28 | 0.017 |     1.78 |    0.764 |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 90.04 |     78.26 |   11.78 | 10.51 | 13.06 | 0     |     0.83 |    0     |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 90.04 |     90.18 |   -0.14 | -0.78 |  0.45 | 0.701 |     0.83 |    1     |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 91.97 |     86.84 |    5.13 |  4.29 |  6    | 0     |     0.64 |    0     |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | best_fixed    | coteach       |  20 | 91.97 |     91.99 |   -0.02 | -0.37 |  0.33 | 0.956 |     0.64 |    1     |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 87.2  |     65.06 |   22.14 | 19.65 | 24.68 | 0     |     2.26 |    0     |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 87.2  |     88.03 |   -0.83 | -2.49 |  1.14 | 0.432 |     2.26 |    1     |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 88.68 |     70.42 |   18.26 | 15.97 | 20.37 | 0     |     1.53 |    0     |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | best_fixed    | small_loss    |  20 | 88.68 |     89.05 |   -0.37 | -1.46 |  0.44 | 0.621 |     1.53 |    1     |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 89.68 |     76.49 |   13.19 | 11.63 | 14.63 | 0     |     1.13 |    0     |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 89.68 |     90.03 |   -0.35 | -0.94 |  0.21 | 0.285 |     1.13 |    1     |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 91.47 |     86.25 |    5.22 |  4.46 |  6.12 | 0     |     0.68 |    0     |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | best_fixed    | small_loss    |  20 | 91.47 |     91.58 |   -0.11 | -0.48 |  0.27 | 0.631 |     0.68 |    1     |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 91.06 |     65.19 |   25.87 | 23.71 | 27.97 | 0     |     1.38 |    0     |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 91.06 |     91.58 |   -0.52 | -1.7  |  0.89 | 0.494 |     1.38 |    1     |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 91.79 |     71.25 |   20.54 | 18.48 | 22.68 | 0     |     1.21 |    0     |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 91.79 |     92.64 |   -0.85 | -1.48 | -0.31 | 0.008 |     1.21 |    0.393 |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 92.18 |     77.47 |   14.71 | 13.1  | 16.47 | 0     |     1    |    0     |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 92.18 |     92.64 |   -0.46 | -1    |  0.02 | 0.119 |     1    |    1     |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 93.13 |     86.67 |    6.46 |  5.31 |  7.71 | 0     |     0.5  |    0     |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 93.13 |     93.28 |   -0.15 | -0.5  |  0.18 | 0.439 |     0.5  |    1     |
| bge_small | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 88.52 |     56.25 |   32.27 | 30.67 | 33.92 | 0     |     1.27 |    0     |
| bge_small | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 88.52 |     89.14 |   -0.62 | -1.23 |  0.08 | 0.095 |     1.27 |    1     |
| bge_small | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 89.27 |     62.19 |   27.08 | 25.08 | 29.1  | 0     |     0.75 |    0     |
| bge_small | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 89.27 |     89.41 |   -0.14 | -0.75 |  0.49 | 0.704 |     0.75 |    1     |
| bge_small | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 89.34 |     69.12 |   20.22 | 18.21 | 22.16 | 0     |     0.92 |    0     |
| bge_small | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 89.34 |     89.75 |   -0.41 | -1    |  0.12 | 0.193 |     0.92 |    1     |
| bge_small | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 90.37 |     81.33 |    9.04 |  8.17 |  9.91 | 0     |     0.84 |    0     |
| bge_small | context      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 90.37 |     90.83 |   -0.46 | -0.82 | -0.1  | 0.026 |     0.84 |    1     |
| bge_small | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 83.44 |     56.12 |   27.32 | 24.72 | 29.99 | 0     |     1.83 |    0     |
| bge_small | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 83.44 |     84.64 |   -1.2  | -2.51 |  0.14 | 0.098 |     1.83 |    1     |
| bge_small | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 84.53 |     63.24 |   21.29 | 19.19 | 23.33 | 0     |     1.7  |    0     |
| bge_small | context      |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 84.53 |     85.76 |   -1.23 | -1.94 | -0.48 | 0.006 |     1.7  |    0.281 |
| bge_small | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 86.61 |     70.59 |   16.02 | 14.7  | 17.4  | 0     |     0.93 |    0     |
| bge_small | context      |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 86.61 |     87.04 |   -0.43 | -1.02 |  0.2  | 0.207 |     0.93 |    1     |
| bge_small | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 88.81 |     81.21 |    7.6  |  6.61 |  8.64 | 0     |     0.69 |    0     |
| bge_small | context      |     0.4 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 88.81 |     88.72 |    0.09 | -0.52 |  0.59 | 0.817 |     0.69 |    1     |
| bge_small | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 82.83 |     56.77 |   26.06 | 23.72 | 28.63 | 0     |     2.15 |    0     |
| bge_small | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 82.83 |     83.26 |   -0.43 | -1.65 |  1    | 0.577 |     2.15 |    1     |
| bge_small | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 83.85 |     62.66 |   21.19 | 19.41 | 23.04 | 0     |     1.83 |    0     |
| bge_small | source       |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 83.85 |     84.92 |   -1.07 | -2.13 | -0.12 | 0.06  |     1.83 |    1     |
| bge_small | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 85.44 |     69.09 |   16.35 | 14.55 | 18.09 | 0     |     1.3  |    0     |
| bge_small | source       |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 85.44 |     85.94 |   -0.5  | -1.22 |  0.16 | 0.215 |     1.3  |    1     |
| bge_small | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 87.69 |     80.94 |    6.75 |  6.05 |  7.44 | 0     |     1.08 |    0     |
| bge_small | source       |     0.4 |  0.25 | vms_1se | best_fixed    | coteach       |  20 | 87.69 |     88.21 |   -0.52 | -1    | -0.11 | 0.025 |     1.08 |    1     |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 88.51 |     55.92 |   32.59 | 30.68 | 34.54 | 0     |     1.1  |    0     |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 88.51 |     88.91 |   -0.4  | -1.31 |  0.76 | 0.516 |     1.1  |    1     |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 89.24 |     62.23 |   27.01 | 24.83 | 29.28 | 0     |     0.84 |    0     |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 89.24 |     89.77 |   -0.53 | -1.01 | -0.04 | 0.051 |     0.84 |    1     |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 89.49 |     69.06 |   20.43 | 18.73 | 22.19 | 0     |     0.97 |    0     |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 89.49 |     90.23 |   -0.74 | -1.33 | -0.17 | 0.024 |     0.97 |    1     |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 90.43 |     81.02 |    9.41 |  8.04 | 10.96 | 0     |     0.59 |    0     |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 90.43 |     90.54 |   -0.11 | -0.42 |  0.19 | 0.542 |     0.59 |    1     |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 91.21 |     57.52 |   33.69 | 31.62 | 35.89 | 0     |     1.03 |    0     |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 91.21 |     91.28 |   -0.07 | -0.68 |  0.59 | 0.861 |     1.03 |    1     |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 91.78 |     64.06 |   27.72 | 25.95 | 29.55 | 0     |     0.77 |    0     |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 91.78 |     91.83 |   -0.05 | -0.53 |  0.44 | 0.88  |     0.77 |    1     |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 91.89 |     71.74 |   20.15 | 18.88 | 21.38 | 0     |     0.82 |    0     |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 91.89 |     91.98 |   -0.09 | -0.42 |  0.2  | 0.633 |     0.82 |    1     |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 92.63 |     83.49 |    9.14 |  7.95 | 10.51 | 0     |     0.53 |    0     |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 92.63 |     92.7  |   -0.07 | -0.33 |  0.19 | 0.658 |     0.53 |    1     |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 85.37 |     56.77 |   28.6  | 26.38 | 30.76 | 0     |     1.51 |    0     |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 85.37 |     85.15 |    0.22 | -0.96 |  1.46 | 0.745 |     1.51 |    1     |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 86.26 |     63.78 |   22.48 | 20.83 | 24.22 | 0     |     1.57 |    0     |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | best_fixed    | small_loss    |  20 | 86.26 |     86.64 |   -0.38 | -1.17 |  0.44 | 0.398 |     1.57 |    1     |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 88.21 |     72.05 |   16.16 | 15.07 | 17.23 | 0     |     0.97 |    0     |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 88.21 |     87.99 |    0.22 | -0.48 |  0.96 | 0.585 |     0.97 |    1     |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 91.48 |     83.7  |    7.78 |  6.83 |  8.8  | 0     |     0.49 |    0     |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 91.48 |     91.47 |    0.01 | -0.06 |  0.09 | 1     |     0.49 |    1     |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 84.9  |     57.07 |   27.83 | 25.55 | 30.09 | 0     |     2.33 |    0     |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | best_fixed    | small_loss    |  20 | 84.9  |     85.09 |   -0.19 | -1.93 |  1.52 | 0.847 |     2.33 |    1     |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 86.22 |     63.38 |   22.84 | 20.81 | 24.89 | 0     |     1.9  |    0     |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | best_fixed    | source_prior  |  20 | 86.22 |     86.12 |    0.1  | -1.03 |  1.34 | 0.888 |     1.9  |    1     |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 87.43 |     70.83 |   16.6  | 15.15 | 18.11 | 0     |     1.68 |    0     |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | best_fixed    | source_prior  |  20 | 87.43 |     87.93 |   -0.5  | -1.32 |  0.24 | 0.256 |     1.68 |    1     |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 90.33 |     83.73 |    6.6  |  5.79 |  7.43 | 0     |     1.32 |    0     |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | best_fixed    | small_loss    |  20 | 90.33 |     91.14 |   -0.81 | -1.49 | -0.16 | 0.032 |     1.32 |    1     |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 91.23 |     56.53 |   34.7  | 32.74 | 36.64 | 0     |     1.12 |    0     |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 91.23 |     91.89 |   -0.66 | -1.15 | -0.15 | 0.023 |     1.12 |    1     |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 91.34 |     63.94 |   27.4  | 25.38 | 29.48 | 0     |     1.1  |    0     |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | source_prior  |  20 | 91.34 |     91.62 |   -0.28 | -0.69 |  0.14 | 0.23  |     1.1  |    1     |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 91.9  |     72.01 |   19.89 | 18.55 | 21.35 | 0     |     0.7  |    0     |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 91.9  |     91.93 |   -0.03 | -0.36 |  0.33 | 0.911 |     0.7  |    1     |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 92.69 |     83.77 |    8.92 |  7.69 | 10.1  | 0     |     0.54 |    0     |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 92.69 |     92.7  |   -0.01 | -0.22 |  0.19 | 1     |     0.54 |    1     |

## Picks (vms_1se)

|                                     | pick                                                       |
|:------------------------------------|:-----------------------------------------------------------|
| ('bge_base', 'context', 0.2, 0.02)  | glc@1.0:6, small_loss@1.0:4, naive@1.0:3                   |
| ('bge_base', 'context', 0.2, 0.05)  | glc@1.0:4, small_loss@1.0:4, naive@1.0:3                   |
| ('bge_base', 'context', 0.2, 0.1)   | glc@1.0:5, ctx_eb@1.0:4, verifier_corrected@1.0:3          |
| ('bge_base', 'context', 0.2, 0.25)  | small_loss@1.0:6, glc@1.0:6, coteach@1.0:3                 |
| ('bge_base', 'context', 0.4, 0.02)  | glc@1.0:6, coteach@1.0:5, small_loss@1.0:5                 |
| ('bge_base', 'context', 0.4, 0.05)  | small_loss@1.0:9, coteach@1.0:5, glc@1.0:3                 |
| ('bge_base', 'context', 0.4, 0.1)   | coteach@1.0:8, glc@1.0:5, ctx_eb@1.0:4                     |
| ('bge_base', 'context', 0.4, 0.25)  | coteach@1.0:6, small_loss@1.0:5, glc@1.0:4                 |
| ('bge_base', 'source', 0.4, 0.02)   | coteach@1.0:6, small_loss@1.0:5, naive@0.5:2               |
| ('bge_base', 'source', 0.4, 0.05)   | small_loss@1.0:7, coteach@1.0:5, glc@1.0:3                 |
| ('bge_base', 'source', 0.4, 0.1)    | glc@1.0:5, small_loss@1.0:5, coteach@1.0:4                 |
| ('bge_base', 'source', 0.4, 0.25)   | small_loss@1.0:7, coteach@1.0:5, glc@1.0:4                 |
| ('bge_base', 'uniform', 0.2, 0.02)  | naive@1.0:5, small_loss@1.0:3, coteach@1.0:2               |
| ('bge_base', 'uniform', 0.2, 0.05)  | glc@1.0:5, small_loss@1.0:4, verifier_corrected@1.0:3      |
| ('bge_base', 'uniform', 0.2, 0.1)   | small_loss@1.0:6, verifier_corrected@1.0:4, glc@1.0:4      |
| ('bge_base', 'uniform', 0.2, 0.25)  | small_loss@1.0:5, coteach@1.0:4, glc@1.0:4                 |
| ('bge_small', 'context', 0.2, 0.02) | glc@1.0:7, naive@1.0:4, source_prior@1.0:3                 |
| ('bge_small', 'context', 0.2, 0.05) | glc@1.0:6, coteach@1.0:4, naive@1.0:4                      |
| ('bge_small', 'context', 0.2, 0.1)  | small_loss@1.0:5, coteach@1.0:5, verifier_corrected@1.0:2  |
| ('bge_small', 'context', 0.2, 0.25) | glc@1.0:5, coteach@1.0:4, ctx_eb@1.0:3                     |
| ('bge_small', 'context', 0.4, 0.02) | glc@1.0:5, naive@0.25:3, coteach@1.0:3                     |
| ('bge_small', 'context', 0.4, 0.05) | small_loss@1.0:8, glc@1.0:4, coteach@1.0:4                 |
| ('bge_small', 'context', 0.4, 0.1)  | glc@1.0:7, coteach@1.0:6, small_loss@1.0:5                 |
| ('bge_small', 'context', 0.4, 0.25) | coteach@1.0:6, ctx_eb@1.0:6, glc@1.0:5                     |
| ('bge_small', 'source', 0.4, 0.02)  | glc@1.0:4, coteach@1.0:4, small_loss@1.0:3                 |
| ('bge_small', 'source', 0.4, 0.05)  | small_loss@1.0:7, coteach@1.0:5, glc@1.0:4                 |
| ('bge_small', 'source', 0.4, 0.1)   | glc@1.0:9, coteach@1.0:4, small_loss@1.0:3                 |
| ('bge_small', 'source', 0.4, 0.25)  | small_loss@1.0:6, glc@1.0:5, source_prior@1.0:4            |
| ('bge_small', 'uniform', 0.2, 0.02) | glc@1.0:7, naive@1.0:5, small_loss@1.0:3                   |
| ('bge_small', 'uniform', 0.2, 0.05) | glc@1.0:6, verifier_corrected@1.0:5, small_loss@1.0:3      |
| ('bge_small', 'uniform', 0.2, 0.1)  | coteach@1.0:5, glc@1.0:4, naive@1.0:4                      |
| ('bge_small', 'uniform', 0.2, 0.25) | glc@1.0:8, coteach@1.0:5, verifier_corrected@1.0:3         |
| ('tfidf', 'context', 0.2, 0.02)     | source_prior@1.0:5, small_loss@1.0:4, ctx_eb@1.0:2         |
| ('tfidf', 'context', 0.2, 0.05)     | source_prior@1.0:6, glc@1.0:3, small_loss@1.0:3            |
| ('tfidf', 'context', 0.2, 0.1)      | source_prior@1.0:6, verifier_corrected@1.0:3, ctx_eb@1.0:3 |
| ('tfidf', 'context', 0.2, 0.25)     | glc@1.0:7, ctx_eb@1.0:5, coteach@1.0:3                     |
| ('tfidf', 'context', 0.4, 0.02)     | small_loss@1.0:5, glc@1.0:4, naive@0.25:3                  |
| ('tfidf', 'context', 0.4, 0.05)     | glc@1.0:6, small_loss@1.0:5, coteach@1.0:3                 |
| ('tfidf', 'context', 0.4, 0.1)      | glc@1.0:7, ctx_eb@1.0:5, small_loss@1.0:3                  |
| ('tfidf', 'context', 0.4, 0.25)     | ctx_eb@1.0:14, ctx_eb@0.5:2, glc@1.0:2                     |
| ('tfidf', 'source', 0.4, 0.02)      | source_prior@1.0:5, glc@1.0:4, small_loss@1.0:4            |
| ('tfidf', 'source', 0.4, 0.05)      | small_loss@1.0:5, glc@1.0:4, source_prior@1.0:3            |
| ('tfidf', 'source', 0.4, 0.1)       | source_prior@1.0:5, ctx_eb@1.0:5, small_loss@1.0:2         |
| ('tfidf', 'source', 0.4, 0.25)      | glc@1.0:6, source_prior@1.0:4, coteach@1.0:3               |
| ('tfidf', 'uniform', 0.2, 0.02)     | naive@1.0:4, naive@0.25:3, naive@0.5:3                     |
| ('tfidf', 'uniform', 0.2, 0.05)     | naive@1.0:4, source_prior@1.0:4, glc@1.0:4                 |
| ('tfidf', 'uniform', 0.2, 0.1)      | glc@1.0:4, verifier_corrected@1.0:3, naive@0.5:3           |
| ('tfidf', 'uniform', 0.2, 0.25)     | source_prior@1.0:5, glc@1.0:5, small_loss@1.0:4            |