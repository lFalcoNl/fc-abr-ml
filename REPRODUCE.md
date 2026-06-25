# Reproducing the evaluation

This document gives the exact, isolated procedure to reproduce the results in the
paper *"Machine Learning-Based Adaptive Bitrate Control for QoE-Aware Delivery of
Streaming Services in Cloud Environments."* The evaluation runs entirely inside a
Docker image built from this repository; nothing on the host can change a result.

## What is being measured

Four adaptive-bitrate (ABR) controllers — EWMA-throughput, RobustMPC, BOLA+telemetry,
and the proposed LSTM policy (`advanced_full`) — are each driven through a real
HLS.js player over the same deterministic per-second network traces, under a
wall-clock real-time lock. Each session is scored by the **standard linear QoE** of
Yin et al. (SIGCOMM 2015) and Mao et al. / Pensieve (SIGCOMM 2017):

```
QoE = mean_n q(R_n)  -  mu * (1/N) * sum_n T_n  -  mean_n |q(R_{n+1}) - q(R_n)|
```

with `q(R) = R` in Mb/s (linear utility), `T_n` the rebuffering seconds on segment
`n`, and `mu = R_max` (the maximum ladder bitrate, Yin's principle). Results are also
reported at `mu = 4.3` (Pensieve) as a sensitivity check.

## Prerequisites

- Docker Desktop (or Docker Engine) with Compose v2, ~12 GB free disk.
- Python 3 with `numpy` for the scorer (a venv is fine).

## 1. Build the isolated image

```bash
docker compose -f docker-compose.isolated.yml build
```

The image (`Dockerfile`, `COPY . .` + `npm ci`) bakes in every input that determines
a result: the deployed ABR policy (`frontend/public/abr/`), the trained model
(`frontend/public/models/v1/advanced_lstm.onnx`), the classical baselines and QoE
code (`backend/experiments/`), and the seeded trace generator
(`backend/experiments/traces/generate_traces.py`). `docker-compose.isolated.yml`
mounts **no host source** — only an output directory — so the baked image is
authoritative.

## 2. Run the held-out evaluation

```bash
bash scripts/run_heldout_isolated.sh
```

This evaluates all four controllers on the 10-scenario suite across the four
**held-out** trace seeds `8, 29, 47, 61` (disjoint from the `42, 7, 123, 999` seeds
used to generate the training data), one container run per `(scenario, seed)`, writing
result JSON to `backend/heldout_isolated/`. Each run regenerates its trace in-container
from the seeded generator (`SKIP_TRACE_GEN=0`) and uses the baked model with no
retraining (`TRAIN_AFTER=0`). The script is resumable: rerunning skips completed pairs.

## 3. Score under linear QoE

```bash
python3 scripts/score_linear_qoe.py backend/heldout_isolated --json scopus/heldout_scores.json
```

The scorer is deterministic: the same result directory always yields the same numbers.
It prints the per-scenario linear-QoE table (at `mu = R_max` and `mu = 4.3`), the count
of scenarios won, and the suite rebuffering / stall-event reductions.

## Determinism and what "reproducible" means here

- **Inputs are bit-reproducible.** Regenerating a trace from the committed generator at
  a given seed yields a byte-identical bandwidth series (verified). The model is a fixed
  committed artifact, and the policy and baselines are committed source.
- **The eval is closed-loop and wall-clock-locked.** Because a real player, transport
  stack and browser are in the loop, the per-second buffer trajectory carries small
  timing variance, most visible as occasional stalls on the deceptive/volatile traces.
  The reported figure for each scenario is therefore the **central tendency across the
  four held-out seeds** (and any additional rounds), not a single-run constant, exactly
  as Section 5.6 of the paper states. Rebuilding the image and repeating the procedure
  reproduces the tables within that small variation.

## Optional: reproduce model training

Training is containerized via `Dockerfile.ml` (`docker compose run --rm ml-tools ...`).
The shipped model `frontend/public/models/v1/advanced_lstm.onnx` is the committed
artifact the evaluation above uses; retraining is **not** required to reproduce the
results, and the evaluation never retrains.
