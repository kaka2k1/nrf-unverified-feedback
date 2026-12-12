#!/bin/bash
# Quick status for any agent: Kaggle kernels of this project, downloaded results, paper build state.
# bash scripts/status.sh
cd "$(dirname "$0")/.."
echo "== STATUS.md (head)"; sed -n '1,4p' STATUS.md
echo; echo "== Kaggle kernels (from kaggle/*/kernel-metadata.json)"
for meta in kaggle/*/kernel-metadata.json; do
  [ -f "$meta" ] || continue
  ref=$(../.venv/bin/python -c "import json,sys;print(json.load(open(sys.argv[1]))['id'])" "$meta")
  owner=${ref%%/*}; tag=$(basename "$(dirname "$meta")")
  st=$( (NRF_OWNER=$owner; . scripts/kaggle_auth.sh 2>/dev/null && ../.venv/bin/kaggle kernels status "$ref" 2>&1) \
        | grep -v outdated | tail -1 | sed 's/.*has status //')
  n=$(cat results/kaggle/$tag/out/*/results.jsonl results/kaggle/$tag/out/results.jsonl 2>/dev/null | wc -l)
  printf "  %-12s %-28s %-35s results=%s\n" "$tag" "$ref" "${st:-?}" "$n"
done
echo; echo "== Driver logs (last line)"
for f in results/kaggle_*_driver.log; do printf "  %-40s %s\n" "$f" "$(tail -1 "$f")"; done
echo; echo "== Paper"
ls -la paper/main.pdf 2>/dev/null; grep -l "placeholder" paper/sections/*.tex 2>/dev/null | sed 's/^/  placeholder: /'
