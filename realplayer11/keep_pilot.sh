#!/bin/sh
# Keep an R11 pilot run going (realplayer11/pilot11.py is resumable): restart after a lane failure, up to 10 times.
#     setsid nohup sh realplayer11/keep_pilot.sh TAG ARGS... > /dev/null 2>&1 < /dev/null &      # from the repository root
TAG=$1; shift
R=$(cd "$(dirname "$0")/.." && pwd)
LOG=$R/realplayer11/runs/$TAG.log
n=0
while [ $n -le 10 ]; do
  python3 "$R/pipeline/rp9_kill.py" > /dev/null 2>&1
  sysctl -w net.ipv4.ip_forward=1 > /dev/null
  rm -f /tmp/rp11_decider*.sock
  echo "=== start $(date -u +%FT%TZ) attempt $n" >> "$LOG"
  (cd "$R/abr_v2" && python ../realplayer11/pilot11.py --tag "$TAG" "$@") >> "$LOG" 2>&1
  rc=$?
  echo "=== exit $rc" >> "$LOG"
  [ $rc -eq 0 ] && exit 0
  n=$((n + 1))
done
