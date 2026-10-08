# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d15/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| b_rb8 | 4 | 0 | 1 | no |
| c_rb8 | 4 | 0 | 1 | no |
| c_ff15 | 4 | 0 | 1 | no |
| c_ff2 | 4 | 0 | 1 | no |
| c_sf25 | 4 | 0 | 2 | no |
| c_s1 | 4 | 0 | 1 | no |
| c_rb0 | 4 | 0 | 1 | no |
| cx_rb8 | 4 | 0 | 1 | no |
| c_ff15_s1 | 4 | 0 | 1 | no |

### all / E
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.762 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* A1 scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.321, p_adj 6.5e-12)
* B rebuffer_s worse vs robustmpc (-1.962, p_adj 2.1e-31)
* B stall_events worse vs robustmpc (-0.399, p_adj 4.3e-30)
* B any_stall worse vs robustmpc (-0.180, p_adj 1.4e-23), pensieve_v12 (-0.126, p_adj 1.2e-13), pensieve_ctrl13 (-0.077, p_adj 1.3e-06)
* B longest_stall_s worse vs robustmpc (-0.593, p_adj 0.00083)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.020, p_adj 0.0072)
* C (trade-off) switches worse vs dashjs_throughput (-3.587, p_adj 5.9e-90), hlsjs (-8.203, p_adj 3.7e-130), festive (-7.027, p_adj 7.8e-138), robustmpc (-3.279, p_adj 6.5e-67), pensieve_v12 (-1.922, p_adj 9e-30), pensieve_ctrl13 (-1.663, p_adj 8.8e-27)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.242, p_adj 5.6e-101), hlsjs (-0.477, p_adj 9e-131), festive (-0.565, p_adj 5.4e-144), robustmpc (-0.253, p_adj 3e-92), pensieve_v12 (-0.235, p_adj 5.5e-83), pensieve_ctrl13 (-0.220, p_adj 1.3e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.224, p_adj 4.6e-76), hlsjs (-3.673, p_adj 1.7e-120), festive (-3.585, p_adj 1.7e-120), robustmpc (-2.623, p_adj 1.4e-95), pensieve_v12 (-0.510, p_adj 3.9e-08), pensieve_ctrl13 (-0.258, p_adj 4.2e-05)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-1.795, p_adj 9.2e-29), dashjs_dynamic (-0.279, p_adj 7.4e-05), festive (-1.691, p_adj 7.1e-19)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.333, p_adj 2.1e-23), festive (-0.259, p_adj 1.3e-13)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.056, p_adj 0.00014), bola (-0.188, p_adj 5.6e-27), dashjs_dynamic (-0.148, p_adj 1.4e-18), hlsjs (-0.083, p_adj 2.3e-06), festive (-0.242, p_adj 3.3e-36)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-1.219, p_adj 5.2e-27), festive (-1.387, p_adj 2.7e-20)


### all / b_rb8
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.502 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.329 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.165 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.416, p_adj 0.0019)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.157, p_adj 1.1e-10), bba0 (-0.617, p_adj 1.2e-45)
* C (trade-off) switches worse vs dashjs_throughput (-3.841, p_adj 2.2e-107), dashjs_dynamic (-0.418, p_adj 0.0087), hlsjs (-8.456, p_adj 1.3e-133), festive (-7.281, p_adj 1.3e-139), robustmpc (-3.532, p_adj 5.4e-80), pensieve_v12 (-2.175, p_adj 1.3e-41), pensieve_ctrl13 (-1.917, p_adj 4.7e-33)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.212, p_adj 2.3e-106), hlsjs (-0.448, p_adj 1.8e-132), festive (-0.536, p_adj 7.4e-144), robustmpc (-0.223, p_adj 3.9e-99), pensieve_v12 (-0.205, p_adj 8.3e-81), pensieve_ctrl13 (-0.191, p_adj 1.2e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.402, p_adj 1.9e-84), hlsjs (-3.851, p_adj 1.2e-123), festive (-3.762, p_adj 1.2e-123), robustmpc (-2.801, p_adj 2e-99), pensieve_v12 (-0.687, p_adj 1.6e-13), pensieve_ctrl13 (-0.436, p_adj 4.7e-08)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.249, p_adj 0.014)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.034, p_adj 0.0074), festive (-0.089, p_adj 8.2e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.428, p_adj 8.1e-06), festive (-0.597, p_adj 0.00011)


### all / c_rb8
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.504 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.227 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.462, p_adj 0.0033)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.145, p_adj 2.8e-10), bba0 (-0.605, p_adj 2.2e-43)
* C (trade-off) switches worse vs dashjs_throughput (-3.803, p_adj 9.4e-107), dashjs_dynamic (-0.380, p_adj 0.014), hlsjs (-8.419, p_adj 2.3e-133), festive (-7.243, p_adj 4.1e-139), robustmpc (-3.495, p_adj 1.4e-78), pensieve_v12 (-2.138, p_adj 3.8e-40), pensieve_ctrl13 (-1.879, p_adj 1.2e-31)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.210, p_adj 1.7e-105), hlsjs (-0.445, p_adj 6.8e-132), festive (-0.534, p_adj 1.1e-143), robustmpc (-0.221, p_adj 5.5e-98), pensieve_v12 (-0.203, p_adj 2e-79), pensieve_ctrl13 (-0.188, p_adj 5.6e-64)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.387, p_adj 1.3e-83), hlsjs (-3.836, p_adj 2.6e-123), festive (-3.747, p_adj 2.6e-123), robustmpc (-2.786, p_adj 1.1e-98), pensieve_v12 (-0.672, p_adj 9e-13), pensieve_ctrl13 (-0.421, p_adj 1.8e-07)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.295, p_adj 0.015)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.033, p_adj 0.0094), festive (-0.088, p_adj 1.4e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.453, p_adj 1.3e-05), festive (-0.622, p_adj 0.00011)


