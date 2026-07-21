#!/usr/bin/env bash
LOG=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scopus/improve/retrain/retrain.log
MAX=$((4*3600)); START=$(date +%s)
sleep 120
while :; do
  el=$(( $(date +%s) - START ))
  # completion / failure markers
  if grep -qiE "parity.*(pass|ok)|RETRAIN COMPLETE|export.*(done|complete|ok)|DONE\b" "$LOG" 2>/dev/null; then
     echo "[trainmon] COMPLETE marker found"; exit 0; fi
  if grep -qiE "Traceback|GATE A .*(FAIL|REJECT)|precondition.*fail|Error:|No such file" "$LOG" 2>/dev/null; then
     echo "[trainmon] FAILURE marker found"; exit 2; fi
  # process alive?
  if ! pgrep -f "retrain_env.sh|train_models.py|dataset_builder" >/dev/null 2>&1; then
     # process gone; give it a moment then decide by log tail
     sleep 15
     if ! pgrep -f "retrain_env.sh|train_models.py|dataset_builder" >/dev/null 2>&1; then
        echo "[trainmon] PROCESS GONE (check log)"; exit 3; fi
  fi
  [ "$el" -gt "$MAX" ] && { echo "[trainmon] MAX"; exit 4; }
  echo "[trainmon $(date +%H:%M:%S)] alive, el=${el}s, tail:"; tail -1 "$LOG" 2>/dev/null
  sleep 480
done
