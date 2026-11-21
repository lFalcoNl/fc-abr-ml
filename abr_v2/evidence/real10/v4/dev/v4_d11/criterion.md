# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d11/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| s1_ff15 | 11 | 0 | 0 | no |
| w_sf2_ff15 | 5 | 0 | 2 | no |
| w_sf25_ff15 | 5 | 0 | 2 | no |
| w_sf2_ff1 | 5 | 0 | 4 | no |
| w_sf2_ff075 | 4 | 1 | 5 | no |
| w_sf3_ff1 | 5 | 0 | 4 | no |
| w_sf2_ff1_s0 | 5 | 0 | 3 | no |
| w_sf2_ff1_fas | 4 | 0 | 4 | no |
| w_sf2_ff1_s0_fas | 4 | 1 | 3 | no |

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


### all / s1_ff15
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario norway_3g:train: -1.408 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.907 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.402 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.815 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.192, p_adj 1.2e-25), bba0 (-0.652, p_adj 1.2e-52)
* C (trade-off) switches worse vs dashjs_throughput (-3.548, p_adj 2.5e-109), hlsjs (-8.164, p_adj 8.8e-136), festive (-6.989, p_adj 3.4e-140), robustmpc (-3.240, p_adj 1.3e-80), pensieve_v12 (-1.883, p_adj 1.5e-34), pensieve_ctrl13 (-1.625, p_adj 5.8e-27)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.209, p_adj 2.8e-107), hlsjs (-0.444, p_adj 1.4e-135), festive (-0.532, p_adj 7.2e-143), robustmpc (-0.220, p_adj 8.6e-103), pensieve_v12 (-0.202, p_adj 7.1e-80), pensieve_ctrl13 (-0.187, p_adj 1.3e-58)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.131, p_adj 7.3e-79), hlsjs (-3.580, p_adj 3.5e-126), festive (-3.491, p_adj 3.5e-126), robustmpc (-2.530, p_adj 4e-97), pensieve_v12 (-0.416, p_adj 1.3e-06), pensieve_ctrl13 (-0.165, p_adj 0.00034)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.044, p_adj 0.0025)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.393, p_adj 0.0015), festive (-0.562, p_adj 0.0045)


### all / w_sf2_ff15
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


### all / w_sf25_ff15
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.982 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.118 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.672, p_adj 0.00024)
* B stall_events worse vs robustmpc (-0.059, p_adj 0.012)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.119, p_adj 5e-06), bba0 (-0.580, p_adj 3.4e-44)
* C (trade-off) switches worse vs dashjs_throughput (-3.811, p_adj 5.4e-106), dashjs_dynamic (-0.388, p_adj 0.018), hlsjs (-8.427, p_adj 9.3e-135), festive (-7.251, p_adj 1.2e-139), robustmpc (-3.503, p_adj 4.5e-81), pensieve_v12 (-2.146, p_adj 1e-40), pensieve_ctrl13 (-1.887, p_adj 1.2e-33)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.215, p_adj 1.3e-108), hlsjs (-0.450, p_adj 1.7e-133), festive (-0.539, p_adj 5.7e-144), robustmpc (-0.226, p_adj 2e-101), pensieve_v12 (-0.208, p_adj 6.5e-82), pensieve_ctrl13 (-0.193, p_adj 2.4e-67)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.322, p_adj 3.3e-83), hlsjs (-3.771, p_adj 1.6e-124), festive (-3.683, p_adj 1.6e-124), robustmpc (-2.721, p_adj 8e-99), pensieve_v12 (-0.608, p_adj 1.7e-11), pensieve_ctrl13 (-0.356, p_adj 1.2e-06)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.505, p_adj 0.0026), festive (-0.401, p_adj 0.034)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.028, p_adj 0.026), festive (-0.083, p_adj 5.7e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.513, p_adj 2.5e-06), festive (-0.682, p_adj 0.00012)


### all / w_sf2_ff1
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.270 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.873 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.358 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.856, p_adj 2.9e-07)
* B stall_events worse vs robustmpc (-0.094, p_adj 0.00013)
* B any_stall worse vs robustmpc (-0.051, p_adj 0.0012)
* B longest_stall_s worse vs robustmpc (-0.056, p_adj 1.4e-24)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.034, p_adj 0.044), bba0 (-0.494, p_adj 3.6e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.420, p_adj 1.6e-92), hlsjs (-8.035, p_adj 4.8e-132), festive (-6.860, p_adj 1.2e-138), robustmpc (-3.111, p_adj 4.7e-67), pensieve_v12 (-1.754, p_adj 3.4e-30), pensieve_ctrl13 (-1.496, p_adj 4.5e-24)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.180, p_adj 2.1e-90), hlsjs (-0.416, p_adj 2.2e-131), festive (-0.504, p_adj 1.1e-143), robustmpc (-0.191, p_adj 7.5e-83), pensieve_v12 (-0.173, p_adj 2.4e-70), pensieve_ctrl13 (-0.159, p_adj 7e-57)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.187, p_adj 1.6e-76), hlsjs (-3.636, p_adj 2.3e-122), festive (-3.547, p_adj 2.3e-122), robustmpc (-2.586, p_adj 1.7e-95), pensieve_v12 (-0.472, p_adj 3.8e-08), pensieve_ctrl13 (-0.221, p_adj 0.00015)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.689, p_adj 8.2e-06), festive (-0.585, p_adj 0.0012)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.059, p_adj 1.7e-05), festive (-0.114, p_adj 2.7e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.681, p_adj 4.7e-10), festive (-0.850, p_adj 7e-07)