### all / c_ff15
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.504 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.138 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.321 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.363, p_adj 0.01)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.170, p_adj 1.3e-12), bba0 (-0.630, p_adj 7.5e-48)
* C (trade-off) switches worse vs dashjs_throughput (-3.868, p_adj 1.1e-108), dashjs_dynamic (-0.445, p_adj 0.0062), hlsjs (-8.484, p_adj 2.1e-134), festive (-7.308, p_adj 2.3e-139), robustmpc (-3.560, p_adj 3e-81), pensieve_v12 (-2.203, p_adj 3e-42), pensieve_ctrl13 (-1.944, p_adj 1.8e-33)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.214, p_adj 7.5e-107), hlsjs (-0.450, p_adj 3.1e-133), festive (-0.538, p_adj 1.1e-143), robustmpc (-0.226, p_adj 3.8e-101), pensieve_v12 (-0.207, p_adj 1.7e-81), pensieve_ctrl13 (-0.193, p_adj 1.4e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.405, p_adj 2.4e-84), hlsjs (-3.854, p_adj 2.8e-124), festive (-3.766, p_adj 2.8e-124), robustmpc (-2.804, p_adj 1.1e-99), pensieve_v12 (-0.691, p_adj 2.2e-13), pensieve_ctrl13 (-0.439, p_adj 6.2e-08)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.025, p_adj 0.047), festive (-0.080, p_adj 1.6e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.388, p_adj 8.5e-05), festive (-0.557, p_adj 0.00056)


### all / c_ff2
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.082
* A1 scenario norway_3g:train: -1.504 vs best competitor -1.244
* A1 scenario belgium_4g:train: 6.715 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.389 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.295, p_adj 0.034)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.194, p_adj 7.9e-16), bba0 (-0.654, p_adj 5.4e-52)
* C (trade-off) switches worse vs dashjs_throughput (-3.942, p_adj 2.7e-111), dashjs_dynamic (-0.519, p_adj 0.0021), hlsjs (-8.557, p_adj 2.6e-135), festive (-7.382, p_adj 7.5e-140), robustmpc (-3.634, p_adj 2.2e-85), pensieve_v12 (-2.276, p_adj 1.2e-44), pensieve_ctrl13 (-2.018, p_adj 2.2e-35)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.221, p_adj 5.5e-111), hlsjs (-0.457, p_adj 8.5e-135), festive (-0.545, p_adj 1.1e-143), robustmpc (-0.233, p_adj 7.7e-106), pensieve_v12 (-0.214, p_adj 3.2e-84), pensieve_ctrl13 (-0.200, p_adj 2.5e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.414, p_adj 1.5e-85), hlsjs (-3.863, p_adj 3.5e-126), festive (-3.775, p_adj 4.4e-126), robustmpc (-2.813, p_adj 2e-101), pensieve_v12 (-0.700, p_adj 8.4e-14), pensieve_ctrl13 (-0.448, p_adj 2.4e-08)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.072, p_adj 1.2e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.328, p_adj 0.00088), festive (-0.496, p_adj 0.0018)


### all / c_sf25
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.488 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.209 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.503, p_adj 0.00087)
* B stall_events worse vs robustmpc (-0.046, p_adj 0.048)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.127, p_adj 1e-06), bba0 (-0.587, p_adj 2.5e-42)
* C (trade-off) switches worse vs dashjs_throughput (-3.843, p_adj 5e-106), dashjs_dynamic (-0.420, p_adj 0.01), hlsjs (-8.458, p_adj 2.2e-133), festive (-7.283, p_adj 5.4e-139), robustmpc (-3.535, p_adj 3.9e-79), pensieve_v12 (-2.177, p_adj 1e-40), pensieve_ctrl13 (-1.919, p_adj 7.7e-33)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.215, p_adj 7.9e-107), hlsjs (-0.450, p_adj 5.2e-132), festive (-0.539, p_adj 5.6e-144), robustmpc (-0.226, p_adj 1.4e-99), pensieve_v12 (-0.208, p_adj 1.4e-80), pensieve_ctrl13 (-0.194, p_adj 3.4e-66)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.406, p_adj 2.9e-84), hlsjs (-3.856, p_adj 1.1e-123), festive (-3.767, p_adj 1.1e-123), robustmpc (-2.805, p_adj 6.4e-99), pensieve_v12 (-0.692, p_adj 2e-13), pensieve_ctrl13 (-0.440, p_adj 9.3e-08)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.336, p_adj 0.0033), festive (-0.232, p_adj 0.035)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.035, p_adj 0.0062), festive (-0.090, p_adj 7.1e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.457, p_adj 8.1e-06), festive (-0.625, p_adj 9.8e-05)


### all / c_s1
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.496 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.356 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.669, p_adj 0.0011)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.121, p_adj 1.8e-08), bba0 (-0.581, p_adj 1.2e-41)
* C (trade-off) switches worse vs dashjs_throughput (-3.650, p_adj 2.2e-104), hlsjs (-8.265, p_adj 2.5e-133), festive (-7.090, p_adj 4.4e-139), robustmpc (-3.341, p_adj 2.2e-76), pensieve_v12 (-1.984, p_adj 7.8e-37), pensieve_ctrl13 (-1.726, p_adj 5.6e-29)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.202, p_adj 4.9e-105), hlsjs (-0.437, p_adj 6.8e-132), festive (-0.525, p_adj 1.1e-143), robustmpc (-0.213, p_adj 4.3e-97), pensieve_v12 (-0.195, p_adj 6.7e-78), pensieve_ctrl13 (-0.180, p_adj 4.6e-63)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.257, p_adj 2.7e-81), hlsjs (-3.706, p_adj 2.5e-123), festive (-3.618, p_adj 2.5e-123), robustmpc (-2.656, p_adj 1.8e-97), pensieve_v12 (-0.543, p_adj 1e-09), pensieve_ctrl13 (-0.291, p_adj 1.8e-05)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.502, p_adj 0.01)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.033, p_adj 0.0094), festive (-0.088, p_adj 1.4e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.548, p_adj 6.7e-06), festive (-0.717, p_adj 7.9e-05)


