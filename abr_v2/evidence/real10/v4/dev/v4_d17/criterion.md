# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d17/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| c_rb8 | 4 | 0 | 3 | no |
| o3_t2 | 3 | 1 | 0 | no |
| o2_t2 | 4 | 1 | 1 | no |
| o1_t2 | 3 | 0 | 2 | no |
| o3_t3 | 5 | 2 | 0 | no |
| o2_t3 | 6 | 1 | 1 | no |
| o3_t2_ff2 | 4 | 1 | 0 | no |
| o3_t2_norc | 4 | 1 | 0 | no |
| o2_t2_sf15 | 5 | 1 | 0 | no |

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


### all / c_rb8
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.487 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.381 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.568, p_adj 0.0015)
* B stall_events worse vs robustmpc (-0.048, p_adj 0.029)
* B any_stall worse vs robustmpc (-0.038, p_adj 0.017)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.126, p_adj 1.9e-06), bba0 (-0.587, p_adj 6.6e-42)
* C (trade-off) switches worse vs dashjs_throughput (-3.793, p_adj 2.6e-103), dashjs_dynamic (-0.370, p_adj 0.013), hlsjs (-8.408, p_adj 1.5e-132), festive (-7.233, p_adj 2.8e-138), robustmpc (-3.485, p_adj 3.2e-77), pensieve_v12 (-2.127, p_adj 1.9e-39), pensieve_ctrl13 (-1.869, p_adj 3.2e-31)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.208, p_adj 1.6e-102), hlsjs (-0.443, p_adj 2.5e-131), festive (-0.532, p_adj 8.2e-144), robustmpc (-0.219, p_adj 1.5e-92), pensieve_v12 (-0.201, p_adj 1.3e-79), pensieve_ctrl13 (-0.187, p_adj 2.3e-64)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.355, p_adj 8.3e-82), hlsjs (-3.804, p_adj 5e-123), festive (-3.716, p_adj 5e-123), robustmpc (-2.754, p_adj 5.1e-98), pensieve_v12 (-0.641, p_adj 6.9e-12), pensieve_ctrl13 (-0.389, p_adj 6e-07)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.401, p_adj 0.0065)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.046, p_adj 0.00066), festive (-0.100, p_adj 5.2e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.493, p_adj 1.2e-05), festive (-0.662, p_adj 0.0001)


### all / o3_t2
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.439 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.031, p_adj 0.00022)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.228, p_adj 2.6e-16), bba0 (-0.688, p_adj 7.9e-45)
* C (trade-off) switches worse vs dashjs_throughput (-3.320, p_adj 1.6e-84), hlsjs (-7.935, p_adj 3e-132), festive (-6.760, p_adj 2.3e-136), robustmpc (-3.011, p_adj 1.1e-65), pensieve_v12 (-1.654, p_adj 5.6e-26), pensieve_ctrl13 (-1.396, p_adj 8.8e-20)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.182, p_adj 3.8e-77), hlsjs (-0.418, p_adj 7.4e-131), festive (-0.506, p_adj 9.9e-143), robustmpc (-0.193, p_adj 1.1e-77), pensieve_v12 (-0.175, p_adj 1.6e-63), pensieve_ctrl13 (-0.161, p_adj 2.5e-48)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.183, p_adj 2e-73), hlsjs (-3.633, p_adj 3.2e-121), festive (-3.544, p_adj 3.4e-121), robustmpc (-2.582, p_adj 3.3e-92), pensieve_v12 (-0.469, p_adj 3e-07), pensieve_ctrl13 (-0.217, p_adj 0.00064)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.032, p_adj 0.021), festive (-0.086, p_adj 4.2e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.304, p_adj 0.00041), festive (-0.473, p_adj 0.00041)


### all / o2_t2
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* A1 scenario norway_3g:train: -1.493 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.025, p_adj 0.004)
* B rebuffer_s worse vs robustmpc (-0.335, p_adj 0.027)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.197, p_adj 2.2e-12), bba0 (-0.657, p_adj 1.6e-43)
* C (trade-off) switches worse vs dashjs_throughput (-3.453, p_adj 3.1e-88), hlsjs (-8.068, p_adj 2.2e-132), festive (-6.893, p_adj 1.1e-136), robustmpc (-3.144, p_adj 7.7e-69), pensieve_v12 (-1.787, p_adj 2.9e-29), pensieve_ctrl13 (-1.529, p_adj 6.3e-23)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.189, p_adj 3.1e-82), hlsjs (-0.424, p_adj 5.4e-131), festive (-0.512, p_adj 5.6e-143), robustmpc (-0.200, p_adj 1.2e-81), pensieve_v12 (-0.182, p_adj 1.1e-66), pensieve_ctrl13 (-0.167, p_adj 2.4e-52)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.229, p_adj 1.6e-75), hlsjs (-3.678, p_adj 1.8e-121), festive (-3.589, p_adj 1.8e-121), robustmpc (-2.628, p_adj 8.7e-94), pensieve_v12 (-0.514, p_adj 3.8e-08), pensieve_ctrl13 (-0.263, p_adj 0.0001)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.035, p_adj 0.0097), festive (-0.090, p_adj 1e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.365, p_adj 3.1e-05), festive (-0.534, p_adj 8.9e-05)


