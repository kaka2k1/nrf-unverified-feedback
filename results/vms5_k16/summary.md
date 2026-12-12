# VMS summary — results/vms5_k16

cells: 48, seeds/cell: 20

- **vms_1se vs best_fixed**: mean Δ -0.33 pts; higher mean in 8/48, lower in 40; Holm wins 0, Holm losses 0; min Δ -1.67
- **vms_1se vs verified_only**: mean Δ +18.52 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.19
- **vms_lite vs best_fixed**: mean Δ -0.50 pts; higher mean in 6/48, lower in 42; Holm wins 0, Holm losses 1; min Δ -2.74
- **vms_lite vs verified_only**: mean Δ +18.35 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.03
- **vms_max vs best_fixed**: mean Δ -0.33 pts; higher mean in 8/48, lower in 40; Holm wins 0, Holm losses 0; min Δ -1.67
- **vms_max vs verified_only**: mean Δ +18.52 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.19
- **vms_stack vs best_fixed**: mean Δ +0.13 pts; higher mean in 26/48, lower in 21; Holm wins 2, Holm losses 0; min Δ -0.81
- **vms_stack vs verified_only**: mean Δ +18.98 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.17
- **vms_stack_cal vs best_fixed**: mean Δ +0.53 pts; higher mean in 45/48, lower in 3; Holm wins 3, Holm losses 0; min Δ -0.34
- **vms_stack_cal vs verified_only**: mean Δ +19.38 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.79

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 19.71 | 34.77 |
| naive | 4.52 | 10.70 |
| verifier_corrected | 3.23 | 5.68 |
| source_prior | 2.49 | 7.59 |
| ctx_eb | 2.16 | 7.32 |
| ca_eb | 5.93 | 14.24 |
| small_loss | 1.39 | 2.55 |
| coteach | 1.99 | 4.74 |
| glc | 1.01 | 2.61 |
| ptft | 2.19 | 4.58 |
| vms_1se | 1.19 | 2.71 |
| vms_max | 1.19 | 2.71 |
| vms_lite | 1.36 | 3.78 |
| vms_stack | 0.73 | 1.37 |
| vms_stack_cal | 0.33 | 1.01 |

## Per cell (vms_1se)

