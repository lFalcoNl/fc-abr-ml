#!/usr/bin/env bash
# Wakes the session at the 200-file (4-seed) milestone, or if the container dies.
RES=_work/scopus/campaign/results
CNAME=campaign-pensieve-runner
MAX=$((9*3600)); START=$(date +%s)
while :; do
  n=$(ls "$RES"/*.json 2>/dev/null | wc -l | tr -d ' ')
  alive=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -c "$CNAME")
  now=$(date +%s); el=$((now-START))
  echo "[mon $(date +%H:%M:%S)] results=$n alive=$alive elapsed=${el}s"
  # milestone: 200 files (4 seeds x 10 scenarios x 5 controllers)
  if [ "$n" -ge 200 ]; then echo "[mon] MILESTONE 200 files reached"; exit 0; fi
  # container died before milestone
  if [ "$alive" -eq 0 ] && [ "$el" -gt 120 ]; then echo "[mon] CONTAINER GONE (n=$n)"; exit 2; fi
  if [ "$el" -gt "$MAX" ]; then echo "[mon] MAX runtime hit (n=$n)"; exit 3; fi
  sleep 600
done
