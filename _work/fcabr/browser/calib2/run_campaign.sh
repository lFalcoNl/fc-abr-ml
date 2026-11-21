#!/usr/bin/env bash
# =====================================================================
# DECISIVE FC-ABR (buffer-aware calib2) vs Pensieve held-out campaign.
#
# Headline controllers, ALL in the ONE paired image with the calib2 buffer-aware
# fcabr policy BIND-MOUNTED on top (no cross-image variance):
#   fcabr             (proposed: buffer-aware feasibility certificate, calib2)
#   pensieve_trained  (trained A2C SOTA baseline, Mao'17)
#   advanced_full     (the paper's LSTM controller, run FRESH here)
# The 3 classics (ewma_throughput, robust_mpc, bola_enhanced) are schema-agnostic
# same-testbed -> reused from the frozen campaign at scoring time.
#
# Per (profile, seed): an ewma_throughput WARMUP ABSORBER runs FIRST in the
# container, then the missing headline controllers run back-to-back against ONE
# in-container-regenerated deterministic trace (identical trace_hash -> exact
# pairing). Headline JSONs + fcabr decision sidecar -> campaign_results/, the
# throwaway warmup -> campaign_results_warmup/. Containers run SERIALLY (CPU
# contention corrupts closed-loop timing -> fabricated stalls). Resumable per
# headline controller. Retry-hardened against the transient Docker-Desktop 500.
#
# Seed order: reserved HELD-OUT {13 37 71 91} FIRST (the honest generalization
# test the calibration never saw), then dev {8 29 47 61}. If wall-clock forces an
# early stop the completed reserved prefix is the PRIMARY result.
#
#   bash _work/fcabr/browser/calib2/run_campaign.sh                    # all 8 seeds
#   CC_SEED_LIST="13 37 71 91" bash .../run_campaign.sh                # reserved only
# =====================================================================
set -u
ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/../../../.." && pwd)
cd "$ROOT_DIR"

FC_DIR="$ROOT_DIR/_work/fcabr/browser"
CAL_DIR="$FC_DIR/calib2"
OUT="${OUT_DIR:-$CAL_DIR/campaign_results}"
WARM="${WARM_DIR:-$CAL_DIR/campaign_results_warmup}"
LOGS="$CAL_DIR/logs"
COMPOSE="docker compose -f $CAL_DIR/docker-compose.campaign.yml --project-directory $FC_DIR"

# Never write into frozen paper evidence.
case "$OUT" in
  *heldout_isolated*|*scopus/campaign/results*|*paper_artifacts*)
    echo "[cc] REFUSING to write into frozen evidence path '$OUT'" >&2; exit 1;;
esac

mkdir -p "$OUT" "$WARM" "$LOGS"

PROFILES="${CC_PROFILE_LIST:-office_wifi_easy stable_wifi_easy fake_recovery_mobile home_evening_mild_congestion lte_5g_handover wifi_roam_congested_ap dsl_crosstalk_retrain stadium_congestion_collapse starlink_obstruction_cluster train_tunnel_fades}"
# reserved held-out FIRST, then dev seeds
SEEDS="${CC_SEED_LIST:-13 37 71 91 8 29 47 61}"
HEADLINE="fcabr pensieve_trained advanced_full"

# Serial discipline: refuse to start if ANY eval container is alive.
BUSY=$(docker ps --format '{{.Names}}' 2>/dev/null | grep -E 'adaptive-ml-(pensieve|ablation|isolated|improved|retrain-eval|fcabr)' || true)
if [ -n "$BUSY" ]; then
  echo "[cc] REFUSING: another eval container is running: $BUSY" >&2; exit 1
fi

for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done
docker info >/dev/null 2>&1 || { echo "[cc] Docker daemon not available" >&2; exit 1; }

TMP="$CAL_DIR/_run_camp"
TOTAL=0; DONE=0
for seed in $SEEDS; do for pr in $PROFILES; do TOTAL=$((TOTAL+1)); done; done

echo "[cc] START $(date '+%F %H:%M:%S') — up to $TOTAL cells x {ewma-warmup + $HEADLINE} into $OUT"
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
      echo "[cc] ($DONE/$TOTAL) skip ${pr} seed${seed} (3/3 headline present)"; continue
    fi
    RUN_ALGOS="ewma_throughput,${missing}"
    echo "[cc] ($DONE/$TOTAL) run ${pr} seed${seed} algos=[$RUN_ALGOS] $(date '+%H:%M:%S')"
    # Retry up to 3x on the transient Docker-Desktop API 500; only retry when NO
    # fcabr result was produced. Clean orphans between attempts.
    for attempt in 1 2 3; do
      rm -rf "$TMP"; mkdir -p "$TMP"
      docker ps -aq --filter "name=campaign-runner" 2>/dev/null | xargs -r docker rm -f >/dev/null 2>&1
      CC_PROFILES="$pr" CC_SEEDS="$seed" CC_ALGORITHMS="$RUN_ALGOS" CC_ROUNDS=1 \
        CC_OUT="$TMP" FCABR_KAPPA="${FCABR_KAPPA:-}" FCABR_BFLOOR="${FCABR_BFLOOR:-}" \
        FCABR_BUFAWARE="${FCABR_BUFAWARE:-}" FCABR_DELTA="${FCABR_DELTA:-}" \
        FCABR_H="${FCABR_H:-}" FCABR_MAXUP="${FCABR_MAXUP:-}" \
        $COMPOSE run --rm campaign-runner >> "$LOGS/campaign_eval.log" 2>&1
      # success = every currently-missing headline controller produced a file
      ok=1
      for a in $(printf '%s' "$missing" | tr ',' ' '); do
        [ -f "$TMP/R1_${a}_${pr}_seed${seed}.json" ] || ok=0
      done
      [ "$ok" = "1" ] && break
      echo "[cc] ($DONE/$TOTAL) attempt $attempt incomplete for ${pr} seed${seed}; retrying $(date '+%H:%M:%S')"
      docker ps -aq --filter "name=campaign-runner" 2>/dev/null | xargs -r docker rm -f >/dev/null 2>&1
      sleep 6
    done
    # headline controllers + fcabr sidecar -> results/, throwaway warmup -> warmup/
    for a in $HEADLINE; do cp "$TMP"/R*_${a}_${pr}_seed${seed}.json "$OUT"/ 2>/dev/null; done
    cp "$TMP"/R*_fcabr_${pr}_seed${seed}.fcabr_dec.json "$OUT"/ 2>/dev/null
    cp "$TMP"/R*_ewma_throughput_${pr}_seed${seed}.json "$WARM"/ 2>/dev/null
    have=$(ls "$OUT"/R*_fcabr_${pr}_seed${seed}.json "$OUT"/R*_pensieve_trained_${pr}_seed${seed}.json "$OUT"/R*_advanced_full_${pr}_seed${seed}.json 2>/dev/null | grep -v fcabr_dec | wc -l | tr -d ' ')
    echo "[cc] ($DONE/$TOTAL) done ${pr} seed${seed} now ${have}/3 headline $(date '+%H:%M:%S')"
  done
done
rm -rf "$TMP"
echo "[cc] COMPLETE $(date '+%F %H:%M:%S'): $(ls "$OUT"/R*_fcabr_*.json 2>/dev/null|grep -v fcabr_dec|wc -l|tr -d ' ') fcabr cells in $OUT"
