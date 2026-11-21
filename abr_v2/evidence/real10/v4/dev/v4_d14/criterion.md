# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d14/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| ff13_ft02_s0 | 4 | 0 | 1 | no |
| b_rb4 | 4 | 0 | 1 | no |
| b_rb8 | 4 | 0 | 1 | no |
| b_rb12 | 5 | 0 | 1 | no |
| x_rb8 | 4 | 0 | 1 | no |
| x_rb12 | 4 | 0 | 1 | no |
| E_rb8 | 5 | 1 | 6 | no |
| E_rb12 | 5 | 2 | 6 | no |
| b_rb8_ev48 | 9 | 0 | 0 | no |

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


### all / ff13_ft02_s0
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.502 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.360 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.382 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.397, p_adj 0.0018)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.144, p_adj 6.3e-10), bba0 (-0.604, p_adj 3.4e-44)
* C (trade-off) switches worse vs dashjs_throughput (-3.803, p_adj 1.4e-106), dashjs_dynamic (-0.380, p_adj 0.015), hlsjs (-8.419, p_adj 1.1e-133), festive (-7.243, p_adj 1.3e-139), robustmpc (-3.495, p_adj 4.4e-79), pensieve_v12 (-2.138, p_adj 8.6e-41), pensieve_ctrl13 (-1.879, p_adj 1.5e-32)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.208, p_adj 5.6e-106), hlsjs (-0.444, p_adj 1.8e-132), festive (-0.532, p_adj 7.4e-144), robustmpc (-0.219, p_adj 3.2e-97), pensieve_v12 (-0.201, p_adj 5.1e-80), pensieve_ctrl13 (-0.187, p_adj 7e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.383, p_adj 5.7e-84), hlsjs (-3.833, p_adj 2.6e-123), festive (-3.744, p_adj 2.6e-123), robustmpc (-2.783, p_adj 3.7e-99), pensieve_v12 (-0.669, p_adj 3.8e-13), pensieve_ctrl13 (-0.418, p_adj 1.2e-07)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.230, p_adj 0.017)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.034, p_adj 0.0074), festive (-0.089, p_adj 8.2e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.416, p_adj 1.2e-05), festive (-0.585, p_adj 0.00011)


### all / b_rb4
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.502 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.360 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.382 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.397, p_adj 0.0018)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.144, p_adj 6.3e-10), bba0 (-0.604, p_adj 3.4e-44)
* C (trade-off) switches worse vs dashjs_throughput (-3.803, p_adj 1.4e-106), dashjs_dynamic (-0.380, p_adj 0.015), hlsjs (-8.419, p_adj 1.1e-133), festive (-7.243, p_adj 1.3e-139), robustmpc (-3.495, p_adj 4.4e-79), pensieve_v12 (-2.138, p_adj 8.6e-41), pensieve_ctrl13 (-1.879, p_adj 1.5e-32)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.208, p_adj 5.6e-106), hlsjs (-0.444, p_adj 1.8e-132), festive (-0.532, p_adj 7.4e-144), robustmpc (-0.219, p_adj 3.2e-97), pensieve_v12 (-0.201, p_adj 5.1e-80), pensieve_ctrl13 (-0.187, p_adj 7e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.383, p_adj 5.7e-84), hlsjs (-3.833, p_adj 2.6e-123), festive (-3.744, p_adj 2.6e-123), robustmpc (-2.783, p_adj 3.7e-99), pensieve_v12 (-0.669, p_adj 3.8e-13), pensieve_ctrl13 (-0.418, p_adj 1.2e-07)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.230, p_adj 0.017)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.034, p_adj 0.0074), festive (-0.089, p_adj 8.2e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.416, p_adj 1.2e-05), festive (-0.585, p_adj 0.00011)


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


### all / b_rb12
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.502 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.326 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.276 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.248 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.416, p_adj 0.0017)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.167, p_adj 1.8e-11), bba0 (-0.627, p_adj 6.3e-47)
* C (trade-off) switches worse vs dashjs_throughput (-3.695, p_adj 2.4e-105), hlsjs (-8.311, p_adj 1.4e-133), festive (-7.135, p_adj 1.3e-139), robustmpc (-3.387, p_adj 6.4e-78), pensieve_v12 (-2.030, p_adj 1.4e-38), pensieve_ctrl13 (-1.771, p_adj 5.2e-30)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.210, p_adj 5.4e-106), hlsjs (-0.445, p_adj 1.8e-132), festive (-0.534, p_adj 7.4e-144), robustmpc (-0.221, p_adj 4.1e-99), pensieve_v12 (-0.203, p_adj 1.5e-80), pensieve_ctrl13 (-0.189, p_adj 5e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.339, p_adj 2e-83), hlsjs (-3.788, p_adj 1.2e-123), festive (-3.700, p_adj 1.2e-123), robustmpc (-2.738, p_adj 3.6e-99), pensieve_v12 (-0.625, p_adj 2.2e-12), pensieve_ctrl13 (-0.373, p_adj 4.8e-07)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.249, p_adj 0.016)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.034, p_adj 0.0074), festive (-0.089, p_adj 8.2e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.434, p_adj 1.3e-05), festive (-0.602, p_adj 0.00012)


