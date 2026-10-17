#!/bin/sh
# PREREG4 Phase 0 compute chain. Usage: p4_chain.sh A|B. Heartbeat lines go to analysis_nistall/p4_chain_<X>.log
X=$1
PY=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/.venv-ml/bin/python
LOG=/Users/makohon/Desktop/PHD/wt_cloud/analysis_nistall/p4_chain_$X.log
cd /Users/makohon/Desktop/PHD/wt_cloud/abr_v2
export PYTHONPATH=src:../pipeline OMP_NUM_THREADS=1 WORKERS=4
hb() { echo "[$(date -u +%FT%TZ)] $*" >> $LOG; }
waitfor() { until [ -f "$1" ]; do sleep 60; done; }
run() { hb "start $*"; nice -n 15 $PY "$@" >> $LOG 2>&1 || { hb "FAILED $*"; exit 1; }; hb "done $*"; }
if [ "$X" = A ]; then
  waitfor ../datasets/puffer/windows4_dev.json
  run ../pipeline/p4.py tune dashjs_throughput bola dashjs_dynamic bba0 hlsjs festive robustmpc mpc pensieve_v12 pensieve_ctrl13
  waitfor ../datasets/puffer/windows4_train.json
  run ../pipeline/ttp4_train.py
  run ../pipeline/p4.py tune ttp_mpc
  hb "CHAIN A COMPLETE"
else
  waitfor ../datasets/puffer/windows4_train.json
  run ../pipeline/pensieve4_train.py
  hb "CHAIN B COMPLETE"
fi
