#!/bin/sh
# R16 multi-arm browser candidate screen, slice K of N, burned slow windows, NON-blind (observe-only). Paired: every ML config plays the SAME windows.
#   sh pipeline/realdash14/screen_run.sh K N            -> realdash14/runs/screen/screen_<label>_{rp13,rp9}_K.jsonl(+.logs.jsonl.gz), pushed to claude/r14-w1-screen-K
# ML configs: SCREEN_CFGS="label=name ..." (name = a config or an R16 variant name of fcabr/variants/named.py; default = the 5 R16 screen arms). Label r15 runs with ThroughputRule + BOLA
# (arms ml,dashjs_throughput,dashjs_bola); every other label runs the ML arm only. Before play each name is checked: the frozen BASE must verify (fcabr.frozen.verify == []); the
# variant's identity hash is printed and goes into the logs (extra.meta.candidate) of that run. SCREEN_LIST = window list prefix in realdash14/lists (default screen_primary).
set -u
K=${1:-0}; N=${2:-1}
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}
R15=srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch
CFGS=${SCREEN_CFGS:-"r15=$R15 c1a=${R15}_bm0.3 c1b=${R15}_bm0.6 c2a=${R15}_bro0.0188 c4=${R15}_rfB4_m0.2"}
LIST=${SCREEN_LIST:-screen_primary}
BR=${SCREEN_BR:-screen}
cd "$(dirname "$0")/../.."
REPO=$PWD
python3 -I realdash14/sealed_guard.py || exit 1          # R17: sealed stage paths must be absent
for pair in $CFGS; do
  L=${pair%%=*}; C=${pair#*=}
  python3 -I -c "import sys; sys.path.insert(0,'pipeline/r14/fcabr'); from fcabr.frozen import verify; from fcabr.variants import named; n=sys.argv[1]; r=named.resolve(n); b=n if r is None else r[0].load_variant(r[1]).base; bad=verify(b); print('FROZEN OK' if not bad else 'FROZEN MISMATCH %s' % bad[:3], n, named.tree_sha256(n)[:12])" "$C" | tee /tmp/screen_check_$L.txt | grep -q "FROZEN OK" || { echo "SCREEN_FAILED config $C ($L): frozen base does not verify / name unknown"; exit 1; }
done
for pair in $CFGS; do
  L=${pair%%=*}; C=${pair#*=}
  export RD14_FCABR_CONFIG=$C
  [ "$L" = r15 ] && ARMS=ml,dashjs_throughput,dashjs_bola || ARMS=ml
  cd "$REPO/abr_v2"; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
  for W in ${SCREEN_WEEKS:-rp13 rp9 dev4}; do
    [ -f "$REPO/realdash14/lists/${LIST}_$W.json" ] || continue            # e.g. the secondary list screen200 has no dev4 part
    python3 ../realdash14/play14.py --week $W --windows ../realdash14/lists/${LIST}_$W.json --slice $K/$N --lanes 4 --play-s 100 --arms $ARMS \
      --tag screen_${L}_${W}_$K --outdir ../realdash14/runs/screen --push-branch claude/r14-w1-$BR-$K > /tmp/screen_${L}_${W}_$K.log 2>&1 || echo "play14 $L $W failed (rerun to resume)"
  done
  cd "$REPO"
done
echo SCREEN_RUN_DONE
