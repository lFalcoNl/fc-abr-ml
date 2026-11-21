# Evaluation Protocol

## Fairness Rules

Every algorithm must use the same:

- trace and seed
- CPU and RAM stress schedule
- playback duration
- startup/warmup barrier
- deterministic loader behavior
- QoE formula
- telemetry schema

HLS.js default ABR must not control benchmark decisions. The selected project
algorithm sets concrete HLS levels, and level changes are attributed as:

- `selected_algorithm`
- `startup`
- `hls_emergency_recovery`
- `fallback`
- `unknown`

Any HLS emergency recovery event is reported separately and is not counted as
algorithm intelligence.

## Recommended Splits

For publication-style claims, do not train and test on the exact same final
benchmark matrix. Use grouped splits:

- train: multiple seeds and training traces
- validation: held-out seeds or held-out trace variants
- final test: held-out benchmark traces/seeds used only once for reporting

The model must not receive scenario name, trace name, seed, experiment id, or
wall-clock timestamp as input features.

## Trace Design Sanity Checks

The benchmark separates two different research questions:

- **survival under danger**, where the correct policy may temporarily choose the
  lowest rendition to avoid rebuffering; and
- **adaptive recovery and bitrate discovery**, where the policy must climb once
  causal telemetry shows that higher bitrate is sustainable.

The hard traces are therefore not designed as permanent outages. They include
realistic risk events such as tunnel fades, queue buildup, upload saturation,
video-call contention, satellite jitter, and misleading recovery bursts, but
they also include recovery or coexistence windows where 1390/3937 kbps should
be feasible. This prevents a low-bitrate-only policy from being the only
reasonable behavior and makes bitrate-utilization charts scientifically more
interpretable.

Use the trace ladder feasibility checker before publishing a new benchmark
matrix:

```bash
python3 backend/experiments/traces/generate_traces.py --seeds 7,42,123,999
python3 backend/experiments/traces/validate_traces.py
OUTPUT_JSON=results/trace_ladder_feasibility.json node scripts/analyze_trace_ladder_feasibility.js
```

The checker reports the share of samples below/above the ladder thresholds,
plus maximum RTT, queue delay, jitter, and packet loss. It is not a performance
metric; it is an audit that the traces contain both stress and legitimate
bitrate-climbing opportunity.

## Metrics

Report per trace and per algorithm:

- mean/session QoE
- average bitrate
- average buffer
- stalls and stall duration
- rebuffer ratio
- switch count
- inference latency
- HLS warning/fatal counts
- HLS warning class counts
- quality-decision source counts
- improvement vs throughput, buffer, and best baseline

The default Scopus-style comparison matrix contains neutral algorithm groups:

- `throughput_basic`: throughput-based baseline using only throughput and a
  simple safety margin.
- `buffer_basic`: buffer-based baseline using only buffer occupancy thresholds.
- `ewma_throughput`: practical EWMA-throughput ABR with smoothing and
  conservative hysteresis.
- `hybrid_buffer_throughput`: practical classic ABR using both buffer level
  and throughput sanity checks.
- `advanced_basic`: ablation with basic ML features only.
- `advanced_telemetry`: ablation adding telemetry-rich runtime features.
- `advanced_teacher`: ablation adding teacher-guided training.
- `advanced_action_value`: ablation adding candidate action-value scoring.
- `advanced_full`: proposed method combining telemetry, teacher data,
  action-value learning, and safety-aware QoE/risk action selection.

Published ML-improvement claims should use `advanced_full` versus the best
non-ML comparator among the two basic baselines and the two practical classic
algorithms, not only against the weakest baseline.

Also report:

- number of traces where `advanced_full` is best
- number of traces where `advanced_full` is within tolerance of best baseline
- number of traces where `advanced_full` is worse
- number of traces where `advanced_full` improves at least 30% over best
  baseline

Large improvement claims require measured result JSON evidence.
