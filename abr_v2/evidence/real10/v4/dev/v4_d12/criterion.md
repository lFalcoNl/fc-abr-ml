# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d12/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| s1_ff15 | 11 | 0 | 0 | no |
| x_sf2_ff15 | 8 | 0 | 0 | no |
| x_sf2_ff15_st02 | 5 | 0 | 1 | no |
| x_sf2_ff1_st02 | 5 | 0 | 3 | no |
| x_sf25_ff15_st02 | 5 | 0 | 2 | no |
| x_sf2_ff15_st02_fas | 5 | 0 | 1 | no |
| x_sf2_ff15_st02_s0 | 4 | 0 | 1 | no |
| x_sf2_ff2_st02 | 5 | 0 | 1 | no |
| x_sf2_st02 | 7 | 0 | 1 | no |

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


### all / x_sf2_ff15
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:train: -1.408 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.907 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.519 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.754 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.136 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.182, p_adj 4.6e-22), bba0 (-0.642, p_adj 1.5e-50)
* C (trade-off) switches worse vs dashjs_throughput (-3.352, p_adj 2.5e-103), hlsjs (-7.967, p_adj 1.4e-134), festive (-6.792, p_adj 3.3e-139), robustmpc (-3.043, p_adj 2.7e-73), pensieve_v12 (-1.686, p_adj 2.7e-29), pensieve_ctrl13 (-1.428, p_adj 3.1e-22)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.198, p_adj 1.8e-101), hlsjs (-0.434, p_adj 5.9e-133), festive (-0.522, p_adj 7.2e-143), robustmpc (-0.210, p_adj 8.9e-94), pensieve_v12 (-0.191, p_adj 4.1e-74), pensieve_ctrl13 (-0.177, p_adj 1.4e-54)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.003, p_adj 3.5e-74), hlsjs (-3.453, p_adj 8.4e-123), festive (-3.364, p_adj 8.4e-123), robustmpc (-2.403, p_adj 1.9e-91), pensieve_v12 (-0.289, p_adj 0.00016), pensieve_ctrl13 (-0.038, p_adj 0.016)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.053, p_adj 0.00035)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.402, p_adj 0.0013), festive (-0.571, p_adj 0.0025)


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


### all / x_sf2_ff1_st02
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.179 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.427 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.284 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.705, p_adj 1.3e-05)
* B stall_events worse vs robustmpc (-0.083, p_adj 0.00095)
* B any_stall worse vs robustmpc (-0.040, p_adj 0.01)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.081, p_adj 0.00016), bba0 (-0.541, p_adj 2.9e-38)
* C (trade-off) switches worse vs dashjs_throughput (-3.481, p_adj 3.5e-96), hlsjs (-8.097, p_adj 9.6e-133), festive (-6.922, p_adj 4e-139), robustmpc (-3.173, p_adj 4.9e-70), pensieve_v12 (-1.816, p_adj 7e-32), pensieve_ctrl13 (-1.557, p_adj 2.2e-25)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.183, p_adj 4.5e-94), hlsjs (-0.419, p_adj 1e-131), festive (-0.507, p_adj 1.1e-143), robustmpc (-0.194, p_adj 8.6e-86), pensieve_v12 (-0.176, p_adj 3.8e-72), pensieve_ctrl13 (-0.162, p_adj 6.1e-58)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.175, p_adj 5.1e-76), hlsjs (-3.625, p_adj 7.5e-122), festive (-3.536, p_adj 7.5e-122), robustmpc (-2.575, p_adj 5.7e-95), pensieve_v12 (-0.461, p_adj 6.4e-08), pensieve_ctrl13 (-0.209, p_adj 0.00023)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.538, p_adj 0.00041), festive (-0.434, p_adj 0.014)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.048, p_adj 0.00038), festive (-0.102, p_adj 1.6e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.536, p_adj 5.6e-08), festive (-0.705, p_adj 1.7e-05)


