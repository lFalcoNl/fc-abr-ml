#!/bin/bash
# Learning-curve runner for one subset TAG (f25a f25b f50a f50b f100): train (lc_train.py, g8c recipe) -> rq bins re-fit on the subset's calibration
# windows -> held-out E forecast quality -> the pick on SEL 1200 (imod instance) with this forecaster + map -> push to RUNNER_BRANCH.  Resumable.
# Needs: /home/user/fc-abr-fable (origin/claude/r14-fable), /home/user/fc-abr (origin/main), env R15_SELNPZ, R15_TRAIN6 (+ R15_TRAIN6_SHA), RUNNER_BRANCH.
# usage: lc_runner.sh TAG          stages: logs in progF/lc/logs/<TAG>_*.log; prints LC_DONE TAG at the end
set -e
cd "$(dirname "$0")"
LC=$(pwd); W3=$(cd ../.. && pwd); TAG=$1; S=${TAG#f}
mkdir -p logs models/$TAG
P=srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2
if [ ! -f models/$TAG/$TAG.json ]; then
  (cd /home/user/fc-abr-fable/abr_v2 && WORKERS=4 TRAIN_WORKERS=1 TORCH_THREADS=4 python3 -I $LC/lc_train.py $TAG) > logs/${TAG}_train.log 2>&1
fi
export R15_FC_DIR=$LC/models/$TAG
if [ ! -f models/$TAG/rq_map.json ]; then
  env -u R15_SELNPZ python3 -I $W3/recal15/collect.py $LC/lists/cal_$S.json /tmp/lc_cal_$TAG.npz > logs/${TAG}_cal.log 2>&1
  python3 -I $W3/recal15/fit_bins.py /tmp/lc_cal_$TAG.npz --x 1.0 --out models/$TAG/rq_map.json --report models/$TAG/rq_cov.json >> logs/${TAG}_cal.log 2>&1
  rm -f /tmp/lc_cal_$TAG.npz
fi
if [ ! -f models/$TAG/eval_E.json ]; then
  env -u R15_SELNPZ python3 -I $W3/recal15/collect.py $LC/lists/eval_E.json /tmp/lc_E_$TAG.npz > logs/${TAG}_eval.log 2>&1
  python3 -I lc_eval.py /tmp/lc_E_$TAG.npz models/$TAG/rq_map.json models/$TAG/eval_E.json >> logs/${TAG}_eval.log 2>&1
  rm -f /tmp/lc_E_$TAG.npz
fi
export R15_RQ_MAP=$LC/models/$TAG/rq_map.json R15_RUNS_TAG=lc$TAG
cd $W3/cand15
for k in 0 1 2 3; do python3 -I run_screen.py --v2 --imod --list sel --variants variants15_k76.json --shard $k/4 > $LC/logs/${TAG}_sel_$k.log 2>&1 & done
wait
grep -q Traceback $LC/logs/${TAG}_sel_*.log && { echo "SEL FAILED"; exit 1; }
cd $W3/../../..
B=$RUNNER_BRANCH
if [ "$(git branch --show-current)" != "$B" ]; then git checkout -q -b $B; fi
n=0
for f in pipeline/r14/w3/progF/lc/models/$TAG/* pipeline/r14/w3/progF/lc/logs/${TAG}_* pipeline/r14/w3/cand15/runs/sel_v2imod_lc$TAG/*.jsonl; do
  [ -f "$f" ] && git add -f "$f" && n=$((n+1))
done
echo "staged $n files"
git commit -q -m "learning curve $TAG (models, rq map, held-out eval, SEL imod rows)" || true
for i in 1 2 3 4; do git push -q -u origin $B && break; sleep $((2**i)); done
git log --oneline -1
echo LC_DONE $TAG
