#!/usr/bin/env bash
# Continuation after fixing the 8-rung dataset_builder bug. Reuses the fresh synthetic
# teachers (backend/teacher_results); generates real teachers into a SEPARATE dir; builds
# the dataset from BOTH via RESULTS_DIRS; trains on CPU (6 threads). Fail-fast (set -e),
# except the optional real-teacher step.
set -Eeuo pipefail
ROOT=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming
cd "$ROOT"
PY="$ROOT/ml/.venv/bin/python"
GEN=backend/experiments/traces/generated
export TRAIN_DEVICE=cpu TORCH_NUM_THREADS=6 OMP_NUM_THREADS=6 MKL_NUM_THREADS=6
export EPOCHS=70 MINIBATCH=1024 PATIENCE=12 PPO_UPDATES=2
log(){ printf '\n[%s] === %s ===\n' "$(date '+%H:%M:%S')" "$*"; }

RESULTS_DIRS_VAL="../backend/teacher_results"

log "STAGE A: real teacher-gen -> backend/teacher_results_real (separate dir)"
REAL=$(ls -d $GEN/real_*/ 2>/dev/null | xargs -n1 basename | paste -sd, -)
if [ -n "$REAL" ]; then
  if "$PY" ml/generate_teacher_trajectories.py --traces-root "$GEN" \
       --output-dir backend/teacher_results_real --profiles "$REAL" --seeds 901 --clean; then
    RESULTS_DIRS_VAL="../backend/teacher_results,../backend/teacher_results_real"
  else
    echo "  WARN: real teacher-gen failed; training on synthetic teachers only"
  fi
fi
echo "  synthetic teachers: $(ls backend/teacher_results/teacher_*.json 2>/dev/null|wc -l|tr -d ' '), real teachers: $(ls backend/teacher_results_real/teacher_*.json 2>/dev/null|wc -l|tr -d ' ')"
echo "  RESULTS_DIRS=$RESULTS_DIRS_VAL"

log "STAGE B: build dataset (8-rung action space, corrected features)"
( cd "$ROOT/ml" && RESULTS_DIRS="$RESULTS_DIRS_VAL" "$PY" dataset_builder.py )
echo "  abr_dataset.npz: $(stat -f '%Sm' ml/abr_dataset.npz) ($(du -h ml/abr_dataset.npz|cut -f1))"

log "STAGE C: train (cpu, 6 threads, epochs=$EPOCHS patience=$PATIENCE)"
( cd "$ROOT/ml" && TRAIN_DEVICE=cpu EPOCHS=70 MINIBATCH=1024 PATIENCE=12 PPO_UPDATES=2 "$PY" train_models.py )

log "DONE — 8-rung model trained. Next: freeze + held-out eval."
