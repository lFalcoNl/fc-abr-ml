#!/bin/bash
# Push this runner's rows (append-only, resumable) to its own branch r14-w3-runner2-K (plain push; the branch is this runner's alone).
# usage: runner2_push.sh K [N=16]
cd "$(dirname "$0")"
K=$1; N=${2:-16}
B=r14-w3-runner2-$K
if [ "$(git branch --show-current)" != "$B" ]; then git checkout -q -b $B; fi
for j in 0 1 2 3; do
  s=$((4*K+j))
  git add -f runs/sel_v2/*.s${s}of${N}.jsonl runs/sel_v2ms/*.s${s}of${N}.jsonl 2>/dev/null
done
git commit -q -m "runner2-$K rows (shards $((4*K))..$((4*K+3)) of $N)" || true
for i in 1 2 3 4; do git push -q -u origin $B && break; sleep $((2**i)); done
