# Realtime Telemetry Contract

This project records browser-side HLS telemetry for deterministic ABR research.
Runtime telemetry is sampled causally: every field used by the runtime policy is
available at or before the bitrate decision and does not include future trace
lookahead or offline teacher labels.

## Runtime Sampling

The browser telemetry loop runs once per second after playback starts. Each
sample includes:

- Deterministic timing: `sample_index`/`runnerTime` for headless runs, or
  `t`/`expTime` for realtime browser exports.
- Network state: `traceBw`, `traceLatency`, `queue_delay_ms`, `jitter_ms`,
  `packet_loss`, `cross_traffic`, measured `throughput`, and `rtt_latency`.
- Playback state: delivered bitrate, target bitrate, buffer, raw buffer,
  active buffer range, video time, ready state, pause state, stall counters, and
  playback progress rate.
- ABR control state: last algorithm level, last algorithm bitrate, target
  bitrate, delivered bitrate, target-delivered gap, level-switch source, and
  HLS manual-control attribution.
- ML/runtime diagnostics: inference latency and `mlDecision` debug output.

`hls_warning_count` is retained as debug telemetry only. It is not a QoE reward,
not a pass/fail metric, and not a final comparison chart unless explicitly used
for debugging.

## Target vs Delivered Bitrate

The algorithm-selected bitrate and HLS-delivered bitrate are stored separately:

- `target_bitrate` / `targetBitrate`: the policy decision for the next load.
- `algorithm_target_bitrate` / `algorithmTargetBitrate`: the last explicit ABR
  controller decision.
- `delivered_bitrate` / `deliveredBitrate`: the bitrate currently being played.
- `target_delivered_gap_kbps` / `targetDeliveredGapKbps`: target minus delivered
  bitrate.

This distinction is required because HLS playback can lag behind a newly
selected target while already-buffered fragments drain.

## Early ML Decision Phases

Advanced-full does not wait for the full 10-sample recurrent window before it
controls HLS. The runtime uses three causal phases:

- `early_causal_bootstrap`: the first sample uses the current trace/player
  telemetry and the same candidate-action safety scorer used by the runtime
  policy.
- `partial_window_action_value`: after the first stored normalized state, the
  partial history is padded to the fixed `(1, 10, 44)` ONNX contract and blended
  with causal safety gates. The JSON row records `partialWindowSize`,
  `partialConfidence`, `partialModelDecision`, and the final selected bitrate.
- `full_window_ml`: after ten samples, the normal full-window ONNX action-value
  policy is used.

This preserves browser ONNX compatibility while making startup behavior
auditable. A result is not publication-ready if Advanced has no pre-10-sample
decision metadata.

## Research Validity Rules

Publication result JSONs must satisfy:

- QoE version is `qoe_0_100_v8_standard`.
- Runtime JSON contains no teacher, oracle, lookahead, future-QoE, or
  action-target labels.
- `hls_fatal_errors` is zero.
- `hls_default_abr_overrides` is zero, proving HLS.js default ABR did not own
  the decision.
- Per-sample timing is monotonic.
- Target/delivered bitrate fields are present and internally consistent.
- Network fields include queue delay, jitter, packet loss, and cross traffic.
- Advanced result files contain auditable pre-10-sample decision metadata.

Validate with:

```bash
node scripts/validate_result_files.js backend/final_results
node scripts/validate_realtime_telemetry_contract.js backend/final_results
```
