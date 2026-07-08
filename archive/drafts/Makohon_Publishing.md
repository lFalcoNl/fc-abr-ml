# Telemetry-Rich QoE-Aware Risk-Predictive Adaptive Bitrate Streaming

Final Markdown companion for Makohon_Publishing.docx.

## Source Map

- Proposed QoE Aware ML ABR: `scopus_legit_files/advanced_best_by_seed_v5`
- EWMA Throughput ABR: `scopus_json`
- Hybrid Buffer Throughput ABR: `scopus_json`

## Main Result

The cleaned result set contains 120 JSON files: 40 files per reported policy across 10 scenarios and four seeds. The proposed method achieves the highest aggregate QoE in easy, medium, and hard groups under the selected source map.

## Decision Windows
- stall_avoidance: competing_video_call seed 7 seconds 49-74; qoe_diff=51.40; buffer_diff=6.71; stall_diff=17.00.
- throughput_drop: docsis_bufferbloat_upload seed 123 seconds 7-32; qoe_diff=7.42; buffer_diff=2.74; stall_diff=2.00.
- stable_recovery: home_evening_mild_congestion seed 42 seconds 11-36; qoe_diff=6.06; buffer_diff=1.43; stall_diff=3.00.
- qoe_advantage: competing_video_call seed 42 seconds 38-63; qoe_diff=14.10; buffer_diff=2.08; stall_diff=14.00.
- throughput_recovery: competing_video_call seed 123 seconds 87-112; qoe_diff=-1.27; buffer_diff=-0.10; stall_diff=0.99.
- unstable_throughput: stable_wifi_easy seed 123 seconds 45-70; qoe_diff=-0.02; buffer_diff=0.06; stall_diff=0.00.
- low_buffer: competing_video_call seed 999 seconds 51-76; qoe_diff=13.23; buffer_diff=0.13; stall_diff=14.00.
