#!/usr/bin/env bash
# =====================================================================
# ISOLATED held-out evaluation — the authoritative, reproducible run.
# Builds the image from the committed tree (no host-code mounts) and
# evaluates the fair roster (EWMA, canonical BOLA, blind RobustMPC, Pensieve-style
# lookahead, BOLA+telemetry, RobustMPC+telemetry, advanced_full) x 10 traces x 4 held-out seeds
# (8/29/47/61, disjoint from the 42/7/123/999 training seeds), 1 round.
# Each (profile,seed) is one isolated container run that regenerates the
# trace in-container from the seeded generator and uses the BAKED ONNX,
# so nothing on the host can change a result. Resumable per (profile,seed).
#
#   bash scripts/run_heldout_isolated.sh           # full 4-seed suite
#   ISO_SEED_LIST="8" bash scripts/run_heldout_isolated.sh   # one seed
#   OUT_DIR=backend/heldout_rerun bash scripts/run_heldout_isolated.sh  # fresh output dir
#
# NOTE (audit 2026-07-15, finding B-M1): backend/heldout_isolated{,_ext}
# hold the FROZEN paper evidence and must not be re-run into (see their
# PROVENANCE.md). This script now refuses to write into any directory that
# contains a PROVENANCE.md unless FORCE_OVERWRITE_FROZEN=1 is set. Use the
# OUT_DIR override for new runs; resumability is preserved per (profile,seed)
# in whatever OUT_DIR you choose.
# =====================================================================
set -u
# Derive the repo root from this script's location (scripts/ -> repo root), so the
# isolated run is portable instead of pinned to one user's home directory.
ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$ROOT_DIR"
COMPOSE="docker compose -f docker-compose.isolated.yml"
OUT="${OUT_DIR:-backend/heldout_isolated}"
# Guard (audit 2026-07-15, finding B-M1): the default OUT holds the FROZEN paper
# evidence, marked by a PROVENANCE.md. A verbatim rerun on today's tree would
# overwrite it with the drifted current-tree roster. Refuse unless the user
# either points OUT_DIR at a fresh path or explicitly forces the overwrite.
if [ -f "$OUT/PROVENANCE.md" ] && [ "${FORCE_OVERWRITE_FROZEN:-0}" != "1" ]; then
  echo "[iso] REFUSING to write into '$OUT': it contains PROVENANCE.md (frozen paper evidence)." >&2
  echo "[iso] Use OUT_DIR=<fresh path> for a new run, e.g." >&2
  echo "[iso]   OUT_DIR=backend/heldout_rerun bash scripts/run_heldout_isolated.sh" >&2
  echo "[iso] or set FORCE_OVERWRITE_FROZEN=1 to override (destroys the frozen run — NOT recommended)." >&2
  exit 1
fi
mkdir -p "$OUT"
PROFILES="stable_wifi_easy office_wifi_easy fake_recovery_mobile home_evening_mild_congestion lte_5g_handover wifi_roam_congested_ap dsl_crosstalk_retrain stadium_congestion_collapse starlink_obstruction_cluster train_tunnel_fades"
SEEDS="${ISO_SEED_LIST:-8 29 47 61}"
# Fair headline roster:
#   ewma_throughput  — EWMA-throughput heuristic (information-tier ablation)
#   bola             — CANONICAL BOLA-BASIC (Spiteri'16), THE standard BOLA baseline
#   robust_mpc       — canonical RobustMPC (Yin'15), telemetry-BLIND (information-tier ablation)
#   pensieve         — Pensieve-style learned-objective lookahead (Mao'17 re-impl; see pensievePolicy.js)
#   bola_enhanced    — BOLA + telemetry (augmented ablation, labeled non-standard)
#   robust_mpc_tel   — RobustMPC + telemetry (augmented ablation, the apples-to-apples MPC competitor)
#   advanced_full    — the proposed learned policy under evaluation
# Override with ISO_ALGOS=... for a focused run.
ALGOS="${ISO_ALGOS:-ewma_throughput,bola,robust_mpc,pensieve,bola_enhanced,robust_mpc_tel,advanced_full}"
# number of algorithms in the roster (drives the per-(profile,seed) completion check below)
N_ALGOS=$(printf '%s' "$ALGOS" | awk -F, '{print NF}')

# wait for docker
for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker; sleep 4; done

echo "[iso] BUILD image from committed tree $(date '+%H:%M:%S')"
env DOCKER_BUILDKIT=0 $COMPOSE build >> _work/logs/iso_build.log 2>&1 || { echo "[iso] BUILD FAILED — see _work/logs/iso_build.log"; exit 1; }
echo "[iso] build done $(date '+%H:%M:%S')"

TMP=backend/_iso_run
for seed in $SEEDS; do
  for pr in $PROFILES; do
    have=$(ls "$OUT"/*_${pr}_seed${seed}.json 2>/dev/null | wc -l | tr -d ' ')
    if [ "$have" -ge "$N_ALGOS" ]; then echo "[iso] skip ${pr} seed${seed} ($have/$N_ALGOS)"; continue; fi
    echo "[iso] run ${pr} seed${seed} $(date '+%H:%M:%S')"
    rm -rf "$TMP"; mkdir -p "$TMP"          # fresh output each run (clean validation)
    ISO_PROFILES="$pr" ISO_SEEDS="$seed" ISO_ALGORITHMS="$ALGOS" ISO_ROUNDS=1 \
      ISO_OUT="./$TMP" $COMPOSE run --rm isolated-runner >> _work/logs/iso_eval.log 2>&1
    cp "$TMP"/*.json "$OUT"/ 2>/dev/null
    echo "[iso] done ${pr} seed${seed} $(ls "$OUT"/*_${pr}_seed${seed}.json 2>/dev/null|wc -l|tr -d ' ')/$N_ALGOS $(date '+%H:%M:%S')"
  done
done
rm -rf "$TMP"
echo "[iso] COMPLETE $(date '+%H:%M:%S'): $(ls "$OUT"/*.json 2>/dev/null|wc -l) files in $OUT"
