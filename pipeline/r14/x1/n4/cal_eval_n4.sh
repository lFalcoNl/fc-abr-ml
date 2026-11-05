#!/bin/bash
# N4: R15-0's calibration + held-out evaluation procedure (W3 progF/lc/r15_cal_runner.sh, same lists, fit_bins x1, lc_eval) for the N4 forecaster,
# with the N4 serving hooks (collect_x1.py X1_N4SERVE: same run_window as recal15/collect.py) in 4 shards.   cal_eval_n4.sh
set -e
X1=$(cd "$(dirname "$0")/.." && pwd); LC=$X1/../w3/progF/lc; W3=$X1/../w3; M=$X1/n4/models/r150n4; O=/tmp/claude-0/n4cal; mkdir -p $O $X1/logs
export LADDER14_BASE=/home/user/fc-abr-fable R15_MAIN=/home/user/fc-abr X1_EXT=/home/user/train6_ext.npz X1_N4SERVE=1 R15_FC_DIR=$M
unset R15_SELNPZ R15_PLAN_K R15_TRAIN6
for L in cal_r150 eval_E; do
  if [ ! -f $O/$L.npz ]; then
    for k in 0 1 2 3; do nice python3 -I $X1/collect_x1.py $O/$L --shard $k/4 --list $LC/lists/$L.json > $X1/logs/n4_${L}_$k.log 2>&1 & done; wait
    python3 -I $X1/collect_x1.py $O/$L --merge 4
  fi
done
python3 -I $W3/recal15/fit_bins.py $O/cal_r150.npz --x 1.0 --out $M/rq_map.json --report $M/rq_cov.json > $X1/logs/n4_fitbins.log 2>&1
(cd $LC && python3 -I lc_eval.py $O/eval_E.npz $M/rq_map.json $M/eval_E.json) > $X1/logs/n4_eval.log 2>&1
echo CAL_EVAL_DONE