### all / x_rb8
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:train: 6.723 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.471 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.520, p_adj 0.0048)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.166, p_adj 1.3e-11), bba0 (-0.627, p_adj 1.5e-49)
* C (trade-off) switches worse vs dashjs_throughput (-3.787, p_adj 4.4e-108), dashjs_dynamic (-0.364, p_adj 0.017), hlsjs (-8.403, p_adj 3.5e-135), festive (-7.228, p_adj 5.9e-140), robustmpc (-3.479, p_adj 2.8e-82), pensieve_v12 (-2.122, p_adj 1.2e-41), pensieve_ctrl13 (-1.863, p_adj 4.5e-33)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.211, p_adj 1.1e-107), hlsjs (-0.446, p_adj 2.1e-133), festive (-0.535, p_adj 7.4e-144), robustmpc (-0.222, p_adj 1.2e-101), pensieve_v12 (-0.204, p_adj 3.4e-82), pensieve_ctrl13 (-0.190, p_adj 1.7e-66)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.287, p_adj 4.3e-83), hlsjs (-3.736, p_adj 8.3e-125), festive (-3.647, p_adj 8.3e-125), robustmpc (-2.686, p_adj 1.3e-99), pensieve_v12 (-0.572, p_adj 8.2e-11), pensieve_ctrl13 (-0.321, p_adj 2.4e-06)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.076, p_adj 4.3e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.437, p_adj 0.00022), festive (-0.606, p_adj 0.00083)


### all / x_rb12
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.495 vs best competitor -1.244
* A1 scenario belgium_4g:train: 6.684 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.450 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.541, p_adj 0.0028)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.175, p_adj 2.2e-12), bba0 (-0.635, p_adj 3.8e-50)
* C (trade-off) switches worse vs dashjs_throughput (-3.668, p_adj 1.1e-105), hlsjs (-8.283, p_adj 4.9e-135), festive (-7.108, p_adj 6.4e-140), robustmpc (-3.359, p_adj 4.7e-80), pensieve_v12 (-2.002, p_adj 6.4e-39), pensieve_ctrl13 (-1.744, p_adj 7.8e-30)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.211, p_adj 1.6e-107), hlsjs (-0.446, p_adj 2.1e-133), festive (-0.535, p_adj 7.4e-144), robustmpc (-0.222, p_adj 1e-101), pensieve_v12 (-0.204, p_adj 1.5e-82), pensieve_ctrl13 (-0.190, p_adj 1.6e-66)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.245, p_adj 2.2e-82), hlsjs (-3.694, p_adj 1.2e-124), festive (-3.605, p_adj 1.2e-124), robustmpc (-2.644, p_adj 4e-99), pensieve_v12 (-0.530, p_adj 3.6e-10), pensieve_ctrl13 (-0.279, p_adj 1.3e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.076, p_adj 4.3e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.455, p_adj 0.00022), festive (-0.624, p_adj 0.00064)


### all / E_rb8
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.718 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.707 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.151 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.251, p_adj 4.2e-12)
* B rebuffer_s worse vs robustmpc (-1.817, p_adj 8.5e-30)
* B stall_events worse vs robustmpc (-0.345, p_adj 2.7e-27)
* B any_stall worse vs robustmpc (-0.180, p_adj 1.4e-23), pensieve_v12 (-0.126, p_adj 1.2e-13), pensieve_ctrl13 (-0.077, p_adj 1.3e-06)
* B longest_stall_s worse vs robustmpc (-0.558, p_adj 0.00029)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.076, p_adj 3.1e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.807, p_adj 7.2e-95), dashjs_dynamic (-0.383, p_adj 0.013), hlsjs (-8.422, p_adj 2.1e-130), festive (-7.247, p_adj 8.3e-138), robustmpc (-3.498, p_adj 1.6e-73), pensieve_v12 (-2.141, p_adj 3.2e-35), pensieve_ctrl13 (-1.883, p_adj 4.7e-32)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.264, p_adj 9.2e-105), hlsjs (-0.500, p_adj 8.9e-131), festive (-0.588, p_adj 5.4e-144), robustmpc (-0.276, p_adj 4.2e-97), pensieve_v12 (-0.257, p_adj 1.4e-87), pensieve_ctrl13 (-0.243, p_adj 3.1e-73)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.311, p_adj 2.2e-78), hlsjs (-3.760, p_adj 3.6e-121), festive (-3.671, p_adj 3.7e-121), robustmpc (-2.710, p_adj 6.3e-98), pensieve_v12 (-0.596, p_adj 2.1e-09), pensieve_ctrl13 (-0.345, p_adj 1.5e-06)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-1.650, p_adj 2.3e-27), dashjs_dynamic (-0.134, p_adj 0.00048), festive (-1.546, p_adj 2.5e-18)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.279, p_adj 2.2e-20), festive (-0.205, p_adj 1.7e-11)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.056, p_adj 0.00014), bola (-0.188, p_adj 5.6e-27), dashjs_dynamic (-0.148, p_adj 1.4e-18), hlsjs (-0.083, p_adj 2.3e-06), festive (-0.242, p_adj 3.3e-36)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-1.183, p_adj 2e-26), festive (-1.352, p_adj 7.4e-20)


