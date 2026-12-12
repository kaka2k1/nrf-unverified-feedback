#!/usr/bin/env bash
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 HF_HUB_OFFLINE=1 MALLOC_ARENA_MAX=2
py=../.venv/bin/python
$py -u vms_cpu.py --learners bge_small bge_base tfidf --seeds 20 --workers 3 --n-labels 4 --cache results/v2_synth_k4/cache --out results/vms_k4 > results/vms_k4.log 2>&1
$py -u vms_cpu.py --learners bge_small bge_base tfidf --seeds 20 --workers 3 --n-labels 16 --cache results/v2_synth_k16/cache --out results/vms_k16 > results/vms_k16.log 2>&1
