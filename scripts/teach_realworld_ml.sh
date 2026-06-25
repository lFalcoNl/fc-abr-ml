#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PROFILES="${NETWORK_PROFILES:-stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts}"
SEEDS="${TRACE_SEEDS:-7,42,123,999}"
EPOCHS_VALUE="${EPOCHS:-80}"
MINIBATCH_VALUE="${MINIBATCH:-512}"
PPO_UPDATES_VALUE="${PPO_UPDATES:-2}"
PATIENCE_VALUE="${PATIENCE:-16}"
THREADS_VALUE="${TORCH_NUM_THREADS:-8}"
TRAINING_RESULTS_DIRS_VALUE="${TRAINING_RESULTS_DIRS:-../backend/teacher_results,../backend/final_results}"

log() {
    printf '\n[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*"
}

log "Generating deterministic real-world traces"
python3 backend/experiments/traces/generate_traces.py \
    --seeds "$SEEDS" \
    --duration 120

python3 backend/experiments/traces/validate_traces.py \
    --root backend/experiments/traces/generated \
    --duration 120

mkdir -p results

log "Writing trace ladder/opportunity evidence"
TRACE_SEEDS="$SEEDS" \
NETWORK_PROFILES="$PROFILES" \
OUTPUT_JSON=results/trace_ladder_feasibility.json \
node scripts/analyze_trace_ladder_feasibility.js

TRACE_SEEDS="$SEEDS" \
NETWORK_PROFILES="$PROFILES" \
OUTPUT_JSON=results/trace_policy_advantages.json \
node scripts/analyze_trace_policy_advantages.js

log "Generating training-only teacher trajectories"
docker compose run --rm ml-tools bash -lc \
    "python generate_teacher_trajectories.py \
        --traces-root ../backend/experiments/traces/generated \
        --output-dir ../backend/teacher_results \
        --profiles '$PROFILES' \
        --seeds '$SEEDS' \
        --clean"

log "Building dataset from clean teacher/measured results"
log "Training result dirs: $TRAINING_RESULTS_DIRS_VALUE"
docker compose run --rm ml-tools bash -lc \
    "RESULTS_DIRS='$TRAINING_RESULTS_DIRS_VALUE' python dataset_builder.py"

log "Training and deploying Advanced-full ONNX"
docker compose run --rm ml-tools bash -lc \
    "TRAIN_DEVICE=\${TRAIN_DEVICE:-cpu} \
     TORCH_NUM_THREADS=$THREADS_VALUE \
     EPOCHS=$EPOCHS_VALUE \
     MINIBATCH=$MINIBATCH_VALUE \
     PPO_UPDATES=$PPO_UPDATES_VALUE \
     PATIENCE=$PATIENCE_VALUE \
     python train_models.py"

log "Validating deployed model contract"
node scripts/validate_frontend_model_contract.js
docker compose run --rm ml-tools python /app/scripts/validate_ml_pipeline.py

log "Done. Run seed-7 test with:"
cat <<'EOF'
DOCKER_API_VERSION=1.50 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS=ewma_throughput,hybrid_buffer_throughput,advanced_full \
NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=7 MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 \
HEARTBEAT_SECONDS=30 GENERATE_TEACHERS=0 ./scripts/run_research_from_zero.sh
EOF
