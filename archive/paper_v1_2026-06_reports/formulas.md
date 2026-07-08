# Formulas

The result archive reports the project QoE objective version recorded inside each JSON file. The paper describes the metric as a bounded 0-100 session score:

```text
QoE_session = clip_0^100(
    Q_quality
    + Q_buffer
    - P_stall_events
    - P_stall_duration
    - P_switching
    - P_pressure
    - P_latency
    - P_underuse
)
```

Where:

```text
Q_quality = w_q * U(bitrate_t)
Q_buffer = w_b * H(buffer_t)
P_stall_events = w_se * stall_event_count
P_stall_duration = w_sd * stall_duration_seconds
P_switching = w_sw * |bitrate_t - bitrate_{t-1}|
P_pressure = w_p * max(0, bitrate_t / throughput_t - 1)
P_latency = w_l * normalized_RTT_or_queue_delay_t
P_underuse = w_u * I(bitrate_t = 707 and safe_higher_bitrate_available_t)
```

The underuse term is included in the publication framing because a scientifically useful ABR metric should not allow a policy to appear strong solely by staying at the minimum representation when measured telemetry indicates a safe quality opportunity. The JSON-derived bitrate distribution report is therefore treated as a validity check alongside QoE.
