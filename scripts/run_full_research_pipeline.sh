#!/usr/bin/env sh
set -eu

ROOT_DIR=$(
    CDPATH= cd -- "$(dirname -- "$0")/.." &&
    pwd
)

cd "$ROOT_DIR"

DEFAULT_PROFILES="stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,train_tunnel_fades,fake_recovery_mobile,lte_5g_handover,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts"
DEFAULT_TRAIN_SEEDS="42,7,123,999"
DEFAULT_EVAL_SEEDS="42"

PROFILES="${NETWORK_PROFILES:-$DEFAULT_PROFILES}"
TRAIN_SEEDS="${TRAIN_TRACE_SEEDS:-$DEFAULT_TRAIN_SEEDS}"
EVAL_SEEDS="${EVAL_TRACE_SEEDS:-$DEFAULT_EVAL_SEEDS}"
EPOCHS_VALUE="${EPOCHS:-120}"
RUN_BASELINES="${RUN_BASELINES:-1}"
RUN_ADVANCED_AFTER_TRAIN="${RUN_ADVANCED_AFTER_TRAIN:-1}"
SKIP_DOCKER_BUILD_VALUE="${SKIP_DOCKER_BUILD:-0}"

log() {
    printf '\n[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*"
}

run_stage() {
    log "START: $*"
    "$@"
    log "DONE: $*"
}

log "Research pipeline root: $ROOT_DIR"
log "Profiles: $PROFILES"
log "Training seeds: $TRAIN_SEEDS"
log "Evaluation seeds: $EVAL_SEEDS"
log "Epochs: $EPOCHS_VALUE"

run_stage python3 backend/experiments/traces/generate_traces.py \
    --seeds "$TRAIN_SEEDS,$EVAL_SEEDS"

run_stage python3 backend/experiments/traces/validate_traces.py

if [ "$RUN_BASELINES" = "1" ]; then
    log "Running real browser benchmark data collection for non-ML comparators"
    ALGORITHMS="${BASELINE_ALGORITHMS:-ewma_throughput,hybrid_buffer_throughput}" \
    NETWORK_PROFILES="$PROFILES" \
    TRACE_SEEDS="$EVAL_SEEDS" \
    MAX_ROUNDS="${MAX_ROUNDS:-1}" \
    EXPERIMENT_DURATION_SEC="${EXPERIMENT_DURATION_SEC:-120}" \
    SKIP_BUILD="$SKIP_DOCKER_BUILD_VALUE" \
        ./scripts/run_research_from_zero.sh

    run_stage node scripts/validate_result_files.js backend/final_results
fi

log "Generating training-only teacher trajectories"
docker compose run --rm ml-tools bash -lc \
    "python generate_teacher_trajectories.py \
      --traces-root ../backend/experiments/traces/generated \
      --output-dir ../backend/teacher_results \
      --profiles '$PROFILES' \
      --seeds '$TRAIN_SEEDS' \
      --clean"

log "Building dataset from measured results plus training-only teachers"
docker compose run --rm ml-tools bash -lc \
    'RESULTS_DIRS="../backend/final_results,../backend/teacher_results" python dataset_builder.py'

log "Training and deploying fresh browser ONNX"
docker compose run --rm ml-tools bash -lc \
    "EPOCHS=$EPOCHS_VALUE python train_models.py"

run_stage node scripts/validate_frontend_model_contract.js
run_stage docker compose run --rm ml-tools python /app/scripts/validate_ml_pipeline.py

if [ "$RUN_ADVANCED_AFTER_TRAIN" = "1" ]; then
    log "Running final comparable evaluation with practical classics and Advanced-full"
    ALGORITHMS="${FINAL_ALGORITHMS:-ewma_throughput,hybrid_buffer_throughput,advanced_full}" \
    NETWORK_PROFILES="$PROFILES" \
    TRACE_SEEDS="$EVAL_SEEDS" \
    MAX_ROUNDS="${MAX_ROUNDS:-1}" \
    EXPERIMENT_DURATION_SEC="${EXPERIMENT_DURATION_SEC:-120}" \
    SKIP_BUILD=1 \
        ./scripts/run_research_from_zero.sh

    run_stage node scripts/validate_result_files.js backend/final_results
    export REQUIRED_PROFILES="$PROFILES"
    export REQUIRED_SEEDS="$EVAL_SEEDS"
    export REQUIRED_ALGORITHMS="${FINAL_ALGORITHMS:-ewma_throughput,hybrid_buffer_throughput,advanced_full}"
    run_stage node scripts/validate_publication_evidence.js backend/final_results
    unset REQUIRED_PROFILES REQUIRED_SEEDS REQUIRED_ALGORITHMS
    run_stage node scripts/analyze_final_results.js backend/final_results
else
    log "Skipping advanced rerun because RUN_ADVANCED_AFTER_TRAIN=$RUN_ADVANCED_AFTER_TRAIN"
fi

log "Full research pipeline command finished"
