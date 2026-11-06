#!/bin/sh
# Browser run of the fcabr pick on the burned windows (rp13 356 + rp9 116 = 472), all 5 arms, 4 lanes. Resumable. Slice K of N (default 0/1).
#   sh pipeline/realdash14/fcabr_run.sh K N   -> realdash14/runs/fcabr/fcabr_{rp13,rp9}_K.jsonl (+ .logs.jsonl.gz), pushed to claude/r14-w1-fcabr-K
set -u
K=${1:-0}; N=${2:-1}
export RD14_ML=fcabr RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media} PYTHONDONTWRITEBYTECODE=1
. "$(dirname "$0")/ml_env.sh"
cd "$(dirname "$0")/../../abr_v2"
export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
TAGP=${TAGP:-fcabr}; LIST=${LIST:-fcabr472}; WEEKS=${WEEKS:-"rp13 rp9"}
for W in $WEEKS; do
  python3 ../realdash14/play14.py --week $W --windows ../realdash14/lists/${LIST}_$W.json --slice $K/$N --lanes 4 --play-s 100 \
    --tag ${TAGP}_${W}_$K --outdir ../realdash14/runs/${TAGP} --push-branch claude/r14-w1-${TAGP}-$K > /tmp/${TAGP}_${W}_$K.log 2>&1 || echo "play14 $W failed (rerun to resume)"
done
echo FCABR_RUN_DONE