### all / E_rb12
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.479 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.652 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.723 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.337 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.236, p_adj 1.7e-11)
* A2 log_qoe worse vs bola (-0.005, p_adj 0.0051)
* B rebuffer_s worse vs robustmpc (-1.779, p_adj 3.2e-30)
* B stall_events worse vs robustmpc (-0.332, p_adj 3.1e-26)
* B any_stall worse vs robustmpc (-0.180, p_adj 1.4e-23), pensieve_v12 (-0.126, p_adj 1.2e-13), pensieve_ctrl13 (-0.077, p_adj 1.3e-06)
* B longest_stall_s worse vs robustmpc (-0.586, p_adj 0.0002)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.104, p_adj 1.4e-06)
* C (trade-off) switches worse vs dashjs_throughput (-3.453, p_adj 1.6e-87), hlsjs (-8.068, p_adj 5.3e-130), festive (-6.893, p_adj 7.5e-138), robustmpc (-3.144, p_adj 1.1e-65), pensieve_v12 (-1.787, p_adj 4.1e-27), pensieve_ctrl13 (-1.529, p_adj 3.7e-24)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.261, p_adj 1.3e-103), hlsjs (-0.496, p_adj 8.9e-131), festive (-0.584, p_adj 5.4e-144), robustmpc (-0.272, p_adj 8.6e-97), pensieve_v12 (-0.254, p_adj 3.2e-87), pensieve_ctrl13 (-0.239, p_adj 1.5e-72)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.222, p_adj 2.1e-75), hlsjs (-3.671, p_adj 1.6e-120), festive (-3.582, p_adj 3.4e-120), robustmpc (-2.621, p_adj 3.2e-96), pensieve_v12 (-0.507, p_adj 4e-08), pensieve_ctrl13 (-0.256, p_adj 4.6e-05)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-1.612, p_adj 2.8e-26), dashjs_dynamic (-0.095, p_adj 0.0003), festive (-1.508, p_adj 9.5e-19)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.266, p_adj 3.9e-19), festive (-0.192, p_adj 3.9e-11)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.056, p_adj 0.00014), bola (-0.188, p_adj 5.6e-27), dashjs_dynamic (-0.148, p_adj 1.4e-18), hlsjs (-0.083, p_adj 2.3e-06), festive (-0.242, p_adj 3.3e-36)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-1.212, p_adj 3.2e-25), festive (-1.380, p_adj 3.2e-20)


### all / b_rb8_ev48
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.010
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* A1 scenario norway_3g:tram per-session vs bola: won 44/107, median -0.016
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.023
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.019 vs best competitor -2.003
* A1 scenario belgium_4g:train: 6.968 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.268 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.213, p_adj 2.4e-20), bba0 (-0.673, p_adj 4.5e-53)
* C (trade-off) switches worse vs dashjs_throughput (-4.419, p_adj 1.8e-113), dashjs_dynamic (-0.995, p_adj 2.2e-06), hlsjs (-9.034, p_adj 1.6e-134), festive (-7.859, p_adj 2.4e-141), robustmpc (-4.110, p_adj 4.2e-92), pensieve_v12 (-2.753, p_adj 1.1e-57), pensieve_ctrl13 (-2.495, p_adj 2e-48)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.224, p_adj 3.1e-109), hlsjs (-0.459, p_adj 1.7e-133), festive (-0.547, p_adj 4.8e-144), robustmpc (-0.235, p_adj 6.5e-104), pensieve_v12 (-0.217, p_adj 6.3e-86), pensieve_ctrl13 (-0.202, p_adj 5.4e-71)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.772, p_adj 2.8e-91), hlsjs (-4.222, p_adj 1.8e-125), festive (-4.133, p_adj 2.2e-125), robustmpc (-3.172, p_adj 1.4e-104), pensieve_v12 (-1.058, p_adj 3.2e-23), pensieve_ctrl13 (-0.807, p_adj 4.9e-16)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.061, p_adj 3.3e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.308, p_adj 0.0029), festive (-0.477, p_adj 0.0029)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| ff13_ft02_s0 | 1 | 0 | 6 | no |
| b_rb4 | 1 | 0 | 6 | no |
| b_rb8 | 1 | 1 | 5 | no |
| b_rb12 | 1 | 1 | 5 | no |
| x_rb8 | 2 | 0 | 4 | no |
| x_rb12 | 2 | 0 | 4 | no |
| E_rb8 | 3 | 3 | 7 | no |
| E_rb12 | 3 | 2 | 7 | no |
| b_rb8_ev48 | 3 | 1 | 4 | no |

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


