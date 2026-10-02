#!/bin/bash
# Catch a silent death instead of waiting on it forever.
#
# The chain waits for three trainings to exit. If one dies without writing
# anything, the chain blocks indefinitely and the pipeline stalls with no
# signal. This watches each job's PID and its log mtime and records, in one
# file, whether each is alive, quiet, or gone.
#
# "Quiet" is not failure: training/loop.py had no logging at all, so a healthy
# 60-epoch run looked identical to a hang for over an hour. The watchdog
# therefore reports BOTH liveness and staleness, and only a dead PID with
# unfinished work is an alarm.
set -u
cd "$(dirname "$0")"
STATE=artifacts/watchdog.txt
STALE_WARN=${STALE_WARN:-1800}     # seconds of log silence worth noting

now() { date +%s; }
age_of() { local f=$1; [ -f "$f" ] && echo $(( $(now) - $(stat -f %m "$f") )) || echo -1; }

while true; do
  {
    echo "watchdog $(date '+%F %H:%M:%S')"
    any_alive=0
    for job in "scripts_train_v4:v4_train" \
               "retrain_baselines.py pensieve:v4_pensieve" \
               "retrain_baselines.py comyco:v4_comyco"; do
      pat=${job%%:*}; log=artifacts/${job##*:}.log
      pid=$(pgrep -f "$pat" | head -1)
      age=$(age_of "$log")
      if [ -n "$pid" ]; then
        any_alive=1
        cpu=$(ps -o %cpu= -p "$pid" | tr -d ' ')
        state="ALIVE pid=$pid cpu=${cpu}%"
        [ "$age" -gt "$STALE_WARN" ] && state="$state QUIET(${age}s)"
      elif grep -qE "SELECTED|best_epoch=" "$log" 2>/dev/null; then
        state="FINISHED"
      else
        state="DEAD-WITHOUT-RESULT  <-- investigate $log"
      fi
      printf "  %-14s %s\n" "${job##*:}" "$state"
    done
    [ "$any_alive" -eq 0 ] && echo "  all jobs stopped"
  } > "$STATE".tmp 2>&1
  mv "$STATE".tmp "$STATE"
  pgrep -f "scripts_train_v4|retrain_baselines" >/dev/null || break
  sleep 60
done
