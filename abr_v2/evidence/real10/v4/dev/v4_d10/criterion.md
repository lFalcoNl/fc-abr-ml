# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d10/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| t1 | 5 | 1 | 4 | no |
| t15 | 11 | 2 | 4 | no |
| t2 | 23 | 7 | 3 | no |
| t15_s0 | 11 | 3 | 4 | no |
| t15_fas | 12 | 3 | 3 | no |
| t15_s0_fas | 11 | 3 | 3 | no |
| t15_ff1 | 12 | 2 | 1 | no |
| t15_sf15 | 15 | 3 | 4 | no |
| t2_fas | 23 | 7 | 1 | no |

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


### all / t1
* A1 scenario norway_3g:train: -1.492 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.409 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.077 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.536 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.023, p_adj 0.011)
* B rebuffer_s worse vs robustmpc (-1.070, p_adj 1.8e-10)
* B stall_events worse vs robustmpc (-0.150, p_adj 1.5e-08)
* B any_stall worse vs robustmpc (-0.083, p_adj 4.4e-07)
* B longest_stall_s worse vs robustmpc (-0.202, p_adj 4.4e-20)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.370, p_adj 3.6e-20)
* C (trade-off) switches worse vs dashjs_throughput (-3.480, p_adj 2.1e-94), hlsjs (-8.096, p_adj 2.5e-131), festive (-6.920, p_adj 4.9e-138), robustmpc (-3.172, p_adj 1.2e-68), pensieve_v12 (-1.815, p_adj 2.9e-32), pensieve_ctrl13 (-1.556, p_adj 7e-26)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.201, p_adj 5.4e-96), hlsjs (-0.437, p_adj 1e-130), festive (-0.525, p_adj 1.6e-143), robustmpc (-0.213, p_adj 3.1e-85), pensieve_v12 (-0.194, p_adj 2.2e-77), pensieve_ctrl13 (-0.180, p_adj 6.7e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.163, p_adj 1.2e-74), hlsjs (-3.612, p_adj 2.8e-121), festive (-3.523, p_adj 2.7e-121), robustmpc (-2.562, p_adj 2.3e-94), pensieve_v12 (-0.448, p_adj 1.2e-07), pensieve_ctrl13 (-0.197, p_adj 0.00035)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.903, p_adj 9.9e-10), festive (-0.799, p_adj 1.6e-05)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.084, p_adj 0.0002), festive (-0.010, p_adj 0.039)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.091, p_adj 8.4e-10), dashjs_dynamic (-0.051, p_adj 0.00064), festive (-0.146, p_adj 1.8e-17)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.827, p_adj 8.2e-14), festive (-0.996, p_adj 5.2e-09)


### all / t15
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* A1 scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.217
* A1 scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* A1 scenario ireland_4g:train_B per-session vs bola: won 6/18, median -0.214
* A1 scenario norway_3g:train: -1.505 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.287 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.149 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.551 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.792 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.206 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.522 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.096, p_adj 5.5e-28), dashjs_dynamic (-0.081, p_adj 2.3e-25)
* B rebuffer_s worse vs robustmpc (-0.805, p_adj 7.1e-06)
* B stall_events worse vs robustmpc (-0.090, p_adj 0.00033)
* B any_stall worse vs robustmpc (-0.053, p_adj 0.0011)
* B longest_stall_s worse vs robustmpc (-0.087, p_adj 1.6e-25)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.170, p_adj 3.8e-20), bba0 (-0.630, p_adj 7.8e-34)
* C (trade-off) switches worse vs dashjs_throughput (-2.168, p_adj 7.6e-51), hlsjs (-6.784, p_adj 1.3e-129), festive (-5.609, p_adj 4.5e-132), robustmpc (-1.860, p_adj 2.6e-32), pensieve_v12 (-0.503, p_adj 5.7e-05), pensieve_ctrl13 (-0.245, p_adj 0.013)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.127, p_adj 2.3e-51), hlsjs (-0.362, p_adj 4.3e-129), festive (-0.451, p_adj 4.1e-142), robustmpc (-0.138, p_adj 8.4e-52), pensieve_v12 (-0.120, p_adj 8.5e-51), pensieve_ctrl13 (-0.105, p_adj 1.1e-39)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.306, p_adj 8.9e-39), hlsjs (-2.755, p_adj 3.3e-112), festive (-2.667, p_adj 9.5e-113), robustmpc (-1.705, p_adj 3.1e-62)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.638, p_adj 7.2e-05), festive (-0.534, p_adj 0.0066)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.061, p_adj 6.4e-05), festive (-0.116, p_adj 1.5e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.712, p_adj 2.6e-08), festive (-0.881, p_adj 1.4e-05)


### all / t2
* A1 mean easy vs bba0: tie (+0.230, p 0.44)
* A1 per-session easy vs bba0: won 25/37, median +0.327, p 0.18
* A1 mean hard vs bola: tie (+0.198, p 0.1)
* A1 per-session hard vs bola: won 158/335, median -0.039, p 0.97
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.343
* A1 scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.555
* A1 scenario ireland_4g:bus_A per-session vs robustmpc: won 8/17, median -0.068
* A1 scenario ireland_4g:static_A per-session vs bola: won 15/50, median -0.134
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 23/50, median -0.017
* A1 scenario ireland_4g:train_B per-session vs bola: won 5/18, median -0.257
* A1 scenario ireland_4g:pedestrian_A per-session vs bola: won 54/114, median -0.081
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.017
* A1 scenario norway_3g:train: -1.521 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.008 vs best competitor -2.003
* A1 scenario belgium_4g:bicycle: 11.057 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 12.448 vs best competitor 12.498
* A1 scenario belgium_4g:train: 7.583 vs best competitor 8.808
* A1 scenario ireland_4g:pedestrian_B: 8.872 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.084 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.527 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: -0.233 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.689 vs best competitor -5.340
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.064, p_adj 0.0075)
* A2 log_qoe worse vs dashjs_throughput (-0.041, p_adj 9.1e-10), bola (-0.061, p_adj 2.5e-06)
* A2 p1203_o46 worse vs dashjs_throughput (-0.220, p_adj 4.2e-57), bola (-0.145, p_adj 1.1e-25), dashjs_dynamic (-0.206, p_adj 1.7e-54), robustmpc (-0.083, p_adj 1e-14)
* B rebuffer_s worse vs robustmpc (-0.389, p_adj 0.015)
* B stall_events worse vs robustmpc (-0.060, p_adj 0.017)
* B any_stall worse vs robustmpc (-0.035, p_adj 0.034)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.556, p_adj 6.2e-57), dashjs_dynamic (-0.189, p_adj 8.6e-10), bba0 (-1.016, p_adj 9.9e-53), pensieve_ctrl13 (-0.164, p_adj 0.0036)
* C (trade-off) switches worse vs dashjs_throughput (-1.144, p_adj 3.2e-12), hlsjs (-5.760, p_adj 2.3e-124), festive (-4.585, p_adj 4.9e-115), robustmpc (-0.836, p_adj 4.2e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.064, p_adj 5.2e-14), hlsjs (-0.299, p_adj 6.9e-124), festive (-0.387, p_adj 2.4e-132), robustmpc (-0.075, p_adj 2.8e-13), pensieve_v12 (-0.057, p_adj 5.4e-13), pensieve_ctrl13 (-0.042, p_adj 1.7e-08)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.811, p_adj 5.7e-14), hlsjs (-2.261, p_adj 2.5e-97), festive (-2.172, p_adj 2.5e-97), robustmpc (-1.210, p_adj 2.2e-32)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.043, p_adj 0.0053), festive (-0.098, p_adj 1e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.400, p_adj 0.00018), festive (-0.569, p_adj 0.00033)


