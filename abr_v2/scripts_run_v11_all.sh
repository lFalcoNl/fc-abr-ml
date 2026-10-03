#!/bin/bash
# v11 (V11_SELECTION_RULE.md): three DAgger seeds from v8 and both learned baselines, all on
# ABR_REAL_SPLIT=expanded_norway, detached, under the watchdog (heartbeat
# artifacts/v7_heartbeat.txt, alerts artifacts/v7_alerts.txt), then the finish chain.
cd "$(dirname "$0")"
PY="../.venv-ml/bin/python"
export PYTHONPATH=src ABR_REAL_SPLIT=expanded_norway
mkdir -p artifacts/v11 artifacts/v11_baselines artifacts/v7_pids
: > artifacts/v7_alerts.txt
: > artifacts/v7_pids/jobs.txt
launch() {  # name, log, done-marker, env..., -- cmd...
  local name=$1 log=$2 done=$3; shift 3
  local envs=(); while [ "$1" != "--" ]; do envs+=("$1"); shift; done; shift
  env "${envs[@]}" nohup "$@" > "$log" 2>&1 &
  echo $! > artifacts/v7_pids/$name.pid
  echo "$name|$log|$done" >> artifacts/v7_pids/jobs.txt
  echo "launched $name pid $!"
}
for s in 7 42 123; do
  launch v11_s$s artifacts/v11/seed${s}_train.log "\[v7\] saved" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
    DAGGER_WORKERS=2 COLD_START=1 DAGGER_INIT=artifacts/v8 DAGGER_SEED=$s -- \
    $PY scripts_train_v7.py artifacts/v11/seed$s 4 10 10
done
for b in pensieve comyco; do
  launch $b artifacts/v11_baselines/$b.log "\[$b\] SELECTED" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
    BASELINE_ART=artifacts/v11_baselines BASELINE_CONTROLLER_SPLIT=1 -- $PY scripts_retrain_baselines.py $b
done
nohup bash scripts_watchdog_v7.sh > artifacts/v7_watchdog.out 2>&1 &
echo "watchdog pid $!"
nohup bash scripts_finish_v11.sh > artifacts/v11_finish.out 2>&1 &
echo "finish chain pid $!"