### irish4g / ff13_ft02_s0
* A1 scenario ireland_4g:train_B: 0.382 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.504, p_adj 0.00024), bola (-0.424, p_adj 0.00024)
* B stall_events worse vs robustmpc (-0.068, p_adj 0.05)
* B any_stall worse vs robustmpc (-0.044, p_adj 0.012), bola (-0.058, p_adj 0.00049)
* B longest_stall_s worse vs bola (-0.618, p_adj 8.5e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.186, p_adj 3.2e-12), bba0 (-0.707, p_adj 5.6e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.715, p_adj 1.7e-73), hlsjs (-8.953, p_adj 8.1e-92), festive (-7.825, p_adj 3.6e-95), robustmpc (-3.568, p_adj 2.2e-55), pensieve_v12 (-2.464, p_adj 4.4e-35), pensieve_ctrl13 (-2.859, p_adj 1e-46)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.244, p_adj 5.5e-74), hlsjs (-0.537, p_adj 2.3e-92), festive (-0.635, p_adj 7e-97), robustmpc (-0.259, p_adj 2e-72), pensieve_v12 (-0.263, p_adj 3.5e-68), pensieve_ctrl13 (-0.277, p_adj 1e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.302, p_adj 2.1e-55), hlsjs (-3.886, p_adj 2e-85), festive (-3.815, p_adj 2e-85), robustmpc (-2.819, p_adj 3.4e-69), pensieve_v12 (-0.939, p_adj 4.4e-16), pensieve_ctrl13 (-1.024, p_adj 2.6e-17)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.327, p_adj 0.0015)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.132, p_adj 8.7e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.773, p_adj 2e-06)


### irish4g / b_rb4
* A1 scenario ireland_4g:train_B: 0.382 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.504, p_adj 0.00024), bola (-0.424, p_adj 0.00024)
* B stall_events worse vs robustmpc (-0.068, p_adj 0.05)
* B any_stall worse vs robustmpc (-0.044, p_adj 0.012), bola (-0.058, p_adj 0.00049)
* B longest_stall_s worse vs bola (-0.618, p_adj 8.5e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.186, p_adj 3.2e-12), bba0 (-0.707, p_adj 5.6e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.715, p_adj 1.7e-73), hlsjs (-8.953, p_adj 8.1e-92), festive (-7.825, p_adj 3.6e-95), robustmpc (-3.568, p_adj 2.2e-55), pensieve_v12 (-2.464, p_adj 4.4e-35), pensieve_ctrl13 (-2.859, p_adj 1e-46)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.244, p_adj 5.5e-74), hlsjs (-0.537, p_adj 2.3e-92), festive (-0.635, p_adj 7e-97), robustmpc (-0.259, p_adj 2e-72), pensieve_v12 (-0.263, p_adj 3.5e-68), pensieve_ctrl13 (-0.277, p_adj 1e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.302, p_adj 2.1e-55), hlsjs (-3.886, p_adj 2e-85), festive (-3.815, p_adj 2e-85), robustmpc (-2.819, p_adj 3.4e-69), pensieve_v12 (-0.939, p_adj 4.4e-16), pensieve_ctrl13 (-1.024, p_adj 2.6e-17)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.327, p_adj 0.0015)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.132, p_adj 8.7e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.773, p_adj 2e-06)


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


### irish4g / b_rb12
* A1 scenario ireland_4g:train_B: 0.248 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.025, p_adj 0.013)
* B rebuffer_s worse vs robustmpc (-0.518, p_adj 0.00025), bola (-0.438, p_adj 0.00025)
* B any_stall worse vs robustmpc (-0.044, p_adj 0.012), bola (-0.058, p_adj 0.00049)
* B longest_stall_s worse vs bola (-0.627, p_adj 1.6e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.215, p_adj 1.7e-13), bba0 (-0.736, p_adj 4.4e-34)
* C (trade-off) switches worse vs dashjs_throughput (-3.578, p_adj 1.2e-72), hlsjs (-8.815, p_adj 7.9e-92), festive (-7.688, p_adj 3.5e-95), robustmpc (-3.431, p_adj 2.3e-54), pensieve_v12 (-2.327, p_adj 3.1e-33), pensieve_ctrl13 (-2.722, p_adj 4.1e-44)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.247, p_adj 3.8e-74), hlsjs (-0.540, p_adj 2.3e-92), festive (-0.638, p_adj 7e-97), robustmpc (-0.262, p_adj 5.6e-74), pensieve_v12 (-0.266, p_adj 1.4e-68), pensieve_ctrl13 (-0.280, p_adj 5.2e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.231, p_adj 4e-55), hlsjs (-3.815, p_adj 9.4e-86), festive (-3.744, p_adj 9.4e-86), robustmpc (-2.747, p_adj 3.3e-69), pensieve_v12 (-0.868, p_adj 4.2e-15), pensieve_ctrl13 (-0.953, p_adj 3.5e-16)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.341, p_adj 0.0014)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.132, p_adj 8.7e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.783, p_adj 2.7e-06)


