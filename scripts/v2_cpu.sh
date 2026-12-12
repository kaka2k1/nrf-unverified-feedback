#!/usr/bin/env bash
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export TOKENIZERS_PARALLELISM=false HF_HUB_OFFLINE=1 MALLOC_ARENA_MAX=2
py=../.venv/bin/python
methods=(verified_only naive verifier_corrected conf_filter source_prior ctx_eb ca_eb self_train oracle_clean
         ds_source crowd_seed ctx_crowd mace rgpo_style small_loss coteach ctx_eb_smallloss)
common=(--seed-start 20 --seeds 20 --embed-batch 16 --methods "${methods[@]}")
free -g
run() {
  local dir="$1"
  shift
  mkdir -p "$dir"
  /usr/bin/time -v nice -n 10 "$py" -u q1_e4_cpu.py "${common[@]}" --out "$dir" "$@" > "$dir/run.log" 2>&1
}
case "${1:-main}" in
  main)
    run results/v2_synth_k4 --setup synth --n-labels 4 --cache results/v2_synth_k4/cache
    run results/v2_bfcl --setup bfcl --cache results/cpu_bfcl_breakeven
    run results/v2_metatool --setup bfcl --learners bge_small bge_base tfidf --items data/metatool_items.jsonl \
      --annot-dir results/q1_e1/annotations --cache results/v2_metatool/cache
    run results/v2_synth_k16 --setup synth --n-labels 16 --cache results/v2_synth_k16/cache
    ;;
  strong)
    "$py" - <<'PY'
from scripts.v2_gpu import verify_annotations

for dataset in ("bfcl", "metatool"):
    verify_annotations(dataset)
PY
    for task in bfcl metatool; do
      for mix in uniform half; do
        flags=()
        [[ "$mix" == uniform ]] || flags=(--strong-share .5)
        learners=(bge_small)
        items=data/bfcl_items.jsonl
        cache=results/cpu_bfcl_breakeven
        if [[ "$task" == metatool ]]; then
          items=data/metatool_items.jsonl
          learners=(bge_small bge_base tfidf)
          cache=results/v2_metatool/cache
        fi
        run "results/v2_strong/$task/$mix" --setup bfcl --items "$items" \
          --annot-dir "results/v2_strong/annotations/$task" --learners "${learners[@]}" \
          --cache "$cache" --strong-source Qwen3-8B "${flags[@]}"
      done
    done
    "$py" -m scripts.q1_v2_stats strong
    ;;
  *) echo "Usage: bash scripts/v2_cpu.sh [main|strong]" >&2; exit 2;;
esac
