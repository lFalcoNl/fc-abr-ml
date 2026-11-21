# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d13/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| x_sf2_ff15_st02 | 5 | 0 | 1 | no |
| ff13_ft02 | 4 | 0 | 2 | no |
| ff13_ft1 | 5 | 0 | 2 | no |
| ff15_ft02 | 5 | 0 | 2 | no |
| ff13_ft02_s0 | 4 | 0 | 1 | no |
| ff13_ft02_sf17 | 4 | 0 | 2 | no |
| ff13_ft02_sf25 | 4 | 0 | 2 | no |
| ff13_ft02_ev48 | 8 | 0 | 0 | no |
| ff13_ft02_cz15 | 4 | 0 | 3 | no |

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


### all / x_sf2_ff15_st02
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.754 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.138 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.569, p_adj 0.0035)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.152, p_adj 2.5e-10), bba0 (-0.612, p_adj 4.1e-48)
* C (trade-off) switches worse vs dashjs_throughput (-3.757, p_adj 5.3e-107), dashjs_dynamic (-0.333, p_adj 0.028), hlsjs (-8.372, p_adj 4.8e-135), festive (-7.197, p_adj 6.2e-140), robustmpc (-3.448, p_adj 6.8e-81), pensieve_v12 (-2.091, p_adj 2.6e-40), pensieve_ctrl13 (-1.833, p_adj 2.1e-32)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.210, p_adj 3.1e-107), hlsjs (-0.445, p_adj 2.1e-133), festive (-0.533, p_adj 7.4e-144), robustmpc (-0.221, p_adj 2.4e-100), pensieve_v12 (-0.203, p_adj 3.8e-81), pensieve_ctrl13 (-0.188, p_adj 1.4e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.292, p_adj 1.3e-82), hlsjs (-3.742, p_adj 1.8e-124), festive (-3.653, p_adj 1.8e-124), robustmpc (-2.692, p_adj 3.2e-99), pensieve_v12 (-0.578, p_adj 7.1e-11), pensieve_ctrl13 (-0.327, p_adj 2.4e-06)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.076, p_adj 4.3e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.445, p_adj 6.8e-05), festive (-0.613, p_adj 0.00051)


### all / ff13_ft02
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.370 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.277 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.676, p_adj 0.00016)
* B stall_events worse vs robustmpc (-0.056, p_adj 0.017)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.115, p_adj 1.6e-07), bba0 (-0.576, p_adj 9e-42)
* C (trade-off) switches worse vs dashjs_throughput (-3.646, p_adj 1.2e-103), hlsjs (-8.262, p_adj 1.3e-133), festive (-7.086, p_adj 1.3e-139), robustmpc (-3.338, p_adj 4.8e-76), pensieve_v12 (-1.981, p_adj 1e-36), pensieve_ctrl13 (-1.722, p_adj 1.2e-29)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.201, p_adj 4.8e-105), hlsjs (-0.436, p_adj 1.8e-132), festive (-0.525, p_adj 7.4e-144), robustmpc (-0.212, p_adj 4e-95), pensieve_v12 (-0.194, p_adj 1.6e-77), pensieve_ctrl13 (-0.179, p_adj 2.6e-63)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.270, p_adj 2.2e-81), hlsjs (-3.719, p_adj 3.6e-123), festive (-3.630, p_adj 3.6e-123), robustmpc (-2.669, p_adj 1.3e-97), pensieve_v12 (-0.555, p_adj 3.3e-10), pensieve_ctrl13 (-0.304, p_adj 6.8e-06)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.509, p_adj 0.0033), festive (-0.406, p_adj 0.035)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.034, p_adj 0.0074), festive (-0.089, p_adj 8.2e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.543, p_adj 4.9e-07), festive (-0.712, p_adj 3.6e-05)


### all / ff13_ft1
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.440 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.067 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.284 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.605, p_adj 0.0007)
* B stall_events worse vs robustmpc (-0.051, p_adj 0.035)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.134, p_adj 6.2e-09), bba0 (-0.595, p_adj 8.7e-45)
* C (trade-off) switches worse vs dashjs_throughput (-3.680, p_adj 5.8e-105), hlsjs (-8.296, p_adj 5.9e-134), festive (-7.121, p_adj 1.1e-139), robustmpc (-3.372, p_adj 5.7e-78), pensieve_v12 (-2.015, p_adj 5.8e-38), pensieve_ctrl13 (-1.757, p_adj 1.3e-30)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.202, p_adj 1.4e-104), hlsjs (-0.437, p_adj 1.2e-132), festive (-0.526, p_adj 7.4e-144), robustmpc (-0.213, p_adj 2.2e-96), pensieve_v12 (-0.195, p_adj 6e-79), pensieve_ctrl13 (-0.181, p_adj 3.2e-64)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.251, p_adj 1.4e-80), hlsjs (-3.701, p_adj 7.4e-123), festive (-3.612, p_adj 7.4e-123), robustmpc (-2.651, p_adj 3e-97), pensieve_v12 (-0.537, p_adj 6.2e-10), pensieve_ctrl13 (-0.286, p_adj 1.1e-05)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.438, p_adj 0.02)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.030, p_adj 0.02), festive (-0.084, p_adj 4e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.478, p_adj 1.1e-05), festive (-0.647, p_adj 0.00014)


