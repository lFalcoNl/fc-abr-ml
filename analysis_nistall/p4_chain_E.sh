#!/bin/sh
PY=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/.venv-ml/bin/python
LOG=/Users/makohon/Desktop/PHD/wt_cloud/analysis_nistall/p4_chain_E.log
cd /Users/makohon/Desktop/PHD/wt_cloud/abr_v2
export PYTHONPATH=src:../pipeline OMP_NUM_THREADS=1 WORKERS=6
hb() { echo "[$(date -u +%FT%TZ)] $*" >> $LOG; }
step() { hb "start $*"; nice -n 15 $PY "$@" 2>&1 | grep -v p1203Pq >> $LOG; grep -q Traceback $LOG && { hb "FAILED $*"; exit 1; }; hb "done $*"; }
$PY ../pipeline/lock4.py check >> $LOG || { hb "FAILED lock check"; exit 1; }
step ../pipeline/p4.py tune --abandon
step ../pipeline/p4.py baselines p0ab --abandon
step ../pipeline/ml4.py score c1 --abandon
hb "start claim"
$PY ../pipeline/p4.py claim ../pipeline/p4_runs/p0ab/baselines.jsonl ../pipeline/p4_runs/ml_c1_ab/ml.jsonl 2>&1 | grep -v p1203Pq > ../pipeline/p4_runs/ml_c1_ab/claim_dev_select.json
hb "CHAIN E COMPLETE"
