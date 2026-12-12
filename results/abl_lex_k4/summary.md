# VMS summary — results/abl_lex_k4

cells: 24, seeds/cell: 20

- **abl_base_only vs best_fixed**: mean Δ -0.30 pts; higher mean in 8/24, lower in 16; Holm wins 0, Holm losses 2; min Δ -1.32
- **abl_base_only vs verified_only**: mean Δ +6.77 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +1.22
- **abl_coarseT vs best_fixed**: mean Δ +0.19 pts; higher mean in 15/24, lower in 9; Holm wins 0, Holm losses 0; min Δ -0.51
- **abl_coarseT vs verified_only**: mean Δ +7.26 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +1.50
- **abl_eg200 vs best_fixed**: mean Δ +0.24 pts; higher mean in 17/24, lower in 7; Holm wins 0, Holm losses 0; min Δ -0.48
- **abl_eg200 vs verified_only**: mean Δ +7.31 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +1.47
- **abl_global_T vs best_fixed**: mean Δ +0.25 pts; higher mean in 18/24, lower in 6; Holm wins 0, Holm losses 0; min Δ -0.61
- **abl_global_T vs verified_only**: mean Δ +7.32 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +1.50
- **abl_noglc vs best_fixed**: mean Δ -0.14 pts; higher mean in 10/24, lower in 14; Holm wins 0, Holm losses 2; min Δ -0.98
- **abl_noglc vs verified_only**: mean Δ +6.93 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +1.35
- **abl_top3 vs best_fixed**: mean Δ +0.24 pts; higher mean in 17/24, lower in 7; Holm wins 0, Holm losses 0; min Δ -0.41
- **abl_top3 vs verified_only**: mean Δ +7.31 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +1.54
- **abl_uniform_cal vs best_fixed**: mean Δ -0.55 pts; higher mean in 1/24, lower in 23; Holm wins 0, Holm losses 4; min Δ -1.22
- **abl_uniform_cal vs verified_only**: mean Δ +6.52 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +0.87
- **stack_ltt vs best_fixed**: mean Δ -3.03 pts; higher mean in 0/24, lower in 24; Holm wins 0, Holm losses 16; min Δ -7.01
- **stack_ltt vs verified_only**: mean Δ +4.04 pts; higher mean in 24/24, lower in 0; Holm wins 8, Holm losses 0; min Δ +0.03
- **vms_max vs best_fixed**: mean Δ -0.65 pts; higher mean in 2/24, lower in 22; Holm wins 0, Holm losses 5; min Δ -1.74
- **vms_max vs verified_only**: mean Δ +6.42 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +1.26
- **vms_stack vs best_fixed**: mean Δ -0.17 pts; higher mean in 10/24, lower in 14; Holm wins 0, Holm losses 1; min Δ -1.41
- **vms_stack vs verified_only**: mean Δ +6.90 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +1.43
- **vms_stack_cal vs best_fixed**: mean Δ +0.24 pts; higher mean in 16/24, lower in 8; Holm wins 0, Holm losses 0; min Δ -0.43
- **vms_stack_cal vs verified_only**: mean Δ +7.31 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +1.51

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 7.92 | 19.68 |
| naive | 8.45 | 16.76 |
| verifier_corrected | 6.27 | 12.79 |
| source_prior | 3.29 | 5.85 |
| ctx_eb | 3.11 | 5.75 |
| ca_eb | 4.28 | 9.58 |
| small_loss | 1.87 | 3.38 |
| coteach | 1.96 | 5.18 |
| glc | 0.90 | 2.23 |
| ptft | 2.27 | 3.99 |
| vms_max | 1.49 | 2.50 |
| vms_stack | 1.02 | 2.14 |
| vms_stack_cal | 0.60 | 0.86 |
| abl_uniform_cal | 1.40 | 2.24 |
| abl_global_T | 0.60 | 1.01 |
| abl_noglc | 0.99 | 1.58 |
| abl_base_only | 1.15 | 2.83 |
| abl_top3 | 0.61 | 0.91 |
| abl_coarseT | 0.65 | 1.01 |
| abl_eg200 | 0.61 | 0.83 |
| stack_ltt | 3.88 | 7.35 |

## Per cell (vms_1se)

| learner   | noise_type   | noise   | rho   | rule   | ref   | ref_method   | n   | acc   | ref_acc   | delta   | lo   | hi   | p   | regret   | p_holm   |
|-----------|--------------|---------|-------|--------|-------|--------------|-----|-------|-----------|---------|------|------|-----|----------|----------|