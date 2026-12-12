# VMS summary — results/abl_k4

cells: 48, seeds/cell: 20

- **abl_base_only vs best_fixed**: mean Δ -0.17 pts; higher mean in 19/48, lower in 29; Holm wins 0, Holm losses 0; min Δ -1.01
- **abl_base_only vs verified_only**: mean Δ +7.76 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.44
- **abl_coarseT vs best_fixed**: mean Δ +0.11 pts; higher mean in 26/48, lower in 21; Holm wins 0, Holm losses 0; min Δ -0.63
- **abl_coarseT vs verified_only**: mean Δ +8.04 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.43
- **abl_eg200 vs best_fixed**: mean Δ +0.12 pts; higher mean in 25/48, lower in 23; Holm wins 0, Holm losses 0; min Δ -0.58
- **abl_eg200 vs verified_only**: mean Δ +8.05 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.56
- **abl_global_T vs best_fixed**: mean Δ +0.10 pts; higher mean in 25/48, lower in 23; Holm wins 0, Holm losses 0; min Δ -0.68
- **abl_global_T vs verified_only**: mean Δ +8.02 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.46
- **abl_noglc vs best_fixed**: mean Δ -0.17 pts; higher mean in 20/48, lower in 28; Holm wins 0, Holm losses 1; min Δ -1.09
- **abl_noglc vs verified_only**: mean Δ +7.76 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.50
- **abl_top3 vs best_fixed**: mean Δ +0.12 pts; higher mean in 25/48, lower in 23; Holm wins 0, Holm losses 0; min Δ -0.63
- **abl_top3 vs verified_only**: mean Δ +8.05 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.56
- **abl_uniform_cal vs best_fixed**: mean Δ -0.57 pts; higher mean in 8/48, lower in 39; Holm wins 0, Holm losses 9; min Δ -1.33
- **abl_uniform_cal vs verified_only**: mean Δ +7.36 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.08
- **stack_ltt vs best_fixed**: mean Δ -3.56 pts; higher mean in 0/48, lower in 48; Holm wins 0, Holm losses 29; min Δ -9.71
- **stack_ltt vs verified_only**: mean Δ +4.37 pts; higher mean in 48/48, lower in 0; Holm wins 14, Holm losses 0; min Δ +0.24
- **vms_max vs best_fixed**: mean Δ -0.57 pts; higher mean in 8/48, lower in 40; Holm wins 0, Holm losses 4; min Δ -1.56
- **vms_max vs verified_only**: mean Δ +7.36 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.35
- **vms_stack vs best_fixed**: mean Δ -0.45 pts; higher mean in 13/48, lower in 35; Holm wins 0, Holm losses 3; min Δ -2.00
- **vms_stack vs verified_only**: mean Δ +7.48 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.15
- **vms_stack_cal vs best_fixed**: mean Δ +0.13 pts; higher mean in 26/48, lower in 22; Holm wins 0, Holm losses 0; min Δ -0.63
- **vms_stack_cal vs verified_only**: mean Δ +8.05 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +1.54

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 8.75 | 21.27 |
| naive | 7.46 | 14.78 |
| verifier_corrected | 5.74 | 10.67 |
| source_prior | 2.71 | 5.87 |
| ctx_eb | 2.44 | 5.26 |
| ca_eb | 4.04 | 10.21 |
| small_loss | 1.86 | 3.63 |
| coteach | 2.24 | 6.50 |
| glc | 0.98 | 2.10 |
| ptft | 2.64 | 4.27 |
| vms_max | 1.39 | 2.43 |
| vms_stack | 1.28 | 2.70 |
| vms_stack_cal | 0.70 | 1.34 |
| abl_uniform_cal | 1.39 | 1.98 |
| abl_global_T | 0.73 | 1.23 |
| abl_noglc | 1.00 | 1.70 |
| abl_base_only | 0.99 | 1.92 |
| abl_top3 | 0.70 | 1.33 |
| abl_coarseT | 0.71 | 1.22 |
| abl_eg200 | 0.70 | 1.33 |
| stack_ltt | 4.39 | 10.11 |

## Per cell (vms_1se)

| learner   | noise_type   | noise   | rho   | rule   | ref   | ref_method   | n   | acc   | ref_acc   | delta   | lo   | hi   | p   | regret   | p_holm   |
|-----------|--------------|---------|-------|--------|-------|--------------|-----|-------|-----------|---------|------|------|-----|----------|----------|