### irish4g / x_rb8
* A1 per-session easy vs bba0: won 19/26, median +0.362, p 0.062
* A1 scenario ireland_4g:train_B: 0.471 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.730, p_adj 0.00077), bola (-0.650, p_adj 0.00096)
* B any_stall worse vs bola (-0.042, p_adj 0.011)
* B longest_stall_s worse vs bola (-0.692, p_adj 6e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.206, p_adj 1.5e-13), bba0 (-0.727, p_adj 5.7e-35)
* C (trade-off) switches worse vs dashjs_throughput (-3.634, p_adj 8.4e-74), hlsjs (-8.871, p_adj 1.2e-92), festive (-7.744, p_adj 3.4e-95), robustmpc (-3.486, p_adj 6.1e-57), pensieve_v12 (-2.383, p_adj 1.2e-34), pensieve_ctrl13 (-2.778, p_adj 4.7e-46)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.243, p_adj 4.8e-75), hlsjs (-0.536, p_adj 1.1e-92), festive (-0.633, p_adj 7e-97), robustmpc (-0.257, p_adj 1.4e-74), pensieve_v12 (-0.261, p_adj 6.5e-69), pensieve_ctrl13 (-0.275, p_adj 2.1e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.132, p_adj 1e-53), hlsjs (-3.717, p_adj 3.7e-86), festive (-3.646, p_adj 3.7e-86), robustmpc (-2.649, p_adj 5.9e-69), pensieve_v12 (-0.769, p_adj 1.3e-12), pensieve_ctrl13 (-0.854, p_adj 3.1e-14)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.553, p_adj 0.0035)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.117, p_adj 4.2e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.848, p_adj 2e-05)


### irish4g / x_rb12
* A1 per-session easy vs bba0: won 19/26, median +0.362, p 0.062
* A1 scenario ireland_4g:train_B: 0.450 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.761, p_adj 0.00036), bola (-0.681, p_adj 0.00064)
* B any_stall worse vs bola (-0.042, p_adj 0.011)
* B longest_stall_s worse vs bola (-0.719, p_adj 6.2e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.216, p_adj 4.2e-14), bba0 (-0.738, p_adj 2e-35)
* C (trade-off) switches worse vs dashjs_throughput (-3.483, p_adj 1.8e-71), hlsjs (-8.720, p_adj 1.2e-92), festive (-7.593, p_adj 3.4e-95), robustmpc (-3.336, p_adj 5.5e-55), pensieve_v12 (-2.232, p_adj 3.3e-32), pensieve_ctrl13 (-2.627, p_adj 8.8e-43)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.243, p_adj 5.7e-75), hlsjs (-0.536, p_adj 1.1e-92), festive (-0.633, p_adj 7e-97), robustmpc (-0.258, p_adj 1.3e-74), pensieve_v12 (-0.261, p_adj 2.3e-69), pensieve_ctrl13 (-0.275, p_adj 1.1e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.088, p_adj 2.7e-53), hlsjs (-3.673, p_adj 4e-86), festive (-3.602, p_adj 4e-86), robustmpc (-2.605, p_adj 1.4e-68), pensieve_v12 (-0.725, p_adj 5.9e-12), pensieve_ctrl13 (-0.810, p_adj 2.7e-13)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.583, p_adj 0.0022)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.117, p_adj 4.2e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.875, p_adj 1.6e-05)


### irish4g / E_rb8
* A1 mean hard vs bola: tie (+0.261, p 0.18)
* A1 scenario ireland_4g:train_B: -0.707 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.151 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.884, p_adj 0.0052), robustmpc (-0.498, p_adj 8.6e-08)
* A2 log_qoe worse vs bola (-0.015, p_adj 0.015)
* B rebuffer_s worse vs robustmpc (-2.549, p_adj 4.7e-34), bola (-2.469, p_adj 4.5e-33)
* B stall_events worse vs robustmpc (-0.495, p_adj 5.7e-32), bola (-0.437, p_adj 1.8e-29)
* B any_stall worse vs robustmpc (-0.256, p_adj 1.2e-28), bola (-0.269, p_adj 2.9e-31)
* B longest_stall_s worse vs bola (-1.733, p_adj 1.6e-28)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.042, p_adj 0.03)
* C (trade-off) switches worse vs dashjs_throughput (-3.831, p_adj 4.4e-66), hlsjs (-9.068, p_adj 3.3e-90), festive (-7.941, p_adj 2.3e-95), robustmpc (-3.683, p_adj 5.3e-53), pensieve_v12 (-2.580, p_adj 4.8e-33), pensieve_ctrl13 (-2.975, p_adj 2.4e-49)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.327, p_adj 2.3e-75), hlsjs (-0.620, p_adj 3.5e-91), festive (-0.718, p_adj 3.3e-97), robustmpc (-0.342, p_adj 2.2e-73), pensieve_v12 (-0.346, p_adj 1.4e-74), pensieve_ctrl13 (-0.360, p_adj 9.8e-76)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.254, p_adj 1.9e-52), hlsjs (-3.839, p_adj 5.1e-84), festive (-3.768, p_adj 5.1e-84), robustmpc (-2.771, p_adj 6.7e-69), pensieve_v12 (-0.892, p_adj 3.2e-13), pensieve_ctrl13 (-0.976, p_adj 3.7e-18)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.557, p_adj 3.1e-07), festive (-2.372, p_adj 2.5e-25)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.388, p_adj 3.1e-19)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.088, p_adj 2.4e-06), dashjs_dynamic (-0.214, p_adj 4.8e-22), hlsjs (-0.147, p_adj 6.5e-12), festive (-0.344, p_adj 1.3e-41), pensieve_v12 (-0.147, p_adj 6.5e-11), pensieve_ctrl13 (-0.090, p_adj 2.7e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.889, p_adj 8.1e-24)


