#!/usr/bin/env bash
# =====================================================================
# ISOLATED held-out evaluation — the authoritative, reproducible run.
# Builds the image from the committed tree (no host-code mounts) and
# evaluates all four algorithms x 10 traces x 4 held-out seeds
# (8/29/47/61, disjoint from the 42/7/123/999 training seeds), 1 round.
# Each (profile,seed) is one isolated container run that regenerates the
# trace in-container from the seeded generator and uses the BAKED ONNX,
# so nothing on the host can change a result. Resumable per (profile,seed).
#
#   bash scripts/run_heldout_isolated.sh           # full 4-seed suite
#   ISO_SEED_LIST="8" bash scripts/run_heldout_isolated.sh   # one seed
# =====================================================================
set -u
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming
COMPOSE="docker compose -f docker-compose.isolated.yml"
OUT=backend/heldout_isolated; mkdir -p "$OUT"
PROFILES="stable_wifi_easy office_wifi_easy fake_recovery_mobile home_evening_mild_congestion lte_5g_handover wifi_roam_congested_ap dsl_crosstalk_retrain stadium_congestion_collapse starlink_obstruction_cluster train_tunnel_fades"
SEEDS="${ISO_SEED_LIST:-8 29 47 61}"
ALGOS="ewma_throughput,robust_mpc,bola_enhanced,advanced_full"

# wait for docker
for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done

echo "[iso] BUILD image from committed tree $(date '+%H:%M:%S')"
env DOCKER_BUILDKIT=0 $COMPOSE build >> _work/logs/iso_build.log 2>&1 || { echo "[iso] BUILD FAILED — see _work/logs/iso_build.log"; exit 1; }
echo "[iso] build done $(date '+%H:%M:%S')"

TMP=backend/_iso_run
for seed in $SEEDS; do
  for pr in $PROFILES; do
    have=$(ls "$OUT"/*_${pr}_seed${seed}.json 2>/dev/null | wc -l | tr -d ' ')
    if [ "$have" -ge 4 ]; then echo "[iso] skip ${pr} seed${seed} ($have/4)"; continue; fi
    echo "[iso] run ${pr} seed${seed} $(date '+%H:%M:%S')"
    rm -rf "$TMP"; mkdir -p "$TMP"          # fresh output each run (clean validation)
    ISO_PROFILES="$pr" ISO_SEEDS="$seed" ISO_ALGORITHMS="$ALGOS" ISO_ROUNDS=1 \
      ISO_OUT="./$TMP" $COMPOSE run --rm isolated-runner >> _work/logs/iso_eval.log 2>&1
    cp "$TMP"/*.json "$OUT"/ 2>/dev/null
    echo "[iso] done ${pr} seed${seed} $(ls "$OUT"/*_${pr}_seed${seed}.json 2>/dev/null|wc -l|tr -d ' ')/4 $(date '+%H:%M:%S')"
  done
done
rm -rf "$TMP"
echo "[iso] COMPLETE $(date '+%H:%M:%S'): $(ls "$OUT"/*.json 2>/dev/null|wc -l) files in $OUT"
