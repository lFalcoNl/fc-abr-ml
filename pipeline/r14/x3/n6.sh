#!/bin/bash
# N6 driver (LEDGER_X3 N6).  usage: n6.sh TAG   TAG = REF (W3 R15-0 nets in $X3_OUT/models/REF/rc8_lc_s{0..4}.pt, s2-4 = copies of s0/s1) | N6A1 | N6A2
# stages: (train: variants) -> OOF rq map (cal_r150) -> held-out E (lc_eval) -> [pre-filter decided by n6_report.py] -> D300 screen K76 + rescore + split
set -e
T=$1; STAGE=${2:-all}
X3=/home/user/fc-abr-ml/pipeline/r14/x3; W3=$X3/../w3; LC=$W3/progF/lc/lists
export X3_OUT=${X3_OUT:-/home/user/x3out} LADDER14_BASE=/home/user/fc-abr-fable R15_MAIN=/home/user/fc-abr
export R15_TRAIN6=/home/user/train6_ext.npz R15_TRAIN6_SHA=c34505cd0393ea16e0ed1fd66a48201ae93859345349ce1d270ee5bbb67e30d0
M=$X3_OUT/models/$T; L=$X3_OUT/logs; mkdir -p $M $L
py() { if [ $T = REF ]; then env R15_FC_DIR=$M nice python3 -I $X3/x3run.py REF 2 "$@"; else nice python3 -I $X3/x3run.py $T 2 "$@"; fi; }
if [ $T != REF ]; then
  for s in 0 1; do [ -f $M/fc_s$s.pt ] || nice python3 -I $X3/train_fc.py $T $s > $L/${T}_train_s$s.log 2>&1 & done; wait
  for s in 0 1; do [ -f $M/fc_s$s.pt ] || { echo TRAIN FAIL $T; exit 1; }; done
fi
if [ ! -f $M/rq_map.json ]; then
  env -u R15_SELNPZ bash -c "$(declare -f py); T=$T M=$M X3=$X3; py $W3/recal15/collect.py $LC/cal_r150.json $X3_OUT/cal_$T.npz" > $L/${T}_cal.log 2>&1
  nice python3 -I $W3/recal15/fit_bins.py $X3_OUT/cal_$T.npz --x 1.0 --out $M/rq_map.json --report $M/rq_cov.json >> $L/${T}_cal.log 2>&1
  rm -f $X3_OUT/cal_$T.npz
fi
if [ ! -f $M/eval_E.json ]; then
  env -u R15_SELNPZ bash -c "$(declare -f py); T=$T M=$M X3=$X3; py $W3/recal15/collect.py $LC/eval_E.json $M/E_tables.npz" > $L/${T}_eval.log 2>&1
  nice python3 -I $W3/progF/lc/lc_eval.py $M/E_tables.npz $M/rq_map.json $M/eval_E.json >> $L/${T}_eval.log 2>&1
fi
[ $STAGE = prefilter ] && { echo N6_PREFILTER_READY $T; exit 0; }
P=srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2
if [ ! -f $M/screen.done ]; then
  for k in 0 1 2; do R15_PLAN_K=76 R15_SELNPZ=/home/user/data/sel_windows.npz R15_RQ_MAP=$M/rq_map.json bash -c "$(declare -f py); T=$T M=$M X3=$X3; py $X3/x3screen.py ${T}_k76 $k/3" > $L/${T}_screen_$k.log 2>&1 & done; wait
  cd $W3/cand15
  nice python3 -I rescore_main_keys.py $X3_OUT/rows/${T}_k76 $P >> $L/${T}_screen_0.log 2>&1
  nice python3 -I rescore_v4.py $X3_OUT/rows/${T}_k76 0/1 >> $L/${T}_screen_0.log 2>&1
  nice python3 -I add_split.py $X3_OUT/rows/${T}_k76 >> $L/${T}_screen_0.log 2>&1
  touch $M/screen.done
fi
echo N6_DONE $T
