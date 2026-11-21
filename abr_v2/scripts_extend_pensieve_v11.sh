#!/bin/bash
# V11 amendment 1, extension step: the selected Pensieve seed had not plateaued, so it trains
# longer. The trainer keeps only its best checkpoint, so the extension is an exact rerun with a
# longer floor-entropy tail (seeded and deterministic: its first 40,000 updates must reproduce
# the finished run, which is checked below), and the best checkpoint over the whole run is kept.
# Usage: bash scripts_extend_pensieve_v11.sh SEED TAIL
set -u
cd "$(dirname "$0")"
PY="../.venv-ml/bin/python"; export PYTHONPATH=src ABR_REAL_SPLIT=expanded_norway
S=$1; TAIL=$2; B=artifacts/v11_baselines
PREV=$(ls $B/pensieve_s${S}_run*.log 2>/dev/null | wc -l | tr -d ' '); N=$((PREV + 1))
mv $B/pensieve_s${S}.log $B/pensieve_s${S}_run$N.log
mv $B/pensieve_s${S}.pt $B/pensieve_s${S}_run$N.pt
mv $B/pensieve_s${S}_meta.json $B/pensieve_s${S}_meta_run$N.json
: > artifacts/v7_alerts.txt
echo "pensieve_s${S}|$B/pensieve_s${S}.log|\[pensieve\] SELECTED" > artifacts/v7_pids/jobs.txt
env OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BASELINE_ART=$B BASELINE_CONTROLLER_SPLIT=1 \
  BASELINE_SEEDS=$S BASELINE_TAG=_s$S PENSIEVE_TAIL=$TAIL \
  nohup $PY scripts_retrain_baselines.py pensieve > $B/pensieve_s${S}.log 2>&1 &
echo $! > artifacts/v7_pids/pensieve_s${S}.pid
echo "launched pensieve seed $S, tail $TAIL, pid $!"
nohup bash scripts_watchdog_v7.sh > artifacts/v7_watchdog.out 2>&1 &
echo "watchdog pid $!"
# merge once it finishes; first verify the rerun reproduced the earlier run update by update
nohup bash -c "
  until grep -q '\[pensieve\] SELECTED' $B/pensieve_s${S}.log; do
    grep -q '^DEAD' artifacts/v7_alerts.txt && { echo 'ABORT: extension died' >> $B/pensieve.log; exit 1; }
    sleep 60
  done
  $PY - <<PYC >> $B/pensieve.log 2>&1
import re
def curve(f):
    return {int(m.group(1)): m.group(2) for m in (re.search(r'update (\d+)/\d+ entropy=\S+ val_qoe=(\S+)', l) for l in open(f)) if m}
old, new = curve('$B/pensieve_s${S}_run$N.log'), curve('$B/pensieve_s${S}.log')
common = [u for u in old if u in new and u < 40000]
same = all(old[u] == new[u] for u in common)
print(f'[pensieve] extension of seed $S reproduces the earlier run on {len(common)} shared evaluations: {same}')
PYC
  $PY scripts_merge_baseline_seeds.py $B pensieve 7 42 123 >> $B/pensieve.log 2>&1
" > artifacts/v11_pensieve_extend_merge.out 2>&1 &
echo "merge waiter pid $!"