### all / c_rb0
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.504 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.469 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.131 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.475, p_adj 0.0019)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.129, p_adj 2.9e-09), bba0 (-0.589, p_adj 7.5e-42)
* C (trade-off) switches worse vs dashjs_throughput (-3.768, p_adj 5.8e-106), dashjs_dynamic (-0.345, p_adj 0.022), hlsjs (-8.383, p_adj 2.6e-133), festive (-7.208, p_adj 4.3e-139), robustmpc (-3.460, p_adj 7.2e-78), pensieve_v12 (-2.102, p_adj 1.7e-39), pensieve_ctrl13 (-1.844, p_adj 3.5e-31)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.206, p_adj 1.4e-105), hlsjs (-0.442, p_adj 6.8e-132), festive (-0.530, p_adj 1.1e-143), robustmpc (-0.217, p_adj 1e-95), pensieve_v12 (-0.199, p_adj 1e-78), pensieve_ctrl13 (-0.185, p_adj 2.5e-63)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.372, p_adj 1.4e-83), hlsjs (-3.821, p_adj 5.6e-123), festive (-3.733, p_adj 5.6e-123), robustmpc (-2.771, p_adj 1.6e-98), pensieve_v12 (-0.658, p_adj 1.2e-12), pensieve_ctrl13 (-0.406, p_adj 2.5e-07)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.308, p_adj 0.011)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.033, p_adj 0.0094), festive (-0.088, p_adj 1.4e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.463, p_adj 6.6e-06), festive (-0.632, p_adj 6.3e-05)


### all / cx_rb8
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.496 vs best competitor -1.244
* A1 scenario belgium_4g:train: 6.887 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.471 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.512, p_adj 0.0058)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.164, p_adj 7.9e-12), bba0 (-0.624, p_adj 6.3e-49)
* C (trade-off) switches worse vs dashjs_throughput (-3.745, p_adj 2.2e-107), dashjs_dynamic (-0.322, p_adj 0.029), hlsjs (-8.361, p_adj 1.8e-134), festive (-7.185, p_adj 6.5e-140), robustmpc (-3.437, p_adj 1.7e-80), pensieve_v12 (-2.080, p_adj 3.9e-40), pensieve_ctrl13 (-1.821, p_adj 1.1e-31)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.207, p_adj 3.8e-106), hlsjs (-0.442, p_adj 3.1e-133), festive (-0.531, p_adj 1.1e-143), robustmpc (-0.218, p_adj 2.2e-100), pensieve_v12 (-0.200, p_adj 1.4e-80), pensieve_ctrl13 (-0.185, p_adj 3.9e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.268, p_adj 9.3e-82), hlsjs (-3.718, p_adj 3.8e-124), festive (-3.629, p_adj 3.8e-124), robustmpc (-2.668, p_adj 1.8e-98), pensieve_v12 (-0.554, p_adj 3e-10), pensieve_ctrl13 (-0.303, p_adj 6.9e-06)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.076, p_adj 5.1e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.432, p_adj 0.00037), festive (-0.601, p_adj 0.00091)


### all / c_ff15_s1
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.496 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.138 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.471 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.556, p_adj 0.0036)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.146, p_adj 1.3e-10), bba0 (-0.607, p_adj 9.2e-46)
* C (trade-off) switches worse vs dashjs_throughput (-3.718, p_adj 2e-106), dashjs_dynamic (-0.295, p_adj 0.041), hlsjs (-8.333, p_adj 2.2e-134), festive (-7.158, p_adj 2.4e-139), robustmpc (-3.410, p_adj 2.3e-79), pensieve_v12 (-2.052, p_adj 4.3e-39), pensieve_ctrl13 (-1.794, p_adj 6.3e-31)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.207, p_adj 2.3e-106), hlsjs (-0.442, p_adj 3.1e-133), festive (-0.530, p_adj 1.1e-143), robustmpc (-0.218, p_adj 2.4e-100), pensieve_v12 (-0.200, p_adj 5.1e-80), pensieve_ctrl13 (-0.185, p_adj 1.1e-64)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.282, p_adj 2.7e-82), hlsjs (-3.732, p_adj 2.6e-124), festive (-3.643, p_adj 2.6e-124), robustmpc (-2.681, p_adj 9.7e-99), pensieve_v12 (-0.568, p_adj 1.6e-10), pensieve_ctrl13 (-0.316, p_adj 4.6e-06)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.389, p_adj 0.036)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.025, p_adj 0.047), festive (-0.080, p_adj 1.6e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.485, p_adj 4.3e-05), festive (-0.654, p_adj 0.00037)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| b_rb8 | 1 | 1 | 5 | no |
| c_rb8 | 1 | 1 | 5 | no |
| c_ff15 | 2 | 0 | 5 | no |
| c_ff2 | 3 | 0 | 4 | no |
| c_sf25 | 1 | 0 | 6 | no |
| c_s1 | 1 | 0 | 6 | no |
| c_rb0 | 1 | 0 | 5 | no |
| cx_rb8 | 2 | 0 | 4 | no |
| c_ff15_s1 | 1 | 0 | 5 | no |