| learner   | noise_type   |   noise |   rho | rule    | ref           | ref_method         |   n |   acc |   ref_acc |   delta |    lo |    hi |     p |   regret |   p_holm |
|:----------|:-------------|--------:|------:|:--------|:--------------|:-------------------|----:|------:|----------:|--------:|------:|------:|------:|---------:|---------:|
| bge_base  | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only      |  20 | 90.98 |     65.94 |   25.04 | 23.71 | 26.4  | 0     |     1.44 |    0.002 |
| bge_base  | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc                |  20 | 90.98 |     91.58 |   -0.6  | -1.34 |  0.06 | 0.126 |     1.44 |    1     |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only      |  20 | 91.72 |     71.38 |   20.34 | 18.8  | 21.95 | 0     |     0.67 |    0.002 |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc                |  20 | 91.72 |     91.95 |   -0.23 | -0.63 |  0.13 | 0.293 |     0.67 |    1     |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only      |  20 | 91.54 |     77.75 |   13.79 | 12.45 | 15.17 | 0     |     1.3  |    0.002 |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc                |  20 | 91.54 |     92.2  |   -0.66 | -1.02 | -0.3  | 0.003 |     1.3  |    0.141 |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only      |  20 | 92.74 |     86.29 |    6.45 |  5.7  |  7.18 | 0     |     0.68 |    0.002 |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | best_fixed    | glc                |  20 | 92.74 |     92.85 |   -0.11 | -0.28 |  0.1  | 0.359 |     0.68 |    1     |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only      |  20 | 87.8  |     66.14 |   21.66 | 19.67 | 23.66 | 0     |     1.6  |    0.002 |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc                |  20 | 87.8  |     88.36 |   -0.56 | -1.47 |  0.32 | 0.253 |     1.6  |    1     |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only      |  20 | 88.71 |     71.91 |   16.8  | 15.34 | 18.38 | 0     |     1.13 |    0.002 |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | best_fixed    | glc                |  20 | 88.71 |     89.17 |   -0.46 | -1.08 |  0.17 | 0.189 |     1.13 |    1     |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only      |  20 | 89.6  |     76.76 |   12.84 | 11.31 | 14.34 | 0     |     1.05 |    0.002 |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | best_fixed    | glc                |  20 | 89.6  |     89.86 |   -0.26 | -0.81 |  0.24 | 0.376 |     1.05 |    1     |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only      |  20 | 90.92 |     85.63 |    5.29 |  4.61 |  6.06 | 0     |     1.26 |    0.002 |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb             |  20 | 90.92 |     91.34 |   -0.42 | -0.85 | -0.02 | 0.077 |     1.26 |    1     |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only      |  20 | 88    |     66.59 |   21.41 | 19.61 | 23.15 | 0     |     1.13 |    0.002 |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc                |  20 | 88    |     87.69 |    0.31 | -0.75 |  1.55 | 0.672 |     1.13 |    1     |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only      |  20 | 88.62 |     71.79 |   16.83 | 15.07 | 18.62 | 0     |     1.21 |    0.002 |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | best_fixed    | coteach            |  20 | 88.62 |     88.79 |   -0.17 | -0.86 |  0.56 | 0.674 |     1.21 |    1     |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only      |  20 | 89.39 |     77.29 |   12.1  | 10.58 | 13.65 | 0     |     1.03 |    0.002 |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | best_fixed    | small_loss         |  20 | 89.39 |     89.33 |    0.06 | -0.36 |  0.46 | 0.824 |     1.03 |    1     |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only      |  20 | 91.17 |     85.98 |    5.19 |  4.53 |  5.9  | 0     |     0.61 |    0.002 |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | best_fixed    | glc                |  20 | 91.17 |     91.46 |   -0.29 | -0.66 |  0.01 | 0.146 |     0.61 |    1     |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only      |  20 | 91.09 |     64.98 |   26.11 | 24.3  | 27.83 | 0     |     1.56 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc                |  20 | 91.09 |     91.58 |   -0.49 | -1.28 |  0.31 | 0.269 |     1.56 |    1     |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only      |  20 | 91.56 |     70.41 |   21.15 | 19.71 | 22.56 | 0     |     1.49 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc                |  20 | 91.56 |     92.19 |   -0.63 | -1.15 | -0.13 | 0.035 |     1.49 |    1     |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only      |  20 | 91.87 |     76.9  |   14.97 | 13.52 | 16.49 | 0     |     1.14 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc                |  20 | 91.87 |     92.51 |   -0.64 | -1.17 | -0.15 | 0.028 |     1.14 |    1     |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only      |  20 | 92.6  |     85.93 |    6.67 |  5.63 |  7.73 | 0     |     0.88 |    0.002 |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc                |  20 | 92.6  |     93.12 |   -0.52 | -0.82 | -0.22 | 0.004 |     0.88 |    0.204 |
| bge_small | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only      |  20 | 88.24 |     57    |   31.24 | 30    | 32.58 | 0     |     1.44 |    0.002 |
| bge_small | context      |     0.2 |  0.02 | vms_1se | best_fixed    | glc                |  20 | 88.24 |     89.14 |   -0.9  | -1.7  | -0.24 | 0.021 |     1.44 |    0.937 |
| bge_small | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only      |  20 | 88.56 |     62.64 |   25.92 | 24.36 | 27.64 | 0     |     1.16 |    0.002 |
| bge_small | context      |     0.2 |  0.05 | vms_1se | best_fixed    | glc                |  20 | 88.56 |     89.21 |   -0.65 | -1.39 | -0.05 | 0.065 |     1.16 |    1     |
| bge_small | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only      |  20 | 89.49 |     70.12 |   19.37 | 17.91 | 20.79 | 0     |     0.76 |    0.002 |
| bge_small | context      |     0.2 |  0.1  | vms_1se | best_fixed    | glc                |  20 | 89.49 |     89.46 |    0.03 | -0.54 |  0.62 | 0.948 |     0.76 |    1     |
| bge_small | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only      |  20 | 90.09 |     81.2  |    8.89 |  7.89 | 10    | 0     |     0.88 |    0.002 |
| bge_small | context      |     0.2 |  0.25 | vms_1se | best_fixed    | glc                |  20 | 90.09 |     90.57 |   -0.48 | -0.93 | -0.07 | 0.053 |     0.88 |    1     |
| bge_small | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only      |  20 | 83.53 |     57.49 |   26.04 | 24.52 | 27.57 | 0     |     2.03 |    0.002 |
| bge_small | context      |     0.4 |  0.02 | vms_1se | best_fixed    | glc                |  20 | 83.53 |     84.9  |   -1.37 | -2.29 | -0.51 | 0.01  |     2.03 |    0.462 |
| bge_small | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only      |  20 | 84.74 |     63.37 |   21.37 | 20.08 | 22.7  | 0     |     1.38 |    0.002 |
| bge_small | context      |     0.4 |  0.05 | vms_1se | best_fixed    | glc                |  20 | 84.74 |     85.32 |   -0.58 | -1.04 | -0.16 | 0.025 |     1.38 |    1     |
| bge_small | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only      |  20 | 86.31 |     69.35 |   16.96 | 15.47 | 18.4  | 0     |     0.86 |    0.002 |
| bge_small | context      |     0.4 |  0.1  | vms_1se | best_fixed    | glc                |  20 | 86.31 |     86.38 |   -0.07 | -0.5  |  0.39 | 0.809 |     0.86 |    1     |
| bge_small | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only      |  20 | 88.36 |     80.41 |    7.95 |  7.26 |  8.74 | 0     |     0.85 |    0.002 |
| bge_small | context      |     0.4 |  0.25 | vms_1se | best_fixed    | glc                |  20 | 88.36 |     88.48 |   -0.12 | -0.47 |  0.21 | 0.539 |     0.85 |    1     |
| bge_small | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only      |  20 | 82.39 |     58.27 |   24.12 | 22.75 | 25.57 | 0     |     2.71 |    0.002 |
| bge_small | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc                |  20 | 82.39 |     84.06 |   -1.67 | -2.92 | -0.5  | 0.013 |     2.71 |    0.571 |
| bge_small | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only      |  20 | 83.46 |     63.91 |   19.55 | 17.83 | 21.19 | 0     |     2.26 |    0.002 |
| bge_small | source       |     0.4 |  0.05 | vms_1se | best_fixed    | glc                |  20 | 83.46 |     84.78 |   -1.32 | -2.35 | -0.3  | 0.022 |     2.26 |    0.967 |
| bge_small | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only      |  20 | 86.02 |     70.56 |   15.46 | 14.01 | 16.93 | 0     |     0.42 |    0.002 |
| bge_small | source       |     0.4 |  0.1  | vms_1se | best_fixed    | coteach            |  20 | 86.02 |     85.65 |    0.37 | -0.14 |  0.88 | 0.198 |     0.42 |    1     |
| bge_small | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only      |  20 | 88.29 |     80.6  |    7.69 |  6.81 |  8.51 | 0     |     0.55 |    0.002 |
| bge_small | source       |     0.4 |  0.25 | vms_1se | best_fixed    | glc                |  20 | 88.29 |     88.06 |    0.23 | -0.24 |  0.68 | 0.375 |     0.55 |    1     |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only      |  20 | 88.41 |     56.7  |   31.71 | 30.1  | 33.42 | 0     |     1.09 |    0.002 |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | glc                |  20 | 88.41 |     88.58 |   -0.17 | -0.93 |  0.6  | 0.695 |     1.09 |    1     |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only      |  20 | 88.95 |     62.1  |   26.85 | 25.29 | 28.52 | 0     |     1.06 |    0.002 |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | glc                |  20 | 88.95 |     89.3  |   -0.35 | -0.94 |  0.2  | 0.276 |     1.06 |    1     |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only      |  20 | 89.41 |     69.03 |   20.38 | 18.64 | 22.12 | 0     |     0.91 |    0.002 |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | glc                |  20 | 89.41 |     89.46 |   -0.05 | -0.57 |  0.45 | 0.888 |     0.91 |    1     |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only      |  20 | 90.18 |     80.68 |    9.5  |  8.38 | 10.65 | 0     |     0.6  |    0.002 |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | glc                |  20 | 90.18 |     90.38 |   -0.2  | -0.6  |  0.19 | 0.376 |     0.6  |    1     |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only      |  20 | 90.31 |     57.24 |   33.07 | 31.69 | 34.42 | 0     |     1.21 |    0.002 |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | best_fixed    | verifier_corrected |  20 | 90.31 |     90.16 |    0.15 | -0.23 |  0.5  | 0.473 |     1.21 |    1     |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only      |  20 | 90.48 |     62.5  |   27.98 | 26.73 | 29.23 | 0     |     1.14 |    0.002 |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | best_fixed    | ctx_eb             |  20 | 90.48 |     90.74 |   -0.26 | -0.99 |  0.44 | 0.513 |     1.14 |    1     |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only      |  20 | 90.93 |     70.81 |   20.12 | 18.99 | 21.24 | 0     |     1.3  |    0.002 |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | best_fixed    | ctx_eb             |  20 | 90.93 |     91.25 |   -0.32 | -0.84 |  0.22 | 0.271 |     1.3  |    1     |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only      |  20 | 92.47 |     83.85 |    8.62 |  7.92 |  9.3  | 0     |     0.65 |    0.002 |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | best_fixed    | ctx_eb             |  20 | 92.47 |     92.49 |   -0.02 | -0.19 |  0.16 | 0.915 |     0.65 |    1     |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only      |  20 | 84.83 |     56.8  |   28.03 | 26.36 | 29.67 | 0     |     1.83 |    0.002 |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | best_fixed    | small_loss         |  20 | 84.83 |     85.15 |   -0.32 | -1.45 |  0.78 | 0.612 |     1.83 |    1     |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only      |  20 | 85.84 |     63.52 |   22.32 | 21.04 | 23.64 | 0     |     1.77 |    0.002 |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | best_fixed    | small_loss         |  20 | 85.84 |     85.79 |    0.05 | -1.07 |  1.36 | 0.955 |     1.77 |    1     |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only      |  20 | 87.85 |     70.63 |   17.22 | 15.75 | 18.6  | 0     |     1.19 |    0.002 |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | best_fixed    | ctx_eb             |  20 | 87.85 |     87.97 |   -0.12 | -0.64 |  0.39 | 0.69  |     1.19 |    1     |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only      |  20 | 90.58 |     82.77 |    7.81 |  6.78 |  8.81 | 0     |     0.97 |    0.002 |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb             |  20 | 90.58 |     90.97 |   -0.39 | -1.42 |  0.32 | 0.558 |     0.97 |    1     |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only      |  20 | 83.65 |     57.24 |   26.41 | 24.23 | 28.54 | 0     |     2.48 |    0.002 |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | best_fixed    | glc                |  20 | 83.65 |     84.11 |   -0.46 | -1.76 |  0.94 | 0.529 |     2.48 |    1     |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only      |  20 | 85.61 |     63.54 |   22.07 | 20.23 | 23.82 | 0     |     1.47 |    0.002 |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | best_fixed    | small_loss         |  20 | 85.61 |     85.78 |   -0.17 | -1.07 |  0.72 | 0.735 |     1.47 |    1     |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only      |  20 | 87.25 |     70.5  |   16.75 | 15.44 | 18.09 | 0     |     1.08 |    0.002 |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | best_fixed    | glc                |  20 | 87.25 |     87.08 |    0.17 | -0.72 |  0.91 | 0.745 |     1.08 |    1     |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only      |  20 | 89.68 |     83.59 |    6.09 |  5.35 |  6.88 | 0     |     1.29 |    0.002 |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | best_fixed    | small_loss         |  20 | 89.68 |     90.03 |   -0.35 | -0.77 |  0.05 | 0.125 |     1.29 |    1     |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only      |  20 | 90.46 |     56.8  |   33.66 | 31.82 | 35.63 | 0     |     1.11 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | source_prior       |  20 | 90.46 |     90.77 |   -0.31 | -1.02 |  0.3  | 0.409 |     1.11 |    1     |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only      |  20 | 90.9  |     62.08 |   28.82 | 27.23 | 30.68 | 0     |     1.16 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | source_prior       |  20 | 90.9  |     91.06 |   -0.16 | -0.64 |  0.36 | 0.577 |     1.16 |    1     |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only      |  20 | 91.1  |     69.75 |   21.35 | 19.79 | 23    | 0     |     0.92 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | ctx_eb             |  20 | 91.1  |     91.41 |   -0.31 | -0.63 |  0    | 0.096 |     0.92 |    1     |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only      |  20 | 92.19 |     83.26 |    8.93 |  7.91 | 10    | 0     |     0.53 |    0.002 |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | ptft               |  20 | 92.19 |     92.3  |   -0.11 | -0.51 |  0.27 | 0.634 |     0.53 |    1     |

