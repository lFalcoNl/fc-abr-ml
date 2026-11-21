#!/usr/bin/env bash
# =====================================================================
# Scopus Ф8 — RETRAINED-MODEL smoke (seed 8 only).
#
# Runs BOTH advanced_full (retrained model + full safety layer, no guard) and
# advanced_improved (retrained model + abundantSteadyTop guard) on 4 traces:
#   easy   : office_wifi_easy, stable_wifi_easy
#   cliffs : lte_5g_handover, starlink_obstruction_cluster
# One container per (profile) running both algos SERIALLY inside; containers run
# SERIALLY across profiles (never concurrent — CPU contention corrupts closed-loop
# timing). Resumable per (algo,profile) cell. Output isolated from the old 44-feat
# improve results.
#
#   bash _work/scopus/improve/retrain_eval/run_smoke.sh
# =====================================================================
set -u
ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/../../../.." && pwd)
cd "$ROOT_DIR"

RE_DIR="$ROOT_DIR/_work/scopus/improve/retrain_eval"
OUT="${OUT_DIR:-$RE_DIR/_smoke}"
LOGS="$RE_DIR/logs"
COMPOSE="docker compose -f $RE_DIR/docker-compose.retrain_eval.yml --project-directory $RE_DIR"

# Never write into frozen paper evidence.
case "$OUT" in
  *heldout_isolated*|*campaign/results*) echo "[smoke] REFUSING to write into frozen evidence path '$OUT'" >&2; exit 1;;
esac

mkdir -p "$OUT" "$LOGS"

PROFILES="${SMOKE_PROFILES:-office_wifi_easy stable_wifi_easy lte_5g_handover starlink_obstruction_cluster}"
SEED="${SMOKE_SEED:-8}"
# ewma_throughput runs FIRST as a WARMUP ABSORBER: the first session in a fresh
# container gets a starved/cold-start warmup (browser JIT + buffer build from 0),
# which was shown to spuriously oscillate the ML arm. The campaign avoids this by
# running advanced_full LAST (5th, after ewma/mpc/bola/pensieve). Here ewma absorbs
# the cold start so BOTH ML arms (advanced_full, advanced_improved) run WARM, matching
# the campaign's warmup condition. The ewma cell is a throwaway sanity classic.
ALGOS="${SMOKE_ALGOS:-ewma_throughput,advanced_full,advanced_improved}"
N_ALGOS=$(printf '%s' "$ALGOS" | awk -F, '{print NF}')

# Refuse to start if any other eval container is alive (serial discipline).
BUSY=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -E 'adaptive-ml-(pensieve|ablation|isolated|improved|retrain-eval)' || true)
if [ -n "$BUSY" ]; then
  echo "[smoke] REFUSING: another eval container is running: $BUSY" >&2; exit 1
fi

for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done

TMP="$RE_DIR/_run"
TOTAL=$(printf '%s\n' $PROFILES | wc -l | tr -d ' ')
DONE=0
echo "[smoke] START $(date '+%F %H:%M:%S') — $TOTAL profiles x $N_ALGOS algos ($ALGOS) seed$SEED into $OUT"
for pr in $PROFILES; do
  DONE=$((DONE+1))
  have=$(ls "$OUT"/*_${pr}_seed${SEED}.json 2>/dev/null | wc -l | tr -d ' ')
  if [ "$have" -ge "$N_ALGOS" ]; then
    echo "[smoke] ($DONE/$TOTAL) skip ${pr} ($have/$N_ALGOS present)"; continue
  fi
  echo "[smoke] ($DONE/$TOTAL) run ${pr} seed${SEED} $(date '+%H:%M:%S')"
  rm -rf "$TMP"; mkdir -p "$TMP"
  RE_PROFILES="$pr" RE_SEEDS="$SEED" RE_ALGORITHMS="$ALGOS" RE_ROUNDS=1 \
    RE_OUT="$TMP" $COMPOSE run --rm retrain-eval-runner > "$LOGS/smoke_${pr}_seed${SEED}.log" 2>&1
  cp "$TMP"/*.json "$OUT"/ 2>/dev/null
  n=$(ls "$OUT"/*_${pr}_seed${SEED}.json 2>/dev/null|wc -l|tr -d ' ')
  echo "[smoke] ($DONE/$TOTAL) done ${pr} $n/$N_ALGOS $(date '+%H:%M:%S')"
done
rm -rf "$TMP"
echo "[smoke] COMPLETE $(date '+%F %H:%M:%S'): $(ls "$OUT"/*.json 2>/dev/null|wc -l) files in $OUT"
