# VMS summary — results/abl_k16

cells: 48, seeds/cell: 20

- **abl_base_only vs best_fixed**: mean Δ +0.24 pts; higher mean in 36/48, lower in 12; Holm wins 0, Holm losses 0; min Δ -0.55
- **abl_base_only vs verified_only**: mean Δ +19.93 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.17
- **abl_coarseT vs best_fixed**: mean Δ +0.34 pts; higher mean in 41/48, lower in 7; Holm wins 2, Holm losses 0; min Δ -0.26
- **abl_coarseT vs verified_only**: mean Δ +20.02 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.20
- **abl_eg200 vs best_fixed**: mean Δ +0.44 pts; higher mean in 45/48, lower in 3; Holm wins 3, Holm losses 0; min Δ -0.20
- **abl_eg200 vs verified_only**: mean Δ +20.13 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.31
- **abl_global_T vs best_fixed**: mean Δ +0.50 pts; higher mean in 45/48, lower in 3; Holm wins 4, Holm losses 0; min Δ -0.14
- **abl_global_T vs verified_only**: mean Δ +20.19 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.25
- **abl_noglc vs best_fixed**: mean Δ +0.26 pts; higher mean in 32/48, lower in 16; Holm wins 1, Holm losses 0; min Δ -0.43
- **abl_noglc vs verified_only**: mean Δ +19.95 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.16
- **abl_top3 vs best_fixed**: mean Δ +0.39 pts; higher mean in 42/48, lower in 6; Holm wins 1, Holm losses 0; min Δ -0.36
- **abl_top3 vs verified_only**: mean Δ +20.08 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.21
- **abl_uniform_cal vs best_fixed**: mean Δ -0.38 pts; higher mean in 10/48, lower in 38; Holm wins 0, Holm losses 9; min Δ -1.30
- **abl_uniform_cal vs verified_only**: mean Δ +19.31 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +4.73
- **stack_ltt vs best_fixed**: mean Δ -0.12 pts; higher mean in 28/48, lower in 20; Holm wins 0, Holm losses 0; min Δ -3.16
- **stack_ltt vs verified_only**: mean Δ +19.57 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +4.42
- **vms_max vs best_fixed**: mean Δ -0.48 pts; higher mean in 3/48, lower in 45; Holm wins 0, Holm losses 1; min Δ -1.08
- **vms_max vs verified_only**: mean Δ +19.21 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +4.71
- **vms_stack vs best_fixed**: mean Δ -0.15 pts; higher mean in 16/48, lower in 32; Holm wins 0, Holm losses 2; min Δ -1.25
- **vms_stack vs verified_only**: mean Δ +19.54 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.00
- **vms_stack_cal vs best_fixed**: mean Δ +0.40 pts; higher mean in 43/48, lower in 5; Holm wins 0, Holm losses 0; min Δ -0.34
- **vms_stack_cal vs verified_only**: mean Δ +20.09 pts; higher mean in 48/48, lower in 0; Holm wins 48, Holm losses 0; min Δ +5.24

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 20.43 | 35.57 |
| naive | 4.40 | 10.05 |
| verifier_corrected | 3.14 | 5.52 |
| source_prior | 2.25 | 6.75 |
| ctx_eb | 1.91 | 5.59 |
| ca_eb | 6.25 | 16.62 |
| small_loss | 1.41 | 2.42 |
| coteach | 1.98 | 4.69 |
| glc | 0.85 | 2.52 |
| ptft | 2.54 | 4.78 |
| vms_max | 1.23 | 2.53 |
| vms_stack | 0.89 | 1.68 |
| vms_stack_cal | 0.34 | 0.79 |
| abl_uniform_cal | 1.12 | 2.11 |
| abl_global_T | 0.25 | 0.75 |
| abl_noglc | 0.48 | 1.08 |
| abl_base_only | 0.50 | 1.09 |
| abl_top3 | 0.35 | 0.74 |
| abl_coarseT | 0.41 | 1.21 |
| abl_eg200 | 0.30 | 0.82 |
| stack_ltt | 0.86 | 4.26 |

## Per cell (vms_1se)

| learner   | noise_type   | noise   | rho   | rule   | ref   | ref_method   | n   | acc   | ref_acc   | delta   | lo   | hi   | p   | regret   | p_holm   |
|-----------|--------------|---------|-------|--------|-------|--------------|-----|-------|-----------|---------|------|------|-----|----------|----------|