### all / w_sf2_ff075
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.380 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.091 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.554 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.019, p_adj 0.046)
* B rebuffer_s worse vs robustmpc (-1.078, p_adj 8.6e-11)
* B stall_events worse vs robustmpc (-0.163, p_adj 3.9e-09)
* B any_stall worse vs robustmpc (-0.088, p_adj 7.6e-08), pensieve_v12 (-0.034, p_adj 0.028)
* B longest_stall_s worse vs robustmpc (-0.182, p_adj 2.9e-18)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.376, p_adj 2.2e-20)
* C (trade-off) switches worse vs dashjs_throughput (-3.422, p_adj 1.4e-91), hlsjs (-8.038, p_adj 3.9e-131), festive (-6.862, p_adj 3.1e-138), robustmpc (-3.114, p_adj 1.9e-66), pensieve_v12 (-1.757, p_adj 7.5e-31), pensieve_ctrl13 (-1.498, p_adj 1.8e-24)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.188, p_adj 7.4e-90), hlsjs (-0.424, p_adj 1e-130), festive (-0.512, p_adj 7.1e-144), robustmpc (-0.199, p_adj 5.7e-82), pensieve_v12 (-0.181, p_adj 1.1e-74), pensieve_ctrl13 (-0.167, p_adj 7.4e-61)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.155, p_adj 9.9e-74), hlsjs (-3.604, p_adj 1.1e-120), festive (-3.515, p_adj 1.1e-120), robustmpc (-2.554, p_adj 3e-93), pensieve_v12 (-0.440, p_adj 2.5e-07), pensieve_ctrl13 (-0.189, p_adj 0.00083)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.910, p_adj 4.8e-10), festive (-0.807, p_adj 9e-06)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.097, p_adj 5.8e-05), festive (-0.023, p_adj 0.017)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.096, p_adj 3e-10), dashjs_dynamic (-0.056, p_adj 0.00027), festive (-0.150, p_adj 3.4e-18)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.807, p_adj 5e-14), festive (-0.976, p_adj 9.5e-09)


### all / w_sf3_ff1
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.270 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.943 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.415 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.920, p_adj 3e-09)
* B stall_events worse vs robustmpc (-0.122, p_adj 1.4e-06)
* B any_stall worse vs robustmpc (-0.060, p_adj 0.00022)
* B longest_stall_s worse vs robustmpc (-0.070, p_adj 4.5e-23)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.461, p_adj 2.3e-30)
* C (trade-off) switches worse vs dashjs_throughput (-3.537, p_adj 2e-93), hlsjs (-8.152, p_adj 1.1e-131), festive (-6.977, p_adj 8.2e-139), robustmpc (-3.229, p_adj 1.1e-68), pensieve_v12 (-1.871, p_adj 2.6e-31), pensieve_ctrl13 (-1.613, p_adj 2.8e-27)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.190, p_adj 8e-94), hlsjs (-0.425, p_adj 1.3e-131), festive (-0.514, p_adj 8e-144), robustmpc (-0.201, p_adj 3.7e-86), pensieve_v12 (-0.183, p_adj 1.1e-72), pensieve_ctrl13 (-0.168, p_adj 2.5e-60)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.250, p_adj 7.9e-79), hlsjs (-3.700, p_adj 1.8e-122), festive (-3.611, p_adj 1.6e-122), robustmpc (-2.650, p_adj 4.4e-97), pensieve_v12 (-0.536, p_adj 2.4e-09), pensieve_ctrl13 (-0.284, p_adj 9.6e-06)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.753, p_adj 1.5e-07), festive (-0.649, p_adj 0.00015)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.056, p_adj 0.0096)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.068, p_adj 1.6e-06), dashjs_dynamic (-0.028, p_adj 0.042), festive (-0.123, p_adj 1.2e-13)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.695, p_adj 4.4e-11), festive (-0.864, p_adj 2e-07)


### all / w_sf2_ff1_s0
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.502 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.188 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.873 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.177 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.619, p_adj 3.2e-06)
* B stall_events worse vs robustmpc (-0.085, p_adj 0.00057)
* B any_stall worse vs robustmpc (-0.051, p_adj 0.0012)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.060, p_adj 0.0017), bba0 (-0.520, p_adj 5e-34)
* C (trade-off) switches worse vs dashjs_throughput (-3.578, p_adj 1e-96), hlsjs (-8.193, p_adj 4.1e-132), festive (-7.018, p_adj 1.2e-138), robustmpc (-3.270, p_adj 3e-70), pensieve_v12 (-1.912, p_adj 2e-34), pensieve_ctrl13 (-1.654, p_adj 3.1e-27)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.188, p_adj 1.4e-92), hlsjs (-0.423, p_adj 2.2e-131), festive (-0.511, p_adj 1.1e-143), robustmpc (-0.199, p_adj 1.1e-84), pensieve_v12 (-0.181, p_adj 1.1e-72), pensieve_ctrl13 (-0.166, p_adj 9.5e-59)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.301, p_adj 2.4e-80), hlsjs (-3.751, p_adj 1.5e-122), festive (-3.662, p_adj 1.5e-122), robustmpc (-2.701, p_adj 6e-97), pensieve_v12 (-0.587, p_adj 5.8e-11), pensieve_ctrl13 (-0.336, p_adj 2.9e-06)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.452, p_adj 4e-05), festive (-0.349, p_adj 0.0039)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.059, p_adj 1.7e-05), festive (-0.114, p_adj 2.7e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.566, p_adj 4.8e-09), festive (-0.735, p_adj 1.6e-06)


