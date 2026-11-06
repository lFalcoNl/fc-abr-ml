#!/bin/sh
# Retry of failed (window, arm) sessions of a blind stage run (registered failure rule: up to 2 more attempts), same blind mode / commit / lanes as stage_run.sh.
#   sh pipeline/realdash14/stage_retry.sh NAME ATTEMPT ARM PREFIX ID [ID...]        e.g.  stage_retry.sh stageB500 2 fugu realdash14/stagedata/stageB500 383 396
# Plays ONLY those windows with ONLY that arm; pushes rows+hashed logs to claude/r14-w1-stage-NAME-retryATTEMPT. Other arms/windows are untouched.
set -u
NAME=$1; ATT=$2; ARM=$3; PREFIX=$4; shift 4
PREFIX=$(cd "$(dirname "$PREFIX")" && pwd)/$(basename "$PREFIX")
export RD14_BLIND=1 RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media} PYTHONDONTWRITEBYTECODE=1
. "$(dirname "$0")/ml_env.sh"
cd "$(dirname "$0")/../../abr_v2"
export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
IDS=/tmp/stage_retry_${NAME}_${ATT}_ids.json
python3 -c "import json,sys; print(json.dumps([int(x) for x in sys.argv[1:]]))" "$@" > "$IDS"
python3 ../realdash14/play14.py --week "$NAME" --windows "$IDS" --windows-npz "$PREFIX" --arms "$ARM" --lanes 4 --play-s 100 \
  --tag "${NAME}_retry${ATT}" --outdir ../realdash14/runs/stage --push-branch "claude/r14-w1-stage-$NAME-retry$ATT" > "/tmp/stage_${NAME}_retry${ATT}.log" 2>&1 && echo "RETRY_DONE $NAME attempt $ATT $ARM $*" || echo "RETRY_FAILED $NAME attempt $ATT (rerun the same command; it resumes)"
