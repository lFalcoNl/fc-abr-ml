#!/bin/sh
# R16 multi-arm browser candidate screen, slice K of N, burned slow windows, NON-blind (observe-only). Paired: every ML config plays the SAME windows.
#   sh pipeline/realdash14/screen_run.sh K N            -> realdash14/runs/screen/screen_<label>_{rp13,rp9}_K.jsonl(+.logs.jsonl.gz), pushed to claude/r14-w1-screen-K
# ML configs: SCREEN_CFGS="label=config_name label=config_name ..." (config_name = file stem in pipeline/r14/fcabr/fcabr/configs; default: r15 only). The label r15 runs with
# ThroughputRule + BOLA (arms ml,dashjs_throughput,dashjs_bola); every other label runs the ML arm only. EVERY config must have its own committed manifest
# (fcabr/frozen/<name>.json, tools/freeze.py): it is checked with freeze.py --check before play, and the tree hash goes into the logs of that run.
set -u
K=${1:-0}; N=${2:-1}
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}
R15=srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch
CFGS=${SCREEN_CFGS:-r15=$R15}
BR=${SCREEN_BR:-screen}
cd "$(dirname "$0")/../.."
REPO=$PWD
for pair in $CFGS; do
  L=${pair%%=*}; C=${pair#*=}
  python3 -I pipeline/r14/fcabr/tools/freeze.py "$C" --check | grep -q "FROZEN OK" || { echo "SCREEN_FAILED config $C ($L): fcabr tree differs from its manifest (or no manifest)"; exit 1; }
done
for pair in $CFGS; do
  L=${pair%%=*}; C=${pair#*=}
  export RD14_FCABR_CONFIG=$REPO/pipeline/r14/fcabr/fcabr/configs/$C.json
  [ "$L" = r15 ] && ARMS=ml,dashjs_throughput,dashjs_bola || ARMS=ml
  cd "$REPO/abr_v2"; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
  for W in rp13 rp9; do
    python3 ../realdash14/play14.py --week $W --windows ../realdash14/lists/screen200_$W.json --slice $K/$N --lanes 4 --play-s 100 --arms $ARMS \
      --tag screen_${L}_${W}_$K --outdir ../realdash14/runs/screen --push-branch claude/r14-w1-$BR-$K > /tmp/screen_${L}_${W}_$K.log 2>&1 || echo "play14 $L $W failed (rerun to resume)"
  done
  cd "$REPO"
done
echo SCREEN_RUN_DONE
