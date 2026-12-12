#!/usr/bin/env bash
# Build from empty auxiliary directories and retain the final evidence.
set -euo pipefail
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
root=$(cd "$(dirname "$0")/.." && pwd)
out="$root/results/v13_build"
mkdir -p "$out"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$root/paper_q1_v3"
for doc in main supplement; do
  build="$work/$doc"
  mkdir "$build"
  latex_pass() {
    nice -n 19 pdflatex -halt-on-error -interaction=batchmode -output-directory="$build" "$doc.tex" > "$build/stdout"
  }
  latex_pass
  (cd "$build" && BIBINPUTS="$root/paper_q1_v3:" nice -n 19 bibtex "$doc" > bibtex.stdout)
  latex_pass
  latex_pass
  if grep -q 'Rerun to get cross-references right' "$build/$doc.log"; then
    latex_pass
  fi
  if grep -Ei '(^!|undefined|Float too large|Rerun to get cross-references right|Overfull .hbox)' "$build/$doc.log"; then
    exit 1
  fi
  if grep -E 'Warning--|error message' "$build/$doc.blg"; then exit 1; fi
  pdftotext "$build/$doc.pdf" "$build/$doc.txt"
  if grep -F '??' "$build/$doc.txt"; then exit 1; fi
  cp "$build/$doc.pdf" "$doc.pdf"
  cp "$build/$doc.log" "$build/$doc.blg" "$out/"
  cp "$build/$doc.log" "$build/$doc.blg" .
done
