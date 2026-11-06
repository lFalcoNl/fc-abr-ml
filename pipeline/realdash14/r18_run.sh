#!/bin/sh
# R18 (PRE-FREEZE, NOT REGISTERED): one tier, ALL FIVE arms (R15 = frozen fcabr base, ThroughputRule, BOLA, RobustMPC, Fugu) on every window, interleaved per window (arm order = seeded permutation of the sorted
# arms, seed sha256("18:" + list id)), BLIND (RD14_BLIND=1, row_sha256), slice K of N STRIDED (list id % N == K). Pushes claude/r18-K (R18_BR overrides the prefix: r18H for HARNESS re-plays).
#   RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r18_run.sh K N TIERDIR      TIERDIR = repo-relative directory of draw18's tierR.json + tierR_windows.npz
#   R18_REPLAY_LIST=<replay file from r18_report.py> restricts the run to the listed HARNESS (window, arm) sessions' windows (full windows, no slicing)
set -u
K=${1:?slice}; N=${2:?slices}; TIERDIR=${3:?repo-relative directory of the draw18 tier files}
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_BLIND=1 RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}
BASE=srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch
export RD14_FCABR_CONFIG=$BASE
BR=${R18_BR:-r18}
cd "$(dirname "$0")/../.."
REPO=$PWD
python3 -I realdash14/sealed_guard.py || exit 1
sh pipeline/realdash14/materialize_r17.sh "$TIERDIR/tierR.json" "$TIERDIR/tierR_windows.npz" || exit 1
export RD17_DATA=${RD17_DATA:-/home/user/r17data}
python3 -I realdash14/r18_tier_convert.py --tier-dir "$RD17_DATA" --out-prefix "$RD17_DATA/r18tier" || exit 1
PREFIX=$RD17_DATA/r18tier
python3 -I -c "import sys; sys.path.insert(0,'pipeline/r14/fcabr'); from fcabr.frozen import verify; from fcabr.variants import named; n=sys.argv[1]; bad=verify(n); print('FROZEN OK' if not bad else 'FROZEN MISMATCH %s' % bad[:3], n, named.tree_sha256(n))" "$BASE" | tee /tmp/r18_check.txt | grep -q "FROZEN OK" || { echo "R18_FAILED: frozen base does not verify"; exit 1; }
LIST="${PREFIX}_ids.json"; SL="--slice $K/$N"
if [ -n "${R18_REPLAY_LIST:-}" ]; then python3 -c "import json,sys; print(json.dumps(sorted({int(w) for w in json.load(open(sys.argv[1]))})))" "$R18_REPLAY_LIST" > /tmp/r18_replay_ids.json; LIST=/tmp/r18_replay_ids.json; SL=""; fi
cd "$REPO/abr_v2"; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
python3 ../realdash14/play14.py --week r18tier --windows "$LIST" --windows-npz "$PREFIX" $SL --lanes 4 --play-s 100 --arms ml,dashjs_throughput,dashjs_bola,robustmpc,fugu \
  --order-seed 18 --order-hash17 --order-hash-prefix 18: --id-offset 0 --tag r18_$K --outdir ../realdash14/runs/r18 --push-branch claude/$BR-$K > /tmp/r18_$K.log 2>&1 && echo "R18_RUN_DONE $K" || echo "R18_RUN_FAILED $K (rerun the same line; it resumes)"