### all / ff15_ft02
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.982 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.138 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.636, p_adj 0.001)
* B stall_events worse vs robustmpc (-0.046, p_adj 0.048)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.136, p_adj 2.9e-09), bba0 (-0.596, p_adj 2.8e-45)
* C (trade-off) switches worse vs dashjs_throughput (-3.735, p_adj 2.5e-106), dashjs_dynamic (-0.312, p_adj 0.037), hlsjs (-8.350, p_adj 6.2e-135), festive (-7.175, p_adj 7.1e-140), robustmpc (-3.427, p_adj 6.2e-80), pensieve_v12 (-2.069, p_adj 1.3e-39), pensieve_ctrl13 (-1.811, p_adj 6.6e-32)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.209, p_adj 2.6e-107), hlsjs (-0.444, p_adj 2.1e-133), festive (-0.533, p_adj 7.4e-144), robustmpc (-0.220, p_adj 9.3e-100), pensieve_v12 (-0.202, p_adj 1.1e-80), pensieve_ctrl13 (-0.187, p_adj 2.5e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.305, p_adj 3.7e-83), hlsjs (-3.754, p_adj 1.2e-124), festive (-3.666, p_adj 1.2e-124), robustmpc (-2.704, p_adj 2e-99), pensieve_v12 (-0.590, p_adj 4.1e-11), pensieve_ctrl13 (-0.339, p_adj 1.7e-06)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.469, p_adj 0.011)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.025, p_adj 0.047), festive (-0.080, p_adj 1.3e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.507, p_adj 3.9e-06), festive (-0.676, p_adj 0.00015)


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


### all / ff13_ft02_sf17
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.497 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.370 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.272 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.646, p_adj 0.00055)
* B stall_events worse vs robustmpc (-0.052, p_adj 0.022)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.122, p_adj 4.2e-09), bba0 (-0.583, p_adj 2.3e-42)
* C (trade-off) switches worse vs dashjs_throughput (-3.634, p_adj 4.1e-103), hlsjs (-8.249, p_adj 1.9e-133), festive (-7.074, p_adj 1.1e-139), robustmpc (-3.325, p_adj 1.3e-75), pensieve_v12 (-1.968, p_adj 3.5e-37), pensieve_ctrl13 (-1.710, p_adj 3.8e-29)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.199, p_adj 3.7e-104), hlsjs (-0.434, p_adj 1.8e-132), festive (-0.523, p_adj 1.6e-143), robustmpc (-0.210, p_adj 3.1e-94), pensieve_v12 (-0.192, p_adj 3.3e-77), pensieve_ctrl13 (-0.178, p_adj 3e-62)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.241, p_adj 4.5e-80), hlsjs (-3.691, p_adj 1.4e-122), festive (-3.602, p_adj 1.4e-122), robustmpc (-2.641, p_adj 3.4e-96), pensieve_v12 (-0.527, p_adj 1.1e-09), pensieve_ctrl13 (-0.275, p_adj 3.1e-05)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.479, p_adj 0.011)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.032, p_adj 0.012), festive (-0.086, p_adj 2e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.529, p_adj 1.8e-06), festive (-0.697, p_adj 8e-05)


### all / ff13_ft02_sf25
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.370 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.257 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.712, p_adj 3.4e-05)
* B stall_events worse vs robustmpc (-0.069, p_adj 0.0033)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.098, p_adj 0.00013), bba0 (-0.559, p_adj 1.1e-40)
* C (trade-off) switches worse vs dashjs_throughput (-3.721, p_adj 2.5e-103), hlsjs (-8.337, p_adj 1.9e-133), festive (-7.162, p_adj 2.3e-139), robustmpc (-3.413, p_adj 3.4e-77), pensieve_v12 (-2.056, p_adj 8.4e-38), pensieve_ctrl13 (-1.797, p_adj 2.5e-31)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.207, p_adj 2.3e-106), hlsjs (-0.442, p_adj 1.4e-132), festive (-0.531, p_adj 5.6e-144), robustmpc (-0.218, p_adj 7.2e-97), pensieve_v12 (-0.200, p_adj 1e-78), pensieve_ctrl13 (-0.185, p_adj 2.5e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.288, p_adj 1.9e-81), hlsjs (-3.737, p_adj 2.7e-123), festive (-3.648, p_adj 2.7e-123), robustmpc (-2.687, p_adj 4.8e-97), pensieve_v12 (-0.573, p_adj 1.3e-10), pensieve_ctrl13 (-0.322, p_adj 4.6e-06)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.545, p_adj 0.00071), festive (-0.441, p_adj 0.014)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.038, p_adj 0.0038), festive (-0.092, p_adj 3.5e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.549, p_adj 3.2e-07), festive (-0.718, p_adj 2.8e-05)


