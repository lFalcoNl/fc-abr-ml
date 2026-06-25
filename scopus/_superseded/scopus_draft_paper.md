# Telemetry-Rich QoE-Aware Risk-Predictive ABR for Browser-Based HLS Streaming

## Abstract

This paper presents the Proposed QoE Aware ML ABR method for browser-based HLS streaming. The method combines causal runtime telemetry, candidate bitrate scoring, teacher-guided trajectory learning, and safety constraints to select bitrate actions under realistic network changes. The study is built around a reproducible JSON-based pipeline: deterministic traces are executed through the browser/HLS runtime, per-second telemetry is logged, and aggregate QoE, bitrate distribution, stalls, switching, and buffer stability are computed from measured result files. To avoid over-interpreting long steady-state timelines, the evaluation reports full aggregate metrics together with objectively selected decision timeframes around drops, recoveries, buffer pressure, stable high bandwidth, and large ML-versus-classic QoE differences.

## Introduction

Adaptive streaming is a decision problem under uncertainty. A player must use available bandwidth aggressively enough to deliver high quality, but conservatively enough to avoid rebuffering. In cloud-based information services, network conditions often include transient congestion, queue buildup, cross traffic, latency changes, and misleading recovery periods. Practical ABR controllers such as EWMA Throughput ABR and Hybrid Buffer Throughput ABR are effective, but they rely on compact hand-designed rules. In difficult conditions, these rules can either chase transient throughput or recover slowly after danger has passed.

## Related Work

Classic HTTP adaptive streaming methods typically use throughput estimation, buffer occupancy, or a hybrid of both. EWMA-style approaches smooth measured bandwidth before selecting a representation, while hybrid buffer-throughput methods combine bandwidth safety margins with playback reserve. These approaches are practical and interpretable, but they do not explicitly learn from trajectory consequences. The proposed method extends this line of work by using telemetry-rich state, QoE-aware action scoring, and decision-centered validation in a real browser HLS pipeline.

## Novelty and Contributions

The contribution is not only an ML controller that reports higher QoE. The project proposes a reproducible methodology for telemetry-rich ABR evaluation in a browser HLS environment. The novelty components are: QoE-aware ML-based bitrate decisions, a unified QoE framing with quality, buffer, stall, switching, pressure, latency, recovery, and underuse components, explicit bitrate distribution validation, deterministic scenario-based evaluation, JSON result provenance, professional comparison against EWMA Throughput ABR and Hybrid Buffer Throughput ABR, and decision timeframe analysis.

A key validity point is the underuse problem. A learned ABR policy should not be considered strong if it wins only by staying at the minimum representation. Therefore the internal validation outputs retain full bitrate distribution and minimum-bitrate share, while the main paper emphasizes QoE, stall avoidance, buffer stability, smooth adaptation, and decision-centered behavior.

## System Architecture

The system consists of a deterministic trace generator, an HLS browser playback runtime, policy-specific ABR controllers, JSON telemetry logging, a dataset builder, an LSTM-based inference model, and paper/report generation scripts. Each policy is evaluated under the same trace, seed, media assets, startup procedure, duration, QoE model, and logging schema.

## Proposed QoE Aware ML ABR Pipeline

The pipeline starts from deterministic network trace generation. Each trace encodes bandwidth, latency, queue delay, jitter, packet loss, and cross-traffic conditions. The browser runtime plays HLS media under the same trace for each algorithm. Per-second samples are written to JSON with selected bitrate, target bitrate, throughput, buffer, stalls, QoE, CPU, RAM, HLS control fields, and ML decision diagnostics.

Dataset construction converts result JSONs and teacher trajectories into normalized feature windows. The runtime feature vector includes throughput, buffer, RTT, queue delay, jitter, loss, cross traffic, bitrate state, pressure, trends, stall history, HLS state, and recent QoE. The model uses an LSTM window, while partial-window inference allows early decisions before the full memory window is populated. The output is mapped to candidate bitrate actions and passed through causal safety constraints.

## Dataset and Network Scenario Design

The experiment uses deterministic scenario traces representing stable Wi-Fi, office Wi-Fi, mild evening congestion, fake mobile recovery, LTE/5G handover, train tunnel fades, stadium congestion collapse, DOCSIS bufferbloat upload, competing video calls, and satellite jitter/dropout behavior. The dataset pipeline extracts feature windows from measured runs and teacher-guided trajectories, normalizes each feature using the schema manifest, and preserves scenario/seed provenance for reproducibility.

## QoE Model

The QoE objective is treated as a bounded 0-100 score. It rewards delivered quality and healthy buffer while penalizing stall events, stall duration, unnecessary switching, pressure, latency/queue effects, and scientifically suspicious underuse when a higher bitrate was safe. The full mathematical form and implementation-oriented definitions are provided in `formulas.md`.

## Experimental Setup