### irish4g / E
* A1 mean hard vs bola: tie (+0.261, p 0.19)
* A1 scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* A1 scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.984, p_adj 0.0071), robustmpc (-0.598, p_adj 3.4e-07)
* A2 qoe_sw4 worse vs robustmpc (-0.090, p_adj 0.017)
* B rebuffer_s worse vs robustmpc (-2.751, p_adj 4.3e-36), bola (-2.671, p_adj 3.5e-34)
* B stall_events worse vs robustmpc (-0.554, p_adj 2.5e-33), bola (-0.497, p_adj 1.7e-30)
* B any_stall worse vs robustmpc (-0.256, p_adj 1.2e-28), bola (-0.269, p_adj 2.9e-31)
* B longest_stall_s worse vs bola (-1.816, p_adj 1.4e-29)
* C (trade-off) switches worse vs dashjs_throughput (-3.525, p_adj 4.3e-61), hlsjs (-8.763, p_adj 3.7e-90), festive (-7.636, p_adj 2.5e-95), robustmpc (-3.378, p_adj 5.2e-47), pensieve_v12 (-2.275, p_adj 2.1e-27), pensieve_ctrl13 (-2.669, p_adj 2e-42)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.296, p_adj 1.7e-72), hlsjs (-0.589, p_adj 3.5e-91), festive (-0.687, p_adj 3.3e-97), robustmpc (-0.311, p_adj 5e-70), pensieve_v12 (-0.314, p_adj 3e-71), pensieve_ctrl13 (-0.328, p_adj 2.9e-73)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.136, p_adj 6.4e-50), hlsjs (-3.720, p_adj 2.1e-83), festive (-3.649, p_adj 2.1e-83), robustmpc (-2.653, p_adj 1.4e-66), pensieve_v12 (-0.773, p_adj 1.5e-11), pensieve_ctrl13 (-0.858, p_adj 4.7e-15)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.759, p_adj 2.9e-08), festive (-2.574, p_adj 9.1e-26)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.085, p_adj 0.011), festive (-0.447, p_adj 2.2e-20)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.088, p_adj 2.4e-06), dashjs_dynamic (-0.214, p_adj 4.8e-22), hlsjs (-0.147, p_adj 6.5e-12), festive (-0.344, p_adj 1.3e-41), pensieve_v12 (-0.147, p_adj 6.5e-11), pensieve_ctrl13 (-0.090, p_adj 2.7e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.971, p_adj 1.2e-24)


### irish4g / b_rb8
* A1 scenario ireland_4g:train_B: 0.165 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.021, p_adj 0.024)
* B rebuffer_s worse vs robustmpc (-0.522, p_adj 0.00019), bola (-0.442, p_adj 0.00019)
* B any_stall worse vs robustmpc (-0.044, p_adj 0.012), bola (-0.058, p_adj 0.00049)
* B longest_stall_s worse vs bola (-0.621, p_adj 5.7e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.203, p_adj 5.4e-13), bba0 (-0.724, p_adj 2.3e-33)
* C (trade-off) switches worse vs dashjs_throughput (-3.763, p_adj 2.5e-74), hlsjs (-9.000, p_adj 8e-92), festive (-7.873, p_adj 3.6e-95), robustmpc (-3.615, p_adj 4.9e-56), pensieve_v12 (-2.512, p_adj 6.3e-36), pensieve_ctrl13 (-2.907, p_adj 4.2e-47)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.249, p_adj 2.6e-74), hlsjs (-0.542, p_adj 2.3e-92), festive (-0.640, p_adj 7e-97), robustmpc (-0.264, p_adj 6.3e-74), pensieve_v12 (-0.268, p_adj 1.9e-68), pensieve_ctrl13 (-0.282, p_adj 5.4e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.310, p_adj 7.5e-56), hlsjs (-3.895, p_adj 9.5e-86), festive (-3.824, p_adj 9.5e-86), robustmpc (-2.827, p_adj 2.3e-69), pensieve_v12 (-0.947, p_adj 2.9e-16), pensieve_ctrl13 (-1.032, p_adj 1.3e-17)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.345, p_adj 0.0014)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.132, p_adj 8.7e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.777, p_adj 2e-06)


### irish4g / c_rb8
* A1 scenario ireland_4g:train_B: -0.227 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.020, p_adj 0.03)
* B rebuffer_s worse vs robustmpc (-0.590, p_adj 0.00041), bola (-0.510, p_adj 0.00041)
* B any_stall worse vs robustmpc (-0.042, p_adj 0.015), bola (-0.056, p_adj 0.00069)
* B longest_stall_s worse vs bola (-0.662, p_adj 7.1e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.188, p_adj 3.8e-12), bba0 (-0.710, p_adj 1.4e-31)
* C (trade-off) switches worse vs dashjs_throughput (-3.737, p_adj 8.2e-74), hlsjs (-8.975, p_adj 1e-91), festive (-7.847, p_adj 3.8e-95), robustmpc (-3.590, p_adj 3.4e-55), pensieve_v12 (-2.486, p_adj 3.4e-35), pensieve_ctrl13 (-2.881, p_adj 4e-46)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.247, p_adj 1.3e-73), hlsjs (-0.540, p_adj 5.3e-92), festive (-0.638, p_adj 6.9e-97), robustmpc (-0.262, p_adj 4e-73), pensieve_v12 (-0.266, p_adj 1.5e-67), pensieve_ctrl13 (-0.280, p_adj 3.6e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.305, p_adj 1.3e-55), hlsjs (-3.890, p_adj 1.4e-85), festive (-3.819, p_adj 1.4e-85), robustmpc (-2.822, p_adj 5.9e-69), pensieve_v12 (-0.942, p_adj 7.7e-16), pensieve_ctrl13 (-1.027, p_adj 5e-17)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.413, p_adj 0.0017)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.131, p_adj 1.5e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.818, p_adj 2.2e-06)


