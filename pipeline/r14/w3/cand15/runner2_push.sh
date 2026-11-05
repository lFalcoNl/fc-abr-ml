#!/bin/bash
# Push this runner's rows (append-only, resumable) to its own branch r14-w3-runner2-K (plain push; the branch is this runner's alone).
# usage: runner2_push.sh K [N=16]
cd "$(dirname "$0")"
K=$1; N=${2:-16}
B=${RUNNER_BRANCH:-r14-w3-runner2-$K}
if [ "$(git branch --show-current)" != "$B" ]; then git checkout -q -b $B; fi
n=0
for j in 0 1 2 3; do
  s=$((4*K+j))
  for f in runs/sel_v2/*.s${s}of${N}.jsonl runs/sel_v2ms/*.s${s}of${N}.jsonl runs/sel_v2k*/*.s${s}of${N}.jsonl runs/sel_v2imod*/*.s${s}of${N}.jsonl; do      # one file at a time: a pattern matching nothing must not abort the add
    [ -f "$f" ] && git add -f "$f" && n=$((n+1))
  done
done
echo "staged $n row files"
git commit -q -m "runner2-$K rows (shards $((4*K))..$((4*K+3)) of $N)" || true
for i in 1 2 3 4; do git push -q -u origin $B && break; sleep $((2**i)); done
git log --oneline -1
