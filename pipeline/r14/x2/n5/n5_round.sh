#!/bin/bash
# N5 round driver (LEDGER_X2.md N5).  usage: n5_round.sh ROUND PREV_FC_DIR PREV_RQ_MAP     (resumable; stage logs in /home/user/x2_logs/n5_r<R>_*.log)
#   1 play M_{r-1} on lists/round<R>.json (labelled)   2 train (regret weights + warm fine-tune) -> $N5_DATA/models/r<R>
#   3 rq bins refit on cal_r150 (W3 recal15 collect.py + fit_bins.py)   4 eval_E (W3 lc_eval.py)   5 held-out regret: M_r on lists/held.json (+ M_{r-1} if missing)
set -e
R=$1; PREV=$2; PREVMAP=$3
HERE=$(cd "$(dirname "$0")" && pwd); X2=$(dirname $HERE); W3=$(cd $X2/../w3 && pwd); LC=$W3/progF/lc
export N5_DATA=${N5_DATA:-/home/user/x2_data/n5} R15_PLAN_K=76 R15_SELNPZ=/home/user/data/sel_windows.npz
export N5_TRAIN6X=/home/user/r15data/windows6_train6x.npz R15_TRAIN6=/home/user/r15data/windows6_train6x.npz R15_TRAIN6_SHA=3fe95dacb6b877d3ef7fbdd4b001264820af04cf0e2fad67e9157136d289c3e1
L=/home/user/x2_logs; M=$N5_DATA/models/r$R; mkdir -p $M
cd $W3/cand15
play() {  # play FCDIR MAP LIST OUT
  if [ ! -f $4/s3of4.npz ]; then
    for k in 0 1 2 3; do R15_FC_DIR=$1 R15_RQ_MAP=$2 nice python3 -I $HERE/n5_collect.py $3 $k/4 $4 > $L/n5_$(basename $4)_$k.log 2>&1 & done; wait
    grep -l Traceback $L/n5_$(basename $4)_*.log && exit 1 || true
  fi
}
play $PREV $PREVMAP $HERE/lists/round$R.json $N5_DATA/r$R
[ -f $M/n5_train.json ] || (cd $HERE && python3 -I n5_train.py $R $PREV $M > $L/n5_r${R}_train.log 2>&1)
if [ ! -f $M/rq_map.json ]; then
  R15_FC_DIR=$M env -u R15_SELNPZ python3 -I $W3/recal15/collect.py $LC/lists/cal_r150.json $N5_DATA/_cal_r$R.npz > $L/n5_r${R}_cal.log 2>&1
  python3 -I $W3/recal15/fit_bins.py $N5_DATA/_cal_r$R.npz --x 1.0 --out $M/rq_map.json --report $M/rq_cov.json >> $L/n5_r${R}_cal.log 2>&1
  rm -f $N5_DATA/_cal_r$R.npz
fi
if [ ! -f $M/eval_E.json ]; then
  R15_FC_DIR=$M env -u R15_SELNPZ python3 -I $W3/recal15/collect.py $LC/lists/eval_E.json $N5_DATA/_E_r$R.npz > $L/n5_r${R}_evalE.log 2>&1
  python3 -I $LC/lc_eval.py $N5_DATA/_E_r$R.npz $M/rq_map.json $M/eval_E.json >> $L/n5_r${R}_evalE.log 2>&1
  rm -f $N5_DATA/_E_r$R.npz
fi
play $PREV $PREVMAP $HERE/lists/held.json $N5_DATA/held_r$((R-1))
play $M $M/rq_map.json $HERE/lists/held.json $N5_DATA/held_r$R
python3 -I $HERE/n5_heldout.py $N5_DATA/held_r$((R-1)) $N5_DATA/held_r$R > $M/heldout.json
cat $M/heldout.json
echo N5_ROUND_DONE $R