### all / x_sf25_ff15_st02
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.754 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.118 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.601, p_adj 0.00096)
* B stall_events worse vs robustmpc (-0.053, p_adj 0.026)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.135, p_adj 5.7e-07), bba0 (-0.595, p_adj 4.9e-47)
* C (trade-off) switches worse vs dashjs_throughput (-3.830, p_adj 9.7e-107), dashjs_dynamic (-0.407, p_adj 0.013), hlsjs (-8.446, p_adj 7.2e-135), festive (-7.271, p_adj 1.1e-139), robustmpc (-3.522, p_adj 4.3e-82), pensieve_v12 (-2.165, p_adj 2.1e-41), pensieve_ctrl13 (-1.907, p_adj 3.7e-34)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.216, p_adj 4.9e-109), hlsjs (-0.451, p_adj 1.7e-133), festive (-0.539, p_adj 5.7e-144), robustmpc (-0.227, p_adj 4.8e-102), pensieve_v12 (-0.209, p_adj 1.2e-82), pensieve_ctrl13 (-0.194, p_adj 8e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.309, p_adj 1.1e-82), hlsjs (-3.759, p_adj 2.3e-124), festive (-3.670, p_adj 2.3e-124), robustmpc (-2.709, p_adj 1.3e-98), pensieve_v12 (-0.595, p_adj 2.8e-11), pensieve_ctrl13 (-0.344, p_adj 1.5e-06)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.434, p_adj 0.015)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.080, p_adj 1.9e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.450, p_adj 4.5e-05), festive (-0.619, p_adj 0.00042)


### all / x_sf2_ff15_st02_fas
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.506 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.366 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.754 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.140 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.548, p_adj 0.0048)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.160, p_adj 7.8e-12), bba0 (-0.620, p_adj 1.2e-48)
* C (trade-off) switches worse vs dashjs_throughput (-3.722, p_adj 1.8e-107), dashjs_dynamic (-0.299, p_adj 0.036), hlsjs (-8.338, p_adj 6.4e-135), festive (-7.163, p_adj 6.1e-140), robustmpc (-3.414, p_adj 7.2e-81), pensieve_v12 (-2.057, p_adj 6.7e-40), pensieve_ctrl13 (-1.799, p_adj 2.3e-31)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.209, p_adj 8.2e-107), hlsjs (-0.444, p_adj 2.5e-133), festive (-0.532, p_adj 7.4e-144), robustmpc (-0.220, p_adj 2.4e-100), pensieve_v12 (-0.202, p_adj 1.2e-80), pensieve_ctrl13 (-0.187, p_adj 1.7e-64)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.264, p_adj 5.4e-83), hlsjs (-3.713, p_adj 1.7e-124), festive (-3.625, p_adj 1.7e-124), robustmpc (-2.663, p_adj 4.2e-99), pensieve_v12 (-0.549, p_adj 2.3e-10), pensieve_ctrl13 (-0.298, p_adj 1.1e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.076, p_adj 4.3e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.457, p_adj 6.9e-05), festive (-0.626, p_adj 0.00031)


### all / x_sf2_ff15_st02_s0
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.502 vs best competitor -1.244
* A1 scenario belgium_4g:train: 6.744 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.335 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.322, p_adj 0.015)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.180, p_adj 3.7e-13), bba0 (-0.641, p_adj 2.4e-50)
* C (trade-off) switches worse vs dashjs_throughput (-3.926, p_adj 1.6e-109), dashjs_dynamic (-0.503, p_adj 0.0029), hlsjs (-8.542, p_adj 4.5e-135), festive (-7.366, p_adj 6e-140), robustmpc (-3.618, p_adj 9.7e-84), pensieve_v12 (-2.261, p_adj 2.1e-44), pensieve_ctrl13 (-2.002, p_adj 2e-35)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.217, p_adj 6.9e-108), hlsjs (-0.452, p_adj 2.1e-133), festive (-0.540, p_adj 7.4e-144), robustmpc (-0.228, p_adj 1.4e-101), pensieve_v12 (-0.210, p_adj 3.4e-83), pensieve_ctrl13 (-0.195, p_adj 3.6e-67)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.410, p_adj 5.2e-85), hlsjs (-3.859, p_adj 1.9e-124), festive (-3.770, p_adj 1.9e-124), robustmpc (-2.809, p_adj 1.8e-100), pensieve_v12 (-0.695, p_adj 1.1e-13), pensieve_ctrl13 (-0.444, p_adj 3.5e-08)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.076, p_adj 4.3e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.347, p_adj 0.00023), festive (-0.515, p_adj 0.001)


