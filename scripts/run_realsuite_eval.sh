#!/usr/bin/env bash
# =====================================================================
# REAL held-out suite evaluation runner.
#
# Evaluates the reduced roster on the 10 REAL traces in
#   backend/experiments/traces/heldout_suite/
# (built by scripts/build_heldout_suite.py: recording-disjoint from the
# training recordings, except the 2 mediums which are window-disjoint and
# flagged held_out_basis=window) instead of the synthetic per-(profile,seed)
# generator. The held-out traces share the EXACT per-tick schema the
# player consumes (schema_version 3: data[] of {t,bw,bandwidth,latency,
# rtt,jitter,packet_loss,queue_delay,cross_traffic,phase,...}), so the
# only wiring needed is to place them where researchRunner.loadTrace()
# resolves a trace:
#       ${TRACES_ROOT}/<profile>/<profile>_seed<seed>.json
#
# This script STAGES the 10 flat trace JSONs into that layout (one
# profile == one real trace, fixed seed) under a staging root that is
# already bind-mounted into the runner container, points TRACES_ROOT at
# it, sets SKIP_TRACE_GEN=1 so the synthetic generator never runs, and
# drives the EXISTING docker-compose.yml runner (which mounts
# frontend/public + the experiment JS so the CURRENTLY deployed policy
# and ONNX are evaluated, and writes result JSONs to final_results).
#
# Each result JSON carries the native v9 survival QoE in `summary`
# (qoe_0_100_v9_survival / mean_qoe / session_qoe) AND the full per-tick
# `results[]` array. The committed linear-QoE scorer
# (scripts/score_linear_qoe.py, Yin/Pensieve linear QoE, mu=R_max and
# mu=4.3) reproduces the linear metric from those result JSONs; this
# script runs it automatically after the eval so BOTH metrics land in
# the output directory (linear_qoe.json next to the result JSONs).
#
# Output: backend/realsuite_results/  (result JSONs + linear_qoe.json)
#
# Usage:
#   bash scripts/run_realsuite_eval.sh                 # all 6 algos, 1 round
#   RS_ALGOS=advanced_full RS_ROUNDS=1 \
#       bash scripts/run_realsuite_eval.sh             # focused (smoke)
#
# Env overrides:
#   RS_ALGOS    comma list of algorithm IDs  (default: reduced 6-algo roster)
#   RS_ROUNDS   rounds per (profile)         (default: 1)
#   RS_TRACES   space list of heldout trace basenames to include
#               (default: every *.json in heldout_suite/ except the manifest)
#   RS_SEED     seed label used in the staged filename/result id (default: 1)
#   SKIP_BUILD  1 = reuse the existing local runner image (default: 1)
# =====================================================================
set -u

# Repo root from this script's location (scripts/ -> repo root) — portable,
# no hardcoded host path.
ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$ROOT_DIR"

HELDOUT_DIR="backend/experiments/traces/heldout_suite"
# Staging root lives UNDER backend/experiments/traces, which docker-compose.yml
# bind-mounts read-write into the container, so staged traces are visible there.
STAGE_ROOT="backend/experiments/traces/realsuite_staged"
OUT_DIR="backend/realsuite_results"
CONTAINER_TRACES_ROOT="/app/backend/experiments/traces/realsuite_staged"

# Headline roster = 3 classics (rate / buffer / MPC) + 1 advanced ML. Pensieve and the
# model-only ablation remain available via an RS_ALGOS override for supplementary runs:
#   RS_ALGOS=ewma_throughput,bola,robust_mpc_tel,pensieve,advanced_full,advanced_model_only
RS_ALGOS="${RS_ALGOS:-ewma_throughput,bola,robust_mpc_tel,advanced_full}"
RS_ROUNDS="${RS_ROUNDS:-1}"
RS_SEED="${RS_SEED:-1}"
SKIP_BUILD="${SKIP_BUILD:-1}"

log() { printf '[realsuite %s] %s\n' "$(date '+%H:%M:%S')" "$*"; }

# ---- discover the held-out traces ----
# Default: GLOB every *.json in the held-out suite (minus the manifest) so any trace
# the builder adds — e.g. the 10th — is auto-included without editing this script.
if [ -n "${RS_TRACES:-}" ]; then
    TRACES="$RS_TRACES"