### all / o1_t2
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.488 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* B rebuffer_s worse vs robustmpc (-0.530, p_adj 0.0047)
* B any_stall worse vs robustmpc (-0.035, p_adj 0.026)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.153, p_adj 4.7e-08), bba0 (-0.613, p_adj 1.2e-42)
* C (trade-off) switches worse vs dashjs_throughput (-3.659, p_adj 2.1e-97), hlsjs (-8.274, p_adj 1.6e-132), festive (-7.099, p_adj 1e-137), robustmpc (-3.350, p_adj 3.2e-74), pensieve_v12 (-1.993, p_adj 2.2e-35), pensieve_ctrl13 (-1.735, p_adj 1.2e-27)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.201, p_adj 4.2e-94), hlsjs (-0.436, p_adj 3.3e-131), festive (-0.524, p_adj 1.3e-143), robustmpc (-0.212, p_adj 3.2e-88), pensieve_v12 (-0.194, p_adj 2.3e-74), pensieve_ctrl13 (-0.179, p_adj 2.8e-60)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.290, p_adj 4.2e-79), hlsjs (-3.739, p_adj 1.6e-122), festive (-3.651, p_adj 1.6e-122), robustmpc (-2.689, p_adj 5.2e-96), pensieve_v12 (-0.576, p_adj 4.7e-10), pensieve_ctrl13 (-0.324, p_adj 7.3e-06)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.363, p_adj 0.022)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.043, p_adj 0.0012), festive (-0.098, p_adj 1.3e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.475, p_adj 1.8e-05), festive (-0.644, p_adj 8.6e-05)


### all / o3_t3
* A1 mean easy vs bba0: tie (+0.421, p 0.089)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* A1 scenario norway_3g:train: -1.401 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.036, p_adj 6.2e-05), dashjs_dynamic (-0.022, p_adj 0.049)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.266, p_adj 8.1e-17), bba0 (-0.726, p_adj 4.1e-45)
* C (trade-off) switches worse vs dashjs_throughput (-3.258, p_adj 1.8e-81), hlsjs (-7.874, p_adj 1.4e-131), festive (-6.699, p_adj 4.3e-135), robustmpc (-2.950, p_adj 1.7e-62), pensieve_v12 (-1.593, p_adj 4.8e-24), pensieve_ctrl13 (-1.334, p_adj 2.5e-18)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.177, p_adj 9.3e-74), hlsjs (-0.412, p_adj 1.4e-130), festive (-0.501, p_adj 1.8e-141), robustmpc (-0.188, p_adj 1.2e-72), pensieve_v12 (-0.170, p_adj 1.2e-60), pensieve_ctrl13 (-0.156, p_adj 3e-45)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.159, p_adj 5.1e-72), hlsjs (-3.609, p_adj 3e-120), festive (-3.520, p_adj 3e-120), robustmpc (-2.559, p_adj 2.9e-91), pensieve_v12 (-0.445, p_adj 7.3e-07), pensieve_ctrl13 (-0.193, p_adj 0.0013)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.033, p_adj 0.016), festive (-0.088, p_adj 2.5e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.268, p_adj 0.00067), festive (-0.437, p_adj 0.0012)


### all / o2_t3
* A1 mean easy vs bba0: tie (+0.421, p 0.089)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.028, p_adj 0.0021)
* B rebuffer_s worse vs robustmpc (-0.278, p_adj 0.032)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.224, p_adj 9.3e-13), bba0 (-0.684, p_adj 8.7e-44)
* C (trade-off) switches worse vs dashjs_throughput (-3.423, p_adj 1.2e-86), hlsjs (-8.039, p_adj 9e-132), festive (-6.863, p_adj 2.9e-136), robustmpc (-3.115, p_adj 3.3e-67), pensieve_v12 (-1.758, p_adj 3.4e-28), pensieve_ctrl13 (-1.499, p_adj 3.4e-22)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.186, p_adj 2e-80), hlsjs (-0.421, p_adj 6.4e-131), festive (-0.509, p_adj 1.1e-142), robustmpc (-0.197, p_adj 2.5e-78), pensieve_v12 (-0.179, p_adj 6.2e-65), pensieve_ctrl13 (-0.164, p_adj 2.3e-50)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.220, p_adj 1.6e-74), hlsjs (-3.669, p_adj 3.9e-121), festive (-3.580, p_adj 3.9e-121), robustmpc (-2.619, p_adj 3.9e-93), pensieve_v12 (-0.505, p_adj 5.2e-08), pensieve_ctrl13 (-0.254, p_adj 0.00013)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.035, p_adj 0.0097), festive (-0.090, p_adj 1e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.352, p_adj 5e-05), festive (-0.521, p_adj 0.00012)


