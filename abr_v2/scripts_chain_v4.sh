#!/bin/bash
# Chain everything that follows v4 training, so no step waits on a human.
#   wait for all three trainings -> collect baselines -> export ONNX -> evaluate
#   both substrates -> write the dual-substrate report.
set -u
cd "$(dirname "$0")"
PY="../.venv-ml/bin/python"
export PYTHONPATH=src
LOG=artifacts/v4_chain.log
: > "$LOG"

say() { echo "[chain $(date +%H:%M:%S)] $*" | tee -a "$LOG"; }

say "waiting for the three trainings"
while pgrep -f "scripts_train_v4" >/dev/null || pgrep -f "retrain_baselines" >/dev/null; do
  sleep 60
done
say "trainings finished"
tail -2 artifacts/v4_train.log >> "$LOG"
tail -2 artifacts/v4_comyco.log >> "$LOG"
tail -2 artifacts/v4_pensieve.log >> "$LOG"

# the roster loads the learned baselines from beside the model
for b in pensieve comyco; do
  [ -f "artifacts/v4/$b.pt" ] && say "$b checkpoint present"
done

say "exporting ONNX with the parity gate"
$PY -m abr.cli --artifacts artifacts/v4 export >> "$LOG" 2>&1 \
  && say "export OK" || say "export FAILED (browser campaign will be skipped)"

say "evaluating both substrates"
$PY scripts_report_both.py artifacts/v4 >> "$LOG" 2>&1 \
  && say "report written" || say "report FAILED"

say "done"
