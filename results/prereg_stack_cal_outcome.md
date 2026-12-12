# Outcome of the pre-registered confirmatory replication (docs/prereg_stack_cal.md)

Run on ubuntu-ts 2026-12-04 01:31–06:11; frozen-code hashes verified OK (results/prereg_stack_cal.sha256).
Sources: results/vms5_{k4,k16,bfcl,metatool}/{pooled.csv,summary.md,cells.csv,raw.csv}.

| Hypothesis | Result | Verdict |
|---|---|---|
| H1 pooled Δ(stack_cal − GLC) > 0, K=4 | +0.41 [0.20, 0.64] (37/48 cells higher) | confirmed |
| H2 same, K=16 | +0.67 [0.48, 0.89] (45/48 cells higher) | confirmed |
| H3 non-inferior to verified-only (margin 1), 4 testbeds | K4 +7.50 [6.73, 8.30]; K16 +19.38 [18.74, 20.01]; BFCL +0.81 [0.35, 1.28]; MetaTool +0.47 [0.29, 0.64] | confirmed (all lower bounds > 0) |
| H4 lowest mean regret vs every fixed rule (incl. λ variants), K=4/K=16 | 0.61 (next GLC 1.02); 0.33 (next fixed GLC 1.01) | confirmed |

Per-cell Holm (vms_analyze.py): vs best fixed in hindsight K4 +0.29 (0 wins/0 losses), K16 +0.53 (3/0), BFCL +0.06 (0/0),
MetaTool −0.01 (0/0); vs verified-only 0 Holm losses anywhere (K4 48 wins, K16 48, BFCL 3, MetaTool 0).
Worst-cell regret: K4 1.04, K16 1.01, BFCL 0.98, MetaTool 1.68.
