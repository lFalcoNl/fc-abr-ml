# Reproducible ML-ABR Research Pipeline

This repository evaluates throughput-based ABR, buffer-based ABR, and ML-based ABR under the same deterministic network traces, resource pressure settings, HLS assets, browser runtime, telemetry schema, and QoE calculation.

The pipeline is designed for research evaluation. It does not boost QoE, hide stalls, replay different traces per algorithm, or alter baseline measurements.

## Docker Workflow

Fresh run from zero, no Docker build cache, deleting previous generated experiment outputs first:

```bash
./scripts/run_research_from_zero.sh
```

By default this runs the automated experiment workflow only:

1. stop and remove old experiment containers
2. delete generated experiment JSON outputs
3. build the runner image from zero without Docker cache
4. generate deterministic traces
5. run browser-based HLS experiments
6. save per-run JSON files
7. print live and final comparison tables

Training is intentionally separate. The `advanced` policy uses whatever ONNX model is currently deployed in `frontend/public/models/v1`. This keeps the PhD workflow explicit: collect JSON, build dataset, train, deploy ONNX, then rerun evaluation.

Use separate training and final-evaluation traces when reporting results:

```bash
NETWORK_PROFILES=mobile_edge_cell,oscillation_hell,train_tunnel,saturated_lte,buffer_killer,wifi_interference \
ALGORITHMS=throughput,buffer,advanced \
TRACE_SEEDS=42,1337,2025 \
MAX_ROUNDS=1 \
./scripts/run_research_from_zero.sh

docker compose build ml-tools
EPOCHS=120 docker compose run --rm ml-tools python dataset_builder.py
EPOCHS=120 docker compose run --rm ml-tools python train_models.py

NETWORK_PROFILES=queue_buildup,false_recovery_trap,recovery_cycler,stable_wifi \
ALGORITHMS=throughput,buffer,advanced \
TRACE_SEEDS=42 \
MAX_ROUNDS=1 \
./scripts/run_research_from_zero.sh
```

Do not train on the held-out final benchmark traces and then report those same traces as final test performance.

Docker registry/network note: a true from-scratch build must download the configured base image at least once. The default is `mcr.microsoft.com/devcontainers/javascript-node:1-20-bookworm`, chosen to avoid the Docker Hub timeout seen with `node:22-bookworm-slim`. The script retries the base image pull. If the registry is unavailable, wait and rerun, or use `SKIP_BUILD=1` only with an already-built image.

Manual Docker commands:

```bash
docker compose down --remove-orphans --volumes
DOCKER_BUILDKIT=0 docker compose build --no-cache --pull adaptive-ml-runner
docker compose up --force-recreate --renew-anon-volumes --abort-on-container-exit --exit-code-from adaptive-ml-runner adaptive-ml-runner
```

Run a shorter smoke suite:

```bash
RUN_DURATION_SEC=30 MAX_ROUNDS=1 NETWORK_PROFILES=wifi_interference docker compose up --abort-on-container-exit --exit-code-from adaptive-ml-runner adaptive-ml-runner
```

Useful deterministic overrides:

```bash
ALGORITHMS=throughput,buffer,advanced
NETWORK_PROFILES=stable_wifi,wifi_interference,false_recovery_trap,oscillation_hell,queue_buildup,train_tunnel,saturated_lte,recovery_cycler,buffer_killer
TRACE_SEEDS=42
MAX_ROUNDS=3
EXPERIMENT_DURATION_SEC=120
STRESS_CPU_LOAD=35
STRESS_RAM_LOAD=18
RUN_DURATION_SEC=0
```

`RUN_DURATION_SEC=0` means use the full trace length.

## Local Workflow

Start the backend:

```bash
cd backend
PORT=4000 npm start
```

Generate deterministic traces:

```bash
cd backend
npm run research:traces
```

Run experiments locally:

```bash
cd backend
BASE_URL=http://127.0.0.1:4000 npm run research:run
```

Compare algorithms:

```bash
cd backend
npm run research:compare
```

## Experiment Flow

1. `backend/experiments/traceGenerator.js` generates seeded trace JSON files.
2. `backend/experiments/researchRunner.js` launches Chromium with Puppeteer.
3. Each `(round, seed, profile, algorithm)` run receives:
   - identical trace file and SHA-256 hash
   - identical stress-ng CPU/RAM configuration
   - deterministic experiment ID
   - same HLS media ladder
   - same frontend/backend code path