else
    TRACES=""
    for f in "$HELDOUT_DIR"/*.json; do
        [ -e "$f" ] || continue
        b=$(basename "$f" .json)
        case "$b" in *manifest*) continue;; esac
        TRACES="$TRACES $b"
    done
fi
TRACES=$(printf '%s' "$TRACES" | tr -s ' ')
if [ -z "$(printf '%s' "$TRACES" | tr -d ' ')" ]; then
    log "ERROR: no held-out traces found in $HELDOUT_DIR"; exit 1
fi

# ---- stage the flat real traces into the <profile>/<profile>_seed<seed>.json
#      layout that researchRunner.loadTrace() resolves. One profile == one real
#      trace (its basename), so result files are self-describing. ----
log "staging real traces into $STAGE_ROOT (seed=$RS_SEED)"
rm -rf "$STAGE_ROOT"
PROFILES=""
for b in $TRACES; do
    src="$HELDOUT_DIR/$b.json"
    if [ ! -f "$src" ]; then log "ERROR: missing trace $src"; exit 1; fi
    mkdir -p "$STAGE_ROOT/$b"
    cp "$src" "$STAGE_ROOT/$b/${b}_seed${RS_SEED}.json"
    PROFILES="${PROFILES:+$PROFILES,}$b"
done
log "staged profiles: $PROFILES"

mkdir -p "$OUT_DIR" _work/logs

# ---- wait for docker daemon (mirror run_heldout_isolated.sh) ----
for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; open -a Docker 2>/dev/null; sleep 4; done
docker info >/dev/null 2>&1 || { log "ERROR: docker daemon not available"; exit 1; }

# ---- compose override: redirect ONLY the final_results write-mount to $OUT_DIR
#      (same technique docker-compose.isolated.yml uses via ISO_OUT) so result
#      JSONs land in backend/realsuite_results without touching final_results.
#      Everything else (frontend/public, traces, experiment JS) keeps the base
#      docker-compose.yml mounts, so the CURRENTLY deployed policy + ONNX run. ----
OVERRIDE_FILE="$(mktemp -t realsuite_override.XXXXXX.yml)"
ABS_OUT="$ROOT_DIR/$OUT_DIR"
cat > "$OVERRIDE_FILE" <<EOF
services:
  adaptive-ml-runner:
    volumes:
      - ${ABS_OUT}:/app/backend/final_results
EOF
trap 'rm -f "$OVERRIDE_FILE"' EXIT

COMPOSE="docker compose -f docker-compose.yml -f $OVERRIDE_FILE"

# ---- optional build (default: reuse existing local runner image) ----
if [ "$SKIP_BUILD" != "1" ]; then
    log "building runner image (SKIP_BUILD=$SKIP_BUILD)"
    env DOCKER_BUILDKIT=0 $COMPOSE build adaptive-ml-runner >> _work/logs/realsuite_build.log 2>&1 || {
        log "ERROR: build failed — see _work/logs/realsuite_build.log"; exit 1; }
fi

log "stopping any stale runner container"
$COMPOSE down --remove-orphans >/dev/null 2>&1 || true

# ---- drive the runner ----
# SKIP_TRACE_GEN=1   : never run the synthetic generator
# TRAIN_AFTER=0      : evaluate the deployed ONNX, never retrain in-container
# GENERATE_TEACHERS=0: no teacher trajectories
# TRACES_ROOT        : resolve traces from the staged real suite
log "launching runner: algos=[$RS_ALGOS] profiles=[$PROFILES] rounds=$RS_ROUNDS skip_build=$SKIP_BUILD"

RUN_RC=0
ALGORITHMS="$RS_ALGOS" \
EVAL_ALGORITHMS="$RS_ALGOS" \
NETWORK_PROFILES="$PROFILES" \
EVAL_NETWORK_PROFILES="$PROFILES" \
TRACE_SEEDS="$RS_SEED" \
EVAL_TRACE_SEEDS="$RS_SEED" \
MAX_ROUNDS="$RS_ROUNDS" \
EVAL_MAX_ROUNDS="$RS_ROUNDS" \
TRACES_ROOT="$CONTAINER_TRACES_ROOT" \
SKIP_TRACE_GEN=1 \
TRAIN_AFTER=0 \
GENERATE_TEACHERS=0 \
EXPERIMENT_DURATION_SEC="${EXPERIMENT_DURATION_SEC:-180}" \
RUN_DURATION_SEC="${RUN_DURATION_SEC:-0}" \
WARMUP_SECONDS="${WARMUP_SECONDS:-5}" \
LIVE_TABLE="${LIVE_TABLE:-1}" \
$COMPOSE run --rm --service-ports adaptive-ml-runner 2>&1 | tee -a _work/logs/realsuite_eval.log
RUN_RC=${PIPESTATUS[0]}

$COMPOSE down --remove-orphans >/dev/null 2>&1 || true

if [ "$RUN_RC" -ne 0 ]; then
    log "runner exited non-zero ($RUN_RC) — partial results may still be present in $OUT_DIR"
fi

# ---- score linear QoE from the produced result JSONs (so BOTH v9 survival +
#      linear QoE are represented in the output directory) ----
LINEAR_PY="scripts/score_linear_qoe.py"
if ls "$OUT_DIR"/R*.json >/dev/null 2>&1 && [ -f "$LINEAR_PY" ]; then
    PYBIN=python3
    [ -x ".venv-ml/bin/python3" ] && PYBIN=".venv-ml/bin/python3"
    log "scoring linear QoE (Yin/Pensieve mu=R_max & mu=4.3) -> $OUT_DIR/linear_qoe.json"
    "$PYBIN" "$LINEAR_PY" "$OUT_DIR" --json "$OUT_DIR/linear_qoe.json" || \
        log "linear QoE scorer reported an issue (result JSONs still carry native v9 survival QoE)"
else
    log "no R*.json result files in $OUT_DIR yet; skipping linear QoE scoring"
fi

log "COMPLETE: $(ls "$OUT_DIR"/R*.json 2>/dev/null | wc -l | tr -d ' ') result JSON(s) in $OUT_DIR"
exit "$RUN_RC"