### all / w_sf2_ff1_fas
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.506 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.822 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.295 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.788, p_adj 2e-06)
* B stall_events worse vs robustmpc (-0.078, p_adj 0.00076)
* B any_stall worse vs robustmpc (-0.051, p_adj 0.0012)
* B longest_stall_s worse vs robustmpc (-0.044, p_adj 4.3e-26)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.060, p_adj 0.00086), bba0 (-0.521, p_adj 6.1e-35)
* C (trade-off) switches worse vs dashjs_throughput (-3.412, p_adj 1.8e-94), hlsjs (-8.027, p_adj 5.2e-132), festive (-6.852, p_adj 1.2e-138), robustmpc (-3.104, p_adj 8e-68), pensieve_v12 (-1.746, p_adj 1.5e-30), pensieve_ctrl13 (-1.488, p_adj 8.8e-24)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.183, p_adj 1.2e-92), hlsjs (-0.418, p_adj 2.7e-131), festive (-0.506, p_adj 1.1e-143), robustmpc (-0.194, p_adj 7.1e-85), pensieve_v12 (-0.175, p_adj 5.4e-71), pensieve_ctrl13 (-0.161, p_adj 9.8e-57)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.179, p_adj 1e-77), hlsjs (-3.628, p_adj 1.1e-122), festive (-3.539, p_adj 1.1e-122), robustmpc (-2.578, p_adj 3.1e-96), pensieve_v12 (-0.464, p_adj 3.3e-08), pensieve_ctrl13 (-0.213, p_adj 0.0002)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.621, p_adj 2.8e-05), festive (-0.517, p_adj 0.0037)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.059, p_adj 1.7e-05), festive (-0.114, p_adj 2.7e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.669, p_adj 1.7e-09), festive (-0.838, p_adj 7.4e-07)


### all / w_sf2_ff1_s0_fas
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.487 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.810 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.336 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.019, p_adj 0.023)
* B rebuffer_s worse vs robustmpc (-0.501, p_adj 7.8e-05)
* B stall_events worse vs robustmpc (-0.053, p_adj 0.018)
* B any_stall worse vs robustmpc (-0.051, p_adj 0.0012)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.097, p_adj 4.8e-06), bba0 (-0.558, p_adj 4.5e-38)
* C (trade-off) switches worse vs dashjs_throughput (-3.669, p_adj 5e-99), dashjs_dynamic (-0.246, p_adj 0.048), hlsjs (-8.284, p_adj 3e-132), festive (-7.109, p_adj 2e-138), robustmpc (-3.361, p_adj 1.3e-73), pensieve_v12 (-2.003, p_adj 1.4e-36), pensieve_ctrl13 (-1.745, p_adj 7.2e-29)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.193, p_adj 1.9e-94), hlsjs (-0.429, p_adj 2.4e-131), festive (-0.517, p_adj 1.1e-143), robustmpc (-0.204, p_adj 8.9e-88), pensieve_v12 (-0.186, p_adj 2.7e-74), pensieve_ctrl13 (-0.172, p_adj 1.5e-59)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.375, p_adj 5e-82), hlsjs (-3.825, p_adj 6.4e-123), festive (-3.736, p_adj 6.4e-123), robustmpc (-2.775, p_adj 7.4e-99), pensieve_v12 (-0.661, p_adj 3.4e-12), pensieve_ctrl13 (-0.410, p_adj 2.4e-07)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.334, p_adj 0.00037), festive (-0.230, p_adj 0.016)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.059, p_adj 1.7e-05), festive (-0.114, p_adj 2.7e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.544, p_adj 6.5e-08), festive (-0.713, p_adj 5e-06)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| s1_ff15 | 4 | 0 | 3 | no |
| w_sf2_ff15 | 1 | 0 | 7 | no |
| w_sf25_ff15 | 1 | 1 | 7 | no |
| w_sf2_ff1 | 1 | 1 | 8 | no |
| w_sf2_ff075 | 1 | 3 | 8 | no |
| w_sf3_ff1 | 1 | 0 | 8 | no |
| w_sf2_ff1_s0 | 1 | 1 | 8 | no |
| w_sf2_ff1_fas | 1 | 1 | 8 | no |
| w_sf2_ff1_s0_fas | 1 | 1 | 7 | no |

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


