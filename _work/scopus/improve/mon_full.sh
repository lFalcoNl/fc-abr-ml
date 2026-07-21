#!/usr/bin/env bash
RES=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scopus/improve/results
CN=improve-improved-runner; MAX=$((5*3600)); START=$(date +%s)
while :; do
  n=$(ls "$RES"/*.json 2>/dev/null | wc -l | tr -d ' ')
  a=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -c "$CN")
  el=$(( $(date +%s) - START ))
  echo "[monF $(date +%H:%M:%S)] results=$n alive=$a el=${el}s"
  [ "$n" -ge 80 ] && { echo "[monF] DONE 80"; exit 0; }
  [ "$a" -eq 0 ] && [ "$el" -gt 180 ] && { echo "[monF] CONTAINER GONE n=$n"; exit 2; }
  [ "$el" -gt "$MAX" ] && { echo "[monF] MAX n=$n"; exit 3; }
  sleep 600
done