### irish4g / c_ff15
* A1 per-session easy vs bba0: won 19/26, median +0.362, p 0.055
* A1 scenario ireland_4g:train_B: 0.321 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.455, p_adj 0.0012), bola (-0.375, p_adj 0.0012)
* B any_stall worse vs robustmpc (-0.034, p_adj 0.05), bola (-0.047, p_adj 0.004)
* B longest_stall_s worse vs bola (-0.575, p_adj 4.2e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.218, p_adj 2.1e-14), bba0 (-0.739, p_adj 1.4e-34)
* C (trade-off) switches worse vs dashjs_throughput (-3.798, p_adj 4.3e-75), hlsjs (-9.036, p_adj 2.4e-92), festive (-7.908, p_adj 3.5e-95), robustmpc (-3.651, p_adj 3e-57), pensieve_v12 (-2.547, p_adj 9.2e-37), pensieve_ctrl13 (-2.942, p_adj 8.4e-48)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.251, p_adj 1.5e-74), hlsjs (-0.544, p_adj 1.5e-92), festive (-0.641, p_adj 7e-97), robustmpc (-0.265, p_adj 1.5e-74), pensieve_v12 (-0.269, p_adj 2.1e-69), pensieve_ctrl13 (-0.283, p_adj 1e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.317, p_adj 6.4e-56), hlsjs (-3.902, p_adj 2.1e-86), festive (-3.831, p_adj 2.1e-86), robustmpc (-2.834, p_adj 1.3e-69), pensieve_v12 (-0.954, p_adj 3.4e-16), pensieve_ctrl13 (-1.039, p_adj 1.9e-17)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.278, p_adj 0.0054)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.122, p_adj 1.2e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.731, p_adj 1.1e-05)


### irish4g / c_ff2
* A1 mean easy vs bba0: tie (+0.370, p 0.08)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.12
* A1 scenario ireland_4g:train_B: 0.389 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.401, p_adj 0.0056), bola (-0.321, p_adj 0.0056)
* B any_stall worse vs bola (-0.037, p_adj 0.023)
* B longest_stall_s worse vs bola (-0.531, p_adj 2.8e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.235, p_adj 6.3e-17), bba0 (-0.757, p_adj 9.6e-37)
* C (trade-off) switches worse vs dashjs_throughput (-3.849, p_adj 1.9e-76), hlsjs (-9.086, p_adj 8.8e-93), festive (-7.959, p_adj 3.1e-95), robustmpc (-3.702, p_adj 9.3e-60), pensieve_v12 (-2.598, p_adj 6.3e-38), pensieve_ctrl13 (-2.993, p_adj 6.5e-49)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.256, p_adj 9.7e-77), hlsjs (-0.549, p_adj 3.4e-93), festive (-0.647, p_adj 7e-97), robustmpc (-0.271, p_adj 9.7e-77), pensieve_v12 (-0.274, p_adj 2.4e-70), pensieve_ctrl13 (-0.289, p_adj 2.1e-70)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.310, p_adj 2.2e-56), hlsjs (-3.895, p_adj 1.5e-87), festive (-3.824, p_adj 1.5e-87), robustmpc (-2.827, p_adj 1e-70), pensieve_v12 (-0.947, p_adj 3.3e-16), pensieve_ctrl13 (-1.032, p_adj 1.2e-17)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.223, p_adj 0.015)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.112, p_adj 1.1e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.687, p_adj 4.8e-05)


### irish4g / c_sf25
* A1 scenario ireland_4g:train_B: -0.209 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.658, p_adj 4.6e-05), bola (-0.578, p_adj 3.1e-05)
* B stall_events worse vs robustmpc (-0.078, p_adj 0.022)
* B any_stall worse vs robustmpc (-0.047, p_adj 0.0071), bola (-0.061, p_adj 0.00025)
* B longest_stall_s worse vs bola (-0.674, p_adj 3.5e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.170, p_adj 3.3e-09), bba0 (-0.692, p_adj 8.1e-31)
* C (trade-off) switches worse vs dashjs_throughput (-3.775, p_adj 4.6e-73), hlsjs (-9.012, p_adj 1.5e-91), festive (-7.885, p_adj 5.1e-95), robustmpc (-3.627, p_adj 1.4e-55), pensieve_v12 (-2.524, p_adj 2.9e-35), pensieve_ctrl13 (-2.919, p_adj 2.5e-47)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.253, p_adj 1.1e-74), hlsjs (-0.546, p_adj 4.4e-92), festive (-0.644, p_adj 5e-97), robustmpc (-0.268, p_adj 5.7e-74), pensieve_v12 (-0.272, p_adj 3.5e-68), pensieve_ctrl13 (-0.286, p_adj 3.9e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.341, p_adj 2.2e-56), hlsjs (-3.925, p_adj 8.6e-86), festive (-3.854, p_adj 8.6e-86), robustmpc (-2.858, p_adj 2.8e-69), pensieve_v12 (-0.978, p_adj 6.9e-17), pensieve_ctrl13 (-1.063, p_adj 7.8e-18)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.481, p_adj 0.00017)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.136, p_adj 3.6e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.829, p_adj 1.3e-06)