### all / t15_s0
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* A1 scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.302
* A1 scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* A1 scenario ireland_4g:train_B per-session vs bola: won 6/18, median -0.251
* A1 scenario norway_3g:train: -1.508 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.287 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.149 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.475 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.792 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.169 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.466 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.101, p_adj 3.1e-30), bola (-0.026, p_adj 0.034), dashjs_dynamic (-0.087, p_adj 2.9e-27)
* B rebuffer_s worse vs robustmpc (-0.666, p_adj 1.9e-05)
* B stall_events worse vs robustmpc (-0.085, p_adj 0.00053)
* B any_stall worse vs robustmpc (-0.053, p_adj 0.0011)
* B longest_stall_s worse vs robustmpc (-0.012, p_adj 8.4e-27)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.184, p_adj 1.1e-21), bba0 (-0.644, p_adj 1e-34)
* C (trade-off) switches worse vs dashjs_throughput (-2.276, p_adj 8.3e-55), hlsjs (-6.892, p_adj 1.2e-129), festive (-5.717, p_adj 3.8e-132), robustmpc (-1.968, p_adj 2e-35), pensieve_v12 (-0.611, p_adj 1.5e-06), pensieve_ctrl13 (-0.353, p_adj 0.00092)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.132, p_adj 3.4e-53), hlsjs (-0.367, p_adj 4.2e-129), festive (-0.456, p_adj 4.1e-142), robustmpc (-0.143, p_adj 3.4e-53), pensieve_v12 (-0.125, p_adj 2.7e-54), pensieve_ctrl13 (-0.111, p_adj 1.3e-41)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.374, p_adj 2.3e-41), hlsjs (-2.824, p_adj 2.3e-112), festive (-2.735, p_adj 3.2e-113), robustmpc (-1.774, p_adj 8.1e-65)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.499, p_adj 0.00017), festive (-0.395, p_adj 0.01)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.061, p_adj 6.4e-05), festive (-0.116, p_adj 1.5e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.637, p_adj 7.4e-08), festive (-0.806, p_adj 9.9e-06)


### all / t15_fas
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* A1 scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.347
* A1 scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.214
* A1 scenario norway_3g:train: -1.436 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.005 vs best competitor -2.003
* A1 scenario belgium_4g:bicycle: 11.402 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.098 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.653 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.784 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.474 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.486 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.099, p_adj 8.6e-30), bola (-0.024, p_adj 0.023), dashjs_dynamic (-0.085, p_adj 1.3e-27)
* B rebuffer_s worse vs robustmpc (-0.607, p_adj 0.0027)
* B stall_events worse vs robustmpc (-0.055, p_adj 0.013)
* B any_stall worse vs robustmpc (-0.053, p_adj 0.0011)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.264, p_adj 1.8e-32), bba0 (-0.724, p_adj 6.3e-42)
* C (trade-off) switches worse vs dashjs_throughput (-1.994, p_adj 6.2e-45), hlsjs (-6.610, p_adj 1.5e-129), festive (-5.435, p_adj 2.2e-131), robustmpc (-1.686, p_adj 4.9e-28), pensieve_v12 (-0.329, p_adj 0.0053)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.111, p_adj 1.5e-44), hlsjs (-0.346, p_adj 6.6e-129), festive (-0.435, p_adj 4.3e-142), robustmpc (-0.122, p_adj 3.6e-47), pensieve_v12 (-0.104, p_adj 1.4e-43), pensieve_ctrl13 (-0.090, p_adj 2e-30)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.217, p_adj 4.1e-35), hlsjs (-2.667, p_adj 3e-112), festive (-2.578, p_adj 8.7e-113), robustmpc (-1.617, p_adj 4.4e-60)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.440, p_adj 0.0064), festive (-0.336, p_adj 0.044)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.061, p_adj 6.4e-05), festive (-0.116, p_adj 1.5e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.568, p_adj 5.9e-06), festive (-0.737, p_adj 0.00015)


### all / t15_s0_fas
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* A1 scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.378
* A1 scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.214
* A1 scenario norway_3g:train: -1.441 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.007 vs best competitor -2.003
* A1 scenario belgium_4g:train: 8.075 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.529 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.784 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.391 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.510 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.108, p_adj 3.5e-32), bola (-0.032, p_adj 0.0019), dashjs_dynamic (-0.093, p_adj 7.4e-30)
* B rebuffer_s worse vs robustmpc (-0.368, p_adj 0.0077)
* B stall_events worse vs robustmpc (-0.048, p_adj 0.029)
* B any_stall worse vs robustmpc (-0.053, p_adj 0.0011)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.300, p_adj 1.5e-35), bba0 (-0.760, p_adj 6.9e-45)
* C (trade-off) switches worse vs dashjs_throughput (-2.229, p_adj 1.6e-53), hlsjs (-6.844, p_adj 1e-129), festive (-5.669, p_adj 7.3e-132), robustmpc (-1.920, p_adj 7.6e-35), pensieve_v12 (-0.563, p_adj 1.5e-05), pensieve_ctrl13 (-0.305, p_adj 0.0052)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.124, p_adj 6.7e-48), hlsjs (-0.359, p_adj 6.2e-129), festive (-0.447, p_adj 4.2e-142), robustmpc (-0.135, p_adj 1.2e-50), pensieve_v12 (-0.117, p_adj 4.1e-47), pensieve_ctrl13 (-0.102, p_adj 2.5e-33)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.394, p_adj 2.3e-42), hlsjs (-2.843, p_adj 3.7e-113), festive (-2.754, p_adj 1.5e-113), robustmpc (-1.793, p_adj 3.7e-66)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.201, p_adj 0.027)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.061, p_adj 6.4e-05), festive (-0.116, p_adj 1.5e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.419, p_adj 6e-05), festive (-0.588, p_adj 0.00054)