### irish4g / s1_ff15
* A1 mean easy vs bba0: tie (+0.411, p 0.061)
* A1 per-session easy vs bba0: won 19/26, median +0.301, p 0.066
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.675, p_adj 0.0048), bola (-0.595, p_adj 0.0048)
* B longest_stall_s worse vs bola (-0.662, p_adj 1.6e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.213, p_adj 2.3e-18), bba0 (-0.735, p_adj 2.4e-35)
* C (trade-off) switches worse vs dashjs_throughput (-3.488, p_adj 1.8e-73), hlsjs (-8.725, p_adj 1.3e-92), festive (-7.598, p_adj 3.5e-95), robustmpc (-3.341, p_adj 2.4e-56), pensieve_v12 (-2.237, p_adj 7.7e-31), pensieve_ctrl13 (-2.632, p_adj 2.2e-42)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.240, p_adj 1.6e-74), hlsjs (-0.533, p_adj 3.5e-93), festive (-0.631, p_adj 1e-96), robustmpc (-0.255, p_adj 1.3e-74), pensieve_v12 (-0.259, p_adj 9.8e-68), pensieve_ctrl13 (-0.273, p_adj 2.8e-67)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.076, p_adj 7e-52), hlsjs (-3.661, p_adj 1.6e-86), festive (-3.590, p_adj 1.6e-86), robustmpc (-2.593, p_adj 6.8e-68), pensieve_v12 (-0.714, p_adj 2.3e-10), pensieve_ctrl13 (-0.798, p_adj 4.3e-13)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.098, p_adj 9.7e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.818, p_adj 7.1e-05)


### irish4g / w_sf2_ff15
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


### irish4g / w_sf25_ff15
* A1 scenario ireland_4g:train_B: -0.118 vs best competitor 0.596
* A2 qoe_sw4 worse vs robustmpc (-0.011, p_adj 0.0026)
* B rebuffer_s worse vs robustmpc (-0.916, p_adj 9.6e-06), bola (-0.836, p_adj 9.6e-06)
* B stall_events worse vs robustmpc (-0.093, p_adj 0.0043)
* B any_stall worse vs robustmpc (-0.041, p_adj 0.02), bola (-0.054, p_adj 0.0011)
* B longest_stall_s worse vs robustmpc (-0.017, p_adj 1.6e-19), bola (-0.768, p_adj 1.5e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.156, p_adj 2.4e-08), bba0 (-0.677, p_adj 1.1e-31)
* C (trade-off) switches worse vs dashjs_throughput (-3.664, p_adj 1.2e-71), hlsjs (-8.902, p_adj 1.7e-92), festive (-7.775, p_adj 4.6e-95), robustmpc (-3.517, p_adj 6.9e-56), pensieve_v12 (-2.414, p_adj 6.1e-34), pensieve_ctrl13 (-2.808, p_adj 4e-47)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.248, p_adj 1.2e-75), hlsjs (-0.541, p_adj 9.3e-93), festive (-0.639, p_adj 5e-97), robustmpc (-0.263, p_adj 3e-74), pensieve_v12 (-0.267, p_adj 2.7e-69), pensieve_ctrl13 (-0.281, p_adj 3.4e-70)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.220, p_adj 5.6e-55), hlsjs (-3.805, p_adj 2.6e-86), festive (-3.734, p_adj 2.4e-86), robustmpc (-2.737, p_adj 3.4e-69), pensieve_v12 (-0.858, p_adj 2.7e-14), pensieve_ctrl13 (-0.942, p_adj 8.5e-16)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.739, p_adj 0.00015)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.129, p_adj 2.1e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.924, p_adj 1.6e-06)


### irish4g / w_sf2_ff1
* A1 scenario ireland_4g:train_B: -0.358 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.017, p_adj 0.029)
* B rebuffer_s worse vs robustmpc (-1.151, p_adj 5.1e-09), bola (-1.071, p_adj 8.3e-09)
* B stall_events worse vs robustmpc (-0.137, p_adj 2.4e-05), bola (-0.080, p_adj 0.0019)
* B any_stall worse vs robustmpc (-0.078, p_adj 2.7e-05), bola (-0.092, p_adj 2.4e-07)
* B longest_stall_s worse vs robustmpc (-0.235, p_adj 6.1e-13), bola (-0.986, p_adj 1.8e-11)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.057, p_adj 0.0036), bba0 (-0.578, p_adj 2.4e-22)
* C (trade-off) switches worse vs dashjs_throughput (-3.239, p_adj 7.5e-62), hlsjs (-8.476, p_adj 5.5e-91), festive (-7.349, p_adj 6.4e-95), robustmpc (-3.092, p_adj 5.8e-45), pensieve_v12 (-1.988, p_adj 8.5e-26), pensieve_ctrl13 (-2.383, p_adj 1.5e-37)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.212, p_adj 1.3e-62), hlsjs (-0.505, p_adj 1.7e-91), festive (-0.603, p_adj 6.9e-97), robustmpc (-0.227, p_adj 4.3e-62), pensieve_v12 (-0.231, p_adj 6.7e-61), pensieve_ctrl13 (-0.245, p_adj 9e-63)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.058, p_adj 3.5e-49), hlsjs (-3.642, p_adj 2.1e-84), festive (-3.571, p_adj 2.1e-84), robustmpc (-2.575, p_adj 1.2e-65), pensieve_v12 (-0.695, p_adj 9.9e-11), pensieve_ctrl13 (-0.780, p_adj 2e-12)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.974, p_adj 2.6e-06)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.031, p_adj 0.0089)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.166, p_adj 6.9e-16)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.141, p_adj 8.2e-09)


