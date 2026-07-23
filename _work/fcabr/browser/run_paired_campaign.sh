#!/usr/bin/env bash
# =====================================================================
# DECISIVE FC-ABR vs Pensieve PAIRED campaign (browser testbed).
#
# Headline controllers, ALL in the ONE paired image (no cross-image variance):
#   fcabr             (proposed: feasibility certificate + precursor conformal LCB)
#   pensieve_trained  (trained A2C SOTA baseline, Mao'17)
#   advanced_full     (the paper's proposed LSTM controller, run FRESH here)
# The 3 classics (ewma_throughput, robust_mpc, bola_enhanced) are schema-agnostic
# and same-testbed -> reused from the frozen campaign at scoring time.
#
# Per (profile, seed): an ewma_throughput WARMUP ABSORBER runs FIRST in the
# container (browser JIT + buffer-from-0 cold start), then the missing headline
# controllers run back-to-back against ONE in-container-regenerated deterministic
# trace (identical trace_hash -> exact pairing). Headline JSONs -> results/, the
# throwaway warmup -> results_warmup/. Containers run SERIALLY across cells (CPU
# contention corrupts closed-loop timing, which would fabricate stalls and
# corrupt the FC-ABR stall-freedom certificate). Resumable per headline controller.
#
#   bash _work/fcabr/browser/run_paired_campaign.sh                 # all 8 seeds
#   PR_SEED_LIST="8 29 47 61" bash _work/fcabr/browser/run_paired_campaign.sh   # dev subset
# Seed order 8 29 47 61 | 13 37 71 91: the LAST FOUR {13,37,71,91} are the
# reserved HELD-OUT seeds for the headline Pareto test.
# =====================================================================
set -u
ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/../../.." && pwd)
cd "$ROOT_DIR"

FC_DIR="$ROOT_DIR/_work/fcabr/browser"
OUT="${OUT_DIR:-$FC_DIR/results}"
WARM="$FC_DIR/results_warmup"
LOGS="$FC_DIR/logs"
COMPOSE="docker compose -f $FC_DIR/docker-compose.paired.yml --project-directory $FC_DIR"

# Never write into frozen paper evidence.
case "$OUT" in
  *heldout_isolated*|*campaign/results*|*paper_artifacts*) echo "[pr] REFUSING to write into frozen evidence path '$OUT'" >&2; exit 1;;
esac

mkdir -p "$OUT" "$WARM" "$LOGS"

PROFILES="${PR_PROFILE_LIST:-stable_wifi_easy office_wifi_easy fake_recovery_mobile home_evening_mild_congestion lte_5g_handover wifi_roam_congested_ap dsl_crosstalk_retrain stadium_congestion_collapse starlink_obstruction_cluster train_tunnel_fades}"
SEEDS="${PR_SEED_LIST:-8 29 47 61 13 37 71 91}"
HEADLINE="fcabr pensieve_trained advanced_full"

# Serial discipline: refuse to start if ANY eval container is alive.
BUSY=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -E 'adaptive-ml-(pensieve|ablation|isolated|improved|retrain-eval|fcabr-eval|fcabr-paired)' || true)
if [ -n "$BUSY" ]; then
  echo "[pr] REFUSING: another eval container is running: $BUSY" >&2; exit 1
fi

for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done

TMP="$FC_DIR/_run_paired"
TOTAL=0; DONE=0
for seed in $SEEDS; do for pr in $PROFILES; do TOTAL=$((TOTAL+1)); done; done

echo "[pr] START $(date '+%F %H:%M:%S') — up to $TOTAL cells x {ewma-warmup + $HEADLINE} into $OUT"
for seed in $SEEDS; do
  for pr in $PROFILES; do
    DONE=$((DONE+1))
    # per-headline-controller resume: only run the headline algos whose file is missing
    missing=""
    for a in $HEADLINE; do
      if ! ls "$OUT"/R*_${a}_${pr}_seed${seed}.json >/dev/null 2>&1; then
        missing="${missing:+$missing,}$a"
      fi
    done
    if [ -z "$missing" ]; then
      echo "[pr] ($DONE/$TOTAL) skip ${pr} seed${seed} (3/3 headline present)"; continue
    fi
    # ewma warmup absorber ALWAYS runs first, then the missing headline controllers
    RUN_ALGOS="ewma_throughput,${missing}"
    echo "[pr] ($DONE/$TOTAL) run ${pr} seed${seed} algos=[$RUN_ALGOS] $(date '+%H:%M:%S')"
    rm -rf "$TMP"; mkdir -p "$TMP"
    PR_PROFILES="$pr" PR_SEEDS="$seed" PR_ALGORITHMS="$RUN_ALGOS" PR_ROUNDS=1 \
      PR_OUT="$TMP" $COMPOSE run --rm paired-runner >> "$LOGS/paired_campaign.log" 2>&1
    # headline controllers -> results/, throwaway warmup -> results_warmup/
    for a in $HEADLINE; do cp "$TMP"/R*_${a}_${pr}_seed${seed}.json "$OUT"/ 2>/dev/null; done
    cp "$TMP"/R*_ewma_throughput_${pr}_seed${seed}.json "$WARM"/ 2>/dev/null
    have=$(ls "$OUT"/R*_{fcabr,pensieve_trained,advanced_full}_${pr}_seed${seed}.json 2>/dev/null | wc -l | tr -d ' ')
    echo "[pr] ($DONE/$TOTAL) done ${pr} seed${seed} now ${have}/3 headline $(date '+%H:%M:%S')"
  done
done
rm -rf "$TMP"
echo "[pr] COMPLETE $(date '+%F %H:%M:%S'): $(ls "$OUT"/*.json 2>/dev/null|wc -l) headline files in $OUT"