### all / x_sf2_ff2_st02
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.346 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.666 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.143 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.523, p_adj 0.014)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.168, p_adj 8.2e-13), bba0 (-0.629, p_adj 8.1e-51)
* C (trade-off) switches worse vs dashjs_throughput (-3.835, p_adj 1.9e-110), dashjs_dynamic (-0.412, p_adj 0.01), hlsjs (-8.451, p_adj 1.5e-135), festive (-7.275, p_adj 4.4e-140), robustmpc (-3.527, p_adj 6.8e-85), pensieve_v12 (-2.170, p_adj 9.9e-43), pensieve_ctrl13 (-1.911, p_adj 1.6e-34)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.218, p_adj 2.2e-111), hlsjs (-0.454, p_adj 3.3e-135), festive (-0.542, p_adj 7.5e-144), robustmpc (-0.229, p_adj 4.7e-106), pensieve_v12 (-0.211, p_adj 4.3e-85), pensieve_ctrl13 (-0.197, p_adj 3e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.324, p_adj 2.4e-84), hlsjs (-3.774, p_adj 2.3e-126), festive (-3.685, p_adj 2.8e-126), robustmpc (-2.724, p_adj 4.3e-101), pensieve_v12 (-0.610, p_adj 5.4e-12), pensieve_ctrl13 (-0.358, p_adj 5.5e-07)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.072, p_adj 1.2e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.405, p_adj 0.00026), festive (-0.574, p_adj 0.0013)


### all / x_sf2_st02
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.223 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.666 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.143 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.522, p_adj 0.016)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.185, p_adj 8.9e-14), bba0 (-0.645, p_adj 4.2e-54)
* C (trade-off) switches worse vs dashjs_throughput (-3.916, p_adj 3.2e-112), dashjs_dynamic (-0.493, p_adj 0.0036), hlsjs (-8.531, p_adj 1.6e-137), festive (-7.356, p_adj 1.1e-140), robustmpc (-3.608, p_adj 7.1e-89), pensieve_v12 (-2.250, p_adj 1.4e-45), pensieve_ctrl13 (-1.992, p_adj 4.2e-37)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.228, p_adj 1.2e-112), hlsjs (-0.463, p_adj 1.7e-137), festive (-0.552, p_adj 7.5e-144), robustmpc (-0.239, p_adj 2.4e-112), pensieve_v12 (-0.221, p_adj 8.9e-90), pensieve_ctrl13 (-0.207, p_adj 6.7e-73)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.364, p_adj 2.5e-86), hlsjs (-3.813, p_adj 1.2e-128), festive (-3.725, p_adj 1.5e-128), robustmpc (-2.763, p_adj 2.3e-103), pensieve_v12 (-0.650, p_adj 4.8e-13), pensieve_ctrl13 (-0.398, p_adj 7.9e-08)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.069, p_adj 2.3e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.404, p_adj 0.00033), festive (-0.573, p_adj 0.0011)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| s1_ff15 | 4 | 0 | 3 | no |
| x_sf2_ff15 | 2 | 0 | 3 | no |
| x_sf2_ff15_st02 | 1 | 0 | 4 | no |
| x_sf2_ff1_st02 | 1 | 1 | 8 | no |
| x_sf25_ff15_st02 | 1 | 1 | 6 | no |
| x_sf2_ff15_st02_fas | 2 | 0 | 4 | no |
| x_sf2_ff15_st02_s0 | 3 | 0 | 4 | no |
| x_sf2_ff2_st02 | 3 | 1 | 4 | no |
| x_sf2_st02 | 3 | 1 | 4 | no |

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


### irish4g / x_sf2_ff15
* A1 per-session easy vs bba0: won 20/26, median +0.350, p 0.058
* A1 scenario ireland_4g:train_B: -0.136 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.713, p_adj 0.0098), bola (-0.633, p_adj 0.0098)
* B longest_stall_s worse vs bola (-0.650, p_adj 7.1e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.211, p_adj 9.6e-17), bba0 (-0.732, p_adj 6.6e-35)
* C (trade-off) switches worse vs dashjs_throughput (-3.317, p_adj 2.4e-70), hlsjs (-8.554, p_adj 1.5e-92), festive (-7.427, p_adj 5.4e-95), robustmpc (-3.169, p_adj 1.3e-52), pensieve_v12 (-2.066, p_adj 5e-28), pensieve_ctrl13 (-2.461, p_adj 1.7e-38)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.233, p_adj 5.2e-72), hlsjs (-0.527, p_adj 1.4e-92), festive (-0.624, p_adj 1.5e-96), robustmpc (-0.248, p_adj 1.5e-71), pensieve_v12 (-0.252, p_adj 2.8e-66), pensieve_ctrl13 (-0.266, p_adj 3.3e-66)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.944, p_adj 8.2e-49), hlsjs (-3.529, p_adj 1e-84), festive (-3.458, p_adj 6.5e-85), robustmpc (-2.461, p_adj 1.2e-64), pensieve_v12 (-0.581, p_adj 4.4e-08), pensieve_ctrl13 (-0.666, p_adj 5.4e-10)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.536, p_adj 0.034)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.105, p_adj 2e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.805, p_adj 9.4e-05)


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