### irish4g / E_rb12
* A1 mean hard vs bola: tie (+0.298, p 0.16)
* A1 scenario ireland_4g:train_B: -0.723 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.337 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.855, p_adj 0.0094), robustmpc (-0.468, p_adj 2.3e-07)
* B rebuffer_s worse vs robustmpc (-2.492, p_adj 1.4e-34), bola (-2.412, p_adj 1.6e-31)
* B stall_events worse vs robustmpc (-0.476, p_adj 6e-31), bola (-0.419, p_adj 4.8e-28)
* B any_stall worse vs robustmpc (-0.256, p_adj 1.2e-28), bola (-0.269, p_adj 2.9e-31)
* B longest_stall_s worse vs bola (-1.775, p_adj 5.5e-27)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.077, p_adj 0.0056)
* C (trade-off) switches worse vs dashjs_throughput (-3.359, p_adj 2.9e-59), hlsjs (-8.597, p_adj 5.5e-90), festive (-7.469, p_adj 2.1e-95), robustmpc (-3.212, p_adj 8.3e-46), pensieve_v12 (-2.108, p_adj 5.1e-25), pensieve_ctrl13 (-2.503, p_adj 5.5e-40)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.321, p_adj 2.1e-74), hlsjs (-0.615, p_adj 3.5e-91), festive (-0.712, p_adj 3.3e-97), robustmpc (-0.336, p_adj 3.8e-73), pensieve_v12 (-0.340, p_adj 3.1e-74), pensieve_ctrl13 (-0.354, p_adj 2.9e-75)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.142, p_adj 1.1e-49), hlsjs (-3.727, p_adj 4.1e-83), festive (-3.656, p_adj 4.8e-83), robustmpc (-2.659, p_adj 3.3e-67), pensieve_v12 (-0.780, p_adj 1.2e-11), pensieve_ctrl13 (-0.864, p_adj 5.1e-15)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.500, p_adj 1.5e-07), festive (-2.314, p_adj 5.6e-26)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.369, p_adj 6.4e-19)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.088, p_adj 2.4e-06), dashjs_dynamic (-0.214, p_adj 4.8e-22), hlsjs (-0.147, p_adj 6.5e-12), festive (-0.344, p_adj 1.3e-41), pensieve_v12 (-0.147, p_adj 6.5e-11), pensieve_ctrl13 (-0.090, p_adj 2.7e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.931, p_adj 3.5e-24)


### irish4g / b_rb8_ev48
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.067
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.023
* A1 scenario ireland_4g:train_B: 0.268 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.022, p_adj 0.0075)
* B rebuffer_s worse vs robustmpc (-0.343, p_adj 0.038), bola (-0.263, p_adj 0.015)
* B any_stall worse vs bola (-0.041, p_adj 0.015)
* B longest_stall_s worse vs bola (-0.525, p_adj 8.7e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.247, p_adj 1.3e-18), bba0 (-0.768, p_adj 3e-36)
* C (trade-off) switches worse vs dashjs_throughput (-4.097, p_adj 6e-76), hlsjs (-9.334, p_adj 6.9e-92), festive (-8.207, p_adj 1.1e-95), robustmpc (-3.949, p_adj 3e-60), pensieve_v12 (-2.846, p_adj 2.3e-40), pensieve_ctrl13 (-3.241, p_adj 3.1e-53)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.255, p_adj 1.8e-75), hlsjs (-0.548, p_adj 1.9e-92), festive (-0.646, p_adj 4.8e-97), robustmpc (-0.270, p_adj 2.3e-75), pensieve_v12 (-0.273, p_adj 1.4e-69), pensieve_ctrl13 (-0.287, p_adj 1.1e-70)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.512, p_adj 2.6e-58), hlsjs (-4.097, p_adj 3.3e-86), festive (-4.025, p_adj 3.3e-86), robustmpc (-3.029, p_adj 9.7e-70), pensieve_v12 (-1.149, p_adj 7.3e-19), pensieve_ctrl13 (-1.234, p_adj 3.5e-22)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.166, p_adj 0.026)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.115, p_adj 2.7e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.681, p_adj 6.1e-05)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| ff13_ft02_s0 | 5 | 0 | 0 | no |
| b_rb4 | 5 | 0 | 0 | no |
| b_rb8 | 5 | 0 | 0 | no |
| b_rb12 | 6 | 0 | 0 | no |
| x_rb8 | 6 | 0 | 0 | no |
| x_rb12 | 6 | 0 | 0 | no |
| E_rb8 | 3 | 0 | 2 | no |
| E_rb12 | 3 | 0 | 2 | no |
| b_rb8_ev48 | 11 | 0 | 0 | no |

### v3pool / E
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.762 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.083, p_adj 0.0011), pensieve_ctrl13 (-0.052, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.130, p_adj 7.2e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.713, p_adj 2.7e-30), dashjs_dynamic (-1.131, p_adj 0.0022), hlsjs (-7.059, p_adj 2.3e-40), festive (-5.785, p_adj 6.8e-43), robustmpc (-3.076, p_adj 1.6e-21), pensieve_v12 (-1.201, p_adj 4.6e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 3.5e-34), hlsjs (-0.248, p_adj 2e-41), festive (-0.318, p_adj 8e-48), robustmpc (-0.135, p_adj 1.4e-24), pensieve_v12 (-0.072, p_adj 9.3e-17)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.405, p_adj 1.4e-27), hlsjs (-3.578, p_adj 1.5e-38), festive (-3.453, p_adj 1.8e-38), robustmpc (-2.564, p_adj 1.6e-30)


