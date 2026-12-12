#!/usr/bin/env bash
set -euo pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export TOKENIZERS_PARALLELISM=false HF_HUB_DISABLE_XET=1 HF_HUB_DISABLE_IMPLICIT_TOKEN=1 MALLOC_ARENA_MAX=2
case "${1:-}" in
  wp3a|wp2b|wp3c|wp3b) ;;
  *) echo "Usage: bash scripts/v2_gpu.sh {wp3a|wp2b|wp3c|wp3b} [--plan]" >&2; exit 2;;
esac
free -g
exec ../.venv/bin/python -m scripts.v2_gpu "$@"