### all / ff13_ft02_ev48
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* A1 scenario norway_3g:tram per-session vs bola: won 44/107, median -0.016
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario norway_3g:train: -1.486 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.019 vs best competitor -2.003
* A1 scenario belgium_4g:train: 6.996 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.318 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.187, p_adj 1.3e-17), bba0 (-0.647, p_adj 5.4e-51)
* C (trade-off) switches worse vs dashjs_throughput (-4.291, p_adj 1.2e-111), dashjs_dynamic (-0.868, p_adj 3e-05), hlsjs (-8.907, p_adj 2.3e-134), festive (-7.732, p_adj 2.5e-141), robustmpc (-3.983, p_adj 4e-90), pensieve_v12 (-2.626, p_adj 7e-55), pensieve_ctrl13 (-2.367, p_adj 3e-46)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.216, p_adj 3.8e-108), hlsjs (-0.451, p_adj 1.7e-133), festive (-0.540, p_adj 4.8e-144), robustmpc (-0.227, p_adj 1.7e-102), pensieve_v12 (-0.209, p_adj 9.3e-84), pensieve_ctrl13 (-0.195, p_adj 3.9e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.673, p_adj 2.3e-89), hlsjs (-4.123, p_adj 4.5e-125), festive (-4.034, p_adj 4.5e-125), robustmpc (-3.073, p_adj 1.8e-103), pensieve_v12 (-0.959, p_adj 1.3e-20), pensieve_ctrl13 (-0.708, p_adj 7.8e-14)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.061, p_adj 3.3e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.402, p_adj 0.0018), festive (-0.570, p_adj 0.0018)


### all / ff13_ft02_cz15
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.492 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.519 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.236 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.698, p_adj 5.2e-05)
* B stall_events worse vs robustmpc (-0.065, p_adj 0.005)
* B any_stall worse vs robustmpc (-0.033, p_adj 0.03)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.082, p_adj 0.00016), bba0 (-0.542, p_adj 1.5e-38)
* C (trade-off) switches worse vs dashjs_throughput (-3.460, p_adj 4.7e-98), hlsjs (-8.075, p_adj 3.9e-133), festive (-6.900, p_adj 4.2e-139), robustmpc (-3.151, p_adj 5.1e-71), pensieve_v12 (-1.794, p_adj 1.5e-31), pensieve_ctrl13 (-1.536, p_adj 1.2e-25)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.190, p_adj 1.3e-101), hlsjs (-0.426, p_adj 1.8e-132), festive (-0.514, p_adj 7.9e-144), robustmpc (-0.201, p_adj 6.6e-91), pensieve_v12 (-0.183, p_adj 1.4e-75), pensieve_ctrl13 (-0.169, p_adj 3.9e-61)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.151, p_adj 3.7e-76), hlsjs (-3.601, p_adj 4.8e-123), festive (-3.512, p_adj 4.8e-123), robustmpc (-2.551, p_adj 3.2e-94), pensieve_v12 (-0.437, p_adj 1.2e-07), pensieve_ctrl13 (-0.185, p_adj 0.00053)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.531, p_adj 0.00076), festive (-0.427, p_adj 0.02)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.041, p_adj 0.0015), festive (-0.096, p_adj 7.7e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.569, p_adj 5.7e-08), festive (-0.737, p_adj 1.3e-05)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| x_sf2_ff15_st02 | 1 | 0 | 4 | no |
| ff13_ft02 | 1 | 0 | 7 | no |
| ff13_ft1 | 1 | 0 | 7 | no |
| ff15_ft02 | 1 | 0 | 7 | no |
| ff13_ft02_s0 | 1 | 0 | 6 | no |
| ff13_ft02_sf17 | 1 | 0 | 7 | no |
| ff13_ft02_sf25 | 1 | 0 | 8 | no |
| ff13_ft02_ev48 | 3 | 1 | 4 | no |
| ff13_ft02_cz15 | 1 | 0 | 7 | no |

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


### irish4g / x_sf2_ff15_st02
* A1 scenario ireland_4g:train_B: -0.138 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.806, p_adj 0.00047), bola (-0.726, p_adj 0.00047)
* B any_stall worse vs bola (-0.042, p_adj 0.011)
* B longest_stall_s worse vs bola (-0.712, p_adj 1.9e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.188, p_adj 4.7e-12), bba0 (-0.709, p_adj 7.9e-34)
* C (trade-off) switches worse vs dashjs_throughput (-3.593, p_adj 1.6e-72), hlsjs (-8.831, p_adj 1.2e-92), festive (-7.703, p_adj 3.4e-95), robustmpc (-3.446, p_adj 1.3e-55), pensieve_v12 (-2.342, p_adj 2.3e-33), pensieve_ctrl13 (-2.737, p_adj 3.1e-45)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.241, p_adj 9.4e-75), hlsjs (-0.535, p_adj 1.1e-92), festive (-0.632, p_adj 7e-97), robustmpc (-0.256, p_adj 1.1e-73), pensieve_v12 (-0.260, p_adj 2e-68), pensieve_ctrl13 (-0.274, p_adj 5.2e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.156, p_adj 2.1e-53), hlsjs (-3.741, p_adj 8.1e-86), festive (-3.669, p_adj 8.1e-86), robustmpc (-2.673, p_adj 1e-68), pensieve_v12 (-0.793, p_adj 5e-13), pensieve_ctrl13 (-0.878, p_adj 1.5e-14)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.629, p_adj 0.0028)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.117, p_adj 4.2e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.868, p_adj 1.2e-05)


