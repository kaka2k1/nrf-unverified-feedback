# VMS summary — results/vms4_k16

cells: 48, seeds/cell: 20

- **vms_1se vs best_fixed**: mean Δ -0.37 pts; higher mean in 5/48, lower in 43; Holm wins 0, Holm losses 0; min Δ -1.20
- **vms_1se vs verified_only**: mean Δ +18.79 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.13
- **vms_lite vs best_fixed**: mean Δ -0.57 pts; higher mean in 4/48, lower in 44; Holm wins 0, Holm losses 1; min Δ -1.96
- **vms_lite vs verified_only**: mean Δ +18.59 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.08
- **vms_max vs best_fixed**: mean Δ -0.37 pts; higher mean in 5/48, lower in 43; Holm wins 0, Holm losses 0; min Δ -1.20
- **vms_max vs verified_only**: mean Δ +18.79 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.13
- **vms_stack vs best_fixed**: mean Δ +0.03 pts; higher mean in 24/48, lower in 23; Holm wins 1, Holm losses 0; min Δ -1.02
- **vms_stack vs verified_only**: mean Δ +19.19 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.22
- **vms_stack_cal vs best_fixed**: mean Δ +0.47 pts; higher mean in 43/48, lower in 5; Holm wins 1, Holm losses 0; min Δ -0.31
- **vms_stack_cal vs verified_only**: mean Δ +19.63 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.67

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 19.97 | 35.83 |
| naive | 4.48 | 10.34 |
| verifier_corrected | 3.07 | 5.65 |
| source_prior | 2.40 | 10.20 |
| ctx_eb | 2.33 | 9.42 |
| ca_eb | 6.20 | 17.21 |
| small_loss | 1.46 | 2.89 |
| coteach | 2.06 | 6.26 |
| glc | 0.95 | 3.16 |
| ptft | 2.30 | 4.49 |
| vms_1se | 1.18 | 2.37 |
| vms_max | 1.18 | 2.37 |
| vms_lite | 1.38 | 3.15 |
| vms_stack | 0.78 | 1.57 |
| vms_stack_cal | 0.34 | 0.90 |

## Per cell (vms_1se)

