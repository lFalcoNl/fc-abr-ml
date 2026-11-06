#!/bin/sh
# One slice of a stage run (reserve_fresh / holdout14b / stageB14 / final), BLIND: rows without outcome text + row_sha256, pushed to claude/r14-w1-stage-NAME-K.
#   sh pipeline/realdash14/stage_run.sh NAME K N PREFIX     PREFIX = sel14 file of the list (materialize14.py output; PREFIX.npz/.json, PREFIX_ids.json)
set -u
NAME=$1; K=$2; N=$3; PREFIX=$4
export RD14_BLIND=1 RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media} PYTHONDONTWRITEBYTECODE=1
. "$(dirname "$0")/ml_env.sh"
cd "$(dirname "$0")/../../abr_v2"
export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
python3 ../realdash14/play14.py --week "$NAME" --windows "${PREFIX}_ids.json" --windows-npz "$PREFIX" --slice "$K/$N" --lanes 4 --play-s 100 \
  --tag "${NAME}_$K" --outdir ../realdash14/runs/stage --push-branch "claude/r14-w1-stage-$NAME-$K" > "/tmp/stage_${NAME}_$K.log" 2>&1 && echo "STAGE_DONE $NAME $K" || echo "STAGE_FAILED $NAME $K (rerun the same command to resume)"
