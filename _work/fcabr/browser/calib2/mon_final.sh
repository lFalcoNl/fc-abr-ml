#!/usr/bin/env bash
RES=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/fcabr/browser/calib2/campaign_results
MAX=$((9*3600)); START=$(date +%s); sleep 300
while :; do
  # reserved held-out fcabr cells (seeds 13,37,71,91)
  n=$(ls "$RES"/R1_fcabr_*_seed13.json "$RES"/R1_fcabr_*_seed37.json "$RES"/R1_fcabr_*_seed71.json "$RES"/R1_fcabr_*_seed91.json 2>/dev/null | wc -l | tr -d ' ')
  drv=$(pgrep -f "run_campaign.sh" | head -1)
  el=$(( $(date +%s) - START ))
  echo "[fin $(date +%H:%M:%S)] reserved_fcabr=$n driver=${drv:-DEAD} el=${el}s"
  [ "$n" -ge 40 ] && { echo "[fin] RESERVED HELD-OUT DONE (40)"; exit 0; }
  [ -z "$drv" ] && { echo "[fin] DRIVER GONE n=$n"; exit 2; }
  [ "$el" -gt "$MAX" ] && { echo "[fin] MAX n=$n"; exit 3; }
  sleep 600
done
