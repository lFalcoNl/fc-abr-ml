#!/bin/bash
# X1 work queue 1 (resumable): Fugu R1 SEL K50 (running) -> Fugu R1 SEL K76 -> B0 collection on cal_100 (clean) -> g8c-ensemble rq collections (cal_train6, diagnostic)
set -e
X1=/home/user/fc-abr-ml/pipeline/r14/x1; C=/home/user/fc-abr-ml/pipeline/r14/w3/cand15
export LADDER14_BASE=/home/user/fc-abr-fable R15_MAIN=/home/user/fc-abr R15_SELNPZ=/home/user/data/sel_windows.npz
while [ "$(grep -l DONE $X1/logs/r1sel50_*.log 2>/dev/null | wc -l)" -lt 4 ]; do sleep 20; done
cd $C
for k in 0 1 2 3; do R15_RUNS_TAG=x1r1 R15_PLAN_K=76 nice python3 -I $X1/run_screen_r1.py --variants released_fugu --list sel --v2 --shard $k/4 > $X1/logs/r1sel76_$k.log 2>&1 & done; wait
echo FUGU_R1_DONE
cd $X1
L100=/home/user/fc-abr-ml/pipeline/r14/w3/progF/lc/lists/cal_100.json
for k in 0 1 2 3; do [ -f out/cal100.s${k}of4.npz ] || nice python3 -I collect_x1.py out/cal100 --shard $k/4 --list $L100 > logs/cal100_$k.log 2>&1 & done; wait
python3 -I collect_x1.py out/cal100 --merge 4
echo CAL100_DONE
for m in q l; do
  for k in 0 1 2 3; do [ -f out/calens$m.s${k}of4.npz ] || nice python3 -I collect_x1.py out/calens$m --shard $k/4 --lv "{\"repl_scale\": 0.4, \"repl_guard\": null, \"qc_s\": 0.0, \"fc_ens\": \"$m\"}" > logs/calens${m}_$k.log 2>&1 & done; wait
  python3 -I collect_x1.py out/calens$m --merge 4
done
echo ENS_CAL_DONE