### v3pool / ff13_ft02_s0
* A1 mean easy vs hlsjs: tie (+1.444, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.502 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.360 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.395, p_adj 2.6e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.983, p_adj 1.3e-34), dashjs_dynamic (-1.401, p_adj 0.00018), hlsjs (-7.329, p_adj 2.6e-42), festive (-6.055, p_adj 9.5e-45), robustmpc (-3.346, p_adj 3.1e-25), pensieve_v12 (-1.471, p_adj 6.1e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.135, p_adj 4.6e-37), hlsjs (-0.252, p_adj 1.1e-41), festive (-0.322, p_adj 5.5e-48), robustmpc (-0.139, p_adj 1.7e-27), pensieve_v12 (-0.076, p_adj 4.6e-17), pensieve_ctrl13 (-0.003, p_adj 0.0014)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.550, p_adj 3.8e-30), dashjs_dynamic (-0.436, p_adj 0.046), hlsjs (-3.723, p_adj 2e-39), festive (-3.599, p_adj 2e-39), robustmpc (-2.709, p_adj 1.8e-31)


### v3pool / b_rb4
* A1 mean easy vs hlsjs: tie (+1.444, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.502 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.360 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.395, p_adj 2.6e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.983, p_adj 1.3e-34), dashjs_dynamic (-1.401, p_adj 0.00018), hlsjs (-7.329, p_adj 2.6e-42), festive (-6.055, p_adj 9.5e-45), robustmpc (-3.346, p_adj 3.1e-25), pensieve_v12 (-1.471, p_adj 6.1e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.135, p_adj 4.6e-37), hlsjs (-0.252, p_adj 1.1e-41), festive (-0.322, p_adj 5.5e-48), robustmpc (-0.139, p_adj 1.7e-27), pensieve_v12 (-0.076, p_adj 4.6e-17), pensieve_ctrl13 (-0.003, p_adj 0.0014)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.550, p_adj 3.8e-30), dashjs_dynamic (-0.436, p_adj 0.046), hlsjs (-3.723, p_adj 2e-39), festive (-3.599, p_adj 2e-39), robustmpc (-2.709, p_adj 1.8e-31)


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


### v3pool / b_rb12
* A1 mean easy vs hlsjs: tie (+1.444, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.502 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.326 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.276 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.406, p_adj 3e-17)
* C (trade-off) switches worse vs dashjs_throughput (-3.934, p_adj 3e-34), dashjs_dynamic (-1.353, p_adj 0.00028), hlsjs (-7.280, p_adj 3e-42), festive (-6.007, p_adj 9.9e-45), robustmpc (-3.298, p_adj 4.1e-25), pensieve_v12 (-1.422, p_adj 1.5e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.135, p_adj 4.3e-37), hlsjs (-0.252, p_adj 1.1e-41), festive (-0.322, p_adj 5.5e-48), robustmpc (-0.139, p_adj 1.6e-27), pensieve_v12 (-0.076, p_adj 7.5e-17), pensieve_ctrl13 (-0.003, p_adj 0.0014)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.561, p_adj 7.5e-30), dashjs_dynamic (-0.446, p_adj 0.04), hlsjs (-3.734, p_adj 2.1e-39), festive (-3.609, p_adj 2.1e-39), robustmpc (-2.720, p_adj 1.7e-31)


### v3pool / x_rb8
* A1 mean easy vs hlsjs: tie (+1.433, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:train: 6.723 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.421, p_adj 9.8e-19)
* C (trade-off) switches worse vs dashjs_throughput (-4.100, p_adj 8.7e-36), dashjs_dynamic (-1.519, p_adj 4.3e-05), hlsjs (-7.446, p_adj 4.9e-43), festive (-6.173, p_adj 3e-45), robustmpc (-3.464, p_adj 6.2e-27), pensieve_v12 (-1.588, p_adj 5.6e-09)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.147, p_adj 2.3e-37), hlsjs (-0.264, p_adj 1.8e-42), festive (-0.334, p_adj 5.5e-48), robustmpc (-0.150, p_adj 2e-29), pensieve_v12 (-0.088, p_adj 1.8e-17), pensieve_ctrl13 (-0.015, p_adj 0.00081)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.602, p_adj 6.6e-31), dashjs_dynamic (-0.488, p_adj 0.035), hlsjs (-3.775, p_adj 7.1e-40), festive (-3.651, p_adj 7.1e-40), robustmpc (-2.761, p_adj 3.8e-32)


