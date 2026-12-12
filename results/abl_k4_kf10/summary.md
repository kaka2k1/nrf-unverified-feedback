# VMS summary — results/abl_k4_kf10

cells: 16, seeds/cell: 10

- **abl_base_only vs best_fixed**: mean Δ -0.49 pts; higher mean in 5/16, lower in 11; Holm wins 0, Holm losses 0; min Δ -1.26
- **abl_base_only vs verified_only**: mean Δ +7.08 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +2.08
- **abl_coarseT vs best_fixed**: mean Δ -0.27 pts; higher mean in 6/16, lower in 10; Holm wins 0, Holm losses 0; min Δ -0.98
- **abl_coarseT vs verified_only**: mean Δ +7.30 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.96
- **abl_eg200 vs best_fixed**: mean Δ -0.28 pts; higher mean in 6/16, lower in 10; Holm wins 0, Holm losses 0; min Δ -1.04
- **abl_eg200 vs verified_only**: mean Δ +7.29 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.98
- **abl_global_T vs best_fixed**: mean Δ -0.33 pts; higher mean in 4/16, lower in 12; Holm wins 0, Holm losses 0; min Δ -1.14
- **abl_global_T vs verified_only**: mean Δ +7.23 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.94
- **abl_noglc vs best_fixed**: mean Δ -0.61 pts; higher mean in 3/16, lower in 13; Holm wins 0, Holm losses 0; min Δ -1.56
- **abl_noglc vs verified_only**: mean Δ +6.95 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +2.10
- **abl_top3 vs best_fixed**: mean Δ -0.34 pts; higher mean in 4/16, lower in 12; Holm wins 0, Holm losses 0; min Δ -1.16
- **abl_top3 vs verified_only**: mean Δ +7.23 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +2.00
- **abl_uniform_cal vs best_fixed**: mean Δ -0.74 pts; higher mean in 2/16, lower in 14; Holm wins 0, Holm losses 0; min Δ -1.56
- **abl_uniform_cal vs verified_only**: mean Δ +6.83 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.30
- **stack_ltt vs best_fixed**: mean Δ -5.23 pts; higher mean in 0/16, lower in 16; Holm wins 0, Holm losses 7; min Δ -12.04
- **stack_ltt vs verified_only**: mean Δ +2.34 pts; higher mean in 15/16, lower in 0; Holm wins 0, Holm losses 0; min Δ +0.00
- **vms_max vs best_fixed**: mean Δ -0.71 pts; higher mean in 3/16, lower in 13; Holm wins 0, Holm losses 0; min Δ -1.66
- **vms_max vs verified_only**: mean Δ +6.86 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.58
- **vms_stack vs best_fixed**: mean Δ -0.50 pts; higher mean in 4/16, lower in 12; Holm wins 0, Holm losses 0; min Δ -1.30
- **vms_stack vs verified_only**: mean Δ +7.06 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.96
- **vms_stack_cal vs best_fixed**: mean Δ -0.32 pts; higher mean in 5/16, lower in 11; Holm wins 0, Holm losses 0; min Δ -1.18
- **vms_stack_cal vs verified_only**: mean Δ +7.25 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +2.08

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 8.24 | 14.62 |
| naive | 7.84 | 14.34 |
| verifier_corrected | 6.01 | 10.80 |
| source_prior | 2.81 | 4.88 |
| ctx_eb | 2.59 | 4.68 |
| ca_eb | 3.69 | 5.74 |
| small_loss | 1.66 | 2.56 |
| coteach | 1.64 | 2.86 |
| glc | 0.71 | 1.36 |
| ptft | 2.71 | 4.38 |
| vms_max | 1.38 | 2.52 |
| vms_stack | 1.17 | 1.64 |
| vms_stack_cal | 0.99 | 1.46 |
| abl_uniform_cal | 1.41 | 2.14 |
| abl_global_T | 1.00 | 1.42 |
| abl_noglc | 1.28 | 2.04 |
| abl_base_only | 1.16 | 1.72 |
| abl_top3 | 1.01 | 1.44 |
| abl_coarseT | 0.94 | 1.26 |
| abl_eg200 | 0.95 | 1.32 |
| stack_ltt | 5.90 | 12.60 |

## Per cell (vms_1se)

| learner   | noise_type   | noise   | rho   | rule   | ref   | ref_method   | n   | acc   | ref_acc   | delta   | lo   | hi   | p   | regret   | p_holm   |
|-----------|--------------|---------|-------|--------|-------|--------------|-----|-------|-----------|---------|------|------|-----|----------|----------|