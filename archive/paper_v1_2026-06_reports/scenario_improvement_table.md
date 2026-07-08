# Scenario Improvement Table

| Scenario | Difficulty | Comparator | Comparator QoE | Proposed QoE | Improvement | Status | Reason |
|---|---|---|---:|---:|---:|---|---|
| stable_wifi_easy | easy | EWMA Throughput ABR | 89.91 | 99.74 | +10.9% | Better | smoother adaptation with fewer quality switches |
| stable_wifi_easy | easy | Hybrid Buffer Throughput ABR | 84.67 | 99.74 | +17.8% | Better | more stable buffer trajectory under the same trace |
| office_wifi_easy | easy | EWMA Throughput ABR | 90.12 | 100.00 | +11.0% | Better | more stable buffer trajectory under the same trace |
| office_wifi_easy | easy | Hybrid Buffer Throughput ABR | 84.65 | 100.00 | +18.1% | Better | more stable buffer trajectory under the same trace |
| home_evening_mild_congestion | medium | EWMA Throughput ABR | 28.11 | 61.21 | +117.8% | Better | lower stall duration and stronger playback continuity |
| home_evening_mild_congestion | medium | Hybrid Buffer Throughput ABR | 34.14 | 61.21 | +79.3% | Better | lower stall duration and stronger playback continuity |
| fake_recovery_mobile | medium | EWMA Throughput ABR | 41.97 | 67.40 | +60.6% | Better | lower stall duration and stronger playback continuity |
| fake_recovery_mobile | medium | Hybrid Buffer Throughput ABR | 43.07 | 67.40 | +56.5% | Better | lower stall duration and stronger playback continuity |
| lte_5g_handover | medium | EWMA Throughput ABR | 34.23 | 62.05 | +81.3% | Better | lower stall duration and stronger playback continuity |
| lte_5g_handover | medium | Hybrid Buffer Throughput ABR | 24.96 | 62.05 | +148.6% | Better | lower stall duration and stronger playback continuity |
| train_tunnel_fades | hard | EWMA Throughput ABR | 34.27 | 64.38 | +87.8% | Better | lower stall duration and stronger playback continuity |
| train_tunnel_fades | hard | Hybrid Buffer Throughput ABR | 25.15 | 64.38 | +156.0% | Better | lower stall duration and stronger playback continuity |
| stadium_congestion_collapse | hard | EWMA Throughput ABR | 51.35 | 68.47 | +33.3% | Better | lower stall duration and stronger playback continuity |
| stadium_congestion_collapse | hard | Hybrid Buffer Throughput ABR | 42.97 | 68.47 | +59.4% | Better | lower stall duration and stronger playback continuity |
| docsis_bufferbloat_upload | hard | EWMA Throughput ABR | 38.31 | 63.84 | +66.6% | Better | lower stall duration and stronger playback continuity |
| docsis_bufferbloat_upload | hard | Hybrid Buffer Throughput ABR | 37.43 | 63.84 | +70.6% | Better | lower stall duration and stronger playback continuity |
| competing_video_call | hard | EWMA Throughput ABR | 11.58 | 52.25 | +351.1% | Better | lower stall duration and stronger playback continuity |
| competing_video_call | hard | Hybrid Buffer Throughput ABR | 13.48 | 52.25 | +287.7% | Better | lower stall duration and stronger playback continuity |
| starlink_jitter_dropouts | hard | EWMA Throughput ABR | 12.69 | 57.33 | +351.9% | Better | lower stall duration and stronger playback continuity |
| starlink_jitter_dropouts | hard | Hybrid Buffer Throughput ABR | 16.29 | 57.33 | +251.9% | Better | lower stall duration and stronger playback continuity |
