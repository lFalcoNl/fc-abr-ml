#!/bin/bash
# Launch v7 (H=10, H=15) and the faithful-objective baseline retrains, detached, under a
# watchdog. Heartbeat: artifacts/v7_heartbeat.txt (rewritten every minute).
# Alerts:    artifacts/v7_alerts.txt (appended; a job that died without its completion
#            marker, or one whose CPU time has not moved for 20 minutes).
cd "$(dirname "$0")"
PY="../.venv-ml/bin/python"
export PYTHONPATH=src
mkdir -p artifacts/v7_h10 artifacts/v7_h15 artifacts/v7_baselines artifacts/v7_pids
: > artifacts/v7_alerts.txt

launch() {  # name, log, done-marker, env..., -- cmd...
  local name=$1 log=$2 done=$3; shift 3
  local envs=(); while [ "$1" != "--" ]; do envs+=("$1"); shift; done; shift
  env "${envs[@]}" nohup "$@" > "$log" 2>&1 &
  echo $! > artifacts/v7_pids/$name.pid
  echo "$name|$log|$done" >> artifacts/v7_pids/jobs.txt
  echo "launched $name pid $!"
}
: > artifacts/v7_pids/jobs.txt
launch v7_h10 artifacts/v7_h10_train.log "\[v7\] saved" OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 DAGGER_WORKERS=2 -- $PY scripts_train_v7.py artifacts/v7_h10 4 10 10
launch v7_h15 artifacts/v7_h15_train.log "\[v7\] saved" OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 DAGGER_WORKERS=2 -- $PY scripts_train_v7.py artifacts/v7_h15 4 10 15
launch pensieve artifacts/v7_baselines/pensieve.log "\[pensieve\] SELECTED" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BASELINE_ART=artifacts/v7_baselines BASELINE_CONTROLLER_SPLIT=1 -- $PY scripts_retrain_baselines.py pensieve
launch comyco artifacts/v7_baselines/comyco.log "\[comyco\] SELECTED" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BASELINE_ART=artifacts/v7_baselines BASELINE_CONTROLLER_SPLIT=1 -- $PY scripts_retrain_baselines.py comyco

nohup bash scripts_watchdog_v7.sh > artifacts/v7_watchdog.out 2>&1 &
echo "watchdog pid $!"
