# Pre-registration: confirmatory replication of VMS-Stack-Cal on fresh seeds (written 2026-12-04, before running)

Context: temperature-calibrated stacking (`vms_stack_cal` in `vms3_cpu.py` / `vms3_real.py`) was introduced after the
round-3 grids (results/vms3_*) showed uncalibrated stacking failing on BFCL. Exploratory results (results/vms4_*, seeds
20-39 synthetic, 0-19 real): pooled Δ vs GLC +0.32 [0.09, 0.54] (K=4), +0.61 [0.43, 0.81] (K=16); non-inferior to
verified-only (margin 1 pt) on all four testbeds.

Confirmatory run, code frozen at this commit/time (no changes to candidates, temperatures grid, stacking, analysis):
- synthetic K=4 and K=16: seeds 40-59 (`--seed-start 40 --seeds 20`), learners bge_small bge_base tfidf;
- BFCL (bge_small) and MetaTool (bge_small bge_base tfidf): seeds 20-39 (`--seed-start 20 --seeds 20`).
Outputs: results/vms5_{k4,k16,bfcl,metatool}. Analysis: scripts/vms_pooled.py (cluster bootstrap over seeds, B=4000)
and scripts/vms_analyze.py (per-cell sign-flip, Holm).

Hypotheses (one-sided where stated; report regardless of outcome):
H1: pooled Δ(vms_stack_cal − glc) > 0 on K=4 (95% bootstrap lower bound > 0).
H2: same on K=16.
H3: vms_stack_cal non-inferior to verified_only with margin 1 pt (lower bound > −1) on each of the 4 testbeds.
H4: vms_stack_cal has lower mean regret vs oracle_select than every fixed rule on K=4 and K=16.
No other comparison is confirmatory.