### irish4g / x_sf2_ff1_st02
* A1 scenario ireland_4g:train_B: -0.284 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.014, p_adj 0.046)
* B rebuffer_s worse vs robustmpc (-1.020, p_adj 1.3e-07), bola (-0.940, p_adj 3.7e-07)
* B stall_events worse vs robustmpc (-0.115, p_adj 0.00035), bola (-0.058, p_adj 0.016)
* B any_stall worse vs robustmpc (-0.063, p_adj 0.00056), bola (-0.076, p_adj 9.8e-06)
* B longest_stall_s worse vs robustmpc (-0.142, p_adj 1.3e-15), bola (-0.892, p_adj 3.9e-10)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.101, p_adj 1.8e-05), bba0 (-0.623, p_adj 8e-26)
* C (trade-off) switches worse vs dashjs_throughput (-3.314, p_adj 3.3e-65), hlsjs (-8.551, p_adj 2e-91), festive (-7.424, p_adj 4.1e-95), robustmpc (-3.166, p_adj 1.7e-47), pensieve_v12 (-2.063, p_adj 5.4e-27), pensieve_ctrl13 (-2.458, p_adj 1.1e-38)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.217, p_adj 3.9e-66), hlsjs (-0.510, p_adj 7.8e-92), festive (-0.608, p_adj 6.9e-97), robustmpc (-0.232, p_adj 7.6e-65), pensieve_v12 (-0.235, p_adj 6.3e-63), pensieve_ctrl13 (-0.249, p_adj 2.7e-64)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.056, p_adj 1.3e-49), hlsjs (-3.641, p_adj 8.3e-85), festive (-3.569, p_adj 8.3e-85), robustmpc (-2.573, p_adj 5.8e-66), pensieve_v12 (-0.693, p_adj 1e-10), pensieve_ctrl13 (-0.778, p_adj 1.3e-12)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.843, p_adj 3.3e-05)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.008, p_adj 0.035)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.151, p_adj 6.5e-14)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.048, p_adj 6.9e-08)


### irish4g / x_sf25_ff15_st02
* A1 scenario ireland_4g:train_B: -0.118 vs best competitor 0.596
* A2 qoe_sw4 worse vs robustmpc (-0.008, p_adj 0.0027)
* B rebuffer_s worse vs robustmpc (-0.861, p_adj 4.6e-05), bola (-0.781, p_adj 4.6e-05)
* B stall_events worse vs robustmpc (-0.083, p_adj 0.011)
* B any_stall worse vs robustmpc (-0.036, p_adj 0.04), bola (-0.049, p_adj 0.0033)
* B longest_stall_s worse vs bola (-0.727, p_adj 9.6e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.169, p_adj 4.4e-09), bba0 (-0.691, p_adj 4.7e-33)
* C (trade-off) switches worse vs dashjs_throughput (-3.678, p_adj 6.9e-72), hlsjs (-8.915, p_adj 1.7e-92), festive (-7.788, p_adj 4.5e-95), robustmpc (-3.531, p_adj 2.1e-56), pensieve_v12 (-2.427, p_adj 3.8e-34), pensieve_ctrl13 (-2.822, p_adj 3.8e-47)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.249, p_adj 7e-76), hlsjs (-0.542, p_adj 9.3e-93), festive (-0.639, p_adj 5e-97), robustmpc (-0.263, p_adj 1e-74), pensieve_v12 (-0.267, p_adj 3.1e-69), pensieve_ctrl13 (-0.281, p_adj 3.7e-70)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.205, p_adj 2.5e-54), hlsjs (-3.790, p_adj 5.6e-86), festive (-3.719, p_adj 5.1e-86), robustmpc (-2.722, p_adj 6.6e-69), pensieve_v12 (-0.842, p_adj 4e-14), pensieve_ctrl13 (-0.927, p_adj 1.2e-15)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.684, p_adj 0.00047)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.124, p_adj 7.5e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.882, p_adj 6.4e-06)