### irish4g / ff13_ft02
* A1 scenario ireland_4g:train_B: -0.277 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.904, p_adj 1.7e-05), bola (-0.824, p_adj 3.2e-05)
* B stall_events worse vs robustmpc (-0.085, p_adj 0.01)
* B any_stall worse vs robustmpc (-0.044, p_adj 0.012), bola (-0.058, p_adj 0.00049)
* B longest_stall_s worse vs robustmpc (-0.047, p_adj 9.7e-19), bola (-0.798, p_adj 4.1e-08)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.151, p_adj 1.6e-09), bba0 (-0.672, p_adj 5e-30)
* C (trade-off) switches worse vs dashjs_throughput (-3.490, p_adj 1e-70), hlsjs (-8.727, p_adj 8.4e-92), festive (-7.600, p_adj 3.7e-95), robustmpc (-3.342, p_adj 2.5e-52), pensieve_v12 (-2.239, p_adj 3.8e-31), pensieve_ctrl13 (-2.634, p_adj 2.5e-43)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.234, p_adj 4.2e-73), hlsjs (-0.527, p_adj 2.3e-92), festive (-0.624, p_adj 7e-97), robustmpc (-0.249, p_adj 1.1e-70), pensieve_v12 (-0.252, p_adj 4.9e-66), pensieve_ctrl13 (-0.266, p_adj 2.3e-67)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.142, p_adj 4.9e-53), hlsjs (-3.727, p_adj 2.8e-85), festive (-3.656, p_adj 2.8e-85), robustmpc (-2.659, p_adj 1.1e-67), pensieve_v12 (-0.780, p_adj 1.2e-12), pensieve_ctrl13 (-0.864, p_adj 2.9e-14)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.726, p_adj 0.00036)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.132, p_adj 8.7e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.953, p_adj 7.5e-07)


### irish4g / ff13_ft1
* A1 scenario ireland_4g:train_B: -0.284 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.857, p_adj 6.1e-05), bola (-0.777, p_adj 0.00012)
* B stall_events worse vs robustmpc (-0.078, p_adj 0.021)
* B any_stall worse vs robustmpc (-0.039, p_adj 0.026), bola (-0.053, p_adj 0.0015)
* B longest_stall_s worse vs robustmpc (-0.008, p_adj 3e-20), bola (-0.759, p_adj 2.4e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.167, p_adj 1.6e-10), bba0 (-0.688, p_adj 2e-31)
* C (trade-off) switches worse vs dashjs_throughput (-3.508, p_adj 3e-71), hlsjs (-8.746, p_adj 8e-92), festive (-7.619, p_adj 3.6e-95), robustmpc (-3.361, p_adj 3.2e-53), pensieve_v12 (-2.258, p_adj 1.6e-31), pensieve_ctrl13 (-2.653, p_adj 1.7e-43)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.234, p_adj 4.8e-73), hlsjs (-0.527, p_adj 2.3e-92), festive (-0.624, p_adj 7e-97), robustmpc (-0.248, p_adj 1.4e-71), pensieve_v12 (-0.252, p_adj 3.7e-66), pensieve_ctrl13 (-0.266, p_adj 1.6e-67)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.114, p_adj 5e-52), hlsjs (-3.698, p_adj 5.9e-85), festive (-3.627, p_adj 5.9e-85), robustmpc (-2.631, p_adj 2.7e-67), pensieve_v12 (-0.751, p_adj 2.8e-12), pensieve_ctrl13 (-0.836, p_adj 6.5e-14)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.680, p_adj 0.00096)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.127, p_adj 3.2e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.915, p_adj 2.8e-06)


