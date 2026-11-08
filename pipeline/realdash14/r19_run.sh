#!/bin/sh
# R19 browser run (ported from r18_run.sh; the harness it calls is byte-identical to R18's): one tier of 6,000 windows (draw19), every window played by ALL arms of pipeline/r19/IDENTITY_R19.json (slot ml = R19n) +
# ThroughputRule, BOLA, RobustMPC, Fugu = 5 arms, interleaved per window (arm order = seeded permutation of the sorted arms, seed sha256("19:" + list id)), BLIND (RD14_BLIND=1, row_sha256), slice K of N STRIDED (list id % N == K).
# N (the slice count) is a parameter (60 workers planned). Pushes claude/r19-K every 4 windows (play14 RowSync; R19_BR overrides the prefix: r19H for re-plays, r19R for a reassigned slice). ML identity comes ONLY from the identity table.
#   RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r19_run.sh K N TIERDIR      TIERDIR = repo-relative directory of draw19's four output files (draw19.json draw19_windows.npz draw19_windows.sha256 DRAW19.json), default pipeline/r19/draw
#   R19_REPLAY_LIST=<replay_sessions.json from r19_report.py> restricts the run to the listed windows (whole windows, no slicing; provenance stays single-source per window)
#   R19_TAGX=<suffix> (the tag is r19<suffix>_K; r19_report reads r19H files). R19_DRAW19_JSON_SHA256 / R19_DRAW19_NPZ_SHA256 (launch line) are MANDATORY (M2; only the test-only synthetic mode may omit them).
#   Test-only synthetic mode (R19_SYNTHETIC=1 R19_SYNTHETIC_SRC=DIR R19_PLAY_S=SECONDS): draw files from DIR, no push, output in realdash14/runs/r19synth.
set -u
K=${1:?slice}; N=${2:?slices}; TIERDIR=${3:-pipeline/r19/draw}
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_BLIND=1 RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}
BR=${R19_BR:-r19}
cd "$(dirname "$0")/../.."
REPO=$PWD
python3 -I realdash14/sealed_guard.py || { echo "R19_FAILED sealed_guard $K"; exit 1; }
python3 -I realdash14/r19_sealed_check.py || { echo "R19_FAILED r19_sealed_check $K (sealed or protected name in the tree)"; exit 1; }
if [ "${R19_SYNTHETIC:-0}" != 1 ]; then
  [ -n "${R19_DRAW19_JSON_SHA256:-}" ] && [ -n "${R19_DRAW19_NPZ_SHA256:-}" ] || { echo "R19_FAILED launch line: R19_DRAW19_JSON_SHA256 and R19_DRAW19_NPZ_SHA256 are mandatory"; exit 1; }
fi
ARMS=$(python3 -I realdash14/r19_identity.py --arms) || { echo "R19_FAILED identity table"; exit 1; }
# the configured ML slot: frozen base verifies AND named.tree_sha256 equals the table
python3 -I realdash14/r19_identity.py --check-frozen | tee /tmp/r19_check_$K.txt | grep -q "^FROZEN OK" || { echo "R19_FAILED identity (frozen base / tree hash)"; cat /tmp/r19_check_$K.txt; exit 1; }
export RD14_FCABR_CONFIG=$(python3 -I realdash14/r19_identity.py --primary-config)      # slot ml
export RD14_ML_CONFIGS=$(python3 -I realdash14/r19_identity.py --ml-configs)            # {} (one ML slot)
sh pipeline/realdash14/materialize_r19.sh "$TIERDIR/draw19.json" "$TIERDIR/draw19_windows.npz" "$TIERDIR/draw19_windows.sha256" "$TIERDIR/DRAW19.json" || { echo "R19_FAILED materialize $K"; exit 1; }
export RD17_DATA=${RD17_DATA:-/home/user/r17data}
if [ "${R19_SYNTHETIC:-0}" != 1 ]; then
  [ "$(sha256sum "$RD17_DATA/draw19.json" | cut -d' ' -f1)" = "$R19_DRAW19_JSON_SHA256" ] || { echo "R19_FAILED draw19.json sha256 differs from the launch line"; exit 1; }
  [ "$(sha256sum "$RD17_DATA/draw19_windows.npz" | cut -d' ' -f1)" = "$R19_DRAW19_NPZ_SHA256" ] || { echo "R19_FAILED draw19_windows.npz sha256 differs from the launch line"; exit 1; }
fi
python3 -I realdash14/r19_tier_convert.py --tier-dir "$RD17_DATA" --out-prefix "$RD17_DATA/r19tier" || { echo "R19_FAILED converter refused"; exit 1; }
PREFIX=$RD17_DATA/r19tier
LIST="${PREFIX}_ids.json"; SL="--slice $K/$N"
if [ -n "${R19_REPLAY_LIST:-}" ]; then python3 -c "import json,sys; print(json.dumps(sorted({int(w) for w in json.load(open(sys.argv[1]))})))" "$R19_REPLAY_LIST" > /tmp/r19_replay_ids_$K.json || exit 1; LIST=/tmp/r19_replay_ids_$K.json; SL=""; fi
if [ "${R19_SYNTHETIC:-0}" = 1 ]; then PUSH=""; OUT=../realdash14/runs/r19synth; PLAYS=${R19_PLAY_S:-20}; else PUSH="--push-branch claude/$BR-$K"; OUT=../realdash14/runs/r19; PLAYS=100; fi
cd "$REPO/abr_v2"; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
python3 ../realdash14/play14.py --week r19tier --windows "$LIST" --windows-npz "$PREFIX" $SL --lanes 4 --play-s $PLAYS --arms "$ARMS" \
  --order-seed 19 --order-hash17 --order-hash-prefix 19: --id-offset 0 --tag r19${R19_TAGX:-}_$K --outdir $OUT $PUSH > /tmp/r19_$K.log 2>&1 && echo "R19_RUN_DONE $K ($ARMS)" || echo "R19_RUN_FAILED $K (rerun the same line; it resumes)"
