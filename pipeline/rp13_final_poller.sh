#!/bin/sh
# Machine 0 of the R13 browser test (PREREG_R13.md): every 20 minutes bring in the other machines' pushed rows and run
# `gate_r13.py final`, which scores the one analysis only when all 6000 windows are there (else it changes nothing).
# Operational only. Stops this machine's RP13 processes and exits once the analysis is recorded.
#
#     setsid nohup sh pipeline/rp13_final_poller.sh > /dev/null 2>&1 < /dev/null &      # from the repository root
R=$(cd "$(dirname "$0")/.." && pwd)
OPS=$R/pipeline/p13_runs/rp13_ops/m0
LOG=$OPS/final_poller.log
BRANCH=$(git -C "$R" branch --show-current)
FINAL='"prereg": "PREREG_R13", "event": "result", "kind": "rp13", "final": true'
mkdir -p "$OPS"
while ! grep -q "$FINAL" "$R/pipeline/TEST_LOOKS.jsonl"; do
  sleep 1200
  echo "=== $(date -u +%FT%TZ)" >> "$LOG"
  ( flock 9; git -C "$R" pull -q --rebase --autostash origin "$BRANCH" ) 9> "$R/.git/r13_git.lock" >> "$LOG" 2>&1
  ( cd "$R/abr_v2" && python ../pipeline/gate_r13.py final ) >> "$LOG" 2>&1
done
python3 "$R/pipeline/rp13_kill.py" > /dev/null 2>&1
echo "$(date -u +%FT%TZ) machine 0 stopped: the RP13 analysis is recorded" >> "$OPS/interruptions.log"