### all / t15_ff1
* A1 mean easy vs bba0: tie (+0.359, p 0.087)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.116
* A1 scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.302
* A1 scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* A1 scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.214
* A1 scenario norway_3g:train: -1.505 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.160 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.778 vs best competitor 8.808
* A1 scenario ireland_4g:pedestrian_B: 9.093 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.626 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.790 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.352 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.085, p_adj 4.6e-26), dashjs_dynamic (-0.071, p_adj 1.9e-24)
* B rebuffer_s worse vs robustmpc (-0.484, p_adj 0.024)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.385, p_adj 6.4e-59), dashjs_dynamic (-0.018, p_adj 0.00049), bba0 (-0.845, p_adj 5.7e-56)
* C (trade-off) switches worse vs dashjs_throughput (-2.053, p_adj 7.8e-46), hlsjs (-6.669, p_adj 6.6e-131), festive (-5.494, p_adj 1.8e-132), robustmpc (-1.745, p_adj 9.9e-29), pensieve_v12 (-0.388, p_adj 0.0011)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.107, p_adj 1.9e-43), hlsjs (-0.343, p_adj 1.2e-131), festive (-0.431, p_adj 4.2e-142), robustmpc (-0.119, p_adj 6.7e-48), pensieve_v12 (-0.100, p_adj 1.9e-43), pensieve_ctrl13 (-0.086, p_adj 6.7e-29)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.256, p_adj 2.1e-36), hlsjs (-2.705, p_adj 1.6e-114), festive (-2.617, p_adj 6.5e-115), robustmpc (-1.655, p_adj 1.1e-59)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.080, p_adj 7.6e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.458, p_adj 0.00033), festive (-0.627, p_adj 0.0024)


### all / t15_sf15
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.161
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.012
* A1 scenario norway_3g:ferry per-session vs bola: won 10/21, median -0.014
* A1 scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.261
* A1 scenario ireland_4g:static_A per-session vs bola: won 16/50, median -0.150
* A1 scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.197
* A1 scenario norway_3g:train: -1.582 vs best competitor -1.244
* A1 scenario norway_3g:car: 0.404 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.287 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.149 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.523 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.736 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.237 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.519 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.106, p_adj 6.9e-35), bola (-0.031, p_adj 0.00045), dashjs_dynamic (-0.092, p_adj 2.5e-32)
* B rebuffer_s worse vs robustmpc (-0.730, p_adj 0.00041)
* B stall_events worse vs robustmpc (-0.078, p_adj 0.0016)
* B any_stall worse vs robustmpc (-0.043, p_adj 0.0076)
* B longest_stall_s worse vs robustmpc (-0.027, p_adj 1.1e-28)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.211, p_adj 9.8e-28), bba0 (-0.672, p_adj 5.1e-36)
* C (trade-off) switches worse vs dashjs_throughput (-1.932, p_adj 5.1e-44), hlsjs (-6.547, p_adj 2e-129), festive (-5.372, p_adj 2e-129), robustmpc (-1.623, p_adj 1.2e-26), pensieve_v12 (-0.266, p_adj 0.016)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.119, p_adj 2.1e-43), hlsjs (-0.354, p_adj 3.1e-128), festive (-0.443, p_adj 1.5e-141), robustmpc (-0.130, p_adj 1.1e-44), pensieve_v12 (-0.112, p_adj 2.1e-46), pensieve_ctrl13 (-0.097, p_adj 2.3e-32)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.125, p_adj 4.1e-31), hlsjs (-2.575, p_adj 8.4e-109), festive (-2.486, p_adj 1.2e-109), robustmpc (-1.524, p_adj 6.1e-55)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.562, p_adj 0.00093), festive (-0.459, p_adj 0.026)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.051, p_adj 0.00093), festive (-0.106, p_adj 6.8e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.652, p_adj 1.5e-06), festive (-0.821, p_adj 7e-05)


### all / t2_fas
* A1 mean easy vs bba0: tie (+0.182, p 0.55)
* A1 per-session easy vs bba0: won 24/37, median +0.265, p 0.28
* A1 mean hard vs bola: tie (+0.217, p 0.072)
* A1 per-session hard vs bola: won 150/335, median -0.071, p 0.75
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.080
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.449
* A1 scenario ireland_4g:car_A per-session vs bola: won 117/236, median -0.052
* A1 scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.555
* A1 scenario ireland_4g:static_A per-session vs bola: won 15/50, median -0.134
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 23/50, median -0.017
* A1 scenario ireland_4g:train_B per-session vs bola: won 6/18, median -0.231
* A1 scenario ireland_4g:pedestrian_A per-session vs bola: won 51/114, median -0.134
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.035
* A1 scenario norway_3g:train: -1.456 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.030 vs best competitor -2.003
* A1 scenario belgium_4g:bicycle: 10.984 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 12.456 vs best competitor 12.498
* A1 scenario belgium_4g:train: 7.476 vs best competitor 8.808
* A1 scenario ireland_4g:pedestrian_B: 8.774 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.127 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.519 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.195 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.616 vs best competitor -5.340
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.183, p_adj 6.5e-07)
* A2 log_qoe worse vs dashjs_throughput (-0.059, p_adj 4.9e-14), bola (-0.079, p_adj 7.3e-11)
* A2 p1203_o46 worse vs dashjs_throughput (-0.238, p_adj 1.9e-61), bola (-0.163, p_adj 2.5e-30), dashjs_dynamic (-0.224, p_adj 2.5e-58), robustmpc (-0.102, p_adj 5.5e-22)
* B any_stall worse vs robustmpc (-0.035, p_adj 0.034)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.720, p_adj 1.4e-69), dashjs_dynamic (-0.353, p_adj 8.6e-24), bba0 (-1.180, p_adj 1.4e-64), pensieve_v12 (-0.057, p_adj 1.7e-11)
* C (trade-off) switches worse vs dashjs_throughput (-0.891, p_adj 3.2e-07), hlsjs (-5.506, p_adj 5.9e-124), festive (-4.331, p_adj 1.8e-113), robustmpc (-0.582, p_adj 0.012)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.038, p_adj 9.9e-07), hlsjs (-0.273, p_adj 1.2e-123), festive (-0.361, p_adj 6.7e-131), robustmpc (-0.049, p_adj 2.1e-07), pensieve_v12 (-0.031, p_adj 9.9e-07), pensieve_ctrl13 (-0.016, p_adj 0.012)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.711, p_adj 9.2e-11), hlsjs (-2.160, p_adj 1.6e-95), festive (-2.072, p_adj 1.6e-95), robustmpc (-1.110, p_adj 1.3e-28)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.043, p_adj 0.0053), festive (-0.098, p_adj 1e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.227, p_adj 0.0062), festive (-0.395, p_adj 0.0062)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| t1 | 2 | 3 | 8 | no |
| t15 | 10 | 3 | 8 | no |
| t2 | 18 | 9 | 6 | no |
| t15_s0 | 11 | 3 | 8 | no |
| t15_fas | 9 | 3 | 7 | no |
| t15_s0_fas | 9 | 3 | 6 | no |
| t15_ff1 | 9 | 3 | 4 | no |
| t15_sf15 | 11 | 3 | 7 | no |
| t2_fas | 17 | 10 | 5 | no |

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