### irish4g / c_s1
* A1 scenario ireland_4g:train_B: -0.356 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.898, p_adj 0.00012), bola (-0.818, p_adj 0.00012)
* B any_stall worse vs robustmpc (-0.042, p_adj 0.015), bola (-0.056, p_adj 0.00069)
* B longest_stall_s worse vs robustmpc (-0.053, p_adj 8e-20), bola (-0.804, p_adj 2.9e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.160, p_adj 2.8e-10), bba0 (-0.682, p_adj 3.6e-30)
* C (trade-off) switches worse vs dashjs_throughput (-3.531, p_adj 8.5e-72), hlsjs (-8.768, p_adj 1e-91), festive (-7.641, p_adj 3.8e-95), robustmpc (-3.383, p_adj 2e-53), pensieve_v12 (-2.280, p_adj 3.3e-32), pensieve_ctrl13 (-2.675, p_adj 1.6e-43)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.236, p_adj 4.2e-73), hlsjs (-0.529, p_adj 5.4e-92), festive (-0.627, p_adj 6.9e-97), robustmpc (-0.251, p_adj 2.1e-72), pensieve_v12 (-0.254, p_adj 3.5e-66), pensieve_ctrl13 (-0.268, p_adj 3.1e-67)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.132, p_adj 2.1e-53), hlsjs (-3.717, p_adj 1.7e-85), festive (-3.646, p_adj 1.7e-85), robustmpc (-2.649, p_adj 9.2e-68), pensieve_v12 (-0.769, p_adj 3.5e-12), pensieve_ctrl13 (-0.854, p_adj 9.7e-14)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.720, p_adj 0.0006)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.131, p_adj 1.5e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.960, p_adj 1.4e-06)


### irish4g / c_rb0
* A1 scenario ireland_4g:train_B: -0.131 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.594, p_adj 0.00022), bola (-0.514, p_adj 0.00022)
* B any_stall worse vs robustmpc (-0.042, p_adj 0.015), bola (-0.056, p_adj 0.00069)
* B longest_stall_s worse vs bola (-0.673, p_adj 5e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.168, p_adj 3.9e-11), bba0 (-0.689, p_adj 3.7e-30)
* C (trade-off) switches worse vs dashjs_throughput (-3.690, p_adj 5.3e-73), hlsjs (-8.927, p_adj 1e-91), festive (-7.800, p_adj 3.8e-95), robustmpc (-3.542, p_adj 1e-54), pensieve_v12 (-2.439, p_adj 1.8e-34), pensieve_ctrl13 (-2.834, p_adj 1.3e-45)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.242, p_adj 1.2e-73), hlsjs (-0.535, p_adj 5.3e-92), festive (-0.633, p_adj 6.9e-97), robustmpc (-0.257, p_adj 1.7e-71), pensieve_v12 (-0.261, p_adj 3.2e-67), pensieve_ctrl13 (-0.275, p_adj 8e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.297, p_adj 1.7e-55), hlsjs (-3.881, p_adj 3e-85), festive (-3.810, p_adj 3e-85), robustmpc (-2.814, p_adj 6.7e-69), pensieve_v12 (-0.934, p_adj 6.6e-16), pensieve_ctrl13 (-1.019, p_adj 4.1e-17)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.417, p_adj 0.0015)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.131, p_adj 1.5e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.828, p_adj 1.7e-06)


### irish4g / cx_rb8
* A1 per-session easy vs bba0: won 20/26, median +0.362, p 0.052
* A1 scenario ireland_4g:train_B: 0.471 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.718, p_adj 0.001), bola (-0.639, p_adj 0.0017)
* B any_stall worse vs bola (-0.042, p_adj 0.011)
* B longest_stall_s worse vs bola (-0.689, p_adj 7.8e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.203, p_adj 2.4e-13), bba0 (-0.724, p_adj 3e-34)
* C (trade-off) switches worse vs dashjs_throughput (-3.600, p_adj 3.7e-73), hlsjs (-8.837, p_adj 2.4e-92), festive (-7.710, p_adj 3.5e-95), robustmpc (-3.453, p_adj 1.2e-55), pensieve_v12 (-2.349, p_adj 9.8e-34), pensieve_ctrl13 (-2.744, p_adj 4.1e-45)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.239, p_adj 6.2e-74), hlsjs (-0.533, p_adj 1.5e-92), festive (-0.630, p_adj 7e-97), robustmpc (-0.254, p_adj 6.8e-74), pensieve_v12 (-0.258, p_adj 3e-68), pensieve_ctrl13 (-0.272, p_adj 4.8e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.131, p_adj 4.4e-53), hlsjs (-3.715, p_adj 5.4e-86), festive (-3.644, p_adj 5.4e-86), robustmpc (-2.647, p_adj 2.1e-68), pensieve_v12 (-0.768, p_adj 2.5e-12), pensieve_ctrl13 (-0.853, p_adj 5.7e-14)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.541, p_adj 0.0043)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.117, p_adj 4.4e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.844, p_adj 2.3e-05)


### irish4g / c_ff15_s1
* A1 scenario ireland_4g:train_B: 0.471 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.742, p_adj 0.00052), bola (-0.662, p_adj 0.00052)
* B any_stall worse vs robustmpc (-0.034, p_adj 0.05), bola (-0.047, p_adj 0.004)
* B longest_stall_s worse vs bola (-0.720, p_adj 1.6e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.190, p_adj 1.6e-12), bba0 (-0.711, p_adj 5.4e-33)
* C (trade-off) switches worse vs dashjs_throughput (-3.593, p_adj 4e-73), hlsjs (-8.831, p_adj 2.4e-92), festive (-7.703, p_adj 3.5e-95), robustmpc (-3.446, p_adj 1.1e-55), pensieve_v12 (-2.342, p_adj 8.9e-34), pensieve_ctrl13 (-2.737, p_adj 2.7e-45)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.240, p_adj 6.9e-74), hlsjs (-0.533, p_adj 1.5e-92), festive (-0.631, p_adj 7e-97), robustmpc (-0.255, p_adj 7.2e-74), pensieve_v12 (-0.258, p_adj 4.3e-68), pensieve_ctrl13 (-0.273, p_adj 8.8e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.151, p_adj 6.3e-54), hlsjs (-3.736, p_adj 2.6e-86), festive (-3.664, p_adj 2.6e-86), robustmpc (-2.668, p_adj 8.5e-69), pensieve_v12 (-0.788, p_adj 1.1e-12), pensieve_ctrl13 (-0.873, p_adj 2.7e-14)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.565, p_adj 0.0019)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.122, p_adj 1.2e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.875, p_adj 6.7e-06)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| b_rb8 | 5 | 0 | 0 | no |
| c_rb8 | 5 | 0 | 0 | no |
| c_ff15 | 5 | 0 | 0 | no |
| c_ff2 | 6 | 0 | 0 | no |
| c_sf25 | 5 | 0 | 0 | no |
| c_s1 | 5 | 0 | 0 | no |
| c_rb0 | 5 | 0 | 0 | no |
| cx_rb8 | 6 | 0 | 0 | no |
| c_ff15_s1 | 5 | 0 | 0 | no |

