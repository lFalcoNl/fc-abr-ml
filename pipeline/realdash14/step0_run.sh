#!/bin/sh
# R17 step 0 (sanity replay): R15 (frozen, ML) + ThroughputRule on the 10 burned windows of realdash14/lists/r17_step0_rp13.json, ONE replay per worker, arms interleaved (per-window seeded order,
# order seed 17+REP), BLIND (rows without summary, hashed logs). REP = 0..4 -> 5 replays per window per arm. Pushes claude/r17-step0-REP.
#   RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/step0_run.sh REP
set -u
REP=${1:?replay index 0..4}
export PYTHONDONTWRITEBYTECODE=1 RD14_BLIND=1 RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}
. "$(dirname "$0")/ml_env.sh"
cd "$(dirname "$0")/../.."
python3 -I realdash14/sealed_guard.py || exit 1
sh pipeline/realdash14/materialize_r17.sh || exit 1           # fresh containers: write + verify the large tracked inputs outside the repo
export RD17_DATA=${RD17_DATA:-/home/user/r17data}
cd abr_v2
export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
python3 ../realdash14/play14.py --week rp13 --windows ../realdash14/lists/r17_step0_rp13.json --arms ml,dashjs_throughput --lanes 4 --play-s 100 --order-seed $((17+REP)) \
  --tag r17step0_rep$REP --outdir ../realdash14/runs/r17step0 --push-branch claude/r17-step0-$REP > /tmp/r17step0_$REP.log 2>&1 && echo "STEP0_DONE $REP" || echo "STEP0_FAILED $REP (rerun the same line; it resumes)"
