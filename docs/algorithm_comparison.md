# Algorithm Comparison Matrix

This project separates simple baselines, practical classic algorithms, and the
proposed advanced variants so publication claims are auditable.

## Group 1: Basic Baselines

`throughput_basic` is a throughput-based baseline. It uses recent throughput,
a simple safety margin, and minimal emergency protection. It does not use
buffer optimization, RTT, jitter, queue delay, packet loss, HLS warning
features, teacher data, or ML.

`buffer_basic` is a buffer-based baseline. It maps buffer occupancy to the
bitrate ladder using reservoir/cushion-style thresholds. It does not use
throughput prediction, RTT, jitter, queue delay, packet loss, HLS warning
features, teacher data, or ML.

## Group 2: Practical Classic Algorithms

`ewma_throughput` represents practical streaming-player throughput logic. It
uses smoothed throughput estimates, safety margins, and simple hysteresis.
It remains causal and does not use ML, oracle labels, trace names, or future
trace information.

`hybrid_buffer_throughput` represents practical classic hybrid ABR. It uses
both buffer level and throughput sanity checks with conservative switching. It
does not use ML, teacher labels, oracle lookahead, scenario names, or future
trace information.

## Group 3: Proposed Advanced Variants

`advanced_basic` uses only the basic throughput/buffer feature subset with the
same browser-compatible sequence model contract.

`advanced_telemetry` adds causal telemetry features such as RTT, jitter, queue
delay, packet loss, HLS warning counts, QoE trend, and resource pressure.

`advanced_teacher` adds training-only teacher trajectories. These trajectories
are used only for offline supervision and must never be benchmark-reported as
runtime algorithms.

`advanced_action_value` uses candidate bitrate action-value supervision so the
model learns to score bitrate choices instead of only predicting one action.

`advanced_full` combines telemetry-rich features, teacher-guided trajectory
learning, action-value supervision, and safety-aware QoE/risk selection. This
is the proposed method.

## Claim Discipline

The paper may claim an improvement only when measured JSON results contain the
same traces, seeds, duration, stress settings, QoE formula, and telemetry
schema for all compared algorithms. Results must report `advanced_full`
against the best non-ML comparator, not only against the weakest baseline.

The ablation variants show whether telemetry, teacher trajectories, and
action-value learning each contribute measurable value. If a variant does not
improve results, the paper should report that honestly.
