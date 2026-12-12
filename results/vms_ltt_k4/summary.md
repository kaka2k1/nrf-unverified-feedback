# VMS summary — results/vms_ltt_k4

cells: 48, seeds/cell: 20

- **vms_ltt vs best_fixed**: mean Δ -5.62 pts; higher mean in 0/48, lower in 48; Holm wins 0, Holm losses 48; min Δ -11.37
- **vms_ltt vs verified_only**: mean Δ +1.83 pts; higher mean in 35/48, lower in 2; Holm wins 5, Holm losses 0; min Δ -0.02

## Mean / worst-cell regret vs per-seed oracle selection (pts)

| method | mean regret | worst cell |
|---|---:|---:|
| verified_only | 8.27 | 20.54 |
| naive | 7.71 | 15.24 |
| verifier_corrected | 6.02 | 11.67 |
| source_prior | 2.91 | 6.48 |
| ctx_eb | 2.60 | 6.25 |
| ca_eb | 3.66 | 8.68 |
| small_loss | 2.16 | 3.62 |
| coteach | 2.51 | 5.98 |
| glc | 0.96 | 2.41 |
| ptft | 2.42 | 4.40 |
| vms_ltt | 6.43 | 11.62 |

## Per cell (vms_1se)

| learner   | noise_type   | noise   | rho   | rule   | ref   | ref_method   | n   | acc   | ref_acc   | delta   | lo   | hi   | p   | regret   | p_holm   |
|-----------|--------------|---------|-------|--------|-------|--------------|-----|-------|-----------|---------|------|------|-----|----------|----------|

## Picks (vms_1se)

| pick   |
|--------|