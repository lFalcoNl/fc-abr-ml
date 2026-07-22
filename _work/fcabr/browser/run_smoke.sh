#!/usr/bin/env bash
# =====================================================================
# FC-ABR browser smoke (seed 8 only).
#
# Runs `fcabr` on 4 traces:
#   abundant : office_wifi_easy, stable_wifi_easy   (the Ф8-ceiling scenario)
#   cliffs   : lte_5g_handover, starlink_obstruction_cluster
# ewma_throughput runs FIRST per container as a WARMUP ABSORBER (browser JIT +
# buffer-from-0 cold start), so fcabr runs WARM -- matching the campaign, where ML
# runs last (5th) after ewma/mpc/bola/pensieve. The ewma cell is a throwaway classic.
# One container per profile runs both algos SERIALLY; containers run SERIALLY across
# profiles (CPU contention corrupts closed-loop timing). Resumable per (profile).
#
#   bash _work/fcabr/browser/run_smoke.sh
# =====================================================================
set -u
ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/../../.." && pwd)
cd "$ROOT_DIR"

FC_DIR="$ROOT_DIR/_work/fcabr/browser"
OUT="${OUT_DIR:-$FC_DIR/_smoke}"
LOGS="$FC_DIR/logs"
COMPOSE="docker compose -f $FC_DIR/docker-compose.fcabr.yml --project-directory $FC_DIR"

# Never write into frozen paper evidence.
case "$OUT" in
  *heldout_isolated*|*campaign/results*|*paper_artifacts*) echo "[smoke] REFUSING to write into frozen evidence path '$OUT'" >&2; exit 1;;
esac

mkdir -p "$OUT" "$LOGS"

PROFILES="${FC_SMOKE_PROFILES:-office_wifi_easy stable_wifi_easy lte_5g_handover starlink_obstruction_cluster}"
SEED="${FC_SMOKE_SEED:-8}"
ALGOS="${FC_SMOKE_ALGOS:-ewma_throughput,fcabr}"
N_ALGOS=$(printf '%s' "$ALGOS" | awk -F, '{print NF}')

# Refuse to start if any other eval container is alive (serial discipline).
BUSY=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -E 'adaptive-ml-(pensieve|ablation|isolated|improved|retrain-eval|fcabr-eval)' || true)
if [ -n "$BUSY" ]; then
  echo "[smoke] REFUSING: another eval container is running: $BUSY" >&2; exit 1
fi

for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done

TMP="$FC_DIR/_run"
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
  FC_PROFILES="$pr" FC_SEEDS="$SEED" FC_ALGORITHMS="$ALGOS" FC_ROUNDS=1 \
    FC_OUT="$TMP" $COMPOSE run --rm fcabr-eval-runner > "$LOGS/smoke_${pr}_seed${SEED}.log" 2>&1
  cp "$TMP"/*.json "$OUT"/ 2>/dev/null
  n=$(ls "$OUT"/*_${pr}_seed${SEED}.json 2>/dev/null|wc -l|tr -d ' ')
  echo "[smoke] ($DONE/$TOTAL) done ${pr} $n/$N_ALGOS $(date '+%H:%M:%S')"
done
rm -rf "$TMP"
echo "[smoke] COMPLETE $(date '+%F %H:%M:%S'): $(ls "$OUT"/*.json 2>/dev/null|wc -l) files in $OUT"
