#!/usr/bin/env bash
RES=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/fcabr/browser/results
MAX=$((11*3600)); START=$(date +%s); sleep 300
while :; do
  n=$(ls "$RES"/R1_fcabr_*.json 2>/dev/null | wc -l | tr -d ' ')
  drv=$(pgrep -f "run_paired_campaign.sh" | head -1)
  el=$(( $(date +%s) - START ))
  echo "[c2 $(date +%H:%M:%S)] fcabr=$n driver=${drv:-DEAD} el=${el}s"
  [ "$n" -ge 40 ] && { echo "[c2] DEV-4 (40 fcabr)"; exit 0; }
  # only declare failure if the DRIVER process itself is gone (tolerates inter-cell container gaps)
  [ -z "$drv" ] && { echo "[c2] DRIVER GONE n=$n"; exit 2; }
  [ "$el" -gt "$MAX" ] && { echo "[c2] MAX n=$n"; exit 3; }
  sleep 600
done
