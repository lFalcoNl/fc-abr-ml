#!/bin/sh
# R20 confirmatory browser run, slice K of W (KIT_BUILDER v2; prereg pipeline/r20/R20_PREREG.md section 3). BLIND (RD14_BLIND=1: no outcome text in
# rows or log), RESUMABLE (rows restored from and pushed to claude/<br>-K, fast-forward only, every 2 windows), all arms of pipeline/r20/IDENTITY_R20.json
# on every window, one window = one job, arms back to back on one lane in the window's order (seeded permutation of the sorted slots, seed
# sha256("20:" + list id)), harness warm-up for EVERY arm (RD14_WARMUP=1: decider started and one dummy decision before the page opens).
# The browser windows (draw20.json "browser": true) are split into W slices balanced by expected duration (realdash14/r20_slices.py, deterministic).
#   R20_DRAW20_JSON_SHA256=<jsonsha> R20_DRAW20_NPZ_SHA256=<npzsha> RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r20_run.sh K W
# Options: R20_REPLAY_LIST=<json list of window ids> (registered re-play of whole windows; rep 1; use with R20_BR=r20H), R20_BR=<prefix> (default r20;
# r20H re-plays, r20R a reassigned slice), R20_LANES (default 4), R20_NOPUSH=1 (no push), R20_LIMIT=<first N jobs> (tests).
# SELF-TEST ONLY (R20_LOCALTEST=1 R20_IDS=<json list of R19 ids>): already-used R19 windows (draw19, pinned shas), pending arms left out, rows to
# claude/r20-kit-localtest (R20_BRANCH overrides). It never reads draw20. R20_WARMUP=0 (local test only) turns the warm-up off for the before/after latency check.
set -u
K=${1:?slice}; W=${2:?slices}
case "$K$W" in *[!0-9]*) echo "R20_FAILED K and W must be numbers"; exit 1;; esac
[ "$K" -lt "$W" ] || { echo "R20_FAILED K must be < W"; exit 1; }
# RD14_DECIDER_NICE=<n> (opt-in, all arms, scheduling only): measured without effect on the decision p99 (pipeline/r20/selfcheck/LATENCY.md), so off by default
export RD14_FCABR_ACCEL=${RD14_FCABR_ACCEL:-1}      # latency fix: compiled bit-identical batch-search transfer kernel, every ML arm (realdash14/fcabr_accel.py)
if [ "${R20_LOCALTEST:-0}" != 1 ] && [ "$RD14_FCABR_ACCEL" != 1 ]; then echo "R20_FAILED RD14_FCABR_ACCEL must be 1 in the confirmatory run (local tests only may turn it off)"; exit 1; fi
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_BLIND=1 RD14_WARMUP=1 RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}
if [ "${R20_WARMUP:-1}" = 0 ]; then [ "${R20_LOCALTEST:-0}" = 1 ] || { echo "R20_FAILED R20_WARMUP=0 is for the local before/after test only"; exit 1; }; export RD14_WARMUP=0; fi
BR=${R20_BR:-r20}
cd "$(dirname "$0")/../.."
REPO=$PWD
# the registered numerical environment (review R7): numpy 2.5.3 (runner_setup.sh pin, as R19) and numba 0.68.1 for the latency kernel
python3 -c "import numpy, sys; sys.exit(0 if numpy.__version__ == '2.5.3' else 1)" 2>/dev/null || { echo "R20_FAILED numpy is not 2.5.3 (run sh pipeline/realdash14/runner_setup.sh, then sh pipeline/realdash14/r20_accel_setup.sh)"; exit 1; }
if [ "$RD14_FCABR_ACCEL" = 1 ]; then python3 -c "import numba, sys; sys.exit(0 if numba.__version__ == '0.68.1' else 1)" 2>/dev/null || { echo "R20_FAILED numba 0.68.1 missing: run sh pipeline/realdash14/r20_accel_setup.sh"; exit 1; }; fi
python3 -I realdash14/sealed_guard.py > /dev/null || { echo "R20_FAILED sealed_guard $K"; exit 1; }
python3 -I realdash14/r20_sealed_check.py > /dev/null || { echo "R20_FAILED sealed or protected name in the tree $K"; exit 1; }
if [ "${R20_LOCALTEST:-0}" = 1 ]; then
  [ -n "${R20_IDS:-}" ] || { echo "R20_FAILED local test needs R20_IDS"; exit 1; }
  TIERDIR=pipeline/r19/draw; NAME=draw19; PEND=--allow-pending
  JSHA=cd9a1ff22d9e8751647e704cfe90842cd44d8ef6e47485038c9d08dd783a768e; NSHA=9d1c1df2d7c629ab33a345c85bc3bfa184ace8e836983dcf1b29b2d890190305
  BRANCH=${R20_BRANCH:-claude/r20-kit-localtest}; IDS="--ids $R20_IDS"
