#!/bin/bash
# X3 full evaluation of one variant (LEDGER_X3 s4): seeds 2-4, rq bins map re-fit with 5 seeds (cal_half), SEL 1200 imod (instance i mod 5), K50, rescored.
# usage: promote.sh VARIANT [train-only]     rows -> $X3_OUT/rows/VARIANT_sel/
set -e
V=$1
X3=/home/user/fc-abr-ml/pipeline/r14/x3; W3=$X3/../w3
export X3_OUT=${X3_OUT:-/home/user/x3out} LADDER14_BASE=/home/user/fc-abr-fable R15_MAIN=/home/user/fc-abr
M=$X3_OUT/models/$V; L=$X3_OUT/logs
for s in 2 3 4; do [ -f $M/fc_s$s.pt ] || nice -n 19 python3 -I $X3/train_fc.py $V $s > $L/${V}_train_s$s.log 2>&1 & done; wait
for s in 0 1 2 3 4; do [ -f $M/fc_s$s.pt ] || { echo TRAIN FAIL; exit 1; }; done
[ "$2" = "train-only" ] && exit 0
if [ ! -f $M/rq_map5.json ]; then
  env -u R15_SELNPZ nice python3 -I $X3/x3run.py $V 5 $W3/recal15/collect.py $X3/lists/cal_half.json $X3_OUT/cal5_$V.npz > $L/${V}_cal5.log 2>&1
  nice python3 -I $W3/recal15/fit_bins.py $X3_OUT/cal5_$V.npz --x 1.0 --out $M/rq_map5.json --report $M/rq_cov5.json >> $L/${V}_cal5.log 2>&1
  rm -f $X3_OUT/cal5_$V.npz
fi
P=srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2
for k in 0 1 2 3; do R15_SELNPZ=/home/user/data/sel_windows.npz R15_RQ_MAP=$M/rq_map5.json nice python3 -I $X3/x3run.py $V 5 $X3/x3screen.py ${V}_sel $k/4 --list $W3/cand15/lists/sel.json --ns 5 > $L/${V}_sel_$k.log 2>&1 & done; wait
cd $W3/cand15
nice python3 -I rescore_main_keys.py $X3_OUT/rows/${V}_sel $P >> $L/${V}_sel_0.log 2>&1
nice python3 -I rescore_v4.py $X3_OUT/rows/${V}_sel 0/1 >> $L/${V}_sel_0.log 2>&1
echo PROMOTE_DONE $V
