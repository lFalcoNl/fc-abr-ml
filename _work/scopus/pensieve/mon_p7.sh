#!/usr/bin/env bash
CK=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scopus/pensieve/actor_mu16.pt
LOG=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scopus/pensieve/train_mu16.log
MAX=$((3*3600)); START=$(date +%s); sleep 300
while :; do
  el=$(( $(date +%s) - START ))
  grep -qiE "Traceback|Error:|Killed|nan" "$LOG" 2>/dev/null && { echo "[p7] ПОМИЛКА"; exit 2; }
  if ! pgrep -f "train.py.*actor_mu16" >/dev/null 2>&1; then
     [ -f "$CK" ] && { echo "[p7] ЗАВЕРШЕНО (actor_mu16.pt готовий)"; exit 0; } || { echo "[p7] ПРОЦЕС ЗНИК без чекпойнта"; exit 3; }
  fi
  [ "$el" -gt "$MAX" ] && { echo "[p7] MAX"; exit 4; }
  echo "[p7 $(date +%H:%M:%S)] тренується, $(tail -1 "$LOG" 2>/dev/null|cut -c1-70), el=${el}s"
  sleep 480
done
