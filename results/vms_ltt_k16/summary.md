# VMS summary — results/vms_ltt_k16

cells: 48, seeds/cell: 20

- **vms_ltt vs best_fixed**: mean Δ -4.05 pts; higher mean in 0/48, lower in 48; Holm wins 0, Holm losses 17; min Δ -10.26
- **vms_ltt vs verified_only**: mean Δ +15.11 pts; higher mean in 48/48, lower in 0; Holm wins 47, Holm losses 0; min Δ +0.97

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
| vms_ltt | 4.86 | 10.89 |

## Per cell (vms_1se)

| learner   | noise_type   | noise   | rho   | rule   | ref   | ref_method   | n   | acc   | ref_acc   | delta   | lo   | hi   | p   | regret   | p_holm   |
|-----------|--------------|---------|-------|--------|-------|--------------|-----|-------|-----------|---------|------|------|-----|----------|----------|

## Picks (vms_1se)

| pick   |
|--------|