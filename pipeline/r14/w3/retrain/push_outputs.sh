#!/usr/bin/env bash
# Commit every output file under pipeline/r14/w3/retrain/out that is not tracked yet, in batches <= 70 MB, and push the
# current branch (must be r14-w3-runner-<K>). Skips *.tmp.*, files > 90 MB (merged banks, TTP example arrays: regenerate
# them locally with `merge`) and out/toy. Safe to re-run: only untracked files are added.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
BR=$(git rev-parse --abbrev-ref HEAD)
case "$BR" in r14-w3-runner-*) ;; *) echo "refusing: current branch '$BR' is not r14-w3-runner-<K>"; exit 1;; esac
D=pipeline/r14/w3/retrain/out
batch=(); size=0; n=0
flush() {
  [ ${#batch[@]} -eq 0 ] && return 0
  git add -f -- "${batch[@]}"
  git commit -q -m "R14 W3 retrain outputs from $BR: ${#batch[@]} files, $((size/1000000)) MB"
  git push -q origin "$BR"
  n=$((n+${#batch[@]})); batch=(); size=0
}
while IFS= read -r f; do
  case "$f" in *.tmp.*|*/toy/*|*/ttp8_parity14_examples*) continue;; esac
  s=$(stat -c %s "$f")
  [ "$s" -gt 94371840 ] && { echo "skip (>90 MB): $f"; continue; }
  [ $((size+s)) -gt 73400320 ] && flush
  batch+=("$f"); size=$((size+s))
done < <({ git ls-files -o -i --exclude-standard -- "$D"; git ls-files -o --exclude-standard -- "$D"; } | sort -u)
flush
echo "pushed $n files to origin/$BR"