### all / o3_t2_ff2
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.184
* A1 scenario norway_3g:train: -1.439 vs best competitor -1.244
* A1 scenario belgium_4g:train: 6.635 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.023, p_adj 0.0011)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.277, p_adj 1.6e-24), bba0 (-0.737, p_adj 2.9e-52)
* C (trade-off) switches worse vs dashjs_throughput (-3.469, p_adj 1e-90), hlsjs (-8.084, p_adj 1.8e-134), festive (-6.909, p_adj 3.3e-137), robustmpc (-3.160, p_adj 1.8e-72), pensieve_v12 (-1.803, p_adj 7e-30), pensieve_ctrl13 (-1.545, p_adj 5.3e-23)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.199, p_adj 3.1e-85), hlsjs (-0.434, p_adj 4e-134), festive (-0.522, p_adj 1e-142), robustmpc (-0.210, p_adj 6.2e-88), pensieve_v12 (-0.192, p_adj 1.3e-68), pensieve_ctrl13 (-0.177, p_adj 6.2e-53)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.231, p_adj 1.6e-76), hlsjs (-3.680, p_adj 5.2e-124), festive (-3.592, p_adj 8e-124), robustmpc (-2.630, p_adj 3.3e-95), pensieve_v12 (-0.516, p_adj 2.2e-08), pensieve_ctrl13 (-0.265, p_adj 0.0001)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.065, p_adj 1.4e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.236, p_adj 0.0085), festive (-0.404, p_adj 0.0053)


### all / o3_t2_norc
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.439 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.139 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.302 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.026, p_adj 0.00064)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.213, p_adj 1.1e-14), bba0 (-0.673, p_adj 9e-43)
* C (trade-off) switches worse vs dashjs_throughput (-3.291, p_adj 1.1e-84), hlsjs (-7.907, p_adj 3.3e-132), festive (-6.732, p_adj 1.4e-136), robustmpc (-2.983, p_adj 8.4e-66), pensieve_v12 (-1.626, p_adj 1.4e-25), pensieve_ctrl13 (-1.367, p_adj 1.2e-19)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.178, p_adj 4.2e-77), hlsjs (-0.413, p_adj 7.4e-131), festive (-0.502, p_adj 9.9e-143), robustmpc (-0.189, p_adj 1.8e-75), pensieve_v12 (-0.171, p_adj 7.9e-63), pensieve_ctrl13 (-0.157, p_adj 9.9e-48)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.164, p_adj 1.3e-73), hlsjs (-3.613, p_adj 4.6e-121), festive (-3.524, p_adj 4.8e-121), robustmpc (-2.563, p_adj 2e-92), pensieve_v12 (-0.449, p_adj 3.2e-07), pensieve_ctrl13 (-0.198, p_adj 0.00062)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.032, p_adj 0.021), festive (-0.086, p_adj 4.2e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.325, p_adj 0.00011), festive (-0.493, p_adj 0.00024)


### all / o2_t2_sf15
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario norway_3g:train: -1.507 vs best competitor -1.244
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.029, p_adj 0.00055)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.211, p_adj 5.5e-17), bba0 (-0.671, p_adj 1.7e-44)
* C (trade-off) switches worse vs dashjs_throughput (-3.358, p_adj 1.6e-87), hlsjs (-7.974, p_adj 1.6e-132), festive (-6.799, p_adj 1.7e-136), robustmpc (-3.050, p_adj 9.3e-67), pensieve_v12 (-1.693, p_adj 3.7e-27), pensieve_ctrl13 (-1.435, p_adj 3.8e-21)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.184, p_adj 1.3e-80), hlsjs (-0.420, p_adj 7.3e-131), festive (-0.508, p_adj 2.6e-142), robustmpc (-0.195, p_adj 1.4e-78), pensieve_v12 (-0.177, p_adj 3.6e-65), pensieve_ctrl13 (-0.163, p_adj 3e-49)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.138, p_adj 8e-73), hlsjs (-3.587, p_adj 9.7e-121), festive (-3.498, p_adj 1.1e-120), robustmpc (-2.537, p_adj 3e-91), pensieve_v12 (-0.423, p_adj 4.6e-06), pensieve_ctrl13 (-0.172, p_adj 0.0017)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.030, p_adj 0.028), festive (-0.084, p_adj 7e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.332, p_adj 0.00021), festive (-0.501, p_adj 0.0003)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| c_rb8 | 3 | 1 | 6 | no |
| o3_t2 | 2 | 2 | 5 | no |
| o2_t2 | 3 | 2 | 5 | no |
| o1_t2 | 2 | 1 | 6 | no |
| o3_t3 | 3 | 2 | 5 | no |
| o2_t3 | 4 | 2 | 5 | no |
| o3_t2_ff2 | 2 | 2 | 2 | no |
| o3_t2_norc | 2 | 2 | 5 | no |
| o2_t2_sf15 | 3 | 2 | 5 | no |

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


