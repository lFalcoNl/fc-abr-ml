#!/usr/bin/env bash
# Exit 0 when the 4 held-out seed-8 smoke fcabr results are present; guards on stall.
D=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/fcabr/browser/calib2/smoke
MAX=2400; START=$(date +%s)
while :; do
  n=$(ls "$D"/R1_fcabr_office_wifi_easy_seed8.json "$D"/R1_fcabr_stable_wifi_easy_seed8.json "$D"/R1_fcabr_lte_5g_handover_seed8.json "$D"/R1_fcabr_starlink_obstruction_cluster_seed8.json 2>/dev/null | wc -l | tr -d ' ')
  a=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -c fcabr)
  el=$(( $(date +%s) - START ))
  echo "[gate $(date +%H:%M:%S)] smoke_done=$n/4 container_alive=$a el=${el}s"
  [ "$n" -ge 4 ] && { echo "[gate] SMOKE(seed8) DONE"; exit 0; }
  [ "$el" -gt "$MAX" ] && { echo "[gate] TIMEOUT n=$n"; exit 3; }
  sleep 60
done
