#!/usr/bin/env bash
# usage: pull_outputs.sh K [K ...]   copy the outputs that runner branches r14-w3-runner-K pushed into this clone's out/ tree
# (read-only for those branches; nothing is committed here).
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
for k in "$@"; do
  git fetch -q origin "r14-w3-runner-$k"
  git ls-tree -r --name-only FETCH_HEAD -- pipeline/r14/w3/retrain/out | while read -r f; do
    mkdir -p "$(dirname "$f")"; git show "FETCH_HEAD:$f" > "$f"
  done
  echo "pulled runner $k"
done
