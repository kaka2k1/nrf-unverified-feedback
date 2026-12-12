# VMS summary — results/abl_k4_kf3

cells: 16, seeds/cell: 10

- **abl_base_only vs best_fixed**: mean Δ -0.57 pts; higher mean in 2/16, lower in 14; Holm wins 0, Holm losses 0; min Δ -1.44
- **abl_base_only vs verified_only**: mean Δ +7.00 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.92
- **abl_coarseT vs best_fixed**: mean Δ -0.34 pts; higher mean in 5/16, lower in 11; Holm wins 0, Holm losses 0; min Δ -1.34
- **abl_coarseT vs verified_only**: mean Δ +7.23 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.90
- **abl_eg200 vs best_fixed**: mean Δ -0.29 pts; higher mean in 5/16, lower in 11; Holm wins 0, Holm losses 0; min Δ -1.08
- **abl_eg200 vs verified_only**: mean Δ +7.28 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.94
- **abl_global_T vs best_fixed**: mean Δ -0.27 pts; higher mean in 5/16, lower in 11; Holm wins 0, Holm losses 0; min Δ -1.06
- **abl_global_T vs verified_only**: mean Δ +7.30 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.94
- **abl_noglc vs best_fixed**: mean Δ -0.66 pts; higher mean in 2/16, lower in 14; Holm wins 0, Holm losses 0; min Δ -2.02
- **abl_noglc vs verified_only**: mean Δ +6.90 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.82
- **abl_top3 vs best_fixed**: mean Δ -0.34 pts; higher mean in 4/16, lower in 12; Holm wins 0, Holm losses 0; min Δ -1.04
- **abl_top3 vs verified_only**: mean Δ +7.22 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.84
- **abl_uniform_cal vs best_fixed**: mean Δ -0.73 pts; higher mean in 2/16, lower in 14; Holm wins 0, Holm losses 0; min Δ -1.60
- **abl_uniform_cal vs verified_only**: mean Δ +6.84 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.38
- **stack_ltt vs best_fixed**: mean Δ -4.95 pts; higher mean in 0/16, lower in 16; Holm wins 0, Holm losses 7; min Δ -11.76
- **stack_ltt vs verified_only**: mean Δ +2.61 pts; higher mean in 16/16, lower in 0; Holm wins 0, Holm losses 0; min Δ +0.38
- **vms_max vs best_fixed**: mean Δ -0.76 pts; higher mean in 1/16, lower in 15; Holm wins 0, Holm losses 0; min Δ -1.66
- **vms_max vs verified_only**: mean Δ +6.81 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.50
- **vms_stack vs best_fixed**: mean Δ -0.53 pts; higher mean in 3/16, lower in 13; Holm wins 0, Holm losses 0; min Δ -1.16
- **vms_stack vs verified_only**: mean Δ +7.04 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.72
- **vms_stack_cal vs best_fixed**: mean Δ -0.34 pts; higher mean in 5/16, lower in 11; Holm wins 0, Holm losses 0; min Δ -1.06
- **vms_stack_cal vs verified_only**: mean Δ +7.23 pts; higher mean in 16/16, lower in 0; Holm wins 16, Holm losses 0; min Δ +1.86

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
| vms_max | 1.43 | 2.58 |
| vms_stack | 1.20 | 1.86 |
| vms_stack_cal | 1.01 | 1.58 |
| abl_uniform_cal | 1.40 | 2.16 |
| abl_global_T | 0.94 | 1.40 |
| abl_noglc | 1.33 | 2.14 |
| abl_base_only | 1.24 | 1.82 |
| abl_top3 | 1.01 | 1.58 |
| abl_coarseT | 1.01 | 1.62 |
| abl_eg200 | 0.96 | 1.54 |
| stack_ltt | 5.62 | 12.32 |

## Per cell (vms_1se)

| learner   | noise_type   | noise   | rho   | rule   | ref   | ref_method   | n   | acc   | ref_acc   | delta   | lo   | hi   | p   | regret   | p_holm   |
|-----------|--------------|---------|-------|--------|-------|--------------|-----|-------|-----------|---------|------|------|-----|----------|----------|