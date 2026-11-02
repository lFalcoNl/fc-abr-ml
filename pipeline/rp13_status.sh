#!/bin/sh
# Coordinator status for the RP13 browser test under Amendment RP13-1 (60 workers; the coordinator plays nothing).
# Counts only: it never prints a row's content. Usage: sh pipeline/rp13_status.sh   (from any directory)
R=$(cd "$(dirname "$0")/.." && pwd)
cd "$R" || exit 1
echo "UTC $(date -u +%FT%TZ)   UTC+2 $(TZ=Etc/GMT-2 date '+%F %T')"
echo "origin: $(git remote get-url origin)   branch: $(git branch --show-current)   HEAD: $(git rev-parse --short HEAD)"
git fetch -q origin main 2>/dev/null || echo "WARNING: git fetch origin main failed"
echo "origin/main: $(git log origin/main --oneline -1 | cut -c1-90)"
M=$(grep '^MACHINES' pipeline/gate_r13.py | sed 's/[^0-9]*\([0-9]*\).*/\1/')
total=0; present=0; missing=""; counts=""
k=0
while [ "$k" -lt "$M" ]; do
  f=pipeline/p13_runs/sealed_rp13/shards/m$k.jsonl
  if git cat-file -e "origin/main:$f" 2>/dev/null; then
    n=$(git show "origin/main:$f" | wc -l | tr -d ' ')
    present=$((present + 1)); total=$((total + n)); counts="$counts m$k=$n"
  else
    missing="$missing $k"
  fi
  k=$((k + 1))
done
echo "windows pushed: $total / 6000   shards: $present / $M"
echo "rows per shard:$counts"
echo "workers without a shard yet:$missing"
echo "final RP13 result on origin/main: $(git show origin/main:pipeline/TEST_LOOKS.jsonl 2>/dev/null | grep -c '"kind": "rp13", "final": true')"
echo "poller processes: $(ps -eo args | grep -c '[r]p13_final_poller')   keeper/shard processes here (must be 0): $(ps -eo args | grep -c '[r]p13_machine_keeper\|[g]ate_r13.py shard')"
echo "disk: $(df -h / | tail -1 | awk '{print $4" free, "$5" used"}')"
[ -f pipeline/p13_runs/rp13_ops/m0/final_poller.log ] && echo "poller log tail: $(tail -n 2 pipeline/p13_runs/rp13_ops/m0/final_poller.log | tr '\n' ' ' | cut -c1-200)"
for j in /root/.claude/projects/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/subagents/workflows/wf_*/journal.jsonl; do
  [ -f "$j" ] || continue
  echo "workflow $(basename "$(dirname "$j")"): $(wc -l < "$j" | tr -d ' ') journal lines; last: $(tail -n 1 "$j" | cut -c1-180)"
done
