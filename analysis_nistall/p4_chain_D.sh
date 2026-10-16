#!/bin/sh
PY=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/.venv-ml/bin/python
LOG=/Users/makohon/Desktop/PHD/wt_cloud/analysis_nistall/p4_chain_D.log
cd /Users/makohon/Desktop/PHD/wt_cloud/abr_v2
export PYTHONPATH=src:../pipeline OMP_NUM_THREADS=1 WORKERS=5
hb() { echo "[$(date -u +%FT%TZ)] $*" >> $LOG; }
until grep -q "forecasters done" ../analysis_nistall/p4_chain_C.log; do sleep 120; done
for step in "tune t1" "ablate a1"; do
  hb "start $step"
  nice -n 15 $PY ../pipeline/ml4.py $step 2>&1 | grep -v p1203Pq >> $LOG
  grep -q Traceback $LOG && { hb "FAILED $step"; exit 1; }
  hb "done $step"
done
hb "CHAIN D COMPLETE"
