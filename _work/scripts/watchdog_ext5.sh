#!/bin/bash
# Death-detector watchdog for the ext5 reserved-seed evidence extension.
# Every 3 min: if DONE -> exit. Re-arm caffeinate if dead. If the eval
# (runner process AND isolated container) is dead and not DONE, relaunch the
# runner DETACHED. Logs every check so the operator can see it acted.
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming || exit 1
WLOG=_work/logs/watchdog_ext5.log
DONE=_work/logs/eval_ext5.DONE
RUNNER=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/_work/scripts/run_ext5_eval.sh
mkdir -p _work/logs
echo "[$(date '+%F %T')] watchdog start (pid $$)" >> "$WLOG"
miss=0
while true; do
  if [ -f "$DONE" ]; then echo "[$(date '+%F %T')] DONE detected -> watchdog exit" >> "$WLOG"; break; fi
  pgrep -x caffeinate >/dev/null || { nohup caffeinate -dimsu > _work/logs/caffeinate_ext5.log 2>&1 </dev/null & disown; echo "[$(date '+%F %T')] re-armed caffeinate" >> "$WLOG"; }
  alive=$(ps aux | grep -E "run_ext5_eval" | grep -v grep | grep -v watchdog_ext5 | wc -l | tr -d ' ')
  cont=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -c "isolated")
  n=$(ls backend/heldout_isolated_ext/R1_*.json 2>/dev/null | wc -l | tr -d ' ')
  echo "[$(date '+%F %T')] alive_runner=$alive container=$cont ext_n=${n:-0}/160" >> "$WLOG"
  if [ "${alive:-0}" -eq 0 ] && [ "${cont:-0}" -eq 0 ]; then
    miss=$((miss+1))
    if [ "$miss" -ge 2 ]; then   # two consecutive dead checks (~6 min) before acting, to avoid startup races
      echo "[$(date '+%F %T')] *** EVAL DEAD with runs remaining -> RELAUNCH runner (detached) ***" >> "$WLOG"
      nohup bash "$RUNNER" >/dev/null 2>&1 </dev/null & disown
      miss=0
      sleep 120
    fi
  else
    miss=0
  fi
  sleep 180
done
