# Trace Design For Fair ML Advantage

The deterministic traces are designed to test whether a telemetry-rich
QoE-aware ABR policy can make better decisions than bandwidth-only,
buffer-only, EWMA-throughput, and hybrid buffer-throughput algorithms. They are
not designed as permanent outages, because that would make the lowest rendition
the only rational decision and would produce weak publication figures.

Each medium/hard trace contains two ingredients:

- a realistic failure mode for basic/classic ABR, such as fake recovery, queue
  buildup, jitter bursts, packet loss, cross traffic, or RTT growth; and
- a realistic recovery or coexistence window where a policy with richer
  telemetry should spend buffer on 1390/3937 kbps instead of remaining pinned
  to 707 kbps.

## Expected Policy Gaps

| Trace | Why Basic/Classic Can Lose | Where Advanced Should Win |
| --- | --- | --- |
| `home_evening_mild_congestion` | Throughput/EWMA can chase short high-latency recovery spikes; buffer-only can recover late. | Reject fake recovery spikes, then climb during clean recovery. |
| `fake_recovery_mobile` | Throughput and EWMA see a high spike before loss/RTT normalize. | Wait through fake recovery and climb after sustained recovery. |
| `lte_5g_handover` | Throughput can chase 5G bursts before LTE fallback; buffer-only misses short bursts. | Use queue/RTT warning before fallback and exploit confirmed recovery. |
| `train_tunnel_fades` | Throughput upgrades before fades; buffer reacts after damage. | Recognize repeated pre-fade signals and climb in post-tunnel recovery. |
| `stadium_congestion_collapse` | Bursts look usable while queue/loss remain dangerous. | Avoid queue-trap bursts and climb during late relief. |
| `docsis_bufferbloat_upload` | Downlink bandwidth looks acceptable while upload queue delay dominates completion time. | Treat queue delay/RTT as delivery risk, then climb after queue drain. |
| `competing_video_call` | Call adaptation causes throughput oscillation and upload pulses. | Avoid upload pulses and climb during stable coexistence. |
| `starlink_jitter_dropouts` | Average bandwidth hides short delivery gaps. | Use jitter/RTT/loss clusters to protect buffer, then recover during clean windows. |

## Audit Commands

Regenerate and validate deterministic traces:

```bash
python3 backend/experiments/traces/generate_traces.py --seeds 7,42,123,999
python3 backend/experiments/traces/validate_traces.py
```

Check ladder feasibility:

```bash
OUTPUT_JSON=results/trace_ladder_feasibility.json node scripts/analyze_trace_ladder_feasibility.js
```

Check expected policy-advantage structure:

```bash
OUTPUT_JSON=results/trace_policy_advantage_analysis.json node scripts/analyze_trace_policy_advantages.js
```

These scripts are not benchmark results. They are design audits proving that
the traces contain both risk and legitimate safe-bitrate opportunities.