### irish4g / ff15_ft02
* A1 scenario ireland_4g:train_B: -0.138 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.855, p_adj 0.00011), bola (-0.775, p_adj 0.00011)
* B stall_events worse vs robustmpc (-0.073, p_adj 0.033)
* B any_stall worse vs robustmpc (-0.034, p_adj 0.05), bola (-0.047, p_adj 0.004)
* B longest_stall_s worse vs robustmpc (-0.002, p_adj 2e-20), bola (-0.753, p_adj 2.8e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.175, p_adj 2.7e-11), bba0 (-0.696, p_adj 1.8e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.575, p_adj 2.5e-72), hlsjs (-8.812, p_adj 1.2e-92), festive (-7.685, p_adj 3.4e-95), robustmpc (-3.427, p_adj 3.7e-55), pensieve_v12 (-2.324, p_adj 3.7e-33), pensieve_ctrl13 (-2.719, p_adj 3.3e-45)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.241, p_adj 1.6e-74), hlsjs (-0.534, p_adj 1.1e-92), festive (-0.631, p_adj 7e-97), robustmpc (-0.256, p_adj 3.4e-73), pensieve_v12 (-0.259, p_adj 4e-68), pensieve_ctrl13 (-0.273, p_adj 1.3e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.171, p_adj 4.4e-54), hlsjs (-3.756, p_adj 3.8e-86), festive (-3.685, p_adj 3.8e-86), robustmpc (-2.688, p_adj 5.4e-69), pensieve_v12 (-0.808, p_adj 3.1e-13), pensieve_ctrl13 (-0.893, p_adj 9.3e-15)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.678, p_adj 0.001)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.122, p_adj 7.9e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.909, p_adj 3e-06)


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


### irish4g / ff13_ft02_sf17
* A1 scenario ireland_4g:train_B: -0.272 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.869, p_adj 5e-05), bola (-0.789, p_adj 0.00013)
* B stall_events worse vs robustmpc (-0.083, p_adj 0.011)
* B any_stall worse vs robustmpc (-0.044, p_adj 0.011), bola (-0.058, p_adj 0.00042)
* B longest_stall_s worse vs robustmpc (-0.033, p_adj 1.2e-19), bola (-0.784, p_adj 1.2e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.158, p_adj 8.7e-11), bba0 (-0.680, p_adj 2.1e-30)
* C (trade-off) switches worse vs dashjs_throughput (-3.490, p_adj 1.5e-70), hlsjs (-8.727, p_adj 8.4e-92), festive (-7.600, p_adj 3.2e-95), robustmpc (-3.342, p_adj 4.5e-52), pensieve_v12 (-2.239, p_adj 9.7e-32), pensieve_ctrl13 (-2.634, p_adj 8.1e-43)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.232, p_adj 7.3e-73), hlsjs (-0.525, p_adj 2.2e-92), festive (-0.623, p_adj 7e-97), robustmpc (-0.247, p_adj 1.9e-70), pensieve_v12 (-0.251, p_adj 8.2e-66), pensieve_ctrl13 (-0.265, p_adj 5.6e-67)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.127, p_adj 1.1e-52), hlsjs (-3.712, p_adj 5.1e-85), festive (-3.641, p_adj 5.1e-85), robustmpc (-2.644, p_adj 5.8e-67), pensieve_v12 (-0.764, p_adj 1.6e-12), pensieve_ctrl13 (-0.849, p_adj 9.8e-14)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.692, p_adj 0.0013)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.132, p_adj 8.7e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.939, p_adj 1.4e-06)


### irish4g / ff13_ft02_sf25
* A1 scenario ireland_4g:train_B: -0.257 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.964, p_adj 1.2e-06), bola (-0.885, p_adj 2.4e-06)
* B stall_events worse vs robustmpc (-0.105, p_adj 0.0011), bola (-0.047, p_adj 0.038)
* B any_stall worse vs robustmpc (-0.051, p_adj 0.0039), bola (-0.064, p_adj 0.00012)
* B longest_stall_s worse vs robustmpc (-0.061, p_adj 6.8e-18), bola (-0.812, p_adj 2.2e-08)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.132, p_adj 8.6e-07), bba0 (-0.654, p_adj 3.3e-29)
* C (trade-off) switches worse vs dashjs_throughput (-3.578, p_adj 4.8e-70), hlsjs (-8.815, p_adj 1.2e-91), festive (-7.688, p_adj 4.9e-95), robustmpc (-3.431, p_adj 4.1e-53), pensieve_v12 (-2.327, p_adj 6.3e-32), pensieve_ctrl13 (-2.722, p_adj 3.3e-45)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.241, p_adj 2.8e-74), hlsjs (-0.534, p_adj 2e-92), festive (-0.632, p_adj 5e-97), robustmpc (-0.256, p_adj 8e-72), pensieve_v12 (-0.260, p_adj 3.4e-67), pensieve_ctrl13 (-0.274, p_adj 5.8e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.193, p_adj 6.2e-54), hlsjs (-3.778, p_adj 1.5e-85), festive (-3.707, p_adj 1.5e-85), robustmpc (-2.710, p_adj 6.8e-68), pensieve_v12 (-0.831, p_adj 9.7e-14), pensieve_ctrl13 (-0.915, p_adj 2.6e-15)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.787, p_adj 5.1e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.139, p_adj 1.5e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.968, p_adj 3.6e-07)


