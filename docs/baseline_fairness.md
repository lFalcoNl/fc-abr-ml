# Baseline Fairness Notes

This project currently uses textbook-minimal baselines by default. The older
enhanced classic baselines are preserved under `frontend/public/abr/enhanced`
and can be enabled explicitly, but they are not part of the default benchmark
matrix.

## Throughput Baseline

Implementation:

```text
frontend/public/abr/throughputPolicy.js
```

Algorithm id:

```text
throughput
```

This is now the default throughput baseline. It is a textbook EWMA-throughput
baseline with a fixed safety margin and short upgrade cooldown.

Compatibility alias:

```text
throughput_basic
```

## Enhanced Throughput Baseline

Implementation:

```text
frontend/public/abr/enhanced/throughputPolicy.js
```

Algorithm id:

```text
throughput_enhanced
```

This older enhanced throughput baseline is an EWMA throughput ABR policy with:

- slow and fast EWMA throughput estimates
- safety factor before selecting a bitrate
- fast downgrade on observed throughput collapse
- stepwise upgrades
- basic buffer defense when buffer is low
- hysteresis and cooldown to avoid excessive oscillation
- simple RTT congestion discount

It is not an ML policy and does not use future trace information, but it should
be reported as enhanced if included in a paper table.

## Buffer Baseline

Implementation:

```text
frontend/public/abr/bufferPolicy.js
```

Algorithm id:

```text
buffer
```

This is now the default buffer baseline. It is a minimal reservoir/cushion BBA
policy with only a short switch cooldown.

Compatibility alias:

```text
buffer_basic
```

## Enhanced Buffer Baseline

Implementation:

```text
frontend/public/abr/enhanced/bufferPolicy.js
```

Algorithm id:

```text
buffer_enhanced
```

This older enhanced buffer baseline follows a BBA-style reservoir/cushion
design with:

- reservoir zone for defensive low-bitrate behavior
- cushion mapping from buffer occupancy to bitrate ladder
- throughput sanity cap so it does not choose clearly unsustainable bitrates
- stepwise adaptation
- hysteresis and cooldown
- simple RTT congestion discount

It is not an oracle, teacher policy, or ML policy, but it is stronger than
the default basic buffer baseline and should be labelled as practical classic.

## EWMA-Throughput Practical Classic

Implementation:

```text
frontend/public/abr/enhanced/throughputPolicy.js
```

Algorithm id:

```text
ewma_throughput
```

This is a causal practical throughput comparator. It uses smoothed throughput
estimation, a safety factor, and simple hysteresis. It does not use trace name,
seed, future trace samples, ML inference, or oracle labels. It is included as a
credible practical-classic comparator, not as a weak baseline.

## Hybrid Buffer-Throughput Practical Classic

Implementation:

```text
frontend/public/abr/enhanced/bufferPolicy.js
```

Algorithm id:

```text
hybrid_buffer_throughput
```

This is a causal practical hybrid comparator. It uses buffer occupancy and
throughput sanity checks with conservative switching. It does not use ML,
teacher labels, oracle lookahead, scenario names, or future trace samples.

## Why Not Weaken The Baselines?

Weak baselines can make ML appear better without proving a research
contribution. For publication-level claims, the advanced policy should be
compared against credible classic baselines under identical deterministic
conditions.

For publication reporting, the default benchmark should use:

- Basic baselines: `throughput_basic`, `buffer_basic`
- Practical classic comparators: `ewma_throughput`,
  `hybrid_buffer_throughput`
- Proposed method: `advanced_full`

Optional robustness tables can also include:

- Legacy aliases: `throughput`, `buffer`, `throughput_enhanced`,
  `buffer_enhanced`

Do not replace the current enhanced baselines unless the experiment explicitly
states which baseline family is being tested.

## What The Advanced Policy Adds

The advanced policy is allowed to use a stronger decision system:

- ONNX model action values
- QoE-aware candidate scoring
- rebuffer/stall risk estimates
- queue and latency risk
- fake recovery risk
- handover volatility risk
- safe bitrate climbing
- training-only teacher/oracle supervision

These additions are the research contribution. They must improve measured
runtime QoE without hidden HLS.js ABR control, future leakage, or trace-name
hardcoding.
