#!/usr/bin/env bash
RES=_work/scopus/campaign/results; CNAME=campaign-pensieve-runner
MAX=$((9*3600)); START=$(date +%s)
while :; do
  n=$(ls "$RES"/*.json 2>/dev/null | wc -l | tr -d ' ')
  alive=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -c "$CNAME")
  el=$(( $(date +%s) - START ))
  echo "[mon2 $(date +%H:%M:%S)] results=$n alive=$alive elapsed=${el}s"
  [ "$n" -ge 400 ] && { echo "[mon2] FULL 400 reached"; exit 0; }
  [ "$alive" -eq 0 ] && [ "$el" -gt 120 ] && { echo "[mon2] CONTAINER GONE n=$n"; exit 2; }
  [ "$el" -gt "$MAX" ] && { echo "[mon2] MAX n=$n"; exit 3; }
  sleep 600
done