### irish4g / c_rb8
* A1 mean easy vs bba0: tie (+0.475, p 0.054)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* A1 scenario ireland_4g:train_B: 0.381 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.026, p_adj 0.011)
* B rebuffer_s worse vs robustmpc (-0.757, p_adj 7.7e-05), bola (-0.678, p_adj 7.7e-05)
* B stall_events worse vs robustmpc (-0.088, p_adj 0.0059)
* B any_stall worse vs robustmpc (-0.064, p_adj 0.00047), bola (-0.078, p_adj 6.7e-06)
* B longest_stall_s worse vs bola (-0.734, p_adj 7.1e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.168, p_adj 9.4e-09), bba0 (-0.690, p_adj 7.6e-30)
* C (trade-off) switches worse vs dashjs_throughput (-3.747, p_adj 1.8e-71), hlsjs (-8.985, p_adj 4.5e-91), festive (-7.858, p_adj 5.5e-95), robustmpc (-3.600, p_adj 6.1e-55), pensieve_v12 (-2.497, p_adj 3.7e-35), pensieve_ctrl13 (-2.892, p_adj 1.5e-46)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.246, p_adj 1.4e-71), hlsjs (-0.540, p_adj 1.9e-91), festive (-0.637, p_adj 5e-97), robustmpc (-0.261, p_adj 1.7e-70), pensieve_v12 (-0.265, p_adj 1.7e-67), pensieve_ctrl13 (-0.279, p_adj 3e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.271, p_adj 4.5e-54), hlsjs (-3.856, p_adj 1.8e-85), festive (-3.785, p_adj 1.8e-85), robustmpc (-2.788, p_adj 1.1e-68), pensieve_v12 (-0.908, p_adj 7.7e-15), pensieve_ctrl13 (-0.993, p_adj 2.2e-16)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.580, p_adj 0.00043)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.153, p_adj 4.2e-14)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.890, p_adj 1.1e-06)


### irish4g / o3_t2
* A1 mean easy vs bba0: tie (+0.473, p 0.055)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* A2 p1203_o46 worse vs dashjs_throughput (-0.051, p_adj 6.5e-07), dashjs_dynamic (-0.040, p_adj 9.1e-05)
* B rebuffer_s worse vs robustmpc (-0.286, p_adj 0.021), bola (-0.207, p_adj 0.021)
* B any_stall worse vs robustmpc (-0.056, p_adj 0.0019), bola (-0.069, p_adj 7.6e-05)
* B longest_stall_s worse vs bola (-0.452, p_adj 5.3e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.299, p_adj 8.2e-18), bba0 (-0.821, p_adj 4.1e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.185, p_adj 3.4e-55), hlsjs (-8.422, p_adj 7.9e-91), festive (-7.295, p_adj 6.7e-94), robustmpc (-3.037, p_adj 4.8e-45), pensieve_v12 (-1.934, p_adj 2.8e-23), pensieve_ctrl13 (-2.329, p_adj 4.7e-34)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.213, p_adj 1.1e-51), hlsjs (-0.506, p_adj 4.1e-91), festive (-0.604, p_adj 1.1e-96), robustmpc (-0.228, p_adj 1.5e-58), pensieve_v12 (-0.231, p_adj 3.9e-53), pensieve_ctrl13 (-0.245, p_adj 4.3e-56)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.063, p_adj 7.1e-47), hlsjs (-3.647, p_adj 3.5e-84), festive (-3.576, p_adj 3.5e-84), robustmpc (-2.580, p_adj 2e-63), pensieve_v12 (-0.700, p_adj 9.9e-10), pensieve_ctrl13 (-0.785, p_adj 1.7e-11)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.109, p_adj 0.043)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.144, p_adj 9e-13)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.608, p_adj 6.5e-06)


### irish4g / o2_t2
* A1 mean easy vs bba0: tie (+0.473, p 0.055)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* A2 p1203_o46 worse vs dashjs_throughput (-0.044, p_adj 3e-05), dashjs_dynamic (-0.033, p_adj 0.0025)
* B rebuffer_s worse vs robustmpc (-0.425, p_adj 0.0019), bola (-0.345, p_adj 0.0019)
* B any_stall worse vs robustmpc (-0.059, p_adj 0.0011), bola (-0.073, p_adj 3.1e-05)
* B longest_stall_s worse vs bola (-0.541, p_adj 2.7e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.258, p_adj 1.9e-14), bba0 (-0.780, p_adj 4.7e-31)
* C (trade-off) switches worse vs dashjs_throughput (-3.307, p_adj 4.9e-58), hlsjs (-8.544, p_adj 5.9e-91), festive (-7.417, p_adj 4.4e-94), robustmpc (-3.159, p_adj 1.6e-47), pensieve_v12 (-2.056, p_adj 1.3e-25), pensieve_ctrl13 (-2.451, p_adj 9.7e-37)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.220, p_adj 4.9e-55), hlsjs (-0.514, p_adj 3.4e-91), festive (-0.611, p_adj 1e-96), robustmpc (-0.235, p_adj 2.1e-61), pensieve_v12 (-0.239, p_adj 8.2e-56), pensieve_ctrl13 (-0.253, p_adj 6.7e-59)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.100, p_adj 3.4e-48), hlsjs (-3.685, p_adj 2.4e-84), festive (-3.614, p_adj 2.4e-84), robustmpc (-2.617, p_adj 7.4e-65), pensieve_v12 (-0.737, p_adj 1.9e-10), pensieve_ctrl13 (-0.822, p_adj 2.1e-12)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.248, p_adj 0.0046)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.147, p_adj 2.5e-13)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.697, p_adj 9.4e-07)