| learner   | noise_type   |   noise |   rho | rule    | ref           | ref_method    |   n |   acc |   ref_acc |   delta |    lo |    hi |     p |   regret |   p_holm |
|:----------|:-------------|--------:|------:|:--------|:--------------|:--------------|----:|------:|----------:|--------:|------:|------:|------:|---------:|---------:|
| bge_base  | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 91.78 |     64.55 |   27.23 | 25.24 | 29.15 | 0     |     0.95 |    0.002 |
| bge_base  | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 91.78 |     92.12 |   -0.34 | -0.89 |  0.16 | 0.248 |     0.95 |    1     |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 92.2  |     70.68 |   21.52 | 19.34 | 23.71 | 0     |     0.79 |    0.002 |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 92.2  |     92.35 |   -0.15 | -0.65 |  0.31 | 0.589 |     0.79 |    1     |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 92.43 |     77.76 |   14.67 | 13.38 | 15.96 | 0     |     0.73 |    0.002 |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 92.43 |     92.58 |   -0.15 | -0.48 |  0.16 | 0.429 |     0.73 |    1     |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 92.85 |     87.03 |    5.82 |  5.11 |  6.45 | 0     |     0.76 |    0.002 |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | best_fixed    | small_loss    |  20 | 92.85 |     93.12 |   -0.27 | -0.58 |  0.03 | 0.121 |     0.76 |    1     |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 87.64 |     65.02 |   22.62 | 20.21 | 25.04 | 0     |     1.34 |    0.002 |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 87.64 |     87.54 |    0.1  | -0.91 |  1    | 0.86  |     1.34 |    1     |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 88.34 |     71.8  |   16.54 | 14.56 | 18.53 | 0     |     1.79 |    0.002 |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | best_fixed    | small_loss    |  20 | 88.34 |     89.22 |   -0.88 | -1.55 | -0.28 | 0.017 |     1.79 |    0.747 |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 90.04 |     78.26 |   11.78 | 10.53 | 13.05 | 0     |     0.83 |    0.002 |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 90.04 |     90.18 |   -0.14 | -0.78 |  0.46 | 0.701 |     0.83 |    1     |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 91.97 |     86.84 |    5.13 |  4.29 |  5.99 | 0     |     0.68 |    0.002 |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | best_fixed    | coteach       |  20 | 91.97 |     91.99 |   -0.02 | -0.38 |  0.34 | 0.956 |     0.68 |    1     |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 87.2  |     65.06 |   22.14 | 19.62 | 24.7  | 0     |     2.26 |    0.002 |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 87.2  |     88.03 |   -0.83 | -2.53 |  1.18 | 0.433 |     2.26 |    1     |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 88.9  |     70.42 |   18.48 | 16.56 | 20.46 | 0     |     1.31 |    0.002 |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | best_fixed    | small_loss    |  20 | 88.9  |     89.05 |   -0.15 | -0.81 |  0.46 | 0.692 |     1.31 |    1     |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 89.55 |     76.49 |   13.06 | 11.51 | 14.5  | 0     |     1.26 |    0.002 |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 89.55 |     90.03 |   -0.48 | -1.12 |  0.11 | 0.164 |     1.26 |    1     |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 91.47 |     86.25 |    5.22 |  4.48 |  6.11 | 0     |     0.68 |    0.002 |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | best_fixed    | small_loss    |  20 | 91.47 |     91.58 |   -0.11 | -0.47 |  0.28 | 0.631 |     0.68 |    1     |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 90.92 |     65.19 |   25.73 | 23.68 | 27.82 | 0     |     1.57 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 90.92 |     91.58 |   -0.66 | -1.82 |  0.74 | 0.383 |     1.57 |    1     |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 91.66 |     71.25 |   20.41 | 18.31 | 22.55 | 0     |     1.34 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 91.66 |     92.64 |   -0.98 | -1.64 | -0.38 | 0.005 |     1.34 |    0.264 |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 92.08 |     77.47 |   14.61 | 13.04 | 16.32 | 0     |     1.17 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 92.08 |     92.64 |   -0.56 | -1.03 | -0.11 | 0.033 |     1.17 |    1     |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 93.14 |     86.67 |    6.47 |  5.31 |  7.69 | 0     |     0.52 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 93.14 |     93.28 |   -0.14 | -0.48 |  0.19 | 0.469 |     0.52 |    1     |
| bge_small | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 88.52 |     56.25 |   32.27 | 30.69 | 33.89 | 0     |     1.27 |    0.002 |
| bge_small | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 88.52 |     89.14 |   -0.62 | -1.22 |  0.08 | 0.095 |     1.27 |    1     |
| bge_small | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 89.24 |     62.19 |   27.05 | 24.98 | 29.11 | 0     |     0.78 |    0.002 |
| bge_small | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 89.24 |     89.41 |   -0.17 | -0.77 |  0.46 | 0.636 |     0.78 |    1     |
| bge_small | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 89.38 |     69.12 |   20.26 | 18.27 | 22.2  | 0     |     0.88 |    0.002 |
| bge_small | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 89.38 |     89.75 |   -0.37 | -0.94 |  0.16 | 0.237 |     0.88 |    1     |
| bge_small | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 90.38 |     81.33 |    9.05 |  8.18 |  9.91 | 0     |     0.92 |    0.002 |
| bge_small | context      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 90.38 |     90.83 |   -0.45 | -0.83 | -0.07 | 0.041 |     0.92 |    1     |
| bge_small | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 83.44 |     56.12 |   27.32 | 24.68 | 29.97 | 0     |     1.83 |    0.002 |
| bge_small | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 83.44 |     84.64 |   -1.2  | -2.47 |  0.12 | 0.098 |     1.83 |    1     |
| bge_small | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 84.64 |     63.24 |   21.4  | 19.37 | 23.42 | 0     |     1.59 |    0.002 |
| bge_small | context      |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 84.64 |     85.76 |   -1.12 | -1.82 | -0.41 | 0.008 |     1.59 |    0.394 |
| bge_small | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 86.24 |     70.59 |   15.65 | 14.41 | 16.97 | 0     |     1.3  |    0.002 |
| bge_small | context      |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 86.24 |     87.04 |   -0.8  | -1.55 | -0.07 | 0.057 |     1.3  |    1     |
| bge_small | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 88.73 |     81.21 |    7.52 |  6.54 |  8.62 | 0     |     0.85 |    0.002 |
| bge_small | context      |     0.4 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 88.73 |     88.72 |    0.01 | -0.58 |  0.49 | 1     |     0.85 |    1     |
| bge_small | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 82.83 |     56.77 |   26.06 | 23.67 | 28.52 | 0     |     2.15 |    0.002 |
| bge_small | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 82.83 |     83.26 |   -0.43 | -1.63 |  1    | 0.577 |     2.15 |    1     |
| bge_small | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 83.85 |     62.66 |   21.19 | 19.44 | 22.97 | 0     |     1.95 |    0.002 |
| bge_small | source       |     0.4 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 83.85 |     84.92 |   -1.07 | -2.13 | -0.1  | 0.06  |     1.95 |    1     |
| bge_small | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 85.44 |     69.09 |   16.35 | 14.57 | 18.09 | 0     |     1.3  |    0.002 |
| bge_small | source       |     0.4 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 85.44 |     85.94 |   -0.5  | -1.19 |  0.16 | 0.215 |     1.3  |    1     |
| bge_small | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 87.68 |     80.94 |    6.74 |  6.11 |  7.38 | 0     |     1.09 |    0.002 |
| bge_small | source       |     0.4 |  0.25 | vms_1se | best_fixed    | coteach       |  20 | 87.68 |     88.21 |   -0.53 | -0.98 | -0.16 | 0.012 |     1.09 |    0.564 |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 88.51 |     55.92 |   32.59 | 30.7  | 34.54 | 0     |     1.1  |    0.002 |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 88.51 |     88.91 |   -0.4  | -1.33 |  0.72 | 0.516 |     1.1  |    1     |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 89.24 |     62.23 |   27.01 | 24.87 | 29.25 | 0     |     0.84 |    0.002 |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 89.24 |     89.77 |   -0.53 | -1    | -0.05 | 0.051 |     0.84 |    1     |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 89.49 |     69.06 |   20.43 | 18.69 | 22.15 | 0     |     0.98 |    0.002 |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc           |  20 | 89.49 |     90.23 |   -0.74 | -1.33 | -0.18 | 0.024 |     0.98 |    1     |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 90.43 |     81.02 |    9.41 |  8.04 | 10.94 | 0     |     0.62 |    0.002 |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc           |  20 | 90.43 |     90.54 |   -0.11 | -0.42 |  0.19 | 0.542 |     0.62 |    1     |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 91.19 |     57.52 |   33.67 | 31.61 | 35.87 | 0     |     1.09 |    0.002 |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 91.19 |     91.28 |   -0.09 | -0.69 |  0.56 | 0.814 |     1.09 |    1     |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 91.78 |     64.06 |   27.72 | 25.98 | 29.58 | 0     |     0.77 |    0.002 |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc           |  20 | 91.78 |     91.83 |   -0.05 | -0.52 |  0.45 | 0.878 |     0.77 |    1     |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 91.9  |     71.74 |   20.16 | 18.9  | 21.41 | 0     |     0.83 |    0.002 |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 91.9  |     91.98 |   -0.08 | -0.4  |  0.2  | 0.689 |     0.83 |    1     |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 92.68 |     83.49 |    9.19 |  7.98 | 10.57 | 0     |     0.52 |    0.002 |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 92.68 |     92.7  |   -0.02 | -0.29 |  0.25 | 0.945 |     0.52 |    1     |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 85.41 |     56.77 |   28.64 | 26.41 | 30.8  | 0     |     1.56 |    0.002 |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 85.41 |     85.15 |    0.26 | -0.91 |  1.48 | 0.698 |     1.56 |    1     |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 86.19 |     63.78 |   22.41 | 20.67 | 24.17 | 0     |     1.68 |    0.002 |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | best_fixed    | small_loss    |  20 | 86.19 |     86.64 |   -0.45 | -1.24 |  0.36 | 0.305 |     1.68 |    1     |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 88.21 |     72.05 |   16.16 | 15.05 | 17.21 | 0     |     0.99 |    0.002 |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 88.21 |     87.99 |    0.22 | -0.47 |  0.94 | 0.585 |     0.99 |    1     |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 91.34 |     83.7  |    7.64 |  6.79 |  8.57 | 0     |     0.66 |    0.002 |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 91.34 |     91.47 |   -0.13 | -0.35 |  0.05 | 0.344 |     0.66 |    1     |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 84.86 |     57.07 |   27.79 | 25.52 | 30.03 | 0     |     2.37 |    0.002 |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | best_fixed    | small_loss    |  20 | 84.86 |     85.09 |   -0.23 | -2    |  1.51 | 0.815 |     2.37 |    1     |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 86.1  |     63.38 |   22.72 | 20.74 | 24.74 | 0     |     2.02 |    0.002 |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | best_fixed    | source_prior  |  20 | 86.1  |     86.12 |   -0.02 | -1.21 |  1.27 | 0.989 |     2.02 |    1     |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 87.4  |     70.83 |   16.57 | 15.09 | 18.1  | 0     |     1.71 |    0.002 |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | best_fixed    | source_prior  |  20 | 87.4  |     87.93 |   -0.53 | -1.33 |  0.21 | 0.229 |     1.71 |    1     |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 90.28 |     83.73 |    6.55 |  5.64 |  7.43 | 0     |     1.41 |    0.002 |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | best_fixed    | small_loss    |  20 | 90.28 |     91.14 |   -0.86 | -1.55 | -0.18 | 0.029 |     1.41 |    1     |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 91.23 |     56.53 |   34.7  | 32.7  | 36.64 | 0     |     1.13 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc           |  20 | 91.23 |     91.89 |   -0.66 | -1.15 | -0.16 | 0.024 |     1.13 |    1     |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 91.34 |     63.94 |   27.4  | 25.41 | 29.56 | 0     |     1.13 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | source_prior  |  20 | 91.34 |     91.62 |   -0.28 | -0.69 |  0.13 | 0.23  |     1.13 |    1     |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 91.9  |     72.01 |   19.89 | 18.55 | 21.34 | 0     |     0.74 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 91.9  |     91.93 |   -0.03 | -0.35 |  0.32 | 0.916 |     0.74 |    1     |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 92.79 |     83.77 |    9.02 |  7.84 | 10.2  | 0     |     0.52 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | ptft          |  20 | 92.79 |     92.75 |    0.04 | -0.17 |  0.25 | 0.79  |     0.52 |    1     |

