#!/usr/bin/env bash
LOG=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scopus/improve/retrain/retrain2.log
MAX=$((4*3600)); START=$(date +%s); sleep 180
while :; do
  el=$(( $(date +%s) - START ))
  grep -qiE "RETRAIN COMPLETE" "$LOG" 2>/dev/null && { echo "[tm2] COMPLETE"; exit 0; }
  grep -qiE "dataset rebuild failed|training failed|Traceback|contaminat.*present|Aborting" "$LOG" 2>/dev/null && { echo "[tm2] FAIL"; exit 2; }
  if ! pgrep -f "retrain_env.sh|train_models.py|dataset_builder.py" >/dev/null 2>&1; then
     sleep 20
     pgrep -f "retrain_env.sh|train_models.py|dataset_builder.py" >/dev/null 2>&1 || { echo "[tm2] PROC GONE"; exit 3; }
  fi
  [ "$el" -gt "$MAX" ] && { echo "[tm2] MAX"; exit 4; }
  echo "[tm2 $(date +%H:%M:%S)] el=${el}s | $(tail -1 "$LOG" 2>/dev/null | cut -c1-80)"
  sleep 480
done