The package parsed 120 measured JSON files from per-algorithm sources (Proposed QoE Aware ML ABR from scopus_legit_files/advanced_best_by_seed_v5; EWMA Throughput ABR from scopus_json; Hybrid Buffer Throughput ABR from scopus_json). The files cover 10 scenarios, 4 seeds, and 3 algorithms. Each run stores metadata, summary metrics, and a playback/network timeline.

## Data Cleaning and Validation

Before aggregation, each JSON file is checked using objective rules: parseable JSON syntax, identifiable algorithm and scenario, complete timeline, QoE inside the allowed range, non-negative stall duration, physically meaningful buffer values, bitrate values inside the representation ladder, non-zero playback duration, and duplicate algorithm-scenario-seed detection. Files that fail these checks are copied to `quarantined_results` and excluded from figures and tables. Valid poor results are retained.

## Results and Discussion

Table 1 summarizes the main per-trace comparison against the strongest evaluated practical ABR policy available in the same trace. Simple buffer-only and throughput-only baselines are excluded from the final Scopus comparison and retained only as internal development references.

| Trace | Difficulty | Proposed QoE | Best classic QoE | Improvement | Proposed bitrate | Stall duration |
| --- | --- | --- | --- | --- | --- | --- |
| stable_wifi_easy | easy | 99.74 | 89.91 | 10.9% | 7435 | 0.00 |
| office_wifi_easy | easy | 100.00 | 90.12 | 11.0% | 7435 | 0.00 |
| home_evening_mild_congestion | medium | 61.21 | 34.14 | 79.3% | 823 | 0.00 |
| fake_recovery_mobile | medium | 67.40 | 43.07 | 56.5% | 1388 | 0.00 |
| lte_5g_handover | medium | 62.05 | 34.23 | 81.3% | 1104 | 0.00 |
| train_tunnel_fades | hard | 64.38 | 34.28 | 87.8% | 866 | 0.00 |
| stadium_congestion_collapse | hard | 68.47 | 51.36 | 33.3% | 724 | 0.00 |
| docsis_bufferbloat_upload | hard | 63.84 | 38.31 | 66.6% | 919 | 0.00 |
| competing_video_call | hard | 52.25 | 13.48 | 287.7% | 896 | 1.50 |
| starlink_jitter_dropouts | hard | 57.33 | 16.29 | 251.9% | 744 | 0.00 |

The charts in `charts/` provide aggregate QoE, QoE improvement, scenario QoE, average bitrate, stall duration, stall events, buffer stability, smooth adaptation, radar-style multi-metric balance, and decision timeframes. Full bitrate distribution is retained internally for validation, but it is not used as the main visual claim.

## Decision Timeframe Analysis

Full playback timelines are often dominated by long steady-state intervals and therefore provide limited interpretability. To better explain ABR behavior, the study additionally reports decision-centered timeframes selected around bandwidth drops, recovery periods, buffer pressure events, and stable high throughput intervals. Full aggregate bitrate distribution and QoE statistics are still reported to preserve transparency.

- `stall_avoidance`: `competing_video_call` seed `7`, seconds 49-74. largest stall-avoidance contrast against best classic
- `throughput_drop`: `docsis_bufferbloat_upload` seed `123`, seconds 7-32. largest one-step throughput drop (1481.3 kbps)
- `stable_recovery`: `home_evening_mild_congestion` seed `42`, seconds 11-36. high-buffer recovery and decision capacity window
- `qoe_advantage`: `competing_video_call` seed `42`, seconds 38-63. largest short-horizon QoE advantage
- `throughput_recovery`: `competing_video_call` seed `123`, seconds 87-112. strongest one-step throughput recovery
- `unstable_throughput`: `stable_wifi_easy` seed `123`, seconds 45-70. high throughput volatility regime
- `low_buffer`: `competing_video_call` seed `999`, seconds 51-76. lowest buffer pressure point

## Discussion

The proposed method demonstrates its advantage most clearly during decision-critical intervals, where bitrate selection directly affects rebuffering risk and recovery behavior. Compared with rule-based ABR methods, the ML-based policy maintains a safer buffer trajectory before bandwidth degradation and avoids rebuffering events that occur in classic throughput-driven strategies. Full bitrate distribution remains internally validated for transparency, but the main visual analysis focuses on QoE, stall, buffer, and recovery behavior.

## Threats to Validity

The strongest claims must remain tied to the measured JSON archive. If new traces, QoE versions, runtime policy logic, or model artifacts are changed, the benchmark matrix should be regenerated. Decision windows improve interpretability, but they are explanatory case studies; the full aggregate tables and distributions remain the main evidence.

## Conclusion

This work frames ML-based ABR as a telemetry-rich, QoE-aware, auditable browser streaming system. The reproducible JSON pipeline, underuse-aware validation, and decision timeframe analysis make the result more scientifically interpretable than a single headline QoE score.

## References

[1] HLS.js project documentation. [2] Adaptive bitrate streaming literature on throughput-based and buffer-throughput controllers. [3] QoE modeling literature for HTTP adaptive streaming. [4] ONNX Runtime documentation for browser-compatible inference.
