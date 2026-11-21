#!/usr/bin/env sh
set -eu

log() {
    printf '[container %s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*"
}

clear_results() {
    rm -rf \
        /app/backend/experiments/results/* \
        /app/backend/experiments/artifacts/* \
        /app/backend/final_results/*
}

copy_training_results() {
    mkdir -p \
        /app/ml/docker_artifacts/training_results \
        /app/ml/docker_artifacts/training_artifacts

    cp -f /app/backend/final_results/*.json \
        /app/ml/docker_artifacts/training_results/ 2>/dev/null || true

    cp -f /app/backend/experiments/artifacts/*.json \
        /app/ml/docker_artifacts/training_artifacts/ 2>/dev/null || true
}

copy_model_artifacts() {
    mkdir -p /app/ml/docker_artifacts

    cp -f \
        /app/ml/abr_dataset.npz \
        /app/ml/normalization.json \
        /app/ml/dataset_manifest.json \
        /app/ml/training_metrics.json \
        /app/ml/best_metrics.json \
        /app/ml/best_model.pt \
        /app/ml/advanced_lstm.onnx \
        /app/ml/model_metadata.json \
        /app/ml/docker_artifacts/
}

run_research_phase() {
    phase="$1"
    profiles="$2"
    seeds="$3"
    rounds="$4"
    duration="$5"

    phase_algorithms="${PHASE_ALGORITHMS:-${ALGORITHMS:-ewma_throughput,hybrid_buffer_throughput,advanced_full}}"

    log "running ${phase}: profiles=${profiles}, seeds=${seeds}, rounds=${rounds}, run_duration=${duration}, algorithms=${phase_algorithms}"

    NETWORK_PROFILES="$profiles" \
    TRACE_SEEDS="$seeds" \
    MAX_ROUNDS="$rounds" \
    RUN_DURATION_SEC="$duration" \
    ALGORITHMS="$phase_algorithms" \
        node /app/backend/experiments/researchRunner.js
}

if [ "${SKIP_TRACE_GEN:-0}" = "1" ]; then
    log "stage 1/8 SKIP_TRACE_GEN=1 - using pre-installed traces in traces/generated (e.g. real held-out suite); no regen/validation"
else
    log "stage 1/8 generating deterministic traces"
    python3 /app/backend/experiments/traces/generate_traces.py \
        --output-root /app/backend/experiments/traces/generated \
        --seeds "${TRACE_SEEDS:-42},${TRAIN_TRACE_SEEDS:-},${EVAL_TRACE_SEEDS:-}"
    python3 /app/backend/experiments/traces/validate_traces.py \
        --root /app/backend/experiments/traces/generated
fi

log "stage 2/8 starting backend"
cd /app/backend
node server.js &

log "stage 3/8 waiting for backend health"
until curl -fsS http://localhost:4000/health >/dev/null; do
    log "backend not healthy yet; sleeping"
    sleep 1
done

DEFAULT_BENCHMARK_PROFILES="stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,train_tunnel_fades,fake_recovery_mobile,lte_5g_handover,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts"

if [ "${TRAIN_AFTER:-1}" = "1" ]; then
    log "stage 4/8 collecting training data"
    clear_results
    PHASE_ALGORITHMS="${TRAIN_ALGORITHMS:-ewma_throughput,hybrid_buffer_throughput}" \
    run_research_phase \
        "training-data collection" \
        "${TRAIN_NETWORK_PROFILES:-${NETWORK_PROFILES:-${DEFAULT_BENCHMARK_PROFILES}}}" \
        "${TRAIN_TRACE_SEEDS:-${TRACE_SEEDS:-42}}" \
        "${TRAIN_MAX_ROUNDS:-${MAX_ROUNDS:-3}}" \
        "${TRAIN_RUN_DURATION_SEC:-${RUN_DURATION_SEC:-0}}"

    copy_training_results

    if [ "${GENERATE_TEACHERS:-1}" = "1" ]; then
        log "stage 5/8 generating training-only teacher trajectories"
        rm -rf /app/backend/teacher_results
        mkdir -p /app/backend/teacher_results

        cd /app/ml
        python generate_teacher_trajectories.py \
            --traces-root /app/backend/experiments/traces/generated \
            --output-dir /app/backend/teacher_results \
            --profiles "${TRAIN_NETWORK_PROFILES:-${NETWORK_PROFILES:-${DEFAULT_BENCHMARK_PROFILES}}}" \
            --seeds "${TEACHER_TRACE_SEEDS:-${TRAIN_TRACE_SEEDS:-${TRACE_SEEDS:-42}}}" \
            --clean

        DATASET_RESULTS_DIRS="/app/backend/final_results,/app/backend/teacher_results"
    else
        log "stage 5/8 skipping teacher trajectories because GENERATE_TEACHERS=${GENERATE_TEACHERS:-1}"
        DATASET_RESULTS_DIRS="/app/backend/final_results"
    fi

    log "stage 6/8 building ML dataset"
    cd /app/ml
    RESULTS_DIR=/app/backend/final_results \
    RESULTS_DIRS="$DATASET_RESULTS_DIRS" \
        python dataset_builder.py

    log "stage 7/8 training and exporting fresh ONNX"
    EPOCHS="${TRAIN_EPOCHS:-120}" python train_models.py
    copy_model_artifacts

    log "fresh ONNX deployed to /app/frontend/public/models/v1/advanced_lstm.onnx"
else
    log "stage 4/8 skipping training data collection and ONNX training because TRAIN_AFTER=${TRAIN_AFTER:-1}"
fi

log "stage 7/8 running final evaluation with current browser ONNX"
cd /app/backend
clear_results
node /app/scripts/validate_frontend_model_contract.js \
    /app/frontend/public/models/v1
PHASE_ALGORITHMS="${EVAL_ALGORITHMS:-ewma_throughput,hybrid_buffer_throughput,advanced_full}" \
run_research_phase \
    "final evaluation" \
    "${EVAL_NETWORK_PROFILES:-${NETWORK_PROFILES:-${DEFAULT_BENCHMARK_PROFILES}}}" \
    "${EVAL_TRACE_SEEDS:-${TRACE_SEEDS:-42}}" \
    "${EVAL_MAX_ROUNDS:-${MAX_ROUNDS:-3}}" \
    "${EVAL_RUN_DURATION_SEC:-${RUN_DURATION_SEC:-0}}"

log "stage 8/8 comparing final evaluation results"
node /app/scripts/validate_result_files.js /app/backend/final_results
REQUIRED_PROFILES="${EVAL_NETWORK_PROFILES:-${NETWORK_PROFILES:-${DEFAULT_BENCHMARK_PROFILES}}}" \
REQUIRED_SEEDS="${EVAL_TRACE_SEEDS:-${TRACE_SEEDS:-42}}" \
REQUIRED_ALGORITHMS="${EVAL_ALGORITHMS:-ewma_throughput,hybrid_buffer_throughput,advanced_full}" \
    node /app/scripts/validate_publication_evidence.js /app/backend/final_results
node /app/backend/experiments/compareResults.js
