#!/bin/sh
# R18 (PRE-FREEZE, NOT REGISTERED): one tier of 4,000 windows, every window played by ALL arms of pipeline/r18/IDENTITY_R18.json (slot ml = R18c; slot ml_r15 = frozen R15 only when R18c != R15) + ThroughputRule, BOLA,
# RobustMPC, Fugu, interleaved per window (arm order = seeded permutation of the sorted arms, seed sha256("18:" + list id)), BLIND (RD14_BLIND=1, row_sha256), slice K of N STRIDED (list id % N == K).
# Pushes claude/r18-K (R18_BR overrides the prefix: r18H for re-plays, r18R for a reassigned slice). ML identities come ONLY from the identity table (nothing hard-coded here).
#   RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r18_run.sh K N TIERDIR      TIERDIR = repo-relative directory of draw18's four output files (draw18.json draw18_windows.npz draw18_windows.sha256 DRAW18.json)
#   R18_REPLAY_LIST=<replay_sessions.json from r18_report.py> restricts the run to the listed windows (whole windows, no slicing; provenance stays single-source per window)
#   R18_DRAW18_JSON_SHA256 / R18_DRAW18_NPZ_SHA256 (launch line) are checked when set.
set -u
K=${1:?slice}; N=${2:?slices}; TIERDIR=${3:?repo-relative directory of the draw18 files}
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_BLIND=1 RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}
BR=${R18_BR:-r18}
cd "$(dirname "$0")/../.."
REPO=$PWD
python3 -I realdash14/sealed_guard.py || { echo "R18_FAILED sealed_guard $K"; exit 1; }
ARMS=$(python3 -I realdash14/r18_identity.py --arms) || { echo "R18_FAILED identity table"; exit 1; }
# every configured ML slot: frozen base verifies AND named.tree_sha256 equals the table (as r18_screen_run.sh does)
python3 -I realdash14/r18_identity.py --check-frozen | tee /tmp/r18_check_$K.txt | grep -q "^FROZEN OK" || { echo "R18_FAILED identity (frozen base / tree hash)"; cat /tmp/r18_check_$K.txt; exit 1; }
export RD14_FCABR_CONFIG=$(python3 -I realdash14/r18_identity.py --primary-config)      # slot ml
export RD14_ML_CONFIGS=$(python3 -I realdash14/r18_identity.py --ml-configs)            # other ML slots (ml_r15 -> label r15); {} when R18c == R15
sh pipeline/realdash14/materialize_r17.sh "$TIERDIR/draw18.json" "$TIERDIR/draw18_windows.npz" "$TIERDIR/draw18_windows.sha256" "$TIERDIR/DRAW18.json" || { echo "R18_FAILED materialize $K"; exit 1; }
export RD17_DATA=${RD17_DATA:-/home/user/r17data}
if [ -n "${R18_DRAW18_JSON_SHA256:-}" ]; then [ "$(sha256sum "$RD17_DATA/draw18.json" | cut -d' ' -f1)" = "$R18_DRAW18_JSON_SHA256" ] || { echo "R18_FAILED draw18.json sha256 differs from the launch line"; exit 1; }; fi
if [ -n "${R18_DRAW18_NPZ_SHA256:-}" ]; then [ "$(sha256sum "$RD17_DATA/draw18_windows.npz" | cut -d' ' -f1)" = "$R18_DRAW18_NPZ_SHA256" ] || { echo "R18_FAILED draw18_windows.npz sha256 differs from the launch line"; exit 1; }; fi
python3 -I realdash14/r18_tier_convert.py --tier-dir "$RD17_DATA" --out-prefix "$RD17_DATA/r18tier" || { echo "R18_FAILED converter refused"; exit 1; }
PREFIX=$RD17_DATA/r18tier
LIST="${PREFIX}_ids.json"; SL="--slice $K/$N"
if [ -n "${R18_REPLAY_LIST:-}" ]; then python3 -c "import json,sys; print(json.dumps(sorted({int(w) for w in json.load(open(sys.argv[1]))})))" "$R18_REPLAY_LIST" > /tmp/r18_replay_ids_$K.json || exit 1; LIST=/tmp/r18_replay_ids_$K.json; SL=""; fi
cd "$REPO/abr_v2"; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
python3 ../realdash14/play14.py --week r18tier --windows "$LIST" --windows-npz "$PREFIX" $SL --lanes 4 --play-s 100 --arms "$ARMS" \
  --order-seed 18 --order-hash17 --order-hash-prefix 18: --id-offset 0 --tag r18${R18_TAGX:-}_$K --outdir ../realdash14/runs/r18 --push-branch claude/$BR-$K > /tmp/r18_$K.log 2>&1 && echo "R18_RUN_DONE $K ($ARMS)" || echo "R18_RUN_FAILED $K (rerun the same line; it resumes)"
