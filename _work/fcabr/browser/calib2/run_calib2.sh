#!/usr/bin/env bash
# =====================================================================
# FC-ABR BUFFER-AWARE calibration runner (calib2).
#
# Same closed-loop discipline as calib/run_calib.sh (per (profile,seed): a fresh
# container runs ewma_throughput warmup then fcabr; serial; resumable), but drives
# docker-compose.calib2.yml (the buffer-aware policy). Buffer-aware params are baked
# as policy defaults; leave FCABR_* unset to use them.
#
# Env: CAL_OUT (required), CAL_PROFILES, CAL_SEEDS, CAL_ALGOS, CAL_TAG,
#      optional FCABR_KAPPA/FCABR_BFLOOR (= kappaMin/bFloorMax override),
#      FCABR_BUFAWARE (0 => flat global-cal fallback).
# =====================================================================
set -u
ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/../../../.." && pwd)
cd "$ROOT_DIR"

FC_DIR="$ROOT_DIR/_work/fcabr/browser"
CAL_DIR="$FC_DIR/calib2"
COMPOSE="docker compose -f $CAL_DIR/docker-compose.calib2.yml --project-directory $FC_DIR"

OUT="${CAL_OUT:?set CAL_OUT}"
PROFILES="${CAL_PROFILES:-office_wifi_easy stable_wifi_easy lte_5g_handover starlink_obstruction_cluster}"
SEEDS="${CAL_SEEDS:-8}"
ALGOS="${CAL_ALGOS:-ewma_throughput,fcabr}"
TAG="${CAL_TAG:-calib2}"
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
echo "[$TAG] START $(date '+%F %H:%M:%S') — $TOTAL cells (ewma warmup + BUFFER-AWARE fcabr) -> $OUT"
for seed in $SEEDS; do
  for pr in $PROFILES; do
    DONE=$((DONE+1))
    fc="$OUT/R1_fcabr_${pr}_seed${seed}.json"
    dec="$OUT/R1_fcabr_${pr}_seed${seed}.fcabr_dec.json"
    if [ -f "$fc" ] && [ -f "$dec" ]; then
      echo "[$TAG] ($DONE/$TOTAL) skip ${pr} seed${seed} (present)"; continue
    fi
    echo "[$TAG] ($DONE/$TOTAL) run ${pr} seed${seed} $(date '+%H:%M:%S')"
    # Retry up to 3x on the transient Docker-Desktop API 500 (container-list race);
    # only retry when NO result was produced. Clean any orphan between attempts.
    for attempt in 1 2 3; do
      rm -rf "$TMP"; mkdir -p "$TMP"
      docker ps -aq --filter "name=fcabr-eval-runner" 2>/dev/null | xargs -r docker rm -f >/dev/null 2>&1
      FC_PROFILES="$pr" FC_SEEDS="$seed" FC_ALGORITHMS="$ALGOS" FC_ROUNDS=1 \
        FC_OUT="$TMP" FCABR_KAPPA="${FCABR_KAPPA:-}" FCABR_BFLOOR="${FCABR_BFLOOR:-}" \
        FCABR_BUFAWARE="${FCABR_BUFAWARE:-}" \
        FCABR_DELTA="${FCABR_DELTA:-}" FCABR_H="${FCABR_H:-}" FCABR_MAXUP="${FCABR_MAXUP:-}" \
        $COMPOSE run --rm fcabr-eval-runner > "$LOGS/${TAG}_${pr}_seed${seed}.log" 2>&1
      if [ -f "$TMP/R1_fcabr_${pr}_seed${seed}.json" ]; then break; fi
      echo "[$TAG] ($DONE/$TOTAL) attempt $attempt no result for ${pr} seed${seed}; retrying $(date '+%H:%M:%S')"
      docker ps -aq --filter "name=fcabr-eval-runner" 2>/dev/null | xargs -r docker rm -f >/dev/null 2>&1
      sleep 6
    done
    cp "$TMP"/R1_ewma_throughput_${pr}_seed${seed}.json "$OUT"/ 2>/dev/null
    cp "$TMP"/R1_fcabr_${pr}_seed${seed}.json "$OUT"/ 2>/dev/null
    cp "$TMP"/R1_fcabr_${pr}_seed${seed}.fcabr_dec.json "$OUT"/ 2>/dev/null
    if [ -f "$fc" ]; then
      st=$(python3 -c "import json;d=json.load(open('$fc'));print('stall_s=%.2f'%d['summary'].get('total_stall_duration_s',0))" 2>/dev/null)
      echo "[$TAG] ($DONE/$TOTAL) done ${pr} seed${seed} $st $(date '+%H:%M:%S')"
    else
      echo "[$TAG] ($DONE/$TOTAL) FAIL ${pr} seed${seed} (see $LOGS/${TAG}_${pr}_seed${seed}.log) $(date '+%H:%M:%S')"
    fi
  done
done
rm -rf "$TMP"
echo "[$TAG] COMPLETE $(date '+%F %H:%M:%S'): $(ls "$OUT"/R1_fcabr_*.json 2>/dev/null|grep -v fcabr_dec|wc -l|tr -d ' ') fcabr cells in $OUT"