### irish4g / t1
* A1 scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.536 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.088, p_adj 7.3e-14)
* A2 p1203_o46 worse vs dashjs_throughput (-0.039, p_adj 0.00017), dashjs_dynamic (-0.028, p_adj 0.0018)
* B rebuffer_s worse vs robustmpc (-1.488, p_adj 3.4e-14), bola (-1.409, p_adj 3.4e-14)
* B stall_events worse vs robustmpc (-0.212, p_adj 4.9e-10), bola (-0.154, p_adj 7.1e-08)
* B any_stall worse vs robustmpc (-0.127, p_adj 2e-10), bola (-0.141, p_adj 2.3e-13)
* B longest_stall_s worse vs robustmpc (-0.513, p_adj 1.4e-08), bola (-1.264, p_adj 2e-16)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.413, p_adj 1.6e-12)
* C (trade-off) switches worse vs dashjs_throughput (-3.356, p_adj 3.3e-64), hlsjs (-8.593, p_adj 2.4e-90), festive (-7.466, p_adj 9.2e-95), robustmpc (-3.208, p_adj 2.4e-47), pensieve_v12 (-2.105, p_adj 9.5e-29), pensieve_ctrl13 (-2.500, p_adj 4e-41)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.243, p_adj 2.6e-67), hlsjs (-0.536, p_adj 3.5e-91), festive (-0.633, p_adj 4.7e-97), robustmpc (-0.258, p_adj 3.4e-64), pensieve_v12 (-0.261, p_adj 2.6e-67), pensieve_ctrl13 (-0.275, p_adj 1.3e-71)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.041, p_adj 4e-48), hlsjs (-3.625, p_adj 7.4e-84), festive (-3.554, p_adj 4.6e-84), robustmpc (-2.558, p_adj 3.4e-65), pensieve_v12 (-0.678, p_adj 2.5e-10), pensieve_ctrl13 (-0.763, p_adj 2.9e-12)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-1.311, p_adj 9.9e-10)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.105, p_adj 4e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.085, p_adj 1.2e-05), festive (-0.215, p_adj 1.8e-22)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.419, p_adj 1.9e-12)


### irish4g / t15
* A1 mean easy vs bba0: tie (+0.561, p 0.069)
* A1 per-session easy vs bba0: won 19/26, median +0.592, p 0.082
* A1 mean hard vs bola: tie (+0.260, p 0.091)
* A1 scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.217
* A1 scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* A1 scenario ireland_4g:train_B per-session vs bola: won 6/18, median -0.214
* A1 scenario ireland_4g:bus_A: 2.551 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.792 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.206 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.522 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.136, p_adj 6.4e-34), bola (-0.060, p_adj 1.8e-09), dashjs_dynamic (-0.125, p_adj 5.1e-35)
* B rebuffer_s worse vs robustmpc (-1.096, p_adj 1e-07), bola (-1.016, p_adj 1.1e-07)
* B stall_events worse vs robustmpc (-0.124, p_adj 0.00015), bola (-0.066, p_adj 0.012)
* B any_stall worse vs robustmpc (-0.083, p_adj 1.9e-05), bola (-0.097, p_adj 1.9e-06)
* B longest_stall_s worse vs robustmpc (-0.345, p_adj 1.7e-12), bola (-1.096, p_adj 3.4e-10)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.240, p_adj 3.4e-21), bba0 (-0.762, p_adj 3.1e-25)
* C (trade-off) switches worse vs dashjs_throughput (-1.581, p_adj 1.7e-25), hlsjs (-6.819, p_adj 1.3e-89), festive (-5.692, p_adj 2.5e-90), robustmpc (-1.434, p_adj 1.6e-15), pensieve_v12 (-0.331, p_adj 0.0082), pensieve_ctrl13 (-0.725, p_adj 1.4e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.142, p_adj 5e-31), hlsjs (-0.435, p_adj 3.6e-90), festive (-0.533, p_adj 6.5e-96), robustmpc (-0.157, p_adj 5.8e-36), pensieve_v12 (-0.161, p_adj 2.9e-43), pensieve_ctrl13 (-0.175, p_adj 6.9e-50)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.910, p_adj 1e-17), hlsjs (-2.495, p_adj 1.3e-75), festive (-2.424, p_adj 1.9e-76), robustmpc (-1.427, p_adj 5e-36)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.919, p_adj 2.7e-05)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.017, p_adj 0.041)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.171, p_adj 6e-15)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.251, p_adj 6e-08)


### irish4g / t2
* A1 mean easy vs bba0: tie (+0.032, p 0.93)
* A1 per-session easy vs bba0: won 16/26, median +0.397, p 0.69
* A1 mean hard vs bola: tie (+0.024, p 0.9)
* A1 per-session hard vs bola: won 97/241, median -0.139, p 0.085
* A1 mean hard vs robustmpc: tie (+0.211, p 0.13)
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.343
* A1 scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.555
* A1 scenario ireland_4g:bus_A per-session vs robustmpc: won 8/17, median -0.068
* A1 scenario ireland_4g:static_A per-session vs bola: won 15/50, median -0.134
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 23/50, median -0.017
* A1 scenario ireland_4g:train_B per-session vs bola: won 5/18, median -0.257
* A1 scenario ireland_4g:pedestrian_A per-session vs bola: won 54/114, median -0.081
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.017
* A1 scenario ireland_4g:pedestrian_B: 8.872 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.084 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.527 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: -0.233 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.689 vs best competitor -5.340
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.165, p_adj 1.1e-07)
* A2 log_qoe worse vs dashjs_throughput (-0.067, p_adj 1.3e-13), bola (-0.097, p_adj 3e-09), robustmpc (-0.045, p_adj 0.0066)
* A2 p1203_o46 worse vs dashjs_throughput (-0.298, p_adj 4.1e-61), bola (-0.223, p_adj 7.8e-41), dashjs_dynamic (-0.287, p_adj 2.1e-61), bba0 (-0.167, p_adj 1.6e-10), robustmpc (-0.139, p_adj 1.8e-24)
* B rebuffer_s worse vs robustmpc (-0.543, p_adj 0.00066), bola (-0.463, p_adj 0.00066)
* B stall_events worse vs robustmpc (-0.092, p_adj 0.0082)
* B any_stall worse vs robustmpc (-0.064, p_adj 0.00086), bola (-0.078, p_adj 0.00018)
* B longest_stall_s worse vs bola (-0.667, p_adj 5.3e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.745, p_adj 2.5e-55), dashjs_dynamic (-0.326, p_adj 8.7e-14), bba0 (-1.267, p_adj 1.2e-40)
* C (trade-off) switches worse vs hlsjs (-5.425, p_adj 4e-86), festive (-4.298, p_adj 1.4e-74)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.059, p_adj 2.9e-05), hlsjs (-0.352, p_adj 3.9e-85), festive (-0.450, p_adj 9.6e-88), robustmpc (-0.074, p_adj 5.3e-06), pensieve_v12 (-0.078, p_adj 1e-08), pensieve_ctrl13 (-0.092, p_adj 3.1e-13)
* C (trade-off) oscillations worse vs hlsjs (-1.834, p_adj 1.6e-61), festive (-1.763, p_adj 5.1e-62), robustmpc (-0.766, p_adj 4e-11)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.366, p_adj 0.00088)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.153, p_adj 2.8e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.822, p_adj 2e-06)