### irish4g / ff13_ft02_ev48
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.067
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario ireland_4g:train_B: 0.318 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.016, p_adj 0.023)
* B rebuffer_s worse vs robustmpc (-0.648, p_adj 0.0092), bola (-0.568, p_adj 0.0047)
* B any_stall worse vs bola (-0.041, p_adj 0.015)
* B longest_stall_s worse vs bola (-0.679, p_adj 3.2e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.214, p_adj 5.4e-16), bba0 (-0.735, p_adj 1.9e-34)
* C (trade-off) switches worse vs dashjs_throughput (-3.925, p_adj 5.5e-74), hlsjs (-9.163, p_adj 6.9e-92), festive (-8.036, p_adj 1.1e-95), robustmpc (-3.778, p_adj 2.5e-58), pensieve_v12 (-2.675, p_adj 1e-37), pensieve_ctrl13 (-3.069, p_adj 6.6e-51)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.245, p_adj 1.5e-74), hlsjs (-0.539, p_adj 1.9e-92), festive (-0.636, p_adj 4.8e-97), robustmpc (-0.260, p_adj 3e-74), pensieve_v12 (-0.264, p_adj 6.7e-68), pensieve_ctrl13 (-0.278, p_adj 3.4e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.400, p_adj 7.4e-57), hlsjs (-3.985, p_adj 7.7e-86), festive (-3.914, p_adj 7.7e-86), robustmpc (-2.917, p_adj 6.7e-69), pensieve_v12 (-1.037, p_adj 8.7e-17), pensieve_ctrl13 (-1.122, p_adj 7.2e-20)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.470, p_adj 0.01)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.115, p_adj 2.7e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.834, p_adj 3e-05)


### irish4g / ff13_ft02_cz15
* A1 scenario ireland_4g:train_B: -0.236 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.935, p_adj 3.7e-06), bola (-0.856, p_adj 4e-06)
* B stall_events worse vs robustmpc (-0.097, p_adj 0.0022)
* B any_stall worse vs robustmpc (-0.053, p_adj 0.0025), bola (-0.066, p_adj 7.1e-05)
* B longest_stall_s worse vs robustmpc (-0.084, p_adj 2.7e-17), bola (-0.835, p_adj 3.4e-09)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.110, p_adj 5.7e-06), bba0 (-0.631, p_adj 2.6e-27)
* C (trade-off) switches worse vs dashjs_throughput (-3.271, p_adj 6.3e-66), hlsjs (-8.508, p_adj 1.2e-91), festive (-7.381, p_adj 4.4e-95), robustmpc (-3.124, p_adj 3.5e-48), pensieve_v12 (-2.020, p_adj 1.1e-26), pensieve_ctrl13 (-2.415, p_adj 4.4e-39)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.222, p_adj 2.7e-70), hlsjs (-0.515, p_adj 2.3e-92), festive (-0.613, p_adj 4.9e-97), robustmpc (-0.237, p_adj 1.2e-67), pensieve_v12 (-0.240, p_adj 1.9e-64), pensieve_ctrl13 (-0.254, p_adj 6.1e-66)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.012, p_adj 9.8e-49), hlsjs (-3.597, p_adj 4.7e-85), festive (-3.525, p_adj 4.7e-85), robustmpc (-2.529, p_adj 9.2e-65), pensieve_v12 (-0.649, p_adj 5.8e-10), pensieve_ctrl13 (-0.734, p_adj 3.4e-11)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.758, p_adj 0.00015)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.141, p_adj 6.2e-13)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.991, p_adj 1.7e-07)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| x_sf2_ff15_st02 | 7 | 0 | 0 | no |
| ff13_ft02 | 5 | 0 | 0 | no |
| ff13_ft1 | 7 | 0 | 0 | no |
| ff15_ft02 | 6 | 0 | 0 | no |
| ff13_ft02_s0 | 5 | 0 | 0 | no |
| ff13_ft02_sf17 | 5 | 0 | 0 | no |
| ff13_ft02_sf25 | 5 | 0 | 0 | no |
| ff13_ft02_ev48 | 10 | 0 | 0 | no |
| ff13_ft02_cz15 | 5 | 0 | 0 | no |

### v3pool / E
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.762 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.083, p_adj 0.0011), pensieve_ctrl13 (-0.052, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.130, p_adj 7.2e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.713, p_adj 2.7e-30), dashjs_dynamic (-1.131, p_adj 0.0022), hlsjs (-7.059, p_adj 2.3e-40), festive (-5.785, p_adj 6.8e-43), robustmpc (-3.076, p_adj 1.6e-21), pensieve_v12 (-1.201, p_adj 4.6e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 3.5e-34), hlsjs (-0.248, p_adj 2e-41), festive (-0.318, p_adj 8e-48), robustmpc (-0.135, p_adj 1.4e-24), pensieve_v12 (-0.072, p_adj 9.3e-17)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.405, p_adj 1.4e-27), hlsjs (-3.578, p_adj 1.5e-38), festive (-3.453, p_adj 1.8e-38), robustmpc (-2.564, p_adj 1.6e-30)


