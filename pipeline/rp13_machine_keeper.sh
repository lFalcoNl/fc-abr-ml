#!/bin/sh
# Keep machine K's part of the R13 browser test running (PREREG_R13.md). Operational only, like rp10_machine_keeper.sh:
# - starts `gate_r13.py shard --machine K` if it is not running (IP forwarding on, stale decider sockets removed);
# - restarts it when it stopped without finishing, or when no window has been added for 45 minutes; every RP13 process
#   is stopped first (rp13_kill.py), windows in flight replay. While the week is still being built (no
#   datasets/puffer/windows6_rp13.npz yet; the first build takes about an hour) the limit is 3 hours instead, and
#   the 45 minutes count from when the week appears (a window takes about 25 minutes on a lane);
# - every 20 minutes reads the pushed TEST_LOOKS.jsonl and stops everything once the RP13 analysis is recorded;
# - exits when the machine has played all its windows; logs every (re)start to p13_runs/rp13_ops/mK/interruptions.log.
#
#     setsid nohup sh pipeline/rp13_machine_keeper.sh K > /dev/null 2>&1 < /dev/null &      # from the repository root
K=$1
[ -n "$K" ] || { echo "usage: rp13_machine_keeper.sh MACHINE"; exit 2; }
R=$(cd "$(dirname "$0")/.." && pwd)
OPS=$R/pipeline/p13_runs/rp13_ops/m$K
LOG=$OPS/gate_run.log
ROWS=$R/pipeline/p13_runs/sealed_rp13/rows.jsonl
WEEK=$R/datasets/puffer/windows6_rp13.npz
BRANCH=$(git -C "$R" branch --show-current)
FINAL='"prereg": "PREREG_R13", "event": "result", "kind": "rp13", "final": true'
mkdir -p "$OPS"
final() { grep -q "$FINAL" "$R/pipeline/TEST_LOOKS.jsonl" || git -C "$R" show "origin/$BRANCH:pipeline/TEST_LOOKS.jsonl" 2>/dev/null | grep -q "$FINAL"; }
rows() { [ -f "$ROWS" ] && wc -l < "$ROWS" || echo 0; }
running() { ps -eo args | grep -q "[g]ate_r13.py shard"; }
last_exit() { grep "^=== exit" "$LOG" | tail -n 1; }
start() {
  python3 "$R/pipeline/rp13_kill.py" > /dev/null 2>&1
  sysctl -w net.ipv4.ip_forward=1 > /dev/null
  rm -f /tmp/rp13_decider*.sock
  echo "$(date -u +%FT%TZ) machine $K gate shard (re)started at $(rows) rows ($1)" >> "$OPS/interruptions.log"
  echo "=== start $(date -u +%FT%TZ) ($1)" >> "$LOG"
  setsid nohup sh -c "cd '$R/abr_v2' && python ../pipeline/gate_r13.py shard --machine $K --lanes 8; echo \"=== exit \$?\"" \
    >> "$LOG" 2>&1 < /dev/null &
  last_rows=$(rows); last_t=$(date +%s)
}
final && { echo "RP13 already has its final analysis"; exit 0; }
n=0; tick=0; built=0; [ -f "$WEEK" ] && built=1
if running; then last_rows=$(rows); last_t=$(date +%s); else start "keeper start"; fi
while [ $n -lt 30 ]; do
  sleep 120
  tick=$((tick + 1))
  [ $((tick % 10)) -eq 0 ] && git -C "$R" fetch -q origin "$BRANCH" 2>/dev/null
  if final; then
    python3 "$R/pipeline/rp13_kill.py" > /dev/null 2>&1
    echo "$(date -u +%FT%TZ) machine $K stopped: the RP13 analysis is recorded" >> "$OPS/interruptions.log"
    exit 0
  fi
  now=$(rows)
  if [ "$now" != "$last_rows" ]; then last_rows=$now; last_t=$(date +%s); fi
  why=""
  if ! running; then
    if [ "$(last_exit)" = "=== exit 0" ]; then
      echo "$(date -u +%FT%TZ) machine $K finished its windows at $(rows) rows" >> "$OPS/interruptions.log"
      exit 0
    fi
    why="shard not running ($(last_exit))"
  fi
  [ -z "$why" ] && awk '/^=== start/{b=""} {b=b $0 "\n"} END{printf "%s", b}' "$LOG" | grep -q "a lane process exited\|lane process exited" && why="lane failure"
  if [ $built = 0 ] && [ -f "$WEEK" ]; then built=1; last_t=$(date +%s); fi
  limit=2700; [ $built = 1 ] || limit=10800
  [ -z "$why" ] && [ $(( $(date +%s) - last_t )) -gt $limit ] && why="no new window for $((limit / 60)) min"
  if [ -n "$why" ]; then n=$((n + 1)); start "restart $n: $why"; fi
done
echo "$(date -u +%FT%TZ) machine $K: 30 restarts; giving up" >> "$OPS/interruptions.log"
