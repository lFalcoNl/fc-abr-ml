#!/bin/bash
# X3 per-variant pipeline (LEDGER_X3): train seeds 0,1 -> rq bins map (collect cal_100 + fit_bins x1) -> held-out E (collect + lc_eval) -> D300 screen
# -> rescore (main + V4).  Resumable.  usage: stage.sh VARIANT
set -e
V=$1
X3=/home/user/fc-abr-ml/pipeline/r14/x3; W3=$X3/../w3; LC=/home/user/fc-abr-ml/pipeline/r14/w3/progF/lc/lists
export X3_OUT=${X3_OUT:-/home/user/x3out} LADDER14_BASE=/home/user/fc-abr-fable R15_MAIN=/home/user/fc-abr
M=$X3_OUT/models/$V; L=$X3_OUT/logs; mkdir -p $M $L
train() {   # at most 3 trainings at once (memory): take the first free of 3 lock slots
  while true; do for j in 0 1 2; do flock -n $X3_OUT/train.lock.$j nice python3 -I $X3/train_fc.py $V $1 > $L/${V}_train_s$1.log 2>&1 && return 0; [ -f $M/fc_s$1.pt ] && return 0; grep -q Traceback $L/${V}_train_s$1.log 2>/dev/null && return 1; done; sleep 20; done
}
for s in 0 1; do [ -f $M/fc_s$s.pt ] || train $s & done; wait
for s in 0 1; do [ -f $M/fc_s$s.pt ] || { echo "TRAIN FAIL $V s$s"; exit 1; }; done
if [ ! -f $M/rq_map.json ]; then
  env -u R15_SELNPZ nice python3 -I $X3/x3run.py $V 2 $W3/recal15/collect.py $X3/lists/cal_half.json $X3_OUT/cal_$V.npz > $L/${V}_cal.log 2>&1
  nice python3 -I $W3/recal15/fit_bins.py $X3_OUT/cal_$V.npz --x 1.0 --out $M/rq_map.json --report $M/rq_cov.json >> $L/${V}_cal.log 2>&1
  rm -f $X3_OUT/cal_$V.npz
fi
if [ ! -f $M/eval_E.json ]; then
  env -u R15_SELNPZ nice python3 -I $X3/x3run.py $V 2 $W3/recal15/collect.py $LC/eval_E.json $X3_OUT/E_$V.npz > $L/${V}_eval.log 2>&1
  nice python3 -I $W3/progF/lc/lc_eval.py $X3_OUT/E_$V.npz $M/rq_map.json $M/eval_E.json >> $L/${V}_eval.log 2>&1
  mv $X3_OUT/E_$V.npz $M/E_tables.npz
fi
P=srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2
if [ ! -f $M/screen.done ]; then
  R15_SELNPZ=/home/user/data/sel_windows.npz R15_RQ_MAP=$M/rq_map.json nice python3 -I $X3/x3run.py $V 2 $X3/x3screen.py $V 0/1 > $L/${V}_screen.log 2>&1
  cd $W3/cand15
  nice python3 -I rescore_main_keys.py $X3_OUT/rows/$V $P >> $L/${V}_screen.log 2>&1
  nice python3 -I rescore_v4.py $X3_OUT/rows/$V 0/1 >> $L/${V}_screen.log 2>&1
  touch $M/screen.done
fi
echo STAGE_DONE $V
