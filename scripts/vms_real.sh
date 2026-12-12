#!/usr/bin/env bash
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 HF_HUB_OFFLINE=1 MALLOC_ARENA_MAX=2
py=../.venv/bin/python
$py -u vms_real.py --learners bge_small --cache results/cpu_bfcl_breakeven --out results/vms_bfcl > results/vms_bfcl.log 2>&1
$py -u vms_real.py --items data/metatool_items.jsonl --annot-dir results/q1_e1/annotations --learners bge_small bge_base tfidf --cache results/v2_metatool/cache --out results/vms_metatool > results/vms_metatool.log 2>&1
