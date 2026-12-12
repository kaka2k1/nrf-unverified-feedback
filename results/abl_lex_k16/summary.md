# VMS summary — results/abl_lex_k16

cells: 24, seeds/cell: 20

- **abl_base_only vs best_fixed**: mean Δ -0.65 pts; higher mean in 6/24, lower in 18; Holm wins 0, Holm losses 0; min Δ -2.71
- **abl_base_only vs verified_only**: mean Δ +18.61 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +4.90
- **abl_coarseT vs best_fixed**: mean Δ +0.33 pts; higher mean in 18/24, lower in 5; Holm wins 2, Holm losses 0; min Δ -0.30
- **abl_coarseT vs verified_only**: mean Δ +19.58 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +5.45
- **abl_eg200 vs best_fixed**: mean Δ +0.39 pts; higher mean in 18/24, lower in 6; Holm wins 3, Holm losses 0; min Δ -0.33
- **abl_eg200 vs verified_only**: mean Δ +19.64 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +5.55
- **abl_global_T vs best_fixed**: mean Δ +0.52 pts; higher mean in 22/24, lower in 2; Holm wins 3, Holm losses 0; min Δ -0.36
- **abl_global_T vs verified_only**: mean Δ +19.77 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +5.51
- **abl_noglc vs best_fixed**: mean Δ -0.26 pts; higher mean in 8/24, lower in 16; Holm wins 0, Holm losses 0; min Δ -1.95
- **abl_noglc vs verified_only**: mean Δ +18.99 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +4.82
- **abl_top3 vs best_fixed**: mean Δ +0.32 pts; higher mean in 18/24, lower in 5; Holm wins 1, Holm losses 0; min Δ -0.41
- **abl_top3 vs verified_only**: mean Δ +19.57 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +5.50
- **abl_uniform_cal vs best_fixed**: mean Δ -0.87 pts; higher mean in 8/24, lower in 16; Holm wins 1, Holm losses 13; min Δ -3.14
- **abl_uniform_cal vs verified_only**: mean Δ +18.38 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +4.17
- **stack_ltt vs best_fixed**: mean Δ -0.74 pts; higher mean in 7/24, lower in 17; Holm wins 0, Holm losses 0; min Δ -4.12
- **stack_ltt vs verified_only**: mean Δ +18.51 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +5.02
- **vms_max vs best_fixed**: mean Δ -0.60 pts; higher mean in 2/24, lower in 22; Holm wins 0, Holm losses 0; min Δ -2.49
- **vms_max vs verified_only**: mean Δ +18.65 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +4.81
- **vms_stack vs best_fixed**: mean Δ -0.08 pts; higher mean in 8/24, lower in 16; Holm wins 1, Holm losses 1; min Δ -1.00
- **vms_stack vs verified_only**: mean Δ +19.17 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +4.55
- **vms_stack_cal vs best_fixed**: mean Δ +0.36 pts; higher mean in 18/24, lower in 5; Holm wins 1, Holm losses 0; min Δ -0.42
- **vms_stack_cal vs verified_only**: mean Δ +19.61 pts; higher mean in 24/24, lower in 0; Holm wins 24, Holm losses 0; min Δ +5.50

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 19.97 | 34.64 |
| naive | 6.74 | 14.22 |
| verifier_corrected | 4.87 | 8.57 |
| source_prior | 3.25 | 8.65 |
| ctx_eb | 3.43 | 9.69 |
| ca_eb | 6.87 | 15.75 |
| small_loss | 2.33 | 5.00 |
| coteach | 2.22 | 4.42 |
| glc | 0.75 | 3.33 |
| ptft | 2.54 | 5.19 |
| vms_max | 1.31 | 2.99 |
| vms_stack | 0.80 | 1.41 |
| vms_stack_cal | 0.36 | 0.87 |
| abl_uniform_cal | 1.59 | 3.64 |
| abl_global_T | 0.20 | 0.70 |
| abl_noglc | 0.97 | 2.45 |
| abl_base_only | 1.36 | 3.21 |
| abl_top3 | 0.40 | 1.04 |
| abl_coarseT | 0.38 | 0.74 |
| abl_eg200 | 0.33 | 0.78 |
| stack_ltt | 1.46 | 6.13 |

## Per cell (vms_1se)

| learner   | noise_type   | noise   | rho   | rule   | ref   | ref_method   | n   | acc   | ref_acc   | delta   | lo   | hi   | p   | regret   | p_holm   |
|-----------|--------------|---------|-------|--------|-------|--------------|-----|-------|-----------|---------|------|------|-----|----------|----------|