#!/bin/bash
# Watchdog for scripts_run_v7_all.sh. Exits once every job has finished or died.
cd "$(dirname "$0")"
# state in files: macOS ships bash 3.2, which has no associative arrays
ST=artifacts/v7_pids
STALL_S=1200
while true; do
  now=$(date +%s); open=0
  {
    echo "heartbeat $(date '+%Y-%m-%d %H:%M:%S')"
    printf "%-9s %-8s %-9s %-7s %s\n" job state cpu_time log_age last_line
    while IFS='|' read -r name log done; do
      pid=$(cat artifacts/v7_pids/$name.pid 2>/dev/null)
      age=$(( now - $(stat -f %m "$log" 2>/dev/null || echo $now) ))
      last=$(grep -vE "Warning|warn" "$log" 2>/dev/null | tail -1 | cut -c1-90)
      if grep -qE "$done" "$log" 2>/dev/null; then state=DONE; cpu=-
      elif kill -0 "$pid" 2>/dev/null; then
        state=RUNNING; open=1
        # progress fingerprint: the CPU time of the job AND its worker processes; the parent
        # alone sits idle while its pool builds a dataset, which is not a stall
        kids=$(pgrep -P "$pid" | tr '\n' ' ')
        cpu=$(ps -o time= -p "$pid" $kids 2>/dev/null | tr -d ' ' | tr '\n' ',')
        prevcpu=$(cat $ST/$name.cpu 2>/dev/null); stamp=$(cat $ST/$name.stamp 2>/dev/null || echo $now)
        if [ "$prevcpu" != "$cpu" ]; then echo "$cpu" > $ST/$name.cpu; echo $now > $ST/$name.stamp
        elif [ $(( now - stamp )) -ge $STALL_S ]; then
          state=STALLED
          grep -q "^STALL $name" artifacts/v7_alerts.txt || \
            echo "STALL $name $(date '+%H:%M') cpu time frozen at $cpu for ${STALL_S}s" >> artifacts/v7_alerts.txt
        fi
      else
        state=DEAD; cpu=-
        if ! grep -q "^DEAD $name" artifacts/v7_alerts.txt; then
          { echo "DEAD $name $(date '+%H:%M') exited without '$done'"; tail -15 "$log"; echo; } >> artifacts/v7_alerts.txt
        fi
      fi
      printf "%-9s %-8s %-9s %-7s %s\n" "$name" "$state" "$(echo $cpu | cut -d, -f1)+$(( $(echo $cpu | tr -cd , | wc -c) - 1 ))w" "${age}s" "$last"
    done < artifacts/v7_pids/jobs.txt
  } > artifacts/v7_heartbeat.txt.tmp && mv artifacts/v7_heartbeat.txt.tmp artifacts/v7_heartbeat.txt
  [ $open -eq 0 ] && { echo "all jobs finished or dead at $(date '+%H:%M')" >> artifacts/v7_heartbeat.txt; exit 0; }
  sleep 60
done
