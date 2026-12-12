# VMS summary — results/vms_k4

cells: 48, seeds/cell: 20

- **vms_1se vs best_fixed**: mean Δ -0.01 pts; higher mean in 20/48, lower in 28; Holm wins 0, Holm losses 0; min Δ -0.83
- **vms_1se vs verified_only**: mean Δ +6.10 pts; higher mean in 48/48, lower in 0; Holm wins 47, Holm losses 0; min Δ +0.55
- **vms_max vs best_fixed**: mean Δ +0.08 pts; higher mean in 25/48, lower in 23; Holm wins 1, Holm losses 0; min Δ -0.83
- **vms_max vs verified_only**: mean Δ +6.19 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +0.87

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 7.38 | 19.45 |
| naive | 6.82 | 14.89 |
| source_prior | 2.02 | 5.14 |
| ctx_eb | 1.71 | 4.38 |
| ca_eb | 2.77 | 7.99 |
| vms_1se | 1.27 | 2.58 |
| vms_max | 1.18 | 2.27 |

## Per cell (vms_1se)

| learner   | noise_type   |   noise |   rho | rule    | ref           | ref_method    |   n |   acc |   ref_acc |   delta |    lo |    hi |     p |   regret |   p_holm |
|:----------|:-------------|--------:|------:|:--------|:--------------|:--------------|----:|------:|----------:|--------:|------:|------:|------:|---------:|---------:|
| bge_base  | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 87.03 |     80    |    7.03 |  5.73 |  8.3  | 0     |     1.21 |    0     |
| bge_base  | context      |     0.2 |  0.02 | vms_1se | best_fixed    | ctx_eb        |  20 | 87.03 |     86.5  |    0.53 | -0.2  |  1.36 | 0.235 |     1.21 |    1     |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 86.86 |     82.15 |    4.71 |  3.71 |  5.73 | 0     |     1.66 |    0     |
| bge_base  | context      |     0.2 |  0.05 | vms_1se | best_fixed    | source_prior  |  20 | 86.86 |     87.02 |   -0.16 | -0.98 |  0.57 | 0.729 |     1.66 |    1     |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 87.39 |     84.09 |    3.3  |  2.46 |  4.14 | 0     |     1.66 |    0     |
| bge_base  | context      |     0.2 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 87.39 |     87.75 |   -0.36 | -1.33 |  0.53 | 0.495 |     1.66 |    1     |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 89.05 |     86.9  |    2.15 |  1.34 |  3.04 | 0     |     0.96 |    0.001 |
| bge_base  | context      |     0.2 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 89.05 |     88.75 |    0.3  | -0.24 |  0.86 | 0.325 |     0.96 |    1     |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 82.36 |     80.07 |    2.29 |  1.37 |  3.21 | 0     |     1.69 |    0.001 |
| bge_base  | context      |     0.4 |  0.02 | vms_1se | best_fixed    | ca_eb         |  20 | 82.36 |     82.29 |    0.07 | -0.76 |  0.94 | 0.896 |     1.69 |    1     |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 84.21 |     81.19 |    3.02 |  2.11 |  3.92 | 0     |     1.11 |    0.001 |
| bge_base  | context      |     0.4 |  0.05 | vms_1se | best_fixed    | ca_eb         |  20 | 84.21 |     84.33 |   -0.12 | -0.83 |  0.68 | 0.793 |     1.11 |    1     |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 85.26 |     83.15 |    2.11 |  1.33 |  2.87 | 0     |     1.67 |    0.001 |
| bge_base  | context      |     0.4 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 85.26 |     85.51 |   -0.25 | -1.35 |  0.71 | 0.668 |     1.67 |    1     |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 87.5  |     86.74 |    0.76 |  0.28 |  1.26 | 0.009 |     1.37 |    0.019 |
| bge_base  | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 87.5  |     88.18 |   -0.68 | -1.51 |  0.05 | 0.12  |     1.37 |    1     |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 83.93 |     79.54 |    4.39 |  3.44 |  5.35 | 0     |     1.63 |    0     |
| bge_base  | source       |     0.4 |  0.02 | vms_1se | best_fixed    | ca_eb         |  20 | 83.93 |     83.78 |    0.15 | -0.78 |  1.13 | 0.784 |     1.63 |    1     |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 85.25 |     81.99 |    3.26 |  2.34 |  4.16 | 0     |     1.05 |    0     |
| bge_base  | source       |     0.4 |  0.05 | vms_1se | best_fixed    | ca_eb         |  20 | 85.25 |     84.88 |    0.37 | -0.34 |  1.17 | 0.388 |     1.05 |    1     |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 86.3  |     84.03 |    2.27 |  1.71 |  2.75 | 0     |     1.05 |    0     |
| bge_base  | source       |     0.4 |  0.1  | vms_1se | best_fixed    | ca_eb         |  20 | 86.3  |     85.74 |    0.56 | -0.16 |  1.32 | 0.179 |     1.05 |    1     |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 88.24 |     87.2  |    1.04 |  0.6  |  1.5  | 0     |     0.91 |    0.001 |
| bge_base  | source       |     0.4 |  0.25 | vms_1se | best_fixed    | source_prior  |  20 | 88.24 |     88.25 |   -0.01 | -0.5  |  0.43 | 1     |     0.91 |    1     |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 87.65 |     80.36 |    7.29 |  6.14 |  8.39 | 0     |     1.28 |    0     |
| bge_base  | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | source_prior  |  20 | 87.65 |     87.4  |    0.25 | -0.39 |  0.92 | 0.488 |     1.28 |    1     |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 87.61 |     82.18 |    5.43 |  4.47 |  6.39 | 0     |     1.68 |    0     |
| bge_base  | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | ca_eb         |  20 | 87.61 |     88.24 |   -0.63 | -1.39 |  0.14 | 0.132 |     1.68 |    1     |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 88.34 |     84.69 |    3.65 |  2.93 |  4.37 | 0     |     1.03 |    0     |
| bge_base  | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | ca_eb         |  20 | 88.34 |     88.22 |    0.12 | -0.56 |  0.86 | 0.772 |     1.03 |    1     |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 88.91 |     87.46 |    1.45 |  0.88 |  2.09 | 0     |     1.11 |    0     |
| bge_base  | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 88.91 |     89.2  |   -0.29 | -0.88 |  0.29 | 0.376 |     1.11 |    1     |
| bge_small | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 85.81 |     76.72 |    9.09 |  7.8  | 10.28 | 0     |     0.94 |    0     |
| bge_small | context      |     0.2 |  0.02 | vms_1se | best_fixed    | source_prior  |  20 | 85.81 |     85.15 |    0.66 |  0.09 |  1.29 | 0.055 |     0.94 |    1     |
| bge_small | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 85.86 |     79.22 |    6.64 |  5.51 |  7.73 | 0     |     1.34 |    0     |
| bge_small | context      |     0.2 |  0.05 | vms_1se | best_fixed    | ctx_eb        |  20 | 85.86 |     85.79 |    0.07 | -0.67 |  0.82 | 0.88  |     1.34 |    1     |
| bge_small | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 85.73 |     81.87 |    3.86 |  2.6  |  5.16 | 0     |     1.71 |    0     |
| bge_small | context      |     0.2 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 85.73 |     86.16 |   -0.43 | -1.03 |  0.13 | 0.189 |     1.71 |    1     |
| bge_small | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 87.58 |     85.24 |    2.34 |  1.31 |  3.35 | 0     |     0.81 |    0.001 |
| bge_small | context      |     0.2 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 87.58 |     87.12 |    0.46 | -0.14 |  1.16 | 0.203 |     0.81 |    1     |
| bge_small | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 79.29 |     76.57 |    2.72 |  1.81 |  3.66 | 0     |     2.58 |    0     |
| bge_small | context      |     0.4 |  0.02 | vms_1se | best_fixed    | ca_eb         |  20 | 79.29 |     79.6  |   -0.31 | -1.32 |  0.64 | 0.56  |     2.58 |    1     |
| bge_small | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 82.08 |     78.1  |    3.98 |  3.01 |  4.93 | 0     |     1.09 |    0     |
| bge_small | context      |     0.4 |  0.05 | vms_1se | best_fixed    | ca_eb         |  20 | 82.08 |     81.75 |    0.33 | -0.61 |  1.37 | 0.555 |     1.09 |    1     |
| bge_small | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 83.58 |     81.09 |    2.49 |  1.58 |  3.44 | 0     |     1.81 |    0     |
| bge_small | context      |     0.4 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 83.58 |     84.07 |   -0.49 | -1.5  |  0.48 | 0.362 |     1.81 |    1     |
| bge_small | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 86.37 |     84.66 |    1.71 |  1.08 |  2.39 | 0     |     1.2  |    0.001 |
| bge_small | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 86.37 |     86.93 |   -0.56 | -1.12 | -0.04 | 0.069 |     1.2  |    1     |
| bge_small | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 82.09 |     75.96 |    6.13 |  5.08 |  7.18 | 0     |     1.37 |    0     |
| bge_small | source       |     0.4 |  0.02 | vms_1se | best_fixed    | source_prior  |  20 | 82.09 |     81.25 |    0.84 | -0.13 |  1.95 | 0.15  |     1.37 |    1     |
| bge_small | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 82.38 |     78.91 |    3.47 |  2.25 |  4.76 | 0     |     2.07 |    0.001 |
| bge_small | source       |     0.4 |  0.05 | vms_1se | best_fixed    | source_prior  |  20 | 82.38 |     83.08 |   -0.7  | -1.7  |  0.26 | 0.201 |     2.07 |    1     |
| bge_small | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 84.25 |     81.51 |    2.74 |  1.99 |  3.48 | 0     |     1.25 |    0     |
| bge_small | source       |     0.4 |  0.1  | vms_1se | best_fixed    | source_prior  |  20 | 84.25 |     83.91 |    0.34 | -0.17 |  0.82 | 0.222 |     1.25 |    1     |
| bge_small | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 86.07 |     85.52 |    0.55 | -0.04 |  1.14 | 0.102 |     1.25 |    0.102 |
| bge_small | source       |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 86.07 |     86.17 |   -0.1  | -0.74 |  0.5  | 0.788 |     1.25 |    1     |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 86.03 |     76.51 |    9.52 |  8.45 | 10.6  | 0     |     1.01 |    0.001 |
| bge_small | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | source_prior  |  20 | 86.03 |     85.93 |    0.1  | -0.34 |  0.52 | 0.696 |     1.01 |    1     |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 86.04 |     79.06 |    6.98 |  5.87 |  7.98 | 0     |     1.4  |    0     |
| bge_small | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | source_prior  |  20 | 86.04 |     86.38 |   -0.34 | -0.93 |  0.13 | 0.275 |     1.4  |    1     |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 86.57 |     82.13 |    4.44 |  3.55 |  5.34 | 0     |     1.35 |    0     |
| bge_small | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | source_prior  |  20 | 86.57 |     86.58 |   -0.01 | -0.32 |  0.28 | 1     |     1.35 |    1     |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 87.61 |     85.74 |    1.87 |  1.03 |  2.73 | 0.001 |     0.86 |    0.003 |
| bge_small | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 87.61 |     87.45 |    0.16 | -0.35 |  0.64 | 0.575 |     0.86 |    1     |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 80.9  |     62.73 |   18.17 | 16.25 | 20.13 | 0     |     1.28 |    0     |
| tfidf     | context      |     0.2 |  0.02 | vms_1se | best_fixed    | source_prior  |  20 | 80.9  |     81.42 |   -0.52 | -1.23 |  0.12 | 0.173 |     1.28 |    1     |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 80.99 |     65.3  |   15.69 | 14.14 | 17.32 | 0     |     1.35 |    0     |
| tfidf     | context      |     0.2 |  0.05 | vms_1se | best_fixed    | ctx_eb        |  20 | 80.99 |     81.58 |   -0.59 | -1.18 | -0.11 | 0.037 |     1.35 |    1     |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 82.03 |     69.66 |   12.37 | 11.07 | 13.63 | 0     |     0.98 |    0     |
| tfidf     | context      |     0.2 |  0.1  | vms_1se | best_fixed    | source_prior  |  20 | 82.03 |     82.36 |   -0.33 | -0.88 |  0.13 | 0.255 |     0.98 |    1     |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 83.46 |     76.6  |    6.86 |  5.8  |  7.89 | 0     |     0.58 |    0     |
| tfidf     | context      |     0.2 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 83.46 |     83.61 |   -0.15 | -0.47 |  0.18 | 0.424 |     0.58 |    1     |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 72.88 |     63.23 |    9.65 |  7.91 | 11.39 | 0     |     1.8  |    0     |
| tfidf     | context      |     0.4 |  0.02 | vms_1se | best_fixed    | source_prior  |  20 | 72.88 |     70.54 |    2.34 |  1.19 |  3.53 | 0.001 |     1.8  |    0.07  |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 74.58 |     66.05 |    8.53 |  6.89 | 10.19 | 0     |     1.78 |    0     |
| tfidf     | context      |     0.4 |  0.05 | vms_1se | best_fixed    | ctx_eb        |  20 | 74.58 |     74.26 |    0.32 | -0.9  |  1.58 | 0.638 |     1.78 |    1     |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 77.73 |     69.82 |    7.91 |  6.36 |  9.48 | 0     |     1.44 |    0     |
| tfidf     | context      |     0.4 |  0.1  | vms_1se | best_fixed    | ctx_eb        |  20 | 77.73 |     78.56 |   -0.83 | -1.7  | -0.1  | 0.078 |     1.44 |    1     |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 81.76 |     76.35 |    5.41 |  4.64 |  6.18 | 0     |     0.63 |    0     |
| tfidf     | context      |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 81.76 |     82.07 |   -0.31 | -0.73 |  0.02 | 0.156 |     0.63 |    1     |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | verified_only | verified_only |  20 | 74.47 |     62.39 |   12.08 | 10.8  | 13.43 | 0     |     1.68 |    0     |
| tfidf     | source       |     0.4 |  0.02 | vms_1se | best_fixed    | source_prior  |  20 | 74.47 |     73.38 |    1.09 | -0.45 |  2.97 | 0.268 |     1.68 |    1     |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | verified_only | verified_only |  20 | 76.42 |     65.92 |   10.5  |  9.25 | 11.93 | 0     |     0.96 |    0     |
| tfidf     | source       |     0.4 |  0.05 | vms_1se | best_fixed    | source_prior  |  20 | 76.42 |     76.44 |   -0.02 | -0.67 |  0.62 | 0.975 |     0.96 |    1     |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | verified_only | verified_only |  20 | 78.35 |     70.58 |    7.77 |  6.46 |  9.09 | 0     |     0.73 |    0     |
| tfidf     | source       |     0.4 |  0.1  | vms_1se | best_fixed    | source_prior  |  20 | 78.35 |     78.1  |    0.25 | -0.24 |  0.81 | 0.404 |     0.73 |    1     |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | verified_only | verified_only |  20 | 80.87 |     76.37 |    4.5  |  3.71 |  5.28 | 0     |     0.52 |    0.001 |
| tfidf     | source       |     0.4 |  0.25 | vms_1se | best_fixed    | ctx_eb        |  20 | 80.87 |     81.12 |   -0.25 | -0.67 |  0.1  | 0.267 |     0.52 |    1     |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | verified_only | verified_only |  20 | 81.06 |     63.16 |   17.9  | 16.09 | 19.65 | 0     |     1.32 |    0     |
| tfidf     | uniform      |     0.2 |  0.02 | vms_1se | best_fixed    | source_prior  |  20 | 81.06 |     81.26 |   -0.2  | -0.99 |  0.63 | 0.664 |     1.32 |    1     |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | verified_only | verified_only |  20 | 81.36 |     66.34 |   15.02 | 13.29 | 16.77 | 0     |     1.23 |    0.001 |
| tfidf     | uniform      |     0.2 |  0.05 | vms_1se | best_fixed    | source_prior  |  20 | 81.36 |     81.89 |   -0.53 | -1.29 |  0.08 | 0.159 |     1.23 |    1     |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | verified_only | verified_only |  20 | 81.96 |     70.59 |   11.37 | 10.18 | 12.58 | 0     |     1.08 |    0     |
| tfidf     | uniform      |     0.2 |  0.1  | vms_1se | best_fixed    | source_prior  |  20 | 81.96 |     82.41 |   -0.45 | -0.95 |  0.01 | 0.102 |     1.08 |    1     |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | verified_only | verified_only |  20 | 83.51 |     76.91 |    6.6  |  5.8  |  7.43 | 0     |     0.56 |    0     |
| tfidf     | uniform      |     0.2 |  0.25 | vms_1se | best_fixed    | source_prior  |  20 | 83.51 |     83.68 |   -0.17 | -0.47 |  0.13 | 0.33  |     0.56 |    1     |

