# Telemetry Feature Schema

AdaptiveMLStreaming uses one schema file as the source of truth:

```text
ml/shared/feature_schema.json
```

The current schema is `abr_lstm_v7` with a 10-sample window and 44 runtime
features. The same feature order is enforced by:

- `ml/dataset_builder.py`
- `ml/train_models.py`
- `frontend/public/abr/mlRuntime.js`
- `frontend/public/abr/advancedPolicy.js`
- `scripts/validate_ml_pipeline.py`

## Runtime ML Features

Runtime features are causal: they are measurable before the next bitrate
decision in the browser. They are safe to feed to ONNX inference.

Network and congestion:

- throughput, RTT, throughput/RTT deltas and accelerations
- queue delay, jitter, packet loss, cross traffic
- harmonic/median throughput, throughput/RTT coefficient of variation
- queue pressure, safe headroom, fake recovery risk, safe capacity

Playback and buffer:

- active buffer, buffer trend, active buffer gap, buffered range count
- ready state, startup completion, stall count, stall duration, stall chain
- current bitrate, pressure ratio, estimated download time

Adaptation and QoE state:

- switch count, time since last switch, time since last stall
- current QoE sample, rolling 5-sample QoE, QoE trend
- model inference latency

System state:

- CPU percent
- RAM percent

## Training-Only Targets

Training-only fields may use future outcomes and must never be passed to
browser inference:

- future throughput, buffer, RTT, pressure, drop/recovery targets
- action-value targets for each bitrate candidate
- future QoE labels
- rebuffer-risk labels
- teacher-policy labels
- oracle-lookahead labels

## Debug And Reporting Telemetry

Debug/reporting fields are saved in result JSON for analysis and reproducible
experiments, but are not necessarily model inputs:

- experiment id, algorithm, trace, seed, round
- trace hash, config hash, model hash, feature schema hash
- HLS warning/error details and classification
- fragment URL, duration, loader timing, retry/abort/error counts
- level switch source: selected algorithm, startup, emergency recovery,
  fallback, or unknown
- raw model outputs and candidate-action score breakdown

## Leakage Rules

Runtime ML features must not include trace name, scenario name, seed, absolute
wall-clock timestamp, experiment id, or future labels. The validation script
fails if forbidden memorization fields appear in the feature schema.

Changing `feature_schema.json` requires rebuilding the dataset, retraining the
model, exporting ONNX, and deploying fresh artifacts to
`frontend/public/models/v1`.