### irish4g / t15_s0
* A1 mean easy vs bba0: tie (+0.548, p 0.076)
* A1 per-session easy vs bba0: won 19/26, median +0.592, p 0.082
* A1 mean hard vs bola: tie (+0.256, p 0.094)
* A1 per-session hard vs bola: won 122/241, median +0.018, p 0.051
* A1 scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.302
* A1 scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* A1 scenario ireland_4g:train_B per-session vs bola: won 6/18, median -0.251
* A1 scenario ireland_4g:bus_A: 2.475 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.792 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.169 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.466 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.143, p_adj 9.9e-36), bola (-0.067, p_adj 8.8e-11), dashjs_dynamic (-0.132, p_adj 7.9e-37)
* B rebuffer_s worse vs robustmpc (-0.888, p_adj 4.8e-07), bola (-0.808, p_adj 4.8e-07)
* B stall_events worse vs robustmpc (-0.122, p_adj 0.00018), bola (-0.064, p_adj 0.015)
* B any_stall worse vs robustmpc (-0.083, p_adj 1.9e-05), bola (-0.097, p_adj 1.9e-06)
* B longest_stall_s worse vs robustmpc (-0.204, p_adj 2.5e-13), bola (-0.955, p_adj 1.9e-09)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.257, p_adj 1.1e-22), bba0 (-0.778, p_adj 5.4e-26)
* C (trade-off) switches worse vs dashjs_throughput (-1.712, p_adj 1.2e-28), hlsjs (-6.949, p_adj 1.3e-89), festive (-5.822, p_adj 2.2e-90), robustmpc (-1.564, p_adj 6.1e-18), pensieve_v12 (-0.461, p_adj 0.00059), pensieve_ctrl13 (-0.856, p_adj 1.4e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.147, p_adj 2.3e-32), hlsjs (-0.441, p_adj 3.5e-90), festive (-0.538, p_adj 6.5e-96), robustmpc (-0.162, p_adj 4e-37), pensieve_v12 (-0.166, p_adj 1.6e-45), pensieve_ctrl13 (-0.180, p_adj 2.3e-51)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.993, p_adj 1.2e-19), hlsjs (-2.578, p_adj 9.3e-76), festive (-2.507, p_adj 9.3e-77), robustmpc (-1.510, p_adj 2e-38)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.711, p_adj 5.1e-05)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.015, p_adj 0.043)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.171, p_adj 6e-15)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.111, p_adj 8.3e-08)


### irish4g / t15_fas
* A1 mean easy vs bba0: tie (+0.468, p 0.14)
* A1 per-session easy vs bba0: won 17/26, median +0.592, p 0.19
* A1 scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.347
* A1 scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.214
* A1 scenario ireland_4g:bus_A: 2.653 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.784 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.474 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.486 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.139, p_adj 2.2e-35), bola (-0.064, p_adj 1.1e-10), dashjs_dynamic (-0.128, p_adj 6.9e-37)
* B rebuffer_s worse vs robustmpc (-0.849, p_adj 7.1e-05), bola (-0.770, p_adj 7.1e-05)
* B stall_events worse vs robustmpc (-0.083, p_adj 0.0069)
* B any_stall worse vs robustmpc (-0.083, p_adj 1.9e-05), bola (-0.097, p_adj 1.9e-06)
* B longest_stall_s worse vs robustmpc (-0.150, p_adj 7.6e-16), bola (-0.901, p_adj 1e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.357, p_adj 2.4e-31), bba0 (-0.879, p_adj 2.4e-31)
* C (trade-off) switches worse vs dashjs_throughput (-1.407, p_adj 2e-21), hlsjs (-6.644, p_adj 1e-89), festive (-5.517, p_adj 4.8e-90), robustmpc (-1.259, p_adj 7.2e-13), pensieve_ctrl13 (-0.551, p_adj 0.00023)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.123, p_adj 1.9e-25), hlsjs (-0.416, p_adj 4.4e-90), festive (-0.514, p_adj 6.7e-96), robustmpc (-0.138, p_adj 1.3e-32), pensieve_v12 (-0.141, p_adj 1.6e-36), pensieve_ctrl13 (-0.155, p_adj 2.5e-41)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.831, p_adj 2.4e-15), hlsjs (-2.415, p_adj 1.1e-75), festive (-2.344, p_adj 1.6e-76), robustmpc (-1.347, p_adj 1.6e-34)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.672, p_adj 0.00028)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.171, p_adj 6e-15)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.056, p_adj 6.6e-07)


### irish4g / t15_s0_fas
* A1 mean easy vs bba0: tie (+0.459, p 0.15)
* A1 per-session easy vs bba0: won 17/26, median +0.592, p 0.21
* A1 scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.378
* A1 scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.214
* A1 scenario ireland_4g:bus_A: 2.529 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.784 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.391 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.510 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.149, p_adj 2.7e-37), bola (-0.074, p_adj 6.6e-13), dashjs_dynamic (-0.138, p_adj 9.2e-39)
* B rebuffer_s worse vs robustmpc (-0.490, p_adj 0.00033), bola (-0.411, p_adj 0.00033)
* B stall_events worse vs robustmpc (-0.076, p_adj 0.015)
* B any_stall worse vs robustmpc (-0.083, p_adj 1.9e-05), bola (-0.097, p_adj 1.9e-06)
* B longest_stall_s worse vs bola (-0.671, p_adj 1.7e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.403, p_adj 5.4e-34), bba0 (-0.924, p_adj 7.1e-34)
* C (trade-off) switches worse vs dashjs_throughput (-1.685, p_adj 8.4e-28), hlsjs (-6.922, p_adj 9.8e-90), festive (-5.795, p_adj 2.8e-90), robustmpc (-1.537, p_adj 8.3e-18), pensieve_v12 (-0.434, p_adj 0.0023), pensieve_ctrl13 (-0.829, p_adj 1.1e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.139, p_adj 1.1e-27), hlsjs (-0.432, p_adj 4.2e-90), festive (-0.529, p_adj 6.6e-96), robustmpc (-0.154, p_adj 3.3e-35), pensieve_v12 (-0.157, p_adj 2e-39), pensieve_ctrl13 (-0.171, p_adj 1.4e-43)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.037, p_adj 1.6e-20), hlsjs (-2.622, p_adj 1.3e-76), festive (-2.551, p_adj 2.9e-77), robustmpc (-1.554, p_adj 1.4e-39)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.313, p_adj 0.00045)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.171, p_adj 6e-15)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.826, p_adj 3.5e-06)


