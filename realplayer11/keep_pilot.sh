#!/bin/sh
# Keep an R11 pilot run going (realplayer11/pilot11.py is resumable), up to 20 restarts:
# - restart when the run exits without finishing (a lane failure), or when no window has been added for 30 minutes;
# - every restart first stops every process of the run (realplayer11/kill11.py); windows in flight replay.
#     setsid nohup sh realplayer11/keep_pilot.sh TAG ARGS... > /dev/null 2>&1 < /dev/null &      # from the repository root
TAG=$1; shift
R=$(cd "$(dirname "$0")/.." && pwd)
LOG=$R/realplayer11/runs/$TAG.log
ROWS=$R/realplayer11/runs/$TAG.jsonl
rows() { [ -f "$ROWS" ] && wc -l < "$ROWS" || echo 0; }
n=0
while [ $n -le 20 ]; do
  python3 "$R/realplayer11/kill11.py" > /dev/null 2>&1
  sysctl -w net.ipv4.ip_forward=1 > /dev/null
  rm -f /tmp/rp11_decider*.sock
  echo "=== start $(date -u +%FT%TZ) attempt $n at $(rows) rows" >> "$LOG"
  (cd "$R/abr_v2" && exec python ../realplayer11/pilot11.py --tag "$TAG" "$@") >> "$LOG" 2>&1 &
  pid=$!
  last=$(rows); t=$(date +%s)
  while kill -0 $pid 2> /dev/null; do
    sleep 60
    now=$(rows)
    if [ "$now" != "$last" ]; then last=$now; t=$(date +%s); fi
    if [ $(( $(date +%s) - t )) -gt 1800 ]; then
      echo "=== no new window for 30 min at $now rows: restarting" >> "$LOG"
      python3 "$R/realplayer11/kill11.py" > /dev/null 2>&1
      break
    fi
  done
  wait $pid 2> /dev/null
  rc=$?
  echo "=== exit $rc" >> "$LOG"
  [ $rc -eq 0 ] && grep -q "windows, .* s this run" "$LOG" && [ "$(tail -n 3 "$LOG" | grep -c 'windows, ')" -ge 1 ] && exit 0
  n=$((n + 1))
done
echo "=== 20 restarts: giving up" >> "$LOG"
