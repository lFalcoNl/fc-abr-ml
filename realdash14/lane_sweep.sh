#!/bin/sh
# Lane sweep on ONE idle 4-vCPU worker, all 5 arms, RP13 (burned) windows in lists/sweep8_idx.json (4 slow + 4 normal). Resumable: a finished lane count is skipped.
#   cd abr_v2; sh ../realdash14/lane_sweep.sh   (after runner_setup.sh)   -> ../realdash14/runs/sweep/sweep_L.jsonl, sweep_wall.txt
set -u
export RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
OUT=../realdash14/runs/sweep; mkdir -p $OUT
for L in 8 6 4 2 1; do
  [ -f $OUT/sweep_$L.done ] && continue
  rm -f $OUT/sweep_$L.jsonl $OUT/sweep_$L.jsonl.logs.jsonl.gz
  t0=$(date +%s)
  python3 ../realdash14/play14.py --week rp13 --windows ../realdash14/lists/sweep8_idx.json --lanes $L --play-s 100 --tag sweep_$L --outdir $OUT > $OUT/sweep_$L.log 2>&1
  rc=$?; t1=$(date +%s)
  echo "$L $((t1-t0)) rc=$rc" >> $OUT/sweep_wall.txt
  [ $rc -eq 0 ] && touch $OUT/sweep_$L.done
done
echo SWEEP DONE