### irish4g / w_sf2_ff075
* A1 scenario ireland_4g:train_B: -0.554 vs best competitor 0.596
* A2 qoe_mu50 worse vs bola (-0.040, p_adj 1.2e-13)
* A2 p1203_o46 worse vs dashjs_throughput (-0.035, p_adj 0.0016), dashjs_dynamic (-0.024, p_adj 0.017)
* B rebuffer_s worse vs robustmpc (-1.453, p_adj 2e-13), bola (-1.374, p_adj 2e-13)
* B stall_events worse vs robustmpc (-0.220, p_adj 6e-10), bola (-0.163, p_adj 1.1e-07)
* B any_stall worse vs robustmpc (-0.125, p_adj 3e-10), bola (-0.139, p_adj 1.9e-12)
* B longest_stall_s worse vs robustmpc (-0.446, p_adj 5.2e-08), bola (-1.197, p_adj 1.2e-15)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.419, p_adj 2.2e-12)
* C (trade-off) switches worse vs dashjs_throughput (-3.266, p_adj 7.5e-62), hlsjs (-8.503, p_adj 3.6e-90), festive (-7.376, p_adj 5.3e-95), robustmpc (-3.119, p_adj 5.6e-45), pensieve_v12 (-2.015, p_adj 3.8e-27), pensieve_ctrl13 (-2.410, p_adj 9.6e-39)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.224, p_adj 5.2e-63), hlsjs (-0.517, p_adj 3.8e-91), festive (-0.615, p_adj 4.7e-97), robustmpc (-0.239, p_adj 9.7e-62), pensieve_v12 (-0.242, p_adj 4.7e-64), pensieve_ctrl13 (-0.256, p_adj 1.5e-66)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.005, p_adj 8.4e-47), hlsjs (-3.590, p_adj 5e-83), festive (-3.519, p_adj 5e-83), robustmpc (-2.522, p_adj 7.3e-64), pensieve_v12 (-0.642, p_adj 1.4e-09), pensieve_ctrl13 (-0.727, p_adj 7.3e-11)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-1.276, p_adj 2.6e-09)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.114, p_adj 3.6e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.083, p_adj 3.2e-05), festive (-0.214, p_adj 9.7e-22)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.352, p_adj 2.6e-11)


### irish4g / w_sf3_ff1
* A1 scenario ireland_4g:train_B: -0.415 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-1.249, p_adj 1.1e-11), bola (-1.169, p_adj 3.9e-11)
* B stall_events worse vs robustmpc (-0.176, p_adj 7.1e-08), bola (-0.119, p_adj 1.4e-05)
* B any_stall worse vs robustmpc (-0.092, p_adj 1.5e-06), bola (-0.105, p_adj 6.8e-09)
* B longest_stall_s worse vs robustmpc (-0.259, p_adj 7.5e-12), bola (-1.010, p_adj 2.6e-12)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.540, p_adj 7.2e-21)
* C (trade-off) switches worse vs dashjs_throughput (-3.378, p_adj 2.5e-62), hlsjs (-8.615, p_adj 8e-91), festive (-7.488, p_adj 3.2e-95), robustmpc (-3.231, p_adj 4.3e-46), pensieve_v12 (-2.127, p_adj 9.8e-27), pensieve_ctrl13 (-2.522, p_adj 1.7e-41)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.224, p_adj 1.6e-65), hlsjs (-0.517, p_adj 1.2e-91), festive (-0.615, p_adj 4.9e-97), robustmpc (-0.239, p_adj 2.4e-64), pensieve_v12 (-0.242, p_adj 2.6e-63), pensieve_ctrl13 (-0.256, p_adj 7.9e-66)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.168, p_adj 7.3e-52), hlsjs (-3.753, p_adj 1e-84), festive (-3.681, p_adj 7.1e-85), robustmpc (-2.685, p_adj 2e-67), pensieve_v12 (-0.805, p_adj 1.1e-12), pensieve_ctrl13 (-0.890, p_adj 1.7e-15)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-1.072, p_adj 5.1e-08)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.069, p_adj 0.00034)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.049, p_adj 0.0071), festive (-0.180, p_adj 1e-17)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.166, p_adj 1.4e-09)


