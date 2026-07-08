# AdaptiveMLStreaming Research Workflow

Publication novelty notes are maintained in
[`docs/research_novelty.md`](docs/research_novelty.md).

This project separates benchmark evaluation from training data generation.
Runtime benchmark JSON files measure actual HLS playback in the browser.
Teacher trajectory JSON files are training-only signals used to teach action
quality; they must not be reported as benchmark performance.

## Research Method

The advanced policy is intended to be a QoE-aware risk-predictive ABR policy.
The model predicts action values for the bitrate ladder, and the browser policy
scores candidate bitrates using:

- expected bitrate utility
- rebuffer/stall risk
- buffer impact
- switch penalty
- latency and queue pressure
- fake recovery risk
- safe upgrade confidence

The model must not use trace names, scenario names, seeds, or wall-clock time as
features. Oracle lookahead is allowed only for offline training labels.

## Main Stages

1. Generate deterministic traces.
2. Run Docker browser experiments to produce real result JSON files.
3. Generate training-only teacher trajectories.
4. Build the dataset from real results plus teacher trajectories.
5. Train and export the browser ONNX model.
6. Validate feature, QoE, normalization, and ONNX contracts.
7. Rerun browser experiments with the fresh model.
8. Compare measured results against throughput and buffer baselines.

## Commands

Generate and validate traces:

```bash
python3 backend/experiments/traces/generate_traces.py
python3 backend/experiments/traces/validate_traces.py
```

Run real browser experiments in Docker:

```bash
ALGORITHMS=throughput,buffer,advanced \
NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,train_tunnel_fades,fake_recovery_mobile,lte_5g_handover,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=42 \
MAX_ROUNDS=1 \
EXPERIMENT_DURATION_SEC=120 \
./scripts/run_research_from_zero.sh
```

Generate training-only teacher trajectories:

```bash
docker compose run --rm ml-tools bash -lc \
'python generate_teacher_trajectories.py \
  --traces-root ../backend/experiments/traces/generated \
  --output-dir ../backend/teacher_results \
  --seeds 42,7,123,999 \
  --clean'
```

Build a dataset from real results plus teacher trajectories:

```bash
docker compose run --rm ml-tools bash -lc \
'RESULTS_DIRS="../backend/final_results,../backend/teacher_results" python dataset_builder.py'
```

Train and deploy the model:

```bash
docker compose run --rm ml-tools bash -lc 'EPOCHS=120 python train_models.py'
```

Validate ML/runtime contracts:

```bash
docker compose run --rm ml-tools python /app/scripts/validate_ml_pipeline.py
```

Validate benchmark result JSONs:

```bash
node scripts/validate_result_files.js backend/final_results
```

Rerun only advanced with the newly deployed model:

```bash
ALGORITHMS=advanced \
NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,train_tunnel_fades,fake_recovery_mobile,lte_5g_handover,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=42 \
MAX_ROUNDS=1 \
EXPERIMENT_DURATION_SEC=120 \
./scripts/run_research_from_zero.sh
```

Compare measured result JSONs:

```bash
node scripts/analyze_final_results.js backend/final_results
```

Optional full staged pipeline:

```bash
RUN_BASELINES=1 \
RUN_ADVANCED_AFTER_TRAIN=1 \
TRAIN_TRACE_SEEDS=42,7,123,999 \
EVAL_TRACE_SEEDS=42 \
EPOCHS=120 \
./scripts/run_full_research_pipeline.sh
```

## Teacher Policies

- `safe_max_qoe`: teaches safe high-bitrate climbing when throughput, buffer,
  and latency support it.
- `recovery_aware`: teaches caution after fake recovery and earlier release
  after sustained recovery.
- `stall_avoidance`: teaches emergency low-buffer behavior without making that
  behavior permanent.
- `oscillation_penalty`: teaches switch-cost-aware adaptation.
- `oracle_lookahead`: training-only short-horizon oracle. It may use future
  trace samples offline, but it is never a runtime benchmark policy.

## Reporting Rule

Only `backend/final_results` browser experiment files are measured benchmark
results. Files in `backend/teacher_results` are training artifacts and must be
excluded from published performance tables.
