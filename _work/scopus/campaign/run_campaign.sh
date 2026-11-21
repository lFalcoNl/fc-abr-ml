#!/usr/bin/env bash
# =====================================================================
# Scopus Ф3 — 5-CONTROLLER held-out campaign.
#
#   ewma_throughput, robust_mpc, bola_enhanced  (paper classic roster)
#   pensieve_trained                            (trained A2C Pensieve baseline)
#   advanced_full                               (the proposed controller)
#
# 10 scenarios x up to 8 seeds x 5 controllers = up to 400 sessions, ALL in the
# SAME pinned image so the testbed matches for every controller (clean paired
# comparison; no cross-image mixing).
#
# For a given (profile, seed) ALL missing controllers run inside the SAME
# container invocation, back to back, against ONE in-container-regenerated
# deterministic trace -> exact pairing (identical trace_hash across controllers).
#
# Seeds run in the order 8 29 47 61 13 37 71 91: the first FOUR are the headline
# held-out seeds, so if wall-clock forces an early stop the completed prefix is
# the documented 5x10x4 = 200-session subset. Resumable PER CONTROLLER: a cell
# only runs the controllers whose result JSON is missing.
#
#   bash _work/scopus/campaign/run_campaign.sh
#   PEN_SEED_LIST="8 29" bash _work/scopus/campaign/run_campaign.sh
# =====================================================================
set -u
ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/../../.." && pwd)
cd "$ROOT_DIR"

CAMP_DIR="$ROOT_DIR/_work/scopus/campaign"
OUT="${OUT_DIR:-$CAMP_DIR/results}"
LOGS="$CAMP_DIR/logs"
COMPOSE="docker compose -f $CAMP_DIR/docker-compose.pensieve.yml --project-directory $CAMP_DIR"

# Never write into frozen paper evidence (audit finding B-M1 guard).
case "$OUT" in
  *heldout_isolated*) echo "[pen] REFUSING to write into frozen evidence path '$OUT'" >&2; exit 1;;
esac
if [ -f "$OUT/PROVENANCE.md" ]; then
  echo "[pen] REFUSING: '$OUT' contains PROVENANCE.md (frozen evidence marker)" >&2; exit 1
fi

mkdir -p "$OUT" "$LOGS"

PROFILES="stable_wifi_easy office_wifi_easy fake_recovery_mobile home_evening_mild_congestion lte_5g_handover wifi_roam_congested_ap dsl_crosstalk_retrain stadium_congestion_collapse starlink_obstruction_cluster train_tunnel_fades"
SEEDS="${PEN_SEED_LIST:-8 29 47 61 13 37 71 91}"
ALL_ALGOS="ewma_throughput robust_mpc bola_enhanced pensieve_trained advanced_full"

for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done

TMP="$CAMP_DIR/_run"
TOTAL=0; DONE=0
for seed in $SEEDS; do for pr in $PROFILES; do TOTAL=$((TOTAL+1)); done; done

echo "[pen] START $(date '+%F %H:%M:%S') — up to $TOTAL cells x 5 controllers into $OUT"
for seed in $SEEDS; do
  for pr in $PROFILES; do
    DONE=$((DONE+1))
    # per-controller resume: only run the algos whose result file is missing
    missing=""
    for a in $ALL_ALGOS; do
      if ! ls "$OUT"/R*_${a}_${pr}_seed${seed}.json >/dev/null 2>&1; then
        missing="${missing:+$missing,}$a"
      fi
    done
    if [ -z "$missing" ]; then
      echo "[pen] ($DONE/$TOTAL) skip ${pr} seed${seed} (5/5 present)"; continue
    fi
    nmiss=$(printf '%s' "$missing" | awk -F, '{print NF}')
    echo "[pen] ($DONE/$TOTAL) run ${pr} seed${seed} missing=[$missing] $(date '+%H:%M:%S')"
    rm -rf "$TMP"; mkdir -p "$TMP"
    PEN_PROFILES="$pr" PEN_SEEDS="$seed" PEN_ALGORITHMS="$missing" PEN_ROUNDS=1 \
      PEN_OUT="$TMP" $COMPOSE run --rm pensieve-runner >> "$LOGS/campaign_eval.log" 2>&1
    cp "$TMP"/*.json "$OUT"/ 2>/dev/null
    have=$(ls "$OUT"/R*_*_${pr}_seed${seed}.json 2>/dev/null | wc -l | tr -d ' ')
    echo "[pen] ($DONE/$TOTAL) done ${pr} seed${seed} now ${have}/5 $(date '+%H:%M:%S')"
  done
done
rm -rf "$TMP"
echo "[pen] COMPLETE $(date '+%F %H:%M:%S'): $(ls "$OUT"/*.json 2>/dev/null|wc -l) files in $OUT"