### irish4g / w_sf2_ff1_s0
* A1 scenario ireland_4g:train_B: -0.177 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.025, p_adj 0.0042)
* B rebuffer_s worse vs robustmpc (-0.796, p_adj 1e-07), bola (-0.716, p_adj 1e-07)
* B stall_events worse vs robustmpc (-0.124, p_adj 0.00013), bola (-0.066, p_adj 0.0084)
* B any_stall worse vs robustmpc (-0.078, p_adj 2.7e-05), bola (-0.092, p_adj 2.4e-07)
* B longest_stall_s worse vs robustmpc (-0.066, p_adj 1.9e-14), bola (-0.817, p_adj 3e-10)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.090, p_adj 5.5e-05), bba0 (-0.611, p_adj 7.6e-24)
* C (trade-off) switches worse vs dashjs_throughput (-3.458, p_adj 1.4e-65), hlsjs (-8.695, p_adj 5.2e-91), festive (-7.568, p_adj 6.5e-95), robustmpc (-3.310, p_adj 3.4e-48), pensieve_v12 (-2.207, p_adj 7.5e-30), pensieve_ctrl13 (-2.602, p_adj 2.2e-41)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.222, p_adj 5.7e-64), hlsjs (-0.515, p_adj 1.7e-91), festive (-0.613, p_adj 6.9e-97), robustmpc (-0.237, p_adj 6.1e-64), pensieve_v12 (-0.241, p_adj 8.5e-63), pensieve_ctrl13 (-0.255, p_adj 2e-64)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.214, p_adj 1.9e-52), hlsjs (-3.798, p_adj 1.7e-84), festive (-3.727, p_adj 1.7e-84), robustmpc (-2.731, p_adj 4.2e-67), pensieve_v12 (-0.851, p_adj 5.7e-14), pensieve_ctrl13 (-0.936, p_adj 2e-15)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.619, p_adj 1.4e-05)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.017, p_adj 0.017)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.166, p_adj 6.9e-16)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.972, p_adj 2.2e-08)


### irish4g / w_sf2_ff1_fas
* A1 scenario ireland_4g:train_B: -0.295 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.024, p_adj 0.0064)
* B rebuffer_s worse vs robustmpc (-1.081, p_adj 2.9e-08), bola (-1.001, p_adj 2.9e-08)
* B stall_events worse vs robustmpc (-0.120, p_adj 0.00012), bola (-0.063, p_adj 0.0092)
* B any_stall worse vs robustmpc (-0.078, p_adj 2.7e-05), bola (-0.092, p_adj 2.4e-07)
* B longest_stall_s worse vs robustmpc (-0.238, p_adj 8.7e-14), bola (-0.989, p_adj 4.2e-11)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.084, p_adj 0.00012), bba0 (-0.605, p_adj 3.5e-24)
* C (trade-off) switches worse vs dashjs_throughput (-3.239, p_adj 2.4e-63), hlsjs (-8.476, p_adj 5.2e-91), festive (-7.349, p_adj 6.2e-95), robustmpc (-3.092, p_adj 1.1e-45), pensieve_v12 (-1.988, p_adj 2.4e-26), pensieve_ctrl13 (-2.383, p_adj 1.6e-37)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.215, p_adj 8.7e-64), hlsjs (-0.509, p_adj 1.7e-91), festive (-0.606, p_adj 6.9e-97), robustmpc (-0.230, p_adj 8.7e-64), pensieve_v12 (-0.234, p_adj 1.5e-61), pensieve_ctrl13 (-0.248, p_adj 5.1e-63)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.058, p_adj 3.2e-50), hlsjs (-3.642, p_adj 1.1e-84), festive (-3.571, p_adj 1.1e-84), robustmpc (-2.575, p_adj 3.5e-66), pensieve_v12 (-0.695, p_adj 8.5e-11), pensieve_ctrl13 (-0.780, p_adj 2.3e-12)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.904, p_adj 1e-05)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.014, p_adj 0.02)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.166, p_adj 6.9e-16)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.144, p_adj 5.2e-09)


### irish4g / w_sf2_ff1_s0_fas
* A1 scenario ireland_4g:train_B: 0.336 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.033, p_adj 0.00088)
* B rebuffer_s worse vs robustmpc (-0.652, p_adj 1.4e-06), bola (-0.573, p_adj 1.4e-06)
* B stall_events worse vs robustmpc (-0.092, p_adj 0.0038)
* B any_stall worse vs robustmpc (-0.078, p_adj 2.7e-05), bola (-0.092, p_adj 2.4e-07)
* B longest_stall_s worse vs robustmpc (-0.044, p_adj 4.6e-16), bola (-0.795, p_adj 2.1e-09)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.131, p_adj 3.3e-07), bba0 (-0.652, p_adj 1.1e-26)
* C (trade-off) switches worse vs dashjs_throughput (-3.581, p_adj 8e-68), hlsjs (-8.819, p_adj 5.1e-91), festive (-7.692, p_adj 6.1e-95), robustmpc (-3.434, p_adj 3.5e-51), pensieve_v12 (-2.331, p_adj 4.6e-32), pensieve_ctrl13 (-2.725, p_adj 2.3e-43)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.230, p_adj 2e-65), hlsjs (-0.524, p_adj 1.6e-91), festive (-0.621, p_adj 6.9e-97), robustmpc (-0.245, p_adj 4.3e-66), pensieve_v12 (-0.249, p_adj 5.9e-64), pensieve_ctrl13 (-0.263, p_adj 5e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.310, p_adj 5.8e-54), hlsjs (-3.895, p_adj 4.3e-85), festive (-3.824, p_adj 4.3e-85), robustmpc (-2.827, p_adj 1.4e-68), pensieve_v12 (-0.947, p_adj 2.7e-15), pensieve_ctrl13 (-1.032, p_adj 2.4e-17)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.475, p_adj 8.7e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.166, p_adj 6.9e-16)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.951, p_adj 4.4e-08)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| s1_ff15 | 12 | 0 | 0 | no |
| w_sf2_ff15 | 6 | 0 | 0 | no |
| w_sf25_ff15 | 6 | 0 | 0 | no |
| w_sf2_ff1 | 5 | 0 | 1 | no |
| w_sf2_ff075 | 3 | 0 | 1 | no |
| w_sf3_ff1 | 4 | 0 | 1 | no |
| w_sf2_ff1_s0 | 5 | 0 | 1 | no |
| w_sf2_ff1_fas | 4 | 0 | 1 | no |
| w_sf2_ff1_s0_fas | 4 | 0 | 1 | no |