else
  [ -n "${R20_DRAW20_JSON_SHA256:-}" ] && [ -n "${R20_DRAW20_NPZ_SHA256:-}" ] || { echo "R20_FAILED launch line: R20_DRAW20_JSON_SHA256 and R20_DRAW20_NPZ_SHA256 are mandatory"; exit 1; }
  [ -f pipeline/r20/REGISTERED ] || { echo "R20_FAILED pipeline/r20/REGISTERED absent: no registered draw"; exit 1; }
  # review R8: the registered (freeze) commit is an ancestor of HEAD and the manifest in the tree is byte-identical to the registered one
  REGSHA=$(sed -n 's/^prereg_commit[[:space:]]\{1,\}\([0-9a-f]\{40\}\).*/\1/p' pipeline/r20/REGISTERED | head -1)
  [ -n "$REGSHA" ] || { echo "R20_FAILED REGISTERED has no 40-hex prereg_commit"; exit 1; }
  git merge-base --is-ancestor "$REGSHA" HEAD || { echo "R20_FAILED registered commit $REGSHA is not an ancestor of HEAD"; exit 1; }
  git show "$REGSHA:pipeline/r20/FREEZE_MANIFEST.json" | cmp -s - pipeline/r20/FREEZE_MANIFEST.json || { echo "R20_FAILED FREEZE_MANIFEST.json differs from the registered commit"; exit 1; }
  python3 -I pipeline/r20/make_freeze_manifest.py --check | grep -q "MATCH" || { echo "R20_FAILED freeze manifest differs"; exit 1; }
  TIERDIR=pipeline/r20/draw; NAME=draw20; PEND=""
  JSHA=$R20_DRAW20_JSON_SHA256; NSHA=$R20_DRAW20_NPZ_SHA256
  BRANCH=${R20_BRANCH:-claude/$BR-$K}; IDS=""
fi
ARMS=$(python3 -I realdash14/r20_kit_identity.py --arms $PEND) || { echo "R20_FAILED identity table (arms pending: $(python3 -I realdash14/r20_kit_identity.py --pending))"; exit 1; }
python3 -I realdash14/r20_kit_identity.py --check-frozen > /tmp/r20_check_$K.txt 2>&1 && grep -q "^FROZEN OK" /tmp/r20_check_$K.txt || { echo "R20_FAILED identity (frozen base / tree hash): $(tail -2 /tmp/r20_check_$K.txt | tr '\n' ' ')"; exit 1; }
PC=$(python3 -I realdash14/r20_kit_identity.py --primary-config) || { echo "R20_FAILED identity primary config"; exit 1; }      # review R10: assign, check, export
MC=$(python3 -I realdash14/r20_kit_identity.py --ml-configs) || { echo "R20_FAILED identity ML configs"; exit 1; }
CO=$(python3 -I realdash14/r20_kit_identity.py --candidate-overlay) || { echo "R20_FAILED candidate overlay record"; exit 1; }     # rows: candidate_overlay (null) + env_hardware
export RD14_FCABR_CONFIG="$PC" RD14_ML_CONFIGS="$MC" R20_CANDIDATE_OVERLAY="$CO"
sh pipeline/realdash14/materialize_r20.sh "$TIERDIR/$NAME.json" "$TIERDIR/${NAME}_windows.npz" "$TIERDIR/${NAME}_windows.sha256" > /dev/null || { echo "R20_FAILED materialize $K"; exit 1; }
export RD17_DATA=${RD17_DATA:-/home/user/r17data}
[ "$(sha256sum "$RD17_DATA/$NAME.json" | cut -d' ' -f1)" = "$JSHA" ] || { echo "R20_FAILED $NAME.json sha256 differs from the launch line"; exit 1; }
[ "$(sha256sum "$RD17_DATA/${NAME}_windows.npz" | cut -d' ' -f1)" = "$NSHA" ] || { echo "R20_FAILED ${NAME}_windows.npz sha256 differs from the launch line"; exit 1; }
rm -f "$RD17_DATA/DRAW19.json"                      # the converter cross-checks a DRAW19.json only when one travels with the files
python3 -I realdash14/r19_tier_convert.py --tier-dir "$RD17_DATA" --out-prefix "$RD17_DATA/${NAME}tier" --name "$NAME" > /dev/null || { echo "R20_FAILED converter refused"; exit 1; }
PREFIX=$RD17_DATA/${NAME}tier
TAG=$(echo "$BRANCH" | sed 's#^claude/##; s#[^A-Za-z0-9_-]#_#g')
JOBS=/tmp/r20_jobs_${TAG}.json
REP=""; [ -n "${R20_REPLAY_LIST:-}" ] && REP="--replay-list $R20_REPLAY_LIST --rep 1"
EXCL=""
if [ "$BR" = r20R ]; then                                   # review R5: a reassigned slice plays only the windows its first worker never rowed
  git fetch -q origin "+refs/heads/claude/r20-$K:refs/remotes/origin/claude/r20-$K" 2>/dev/null
  git show "origin/claude/r20-$K:realdash14/runs/r20/r20-$K.jsonl" > /tmp/r20_first_rows_$K.jsonl 2>/dev/null || : > /tmp/r20_first_rows_$K.jsonl
  python3 -I -c "
