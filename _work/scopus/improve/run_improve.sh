#!/usr/bin/env bash
# =====================================================================
# Scopus Ф8 — policy-improvement evaluation.
#
#   advanced_improved = advanced_full's baked model + full safety layer
#                       + the variant-gated abundantSteadyTop top-rung release.
#
# 10 scenarios x 8 seeds x 1 arm = 80 sessions, one container per (profile,seed),
# SERIAL (never concurrent with any other Docker eval — CPU contention corrupts
# closed-loop timing). Resumable per cell: a cell is skipped once its JSON exists.
#
#   bash _work/scopus/improve/run_improve.sh
#   IMP_SEED_LIST="8 29"                bash _work/scopus/improve/run_improve.sh
#   IMP_ALGO_LIST=advanced_full IMP_SEED_LIST=8 IMP_PROFILE_LIST=office_wifi_easy \
#       OUT_DIR=_work/scopus/improve/_repro bash _work/scopus/improve/run_improve.sh  # spot-check
# =====================================================================
set -u
ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/../../.." && pwd)
cd "$ROOT_DIR"

IMP_DIR="$ROOT_DIR/_work/scopus/improve"
OUT="${OUT_DIR:-$IMP_DIR/results}"
LOGS="$IMP_DIR/logs"
COMPOSE="docker compose -f $IMP_DIR/docker-compose.improve.yml --project-directory $IMP_DIR"

# Never write into frozen paper evidence (audit finding B-M1 guard, mirrored here).
case "$OUT" in
  *heldout_isolated*) echo "[imp] REFUSING to write into frozen evidence path '$OUT'" >&2; exit 1;;
esac
if [ -f "$OUT/PROVENANCE.md" ]; then
  echo "[imp] REFUSING: '$OUT' contains PROVENANCE.md (frozen evidence)" >&2; exit 1
fi

mkdir -p "$OUT" "$LOGS"

PROFILES="${IMP_PROFILE_LIST:-stable_wifi_easy office_wifi_easy fake_recovery_mobile home_evening_mild_congestion lte_5g_handover wifi_roam_congested_ap dsl_crosstalk_retrain stadium_congestion_collapse starlink_obstruction_cluster train_tunnel_fades}"
SEEDS="${IMP_SEED_LIST:-8 29 47 61 13 37 71 91}"
ALGOS="${IMP_ALGO_LIST:-advanced_improved}"
N_ALGOS=$(printf '%s' "$ALGOS" | awk -F, '{print NF}')

# Refuse to start if any other pensieve/ablation/isolated/improved eval container is alive.
BUSY=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -E 'adaptive-ml-(pensieve|ablation|isolated|improved)' | grep -v adaptive-ml-improved || true)
if [ -n "$BUSY" ]; then
  echo "[imp] REFUSING: another eval container is running: $BUSY" >&2; exit 1
fi

for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done

TMP="$IMP_DIR/_run"
TOTAL=0; DONE=0
for seed in $SEEDS; do for pr in $PROFILES; do TOTAL=$((TOTAL+1)); done; done

echo "[imp] START $(date '+%F %H:%M:%S') — $TOTAL cells x $N_ALGOS arm ($ALGOS) into $OUT"
for seed in $SEEDS; do
  for pr in $PROFILES; do
    DONE=$((DONE+1))
    have=$(ls "$OUT"/*_${pr}_seed${seed}.json 2>/dev/null | wc -l | tr -d ' ')
    if [ "$have" -ge "$N_ALGOS" ]; then
      echo "[imp] ($DONE/$TOTAL) skip ${pr} seed${seed} ($have/$N_ALGOS)"; continue
    fi
    echo "[imp] ($DONE/$TOTAL) run ${pr} seed${seed} $(date '+%H:%M:%S')"
    rm -rf "$TMP"; mkdir -p "$TMP"
    IMP_PROFILES="$pr" IMP_SEEDS="$seed" IMP_ALGORITHMS="$ALGOS" IMP_ROUNDS=1 \
      IMP_OUT="$TMP" $COMPOSE run --rm improved-runner >> "$LOGS/improve_eval.log" 2>&1
    cp "$TMP"/*.json "$OUT"/ 2>/dev/null
    echo "[imp] ($DONE/$TOTAL) done ${pr} seed${seed} $(ls "$OUT"/*_${pr}_seed${seed}.json 2>/dev/null|wc -l|tr -d ' ')/$N_ALGOS $(date '+%H:%M:%S')"
  done
done
rm -rf "$TMP"
echo "[imp] COMPLETE $(date '+%F %H:%M:%S'): $(ls "$OUT"/*.json 2>/dev/null|wc -l) files in $OUT"