### v3pool / x_sf2_ff15_st02
* A1 mean easy vs hlsjs: tie (+1.433, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.754 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.415, p_adj 1.4e-18)
* C (trade-off) switches worse vs dashjs_throughput (-4.090, p_adj 6e-36), dashjs_dynamic (-1.509, p_adj 4.8e-05), hlsjs (-7.436, p_adj 5.9e-43), festive (-6.163, p_adj 3.3e-45), robustmpc (-3.453, p_adj 8.1e-27), pensieve_v12 (-1.578, p_adj 6.4e-09)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.145, p_adj 2.6e-37), hlsjs (-0.261, p_adj 1.5e-42), festive (-0.331, p_adj 5.5e-48), robustmpc (-0.148, p_adj 2.5e-29), pensieve_v12 (-0.085, p_adj 3.1e-17), pensieve_ctrl13 (-0.013, p_adj 0.0011)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.571, p_adj 9.1e-31), dashjs_dynamic (-0.457, p_adj 0.038), hlsjs (-3.744, p_adj 5.6e-40), festive (-3.619, p_adj 5.6e-40), robustmpc (-2.730, p_adj 5e-32)


### v3pool / ff13_ft02
* A1 mean easy vs hlsjs: tie (+1.444, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.370 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.378, p_adj 5.9e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.965, p_adj 1.6e-34), dashjs_dynamic (-1.384, p_adj 0.00024), hlsjs (-7.311, p_adj 2.5e-42), festive (-6.038, p_adj 9.2e-45), robustmpc (-3.329, p_adj 3.1e-25), pensieve_v12 (-1.453, p_adj 1.1e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.134, p_adj 4.2e-37), hlsjs (-0.251, p_adj 1.1e-41), festive (-0.321, p_adj 5.5e-48), robustmpc (-0.138, p_adj 1.6e-27), pensieve_v12 (-0.075, p_adj 1.8e-16), pensieve_ctrl13 (-0.002, p_adj 0.0014)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.529, p_adj 7.1e-30), hlsjs (-3.702, p_adj 2e-39), festive (-3.578, p_adj 2e-39), robustmpc (-2.689, p_adj 1.8e-31)


### v3pool / ff13_ft1
* A1 mean easy vs hlsjs: tie (+1.433, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.440 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.067 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.403, p_adj 3.4e-18)
* C (trade-off) switches worse vs dashjs_throughput (-4.031, p_adj 2.8e-35), dashjs_dynamic (-1.450, p_adj 0.00011), hlsjs (-7.377, p_adj 1.1e-42), festive (-6.104, p_adj 6.3e-45), robustmpc (-3.394, p_adj 3e-26), pensieve_v12 (-1.519, p_adj 2e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.138, p_adj 2.2e-36), hlsjs (-0.255, p_adj 7.3e-42), festive (-0.325, p_adj 5.5e-48), robustmpc (-0.142, p_adj 4.3e-28), pensieve_v12 (-0.079, p_adj 3.7e-17), pensieve_ctrl13 (-0.006, p_adj 0.0011)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.533, p_adj 4.1e-30), dashjs_dynamic (-0.419, p_adj 0.049), hlsjs (-3.706, p_adj 1.9e-39), festive (-3.581, p_adj 1.9e-39), robustmpc (-2.692, p_adj 1.8e-31)


### v3pool / ff15_ft02
* A1 mean easy vs hlsjs: tie (+1.444, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.982 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.393, p_adj 1.2e-16)
* C (trade-off) switches worse vs dashjs_throughput (-4.062, p_adj 1.6e-35), dashjs_dynamic (-1.481, p_adj 7e-05), hlsjs (-7.408, p_adj 8.9e-43), festive (-6.135, p_adj 4.1e-45), robustmpc (-3.426, p_adj 2.4e-26), pensieve_v12 (-1.550, p_adj 1.7e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.144, p_adj 4.6e-38), hlsjs (-0.261, p_adj 1.4e-42), festive (-0.331, p_adj 5.5e-48), robustmpc (-0.148, p_adj 2.4e-29), pensieve_v12 (-0.085, p_adj 2.5e-17), pensieve_ctrl13 (-0.012, p_adj 0.00083)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.578, p_adj 1.3e-30), dashjs_dynamic (-0.464, p_adj 0.037), hlsjs (-3.751, p_adj 7.4e-40), festive (-3.626, p_adj 7.4e-40), robustmpc (-2.737, p_adj 6.2e-32)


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