import json,sys
ids=set()
for x in open(sys.argv[1]):
    try: ids.add(int(json.loads(x)['i']))
    except (ValueError, KeyError): pass
json.dump(sorted(ids), open(sys.argv[2],'w'))" /tmp/r20_first_rows_$K.jsonl /tmp/r20_exclude_$K.json || { echo "R20_FAILED reassign exclusion list"; exit 1; }
  EXCL="--exclude-ids /tmp/r20_exclude_$K.json"
fi
python3 -I realdash14/r20_slices.py --tier-json "$RD17_DATA/$NAME.json" --windows-npz "$PREFIX" --arms "$ARMS" --W "$W" --K "$K" $IDS $REP $EXCL --out "$JOBS" > /dev/null || { echo "R20_FAILED slicer $K"; exit 1; }
PUSH="--push-branch $BRANCH"; [ "${R20_NOPUSH:-0}" = 1 ] && PUSH=""
LIM=""; [ -n "${R20_LIMIT:-}" ] && LIM="--limit $R20_LIMIT"
OUTDIR=$REPO/realdash14/runs/r20
LOG=/tmp/r20_${TAG}.log
cd "$REPO/abr_v2"; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
python3 ../realdash14/play20.py --jobs "$JOBS" --windows-npz "$PREFIX" --lanes "${R20_LANES:-4}" --play-s 100 --tag "$TAG" --outdir "$OUTDIR" --allowed-slots "$ARMS" $PUSH $LIM > "$LOG" 2>&1
RC=$?
cd "$REPO"
python3 -I realdash14/r20_complete.py --jobs "$JOBS" --rows "$OUTDIR/$TAG.jsonl" ${R20_LIMIT:+--limit $R20_LIMIT} --label "$K" && DONE=1 || DONE=0
if [ $DONE = 1 ] && [ -n "$PUSH" ]; then                   # review R6: DONE only if the rows are also complete on origin
  git fetch -q origin "+refs/heads/$BRANCH:refs/remotes/origin/$BRANCH" 2>/dev/null
  git show "origin/$BRANCH:realdash14/runs/r20/$TAG.jsonl" > /tmp/r20_remote_$TAG.jsonl 2>/dev/null || : > /tmp/r20_remote_$TAG.jsonl
  python3 -I realdash14/r20_complete.py --jobs "$JOBS" --rows /tmp/r20_remote_$TAG.jsonl ${R20_LIMIT:+--limit $R20_LIMIT} --label "$K origin" > /tmp/r20_remote_check_$TAG.txt || { DONE=0; echo "R20_RUN_FAILED $K rows not on origin ($(cat /tmp/r20_remote_check_$TAG.txt)); rerun the same line: it pushes again"; }
fi
grep -h "R20P_PLAYED\|lane failure\|row push failed" "$LOG" | tail -3
if [ $RC -eq 0 ] && [ $DONE = 1 ]; then echo "R20_RUN_DONE $K ($BRANCH; arms $ARMS)"; else echo "R20_RUN_FAILED $K rc $RC (rerun the same line; it resumes; log $LOG)"; fi
