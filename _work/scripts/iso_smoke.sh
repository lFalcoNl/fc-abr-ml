#!/usr/bin/env bash
# Smoke-test the ISOLATED image: build from the committed tree, run ONE
# (profile,seed) for all 4 algos, verify 4 valid result JSONs come out of the
# baked code (no host mounts). fake_recovery_mobile seed 8 is a trace where the
# baked policy should reproduce the host no-climb behaviour (ML wins, ~0 stall).
set -u
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming
COMPOSE="docker compose -f docker-compose.isolated.yml"
for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done

echo "[smoke] BUILD $(date '+%H:%M:%S')"
env DOCKER_BUILDKIT=0 $COMPOSE build >> _work/logs/iso_build.log 2>&1 || { echo "[smoke] BUILD FAILED — tail:"; tail -20 _work/logs/iso_build.log; exit 1; }
echo "[smoke] build OK $(date '+%H:%M:%S')"

rm -rf backend/_iso_smoke; mkdir -p backend/_iso_smoke
echo "[smoke] RUN fake_recovery_mobile seed8 (4 algos) $(date '+%H:%M:%S')"
ISO_PROFILES="fake_recovery_mobile" ISO_SEEDS="8" \
  ISO_ALGORITHMS="ewma_throughput,robust_mpc,bola_enhanced,advanced_full" ISO_ROUNDS=1 \
  ISO_OUT="./backend/_iso_smoke" $COMPOSE run --rm isolated-runner >> _work/logs/iso_smoke.log 2>&1
echo "[smoke] run done $(date '+%H:%M:%S')"
n=$(ls backend/_iso_smoke/*.json 2>/dev/null | wc -l | tr -d ' ')
echo "[smoke] result files: $n (expect 4)"
ls backend/_iso_smoke/*.json 2>/dev/null | sed 's#.*/##'
echo "[smoke] DONE"