4. The frontend starts backend telemetry, initializes the selected ABR policy, then restarts trace replay immediately before playback and telemetry begin.
5. The runner records browser telemetry once per second and finalizes backend telemetry.
6. Results are written to:
   - `backend/experiments/results/*.json`
   - `backend/final_results/*.json`
   - `backend/experiments/artifacts/*.json`

## Dataset Generation

The final result files are compatible with `ml/dataset_builder.py`.

Docker, recommended:

```bash
docker compose build ml-tools
docker compose run --rm ml-tools python dataset_builder.py
```

If your latest `advanced` runs are in `backend/final_results` and reusable baseline runs are in `backend/prev_results`, build a combined training dataset explicitly:

```bash
RESULTS_DIRS=../backend/prev_results,../backend/final_results \
docker compose run --rm ml-tools python dataset_builder.py
```

Local Python, optional:

```bash
cd ml
python -m pip install -r requirements.txt
python dataset_builder.py
```

This creates:

```text
ml/abr_dataset.npz
ml/normalization.json
ml/dataset_manifest.json
```

The dataset manifest records source result file hashes, profiles, seeds, trace hashes, feature schema, split sizes, and sample counts. The dataset builder derives feature order and scales from `ml/shared/feature_schema.json`; this same schema is deployed to the browser during training. Schema `abr_lstm_v7` uses a telemetry-rich 44-feature runtime state covering network quality, queue/jitter/loss pressure, buffer/playback health, HLS warning state, adaptation history, QoE trajectory, and system pressure so the model can learn action quality instead of imitating old runtime choices.

## ML Training And ONNX Export

Train and export the browser model:

Docker, recommended:

```bash
EPOCHS=120 docker compose run --rm ml-tools python train_models.py
```

Short smoke training:

```bash
EPOCHS=2 docker compose run --rm ml-tools python train_models.py
```

Training creates and deploys:

```text
ml/best_model.pt
ml/advanced_lstm.onnx
ml/model_metadata.json
frontend/public/models/v1/advanced_lstm.onnx
frontend/public/models/v1/model_metadata.json
frontend/public/models/v1/feature_schema.json
frontend/public/models/v1/normalization.json
```

Verify ONNX dimensions:

```bash
docker compose run --rm ml-tools python - <<'PY'
import onnxruntime as ort
import numpy as np
s = ort.InferenceSession("advanced_lstm.onnx", providers=["CPUExecutionProvider"])
print([(i.name, i.shape, i.type) for i in s.get_inputs()])
print([(o.name, o.shape, o.type) for o in s.get_outputs()])
y = s.run(None, {s.get_inputs()[0].name: np.zeros((1, 10, 44), dtype=np.float32)})
print([a.shape for a in y], y[0].sum())
PY
```

Expected input shape:

```text
[batch, 10, 44]
```

The browser runtime validates `model_metadata.json` and `feature_schema.json` before creating the ONNX session. A feature-order mismatch fails closed instead of silently running the wrong model.

After any schema change, rebuild the dataset and train a fresh ONNX model before evaluating `advanced`. The runtime intentionally rejects stale models whose schema or input shape does not match the current browser policy.

## Manual Browser Mode

Start the backend on port 4000:

```bash
cd backend
PORT=4000 node server.js
```

Open:

```text
http://localhost:4000
```

Then choose `throughput`, `buffer`, or `advanced`, and click Start Stream. Repeated starts clean up the prior HLS instance, ABR loop, watchdog, and telemetry interval before creating a new run.

## Reproducibility Checks

Run the same suite twice with the same configuration:

```bash
docker compose up --abort-on-container-exit adaptive-ml-runner
docker compose up --abort-on-container-exit adaptive-ml-runner
```

Then compare:

```bash
cd backend
npm run research:compare
```

For each generated result, verify:

- same `metadata.trace_hash` for all algorithms in a profile/seed
- same `metadata.stress`
- same `metadata.duration_sec`
- same trace profile, seed, and round
- no fatal browser errors in `backend/experiments/artifacts/*.browser-log.json`
- no repeated `request_failures`
- stable `summary.samples`
- matching `metadata.trace_hash`
- matching browser model metadata when evaluating `advanced`

## QoE Improvement Evaluation

The comparison script reports per-profile mean QoE and ML improvement:

```text
(advanced - max(throughput, buffer)) / max(throughput, buffer) * 100
```

A valid ~30% improvement must come from measured playback behavior:

- fewer stalls
- lower stall duration
- sustainable bitrate increases
- fewer unnecessary oscillations
- better recovery after capacity drops
- no telemetry suppression
- no artificial QoE inflation

If the target is not met, treat that as a research result and iterate on the ML policy/training data rather than changing the metric or hiding stalls.
