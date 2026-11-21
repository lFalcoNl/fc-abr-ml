#!/usr/bin/env bash
D=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/fcabr/browser/calib2/smoke
MAX=1500; START=$(date +%s)
while :; do
  n=$(ls "$D"/R1_fcabr_*seed8*.json 2>/dev/null | grep -v fcabr_dec | wc -l | tr -d ' ')
  a=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -c fcabr)
  el=$(( $(date +%s) - START ))
  echo "[s2 $(date +%H:%M:%S)] smoke=$n alive=$a el=${el}s"
  [ "$n" -ge 4 ] && { echo "[s2] DONE"; exit 0; }
  [ "$a" -eq 0 ] && [ "$el" -gt 150 ] && { echo "[s2] GONE n=$n"; exit 2; }
  [ "$el" -gt "$MAX" ] && { echo "[s2] MAX n=$n"; exit 3; }
  sleep 60
done
