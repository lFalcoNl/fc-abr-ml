#!/usr/bin/env bash
D=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/fcabr/browser/calib/smoke
MAX=1800; START=$(date +%s)
while :; do
  n=$(ls "$D"/R1_fcabr_*office*seed8*.json "$D"/R1_fcabr_*stable*seed8*.json "$D"/R1_fcabr_*lte*seed8*.json "$D"/R1_fcabr_*starlink*seed8*.json 2>/dev/null | grep -v fcabr_dec | wc -l | tr -d ' ')
  a=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -c fcabr)
  el=$(( $(date +%s) - START ))
  echo "[sm $(date +%H:%M:%S)] smoke=$n alive=$a el=${el}s"
  [ "$n" -ge 4 ] && { echo "[sm] SMOKE DONE"; exit 0; }
  [ "$a" -eq 0 ] && [ "$el" -gt 120 ] && { echo "[sm] CONTAINER GONE n=$n"; exit 2; }
  [ "$el" -gt "$MAX" ] && { echo "[sm] MAX n=$n"; exit 3; }
  sleep 90
done
