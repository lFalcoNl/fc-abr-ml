#!/bin/bash
# Score v6 the moment its training finishes: export, then both substrates.
set -u
cd "$(dirname "$0")"
PY="../.venv-ml/bin/python"
export PYTHONPATH=src
LOG=artifacts/v6_chain.log
: > "$LOG"
say() { echo "[chain-v6 $(date +%H:%M:%S)] $*" | tee -a "$LOG"; }

say "waiting for v6 training"
while true; do
  if pgrep -f "scripts_train_v6" >/dev/null; then
    sleep 60
  elif grep -q "SELECTED seed=" artifacts/v6_train.log 2>/dev/null; then
    break
  else
    say "ABORT: v6 stopped without a result; see artifacts/v6_train.log"
    exit 1
  fi
done
say "training finished"
tail -2 artifacts/v6_train.log >> "$LOG"

say "exporting ONNX through the parity gate"
$PY -m abr.cli --artifacts artifacts/v6 export >> "$LOG" 2>&1 \
  && say "export OK" || say "export FAILED"

say "scoring both substrates"
$PY scripts_report_both.py artifacts/v6 >> "$LOG" 2>&1 \
  && say "report written" || say "report FAILED"
say "done"
