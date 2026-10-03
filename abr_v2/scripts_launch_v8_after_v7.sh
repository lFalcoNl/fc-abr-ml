#!/bin/bash
# Wait for both v7 runs, pick the horizon by the v7 rule (validation only), launch v8.
cd "$(dirname "$0")"
PY="../.venv-ml/bin/python"; export PYTHONPATH=src
LOG=artifacts/v8_launch.log; : > "$LOG"
until grep -q "\[v7\] saved" artifacts/v7_h10_train.log 2>/dev/null && grep -q "\[v7\] saved" artifacts/v7_h15_train.log 2>/dev/null; do
  grep -q "^DEAD v7" artifacts/v7_alerts.txt 2>/dev/null && { echo "ABORT: a v7 run died" >> "$LOG"; exit 1; }
  sleep 120
done
H=$($PY -c "
import json
q = {h: json.load(open(f'artifacts/v7_h{h}/train_meta.json'))['best_val_qoe'] for h in (10, 15)}
print(10 if q[10] >= q[15] - 0.01 else 15)")
echo "[v8 $(date +%H:%M)] v7 finished; horizon by the v7 rule: H=$H" >> "$LOG"
mkdir -p artifacts/v8
COLD_START=1 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 DAGGER_WORKERS=3 nohup $PY scripts_train_v7.py artifacts/v8 4 10 $H > artifacts/v8_train.log 2>&1 &
echo $! > artifacts/v7_pids/v8.pid
echo "v8|artifacts/v8_train.log|\[v7\] saved" >> artifacts/v7_pids/jobs.txt
echo "[v8 $(date +%H:%M)] launched pid $! (registered with the watchdog)" >> "$LOG"