## Picks (vms_1se)

|                                     | pick                                                        |
|:------------------------------------|:------------------------------------------------------------|
| ('bge_base', 'context', 0.2, 0.02)  | ca_eb@1.0:3, ctx_eb@1.0:3, naive@0.25:3                     |
| ('bge_base', 'context', 0.2, 0.05)  | ca_eb@1.0:7, naive@0.5:3, ctx_eb@1.0:3                      |
| ('bge_base', 'context', 0.2, 0.1)   | ca_eb@1.0:5, ctx_eb@0.5:4, naive@0.25:2                     |
| ('bge_base', 'context', 0.2, 0.25)  | ctx_eb@0.5:7, ctx_eb@0.25:3, source_prior@1.0:3             |
| ('bge_base', 'context', 0.4, 0.02)  | ca_eb@1.0:7, ctx_eb@0.5:4, source_prior@0.25:3              |
| ('bge_base', 'context', 0.4, 0.05)  | ctx_eb@0.25:7, ctx_eb@0.5:4, ca_eb@1.0:3                    |
| ('bge_base', 'context', 0.4, 0.1)   | ctx_eb@0.25:7, ca_eb@1.0:4, verified_only@1.0:4             |
| ('bge_base', 'context', 0.4, 0.25)  | ctx_eb@0.5:6, ctx_eb@1.0:5, ctx_eb@0.25:3                   |
| ('bge_base', 'source', 0.4, 0.02)   | ca_eb@1.0:4, source_prior@0.5:3, naive@0.25:3               |
| ('bge_base', 'source', 0.4, 0.05)   | source_prior@1.0:5, ca_eb@1.0:5, ctx_eb@0.25:3              |
| ('bge_base', 'source', 0.4, 0.1)    | source_prior@0.25:4, source_prior@1.0:4, source_prior@0.5:4 |
| ('bge_base', 'source', 0.4, 0.25)   | source_prior@0.5:5, ca_eb@1.0:4, source_prior@0.25:4        |
| ('bge_base', 'uniform', 0.2, 0.02)  | naive@0.25:5, source_prior@1.0:4, source_prior@0.5:3        |
| ('bge_base', 'uniform', 0.2, 0.05)  | ctx_eb@0.5:5, naive@1.0:3, source_prior@0.5:3               |
| ('bge_base', 'uniform', 0.2, 0.1)   | source_prior@1.0:4, ctx_eb@0.25:4, ctx_eb@0.5:3             |
| ('bge_base', 'uniform', 0.2, 0.25)  | ctx_eb@0.5:5, ca_eb@1.0:4, source_prior@0.5:3               |
| ('bge_small', 'context', 0.2, 0.02) | source_prior@1.0:5, naive@0.5:4, naive@0.25:4               |
| ('bge_small', 'context', 0.2, 0.05) | source_prior@1.0:5, naive@0.25:4, ctx_eb@1.0:3              |
| ('bge_small', 'context', 0.2, 0.1)  | source_prior@1.0:5, ctx_eb@0.5:3, ctx_eb@1.0:2              |
| ('bge_small', 'context', 0.2, 0.25) | ctx_eb@0.5:5, source_prior@0.5:4, source_prior@1.0:3        |
| ('bge_small', 'context', 0.4, 0.02) | ctx_eb@0.25:4, verified_only@1.0:4, ctx_eb@0.5:3            |
| ('bge_small', 'context', 0.4, 0.05) | ca_eb@1.0:6, ctx_eb@0.25:4, source_prior@0.5:3              |
| ('bge_small', 'context', 0.4, 0.1)  | ctx_eb@0.5:6, verified_only@1.0:4, ca_eb@1.0:3              |
| ('bge_small', 'context', 0.4, 0.25) | ctx_eb@0.5:6, ctx_eb@1.0:4, ctx_eb@0.25:4                   |
| ('bge_small', 'source', 0.4, 0.02)  | source_prior@0.25:6, source_prior@1.0:4, naive@0.25:3       |
| ('bge_small', 'source', 0.4, 0.05)  | source_prior@0.5:6, ctx_eb@0.25:3, ca_eb@1.0:2              |
| ('bge_small', 'source', 0.4, 0.1)   | source_prior@0.5:5, source_prior@0.25:4, ctx_eb@0.5:4       |
| ('bge_small', 'source', 0.4, 0.25)  | verified_only@1.0:6, ctx_eb@0.5:4, ca_eb@1.0:3              |
| ('bge_small', 'uniform', 0.2, 0.02) | naive@0.25:6, source_prior@0.25:3, source_prior@1.0:3       |
| ('bge_small', 'uniform', 0.2, 0.05) | source_prior@1.0:5, naive@0.25:4, naive@0.5:3               |
| ('bge_small', 'uniform', 0.2, 0.1)  | ctx_eb@1.0:4, ca_eb@1.0:3, source_prior@1.0:3               |
| ('bge_small', 'uniform', 0.2, 0.25) | source_prior@1.0:6, source_prior@0.5:4, ctx_eb@0.5:3        |
| ('tfidf', 'context', 0.2, 0.02)     | source_prior@1.0:5, naive@1.0:4, naive@0.25:3               |
| ('tfidf', 'context', 0.2, 0.05)     | ctx_eb@1.0:5, naive@1.0:4, source_prior@0.5:3               |
| ('tfidf', 'context', 0.2, 0.1)      | source_prior@0.5:6, ctx_eb@1.0:3, ctx_eb@0.5:3              |
| ('tfidf', 'context', 0.2, 0.25)     | ctx_eb@0.5:6, source_prior@1.0:5, ctx_eb@1.0:5              |
| ('tfidf', 'context', 0.4, 0.02)     | naive@0.25:6, ctx_eb@0.25:3, naive@0.5:3                    |
| ('tfidf', 'context', 0.4, 0.05)     | ctx_eb@0.5:5, naive@0.25:3, ctx_eb@0.25:3                   |
| ('tfidf', 'context', 0.4, 0.1)      | ctx_eb@1.0:10, ctx_eb@0.5:4, ca_eb@1.0:2                    |
| ('tfidf', 'context', 0.4, 0.25)     | ctx_eb@1.0:12, ctx_eb@0.5:5, ctx_eb@0.25:3                  |
| ('tfidf', 'source', 0.4, 0.02)      | ctx_eb@0.5:4, naive@0.25:3, source_prior@0.5:3              |
| ('tfidf', 'source', 0.4, 0.05)      | source_prior@0.5:6, source_prior@1.0:5, source_prior@0.25:3 |
| ('tfidf', 'source', 0.4, 0.1)       | source_prior@1.0:9, ctx_eb@1.0:4, source_prior@0.5:3        |
| ('tfidf', 'source', 0.4, 0.25)      | ctx_eb@0.5:6, ctx_eb@1.0:5, source_prior@0.5:4              |
| ('tfidf', 'uniform', 0.2, 0.02)     | source_prior@1.0:6, naive@1.0:4, naive@0.25:4               |
| ('tfidf', 'uniform', 0.2, 0.05)     | source_prior@1.0:4, naive@0.25:3, source_prior@0.5:3        |
| ('tfidf', 'uniform', 0.2, 0.1)      | ctx_eb@0.5:6, source_prior@1.0:4, ctx_eb@1.0:4              |
| ('tfidf', 'uniform', 0.2, 0.25)     | source_prior@1.0:9, ctx_eb@0.5:5, ctx_eb@1.0:3              |