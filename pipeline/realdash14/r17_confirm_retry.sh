#!/bin/sh
# R17 confirmation, retry of failed (window, arm) sessions under R15's 3-attempt rule (main run + up to 2 retries): plays ONLY those windows with ONLY that arm, blind. Pushes claude/r17-conf<TIER>-retry<ATT>.
#   R17_WINNER=<name> sh pipeline/realdash14/r17_confirm_retry.sh S|G ATT ARM PREFIX ID [ID...]
set -u
TIER=${1:?}; ATT=${2:?}; ARM=${3:?}; PREFIX=${4:?}; shift 4
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_BLIND=1 RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media} RD14_FCABR_CONFIG=${R17_WINNER:?R17_WINNER}
cd "$(dirname "$0")/../.."
REPO=$PWD
python3 -I realdash14/sealed_guard.py || exit 1
PREFIX=$(cd "$(dirname "$PREFIX")" && pwd)/$(basename "$PREFIX")
sh pipeline/realdash14/materialize_r17.sh "${PREFIX#$REPO/}.npz" "${PREFIX#$REPO/}.json" "${PREFIX#$REPO/}_ids.json" || exit 1
export RD17_DATA=${RD17_DATA:-/home/user/r17data}
PREFIX=$RD17_DATA/$(basename "$PREFIX")                         # tier list files were copied there by basename
IDS=/tmp/r17conf_retry_${TIER}_${ATT}_ids.json
python3 -c "import json,sys; print(json.dumps([int(x) for x in sys.argv[1:]]))" "$@" > "$IDS"
cd "$REPO/abr_v2"; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
python3 ../realdash14/play14.py --week conf$TIER --windows "$IDS" --windows-npz "$PREFIX" --arms "$ARM" --lanes 4 --play-s 100 --order-seed 17 \
  --tag r17conf${TIER}_retry$ATT --outdir ../realdash14/runs/r17conf --push-branch claude/r17-conf$TIER-retry$ATT > /tmp/r17conf${TIER}_retry$ATT.log 2>&1 && echo "R17_RETRY_DONE $TIER $ATT $ARM $*" || echo "R17_RETRY_FAILED $TIER $ATT (rerun the same line)"
