#!/usr/bin/env bash
set -u
BASE=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/fcabr/browser/calib2
echo "[both] === HELD-OUT GATE: seed 8 -> smoke/ ==="
CAL_OUT="$BASE/smoke" CAL_SEEDS="8" CAL_TAG="calib2_smoke" bash "$BASE/run_calib2.sh"
echo "[both] === TRAINING CONFIRM: seed 7 -> train_confirm/ ==="
CAL_OUT="$BASE/train_confirm" CAL_SEEDS="7" CAL_TAG="calib2_train" bash "$BASE/run_calib2.sh"
echo "[both] ALL DONE $(date '+%F %H:%M:%S')"
