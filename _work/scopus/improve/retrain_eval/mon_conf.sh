#!/usr/bin/env bash
RES=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scopus/improve/retrain_eval/results
MAX=$((6*3600)); START=$(date +%s); sleep 300
while :; do
  n=$(ls "$RES"/R1_advanced_improved_*.json 2>/dev/null | wc -l | tr -d ' ')
  a=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -c retrain-eval)
  el=$(( $(date +%s) - START ))
  echo "[monC $(date +%H:%M:%S)] adv_improved=$n alive=$a el=${el}s"
  [ "$n" -ge 40 ] && { echo "[monC] 4-SEED MILESTONE (40)"; exit 0; }
  [ "$a" -eq 0 ] && [ "$n" -lt 40 ] && { echo "[monC] CONTAINER GONE early n=$n"; exit 2; }
  [ "$el" -gt "$MAX" ] && { echo "[monC] MAX n=$n"; exit 3; }
  sleep 600
done