### irish4g / o1_t2
* A1 mean easy vs bba0: tie (+0.475, p 0.054)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* A2 p1203_o46 worse vs dashjs_throughput (-0.031, p_adj 0.0025)
* B rebuffer_s worse vs robustmpc (-0.702, p_adj 0.00037), bola (-0.622, p_adj 0.00037)
* B stall_events worse vs robustmpc (-0.076, p_adj 0.019)
* B any_stall worse vs robustmpc (-0.061, p_adj 0.00083), bola (-0.075, p_adj 1.8e-05)
* B longest_stall_s worse vs bola (-0.708, p_adj 1.2e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.206, p_adj 7.6e-11), bba0 (-0.728, p_adj 1.7e-30)
* C (trade-off) switches worse vs dashjs_throughput (-3.561, p_adj 8.5e-66), hlsjs (-8.798, p_adj 4.5e-91), festive (-7.671, p_adj 1.6e-94), robustmpc (-3.414, p_adj 6e-52), pensieve_v12 (-2.310, p_adj 4.4e-31), pensieve_ctrl13 (-2.705, p_adj 1.2e-41)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.236, p_adj 2.1e-64), hlsjs (-0.529, p_adj 2.4e-91), festive (-0.626, p_adj 6.2e-97), robustmpc (-0.250, p_adj 1.1e-66), pensieve_v12 (-0.254, p_adj 5e-62), pensieve_ctrl13 (-0.268, p_adj 2.2e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.190, p_adj 2.1e-51), hlsjs (-3.775, p_adj 5.5e-85), festive (-3.703, p_adj 5.5e-85), robustmpc (-2.707, p_adj 1.2e-66), pensieve_v12 (-0.827, p_adj 9.9e-13), pensieve_ctrl13 (-0.912, p_adj 1.4e-14)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.525, p_adj 0.0012)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.149, p_adj 1.6e-13)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.864, p_adj 8.9e-07)


### irish4g / o3_t3
* A1 mean easy vs bba0: tie (+0.277, p 0.39)
* A1 per-session easy vs bba0: won 17/26, median +0.301, p 0.17
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* A2 p1203_o46 worse vs dashjs_throughput (-0.059, p_adj 1.1e-07), dashjs_dynamic (-0.048, p_adj 1.6e-05)
* B rebuffer_s worse vs robustmpc (-0.172, p_adj 0.034), bola (-0.092, p_adj 0.034)
* B any_stall worse vs robustmpc (-0.058, p_adj 0.0015), bola (-0.071, p_adj 4.4e-05)
* B longest_stall_s worse vs bola (-0.399, p_adj 9.1e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.354, p_adj 2.6e-18), bba0 (-0.875, p_adj 2.1e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.115, p_adj 1.2e-52), hlsjs (-8.353, p_adj 6.9e-91), festive (-7.225, p_adj 4.4e-93), robustmpc (-2.968, p_adj 1.6e-42), pensieve_v12 (-1.864, p_adj 1e-21), pensieve_ctrl13 (-2.259, p_adj 2.1e-32)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.206, p_adj 5.4e-49), hlsjs (-0.499, p_adj 7.7e-91), festive (-0.597, p_adj 6.4e-96), robustmpc (-0.221, p_adj 1.4e-54), pensieve_v12 (-0.225, p_adj 1.9e-50), pensieve_ctrl13 (-0.239, p_adj 7.1e-53)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.046, p_adj 5.6e-46), hlsjs (-3.631, p_adj 1.6e-83), festive (-3.559, p_adj 1.6e-83), robustmpc (-2.563, p_adj 5e-63), pensieve_v12 (-0.683, p_adj 1.5e-09), pensieve_ctrl13 (-0.768, p_adj 4e-11)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.146, p_adj 3.8e-13)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.554, p_adj 2.7e-05)


### irish4g / o2_t3
* A1 mean easy vs bba0: tie (+0.277, p 0.39)
* A1 per-session easy vs bba0: won 17/26, median +0.301, p 0.17
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* A2 p1203_o46 worse vs dashjs_throughput (-0.048, p_adj 1.2e-05), dashjs_dynamic (-0.037, p_adj 0.0011)
* B rebuffer_s worse vs robustmpc (-0.339, p_adj 0.0025), bola (-0.260, p_adj 0.0025)
* B any_stall worse vs robustmpc (-0.059, p_adj 0.0011), bola (-0.073, p_adj 3.1e-05)
* B longest_stall_s worse vs bola (-0.522, p_adj 5.1e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.297, p_adj 7.8e-15), bba0 (-0.818, p_adj 2.6e-31)
* C (trade-off) switches worse vs dashjs_throughput (-3.276, p_adj 7.6e-57), hlsjs (-8.514, p_adj 6e-91), festive (-7.386, p_adj 7.7e-94), robustmpc (-3.129, p_adj 2.1e-46), pensieve_v12 (-2.025, p_adj 8.3e-25), pensieve_ctrl13 (-2.420, p_adj 4.2e-36)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.217, p_adj 1.5e-53), hlsjs (-0.510, p_adj 4.1e-91), festive (-0.608, p_adj 1.4e-96), robustmpc (-0.232, p_adj 5.9e-59), pensieve_v12 (-0.236, p_adj 3.4e-54), pensieve_ctrl13 (-0.250, p_adj 5.8e-57)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.093, p_adj 1.3e-47), hlsjs (-3.678, p_adj 3.6e-84), festive (-3.607, p_adj 3.6e-84), robustmpc (-2.610, p_adj 1.4e-64), pensieve_v12 (-0.731, p_adj 2.4e-10), pensieve_ctrl13 (-0.815, p_adj 2.4e-12)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.162, p_adj 0.0053)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.147, p_adj 2.5e-13)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.678, p_adj 1.4e-06)


