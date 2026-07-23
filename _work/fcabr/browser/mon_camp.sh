#!/usr/bin/env bash
RES=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/fcabr/browser/results
MAX=$((10*3600)); START=$(date +%s); sleep 600
while :; do
  n=$(ls "$RES"/R1_fcabr_*.json 2>/dev/null | wc -l | tr -d ' ')
  a=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -c fcabr)
  el=$(( $(date +%s) - START ))
  echo "[camp $(date +%H:%M:%S)] fcabr=$n alive=$a el=${el}s"
  [ "$n" -ge 40 ] && { echo "[camp] DEV-4 MILESTONE (40 fcabr)"; exit 0; }
  [ "$a" -eq 0 ] && [ "$n" -lt 40 ] && { echo "[camp] CONTAINER GONE n=$n"; exit 2; }
  [ "$el" -gt "$MAX" ] && { echo "[camp] MAX n=$n"; exit 3; }
  sleep 600
done