### irish4g / x_sf2_ff15_st02_fas
* A1 per-session easy vs bba0: won 19/26, median +0.362, p 0.055
* A1 scenario ireland_4g:train_B: -0.140 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.779, p_adj 0.0006), bola (-0.699, p_adj 0.0006)
* B any_stall worse vs bola (-0.042, p_adj 0.011)
* B longest_stall_s worse vs bola (-0.731, p_adj 1.9e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.193, p_adj 6.6e-13), bba0 (-0.715, p_adj 4.6e-34)
* C (trade-off) switches worse vs dashjs_throughput (-3.564, p_adj 9.2e-73), hlsjs (-8.802, p_adj 1.2e-92), festive (-7.675, p_adj 3.4e-95), robustmpc (-3.417, p_adj 1.4e-55), pensieve_v12 (-2.314, p_adj 2.2e-33), pensieve_ctrl13 (-2.708, p_adj 1.9e-44)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.240, p_adj 2.2e-74), hlsjs (-0.534, p_adj 1.1e-92), festive (-0.631, p_adj 7e-97), robustmpc (-0.255, p_adj 1.2e-73), pensieve_v12 (-0.259, p_adj 3.5e-68), pensieve_ctrl13 (-0.273, p_adj 1.3e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.132, p_adj 1e-53), hlsjs (-3.717, p_adj 7.9e-86), festive (-3.646, p_adj 7.9e-86), robustmpc (-2.649, p_adj 2e-68), pensieve_v12 (-0.769, p_adj 1.5e-12), pensieve_ctrl13 (-0.854, p_adj 8.7e-14)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.602, p_adj 0.0059)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.117, p_adj 4.2e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.887, p_adj 5.9e-06)


### irish4g / x_sf2_ff15_st02_s0
* A1 mean easy vs bba0: tie (+0.424, p 0.057)
* A1 per-session easy vs bba0: won 19/26, median +0.362, p 0.091
* A1 scenario ireland_4g:train_B: 0.335 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.435, p_adj 0.002), bola (-0.356, p_adj 0.002)
* B any_stall worse vs bola (-0.042, p_adj 0.011)
* B longest_stall_s worse vs bola (-0.558, p_adj 6.3e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.222, p_adj 7e-15), bba0 (-0.743, p_adj 1.3e-35)
* C (trade-off) switches worse vs dashjs_throughput (-3.834, p_adj 5.4e-75), hlsjs (-9.071, p_adj 1.2e-92), festive (-7.944, p_adj 3.3e-95), robustmpc (-3.686, p_adj 1.7e-58), pensieve_v12 (-2.583, p_adj 3e-37), pensieve_ctrl13 (-2.978, p_adj 1.6e-48)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.251, p_adj 2.4e-75), hlsjs (-0.544, p_adj 1.1e-92), festive (-0.642, p_adj 7e-97), robustmpc (-0.266, p_adj 1.2e-74), pensieve_v12 (-0.270, p_adj 7.6e-70), pensieve_ctrl13 (-0.284, p_adj 5e-70)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.315, p_adj 1.7e-55), hlsjs (-3.900, p_adj 8.5e-86), festive (-3.829, p_adj 8.5e-86), robustmpc (-2.832, p_adj 1e-69), pensieve_v12 (-0.953, p_adj 5.4e-16), pensieve_ctrl13 (-1.037, p_adj 2.1e-17)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.258, p_adj 0.0094)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.117, p_adj 4.2e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.714, p_adj 2.6e-05)


