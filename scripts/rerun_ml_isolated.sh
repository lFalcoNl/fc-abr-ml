#!/usr/bin/env bash
# ML-ONLY isolated re-eval after a retrain (optimised loop: the 120 classic
# results are deterministic and cached in heldout_iso_v2, so only the 40 ML
# sessions are re-run). Rebuilds the isolated image so the retrained ONNX is
# baked in, then evaluates advanced_full on 10 traces x 4 held-out seeds.
set -u
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming
COMPOSE="docker compose -f docker-compose.isolated.yml"
OUT=backend/heldout_iso_v2; mkdir -p "$OUT"
TMP=backend/_iso_ml_run
PROFILES="stable_wifi_easy office_wifi_easy fake_recovery_mobile home_evening_mild_congestion lte_5g_handover wifi_roam_congested_ap dsl_crosstalk_retrain stadium_congestion_collapse starlink_obstruction_cluster train_tunnel_fades"
SEEDS="8 29 47 61"
for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done

echo "[mlre] BUILD image with retrained model $(date '+%H:%M:%S')"
env DOCKER_BUILDKIT=0 $COMPOSE build >> _work/logs/iso_build.log 2>&1 || { echo "[mlre] BUILD FAILED"; exit 1; }
echo "[mlre] build done $(date '+%H:%M:%S')"

for seed in $SEEDS; do
  for pr in $PROFILES; do
    have=$(ls "$OUT"/*advanced_full_${pr}_seed${seed}.json 2>/dev/null | wc -l | tr -d ' ')
    if [ "$have" -ge 1 ]; then echo "[mlre] skip ${pr} seed${seed}"; continue; fi
    echo "[mlre] run ${pr} seed${seed} $(date '+%H:%M:%S')"
    rm -rf "$TMP"; mkdir -p "$TMP"
    ISO_PROFILES="$pr" ISO_SEEDS="$seed" ISO_ALGORITHMS="advanced_full" ISO_ROUNDS=1 \
      ISO_OUT="./$TMP" $COMPOSE run --rm isolated-runner >> _work/logs/iso_ml_eval.log 2>&1
    cp "$TMP"/*advanced_full*.json "$OUT"/ 2>/dev/null
    echo "[mlre] done ${pr} seed${seed} $(ls "$OUT"/*advanced_full_${pr}_seed${seed}.json 2>/dev/null|wc -l|tr -d ' ')/1 $(date '+%H:%M:%S')"
  done
done
rm -rf "$TMP"
echo "[mlre] COMPLETE $(date '+%H:%M:%S'): $(ls "$OUT"/*advanced_full*.json 2>/dev/null|wc -l) ML + $(ls "$OUT"/*ewma* "$OUT"/*robust* "$OUT"/*bola* 2>/dev/null|wc -l) classic files"
