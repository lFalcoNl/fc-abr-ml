#!/bin/sh
# R20 pilot 2 (plan 5.2 smoke + 5.3 pilot with the 8 confirmatory arms; development data = ALREADY-USED R19 windows, NOT blind). The R20 kit's
# confirmatory mechanics (identity table IDENTITY_R20.json, harness warm-up for every arm RD14_WARMUP=1, play20, fast-forward row pushes) on the
# slice files of pipeline/r20/pilot2 (sha256 checked against R20P2_DRAW.json), windows from the R19 draw (sha pinned).
#   RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r20p2_run.sh S [p2|p3]   S = 0..18; p2 = pilot 2 (default), p3 = pilot 3 (pipeline/r20/pilot3,
#   R20P3_DRAW.json, rows claude/r20p3-S): same mechanics, other window list.
# Rows: realdash14/runs/r20p2/r20p2-S.jsonl (+ .logs.jsonl.gz), pushed every 2 jobs to claude/r20p2-S; a rerun of the same line resumes.
# Optional: R20P2_BRANCH=<full branch name>, R20P2_NOPUSH=1, R20P2_LIMIT=<first N jobs>, R20P2_LANES (default 4).
set -u
S=${1:?slice}; ROUND=${2:-p2}
case "$ROUND" in p2) PDIR=pilot2; MAN=R20P2_DRAW.json; BRP=r20p2;; p3) PDIR=pilot3; MAN=R20P3_DRAW.json; BRP=r20p3;; *) echo "R20P2_FAILED round must be p2 or p3"; exit 1;; esac
case "$S" in ''|*[!0-9]*) echo "R20P2_FAILED slice must be a number 0..18 (got '$S')"; exit 1;; esac
[ "$S" -le 18 ] || { echo "R20P2_FAILED slice must be 0..18"; exit 1; }
# RD14_DECIDER_NICE=<n> (opt-in, all arms, scheduling only): measured without effect on the decision p99 (pipeline/r20/selfcheck/LATENCY.md), so off by default
export RD14_FCABR_ACCEL=${RD14_FCABR_ACCEL:-1}      # latency fix: compiled bit-identical batch-search transfer kernel, every ML arm (realdash14/fcabr_accel.py)
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_WARMUP=1 RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}
cd "$(dirname "$0")/../.."
REPO=$PWD
JSHA=cd9a1ff22d9e8751647e704cfe90842cd44d8ef6e47485038c9d08dd783a768e
NSHA=9d1c1df2d7c629ab33a345c85bc3bfa184ace8e836983dcf1b29b2d890190305
if [ "$RD14_FCABR_ACCEL" = 1 ]; then python3 -c "import numba" 2>/dev/null || { echo "R20P2_FAILED numba missing: run sh pipeline/realdash14/r20_accel_setup.sh"; exit 1; }; fi
python3 -I realdash14/sealed_guard.py > /dev/null || { echo "R20P2_FAILED sealed_guard"; exit 1; }
python3 -I realdash14/r20_sealed_check.py > /dev/null || { echo "R20P2_FAILED sealed or protected name in the tree"; exit 1; }
ARMS=$(python3 -I realdash14/r20_kit_identity.py --arms) || { echo "R20P2_FAILED identity table (arms pending: $(python3 -I realdash14/r20_kit_identity.py --pending))"; exit 1; }
python3 -I realdash14/r20_kit_identity.py --check-frozen > /tmp/r20p2_check_$S.txt 2>&1 && grep -q "^FROZEN OK" /tmp/r20p2_check_$S.txt || { echo "R20P2_FAILED identity: $(tail -2 /tmp/r20p2_check_$S.txt | tr '\n' ' ')"; exit 1; }
export RD14_FCABR_CONFIG=$(python3 -I realdash14/r20_kit_identity.py --primary-config)
export RD14_ML_CONFIGS=$(python3 -I realdash14/r20_kit_identity.py --ml-configs)
export R20_CANDIDATE_OVERLAY=$(python3 -I realdash14/r20_kit_identity.py --candidate-overlay) || { echo "R20P2_FAILED candidate overlay record"; exit 1; }
JOBS=pipeline/r20/$PDIR/slices/$S.json
python3 -I -c "
import json,hashlib,sys
m=json.load(open('pipeline/r20/$PDIR/$MAN'))['files']
sys.exit(0 if m.get('slices/$S.json')==hashlib.sha256(open('$JOBS','rb').read()).hexdigest() else 1)" || { echo "R20P2_FAILED slice file $JOBS differs from $MAN"; exit 1; }
sh pipeline/realdash14/materialize_r20.sh pipeline/r19/draw/draw19.json pipeline/r19/draw/draw19_windows.npz pipeline/r19/draw/draw19_windows.sha256 > /dev/null || { echo "R20P2_FAILED materialize"; exit 1; }
export RD17_DATA=${RD17_DATA:-/home/user/r17data}
[ "$(sha256sum "$RD17_DATA/draw19.json" | cut -d' ' -f1)" = "$JSHA" ] || { echo "R20P2_FAILED draw19.json sha256"; exit 1; }
[ "$(sha256sum "$RD17_DATA/draw19_windows.npz" | cut -d' ' -f1)" = "$NSHA" ] || { echo "R20P2_FAILED draw19_windows.npz sha256"; exit 1; }
rm -f "$RD17_DATA/DRAW19.json"
python3 -I realdash14/r19_tier_convert.py --tier-dir "$RD17_DATA" --out-prefix "$RD17_DATA/draw19tier" --name draw19 > /dev/null || { echo "R20P2_FAILED converter refused"; exit 1; }
BRANCH=${R20P2_BRANCH:-claude/$BRP-$S}
TAG=$(echo "$BRANCH" | sed 's#^claude/##; s#[^A-Za-z0-9_-]#_#g')
PUSH="--push-branch $BRANCH"; [ "${R20P2_NOPUSH:-0}" = 1 ] && PUSH=""
LIM=""; [ -n "${R20P2_LIMIT:-}" ] && LIM="--limit $R20P2_LIMIT"
OUTDIR=$REPO/realdash14/runs/$BRP
LOG=/tmp/r20p2_${TAG}.log
cd "$REPO/abr_v2"; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
python3 ../realdash14/play20.py --jobs "$REPO/$JOBS" --windows-npz "$RD17_DATA/draw19tier" --lanes "${R20P2_LANES:-4}" --play-s 100 --tag "$TAG" --outdir "$OUTDIR" --allowed-slots "$ARMS" $PUSH $LIM > "$LOG" 2>&1
RC=$?
cd "$REPO"
python3 -I realdash14/r20_complete.py --jobs "$JOBS" --rows "$OUTDIR/$TAG.jsonl" ${R20P2_LIMIT:+--limit $R20P2_LIMIT} --label "$PDIR $S" && DONE=1 || DONE=0
grep -h "R20P_PLAYED\|lane failure\|row push failed" "$LOG" | tail -3
if [ $RC -eq 0 ] && [ $DONE = 1 ]; then echo "R20P2_RUN_DONE $S $ROUND ($BRANCH)"; else echo "R20P2_RUN_FAILED $S rc $RC (rerun the same line; it resumes; log $LOG)"; fi
