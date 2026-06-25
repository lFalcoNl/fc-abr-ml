# Ablation Study Protocol

This document defines the ablation study used to support the publication claim
that the proposed method is more than a tuned ABR heuristic. The goal is to
measure the incremental contribution of telemetry-rich state, training-only
teacher trajectories, counterfactual action-value targets, and the runtime
QoE/risk safety layer.

The central paper positioning is:

> This paper does not propose only another ABR heuristic. Instead, it
> introduces a reproducible methodology for designing, training, deploying, and
> evaluating telemetry-rich ML-based ABR in a real browser HLS environment. The
> proposed model learns QoE-oriented action values from trajectory consequences
> and training-only teacher policies, while runtime inference is performed
> through ONNX under identical deterministic network traces for all algorithms.

## Variants

All ablation variants preserve the browser model contract:

```text
ONNX input: (batch, 10, 44)
Model schema: abr_lstm_v7
Runtime: browser ONNX Runtime Web inside the HLS.js player loop
```

This is intentional. The ablation should test the scientific component, not
whether the browser can load a different feature shape. When a variant uses
fewer features, the unused dimensions are masked to zero in the training
dataset while the `(10, 44)` contract remains stable.

| Variant | Description | What It Tests |
| --- | --- | --- |
| `advanced_basic` | Throughput/buffer-oriented feature subset, no teacher trajectories, actor-only runtime use. | Whether a simple ML ABR state can learn useful decisions without rich telemetry or teacher supervision. |
| `advanced_telemetry` | Full 44-feature runtime telemetry, no teacher trajectories, actor-only runtime use. | Incremental value of RTT, jitter, queue, loss, HLS, QoE, and resource telemetry. |
| `advanced_teacher` | Full telemetry plus training-only teacher/oracle trajectories and moderate action-value supervision. | Incremental value of teacher-guided trajectory learning over measured-results-only training. |
| `advanced_action_value` | Throughput/buffer-oriented feature subset with candidate action-value supervision and runtime action scoring. | Incremental value of choosing by expected action quality instead of direct actor-only prediction. |
| `advanced_full` | Full proposed method: telemetry, teacher trajectories, action-value learning, and QoE/risk runtime scoring. | Combined contribution of the proposed system. |

The canonical machine-readable manifest is:

```text
ml/shared/ablation_variants.json
```

## Fairness Rules

- No variant may use trace name, scenario name, or seed as a runtime feature.
- Oracle lookahead is training-only and must never be used in browser
  inference or benchmark execution.
- All variants must be evaluated on the same traces, seeds, stress schedule,
  playback duration, QoE objective, telemetry schema, and HLS player control.
- Results must be produced by real benchmark JSON files. Do not manually edit
  result numbers.
- A publication claim should be made only from fresh comparable runs.

## Training Commands

Use a measured-result directory that contains comparable runs for the target
training set. If the current `backend/final_results` folder is not the intended
training matrix, pass a mounted directory explicitly:

```bash
MEASURED_RESULTS_DIR="../backend/experiments/results/training_matrix_20260519_171306_pre_advanced_rerun_seed42" \
EPOCHS=40 \
./scripts/run_ablation_study.sh advanced_basic
```

Then repeat for the other variants:

```bash
MEASURED_RESULTS_DIR="../backend/experiments/results/training_matrix_20260519_171306_pre_advanced_rerun_seed42" \
EPOCHS=40 \
./scripts/run_ablation_study.sh advanced_telemetry

MEASURED_RESULTS_DIR="../backend/experiments/results/training_matrix_20260519_171306_pre_advanced_rerun_seed42" \
TEACHER_RESULTS_DIR="../backend/teacher_results" \
EPOCHS=40 \
./scripts/run_ablation_study.sh advanced_teacher

MEASURED_RESULTS_DIR="../backend/experiments/results/training_matrix_20260519_171306_pre_advanced_rerun_seed42" \
EPOCHS=40 \
./scripts/run_ablation_study.sh advanced_action_value

MEASURED_RESULTS_DIR="../backend/experiments/results/training_matrix_20260519_171306_pre_advanced_rerun_seed42" \
TEACHER_RESULTS_DIR="../backend/teacher_results" \
EPOCHS=40 \
./scripts/run_ablation_study.sh advanced_full
```

For final paper-quality training, use a longer run after the short ablation
smoke looks stable:

```bash
MEASURED_RESULTS_DIR="../backend/experiments/results/training_matrix_20260519_171306_pre_advanced_rerun_seed42" \
TEACHER_RESULTS_DIR="../backend/teacher_results" \
EPOCHS=120 \
PATIENCE=20 \
MINIBATCH=512 \
PPO_UPDATES=2 \
./scripts/run_ablation_study.sh advanced_full
```

By default, ablation training does **not** overwrite the active browser model.
It stages the browser artifacts in:

```text
frontend/public/models/ablation_deploy/<variant>
```

and also copies a research artifact snapshot to:

```text
ml/ablation_artifacts/<variant>_<timestamp>
```

To intentionally replace the active browser model for evaluation, use:

```bash
DEPLOY_TO_V1=1 ./scripts/run_ablation_study.sh advanced_full
```

## Validation After Each Training Run

```bash
node scripts/validate_frontend_model_contract.js
docker compose run --rm ml-tools python /app/scripts/validate_ml_pipeline.py
```

The expected contract is:

```text
schema: abr_lstm_v7
input: (batch, 10, 44)
outputs: actor_probs, value, future_prediction, action_values
```

## Evaluation Commands

After training one variant, evaluate the deployed `advanced` policy on the
same benchmark suite. Archive the result folder with the variant name before
training the next variant.

Short gate:

```bash
ALGORITHMS=advanced \
NETWORK_PROFILES=stable_wifi_easy,home_evening_mild_congestion,docsis_bufferbloat_upload,train_tunnel_fades \
TRACE_SEEDS=42 \
MAX_ROUNDS=1 \
EXPERIMENT_DURATION_SEC=120 \
./scripts/run_research_from_zero.sh
```

Full ablation run:

```bash
ALGORITHMS=advanced \
NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,train_tunnel_fades,fake_recovery_mobile,lte_5g_handover,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=42,7,123,999 \
MAX_ROUNDS=1 \
EXPERIMENT_DURATION_SEC=120 \
./scripts/run_research_from_zero.sh
```

## Comparing Ablation Results

After each variant has a result archive, compare them:

```bash
node scripts/compare_ablation_results.js \
  advanced_basic=backend/final_results_archive/<advanced_basic_results> \
  advanced_telemetry=backend/final_results_archive/<advanced_telemetry_results> \
  advanced_teacher=backend/final_results_archive/<advanced_teacher_results> \
  advanced_full=backend/final_results_archive/<advanced_full_results>
```

The script prints a per-trace table and writes:

```text
results/ablation_summary.json
```

## How To Interpret The Claim

Publication-safe evidence should show:

- `advanced_telemetry` improves over `advanced_basic` on medium/hard traces,
  proving that rich telemetry is useful.
- `advanced_teacher` improves over `advanced_telemetry`, proving that
  teacher-guided trajectory learning adds information beyond measured
  historical decisions.
- `advanced_full` is strongest or close to strongest across traces, proving
  that action-value learning and runtime QoE/risk scoring matter in the real
  browser HLS loop.

If a variant does not improve, that is still publishable if reported honestly:
it identifies which component does not contribute under the current trace set
and prevents overclaiming.