### irish4g / t15_ff1
* A1 mean easy vs bba0: tie (+0.215, p 0.42)
* A1 per-session easy vs bba0: won 18/26, median +0.310, p 0.34
* A1 scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.302
* A1 scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* A1 scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.214
* A1 scenario ireland_4g:pedestrian_B: 9.093 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.626 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.790 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.352 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.121, p_adj 5.8e-32), bola (-0.045, p_adj 8.4e-06), dashjs_dynamic (-0.109, p_adj 1.4e-33)
* B rebuffer_s worse vs robustmpc (-0.634, p_adj 0.0052), bola (-0.554, p_adj 0.011)
* B any_stall worse vs bola (-0.046, p_adj 0.018)
* B longest_stall_s worse vs bola (-0.696, p_adj 2.7e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.521, p_adj 6.2e-61), dashjs_dynamic (-0.101, p_adj 3.1e-08), bba0 (-1.042, p_adj 2.2e-43), pensieve_ctrl13 (-0.036, p_adj 0.015)
* C (trade-off) switches worse vs dashjs_throughput (-1.400, p_adj 1.6e-20), hlsjs (-6.637, p_adj 2.1e-90), festive (-5.510, p_adj 2.1e-90), robustmpc (-1.253, p_adj 7.6e-12), pensieve_ctrl13 (-0.544, p_adj 0.00029)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.111, p_adj 2.6e-23), hlsjs (-0.405, p_adj 1.4e-91), festive (-0.502, p_adj 9.8e-96), robustmpc (-0.126, p_adj 3.7e-30), pensieve_v12 (-0.130, p_adj 3.6e-34), pensieve_ctrl13 (-0.144, p_adj 2.3e-35)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.829, p_adj 1.4e-15), hlsjs (-2.414, p_adj 2.4e-77), festive (-2.342, p_adj 3.4e-78), robustmpc (-1.346, p_adj 4.1e-33)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.457, p_adj 0.02)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.120, p_adj 1.7e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.851, p_adj 6.7e-05)


### irish4g / t15_sf15
* A1 mean easy vs bba0: tie (+0.556, p 0.071)
* A1 per-session easy vs bba0: won 19/26, median +0.592, p 0.089
* A1 mean hard vs bola: tie (+0.247, p 0.11)
* A1 per-session hard vs bola: won 114/241, median -0.018, p 0.13
* A1 scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.261
* A1 scenario ireland_4g:static_A per-session vs bola: won 16/50, median -0.150
* A1 scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.197
* A1 scenario ireland_4g:bus_A: 2.523 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.736 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.237 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.519 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.148, p_adj 1.1e-38), bola (-0.072, p_adj 1.5e-13), dashjs_dynamic (-0.136, p_adj 1e-39)
* B rebuffer_s worse vs robustmpc (-1.002, p_adj 9.6e-06), bola (-0.923, p_adj 9.6e-06)
* B stall_events worse vs robustmpc (-0.102, p_adj 0.0019)
* B any_stall worse vs robustmpc (-0.068, p_adj 0.00041), bola (-0.081, p_adj 7.7e-05)
* B longest_stall_s worse vs robustmpc (-0.282, p_adj 7.5e-15), bola (-1.033, p_adj 3.8e-08)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.284, p_adj 3.4e-25), bba0 (-0.806, p_adj 7.9e-27)
* C (trade-off) switches worse vs dashjs_throughput (-1.336, p_adj 9.7e-21), hlsjs (-6.573, p_adj 2.1e-89), festive (-5.446, p_adj 2.8e-89), robustmpc (-1.188, p_adj 6.3e-12), pensieve_ctrl13 (-0.480, p_adj 0.00052)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.133, p_adj 3.3e-25), hlsjs (-0.426, p_adj 1e-89), festive (-0.523, p_adj 1.5e-95), robustmpc (-0.148, p_adj 5.2e-31), pensieve_v12 (-0.151, p_adj 1.6e-39), pensieve_ctrl13 (-0.165, p_adj 1.5e-43)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.717, p_adj 2e-12), hlsjs (-2.302, p_adj 4.9e-73), festive (-2.231, p_adj 2.3e-74), robustmpc (-1.234, p_adj 4.9e-31)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.825, p_adj 0.00024)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.156, p_adj 1.2e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.188, p_adj 4.4e-07)


### irish4g / t2_fas
* A1 mean easy vs bba0: tie (-0.036, p 0.93)
* A1 per-session easy vs bba0: won 15/26, median +0.347, p 0.85
* A1 mean hard vs bola: tie (+0.069, p 0.67)
* A1 per-session hard vs bola: won 95/241, median -0.161, p 0.097
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.449
* A1 scenario ireland_4g:car_A per-session vs bola: won 117/236, median -0.052
* A1 scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.555
* A1 scenario ireland_4g:static_A per-session vs bola: won 15/50, median -0.134
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 23/50, median -0.017
* A1 scenario ireland_4g:train_B per-session vs bola: won 6/18, median -0.231
* A1 scenario ireland_4g:pedestrian_A per-session vs bola: won 51/114, median -0.134
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.035
* A1 scenario ireland_4g:pedestrian_B: 8.774 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.127 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.519 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.195 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.616 vs best competitor -5.340
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.319, p_adj 7e-13)
* A2 log_qoe worse vs dashjs_throughput (-0.088, p_adj 2.5e-17), bola (-0.118, p_adj 1.1e-13), dashjs_dynamic (-0.030, p_adj 0.00077), robustmpc (-0.066, p_adj 4.2e-06)
* A2 p1203_o46 worse vs dashjs_throughput (-0.320, p_adj 1.7e-64), bola (-0.244, p_adj 8.8e-45), dashjs_dynamic (-0.308, p_adj 1.7e-64), bba0 (-0.189, p_adj 1.7e-12), robustmpc (-0.161, p_adj 1.1e-31)
* B rebuffer_s worse vs robustmpc (-0.224, p_adj 0.047), bola (-0.145, p_adj 0.047)
* B any_stall worse vs robustmpc (-0.064, p_adj 0.00086), bola (-0.078, p_adj 0.00018)
* B longest_stall_s worse vs bola (-0.410, p_adj 0.00053)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.962, p_adj 1.2e-63), bola (-0.029, p_adj 0.021), dashjs_dynamic (-0.543, p_adj 1.8e-27), bba0 (-1.483, p_adj 4.2e-50), pensieve_v12 (-0.082, p_adj 0.00035), pensieve_ctrl13 (-0.478, p_adj 0.01)
* C (trade-off) switches worse vs hlsjs (-5.119, p_adj 2e-86), festive (-3.992, p_adj 2.8e-73)
* C (trade-off) smoothness worse vs hlsjs (-0.318, p_adj 7.4e-85), festive (-0.416, p_adj 1.4e-86), robustmpc (-0.040, p_adj 0.023), pensieve_v12 (-0.043, p_adj 0.0018), pensieve_ctrl13 (-0.057, p_adj 4.5e-05)
* C (trade-off) oscillations worse vs hlsjs (-1.732, p_adj 4.6e-60), festive (-1.661, p_adj 2.1e-60), robustmpc (-0.664, p_adj 1.4e-08)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.047, p_adj 0.018)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.153, p_adj 2.8e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.565, p_adj 8.5e-05)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| t1 | 3 | 0 | 0 | no |
| t15 | 6 | 0 | 0 | no |
| t2 | 10 | 0 | 0 | no |
| t15_s0 | 6 | 0 | 0 | no |
| t15_fas | 7 | 0 | 0 | no |
| t15_s0_fas | 6 | 0 | 0 | no |
| t15_ff1 | 7 | 0 | 0 | no |
| t15_sf15 | 10 | 0 | 0 | no |
| t2_fas | 10 | 0 | 0 | no |

