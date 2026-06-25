# ML Pipeline

The research pipeline is intentionally staged so measured benchmark data,
training-only teacher data, model training, and final evaluation stay separate.

## 1. Generate And Validate Traces

```bash
python3 backend/experiments/traces/generate_traces.py --seeds 42,7,123,999
python3 backend/experiments/traces/validate_traces.py
```

## 2. Collect Measured Browser Results

```bash
ALGORITHMS=throughput_basic,buffer_basic,ewma_throughput,hybrid_buffer_throughput \
NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,train_tunnel_fades,fake_recovery_mobile,lte_5g_handover,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=42 \
MAX_ROUNDS=1 \
EXPERIMENT_DURATION_SEC=120 \
./scripts/run_research_from_zero.sh
```

Measured JSONs are written to:

```text
backend/final_results
```

## 3. Generate Training-Only Teacher Data

Teacher trajectories are not benchmark results. They are used only to create
decision-quality/action-value supervision.

```bash
docker compose run --rm ml-tools python generate_teacher_trajectories.py --clean
```

Teacher JSONs are written to:

```text
backend/teacher_results
```

The default teacher set includes:

- `safe_max_qoe`
- `recovery_aware`
- `stall_avoidance`
- `oscillation_penalty`
- `oracle_lookahead`
- `high_capacity_climb`
- `safe_probe_climb`
- `latency_queue_guard`
- `fake_recovery_guard`
- `prefade_buffer_builder`

These policies are training-only. `oracle_lookahead` may use short future trace
lookahead for offline action-quality labels, but no teacher policy is allowed
in the final browser benchmark matrix.

## 4. Build Dataset

```bash
docker compose run --rm ml-tools bash -lc \
'RESULTS_DIRS="../backend/final_results,../backend/teacher_results" python dataset_builder.py'
```

The dataset builder creates:

- `ml/abr_dataset.npz`
- `ml/normalization.json`
- `ml/dataset_manifest.json`

The label design is action-value based. The model is trained to score candidate
bitrates, not just copy the historical action selected by a baseline.

When result JSONs include deterministic-loader trace bandwidth, the dataset
builder uses that current-capacity evidence only for offline counterfactual
action scoring. This fixes the low-bitrate label trap where a run delivered at
707 kbps can make measured transfer rate look low and falsely teach that the
lowest rendition is optimal forever. Browser inference still receives only
causal runtime features and never receives future trace information.

## 5. Train, Export, Archive, Deploy

```bash
docker compose run --rm ml-tools bash -lc 'EPOCHS=120 python train_models.py'
```

The trainer auto-selects the fastest available device in this order:

1. CUDA GPU
2. Apple MPS
3. CPU

It prints the selected device, CUDA/MPS availability, CPU thread count,
minibatch size, train/validation sizes, epoch time, ETA, best validation score,
checkpoint path, and ONNX export path.

Useful performance knobs:

```bash
EPOCHS=120 MINIBATCH=512 PPO_UPDATES=3 TORCH_NUM_THREADS=8 python train_models.py
```

Local Apple Silicon MPS training:

```bash
cd ml
TRAIN_DEVICE=mps EPOCHS=120 MINIBATCH=512 python train_models.py
```

CPU-only deterministic fallback:

```bash
docker compose run --rm ml-tools bash -lc \
'TRAIN_DEVICE=cpu TORCH_NUM_THREADS=8 EPOCHS=120 MINIBATCH=256 python train_models.py'
```

NVIDIA CUDA Docker training requires the NVIDIA Container Toolkit and the CUDA
override file:

```bash
docker compose -f docker-compose.yml -f docker-compose.gpu.yml run --rm ml-tools \
  bash -lc 'TRAIN_DEVICE=cuda USE_MIXED_PRECISION=1 EPOCHS=120 MINIBATCH=1024 python train_models.py'
```

Docker on macOS cannot access Apple MPS from inside the Linux container. Use
local Python for MPS, or Docker CPU fallback for full environment isolation.

Training writes model artifacts in `ml/` and deploys fresh browser artifacts to:

```text
frontend/public/models/v1
```

Existing browser artifacts are archived first under:

```text
frontend/public/models/archive/<timestamp>_<hash>
```

## 6. Validate Contracts

```bash
docker compose run --rm ml-tools python /app/scripts/validate_ml_pipeline.py
```

This checks feature order, normalization, QoE version, ONNX input shape, ONNX
outputs, and browser artifact compatibility.

## 7. Re-Evaluate Advanced

```bash
ALGORITHMS=advanced_full \
NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,train_tunnel_fades,fake_recovery_mobile,lte_5g_handover,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=42 \
MAX_ROUNDS=1 \
EXPERIMENT_DURATION_SEC=120 \
./scripts/run_research_from_zero.sh
```

Do not claim improvement until these new JSONs are compared against the matching
baseline JSONs collected under the same trace/seed/duration/stress settings.

## 8. Train Ablation Variants

Each advanced variant keeps the same ONNX input contract but changes feature
masking, teacher use, and runtime action scoring:

```bash
./scripts/run_ablation_study.sh advanced_basic
./scripts/run_ablation_study.sh advanced_telemetry
./scripts/run_ablation_study.sh advanced_teacher
./scripts/run_ablation_study.sh advanced_action_value
DEPLOY_TO_V1=1 ./scripts/run_ablation_study.sh advanced_full
```

Only `DEPLOY_TO_V1=1` replaces the active browser model in
`frontend/public/models/v1`. Other variants are staged under
`frontend/public/models/ablation_deploy/<variant>`.
