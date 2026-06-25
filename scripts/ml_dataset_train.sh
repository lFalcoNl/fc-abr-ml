#!/usr/bin/env bash
# Rebuild dataset from BOTH teacher dirs (synthetic + real) with the sanctioned mixed-suite
# override (intentional synthetic+real TRAINING mix), then train on CPU. Reuses teachers
# already generated (backend/teacher_results 1260 + backend/teacher_results_real 945).
set -Eeuo pipefail
ROOT=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming
cd "$ROOT"
PY="$ROOT/ml/.venv/bin/python"
export TRAIN_DEVICE=cpu TORCH_NUM_THREADS=6 OMP_NUM_THREADS=6 MKL_NUM_THREADS=6
export ALLOW_MIXED_BENCHMARK_SUITES=1
log(){ printf '\n[%s] === %s ===\n' "$(date '+%H:%M:%S')" "$*"; }

log "STAGE B: build dataset (synthetic + real teachers, 8-rung)"
( cd "$ROOT/ml" && ALLOW_MIXED_BENCHMARK_SUITES=1 \
  RESULTS_DIRS="../backend/teacher_results,../backend/teacher_results_real" "$PY" dataset_builder.py )
echo "  abr_dataset.npz: $(stat -f '%Sm' ml/abr_dataset.npz) ($(du -h ml/abr_dataset.npz|cut -f1))"
"$PY" - <<'PY'
import numpy as np
d=np.load("ml/abr_dataset.npz")
print("  action_scores shape:", d['action_scores'].shape, "| actions range:", int(d['actions'].min()),"..",int(d['actions'].max()))
PY

log "STAGE C: train (cpu, 6 threads, epochs 70 patience 12)"
( cd "$ROOT/ml" && TRAIN_DEVICE=cpu EPOCHS=70 MINIBATCH=1024 PATIENCE=12 PPO_UPDATES=2 "$PY" train_models.py )

log "DONE — 8-rung model trained on synthetic + real."