### v3pool / E
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.762 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.083, p_adj 0.0011), pensieve_ctrl13 (-0.052, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.130, p_adj 7.2e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.713, p_adj 2.7e-30), dashjs_dynamic (-1.131, p_adj 0.0022), hlsjs (-7.059, p_adj 2.3e-40), festive (-5.785, p_adj 6.8e-43), robustmpc (-3.076, p_adj 1.6e-21), pensieve_v12 (-1.201, p_adj 4.6e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 3.5e-34), hlsjs (-0.248, p_adj 2e-41), festive (-0.318, p_adj 8e-48), robustmpc (-0.135, p_adj 1.4e-24), pensieve_v12 (-0.072, p_adj 9.3e-17)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.405, p_adj 1.4e-27), hlsjs (-3.578, p_adj 1.5e-38), festive (-3.453, p_adj 1.8e-38), robustmpc (-2.564, p_adj 1.6e-30)


### v3pool / t1
* A1 scenario norway_3g:train: -1.492 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.409 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.077 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.284, p_adj 2.3e-11)
* C (trade-off) switches worse vs dashjs_throughput (-3.734, p_adj 1e-31), dashjs_dynamic (-1.152, p_adj 0.0012), hlsjs (-7.080, p_adj 4.4e-41), festive (-5.806, p_adj 1.5e-43), robustmpc (-3.097, p_adj 9.4e-23), pensieve_v12 (-1.221, p_adj 6.6e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.117, p_adj 1.2e-33), hlsjs (-0.234, p_adj 2.4e-41), festive (-0.304, p_adj 1.7e-47), robustmpc (-0.121, p_adj 6.2e-24), pensieve_v12 (-0.058, p_adj 3.5e-15)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.412, p_adj 5.1e-28), hlsjs (-3.585, p_adj 9.8e-39), festive (-3.460, p_adj 9.8e-39), robustmpc (-2.571, p_adj 1.2e-30)


### v3pool / t15
* A1 mean easy vs hlsjs: tie (+1.487, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.334, p 0.062)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* A1 scenario norway_3g:train: -1.505 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.287 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.149 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.361, p_adj 4.1e-13)
* C (trade-off) switches worse vs dashjs_throughput (-3.367, p_adj 3.5e-27), dashjs_dynamic (-0.785, p_adj 0.022), hlsjs (-6.713, p_adj 1.3e-40), festive (-5.439, p_adj 9e-43), robustmpc (-2.730, p_adj 4.1e-19), pensieve_v12 (-0.855, p_adj 0.0013)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.096, p_adj 3.1e-26), hlsjs (-0.213, p_adj 2.6e-40), festive (-0.283, p_adj 2.6e-47), robustmpc (-0.100, p_adj 5.4e-20), pensieve_v12 (-0.037, p_adj 1.7e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.114, p_adj 3.8e-23), hlsjs (-3.287, p_adj 6.1e-38), festive (-3.163, p_adj 7.2e-38), robustmpc (-2.273, p_adj 3e-27)


### v3pool / t2
* A1 mean easy vs bba0: tie (+0.696, p 0.067)
* A1 mean easy vs hlsjs: tie (+1.390, p 0.067)
* A1 per-session easy vs hlsjs: won 7/11, median +0.282, p 0.1
* A1 mean easy vs pensieve_ctrl13: tie (+0.238, p 0.13)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.521 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.008 vs best competitor -2.003
* A1 scenario belgium_4g:bicycle: 11.057 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 12.448 vs best competitor 12.498
* A1 scenario belgium_4g:train: 7.583 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.168, p_adj 0.0052), bba0 (-0.504, p_adj 1.8e-17)
* C (trade-off) switches worse vs dashjs_throughput (-3.097, p_adj 2.4e-22), hlsjs (-6.443, p_adj 5.5e-40), festive (-5.170, p_adj 1.1e-41), robustmpc (-2.460, p_adj 1.4e-15), pensieve_v12 (-0.585, p_adj 0.023)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.073, p_adj 7.5e-20), hlsjs (-0.190, p_adj 3.2e-40), festive (-0.260, p_adj 1.3e-46), robustmpc (-0.076, p_adj 1.6e-15), pensieve_v12 (-0.014, p_adj 1.2e-08)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.958, p_adj 3.2e-19), hlsjs (-3.131, p_adj 4.7e-37), festive (-3.007, p_adj 8.4e-37), robustmpc (-2.118, p_adj 1.5e-24)


### v3pool / t15_s0
* A1 mean easy vs hlsjs: tie (+1.487, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.334, p 0.062)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* A1 scenario norway_3g:train: -1.508 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.287 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.149 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.369, p_adj 2.7e-13)
* C (trade-off) switches worse vs dashjs_throughput (-3.429, p_adj 8e-28), dashjs_dynamic (-0.848, p_adj 0.014), hlsjs (-6.775, p_adj 1.2e-40), festive (-5.502, p_adj 8.8e-43), robustmpc (-2.792, p_adj 1.7e-19), pensieve_v12 (-0.917, p_adj 0.00055)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.101, p_adj 7.1e-27), hlsjs (-0.218, p_adj 2.6e-40), festive (-0.288, p_adj 2.6e-47), robustmpc (-0.104, p_adj 4.8e-20), pensieve_v12 (-0.042, p_adj 1.3e-13)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.152, p_adj 1.1e-23), hlsjs (-3.325, p_adj 5.1e-38), festive (-3.201, p_adj 5.1e-38), robustmpc (-2.311, p_adj 1.7e-27)


