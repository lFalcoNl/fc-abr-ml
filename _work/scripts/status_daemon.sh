#!/bin/bash
# Global status daemon: snapshots ALL project background processes every 30 min
# to _work/logs/status_report.log. Detached; stop by: touch _work/logs/status_daemon.STOP
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming || exit 1
L=_work/logs/status_report.log
echo "[$(date '+%F %T')] status daemon started (pid $$)" >> "$L"
while true; do
  [ -f _work/logs/status_daemon.STOP ] && { echo "[$(date '+%F %T')] STOP -> exit" >> "$L"; break; }
  {
    echo "===== STATUS $(date '+%F %T') ====="
    n=$(ls backend/heldout_isolated_ext/R1_*.json 2>/dev/null | wc -l | tr -d ' ')
    last=$(ls -t backend/heldout_isolated_ext/R1_*.json 2>/dev/null | head -1 | xargs stat -f "%Sm" -t "%H:%M" 2>/dev/null)
    echo "ext5 evidence run: $n/160 (last result $last) DONE=$([ -f _work/logs/eval_ext5.DONE ] && echo YES || echo no)"
    echo "procs: runner=$(pgrep -f run_ext5_eval | tr '\n' ' ') watchdog=$(pgrep -f watchdog_ext5 | tr '\n' ' ') caffeinate=$(pgrep -x caffeinate | wc -l | tr -d ' ')"
    echo "other workers: $(ps aux | grep -E 'train_models|run_research|run_goalv2|run_step2b' | grep -v grep | wc -l | tr -d ' ') active"
    echo "docker: $(docker ps --format '{{.Names}} {{.Status}}' 2>/dev/null | head -2 | tr '\n' '; ')"
    fro=$(ls backend/heldout_isolated 2>/dev/null | wc -l | tr -d ' '); echo "frozen dir entries: $fro (expect 161)"
    echo "disk free: $(df -h . | tail -1 | awk '{print $4}')"
  } >> "$L" 2>&1
  # self-heal: if eval not DONE and both its guards died, relaunch them
  if [ ! -f _work/logs/eval_ext5.DONE ] && ! pgrep -f run_ext5_eval >/dev/null && ! pgrep -f watchdog_ext5 >/dev/null; then
    echo "[$(date '+%F %T')] ext5 guards DEAD -> relaunching" >> "$L"
    nohup bash _work/scripts/run_ext5_eval.sh >/dev/null 2>&1 </dev/null & disown
    sleep 2
    nohup bash _work/scripts/watchdog_ext5.sh >/dev/null 2>&1 </dev/null & disown
  fi
  pgrep -x caffeinate >/dev/null || (nohup caffeinate -dimsu >/tmp/caffeinate.log 2>&1 </dev/null & disown)
  sleep 1800
done