### irish4g / x_sf2_ff2_st02
* A1 mean easy vs bba0: tie (+0.386, p 0.066)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.075
* A1 scenario ireland_4g:train_B: -0.143 vs best competitor 0.596
* A2 qoe_sw4 worse vs robustmpc (-0.004, p_adj 0.0024)
* B rebuffer_s worse vs robustmpc (-0.741, p_adj 0.0017), bola (-0.661, p_adj 0.0017)
* B any_stall worse vs bola (-0.037, p_adj 0.025)
* B longest_stall_s worse vs bola (-0.654, p_adj 8.1e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.202, p_adj 5.9e-14), bba0 (-0.723, p_adj 1.8e-35)
* C (trade-off) switches worse vs dashjs_throughput (-3.668, p_adj 6.3e-75), hlsjs (-8.905, p_adj 5.8e-93), festive (-7.778, p_adj 3e-95), robustmpc (-3.520, p_adj 2.5e-58), pensieve_v12 (-2.417, p_adj 4.9e-35), pensieve_ctrl13 (-2.812, p_adj 4.3e-47)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.249, p_adj 1.2e-76), hlsjs (-0.543, p_adj 2e-93), festive (-0.640, p_adj 7e-97), robustmpc (-0.264, p_adj 1.2e-76), pensieve_v12 (-0.268, p_adj 2.3e-70), pensieve_ctrl13 (-0.282, p_adj 1.7e-70)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.193, p_adj 8.2e-55), hlsjs (-3.778, p_adj 3e-87), festive (-3.707, p_adj 3e-87), robustmpc (-2.710, p_adj 4.2e-70), pensieve_v12 (-0.831, p_adj 4.1e-14), pensieve_ctrl13 (-0.915, p_adj 1.5e-15)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.564, p_adj 0.0082)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.112, p_adj 1.1e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.810, p_adj 3.4e-05)


### irish4g / x_sf2_st02
* A1 mean easy vs bba0: tie (+0.386, p 0.066)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.075
* A1 scenario ireland_4g:train_B: -0.143 vs best competitor 0.596
* A2 qoe_sw4 worse vs robustmpc (-0.036, p_adj 0.01)
* B rebuffer_s worse vs robustmpc (-0.745, p_adj 0.0015), bola (-0.665, p_adj 0.0015)
* B any_stall worse vs bola (-0.036, p_adj 0.033)
* B longest_stall_s worse vs bola (-0.658, p_adj 6.9e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.212, p_adj 1.8e-14), bba0 (-0.734, p_adj 2.3e-36)
* C (trade-off) switches worse vs dashjs_throughput (-3.702, p_adj 2.8e-75), hlsjs (-8.939, p_adj 1.3e-93), festive (-7.812, p_adj 2e-95), robustmpc (-3.554, p_adj 1.3e-59), pensieve_v12 (-2.451, p_adj 9.6e-36), pensieve_ctrl13 (-2.846, p_adj 6.3e-48)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.254, p_adj 1.8e-77), hlsjs (-0.548, p_adj 6.3e-94), festive (-0.645, p_adj 7e-97), robustmpc (-0.269, p_adj 1.3e-78), pensieve_v12 (-0.273, p_adj 3.4e-71), pensieve_ctrl13 (-0.287, p_adj 2.5e-71)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.217, p_adj 1.5e-55), hlsjs (-3.802, p_adj 9.6e-88), festive (-3.731, p_adj 9.6e-88), robustmpc (-2.734, p_adj 1.9e-70), pensieve_v12 (-0.854, p_adj 1.1e-14), pensieve_ctrl13 (-0.939, p_adj 3.1e-16)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.567, p_adj 0.0084)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.110, p_adj 1.7e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.814, p_adj 2.9e-05)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| s1_ff15 | 12 | 0 | 0 | no |
| x_sf2_ff15 | 10 | 0 | 0 | no |
| x_sf2_ff15_st02 | 7 | 0 | 0 | no |
| x_sf2_ff1_st02 | 6 | 0 | 0 | no |
| x_sf25_ff15_st02 | 7 | 0 | 0 | no |
| x_sf2_ff15_st02_fas | 7 | 0 | 0 | no |
| x_sf2_ff15_st02_s0 | 6 | 0 | 0 | no |
| x_sf2_ff2_st02 | 7 | 0 | 0 | no |
| x_sf2_st02 | 15 | 0 | 0 | no |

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


### v3pool / x_sf2_ff15
* A1 mean easy vs hlsjs: tie (+1.433, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:train: -1.408 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.907 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.519 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.754 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.122, p_adj 1.7e-08), bba0 (-0.458, p_adj 8e-20)
* C (trade-off) switches worse vs dashjs_throughput (-3.422, p_adj 2e-34), dashjs_dynamic (-0.841, p_adj 0.0044), hlsjs (-6.768, p_adj 1.3e-42), festive (-5.495, p_adj 1.2e-44), robustmpc (-2.785, p_adj 2.8e-22), pensieve_v12 (-0.910, p_adj 0.0004)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.127, p_adj 3.5e-35), hlsjs (-0.244, p_adj 1.8e-42), festive (-0.314, p_adj 2.6e-47), robustmpc (-0.131, p_adj 3.7e-24), pensieve_v12 (-0.068, p_adj 6e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.125, p_adj 4.8e-27), hlsjs (-3.298, p_adj 2.1e-39), festive (-3.173, p_adj 2.6e-39), robustmpc (-2.284, p_adj 2.2e-28)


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


