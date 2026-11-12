#!/bin/sh
# R20 browser smoke / pilot run (plan 5.2 / 5.3; development data = already-used R19 windows, NOT blind). Thin wrapper with r19_run.sh's mechanics:
# same guards, same draw19 materialisation and converter (sha256 pinned below), same harness (harness14), player realdash14/play20.py (slice jobs, replay index,
# per-decision logs, fast-forward-only row pushes). Arms from pipeline/r20/IDENTITY_R20P.json: ml = R19n (RD14_FCABR_CONFIG), r20b = overlay r20b_5 (RD14_ML_CONFIGS).
#   RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r20p_run.sh smoke|pilot S
# Slice S of pipeline/r20/pilot/<kind>/slices/S.json (sha256 checked against pipeline/r20/pilot/R20P_DRAW.json). Rows: realdash14/runs/<br>/<br>_S.jsonl (+ .logs.jsonl.gz),
# pushed every 2 jobs to claude/r20s-S (smoke) or claude/r20p-S (pilot); a rerun of the same line resumes from the pushed rows.
# Optional: R20P_BRANCH=<full branch name> (e.g. claude/r20p-localtest), R20P_NOPUSH=1, R20P_LIMIT=<first N jobs>, R20P_LANES (default 4).
set -u
KIND=${1:?smoke|pilot}; S=${2:?slice}
case "$KIND" in smoke) BR=r20s;; pilot) BR=r20p;; *) echo "R20P_FAILED kind must be smoke or pilot"; exit 1;; esac
case "$S" in ''|*[!0-9]*) echo "R20P_FAILED slice must be a number 0..19 (got '$S')"; exit 1;; esac
[ "$S" -le 19 ] || { echo "R20P_FAILED slice must be 0..19"; exit 1; }
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}
cd "$(dirname "$0")/../.."
REPO=$PWD
DRAW_JSON_SHA=cd9a1ff22d9e8751647e704cfe90842cd44d8ef6e47485038c9d08dd783a768e
DRAW_NPZ_SHA=9d1c1df2d7c629ab33a345c85bc3bfa184ace8e836983dcf1b29b2d890190305
python3 -I realdash14/sealed_guard.py > /dev/null || { echo "R20P_FAILED sealed_guard"; exit 1; }
python3 -I realdash14/r19_sealed_check.py > /dev/null || { echo "R20P_FAILED sealed or protected name in the tree"; exit 1; }
python3 -I realdash14/r20_identity.py --check-frozen > /tmp/r20p_check_$S.txt 2>&1 && grep -q "^FROZEN OK" /tmp/r20p_check_$S.txt || { echo "R20P_FAILED identity (frozen base / tree hash): $(tail -2 /tmp/r20p_check_$S.txt | tr '\n' ' ')"; exit 1; }
export RD14_FCABR_CONFIG=$(python3 -I realdash14/r20_identity.py --primary-config)
export RD14_ML_CONFIGS=$(python3 -I realdash14/r20_identity.py --ml-configs)
JOBS=pipeline/r20/pilot/$KIND/slices/$S.json
python3 -I -c "
import json,hashlib,sys
m=json.load(open('pipeline/r20/pilot/R20P_DRAW.json'))['files']; k='$KIND/slices/$S.json'
sys.exit(0 if m.get(k)==hashlib.sha256(open('$JOBS','rb').read()).hexdigest() else 1)" || { echo "R20P_FAILED slice file $JOBS differs from R20P_DRAW.json"; exit 1; }
TIERDIR=pipeline/r19/draw
sh pipeline/realdash14/materialize_r19.sh "$TIERDIR/draw19.json" "$TIERDIR/draw19_windows.npz" "$TIERDIR/draw19_windows.sha256" "$TIERDIR/DRAW19.json" > /dev/null || { echo "R20P_FAILED materialize"; exit 1; }
export RD17_DATA=${RD17_DATA:-/home/user/r17data}
[ "$(sha256sum "$RD17_DATA/draw19.json" | cut -d' ' -f1)" = "$DRAW_JSON_SHA" ] || { echo "R20P_FAILED draw19.json sha256"; exit 1; }
[ "$(sha256sum "$RD17_DATA/draw19_windows.npz" | cut -d' ' -f1)" = "$DRAW_NPZ_SHA" ] || { echo "R20P_FAILED draw19_windows.npz sha256"; exit 1; }
python3 -I realdash14/r19_tier_convert.py --tier-dir "$RD17_DATA" --out-prefix "$RD17_DATA/r19tier" > /dev/null || { echo "R20P_FAILED converter refused"; exit 1; }
BRANCH=${R20P_BRANCH:-claude/$BR-$S}
TAG=$(echo "$BRANCH" | sed 's#^claude/##; s#[^A-Za-z0-9_-]#_#g')
PUSH="--push-branch $BRANCH"; [ "${R20P_NOPUSH:-0}" = 1 ] && PUSH=""
LIM=""; [ -n "${R20P_LIMIT:-}" ] && LIM="--limit $R20P_LIMIT"
OUTDIR=$REPO/realdash14/runs/$BR
LOG=/tmp/r20p_${TAG}.log
cd "$REPO/abr_v2"; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
python3 ../realdash14/play20.py --jobs "$REPO/$JOBS" --windows-npz "$RD17_DATA/r19tier" --lanes "${R20P_LANES:-4}" --play-s 100 --tag "$TAG" --outdir "$OUTDIR" $PUSH $LIM > "$LOG" 2>&1
RC=$?
cd "$REPO"
python3 -I -c "
import json,sys
jobs=json.load(open('$JOBS'))['jobs']; lim='${R20P_LIMIT:-}'
jobs=jobs[:int(lim)] if lim else jobs
want={(j['w'],j['rep']) for j in jobs}
try: rows=[json.loads(x) for x in open('$OUTDIR/$TAG.jsonl') if x.strip()]
except OSError: rows=[]
have={(r['i'],r['rep']) for r in rows}
err=sum(any('error' in a for a in r['arms'].values()) for r in rows)
herr=sum(any(a.get('harness_error') for a in r['arms'].values()) for r in rows)
print(f'R20P_ROWS $KIND $S {len(want & have)}/{len(want)} jobs, {err} with an arm error ({herr} harness)')
sys.exit(0 if want <= have else 1)" && DONE=1 || DONE=0
grep -h "R20P_PLAYED\|lane failure\|row push failed" "$LOG" | tail -3
if [ $RC -eq 0 ] && [ $DONE = 1 ]; then echo "R20P_RUN_DONE $KIND $S ($BRANCH)"; else echo "R20P_RUN_FAILED $KIND $S rc $RC (rerun the same line; it resumes; log $LOG)"; fi