### v3pool / E
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.762 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.083, p_adj 0.0011), pensieve_ctrl13 (-0.052, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.130, p_adj 7.2e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.713, p_adj 2.7e-30), dashjs_dynamic (-1.131, p_adj 0.0022), hlsjs (-7.059, p_adj 2.3e-40), festive (-5.785, p_adj 6.8e-43), robustmpc (-3.076, p_adj 1.6e-21), pensieve_v12 (-1.201, p_adj 4.6e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 3.5e-34), hlsjs (-0.248, p_adj 2e-41), festive (-0.318, p_adj 8e-48), robustmpc (-0.135, p_adj 1.4e-24), pensieve_v12 (-0.072, p_adj 9.3e-17)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.405, p_adj 1.4e-27), hlsjs (-3.578, p_adj 1.5e-38), festive (-3.453, p_adj 1.8e-38), robustmpc (-2.564, p_adj 1.6e-30)


### v3pool / b_rb8
* A1 mean easy vs hlsjs: tie (+1.444, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.502 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.329 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.398, p_adj 2e-16)
* C (trade-off) switches worse vs dashjs_throughput (-4.000, p_adj 1.4e-34), dashjs_dynamic (-1.419, p_adj 0.00017), hlsjs (-7.346, p_adj 3e-42), festive (-6.073, p_adj 9.7e-45), robustmpc (-3.363, p_adj 1.7e-25), pensieve_v12 (-1.488, p_adj 5.3e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.138, p_adj 3.9e-37), hlsjs (-0.254, p_adj 1.1e-41), festive (-0.324, p_adj 5.5e-48), robustmpc (-0.141, p_adj 1.4e-27), pensieve_v12 (-0.078, p_adj 4.8e-17), pensieve_ctrl13 (-0.005, p_adj 0.00085)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.588, p_adj 3.9e-30), dashjs_dynamic (-0.474, p_adj 0.036), hlsjs (-3.761, p_adj 2e-39), festive (-3.637, p_adj 2e-39), robustmpc (-2.747, p_adj 1.4e-31)


### v3pool / c_rb8
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.504 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.391, p_adj 8.7e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.938, p_adj 2.5e-34), dashjs_dynamic (-1.356, p_adj 0.00028), hlsjs (-7.284, p_adj 6.3e-42), festive (-6.010, p_adj 2.4e-44), robustmpc (-3.301, p_adj 6.4e-25), pensieve_v12 (-1.426, p_adj 2.4e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.134, p_adj 5.4e-37), hlsjs (-0.251, p_adj 1.1e-41), festive (-0.321, p_adj 8e-48), robustmpc (-0.137, p_adj 7.1e-27), pensieve_v12 (-0.075, p_adj 9.3e-17), pensieve_ctrl13 (-0.002, p_adj 0.0025)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.554, p_adj 1.5e-29), dashjs_dynamic (-0.439, p_adj 0.046), hlsjs (-3.727, p_adj 3e-39), festive (-3.602, p_adj 3e-39), robustmpc (-2.713, p_adj 2.8e-31)


### v3pool / c_ff15
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.504 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.138 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.408, p_adj 9.8e-17)
* C (trade-off) switches worse vs dashjs_throughput (-4.010, p_adj 5.2e-35), dashjs_dynamic (-1.429, p_adj 0.00013), hlsjs (-7.356, p_adj 3e-42), festive (-6.083, p_adj 2e-44), robustmpc (-3.374, p_adj 1.4e-25), pensieve_v12 (-1.498, p_adj 7.4e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.140, p_adj 6.4e-38), hlsjs (-0.257, p_adj 1.2e-42), festive (-0.327, p_adj 8.1e-48), robustmpc (-0.144, p_adj 1.2e-28), pensieve_v12 (-0.081, p_adj 5.5e-17), pensieve_ctrl13 (-0.008, p_adj 0.0021)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.585, p_adj 5.3e-30), dashjs_dynamic (-0.471, p_adj 0.038), hlsjs (-3.758, p_adj 2.1e-39), festive (-3.633, p_adj 2.1e-39), robustmpc (-2.744, p_adj 1.8e-31)


### v3pool / c_ff2
* A1 mean easy vs hlsjs: tie (+1.377, p 0.051)
* A1 mean easy vs pensieve_ctrl13: tie (+0.224, p 0.17)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.082
* A1 scenario norway_3g:train: -1.504 vs best competitor -1.244
* A1 scenario belgium_4g:train: 6.715 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.446, p_adj 1.5e-19)
* C (trade-off) switches worse vs dashjs_throughput (-4.131, p_adj 2.1e-36), dashjs_dynamic (-1.550, p_adj 3.5e-05), hlsjs (-7.478, p_adj 7.8e-43), festive (-6.204, p_adj 7.4e-45), robustmpc (-3.495, p_adj 3.3e-27), pensieve_v12 (-1.619, p_adj 7.7e-09)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.151, p_adj 5e-40), hlsjs (-0.268, p_adj 2e-43), festive (-0.338, p_adj 8.1e-48), robustmpc (-0.155, p_adj 8.8e-31), pensieve_v12 (-0.092, p_adj 1.8e-18), pensieve_ctrl13 (-0.019, p_adj 0.00027)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.626, p_adj 9.5e-31), dashjs_dynamic (-0.512, p_adj 0.036), hlsjs (-3.799, p_adj 7.4e-40), festive (-3.675, p_adj 7.4e-40), robustmpc (-2.785, p_adj 3.7e-32)


