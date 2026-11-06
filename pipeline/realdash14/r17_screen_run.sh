#!/bin/sh
# R17 browser screen, slice K of N: the 416 strict-slow windows of the R16 PRIMARY (lists r17_screen_{rp13,dev4}), arms R15 + the two R17 candidates + ThroughputRule INTERLEAVED in ONE play14
# invocation per window (R17_REPLAY_LIST=<replay_windows.json> restricts the run to the listed HARNESS windows) (per-window seeded random arm order, order seed 17), BLIND (RD14_BLIND=1), burned data, pushes claude/r17-screen-K (R17_BR=r17-screenR for reassigned slices, R17_BR=r17H for full-window re-plays: branch claude/r17H-K).
#   R17_CONFIGS="f1=<F1 config name> f2=<F2 config name>" [R17_BR=r17-screen] RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r17_screen_run.sh K N
# R15 = ml (RD14_FCABR_CONFIG = frozen base B). The F1/F2 names are W6's registered names; before play the frozen BASE of every name must verify and the identity hash is printed.
set -u
K=${1:?slice}; N=${2:?slices}
[ -n "${R17_CONFIGS:-}" ] || { echo "R17_SCREEN_FAILED: set R17_CONFIGS=\"f1=<name> f2=<name>\" (W6's registered names)"; exit 1; }
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_BLIND=1 RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}
BASE=srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch
export RD14_FCABR_CONFIG=$BASE
BR=${R17_BR:-r17-screen}
cd "$(dirname "$0")/../.."
REPO=$PWD
python3 -I realdash14/sealed_guard.py || exit 1
sh pipeline/realdash14/materialize_r17.sh || exit 1           # fresh containers: write + verify the large tracked inputs outside the repo
export RD17_DATA=${RD17_DATA:-/home/user/r17data}
ARMS=ml; TABLE=""
for pair in $R17_CONFIGS; do
  L=${pair%%=*}; C=${pair#*=}
  python3 -I -c "import sys; sys.path.insert(0,'pipeline/r14/fcabr'); from fcabr.frozen import verify; from fcabr.variants import named; n=sys.argv[1]; r=named.resolve(n); b=n if r is None else r[0].load_variant(r[1]).base; bad=verify(b); print('FROZEN OK' if not bad else 'FROZEN MISMATCH %s' % bad[:3], n, named.tree_sha256(n)[:12])" "$C" | tee /tmp/r17_check_$L.txt | grep -q "FROZEN OK" || { echo "R17_SCREEN_FAILED config $C ($L): frozen base does not verify / name unknown"; exit 1; }
  ARMS="$ARMS,ml_$L"; TABLE="$TABLE\"$L\":\"$C\","
done
export RD14_ML_CONFIGS="{${TABLE%,}}"
ARMS="$ARMS,dashjs_throughput"
cd "$REPO/abr_v2"; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
for W in rp13 dev4; do
  OFF=0; [ "$W" = dev4 ] && OFF=200000
  LIST=../realdash14/lists/r17_screen_$W.json; SL="--slice $K/$N"
  if [ -n "${R17_REPLAY_LIST:-}" ]; then      # K1: a re-play covers ONLY the HARNESS windows listed in replay_windows.json (full windows, all arms); no slicing
    python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(json.dumps(d.get(sys.argv[2], [])))" "$R17_REPLAY_LIST" "$W" > /tmp/r17_replay_$W.json
    [ "$(cat /tmp/r17_replay_$W.json)" = "[]" ] && continue
    LIST=/tmp/r17_replay_$W.json; SL=""
  fi
  python3 ../realdash14/play14.py --week $W --windows $LIST $SL --lanes 4 --play-s 100 --arms $ARMS --order-seed 17 --order-hash17 --id-offset $OFF \
    --tag r17scr_${W}_$K --outdir ../realdash14/runs/r17screen --push-branch claude/$BR-$K > /tmp/r17scr_${W}_$K.log 2>&1 || echo "play14 $W failed (rerun to resume)"
done
echo R17_SCREEN_RUN_DONE