### irish4g / o3_t2_ff2
* A1 mean easy vs bba0: tie (+0.386, p 0.07)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.094
* A2 p1203_o46 worse vs dashjs_throughput (-0.039, p_adj 8.9e-06), dashjs_dynamic (-0.028, p_adj 0.0031)
* B any_stall worse vs bola (-0.042, p_adj 0.013)
* B longest_stall_s worse vs bola (-0.358, p_adj 0.0013)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.352, p_adj 7.9e-25), bba0 (-0.873, p_adj 4.7e-38)
* C (trade-off) switches worse vs dashjs_throughput (-3.339, p_adj 1.8e-59), hlsjs (-8.576, p_adj 3.3e-92), festive (-7.449, p_adj 3e-94), robustmpc (-3.192, p_adj 1.4e-50), pensieve_v12 (-2.088, p_adj 1.9e-26), pensieve_ctrl13 (-2.483, p_adj 1.9e-37)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.230, p_adj 1.5e-57), hlsjs (-0.523, p_adj 1e-92), festive (-0.621, p_adj 1.1e-96), robustmpc (-0.245, p_adj 2.2e-65), pensieve_v12 (-0.248, p_adj 3.7e-57), pensieve_ctrl13 (-0.262, p_adj 4.6e-59)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.117, p_adj 1.5e-49), hlsjs (-3.702, p_adj 3.3e-86), festive (-3.631, p_adj 3.3e-86), robustmpc (-2.634, p_adj 4.4e-66), pensieve_v12 (-0.754, p_adj 4.5e-11), pensieve_ctrl13 (-0.839, p_adj 8.4e-13)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.117, p_adj 5.9e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.513, p_adj 0.00013)


### irish4g / o3_t2_norc
* A1 mean easy vs bba0: tie (+0.470, p 0.057)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.073
* A2 p1203_o46 worse vs dashjs_throughput (-0.044, p_adj 3.3e-06), dashjs_dynamic (-0.032, p_adj 0.00039)
* B rebuffer_s worse vs robustmpc (-0.322, p_adj 0.011), bola (-0.242, p_adj 0.011)
* B any_stall worse vs robustmpc (-0.056, p_adj 0.0019), bola (-0.069, p_adj 7.6e-05)
* B longest_stall_s worse vs bola (-0.478, p_adj 1.6e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.276, p_adj 4e-16), bba0 (-0.797, p_adj 2.6e-30)
* C (trade-off) switches worse vs dashjs_throughput (-3.159, p_adj 1.7e-55), hlsjs (-8.397, p_adj 7.8e-91), festive (-7.269, p_adj 5.4e-94), robustmpc (-3.012, p_adj 2e-45), pensieve_v12 (-1.908, p_adj 4.6e-23), pensieve_ctrl13 (-2.303, p_adj 4.6e-34)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.208, p_adj 8.8e-52), hlsjs (-0.501, p_adj 4e-91), festive (-0.599, p_adj 1.1e-96), robustmpc (-0.223, p_adj 2.9e-57), pensieve_v12 (-0.227, p_adj 6.6e-53), pensieve_ctrl13 (-0.241, p_adj 3.3e-56)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.063, p_adj 1.5e-47), hlsjs (-3.647, p_adj 5.1e-84), festive (-3.576, p_adj 5.1e-84), robustmpc (-2.580, p_adj 6.3e-64), pensieve_v12 (-0.700, p_adj 3.2e-10), pensieve_ctrl13 (-0.785, p_adj 3.1e-12)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.145, p_adj 0.036)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.144, p_adj 9e-13)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.634, p_adj 4.8e-06)


### irish4g / o2_t2_sf15
* A1 mean easy vs bba0: tie (+0.458, p 0.062)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.078
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A2 p1203_o46 worse vs dashjs_throughput (-0.047, p_adj 4e-06), dashjs_dynamic (-0.036, p_adj 0.00047)
* B rebuffer_s worse vs robustmpc (-0.357, p_adj 0.0076), bola (-0.277, p_adj 0.0076)
* B any_stall worse vs robustmpc (-0.054, p_adj 0.0023), bola (-0.068, p_adj 7.4e-05)
* B longest_stall_s worse vs bola (-0.508, p_adj 1.2e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.273, p_adj 1.3e-17), bba0 (-0.795, p_adj 1.1e-31)
* C (trade-off) switches worse vs dashjs_throughput (-3.232, p_adj 5.2e-58), hlsjs (-8.469, p_adj 3.9e-91), festive (-7.342, p_adj 5.3e-94), robustmpc (-3.085, p_adj 1.6e-46), pensieve_v12 (-1.981, p_adj 2.4e-24), pensieve_ctrl13 (-2.376, p_adj 7.2e-35)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.216, p_adj 5.6e-54), hlsjs (-0.509, p_adj 4e-91), festive (-0.607, p_adj 2.2e-96), robustmpc (-0.231, p_adj 8.3e-60), pensieve_v12 (-0.235, p_adj 4.6e-55), pensieve_ctrl13 (-0.249, p_adj 1.7e-57)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.025, p_adj 1.2e-46), hlsjs (-3.610, p_adj 1e-83), festive (-3.539, p_adj 1e-83), robustmpc (-2.542, p_adj 2.8e-63), pensieve_v12 (-0.663, p_adj 1.4e-08), pensieve_ctrl13 (-0.747, p_adj 6.4e-11)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.180, p_adj 0.016)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.142, p_adj 9.3e-13)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.664, p_adj 2.3e-06)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| c_rb8 | 5 | 0 | 0 | no |
| o3_t2 | 5 | 0 | 0 | no |
| o2_t2 | 5 | 0 | 0 | no |
| o1_t2 | 5 | 0 | 0 | no |
| o3_t3 | 5 | 0 | 0 | no |
| o2_t3 | 5 | 0 | 0 | no |
| o3_t2_ff2 | 7 | 0 | 0 | no |
| o3_t2_norc | 6 | 0 | 0 | no |
| o2_t2_sf15 | 6 | 0 | 0 | no |