### v3pool / x_rb12
* A1 mean easy vs hlsjs: tie (+1.433, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.495 vs best competitor -1.244
* A1 scenario belgium_4g:train: 6.684 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.425, p_adj 6.5e-19)
* C (trade-off) switches worse vs dashjs_throughput (-4.045, p_adj 1.1e-35), dashjs_dynamic (-1.464, p_adj 6.1e-05), hlsjs (-7.391, p_adj 6e-43), festive (-6.118, p_adj 3.4e-45), robustmpc (-3.408, p_adj 1.2e-26), pensieve_v12 (-1.533, p_adj 1.1e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.146, p_adj 2.4e-37), hlsjs (-0.263, p_adj 1.8e-42), festive (-0.333, p_adj 5.5e-48), robustmpc (-0.150, p_adj 1.9e-29), pensieve_v12 (-0.087, p_adj 1.2e-17), pensieve_ctrl13 (-0.014, p_adj 0.00097)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.564, p_adj 1.3e-30), dashjs_dynamic (-0.450, p_adj 0.041), hlsjs (-3.737, p_adj 6e-40), festive (-3.612, p_adj 6e-40), robustmpc (-2.723, p_adj 4.9e-32)


### v3pool / E_rb8
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.718 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.083, p_adj 0.0011), pensieve_ctrl13 (-0.052, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.147, p_adj 1.3e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.758, p_adj 3.2e-30), dashjs_dynamic (-1.176, p_adj 0.0016), hlsjs (-7.104, p_adj 2.2e-40), festive (-5.830, p_adj 8.2e-43), robustmpc (-3.121, p_adj 4.1e-22), pensieve_v12 (-1.246, p_adj 2.7e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.137, p_adj 1.1e-34), hlsjs (-0.253, p_adj 2e-41), festive (-0.323, p_adj 8e-48), robustmpc (-0.140, p_adj 2.1e-25), pensieve_v12 (-0.077, p_adj 2.2e-17), pensieve_ctrl13 (-0.005, p_adj 0.0012)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.426, p_adj 2e-27), hlsjs (-3.599, p_adj 1e-38), festive (-3.474, p_adj 1.3e-38), robustmpc (-2.585, p_adj 1.5e-30)


### v3pool / E_rb12
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.479 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.652 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.083, p_adj 0.0011), pensieve_ctrl13 (-0.052, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.159, p_adj 2.6e-06)
* C (trade-off) switches worse vs dashjs_throughput (-3.644, p_adj 1e-29), dashjs_dynamic (-1.062, p_adj 0.0035), hlsjs (-6.990, p_adj 2.3e-40), festive (-5.716, p_adj 7.1e-43), robustmpc (-3.007, p_adj 1.7e-21), pensieve_v12 (-1.131, p_adj 0.0001)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.136, p_adj 1e-34), hlsjs (-0.253, p_adj 2e-41), festive (-0.323, p_adj 8e-48), robustmpc (-0.140, p_adj 1.9e-25), pensieve_v12 (-0.077, p_adj 2.5e-17), pensieve_ctrl13 (-0.004, p_adj 0.0016)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.384, p_adj 3.4e-27), hlsjs (-3.557, p_adj 1e-38), festive (-3.433, p_adj 1.3e-38), robustmpc (-2.543, p_adj 1.6e-30)


### v3pool / b_rb8_ev48
* A1 mean easy vs hlsjs: tie (+1.396, p 0.058)
* A1 mean easy vs pensieve_v12: tie (+0.266, p 0.058)
* A1 mean easy vs pensieve_ctrl13: tie (+0.243, p 0.28)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.054
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.010
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* A1 scenario norway_3g:tram per-session vs bola: won 44/107, median -0.016
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.019 vs best competitor -2.003
* A1 scenario belgium_4g:train: 6.968 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.145, p_adj 0.00089), bba0 (-0.481, p_adj 1.1e-21)
* C (trade-off) switches worse vs dashjs_throughput (-5.076, p_adj 3.9e-39), bola (-1.581, p_adj 0.00019), dashjs_dynamic (-2.495, p_adj 9.7e-09), hlsjs (-8.422, p_adj 2.5e-43), festive (-7.149, p_adj 1.8e-46), robustmpc (-4.439, p_adj 2.3e-33), pensieve_v12 (-2.564, p_adj 9.2e-19), pensieve_ctrl13 (-0.972, p_adj 0.0004)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.160, p_adj 3.1e-38), hlsjs (-0.277, p_adj 1.8e-42), festive (-0.347, p_adj 5e-48), robustmpc (-0.164, p_adj 2.8e-31), pensieve_v12 (-0.101, p_adj 1.3e-19), pensieve_ctrl13 (-0.028, p_adj 2.4e-05)
* C (trade-off) oscillations worse vs dashjs_throughput (-3.304, p_adj 3.1e-34), bola (-1.003, p_adj 0.00051), dashjs_dynamic (-1.190, p_adj 0.00014), hlsjs (-4.478, p_adj 1.6e-40), festive (-4.353, p_adj 1.6e-40), robustmpc (-3.464, p_adj 4.7e-36), pensieve_v12 (-0.872, p_adj 4.5e-06)


## Overall: PASS on all three parts

* E: no (none)
* ff13_ft02_s0: no (none)
* b_rb4: no (none)
* b_rb8: no (none)
* b_rb12: no (none)
* x_rb8: no (none)
* x_rb12: no (none)
* E_rb8: no (none)
* E_rb12: no (none)
* b_rb8_ev48: no (none)
