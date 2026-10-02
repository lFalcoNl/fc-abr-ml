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
# A job that dies without writing a result must not block this forever. Each loop
# checks liveness AND whether a stopped job left a result; a stopped job with no
# result aborts the chain with a message instead of waiting on a corpse.
while true; do
  alive=0
  for job in "scripts_train_v4:v4_train:best_epoch=" \
             "retrain_baselines.py pensieve:v4_pensieve:SELECTED" \
             "retrain_baselines.py comyco:v4_comyco:SELECTED"; do
    pat=${job%%:*}; rest=${job#*:}; name=${rest%%:*}; token=${rest##*:}
    if pgrep -f "$pat" >/dev/null; then
      alive=1
    elif ! grep -q "$token" "artifacts/$name.log" 2>/dev/null; then
      say "ABORT: $name stopped without a result; see artifacts/$name.log"
      exit 1
    fi
  done
  [ "$alive" -eq 0 ] && break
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
