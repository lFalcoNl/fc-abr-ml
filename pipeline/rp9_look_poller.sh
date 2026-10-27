#!/bin/sh
# Machine 0 of RP9 Amendment 3 (AMENDMENT_RP9_3.md): every 20 minutes bring in the other machines' pushed rows and run
# `gate_rp9.py look`, which scores the next look only when all of its windows are there (else it changes nothing).
# Operational only. Stops this machine's RP9 processes and exits once a look is final.
#
#     setsid nohup sh pipeline/rp9_look_poller.sh > /dev/null 2>&1 < /dev/null &      # from the repository root
R=$(cd "$(dirname "$0")/.." && pwd)
OPS=$R/pipeline/p9_runs/rp9_ops/m0
LOG=$OPS/look_poller.log
BRANCH=$(git -C "$R" branch --show-current)
FINAL='"prereg": "RP9", "event": "result", "kind": "rp9", "look": [0-9]*, "final": true'
mkdir -p "$OPS"
while ! grep -q "$FINAL" "$R/pipeline/TEST_LOOKS.jsonl"; do
  sleep 1200
  echo "=== $(date -u +%FT%TZ)" >> "$LOG"
  ( flock 9; git -C "$R" pull -q --rebase --autostash origin "$BRANCH" ) 9> "$R/.git/rp9_git.lock" >> "$LOG" 2>&1
  ( cd "$R/abr_v2" && python ../pipeline/gate_rp9.py look ) >> "$LOG" 2>&1
done
python3 "$R/pipeline/rp9_kill.py" > /dev/null 2>&1
echo "$(date -u +%FT%TZ) machine 0 stopped: an RP9 look is final" >> "$OPS/interruptions.log"
