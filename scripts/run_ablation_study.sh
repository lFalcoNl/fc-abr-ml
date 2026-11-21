#!/usr/bin/env bash
set -euo pipefail

VARIANT="${1:-${ABLATION_VARIANT:-advanced_full}}"

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

MEASURED_RESULTS_DIR="${MEASURED_RESULTS_DIR:-../backend/final_results}"
TEACHER_RESULTS_DIR="${TEACHER_RESULTS_DIR:-../backend/teacher_results}"
EPOCHS="${EPOCHS:-40}"
MINIBATCH="${MINIBATCH:-512}"
PPO_UPDATES="${PPO_UPDATES:-2}"
PATIENCE="${PATIENCE:-10}"
TORCH_NUM_THREADS="${TORCH_NUM_THREADS:-8}"
TRAIN_DEVICE="${TRAIN_DEVICE:-auto}"
DEPLOY_TO_V1="${DEPLOY_TO_V1:-0}"

if [ "$DEPLOY_TO_V1" = "1" ]; then
    FRONTEND_MODEL_DIR_IN_CONTAINER="../frontend/public/models/v1"
else
    FRONTEND_MODEL_DIR_IN_CONTAINER="../frontend/public/models/ablation_deploy/$VARIANT"
fi

case "$VARIANT" in
    advanced_basic)
        FEATURE_MODE="basic"
        USE_TEACHERS="0"
        ACTION_VALUE_COEF_DEFAULT="0.0"
        RUNTIME_MODE="actor_only"
        RESULTS_DIRS_IN_CONTAINER="$MEASURED_RESULTS_DIR"
        ;;
    advanced_telemetry)
        FEATURE_MODE="full"
        USE_TEACHERS="0"
        ACTION_VALUE_COEF_DEFAULT="0.0"
        RUNTIME_MODE="actor_only"
        RESULTS_DIRS_IN_CONTAINER="$MEASURED_RESULTS_DIR"
        ;;
    advanced_teacher)
        FEATURE_MODE="full"
        USE_TEACHERS="1"
        ACTION_VALUE_COEF_DEFAULT="0.8"
        RUNTIME_MODE="action_value"
        RESULTS_DIRS_IN_CONTAINER="$MEASURED_RESULTS_DIR,$TEACHER_RESULTS_DIR"
        ;;
    advanced_action_value)
        FEATURE_MODE="basic"
        USE_TEACHERS="0"
        ACTION_VALUE_COEF_DEFAULT="1.4"
        RUNTIME_MODE="action_value"
        RESULTS_DIRS_IN_CONTAINER="$MEASURED_RESULTS_DIR"
        ;;
    advanced_full)
        FEATURE_MODE="full"
        USE_TEACHERS="1"
        ACTION_VALUE_COEF_DEFAULT="1.8"
        RUNTIME_MODE="full_risk"
        RESULTS_DIRS_IN_CONTAINER="$MEASURED_RESULTS_DIR,$TEACHER_RESULTS_DIR"
        ;;
    *)
        echo "Unknown ablation variant: $VARIANT" >&2
        echo "Use: advanced_basic, advanced_telemetry, advanced_teacher, advanced_action_value, advanced_full" >&2
        exit 2
        ;;
esac

ACTION_VALUE_COEF="${ACTION_VALUE_COEF:-$ACTION_VALUE_COEF_DEFAULT}"

cd "$PROJECT_ROOT"

echo "== AdaptiveMLStreaming ablation training =="
echo "variant:              $VARIANT"
echo "feature mode:         $FEATURE_MODE"
echo "teacher trajectories: $USE_TEACHERS"
echo "runtime mode:         $RUNTIME_MODE"
echo "action value coef:    $ACTION_VALUE_COEF"
echo "results dirs:         $RESULTS_DIRS_IN_CONTAINER"
echo "epochs:               $EPOCHS"
echo "frontend deploy dir:  $FRONTEND_MODEL_DIR_IN_CONTAINER"
echo

docker compose run --rm \
    -e RESULTS_DIRS="$RESULTS_DIRS_IN_CONTAINER" \
    -e ABLATION_VARIANT="$VARIANT" \
    -e ABLATION_FEATURE_MODE="$FEATURE_MODE" \
    -e ABLATION_USES_TEACHERS="$USE_TEACHERS" \
    -e ABLATION_RUNTIME_MODE="$RUNTIME_MODE" \
    -e ACTION_VALUE_COEF="$ACTION_VALUE_COEF" \
    -e EPOCHS="$EPOCHS" \
    -e MINIBATCH="$MINIBATCH" \
    -e PPO_UPDATES="$PPO_UPDATES" \
    -e PATIENCE="$PATIENCE" \
    -e TORCH_NUM_THREADS="$TORCH_NUM_THREADS" \
    -e TRAIN_DEVICE="$TRAIN_DEVICE" \
    -e FRONTEND_MODEL_DIR="$FRONTEND_MODEL_DIR_IN_CONTAINER" \
    ml-tools bash -lc 'python dataset_builder.py && python train_models.py'

STAMP="$(date -u +%Y%m%d_%H%M%S)"
ARTIFACT_DIR="$PROJECT_ROOT/ml/ablation_artifacts/${VARIANT}_${STAMP}"
mkdir -p "$ARTIFACT_DIR"

for file in \
    advanced_lstm.onnx \
    model_metadata.json \
    normalization.json \
    dataset_manifest.json \
    training_metrics.json \
    best_metrics.json \
    shared/feature_schema.json \
    shared/ablation_variants.json
do
    if [ -f "$PROJECT_ROOT/ml/$file" ]; then
        mkdir -p "$ARTIFACT_DIR/$(dirname "$file")"
        cp "$PROJECT_ROOT/ml/$file" "$ARTIFACT_DIR/$file"
    fi
done

echo
echo "Saved ablation artifact copy:"
echo "$ARTIFACT_DIR"
echo
if [ "$DEPLOY_TO_V1" = "1" ]; then
    echo "The trained model was deployed to the active browser model folder:"
    echo "$PROJECT_ROOT/frontend/public/models/v1"
else
    echo "The trained model was NOT deployed over the active browser model."
    echo "It was staged for inspection at:"
    echo "$PROJECT_ROOT/frontend/public/models/ablation_deploy/$VARIANT"
    echo
    echo "To intentionally deploy an ablation variant to v1, rerun with:"
    echo "DEPLOY_TO_V1=1 ./scripts/run_ablation_study.sh $VARIANT"
fi
echo
echo "Validate the deployed browser contract with:"
echo "node scripts/validate_frontend_model_contract.js"
echo "docker compose run --rm ml-tools python /app/scripts/validate_ml_pipeline.py"