### v3pool / E
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.762 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.083, p_adj 0.0011), pensieve_ctrl13 (-0.052, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.130, p_adj 7.2e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.713, p_adj 2.7e-30), dashjs_dynamic (-1.131, p_adj 0.0022), hlsjs (-7.059, p_adj 2.3e-40), festive (-5.785, p_adj 6.8e-43), robustmpc (-3.076, p_adj 1.6e-21), pensieve_v12 (-1.201, p_adj 4.6e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 3.5e-34), hlsjs (-0.248, p_adj 2e-41), festive (-0.318, p_adj 8e-48), robustmpc (-0.135, p_adj 1.4e-24), pensieve_v12 (-0.072, p_adj 9.3e-17)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.405, p_adj 1.4e-27), hlsjs (-3.578, p_adj 1.5e-38), festive (-3.453, p_adj 1.8e-38), robustmpc (-2.564, p_adj 1.6e-30)


### v3pool / s1_ff15
* A1 mean easy vs hlsjs: tie (+1.366, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.213, p 0.21)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario norway_3g:train: -1.408 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.907 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.402 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.815 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.148, p_adj 1e-10), bba0 (-0.484, p_adj 5.1e-22)
* C (trade-off) switches worse vs dashjs_throughput (-3.671, p_adj 3.4e-37), dashjs_dynamic (-1.090, p_adj 0.00056), hlsjs (-7.017, p_adj 1.1e-43), festive (-5.744, p_adj 1.1e-45), robustmpc (-3.035, p_adj 9e-26), pensieve_v12 (-1.159, p_adj 4.8e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.145, p_adj 9.5e-39), hlsjs (-0.261, p_adj 1.5e-44), festive (-0.331, p_adj 3.8e-47), robustmpc (-0.148, p_adj 5.6e-30), pensieve_v12 (-0.085, p_adj 1.2e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.242, p_adj 1.1e-28), hlsjs (-3.415, p_adj 6.1e-41), festive (-3.291, p_adj 6.1e-41), robustmpc (-2.401, p_adj 9.2e-31)


### v3pool / w_sf2_ff15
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


### v3pool / w_sf25_ff15
* A1 mean easy vs hlsjs: tie (+1.447, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.294, p 0.13)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.982 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.380, p_adj 2.7e-16)
* C (trade-off) switches worse vs dashjs_throughput (-4.111, p_adj 8.4e-36), dashjs_dynamic (-1.529, p_adj 4.8e-05), hlsjs (-7.457, p_adj 9.4e-43), festive (-6.183, p_adj 4.5e-45), robustmpc (-3.474, p_adj 9.3e-27), pensieve_v12 (-1.599, p_adj 8.7e-09)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.147, p_adj 2.8e-38), hlsjs (-0.264, p_adj 1.4e-42), festive (-0.334, p_adj 5.5e-48), robustmpc (-0.151, p_adj 2.2e-30), pensieve_v12 (-0.088, p_adj 1.8e-17), pensieve_ctrl13 (-0.015, p_adj 0.00047)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.529, p_adj 9.2e-30), hlsjs (-3.702, p_adj 1.2e-39), festive (-3.578, p_adj 1.2e-39), robustmpc (-2.689, p_adj 3.7e-31)


### v3pool / w_sf2_ff1
* A1 mean easy vs pensieve_ctrl13: tie (+0.343, p 0.052)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.270 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.873 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.055, p_adj 0.042)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.324, p_adj 1.1e-13)
* C (trade-off) switches worse vs dashjs_throughput (-3.789, p_adj 3.7e-32), dashjs_dynamic (-1.208, p_adj 0.0012), hlsjs (-7.135, p_adj 2.1e-41), festive (-5.862, p_adj 3.7e-44), robustmpc (-3.152, p_adj 2e-23), pensieve_v12 (-1.277, p_adj 2.1e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.116, p_adj 5.1e-34), hlsjs (-0.232, p_adj 1.1e-41), festive (-0.303, p_adj 8e-48), robustmpc (-0.119, p_adj 5.9e-24), pensieve_v12 (-0.056, p_adj 7.9e-15)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.450, p_adj 6.6e-29), hlsjs (-3.623, p_adj 2.1e-39), festive (-3.498, p_adj 2.1e-39), robustmpc (-2.609, p_adj 2.3e-31)