### v3pool / c_sf25
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.488 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.374, p_adj 2.1e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.983, p_adj 2.1e-34), dashjs_dynamic (-1.401, p_adj 0.00022), hlsjs (-7.329, p_adj 4.1e-42), festive (-6.055, p_adj 1.7e-44), robustmpc (-3.346, p_adj 4.6e-25), pensieve_v12 (-1.471, p_adj 1.1e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.137, p_adj 2.4e-37), hlsjs (-0.254, p_adj 9.7e-42), festive (-0.324, p_adj 5.5e-48), robustmpc (-0.141, p_adj 4e-28), pensieve_v12 (-0.078, p_adj 4.1e-17), pensieve_ctrl13 (-0.005, p_adj 0.00059)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.540, p_adj 2e-29), hlsjs (-3.713, p_adj 3e-39), festive (-3.588, p_adj 3e-39), robustmpc (-2.699, p_adj 4.5e-31)


### v3pool / c_s1
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.496 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.376, p_adj 1.7e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.893, p_adj 4.9e-34), dashjs_dynamic (-1.311, p_adj 0.00048), hlsjs (-7.239, p_adj 6.3e-42), festive (-5.965, p_adj 2.2e-44), robustmpc (-3.256, p_adj 1.5e-24), pensieve_v12 (-1.381, p_adj 5.6e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.132, p_adj 5.1e-37), hlsjs (-0.249, p_adj 1.1e-41), festive (-0.319, p_adj 8e-48), robustmpc (-0.136, p_adj 7e-27), pensieve_v12 (-0.073, p_adj 1.6e-16), pensieve_ctrl13 (-0.000, p_adj 0.0024)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.512, p_adj 2.1e-29), hlsjs (-3.685, p_adj 3e-39), festive (-3.561, p_adj 3e-39), robustmpc (-2.671, p_adj 3.1e-31)


### v3pool / c_rb0
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.504 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.469 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.385, p_adj 2.2e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.927, p_adj 2.3e-34), dashjs_dynamic (-1.346, p_adj 0.00029), hlsjs (-7.273, p_adj 6.4e-42), festive (-6.000, p_adj 3e-44), robustmpc (-3.291, p_adj 1.1e-24), pensieve_v12 (-1.415, p_adj 2.4e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.133, p_adj 5.9e-37), hlsjs (-0.250, p_adj 1.1e-41), festive (-0.320, p_adj 8e-48), robustmpc (-0.137, p_adj 8.6e-27), pensieve_v12 (-0.074, p_adj 5.4e-17), pensieve_ctrl13 (-0.001, p_adj 0.0027)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.526, p_adj 1.1e-29), hlsjs (-3.699, p_adj 3.1e-39), festive (-3.574, p_adj 3.1e-39), robustmpc (-2.685, p_adj 3.7e-31)


### v3pool / cx_rb8
* A1 mean easy vs hlsjs: tie (+1.444, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.291, p 0.15)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.052
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.496 vs best competitor -1.244
* A1 scenario belgium_4g:train: 6.887 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.421, p_adj 9.5e-19)
* C (trade-off) switches worse vs dashjs_throughput (-4.042, p_adj 1.1e-35), dashjs_dynamic (-1.460, p_adj 8.6e-05), hlsjs (-7.388, p_adj 1.3e-42), festive (-6.114, p_adj 4.4e-45), robustmpc (-3.405, p_adj 2.1e-26), pensieve_v12 (-1.529, p_adj 1.9e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.141, p_adj 3.2e-37), hlsjs (-0.258, p_adj 1.2e-42), festive (-0.328, p_adj 8.1e-48), robustmpc (-0.144, p_adj 1e-28), pensieve_v12 (-0.081, p_adj 1e-16), pensieve_ctrl13 (-0.009, p_adj 0.0021)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.550, p_adj 3.1e-30), dashjs_dynamic (-0.436, p_adj 0.048), hlsjs (-3.723, p_adj 1.5e-39), festive (-3.599, p_adj 1.5e-39), robustmpc (-2.709, p_adj 1.3e-31)


### v3pool / c_ff15_s1
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.496 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.138 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.393, p_adj 1.8e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.972, p_adj 9.6e-35), dashjs_dynamic (-1.391, p_adj 0.00021), hlsjs (-7.318, p_adj 3e-42), festive (-6.045, p_adj 2e-44), robustmpc (-3.336, p_adj 2.6e-25), pensieve_v12 (-1.460, p_adj 1.4e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.139, p_adj 6e-38), hlsjs (-0.256, p_adj 1.2e-42), festive (-0.326, p_adj 8.1e-48), robustmpc (-0.142, p_adj 1.1e-28), pensieve_v12 (-0.079, p_adj 9.6e-17), pensieve_ctrl13 (-0.007, p_adj 0.002)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.550, p_adj 6.8e-30), hlsjs (-3.723, p_adj 2.1e-39), festive (-3.599, p_adj 2.1e-39), robustmpc (-2.709, p_adj 1.8e-31)


## Overall: PASS on all three parts

* E: no (none)
* b_rb8: no (none)
* c_rb8: no (none)
* c_ff15: no (none)
* c_ff2: no (none)
* c_sf25: no (none)
* c_s1: no (none)
* c_rb0: no (none)
* cx_rb8: no (none)
* c_ff15_s1: no (none)
