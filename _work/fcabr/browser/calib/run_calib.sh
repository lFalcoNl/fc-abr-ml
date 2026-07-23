#!/usr/bin/env bash
# =====================================================================
# FC-ABR browser-calibration runner.
#
# Runs the calibrated/instrumented fcabr (via docker-compose.calib.yml, which mounts
# calib/stack over the pinned fcabr-eval image) on a set of (profile, seed) cells.
# Per cell: a fresh container runs `ewma_throughput` (warmup absorber, throwaway)
# then `fcabr` -- fcabr is experiment #2 in a fresh browser, EXACTLY the condition
# the dev-4 campaign scored fcabr under (run_paired_campaign.sh: ewma warmup then
# fcabr). One container per (profile,seed); containers run SERIALLY (CPU contention
# corrupts closed-loop timing). Resumable per cell. Emits, per fcabr cell, the main
# result JSON + a `.fcabr_dec.json` per-chunk certificate decision-log sidecar.
#
# Env:
#   CAL_OUT     (required) output dir for result JSONs + sidecars
#   CAL_PROFILES  space-separated profiles       (default: the 5 cliffs)
#   CAL_SEEDS     space-separated seeds           (default: 7 42 123 999 training)
#   CAL_ALGOS     comma-separated                 (default: ewma_throughput,fcabr)
#   FCABR_KAPPA / FCABR_BFLOOR   calibration knobs (default: unset => sim certificate)
#   CAL_TAG       label for logs                  (default: calib)
#
#   CAL_OUT=... CAL_SEEDS="7 42" FCABR_KAPPA=0.7 FCABR_BFLOOR=2 bash run_calib.sh
# =====================================================================
set -u
ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/../../../.." && pwd)
cd "$ROOT_DIR"

FC_DIR="$ROOT_DIR/_work/fcabr/browser"
CAL_DIR="$FC_DIR/calib"
COMPOSE="docker compose -f $CAL_DIR/docker-compose.calib.yml --project-directory $FC_DIR"

OUT="${CAL_OUT:?set CAL_OUT}"
PROFILES="${CAL_PROFILES:-lte_5g_handover starlink_obstruction_cluster dsl_crosstalk_retrain train_tunnel_fades wifi_roam_congested_ap}"
SEEDS="${CAL_SEEDS:-7 42 123 999}"
ALGOS="${CAL_ALGOS:-ewma_throughput,fcabr}"
TAG="${CAL_TAG:-calib}"
LOGS="$CAL_DIR/logs"

# Never write into frozen paper evidence.
case "$OUT" in
  *heldout_isolated*|*paper_artifacts*|*campaign/results*) echo "[$TAG] REFUSING to write into frozen evidence path '$OUT'" >&2; exit 1;;
esac

mkdir -p "$OUT" "$LOGS"

# Serial discipline: refuse if ANY adaptivemlstreaming eval container is alive.
BUSY=$(docker ps --format '{{.Image}} {{.Names}}' 2>/dev/null | grep -i 'adaptivemlstreaming' || true)
if [ -n "$BUSY" ]; then
  echo "[$TAG] REFUSING: an eval container is already running:" >&2
  echo "$BUSY" >&2
  exit 1
fi

for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done
docker info >/dev/null 2>&1 || { echo "[$TAG] Docker daemon not available" >&2; exit 1; }

TMP="$CAL_DIR/_run"
TOTAL=0; for s in $SEEDS; do for p in $PROFILES; do TOTAL=$((TOTAL+1)); done; done
DONE=0
echo "[$TAG] START $(date '+%F %H:%M:%S') — $TOTAL cells (ewma warmup + fcabr) kappa=${FCABR_KAPPA:-sim} bFloor=${FCABR_BFLOOR:-sim} -> $OUT"
for seed in $SEEDS; do
  for pr in $PROFILES; do
    DONE=$((DONE+1))
    fc="$OUT/R1_fcabr_${pr}_seed${seed}.json"
    dec="$OUT/R1_fcabr_${pr}_seed${seed}.fcabr_dec.json"
    if [ -f "$fc" ] && [ -f "$dec" ]; then
      echo "[$TAG] ($DONE/$TOTAL) skip ${pr} seed${seed} (present)"; continue
    fi
    echo "[$TAG] ($DONE/$TOTAL) run ${pr} seed${seed} $(date '+%H:%M:%S')"
    rm -rf "$TMP"; mkdir -p "$TMP"
    FC_PROFILES="$pr" FC_SEEDS="$seed" FC_ALGORITHMS="$ALGOS" FC_ROUNDS=1 \
      FC_OUT="$TMP" FCABR_KAPPA="${FCABR_KAPPA:-}" FCABR_BFLOOR="${FCABR_BFLOOR:-}" \
      FCABR_DELTA="${FCABR_DELTA:-}" FCABR_H="${FCABR_H:-}" FCABR_MAXUP="${FCABR_MAXUP:-}" \
      $COMPOSE run --rm fcabr-eval-runner > "$LOGS/${TAG}_${pr}_seed${seed}.log" 2>&1
    # copy result JSONs + decision sidecars (ignore validator/exit noise; trust files)
    cp "$TMP"/R1_ewma_throughput_${pr}_seed${seed}.json "$OUT"/ 2>/dev/null
    cp "$TMP"/R1_fcabr_${pr}_seed${seed}.json "$OUT"/ 2>/dev/null
    cp "$TMP"/R1_fcabr_${pr}_seed${seed}.fcabr_dec.json "$OUT"/ 2>/dev/null
    if [ -f "$fc" ]; then
      st=$(python3 -c "import json,sys;d=json.load(open('$fc'));print('stall_s=%.2f n_dec=%s'%(d['summary'].get('total_stall_duration_s',0), 'dec' if __import__('os').path.exists('$dec') else 'NODEC'))" 2>/dev/null)
      echo "[$TAG] ($DONE/$TOTAL) done ${pr} seed${seed} $st $(date '+%H:%M:%S')"
    else
      echo "[$TAG] ($DONE/$TOTAL) FAIL ${pr} seed${seed} (no result; see $LOGS/${TAG}_${pr}_seed${seed}.log) $(date '+%H:%M:%S')"
    fi
  done
done
rm -rf "$TMP"
echo "[$TAG] COMPLETE $(date '+%F %H:%M:%S'): $(ls "$OUT"/R1_fcabr_*.json 2>/dev/null|grep -v fcabr_dec|wc -l|tr -d ' ') fcabr cells in $OUT"
