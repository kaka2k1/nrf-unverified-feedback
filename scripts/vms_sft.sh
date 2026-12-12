#!/usr/bin/env bash
set -euo pipefail
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 TOKENIZERS_PARALLELISM=false HF_HUB_OFFLINE=1
py=../.venv/bin/python
for rho in .02 .05; do
  for noise in context source; do
    $py -u vms_sft.py --model Qwen/Qwen3-0.6B --noise-type $noise --verify-rate $rho --seeds 0 1 2 3 4 5 6 7 8 9 \
      --out results/vms_sft/Qwen3-0.6B/$noise/$rho >> results/vms_sft/run.log 2>&1
  done
done
