#!/bin/sh
# Machine 0 of RP10 (PREREG_RP10.md): every 20 minutes bring in the other machines' pushed rows and run
# `gate_rp10.py look`, which scores the next look only when all of its windows are there (else it changes nothing).
# Operational only. Stops this machine's RP10 processes and exits once a look is final.
#
#     setsid nohup sh pipeline/rp10_look_poller.sh > /dev/null 2>&1 < /dev/null &      # from the repository root
R=$(cd "$(dirname "$0")/.." && pwd)
OPS=$R/pipeline/p11_runs/rp10_ops/m0
LOG=$OPS/look_poller.log
BRANCH=$(git -C "$R" branch --show-current)
FINAL='"prereg": "RP10", "event": "result", "kind": "rp10", "look": [0-9]*, "final": true'
mkdir -p "$OPS"
while ! grep -q "$FINAL" "$R/pipeline/TEST_LOOKS.jsonl"; do
  sleep 1200
  echo "=== $(date -u +%FT%TZ)" >> "$LOG"
  ( flock 9; git -C "$R" pull -q --rebase --autostash origin "$BRANCH" ) 9> "$R/.git/rp10_git.lock" >> "$LOG" 2>&1
  ( cd "$R/abr_v2" && python ../pipeline/gate_rp10.py look ) >> "$LOG" 2>&1
done
python3 "$R/pipeline/rp10_kill.py" > /dev/null 2>&1
echo "$(date -u +%FT%TZ) machine 0 stopped: an RP10 look is final" >> "$OPS/interruptions.log"