### v3pool / x_sf2_ff1_st02
* A1 mean easy vs hlsjs: tie (+1.440, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.288, p 0.14)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.179 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.427 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.375, p_adj 2e-17)
* C (trade-off) switches worse vs dashjs_throughput (-3.824, p_adj 1.8e-32), dashjs_dynamic (-1.242, p_adj 0.00082), hlsjs (-7.170, p_adj 8.5e-42), festive (-5.896, p_adj 1.6e-44), robustmpc (-3.187, p_adj 6.6e-24), pensieve_v12 (-1.311, p_adj 7.4e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.115, p_adj 3.1e-33), hlsjs (-0.232, p_adj 1.1e-41), festive (-0.302, p_adj 8e-48), robustmpc (-0.118, p_adj 3e-24), pensieve_v12 (-0.055, p_adj 2.1e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.419, p_adj 6.4e-28), hlsjs (-3.592, p_adj 1.4e-38), festive (-3.467, p_adj 1.4e-38), robustmpc (-2.578, p_adj 1.5e-30)


### v3pool / x_sf25_ff15_st02
* A1 mean easy vs hlsjs: tie (+1.436, p 0.055)
* A1 mean easy vs pensieve_ctrl13: tie (+0.283, p 0.16)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.754 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.400, p_adj 3.1e-18)
* C (trade-off) switches worse vs dashjs_throughput (-4.142, p_adj 3.1e-36), dashjs_dynamic (-1.561, p_adj 3e-05), hlsjs (-7.488, p_adj 6.2e-43), festive (-6.215, p_adj 3.6e-45), robustmpc (-3.505, p_adj 3e-27), pensieve_v12 (-1.630, p_adj 3.2e-09)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.149, p_adj 2.5e-38), hlsjs (-0.265, p_adj 1.5e-42), festive (-0.336, p_adj 5.5e-48), robustmpc (-0.152, p_adj 2e-30), pensieve_v12 (-0.089, p_adj 5.8e-18), pensieve_ctrl13 (-0.017, p_adj 0.00036)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.522, p_adj 6.4e-30), hlsjs (-3.696, p_adj 8.7e-40), festive (-3.571, p_adj 8.7e-40), robustmpc (-2.682, p_adj 3.1e-31)


### v3pool / x_sf2_ff15_st02_fas
* A1 mean easy vs hlsjs: tie (+1.433, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.506 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.366 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.754 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.427, p_adj 7.8e-19)
* C (trade-off) switches worse vs dashjs_throughput (-4.045, p_adj 3.4e-36), dashjs_dynamic (-1.464, p_adj 5.9e-05), hlsjs (-7.391, p_adj 7.2e-43), festive (-6.118, p_adj 3.2e-45), robustmpc (-3.408, p_adj 8.4e-27), pensieve_v12 (-1.533, p_adj 1.1e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.144, p_adj 2.2e-37), hlsjs (-0.260, p_adj 1.6e-42), festive (-0.330, p_adj 5.5e-48), robustmpc (-0.147, p_adj 2.5e-29), pensieve_v12 (-0.084, p_adj 6.6e-17), pensieve_ctrl13 (-0.012, p_adj 0.0029)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.533, p_adj 7.6e-31), dashjs_dynamic (-0.419, p_adj 0.047), hlsjs (-3.706, p_adj 5.6e-40), festive (-3.581, p_adj 5.6e-40), robustmpc (-2.692, p_adj 3.7e-32)


