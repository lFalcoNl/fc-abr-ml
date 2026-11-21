#!/bin/sh
# Keep machine K's part of RP9 running (Amendment 3; AMENDMENT_RP9_3.md). Operational only, like rp9_resume.sh:
# - starts `gate_rp9.py shard --machine K` if it is not running (IP forwarding on, stale decider sockets removed);
# - restarts it when it stopped without finishing, when its log shows a lane failure since the last start, or when no
#   window has been added for 75 minutes; every RP9 process is stopped first (rp9_kill.py), windows in flight replay;
# - every 20 minutes reads the pushed TEST_LOOKS.jsonl and stops everything once any RP9 look is final;
# - exits when the machine has played all its windows; logs every (re)start to rp9_ops/mK/interruptions.log.
#
#     setsid nohup sh pipeline/rp9_machine_keeper.sh K > /dev/null 2>&1 < /dev/null &      # from the repository root
K=$1
[ -n "$K" ] || { echo "usage: rp9_machine_keeper.sh MACHINE"; exit 2; }
R=$(cd "$(dirname "$0")/.." && pwd)
OPS=$R/pipeline/p9_runs/rp9_ops/m$K
LOG=$OPS/gate_run.log
ROWS=$R/pipeline/p9_runs/sealed_rp9/rows.jsonl
BRANCH=$(git -C "$R" branch --show-current)
FINAL='"prereg": "RP9", "event": "result", "kind": "rp9", "look": [0-9]*, "final": true'
mkdir -p "$OPS"
final() { grep -q "$FINAL" "$R/pipeline/TEST_LOOKS.jsonl" || git -C "$R" show "origin/$BRANCH:pipeline/TEST_LOOKS.jsonl" 2>/dev/null | grep -q "$FINAL"; }
rows() { [ -f "$ROWS" ] && wc -l < "$ROWS" || echo 0; }
running() { ps -eo args | grep -q "[g]ate_rp9.py shard"; }
last_exit() { grep "^=== exit" "$LOG" | tail -n 1; }
start() {
  python3 "$R/pipeline/rp9_kill.py" > /dev/null 2>&1
  sysctl -w net.ipv4.ip_forward=1 > /dev/null
  rm -f /tmp/rp9_decider*.sock
  echo "$(date -u +%FT%TZ) machine $K gate shard (re)started at $(rows) rows ($1)" >> "$OPS/interruptions.log"
  echo "=== start $(date -u +%FT%TZ) ($1)" >> "$LOG"
  setsid nohup sh -c "cd '$R/abr_v2' && python ../pipeline/gate_rp9.py shard --machine $K --lanes 8; echo \"=== exit \$?\"" \
    >> "$LOG" 2>&1 < /dev/null &
  last_rows=$(rows); last_t=$(date +%s)
}
final && { echo "RP9 already has a final look"; exit 0; }
n=0; tick=0
if running; then last_rows=$(rows); last_t=$(date +%s); else start "keeper start"; fi
while [ $n -lt 20 ]; do
  sleep 120
  tick=$((tick + 1))
  [ $((tick % 10)) -eq 0 ] && git -C "$R" fetch -q origin "$BRANCH" 2>/dev/null
  if final; then
    python3 "$R/pipeline/rp9_kill.py" > /dev/null 2>&1
    echo "$(date -u +%FT%TZ) machine $K stopped: an RP9 look is final" >> "$OPS/interruptions.log"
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
  [ -z "$why" ] && awk '/^=== start/{b=""} {b=b $0 "\n"} END{printf "%s", b}' "$LOG" | grep -q "a lane process exited" && why="lane failure"
  [ -z "$why" ] && [ $(( $(date +%s) - last_t )) -gt 4500 ] && why="no new window for 75 min"
  if [ -n "$why" ]; then n=$((n + 1)); start "restart $n: $why"; fi
done
echo "$(date -u +%FT%TZ) machine $K: 20 restarts; giving up" >> "$OPS/interruptions.log"