## Picks (vms_1se)

|                                     | pick                                                      |
|:------------------------------------|:----------------------------------------------------------|
| ('bge_base', 'context', 0.2, 0.02)  | glc@1.0:6, small_loss@1.0:4, naive@1.0:3                  |
| ('bge_base', 'context', 0.2, 0.05)  | small_loss@1.0:4, naive@1.0:3, glc@1.0:3                  |
| ('bge_base', 'context', 0.2, 0.1)   | glc@1.0:4, ctx_eb@1.0:4, verifier_corrected@1.0:3         |
| ('bge_base', 'context', 0.2, 0.25)  | small_loss@1.0:6, glc@1.0:6, coteach@1.0:3                |
| ('bge_base', 'context', 0.4, 0.02)  | glc@1.0:5, coteach@1.0:5, small_loss@1.0:5                |
| ('bge_base', 'context', 0.4, 0.05)  | small_loss@1.0:9, coteach@1.0:5, glc@1.0:3                |
| ('bge_base', 'context', 0.4, 0.1)   | coteach@1.0:8, glc@1.0:5, ctx_eb@1.0:4                    |
| ('bge_base', 'context', 0.4, 0.25)  | coteach@1.0:6, small_loss@1.0:5, glc@1.0:4                |
| ('bge_base', 'source', 0.4, 0.02)   | coteach@1.0:6, small_loss@1.0:5, naive@0.5:2              |
| ('bge_base', 'source', 0.4, 0.05)   | small_loss@1.0:7, coteach@1.0:5, glc@1.0:3                |
| ('bge_base', 'source', 0.4, 0.1)    | small_loss@1.0:5, coteach@1.0:4, glc@1.0:4                |
| ('bge_base', 'source', 0.4, 0.25)   | small_loss@1.0:7, coteach@1.0:5, glc@1.0:4                |
| ('bge_base', 'uniform', 0.2, 0.02)  | naive@1.0:5, small_loss@1.0:3, coteach@1.0:2              |
| ('bge_base', 'uniform', 0.2, 0.05)  | glc@1.0:5, verifier_corrected@1.0:3, small_loss@1.0:3     |
| ('bge_base', 'uniform', 0.2, 0.1)   | small_loss@1.0:5, verifier_corrected@1.0:4, ptft@1.0:4    |
| ('bge_base', 'uniform', 0.2, 0.25)  | small_loss@1.0:5, coteach@1.0:4, glc@1.0:4                |
| ('bge_small', 'context', 0.2, 0.02) | glc@1.0:7, naive@1.0:4, source_prior@1.0:3                |
| ('bge_small', 'context', 0.2, 0.05) | glc@1.0:5, coteach@1.0:4, naive@1.0:4                     |
| ('bge_small', 'context', 0.2, 0.1)  | small_loss@1.0:5, coteach@1.0:5, verifier_corrected@1.0:2 |
| ('bge_small', 'context', 0.2, 0.25) | glc@1.0:4, coteach@1.0:3, ctx_eb@1.0:3                    |
| ('bge_small', 'context', 0.4, 0.02) | glc@1.0:5, coteach@1.0:3, naive@0.25:3                    |
| ('bge_small', 'context', 0.4, 0.05) | small_loss@1.0:8, glc@1.0:4, coteach@1.0:3                |
| ('bge_small', 'context', 0.4, 0.1)  | glc@1.0:6, coteach@1.0:5, small_loss@1.0:4                |
| ('bge_small', 'context', 0.4, 0.25) | coteach@1.0:6, ctx_eb@1.0:4, glc@1.0:4                    |
| ('bge_small', 'source', 0.4, 0.02)  | glc@1.0:4, coteach@1.0:4, small_loss@1.0:3                |
| ('bge_small', 'source', 0.4, 0.05)  | small_loss@1.0:7, coteach@1.0:5, glc@1.0:4                |
| ('bge_small', 'source', 0.4, 0.1)   | glc@1.0:8, coteach@1.0:4, small_loss@1.0:3                |
| ('bge_small', 'source', 0.4, 0.25)  | small_loss@1.0:6, ptft@1.0:4, source_prior@1.0:4          |
| ('bge_small', 'uniform', 0.2, 0.02) | glc@1.0:7, naive@1.0:5, small_loss@1.0:3                  |
| ('bge_small', 'uniform', 0.2, 0.05) | glc@1.0:6, verifier_corrected@1.0:5, small_loss@1.0:3     |
| ('bge_small', 'uniform', 0.2, 0.1)  | coteach@1.0:5, glc@1.0:4, naive@1.0:4                     |
| ('bge_small', 'uniform', 0.2, 0.25) | glc@1.0:8, coteach@1.0:5, verifier_corrected@1.0:3        |
| ('tfidf', 'context', 0.2, 0.02)     | source_prior@1.0:5, small_loss@1.0:3, ctx_eb@1.0:2        |
| ('tfidf', 'context', 0.2, 0.05)     | source_prior@1.0:6, glc@1.0:3, small_loss@1.0:3           |
| ('tfidf', 'context', 0.2, 0.1)      | source_prior@1.0:6, ctx_eb@1.0:3, naive@1.0:2             |
| ('tfidf', 'context', 0.2, 0.25)     | glc@1.0:7, ctx_eb@1.0:4, coteach@1.0:3                    |
| ('tfidf', 'context', 0.4, 0.02)     | small_loss@1.0:5, glc@1.0:4, naive@0.25:3                 |
| ('tfidf', 'context', 0.4, 0.05)     | glc@1.0:6, small_loss@1.0:5, coteach@1.0:3                |
| ('tfidf', 'context', 0.4, 0.1)      | glc@1.0:7, ctx_eb@1.0:5, small_loss@1.0:3                 |
| ('tfidf', 'context', 0.4, 0.25)     | ctx_eb@1.0:12, ctx_eb@0.5:2, ptft@1.0:2                   |
| ('tfidf', 'source', 0.4, 0.02)      | source_prior@1.0:4, glc@1.0:4, small_loss@1.0:4           |
| ('tfidf', 'source', 0.4, 0.05)      | glc@1.0:4, small_loss@1.0:4, source_prior@1.0:3           |
| ('tfidf', 'source', 0.4, 0.1)       | source_prior@1.0:5, ctx_eb@1.0:4, small_loss@1.0:2        |
| ('tfidf', 'source', 0.4, 0.25)      | glc@1.0:5, ptft@1.0:4, coteach@1.0:3                      |
| ('tfidf', 'uniform', 0.2, 0.02)     | naive@1.0:4, source_prior@1.0:3, naive@0.5:3              |
| ('tfidf', 'uniform', 0.2, 0.05)     | naive@1.0:4, source_prior@1.0:4, glc@1.0:3                |
| ('tfidf', 'uniform', 0.2, 0.1)      | glc@1.0:4, verifier_corrected@1.0:3, naive@0.5:3          |
| ('tfidf', 'uniform', 0.2, 0.25)     | glc@1.0:5, source_prior@1.0:4, ptft@1.0:3                 |