### v3pool / x_sf2_ff15_st02_s0
* A1 mean easy vs hlsjs: tie (+1.433, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.502 vs best competitor -1.244
* A1 scenario belgium_4g:train: 6.744 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.431, p_adj 7.1e-19)
* C (trade-off) switches worse vs dashjs_throughput (-4.114, p_adj 4.9e-36), dashjs_dynamic (-1.533, p_adj 3.1e-05), hlsjs (-7.460, p_adj 6e-43), festive (-6.187, p_adj 3.3e-45), robustmpc (-3.478, p_adj 7.5e-27), pensieve_v12 (-1.602, p_adj 3.3e-09)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.146, p_adj 2.7e-37), hlsjs (-0.263, p_adj 1.7e-42), festive (-0.333, p_adj 5.5e-48), robustmpc (-0.150, p_adj 2.5e-29), pensieve_v12 (-0.087, p_adj 4.4e-18), pensieve_ctrl13 (-0.014, p_adj 0.00072)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.602, p_adj 3.8e-31), dashjs_dynamic (-0.488, p_adj 0.034), hlsjs (-3.775, p_adj 7e-40), festive (-3.651, p_adj 7e-40), robustmpc (-2.761, p_adj 4e-32)


### v3pool / x_sf2_ff2_st02
* A1 mean easy vs hlsjs: tie (+1.366, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.213, p 0.21)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.346 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.666 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.435, p_adj 1.1e-19)
* C (trade-off) switches worse vs dashjs_throughput (-4.176, p_adj 5e-37), bola (-0.682, p_adj 0.048), dashjs_dynamic (-1.595, p_adj 2.1e-05), hlsjs (-7.522, p_adj 2.8e-43), festive (-6.249, p_adj 2.6e-45), robustmpc (-3.540, p_adj 4e-28), pensieve_v12 (-1.664, p_adj 1.3e-09)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.155, p_adj 3.2e-40), hlsjs (-0.272, p_adj 2e-43), festive (-0.342, p_adj 5.5e-48), robustmpc (-0.158, p_adj 1.6e-31), pensieve_v12 (-0.096, p_adj 5.4e-19), pensieve_ctrl13 (-0.023, p_adj 8.9e-05)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.592, p_adj 4.4e-31), dashjs_dynamic (-0.478, p_adj 0.037), hlsjs (-3.765, p_adj 2.4e-40), festive (-3.640, p_adj 2.4e-40), robustmpc (-2.751, p_adj 1.7e-32)


### v3pool / x_sf2_st02
* A1 per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.13
* A1 mean easy vs bba0: tie (+0.583, p 0.067)
* A1 per-session easy vs bba0: won 9/11, median +0.265, p 0.088
* A1 mean easy vs hlsjs: tie (+1.277, p 0.077)
* A1 per-session easy vs hlsjs: won 7/11, median +0.444, p 0.11
* A1 mean easy vs pensieve_v12: tie (+0.147, p 0.14)
* A1 per-session easy vs pensieve_v12: won 8/11, median +0.265, p 0.13
* A1 mean easy vs pensieve_ctrl13: tie (+0.124, p 0.48)
* A1 per-session easy vs pensieve_ctrl13: won 8/11, median +0.173, p 0.27
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* A1 scenario norway_3g:train: -1.494 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.223 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.666 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.465, p_adj 2.1e-23)
* C (trade-off) switches worse vs dashjs_throughput (-4.353, p_adj 1.8e-38), bola (-0.858, p_adj 0.017), dashjs_dynamic (-1.772, p_adj 2.1e-06), hlsjs (-7.699, p_adj 1.6e-44), festive (-6.426, p_adj 5.5e-46), robustmpc (-3.716, p_adj 9.8e-31), pensieve_v12 (-1.841, p_adj 1.7e-11)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.175, p_adj 1.4e-40), hlsjs (-0.292, p_adj 3.2e-45), festive (-0.362, p_adj 5.6e-48), robustmpc (-0.178, p_adj 6.4e-36), pensieve_v12 (-0.115, p_adj 3e-22), pensieve_ctrl13 (-0.043, p_adj 6e-06)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.664, p_adj 2.2e-32), dashjs_dynamic (-0.550, p_adj 0.024), hlsjs (-3.837, p_adj 4.1e-42), festive (-3.713, p_adj 4.1e-42), robustmpc (-2.824, p_adj 2.7e-34)


## Overall: PASS on all three parts

* E: no (none)
* s1_ff15: no (none)
* x_sf2_ff15: no (none)
* x_sf2_ff15_st02: no (none)
* x_sf2_ff1_st02: no (none)
* x_sf25_ff15_st02: no (none)
* x_sf2_ff15_st02_fas: no (none)
* x_sf2_ff15_st02_s0: no (none)
* x_sf2_ff2_st02: no (none)
* x_sf2_st02: no (none)
