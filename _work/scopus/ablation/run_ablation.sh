#!/usr/bin/env bash
# =====================================================================
# Scopus Ф4 — architecture ablation campaign.
#
#   advanced_full        = model + hand-tuned causal safety-and-capture layer
#   advanced_model_only  = SAME baked model, safety layer bypassed
#
# 10 scenarios x 8 seeds x 2 arms = 160 sessions. Both arms run inside the
# SAME container run for a given (profile, seed), so the pairing is internally
# valid: identical trace, identical image, adjacent in time on the same host.
#
# Resumable per (profile, seed): a cell is skipped once both arms' JSONs exist.
#
#   bash _work/scopus/ablation/run_ablation.sh
#   ABL_SEED_LIST="8 29" bash _work/scopus/ablation/run_ablation.sh
# =====================================================================
set -u
ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/../../.." && pwd)
cd "$ROOT_DIR"

ABL_DIR="$ROOT_DIR/_work/scopus/ablation"
OUT="${OUT_DIR:-$ABL_DIR/results}"
LOGS="$ABL_DIR/logs"
COMPOSE="docker compose -f $ABL_DIR/docker-compose.ablation.yml --project-directory $ABL_DIR"

# Never write into frozen paper evidence (audit finding B-M1 guard, mirrored here).
case "$OUT" in
  *heldout_isolated*) echo "[abl] REFUSING to write into frozen evidence path '$OUT'" >&2; exit 1;;
esac
if [ -f "$OUT/PROVENANCE.md" ]; then
  echo "[abl] REFUSING: '$OUT' contains PROVENANCE.md (frozen evidence)" >&2; exit 1
fi

mkdir -p "$OUT" "$LOGS"

PROFILES="stable_wifi_easy office_wifi_easy fake_recovery_mobile home_evening_mild_congestion lte_5g_handover wifi_roam_congested_ap dsl_crosstalk_retrain stadium_congestion_collapse starlink_obstruction_cluster train_tunnel_fades"
SEEDS="${ABL_SEED_LIST:-8 29 47 61 13 37 71 91}"
ALGOS="${ABL_ALGO_LIST:-advanced_full,advanced_model_only}"
N_ALGOS=$(printf '%s' "$ALGOS" | awk -F, '{print NF}')

for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done

TMP="$ABL_DIR/_run"
TOTAL=0; DONE=0
for seed in $SEEDS; do for pr in $PROFILES; do TOTAL=$((TOTAL+1)); done; done

echo "[abl] START $(date '+%F %H:%M:%S') — $TOTAL cells x $N_ALGOS arms into $OUT"
for seed in $SEEDS; do
  for pr in $PROFILES; do
    DONE=$((DONE+1))
    have=$(ls "$OUT"/*_${pr}_seed${seed}.json 2>/dev/null | wc -l | tr -d ' ')
    if [ "$have" -ge "$N_ALGOS" ]; then
      echo "[abl] ($DONE/$TOTAL) skip ${pr} seed${seed} ($have/$N_ALGOS)"; continue
    fi
    echo "[abl] ($DONE/$TOTAL) run ${pr} seed${seed} $(date '+%H:%M:%S')"
    rm -rf "$TMP"; mkdir -p "$TMP"
    ABL_PROFILES="$pr" ABL_SEEDS="$seed" ABL_ALGORITHMS="$ALGOS" ABL_ROUNDS=1 \
      ABL_OUT="$TMP" $COMPOSE run --rm ablation-runner >> "$LOGS/ablation_eval.log" 2>&1
    cp "$TMP"/*.json "$OUT"/ 2>/dev/null
    echo "[abl] ($DONE/$TOTAL) done ${pr} seed${seed} $(ls "$OUT"/*_${pr}_seed${seed}.json 2>/dev/null|wc -l|tr -d ' ')/$N_ALGOS $(date '+%H:%M:%S')"
  done
done
rm -rf "$TMP"
echo "[abl] COMPLETE $(date '+%F %H:%M:%S'): $(ls "$OUT"/*.json 2>/dev/null|wc -l) files in $OUT"