### v3pool / t15_fas
* A1 mean easy vs hlsjs: tie (+1.487, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.334, p 0.062)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* A1 scenario norway_3g:train: -1.436 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.005 vs best competitor -2.003
* A1 scenario belgium_4g:bicycle: 11.402 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.098 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.073, p_adj 0.04), bba0 (-0.409, p_adj 4.5e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.194, p_adj 6.8e-26), hlsjs (-6.540, p_adj 2e-40), festive (-5.266, p_adj 2.4e-42), robustmpc (-2.557, p_adj 1.7e-17), pensieve_v12 (-0.682, p_adj 0.0086)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.087, p_adj 6e-26), hlsjs (-0.204, p_adj 3.2e-40), festive (-0.274, p_adj 2.6e-47), robustmpc (-0.091, p_adj 4.3e-18), pensieve_v12 (-0.028, p_adj 7.3e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.007, p_adj 3.7e-22), hlsjs (-3.180, p_adj 6.4e-38), festive (-3.055, p_adj 7.9e-38), robustmpc (-2.166, p_adj 1.2e-26)


### v3pool / t15_s0_fas
* A1 mean easy vs hlsjs: tie (+1.487, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.334, p 0.062)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* A1 scenario norway_3g:train: -1.441 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.007 vs best competitor -2.003
* A1 scenario belgium_4g:train: 8.075 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.089, p_adj 0.021), bba0 (-0.425, p_adj 2.6e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.339, p_adj 1.6e-27), dashjs_dynamic (-0.758, p_adj 0.025), hlsjs (-6.685, p_adj 1.4e-40), festive (-5.412, p_adj 1.2e-42), robustmpc (-2.702, p_adj 4.3e-19), pensieve_v12 (-0.827, p_adj 0.0016)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.093, p_adj 3e-27), hlsjs (-0.210, p_adj 3.2e-40), festive (-0.280, p_adj 2.6e-47), robustmpc (-0.096, p_adj 3.2e-19), pensieve_v12 (-0.033, p_adj 4.2e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.121, p_adj 1.3e-23), hlsjs (-3.294, p_adj 7e-38), festive (-3.170, p_adj 8.2e-38), robustmpc (-2.280, p_adj 1.1e-27)


### v3pool / t15_ff1
* A1 mean easy vs hlsjs: tie (+1.394, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.241, p 0.16)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.265, p 0.054
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.116
* A1 scenario norway_3g:train: -1.505 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.160 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.778 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.107, p_adj 0.041), bba0 (-0.443, p_adj 7.2e-18)
* C (trade-off) switches worse vs dashjs_throughput (-3.388, p_adj 1.4e-27), dashjs_dynamic (-0.806, p_adj 0.024), hlsjs (-6.734, p_adj 5.1e-41), festive (-5.460, p_adj 2.1e-43), robustmpc (-2.751, p_adj 1.1e-19), pensieve_v12 (-0.875, p_adj 0.00075)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.099, p_adj 3.7e-26), hlsjs (-0.216, p_adj 1.2e-41), festive (-0.286, p_adj 1.8e-47), robustmpc (-0.103, p_adj 1.5e-23), pensieve_v12 (-0.040, p_adj 4.3e-13)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.128, p_adj 6.2e-23), hlsjs (-3.301, p_adj 1.4e-38), festive (-3.176, p_adj 2.4e-38), robustmpc (-2.287, p_adj 1.5e-27)


### v3pool / t15_sf15
* A1 mean easy vs hlsjs: tie (+1.487, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.334, p 0.062)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.161
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.012
* A1 scenario norway_3g:ferry per-session vs bola: won 10/21, median -0.014
* A1 scenario norway_3g:train: -1.582 vs best competitor -1.244
* A1 scenario norway_3g:car: 0.404 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.287 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.149 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.063, p_adj 0.0076), bba0 (-0.399, p_adj 7e-14)
* C (trade-off) switches worse vs dashjs_throughput (-3.149, p_adj 1.5e-25), hlsjs (-6.495, p_adj 2.6e-40), festive (-5.221, p_adj 2.5e-41), robustmpc (-2.512, p_adj 4.4e-17), pensieve_v12 (-0.637, p_adj 0.014)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.091, p_adj 1.3e-24), hlsjs (-0.208, p_adj 6.5e-40), festive (-0.278, p_adj 4.9e-47), robustmpc (-0.094, p_adj 2.5e-17), pensieve_v12 (-0.032, p_adj 2e-11)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.958, p_adj 2.2e-21), hlsjs (-3.131, p_adj 4.2e-37), festive (-3.007, p_adj 8.2e-37), robustmpc (-2.118, p_adj 3.4e-25)


### v3pool / t2_fas
* A1 mean easy vs bba0: tie (+0.696, p 0.067)
* A1 mean easy vs hlsjs: tie (+1.390, p 0.067)
* A1 per-session easy vs hlsjs: won 7/11, median +0.282, p 0.1
* A1 mean easy vs pensieve_ctrl13: tie (+0.238, p 0.13)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.080
* A1 scenario norway_3g:train: -1.456 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.030 vs best competitor -2.003
* A1 scenario belgium_4g:bicycle: 10.984 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 12.456 vs best competitor 12.498
* A1 scenario belgium_4g:train: 7.476 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.225, p_adj 2.5e-05), bba0 (-0.561, p_adj 7.6e-19), pensieve_v12 (-0.006, p_adj 5.4e-13), pensieve_ctrl13 (-0.022, p_adj 1.4e-10)
* C (trade-off) switches worse vs dashjs_throughput (-2.952, p_adj 7.9e-21), hlsjs (-6.298, p_adj 9.5e-40), festive (-5.024, p_adj 2.1e-41), robustmpc (-2.315, p_adj 1.7e-14)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.063, p_adj 1.6e-18), hlsjs (-0.180, p_adj 3.8e-40), festive (-0.250, p_adj 1.5e-46), robustmpc (-0.067, p_adj 4.7e-14), pensieve_v12 (-0.004, p_adj 5.6e-08)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.862, p_adj 2.3e-18), hlsjs (-3.035, p_adj 1.1e-36), festive (-2.910, p_adj 2.1e-36), robustmpc (-2.021, p_adj 1.1e-23)


## Overall: PASS on all three parts

* E: no (none)
* t1: no (none)
* t15: no (none)
* t2: no (none)
* t15_s0: no (none)
* t15_fas: no (none)
* t15_s0_fas: no (none)
* t15_ff1: no (none)
* t15_sf15: no (none)
* t2_fas: no (none)