## Picks (vms_1se)

|                                     | pick                                                  |
|:------------------------------------|:------------------------------------------------------|
| ('bge_base', 'context', 0.2, 0.02)  | naive@1.0:3, coteach@1.0:3, small_loss@1.0:3          |
| ('bge_base', 'context', 0.2, 0.05)  | small_loss@1.0:7, source_prior@1.0:3, naive@1.0:2     |
| ('bge_base', 'context', 0.2, 0.1)   | glc@1.0:6, ctx_eb@0.5:3, small_loss@1.0:2             |
| ('bge_base', 'context', 0.2, 0.25)  | glc@1.0:8, ctx_eb@1.0:3, small_loss@1.0:3             |
| ('bge_base', 'context', 0.4, 0.02)  | small_loss@1.0:6, coteach@1.0:6, glc@1.0:2            |
| ('bge_base', 'context', 0.4, 0.05)  | small_loss@1.0:7, coteach@1.0:4, ctx_eb@1.0:3         |
| ('bge_base', 'context', 0.4, 0.1)   | coteach@1.0:9, small_loss@1.0:5, glc@1.0:3            |
| ('bge_base', 'context', 0.4, 0.25)  | glc@1.0:5, small_loss@1.0:4, ptft@1.0:4               |
| ('bge_base', 'source', 0.4, 0.02)   | glc@1.0:6, small_loss@1.0:4, source_prior@1.0:4       |
| ('bge_base', 'source', 0.4, 0.05)   | glc@1.0:7, small_loss@1.0:4, coteach@1.0:4            |
| ('bge_base', 'source', 0.4, 0.1)    | coteach@1.0:8, glc@1.0:7, source_prior@1.0:3          |
| ('bge_base', 'source', 0.4, 0.25)   | glc@1.0:8, small_loss@1.0:6, coteach@1.0:3            |
| ('bge_base', 'uniform', 0.2, 0.02)  | small_loss@1.0:4, glc@1.0:4, naive@0.25:3             |
| ('bge_base', 'uniform', 0.2, 0.05)  | coteach@1.0:4, glc@1.0:4, source_prior@1.0:2          |
| ('bge_base', 'uniform', 0.2, 0.1)   | glc@1.0:6, coteach@1.0:3, source_prior@1.0:3          |
| ('bge_base', 'uniform', 0.2, 0.25)  | coteach@1.0:6, glc@1.0:5, small_loss@1.0:4            |
| ('bge_small', 'context', 0.2, 0.02) | small_loss@1.0:6, naive@1.0:3, glc@1.0:3              |
| ('bge_small', 'context', 0.2, 0.05) | glc@1.0:4, small_loss@1.0:4, verifier_corrected@1.0:3 |
| ('bge_small', 'context', 0.2, 0.1)  | small_loss@1.0:4, coteach@1.0:4, glc@1.0:4            |
| ('bge_small', 'context', 0.2, 0.25) | glc@1.0:6, small_loss@1.0:5, verifier_corrected@1.0:3 |
| ('bge_small', 'context', 0.4, 0.02) | small_loss@1.0:6, coteach@1.0:5, source_prior@1.0:3   |
| ('bge_small', 'context', 0.4, 0.05) | glc@1.0:9, small_loss@1.0:5, coteach@1.0:3            |
| ('bge_small', 'context', 0.4, 0.1)  | glc@1.0:7, small_loss@1.0:5, ctx_eb@1.0:4             |
| ('bge_small', 'context', 0.4, 0.25) | ctx_eb@1.0:6, glc@1.0:5, coteach@1.0:4                |
| ('bge_small', 'source', 0.4, 0.02)  | glc@1.0:5, small_loss@1.0:4, coteach@1.0:3            |
| ('bge_small', 'source', 0.4, 0.05)  | coteach@1.0:8, source_prior@1.0:4, small_loss@1.0:3   |
| ('bge_small', 'source', 0.4, 0.1)   | glc@1.0:9, source_prior@1.0:4, coteach@1.0:4          |
| ('bge_small', 'source', 0.4, 0.25)  | glc@1.0:6, ptft@1.0:6, small_loss@1.0:5               |
| ('bge_small', 'uniform', 0.2, 0.02) | naive@1.0:6, source_prior@1.0:5, coteach@1.0:3        |
| ('bge_small', 'uniform', 0.2, 0.05) | glc@1.0:5, small_loss@1.0:4, coteach@1.0:4            |
| ('bge_small', 'uniform', 0.2, 0.1)  | glc@1.0:8, coteach@1.0:5, small_loss@1.0:2            |
| ('bge_small', 'uniform', 0.2, 0.25) | small_loss@1.0:9, glc@1.0:4, coteach@1.0:2            |
| ('tfidf', 'context', 0.2, 0.02)     | naive@0.25:4, naive@0.5:3, source_prior@1.0:3         |
| ('tfidf', 'context', 0.2, 0.05)     | ctx_eb@1.0:3, naive@0.5:3, small_loss@1.0:3           |
| ('tfidf', 'context', 0.2, 0.1)      | ptft@1.0:5, small_loss@1.0:3, source_prior@1.0:2      |
| ('tfidf', 'context', 0.2, 0.25)     | ctx_eb@1.0:7, source_prior@1.0:3, small_loss@1.0:3    |
| ('tfidf', 'context', 0.4, 0.02)     | naive@0.5:5, small_loss@1.0:4, source_prior@1.0:3     |
| ('tfidf', 'context', 0.4, 0.05)     | small_loss@1.0:5, naive@0.5:5, ctx_eb@1.0:3           |
| ('tfidf', 'context', 0.4, 0.1)      | small_loss@1.0:8, ctx_eb@1.0:5, coteach@1.0:3         |
| ('tfidf', 'context', 0.4, 0.25)     | ctx_eb@1.0:7, small_loss@1.0:3, glc@1.0:3             |
| ('tfidf', 'source', 0.4, 0.02)      | source_prior@1.0:4, naive@0.5:4, naive@0.25:3         |
| ('tfidf', 'source', 0.4, 0.05)      | source_prior@1.0:6, glc@1.0:4, ctx_eb@1.0:3           |
| ('tfidf', 'source', 0.4, 0.1)       | source_prior@1.0:7, glc@1.0:4, coteach@1.0:2          |
| ('tfidf', 'source', 0.4, 0.25)      | glc@1.0:4, source_prior@1.0:4, small_loss@1.0:3       |
| ('tfidf', 'uniform', 0.2, 0.02)     | source_prior@1.0:4, naive@1.0:4, naive@0.5:3          |
| ('tfidf', 'uniform', 0.2, 0.05)     | small_loss@1.0:4, source_prior@1.0:4, glc@1.0:3       |
| ('tfidf', 'uniform', 0.2, 0.1)      | source_prior@1.0:5, small_loss@1.0:4, glc@1.0:4       |
| ('tfidf', 'uniform', 0.2, 0.25)     | small_loss@1.0:7, coteach@1.0:5, source_prior@1.0:4   |