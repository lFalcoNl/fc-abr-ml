#!/bin/bash
# R15-0 calibration + held-out evaluation (LEDGER R15-0 20:05Z "calibration"/"evaluation"): on a runner, after the 5 final trainers pushed r14-w3-r15m-s0..4.
#  1. extended train6 file (as r15_shard_runner.sh; EXT_SHA must be c34505cd0393ea16), 2. the 5 final nets from their branches -> models/r150/rc8_lc_s{k}.pt,
#  3. recal15 collect on lists/cal_r150.json (out-of-fold recordings) + fit_bins x1 -> models/r150/rq_map.json, rq_cov.json,
#  4. recal15 collect on lists/eval_E.json + lc_eval -> models/r150/eval_E.json (same procedure as f100: lc_runner.sh), 5. commit + push to BRANCH.
# Needs: /home/user/train6_lc.npz (sha 4b888d3e...), fable + main worktrees, pip deps, itu-p1203.     r15_cal_runner.sh BRANCH
set -e
cd "$(dirname "$0")"
LC=$(pwd); W3=$(cd ../.. && pwd); ROOT=$(cd ../../../../.. && pwd); B=$1
EXT=/home/user/train6_ext.npz
if [ ! -f $EXT ]; then
  cd $ROOT; git fetch -q origin claude/r15-data
  [ -d /home/user/fc-abr-r15 ] || git worktree add --detach /home/user/fc-abr-r15 origin/claude/r15-data
  cd /home/user/fc-abr-r15/pipeline/r15
  python3 -I load15x.py fetch /home/user/r15x
  python3 -I load15x.py extend /home/user/train6_lc.npz /home/user/r15x $EXT.tmp.npz
  mv $EXT.tmp.npz $EXT; rm -rf /home/user/r15x
fi
SHA=$(sha256sum $EXT | cut -d' ' -f1); echo "EXT_SHA ${SHA:0:16}"
[ "${SHA:0:16}" = c34505cd0393ea16 ] || { echo "EXT_SHA mismatch"; exit 1; }
cd $ROOT
mkdir -p $LC/models/r150 $LC/logs
for k in 0 1 2 3 4; do
  git fetch -q origin r14-w3-r15m-s$k
  git show origin/r14-w3-r15m-s$k:pipeline/r14/w3/progF/lc/models/r150/rc8_lc_s$k.pt > $LC/models/r150/rc8_lc_s$k.pt
  git show origin/r14-w3-r15m-s$k:pipeline/r14/w3/progF/lc/models/r150/train_r150_s$k.json > $LC/models/r150/train_r150_s$k.json
done
sha256sum $LC/models/r150/rc8_lc_s*.pt
export R15_FC_DIR=$LC/models/r150 R15_TRAIN6=$EXT R15_TRAIN6_SHA=$SHA
if [ ! -f $LC/models/r150/rq_map.json ]; then
  env -u R15_SELNPZ python3 -I $W3/recal15/collect.py $LC/lists/cal_r150.json /tmp/cal_r150.npz > $LC/logs/r150_cal.log 2>&1
  python3 -I $W3/recal15/fit_bins.py /tmp/cal_r150.npz --x 1.0 --out $LC/models/r150/rq_map.json --report $LC/models/r150/rq_cov.json >> $LC/logs/r150_cal.log 2>&1
  rm -f /tmp/cal_r150.npz
fi
if [ ! -f $LC/models/r150/eval_E.json ]; then
  env -u R15_SELNPZ python3 -I $W3/recal15/collect.py $LC/lists/eval_E.json /tmp/E_r150.npz > $LC/logs/r150_eval.log 2>&1
  (cd $LC && python3 -I lc_eval.py /tmp/E_r150.npz models/r150/rq_map.json models/r150/eval_E.json) >> $LC/logs/r150_eval.log 2>&1
  rm -f /tmp/E_r150.npz
fi
if [ "$(git branch --show-current)" != "$B" ]; then git checkout -q -b $B; fi
git add -f $LC/models/r150/rc8_lc_s*.pt $LC/models/r150/train_r150_s*.json $LC/models/r150/rq_map.json $LC/models/r150/rq_cov.json $LC/models/r150/eval_E.json $LC/logs/r150_cal.log $LC/logs/r150_eval.log
git commit -q -m "R15-0 r150: 5 final nets, out-of-fold rq map (cal_r150), held-out eval_E" || true
for i in 1 2 3 4; do git push -q -u origin $B && break; sleep $((2**i)); done
git log --oneline -1
echo CAL_DONE
