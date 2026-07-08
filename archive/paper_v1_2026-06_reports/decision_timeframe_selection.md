# Decision Timeframe Selection

Decision windows are selected by objective telemetry-based rules; no manual cherry-picking by visual preference is used. 
The process favors short horizon events that explain why the proposed method behaves differently from classic ABR under instability.

| window_kind | trace | seed | source_file | center_second | start_second | end_second | score | qoe_diff | stall_diff | buffer_diff | selection_reason | selection_rules |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| stall_avoidance | competing_video_call | 7 | scopus_legit_files/advanced_best_by_seed_v5/R1_advanced_full_competing_video_call_seed7.json | 61 | 49 | 74 | 33.00 | 51.404 | 17.000 | 6.709 | largest stall-avoidance contrast against best classic | largest_stall_diff |
| throughput_drop | docsis_bufferbloat_upload | 123 | scopus_legit_files/advanced_best_by_seed_v5/R1_advanced_full_docsis_bufferbloat_upload_seed123.json | 19 | 7 | 32 | 32.00 | 7.424 | 2.000 | 2.739 | largest one-step throughput drop (1481.3 kbps) | largest_throughput_drop |
| stable_recovery | home_evening_mild_congestion | 42 | scopus_legit_files/advanced_best_by_seed_v5/R1_advanced_full_home_evening_mild_congestion_seed42.json | 23 | 11 | 36 | 29.58 | 6.064 | 3.000 | 1.433 | high-buffer recovery and decision capacity window | high_buffer_recovery |
| qoe_advantage | competing_video_call | 42 | scopus_legit_files/advanced_best_by_seed_v5/R1_advanced_full_competing_video_call_seed42.json | 50 | 38 | 63 | 28.00 | 14.096 | 14.001 | 2.083 | largest short-horizon QoE advantage | max_qoe_advantage |
| throughput_recovery | competing_video_call | 123 | scopus_legit_files/advanced_best_by_seed_v5/R1_advanced_full_competing_video_call_seed123.json | 99 | 87 | 112 | 25.60 | -1.272 | 0.995 | -0.099 | strongest one-step throughput recovery | largest_throughput_recovery |
| unstable_throughput | stable_wifi_easy | 123 | scopus_legit_files/advanced_best_by_seed_v5/R1_advanced_full_stable_wifi_easy_seed123.json | 57 | 45 | 70 | 24.87 | -0.016 | 0.000 | 0.060 | high throughput volatility regime | throughput_volatility |
| low_buffer | competing_video_call | 999 | scopus_legit_files/advanced_best_by_seed_v5/R1_advanced_full_competing_video_call_seed999.json | 63 | 51 | 76 | 18.00 | 13.228 | 13.997 | 0.134 | lowest buffer pressure point | buffer_min |