### v3pool / E
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.762 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.083, p_adj 0.0011), pensieve_ctrl13 (-0.052, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.130, p_adj 7.2e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.713, p_adj 2.7e-30), dashjs_dynamic (-1.131, p_adj 0.0022), hlsjs (-7.059, p_adj 2.3e-40), festive (-5.785, p_adj 6.8e-43), robustmpc (-3.076, p_adj 1.6e-21), pensieve_v12 (-1.201, p_adj 4.6e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 3.5e-34), hlsjs (-0.248, p_adj 2e-41), festive (-0.318, p_adj 8e-48), robustmpc (-0.135, p_adj 1.4e-24), pensieve_v12 (-0.072, p_adj 9.3e-17)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.405, p_adj 1.4e-27), hlsjs (-3.578, p_adj 1.5e-38), festive (-3.453, p_adj 1.8e-38), robustmpc (-2.564, p_adj 1.6e-30)


### v3pool / c_rb8
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.487 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.376, p_adj 1.7e-14)
* C (trade-off) switches worse vs dashjs_throughput (-3.886, p_adj 2.8e-33), dashjs_dynamic (-1.304, p_adj 0.00037), hlsjs (-7.232, p_adj 2.1e-41), festive (-5.958, p_adj 7.5e-44), robustmpc (-3.249, p_adj 7.7e-24), pensieve_v12 (-1.374, p_adj 8.3e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.130, p_adj 7.4e-37), hlsjs (-0.247, p_adj 1.5e-41), festive (-0.317, p_adj 8e-48), robustmpc (-0.134, p_adj 4.9e-24), pensieve_v12 (-0.071, p_adj 7.6e-17)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.526, p_adj 3.3e-29), hlsjs (-3.699, p_adj 4.9e-39), festive (-3.574, p_adj 5e-39), robustmpc (-2.685, p_adj 6.8e-31)


### v3pool / o3_t2
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.439 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.419, p_adj 1.8e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.595, p_adj 1e-30), dashjs_dynamic (-1.014, p_adj 0.003), hlsjs (-6.941, p_adj 2.6e-41), festive (-5.668, p_adj 3.6e-43), robustmpc (-2.958, p_adj 5.1e-22), pensieve_v12 (-1.083, p_adj 8e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.120, p_adj 1.6e-33), hlsjs (-0.237, p_adj 2.2e-41), festive (-0.307, p_adj 1.4e-47), robustmpc (-0.124, p_adj 1.4e-22), pensieve_v12 (-0.061, p_adj 1.3e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.429, p_adj 4.9e-28), hlsjs (-3.602, p_adj 1.2e-38), festive (-3.478, p_adj 1.8e-38), robustmpc (-2.588, p_adj 3.2e-30)


### v3pool / o2_t2
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.493 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.408, p_adj 3.3e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.751, p_adj 1.4e-31), dashjs_dynamic (-1.170, p_adj 0.0011), hlsjs (-7.097, p_adj 2.4e-41), festive (-5.824, p_adj 2.6e-43), robustmpc (-3.114, p_adj 9.5e-23), pensieve_v12 (-1.239, p_adj 8.7e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.124, p_adj 3.3e-35), hlsjs (-0.241, p_adj 1.9e-41), festive (-0.311, p_adj 1.3e-47), robustmpc (-0.128, p_adj 2e-23), pensieve_v12 (-0.065, p_adj 2.7e-15)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.491, p_adj 8.5e-29), hlsjs (-3.664, p_adj 1.2e-38), festive (-3.540, p_adj 1.3e-38), robustmpc (-2.651, p_adj 2.1e-30)


### v3pool / o1_t2
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.488 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.380, p_adj 1.3e-14)
* C (trade-off) switches worse vs dashjs_throughput (-3.858, p_adj 4.5e-33), dashjs_dynamic (-1.277, p_adj 0.00048), hlsjs (-7.204, p_adj 2.1e-41), festive (-5.931, p_adj 7.8e-44), robustmpc (-3.221, p_adj 9.2e-24), pensieve_v12 (-1.346, p_adj 1.3e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.129, p_adj 8.5e-37), hlsjs (-0.246, p_adj 1.6e-41), festive (-0.316, p_adj 8e-48), robustmpc (-0.133, p_adj 5.5e-24), pensieve_v12 (-0.070, p_adj 1.3e-16)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.495, p_adj 3.8e-29), hlsjs (-3.668, p_adj 4.9e-39), festive (-3.543, p_adj 5e-39), robustmpc (-2.654, p_adj 7.2e-31)


