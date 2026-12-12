# Preregistration V12: confirmation of the extended-library result (written 2026-12-10, before any seed >= 100 run)

Motivation: in round 3 (seeds 80-99) the extended library (Stack-Cal + 12 GCE grid fits) was designed after
seeing that tuned GCE beats base Stack-Cal at K=16. Those seeds were reused across three control rounds. This
confirmation uses fresh seeds 100-119, the same generator, cells (3 learners x 4 noise conditions x 4 rho), K in
{4, 16}, folds (5) and code path (vms_ctrl4_cpu.py, identical to vms_ctrl3_cpu.py apart from added rows).

Primary hypotheses (seed-cluster bootstrap, B=4000, rng 7, seeds resampled jointly across the 48 cells; Holm over
the 4 primary contrasts using two-sided bootstrap p-values; success = Holm-adjusted p <= 0.05 with positive sign):
  H1a  stack_cal_gce12 - gce_cv_acc > 0 at K=4
  H1b  stack_cal_gce12 - gce_cv_acc > 0 at K=16
  H2a  stack_cal_gce12 - vms_stack_cal > 0 at K=4
  H2b  stack_cal_gce12 - vms_stack_cal > 0 at K=16
Secondary (reported, not confirmatory): vms_stack_cal - gce_cv_acc at each K (round 3 sign: + at K=4, - at K=16);
  stack_cal_gce12 vs stack_gce_only, stack_glc_gce, select_cv_ext, gce_oracle; mean/worst-cell regret.
All results are reported whatever their sign. No other seeds, cells or variants will be substituted.
