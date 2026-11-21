# End-To-End Runbook

This runbook is the shortest verified command map for running the project from
zero, collecting result JSON files, building a dataset, training/deploying the
browser ONNX model, and re-evaluating.

## Current Model Contract

The source runtime expects:

```text
schema: abr_lstm_v7
input:  [batch, 10, 44]
output: actor_probs, value, future_prediction, action_values
```

Before running `advanced`, validate the deployed browser model:

```bash
node scripts/validate_frontend_model_contract.js
```

For the full ONNX check, use the ML container:

```bash
docker compose run --rm ml-tools python /app/scripts/validate_ml_pipeline.py
```

## A. Clean Docker Rebuild And Evaluation

```bash
docker compose down --remove-orphans --volumes
docker builder prune -f

ALGORITHMS=throughput,buffer \
NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,train_tunnel_fades,fake_recovery_mobile,lte_5g_handover,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=42 \
MAX_ROUNDS=1 \
EXPERIMENT_DURATION_SEC=120 \
./scripts/run_research_from_zero.sh
```

Use `ALGORITHMS=throughput,buffer` until a fresh v7 model is trained. After
training and validation, include `advanced`. For publication evidence, use
multiple seeds such as `TRACE_SEEDS=42,7,123,999`.

Outputs:

```text
backend/final_results
backend/final_results_archive/<timestamp>_<profiles>_seeds_<seeds>
backend/experiments/results
backend/experiments/artifacts
```

## B. Manual Browser Mode

```bash
cd backend
npm install
PORT=4000 node server.js
```

Open:

```text
http://localhost:4000
```

Expected:

- `/api/defaultTrace` returns a deterministic trace.
- `/api/server-status` returns CPU/RAM.
- `/api/clientMetrics` accepts telemetry after Start Stream.
- HLS loads from `/hls/master.m3u8`.
- `throughput` and `buffer` run without ONNX.
- `advanced` requires a validated v7 model in `frontend/public/models/v1`.

## C. Generate And Validate Traces

```bash
python3 backend/experiments/traces/generate_traces.py --seeds 42,7,123,999
python3 backend/experiments/traces/validate_traces.py
```

Expected:

```text
backend/experiments/traces/generated/<profile>/<profile>_seed<seed>.json
```

Each trace is exactly 120 samples.

## D. Validate Result JSON Files

```bash
node scripts/validate_result_files.js backend/final_results
```

This checks benchmark JSON schema, QoE version, telemetry fields, HLS fatal
counts, and prevents training-only teacher files from being mixed into final
benchmark results.

For paper-grade comparable evidence, also require the complete matrix:

```bash
REQUIRED_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,train_tunnel_fades,fake_recovery_mobile,lte_5g_handover,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
REQUIRED_ALGORITHMS=throughput_basic,buffer_basic,ewma_throughput,hybrid_buffer_throughput,advanced_full \
REQUIRED_SEEDS=42,7,123,999 \
node scripts/validate_publication_evidence.js backend/final_results
```

## E. Generate Teacher Data

Teacher data is training-only and must not be reported as benchmark output.

```bash
docker compose run --rm ml-tools python generate_teacher_trajectories.py --clean
```

Outputs:

```text
backend/teacher_results
```

## F. Build Dataset

```bash
docker compose run --rm ml-tools bash -lc \
'RESULTS_DIRS="../backend/final_results,../backend/teacher_results" python dataset_builder.py'
```

Outputs:

```text
ml/abr_dataset.npz
ml/normalization.json
ml/dataset_manifest.json
```

Expected state shape:

```text
(samples, 10, 44)
```

## G. Train, Export, Archive, Deploy ONNX

Docker CPU, reproducible:

```bash
docker compose run --rm ml-tools bash -lc \
'TRAIN_DEVICE=cpu TORCH_NUM_THREADS=8 EPOCHS=120 MINIBATCH=256 PPO_UPDATES=3 python train_models.py'
```

Local Apple Silicon MPS:

```bash
cd ml
TRAIN_DEVICE=mps EPOCHS=120 MINIBATCH=512 PPO_UPDATES=3 python train_models.py
```

NVIDIA CUDA Docker:

```bash
docker compose -f docker-compose.yml -f docker-compose.gpu.yml run --rm ml-tools \
  bash -lc 'TRAIN_DEVICE=cuda USE_MIXED_PRECISION=1 EPOCHS=120 MINIBATCH=1024 PPO_UPDATES=3 python train_models.py'
```

Training archives old browser artifacts and deploys fresh files to:

```text
frontend/public/models/v1/advanced_lstm.onnx
frontend/public/models/v1/model_metadata.json
frontend/public/models/v1/feature_schema.json
frontend/public/models/v1/normalization.json
```

Old models are archived under:

```text
frontend/public/models/archive/<timestamp>_<model_hash>
```

## H. Validate New Model

```bash
node scripts/validate_frontend_model_contract.js
docker compose run --rm ml-tools python /app/scripts/validate_ml_pipeline.py
```

Optional local backend/API smoke test:

```bash
cd backend
PORT=4000 node server.js
```

In another terminal:

```bash
node scripts/smoke_backend_endpoints.js http://127.0.0.1:4000
```

## I. Re-Evaluate With Advanced

```bash
ALGORITHMS=throughput_basic,buffer_basic,ewma_throughput,hybrid_buffer_throughput,advanced_full \
NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,train_tunnel_fades,fake_recovery_mobile,lte_5g_handover,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=42 \
MAX_ROUNDS=1 \
EXPERIMENT_DURATION_SEC=120 \
./scripts/run_research_from_zero.sh
```

## J. Compare Results

```bash
node backend/experiments/compareResults.js
node scripts/analyze_final_results.js backend/final_results
```

For old/new comparison, keep old runs in `backend/final_results_archive` and
compare the relevant archive directory against the new `backend/final_results`.

## K. One-Command Publication Pipeline

This command performs trace generation, baseline collection, teacher generation,
dataset build, training/deployment, model validation, final comparable
evaluation, schema validation, evidence validation, and summary analysis.

```bash
TRAIN_TRACE_SEEDS=42,7,123,999 \
EVAL_TRACE_SEEDS=42,7,123,999 \
EPOCHS=120 \
./scripts/run_full_research_pipeline.sh
```

The command is intentionally strict: it fails before advanced evaluation if the
browser model is stale or if the deployed ONNX/metadata contract does not match
`abr_lstm_v7` with `(batch, 10, 44)` input.