### v3pool / ff13_ft02_sf17
* A1 mean easy vs hlsjs: tie (+1.444, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.497 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.370 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.385, p_adj 3.5e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.927, p_adj 3e-34), dashjs_dynamic (-1.346, p_adj 0.0003), hlsjs (-7.273, p_adj 3.8e-42), festive (-6.000, p_adj 1.1e-44), robustmpc (-3.291, p_adj 4.7e-25), pensieve_v12 (-1.415, p_adj 1.3e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.132, p_adj 1.6e-36), hlsjs (-0.249, p_adj 1.1e-41), festive (-0.319, p_adj 1.2e-47), robustmpc (-0.136, p_adj 1.3e-26), pensieve_v12 (-0.073, p_adj 2.3e-16), pensieve_ctrl13 (-0.000, p_adj 0.0034)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.474, p_adj 6.6e-29), hlsjs (-3.647, p_adj 4.6e-39), festive (-3.522, p_adj 4.6e-39), robustmpc (-2.633, p_adj 8.3e-31)


### v3pool / ff13_ft02_sf25
* A1 mean easy vs hlsjs: tie (+1.447, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.294, p 0.13)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.370 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.365, p_adj 1.3e-15)
* C (trade-off) switches worse vs dashjs_throughput (-4.014, p_adj 8e-35), dashjs_dynamic (-1.433, p_adj 0.00016), hlsjs (-7.360, p_adj 2.6e-42), festive (-6.087, p_adj 9.9e-45), robustmpc (-3.377, p_adj 1.3e-25), pensieve_v12 (-1.502, p_adj 5.5e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.137, p_adj 2.4e-37), hlsjs (-0.254, p_adj 9.5e-42), festive (-0.324, p_adj 5.5e-48), robustmpc (-0.141, p_adj 1.6e-28), pensieve_v12 (-0.078, p_adj 1.4e-16), pensieve_ctrl13 (-0.005, p_adj 0.00084)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.481, p_adj 4.8e-29), hlsjs (-3.654, p_adj 3.6e-39), festive (-3.529, p_adj 3.6e-39), robustmpc (-2.640, p_adj 1.1e-30)


### v3pool / ff13_ft02_ev48
* A1 mean easy vs hlsjs: tie (+1.396, p 0.058)
* A1 mean easy vs pensieve_v12: tie (+0.266, p 0.058)
* A1 mean easy vs pensieve_ctrl13: tie (+0.243, p 0.28)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.054
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* A1 scenario norway_3g:tram per-session vs bola: won 44/107, median -0.016
* A1 scenario norway_3g:train: -1.486 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.019 vs best competitor -2.003
* A1 scenario belgium_4g:train: 6.996 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.132, p_adj 0.0028), bba0 (-0.468, p_adj 1.6e-21)
* C (trade-off) switches worse vs dashjs_throughput (-5.038, p_adj 4e-39), bola (-1.543, p_adj 0.00027), dashjs_dynamic (-2.457, p_adj 1.7e-08), hlsjs (-8.384, p_adj 3.1e-43), festive (-7.111, p_adj 1.9e-46), robustmpc (-4.401, p_adj 2.8e-33), pensieve_v12 (-2.526, p_adj 1.1e-18), pensieve_ctrl13 (-0.934, p_adj 0.00045)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.156, p_adj 3.5e-38), hlsjs (-0.273, p_adj 1.8e-42), festive (-0.343, p_adj 5e-48), robustmpc (-0.160, p_adj 3.3e-31), pensieve_v12 (-0.097, p_adj 1.7e-19), pensieve_ctrl13 (-0.024, p_adj 3e-05)
* C (trade-off) oscillations worse vs dashjs_throughput (-3.232, p_adj 8.2e-34), bola (-0.931, p_adj 0.0012), dashjs_dynamic (-1.118, p_adj 0.00031), hlsjs (-4.405, p_adj 1.6e-40), festive (-4.280, p_adj 1.6e-40), robustmpc (-3.391, p_adj 7e-36), pensieve_v12 (-0.799, p_adj 1.8e-05)


### v3pool / ff13_ft02_cz15
* A1 mean easy vs hlsjs: tie (+1.444, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.492 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.519 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.362, p_adj 2.2e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.844, p_adj 1.3e-33), dashjs_dynamic (-1.263, p_adj 0.00072), hlsjs (-7.190, p_adj 6e-42), festive (-5.917, p_adj 1.1e-44), robustmpc (-3.208, p_adj 2.6e-24), pensieve_v12 (-1.332, p_adj 7.1e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.126, p_adj 2.9e-36), hlsjs (-0.243, p_adj 1.1e-41), festive (-0.313, p_adj 8.1e-48), robustmpc (-0.130, p_adj 5.8e-26), pensieve_v12 (-0.067, p_adj 5.1e-16)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.436, p_adj 6.7e-29), hlsjs (-3.609, p_adj 2e-39), festive (-3.484, p_adj 2e-39), robustmpc (-2.595, p_adj 6.5e-31)


## Overall: PASS on all three parts

* E: no (none)
* x_sf2_ff15_st02: no (none)
* ff13_ft02: no (none)
* ff13_ft1: no (none)
* ff15_ft02: no (none)
* ff13_ft02_s0: no (none)
* ff13_ft02_sf17: no (none)
* ff13_ft02_sf25: no (none)
* ff13_ft02_ev48: no (none)
* ff13_ft02_cz15: no (none)
