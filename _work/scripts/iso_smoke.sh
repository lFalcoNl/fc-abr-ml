#!/usr/bin/env bash
# Smoke-test the ISOLATED image: build from the committed tree, run ONE
# (profile,seed) for the fair roster, verify one result JSON per algorithm comes
# out of the baked code (no host mounts). fake_recovery_mobile seed 8 is a trace
# where the baked policy should reproduce the host no-climb behaviour (ML wins,
# ~0 stall).
set -u
# Derive the repo root from this script's location (_work/scripts -> repo root),
# so the smoke test is portable instead of pinned to one user's home directory.
ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd)
cd "$ROOT_DIR"
COMPOSE="docker compose -f docker-compose.isolated.yml"
ALGOS="${ISO_ALGORITHMS:-ewma_throughput,bola,robust_mpc,pensieve,bola_enhanced,robust_mpc_tel,advanced_full}"
N_ALGOS=$(printf '%s' "$ALGOS" | awk -F, '{print NF}')
for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done

echo "[smoke] BUILD $(date '+%H:%M:%S')"
env DOCKER_BUILDKIT=0 $COMPOSE build >> _work/logs/iso_build.log 2>&1 || { echo "[smoke] BUILD FAILED — tail:"; tail -20 _work/logs/iso_build.log; exit 1; }
echo "[smoke] build OK $(date '+%H:%M:%S')"

rm -rf backend/_iso_smoke; mkdir -p backend/_iso_smoke
echo "[smoke] RUN fake_recovery_mobile seed8 ($N_ALGOS algos) $(date '+%H:%M:%S')"
ISO_PROFILES="fake_recovery_mobile" ISO_SEEDS="8" \
  ISO_ALGORITHMS="$ALGOS" ISO_ROUNDS=1 \
  ISO_OUT="./backend/_iso_smoke" $COMPOSE run --rm isolated-runner >> _work/logs/iso_smoke.log 2>&1
echo "[smoke] run done $(date '+%H:%M:%S')"
n=$(ls backend/_iso_smoke/*.json 2>/dev/null | wc -l | tr -d ' ')
echo "[smoke] result files: $n (expect $N_ALGOS)"
ls backend/_iso_smoke/*.json 2>/dev/null | sed 's#.*/##'
echo "[smoke] DONE"