### v3pool / w_sf2_ff075
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.380 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.091 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.069, p_adj 0.0064)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.289, p_adj 7.1e-12)
* C (trade-off) switches worse vs dashjs_throughput (-3.740, p_adj 2.7e-31), dashjs_dynamic (-1.159, p_adj 0.0014), hlsjs (-7.087, p_adj 3.3e-41), festive (-5.813, p_adj 1.2e-43), robustmpc (-3.104, p_adj 8e-23), pensieve_v12 (-1.228, p_adj 5.1e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.116, p_adj 5.9e-32), hlsjs (-0.233, p_adj 2.3e-41), festive (-0.303, p_adj 8e-48), robustmpc (-0.119, p_adj 1.5e-23), pensieve_v12 (-0.057, p_adj 4.2e-15)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.460, p_adj 2.3e-28), hlsjs (-3.633, p_adj 4.7e-39), festive (-3.509, p_adj 4.7e-39), robustmpc (-2.619, p_adj 7.5e-31)


### v3pool / w_sf3_ff1
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.270 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.943 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.055, p_adj 0.042)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.301, p_adj 4.4e-13)
* C (trade-off) switches worse vs dashjs_throughput (-3.862, p_adj 1.6e-32), dashjs_dynamic (-1.280, p_adj 0.00074), hlsjs (-7.208, p_adj 2.8e-41), festive (-5.934, p_adj 3.6e-44), robustmpc (-3.225, p_adj 5.5e-24), pensieve_v12 (-1.349, p_adj 1.3e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.121, p_adj 2.3e-34), hlsjs (-0.238, p_adj 9.2e-42), festive (-0.308, p_adj 8e-48), robustmpc (-0.124, p_adj 2.1e-25), pensieve_v12 (-0.061, p_adj 4.4e-15)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.419, p_adj 1.6e-28), hlsjs (-3.592, p_adj 3.8e-39), festive (-3.467, p_adj 3.8e-39), robustmpc (-2.578, p_adj 3.6e-31)


### v3pool / w_sf2_ff1_s0
* A1 mean easy vs pensieve_ctrl13: tie (+0.343, p 0.052)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.502 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.188 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.873 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.055, p_adj 0.042)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.334, p_adj 4e-14)
* C (trade-off) switches worse vs dashjs_throughput (-3.824, p_adj 1.1e-32), dashjs_dynamic (-1.242, p_adj 0.00079), hlsjs (-7.170, p_adj 2.1e-41), festive (-5.896, p_adj 3.6e-44), robustmpc (-3.187, p_adj 1.8e-23), pensieve_v12 (-1.311, p_adj 9.5e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.118, p_adj 4.8e-35), hlsjs (-0.235, p_adj 1.1e-41), festive (-0.305, p_adj 8e-48), robustmpc (-0.121, p_adj 5.5e-24), pensieve_v12 (-0.059, p_adj 6.4e-16)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.481, p_adj 1.6e-29), hlsjs (-3.654, p_adj 2.1e-39), festive (-3.529, p_adj 2.1e-39), robustmpc (-2.640, p_adj 2.2e-31)


### v3pool / w_sf2_ff1_fas
* A1 mean easy vs pensieve_ctrl13: tie (+0.343, p 0.052)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.506 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.822 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.055, p_adj 0.042)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.348, p_adj 2.6e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.765, p_adj 1.3e-32), dashjs_dynamic (-1.183, p_adj 0.0011), hlsjs (-7.111, p_adj 2.5e-41), festive (-5.837, p_adj 3.7e-44), robustmpc (-3.128, p_adj 2.1e-23), pensieve_v12 (-1.253, p_adj 2.5e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.116, p_adj 1.5e-35), hlsjs (-0.232, p_adj 1.3e-41), festive (-0.303, p_adj 8e-48), robustmpc (-0.119, p_adj 7.3e-24), pensieve_v12 (-0.056, p_adj 1.2e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.426, p_adj 4.7e-29), hlsjs (-3.599, p_adj 2.1e-39), festive (-3.474, p_adj 2.1e-39), robustmpc (-2.585, p_adj 1.6e-31)


### v3pool / w_sf2_ff1_s0_fas
* A1 mean easy vs pensieve_ctrl13: tie (+0.343, p 0.052)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.487 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.810 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.055, p_adj 0.042)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.364, p_adj 1.4e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.848, p_adj 7.4e-33), dashjs_dynamic (-1.266, p_adj 0.00053), hlsjs (-7.194, p_adj 2e-41), festive (-5.920, p_adj 4.9e-44), robustmpc (-3.211, p_adj 7.8e-24), pensieve_v12 (-1.336, p_adj 6.8e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.118, p_adj 1.4e-35), hlsjs (-0.235, p_adj 1.2e-41), festive (-0.305, p_adj 8e-48), robustmpc (-0.121, p_adj 2e-24), pensieve_v12 (-0.058, p_adj 7e-16)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.509, p_adj 1.2e-29), hlsjs (-3.682, p_adj 2.6e-39), festive (-3.557, p_adj 2.6e-39), robustmpc (-2.668, p_adj 8.1e-32)


## Overall: PASS on all three parts

* E: no (none)
* s1_ff15: no (none)
* w_sf2_ff15: no (none)
* w_sf25_ff15: no (none)
* w_sf2_ff1: no (none)
* w_sf2_ff075: no (none)
* w_sf3_ff1: no (none)
* w_sf2_ff1_s0: no (none)
* w_sf2_ff1_fas: no (none)
* w_sf2_ff1_s0_fas: no (none)