### v3pool / o3_t3
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.401 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.421, p_adj 1.8e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.550, p_adj 3.3e-30), dashjs_dynamic (-0.969, p_adj 0.0042), hlsjs (-6.896, p_adj 8e-41), festive (-5.623, p_adj 1.1e-42), robustmpc (-2.913, p_adj 2.4e-21), pensieve_v12 (-1.038, p_adj 0.0002)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.118, p_adj 2.5e-33), hlsjs (-0.234, p_adj 2.2e-41), festive (-0.305, p_adj 1.5e-47), robustmpc (-0.121, p_adj 8.5e-22), pensieve_v12 (-0.058, p_adj 3.3e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.391, p_adj 1.6e-27), hlsjs (-3.564, p_adj 3.3e-38), festive (-3.439, p_adj 3.8e-38), robustmpc (-2.550, p_adj 1.1e-29)


### v3pool / o2_t3
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.411, p_adj 3.2e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.723, p_adj 4.1e-31), dashjs_dynamic (-1.142, p_adj 0.0015), hlsjs (-7.069, p_adj 6.5e-41), festive (-5.796, p_adj 5.2e-43), robustmpc (-3.087, p_adj 3.3e-22), pensieve_v12 (-1.211, p_adj 1.5e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.122, p_adj 5.2e-35), hlsjs (-0.239, p_adj 1.9e-41), festive (-0.309, p_adj 1.4e-47), robustmpc (-0.125, p_adj 1.1e-22), pensieve_v12 (-0.063, p_adj 5.4e-15)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.478, p_adj 2.3e-28), hlsjs (-3.651, p_adj 2.1e-38), festive (-3.526, p_adj 2.1e-38), robustmpc (-2.637, p_adj 4.8e-30)


### v3pool / o3_t2_ff2
* A1 mean easy vs hlsjs: tie (+1.366, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.213, p 0.21)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.184
* A1 scenario norway_3g:train: -1.439 vs best competitor -1.244
* A1 scenario belgium_4g:train: 6.635 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.123, p_adj 0.0064), bba0 (-0.459, p_adj 3.7e-18)
* C (trade-off) switches worse vs dashjs_throughput (-3.734, p_adj 1.5e-32), dashjs_dynamic (-1.152, p_adj 0.00091), hlsjs (-7.080, p_adj 3.6e-42), festive (-5.806, p_adj 1.1e-43), robustmpc (-3.097, p_adj 1.9e-23), pensieve_v12 (-1.221, p_adj 1.4e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.135, p_adj 8e-35), hlsjs (-0.252, p_adj 3e-43), festive (-0.322, p_adj 1.4e-47), robustmpc (-0.139, p_adj 9.4e-26), pensieve_v12 (-0.076, p_adj 1.1e-15)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.464, p_adj 1.9e-28), hlsjs (-3.637, p_adj 2.7e-39), festive (-3.512, p_adj 4.2e-39), robustmpc (-2.623, p_adj 1.2e-30)


### v3pool / o3_t2_norc
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.439 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.139 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.302 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.420, p_adj 6.3e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.561, p_adj 1.3e-30), dashjs_dynamic (-0.979, p_adj 0.004), hlsjs (-6.907, p_adj 3.1e-41), festive (-5.633, p_adj 3.2e-43), robustmpc (-2.924, p_adj 8.7e-22), pensieve_v12 (-1.048, p_adj 0.00011)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.116, p_adj 3.6e-33), hlsjs (-0.233, p_adj 2.2e-41), festive (-0.303, p_adj 1.4e-47), robustmpc (-0.120, p_adj 6.4e-22), pensieve_v12 (-0.057, p_adj 2.4e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.370, p_adj 1.3e-27), hlsjs (-3.543, p_adj 1.2e-38), festive (-3.419, p_adj 1.8e-38), robustmpc (-2.529, p_adj 5.7e-30)


### v3pool / o2_t2_sf15
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.507 vs best competitor -1.244
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.083, p_adj 0.039), bba0 (-0.419, p_adj 1.5e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.616, p_adj 6e-31), dashjs_dynamic (-1.035, p_adj 0.0033), hlsjs (-6.962, p_adj 2.5e-41), festive (-5.689, p_adj 3.1e-43), robustmpc (-2.979, p_adj 1.1e-21), pensieve_v12 (-1.104, p_adj 5.8e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.119, p_adj 3e-34), hlsjs (-0.236, p_adj 2.2e-41), festive (-0.306, p_adj 2.9e-47), robustmpc (-0.123, p_adj 7.3e-22), pensieve_v12 (-0.060, p_adj 1.9e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.367, p_adj 1.2e-27), hlsjs (-3.540, p_adj 1.9e-38), festive (-3.415, p_adj 1.9e-38), robustmpc (-2.526, p_adj 2e-29)


## Overall: PASS on all three parts

* E: no (none)
* c_rb8: no (none)
* o3_t2: no (none)
* o2_t2: no (none)
* o1_t2: no (none)
* o3_t3: no (none)
* o2_t3: no (none)
* o3_t2_ff2: no (none)
* o3_t2_norc: no (none)
* o2_t2_sf15: no (none)
