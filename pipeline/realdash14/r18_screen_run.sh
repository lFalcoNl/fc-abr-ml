#!/bin/sh
# R18 do-no-harm browser SCREEN, slice SLICE of NSLICES, replay REP (0|1): the 200 strict-slow windows of realdash14/lists/r18_screen200_{rp13,dev4}.json, arms R15 (ml) + A (ml_brcal) + B (ml_f1) + ThroughputRule
# INTERLEAVED in ONE play14 invocation per window (seeded order sha256("18s:<week>:<id+offset>:<REP>")), BLIND (RD14_BLIND=1), burned data, pushes claude/r18s-r<REP>-<SLICE>.
#   RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r18_screen_run.sh SLICE NSLICES REP
# R18S_ARMS overrides the arm list (e.g. drop a candidate the sim gate killed: R18S_ARMS=ml,ml_f1,dashjs_throughput). Only the ML labels in the arm list are configured and verified.
set -u
K=${1:?slice}; N=${2:?slices}; REP=${3:?replay 0|1}
case "$REP" in 0|1) ;; *) echo "R18S_FAILED rep must be 0 or 1"; exit 1;; esac
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_BLIND=1 RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}
BASE=srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch
A=${BASE}_brcal; B=${BASE}_bf0.15_g1.5
TREE_BASE=b92fedbae67c7104e1af5d9d061db5de11461ef9659fff5360b2a16de9b2adb1
TREE_A=f57854845bff8ca46b4a071bd0a06a4e26fa7f318847a2f7a6620d49cd327678
TREE_B=423c7f6315ac77e396ed1fc51c0d3bc164a5781b0389141cb34a53f99edf5e2e
export RD14_FCABR_CONFIG=$BASE
ARMS=${R18S_ARMS:-ml,ml_brcal,ml_f1,dashjs_throughput}
cd "$(dirname "$0")/../.."
REPO=$PWD
python3 -I realdash14/sealed_guard.py || { echo "R18S_FAILED sealed_guard $K $REP"; exit 1; }
sh pipeline/realdash14/materialize_r17.sh || { echo "R18S_FAILED materialize $K $REP"; exit 1; }
export RD17_DATA=${RD17_DATA:-/home/user/r17data}
TABLE=""; CHECK="ml=$BASE=$TREE_BASE"
for slot in $(echo "$ARMS" | tr ',' ' '); do
  case "$slot" in
    ml) ;;
    ml_brcal) CHECK="$CHECK ml_brcal=$A=$TREE_A"; TABLE="$TABLE\"brcal\":\"$A\"," ;;
    ml_f1) CHECK="$CHECK ml_f1=$B=$TREE_B"; TABLE="$TABLE\"f1\":\"$B\"," ;;
    dashjs_throughput) ;;
    *) echo "R18S_FAILED unknown arm $slot"; exit 1;;
  esac
done
for item in $CHECK; do                                       # frozen base of every configured ML label must verify and the tree hash must equal the registered one
  L=${item%%=*}; rest=${item#*=}; C=${rest%%=*}; T=${rest#*=}
  python3 -I -c "import sys; sys.path.insert(0,'pipeline/r14/fcabr'); from fcabr.frozen import verify; from fcabr.variants import named; n,t=sys.argv[1],sys.argv[2]; r=named.resolve(n); b=n if r is None else r[0].load_variant(r[1]).base; bad=verify(b); h=named.tree_sha256(n); print('FROZEN OK' if not bad and h==t else 'FROZEN/TREE MISMATCH %s' % (bad[:3] or h), n, h[:12])" "$C" "$T" | tee /tmp/r18s_check_$L.txt | grep -q "FROZEN OK" || { echo "R18S_FAILED identity $L ($C)"; exit 1; }
done
export RD14_ML_CONFIGS="{${TABLE%,}}"
cd "$REPO/abr_v2"; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
rc=0
for W in rp13 dev4; do
  OFF=0; [ "$W" = dev4 ] && OFF=200000
  WL=../realdash14/lists/r18_screen200_$W.json; SL="--slice $K/$N"
  if [ -n "${R18S_REPLAY_DIR:-}" ]; then WL=$R18S_REPLAY_DIR/r18s_replay_$W.json; SL=""; [ -s "$WL" ] || continue; fi        # re-play of listed windows only (branch prefix R18S_BRP, e.g. r18sH)
  python3 ../realdash14/play14.py --week $W --windows $WL $SL --lanes 4 --play-s 100 --arms $ARMS \
    --order-hash17 --id-offset $OFF --order-hash-prefix "18s:$W:" --order-hash-suffix ":$REP" \
    --tag r18s${R18S_TAGX:-}_${W}_r${REP}_$K --outdir ../realdash14/runs/r18screen --push-branch claude/${R18S_BRP:-r18s}-r$REP-$K > /tmp/r18s_${W}_r${REP}_$K.log 2>&1 \
    && echo "R18S_DONE $W slice=$K rep=$REP" || { echo "R18S_FAILED $W slice=$K rep=$REP (rerun the same line; it resumes)"; rc=1; }
done
exit $rc
