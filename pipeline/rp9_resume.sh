#!/bin/sh
# Resume RP9 (PREREG_RP9.md section 5) and keep it alive. Operational only: it never touches rows or looks.
# - starts the gate if it is not running (IP forwarding on for mahimahi, stale decider sockets removed);
# - restarts it when it has stopped before a final look, when the gate log shows a lane failure since the last start
#   (a hung mahimahi start-up times out a session; the lane dies and the gate stops collecting), or when no window has
#   been added for 75 minutes: every RP9 process is stopped first (pipeline/rp9_kill.py), and windows in flight replay
#   from scratch, as the protocol says;
# - logs every (re)start to pipeline/p9_runs/rp9_ops/interruptions.log for the report; gives up after 20 restarts.
#
#     setsid nohup sh pipeline/rp9_resume.sh > /dev/null 2>&1 < /dev/null &      # from the repository root
R=$(cd "$(dirname "$0")/.." && pwd)
OPS=$R/pipeline/p9_runs/rp9_ops
LOG=$OPS/gate_run.log
ROWS=$R/pipeline/p9_runs/sealed_rp9/rows.jsonl
mkdir -p "$OPS"
final() { grep -q '"prereg": "RP9", "event": "result", "kind": "rp9", "look": [0-9]*, "final": true' "$R/pipeline/TEST_LOOKS.jsonl"; }
rows() { [ -f "$ROWS" ] && wc -l < "$ROWS" || echo 0; }
running() { ps -eo args | grep -q "[g]ate_rp9.py run"; }
start() {
  python3 "$R/pipeline/rp9_kill.py" > /dev/null 2>&1
  sysctl -w net.ipv4.ip_forward=1 > /dev/null
  rm -f /tmp/rp9_decider*.sock
  echo "$(date -u +%FT%TZ) gate (re)started at $(rows) rows ($1)" >> "$OPS/interruptions.log"
  echo "=== start $(date -u +%FT%TZ) ($1)" >> "$LOG"
  cd "$R/abr_v2" && setsid nohup python ../pipeline/gate_rp9.py run --lanes 8 >> "$LOG" 2>&1 < /dev/null &
  last_rows=$(rows); last_t=$(date +%s)
}
final && { echo "RP9 already has a final look"; exit 0; }
n=0
if running; then last_rows=$(rows); last_t=$(date +%s); else start "resume script"; fi
while [ $n -lt 20 ]; do
  sleep 120
  final && exit 0
  now=$(rows)
  if [ "$now" != "$last_rows" ]; then last_rows=$now; last_t=$(date +%s); fi
  why=""
  running || why="gate not running"
  [ -z "$why" ] && awk '/^=== start/{b=""} {b=b $0 "\n"} END{printf "%s", b}' "$LOG" | grep -q "a lane process exited" && why="lane failure"
  [ -z "$why" ] && [ $(( $(date +%s) - last_t )) -gt 4500 ] && why="no new window for 75 min"
  if [ -n "$why" ]; then n=$((n + 1)); start "restart $n: $why"; fi
done
echo "$(date -u +%FT%TZ) 20 restarts; giving up" >> "$OPS/interruptions.log"
