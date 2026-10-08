# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d9/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| ab4 | 4 | 1 | 6 | no |
| sf15 | 7 | 0 | 1 | no |
| sf2 | 6 | 0 | 1 | no |
| sf25 | 7 | 0 | 2 | no |
| sf3 | 6 | 0 | 2 | no |
| sf2_cz2 | 5 | 0 | 3 | no |
| sf2_ff1 | 5 | 0 | 3 | no |
| sf2_ev48 | 8 | 0 | 0 | no |
| sf2_s3 | 6 | 0 | 2 | no |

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


### all / ab4
* A1 scenario norway_3g:train: -1.491 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.725 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.245 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.192 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.051, p_adj 6.5e-16)
* B rebuffer_s worse vs robustmpc (-1.531, p_adj 1.9e-23)
* B stall_events worse vs robustmpc (-0.243, p_adj 7.9e-20)
* B any_stall worse vs robustmpc (-0.180, p_adj 1.4e-23), pensieve_v12 (-0.126, p_adj 1.2e-13), pensieve_ctrl13 (-0.077, p_adj 1.3e-06)
* B longest_stall_s worse vs robustmpc (-0.561, p_adj 5.3e-06)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.211, p_adj 1.2e-11)
* C (trade-off) switches worse vs dashjs_throughput (-3.499, p_adj 1.3e-91), hlsjs (-8.115, p_adj 3.4e-130), festive (-6.940, p_adj 9.5e-138), robustmpc (-3.191, p_adj 1.5e-67), pensieve_v12 (-1.834, p_adj 4.6e-29), pensieve_ctrl13 (-1.576, p_adj 1.2e-24)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.221, p_adj 1.4e-100), hlsjs (-0.456, p_adj 1.1e-130), festive (-0.545, p_adj 5.4e-144), robustmpc (-0.232, p_adj 9.3e-92), pensieve_v12 (-0.214, p_adj 8.5e-80), pensieve_ctrl13 (-0.199, p_adj 5.9e-66)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.207, p_adj 4.5e-78), hlsjs (-3.656, p_adj 7.2e-121), festive (-3.568, p_adj 1.5e-120), robustmpc (-2.606, p_adj 2.8e-95), pensieve_v12 (-0.493, p_adj 5.8e-08), pensieve_ctrl13 (-0.241, p_adj 0.00015)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-1.364, p_adj 2.6e-21), festive (-1.260, p_adj 2.9e-14)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.177, p_adj 4e-13), festive (-0.104, p_adj 4.4e-07)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.056, p_adj 0.00014), bola (-0.188, p_adj 5.6e-27), dashjs_dynamic (-0.148, p_adj 1.4e-18), hlsjs (-0.083, p_adj 2.3e-06), festive (-0.242, p_adj 3.3e-36)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-1.186, p_adj 2.3e-24), festive (-1.355, p_adj 2.5e-18)


### all / sf15
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.499 vs best competitor -1.244
* A1 scenario norway_3g:car: 0.556 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.094 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.154 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.570, p_adj 0.0058)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.155, p_adj 1.3e-13), bba0 (-0.615, p_adj 2.6e-48)
* C (trade-off) switches worse vs dashjs_throughput (-3.782, p_adj 5.1e-110), dashjs_dynamic (-0.358, p_adj 0.022), hlsjs (-8.397, p_adj 1e-135), festive (-7.222, p_adj 2.3e-140), robustmpc (-3.473, p_adj 3.9e-84), pensieve_v12 (-2.116, p_adj 5.2e-42), pensieve_ctrl13 (-1.858, p_adj 5.5e-33)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.216, p_adj 2.2e-110), hlsjs (-0.451, p_adj 7.4e-136), festive (-0.539, p_adj 1.6e-143), robustmpc (-0.227, p_adj 3.3e-107), pensieve_v12 (-0.209, p_adj 1.1e-84), pensieve_ctrl13 (-0.194, p_adj 8.4e-67)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.300, p_adj 5.1e-84), hlsjs (-3.750, p_adj 3.3e-127), festive (-3.661, p_adj 4.2e-127), robustmpc (-2.700, p_adj 3.3e-101), pensieve_v12 (-0.586, p_adj 2.7e-11), pensieve_ctrl13 (-0.334, p_adj 1.5e-06)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.071, p_adj 2.2e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.467, p_adj 4.3e-05), festive (-0.636, p_adj 0.00043)


### all / sf2
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.492 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.094 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.163 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.593, p_adj 0.0016)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.145, p_adj 5.8e-11), bba0 (-0.606, p_adj 1.7e-47)
* C (trade-off) switches worse vs dashjs_throughput (-3.769, p_adj 2.7e-109), dashjs_dynamic (-0.346, p_adj 0.029), hlsjs (-8.385, p_adj 1.2e-135), festive (-7.209, p_adj 5.9e-140), robustmpc (-3.461, p_adj 1.1e-83), pensieve_v12 (-2.104, p_adj 3.2e-41), pensieve_ctrl13 (-1.845, p_adj 2.5e-33)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.217, p_adj 5.1e-111), hlsjs (-0.452, p_adj 7.5e-136), festive (-0.541, p_adj 1.6e-143), robustmpc (-0.228, p_adj 5.5e-108), pensieve_v12 (-0.210, p_adj 2.7e-85), pensieve_ctrl13 (-0.196, p_adj 4.4e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.316, p_adj 2.3e-84), hlsjs (-3.766, p_adj 1.7e-127), festive (-3.677, p_adj 1.7e-127), robustmpc (-2.716, p_adj 5.5e-102), pensieve_v12 (-0.602, p_adj 1.7e-11), pensieve_ctrl13 (-0.350, p_adj 7e-07)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.426, p_adj 0.022)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.077, p_adj 2.6e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.485, p_adj 9.4e-06), festive (-0.654, p_adj 0.00017)


### all / sf25
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.031
* A1 scenario norway_3g:train: -1.484 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.094 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.140 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.621, p_adj 0.00042)
* B stall_events worse vs robustmpc (-0.059, p_adj 0.014)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.130, p_adj 1.2e-07), bba0 (-0.590, p_adj 2e-46)
* C (trade-off) switches worse vs dashjs_throughput (-3.840, p_adj 1.6e-109), dashjs_dynamic (-0.416, p_adj 0.015), hlsjs (-8.455, p_adj 1.3e-135), festive (-7.280, p_adj 4.1e-140), robustmpc (-3.531, p_adj 3.4e-85), pensieve_v12 (-2.174, p_adj 1.6e-42), pensieve_ctrl13 (-1.916, p_adj 1.8e-35)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.223, p_adj 2.1e-112), hlsjs (-0.458, p_adj 6.4e-136), festive (-0.546, p_adj 1.2e-143), robustmpc (-0.234, p_adj 2.1e-109), pensieve_v12 (-0.216, p_adj 1.6e-86), pensieve_ctrl13 (-0.201, p_adj 1.4e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.340, p_adj 4.9e-85), hlsjs (-3.790, p_adj 8.1e-128), festive (-3.701, p_adj 8.1e-128), robustmpc (-2.739, p_adj 1.1e-102), pensieve_v12 (-0.626, p_adj 6.3e-12), pensieve_ctrl13 (-0.374, p_adj 7.7e-07)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.454, p_adj 0.006)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.028, p_adj 0.021), festive (-0.083, p_adj 4.7e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.460, p_adj 2e-05), festive (-0.628, p_adj 0.00032)


### all / sf3
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.461 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.266 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.205 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.683, p_adj 8e-06)
* B stall_events worse vs robustmpc (-0.074, p_adj 0.0023)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.110, p_adj 8e-05), bba0 (-0.570, p_adj 6.7e-45)
* C (trade-off) switches worse vs dashjs_throughput (-3.885, p_adj 2.2e-110), dashjs_dynamic (-0.462, p_adj 0.01), hlsjs (-8.501, p_adj 1.8e-135), festive (-7.325, p_adj 1.5e-140), robustmpc (-3.577, p_adj 1.4e-85), pensieve_v12 (-2.220, p_adj 5.6e-43), pensieve_ctrl13 (-1.961, p_adj 1.6e-36)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.226, p_adj 1.5e-113), hlsjs (-0.461, p_adj 5.8e-136), festive (-0.550, p_adj 5.7e-144), robustmpc (-0.237, p_adj 1.3e-110), pensieve_v12 (-0.219, p_adj 5.6e-87), pensieve_ctrl13 (-0.205, p_adj 3.4e-71)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.391, p_adj 1.9e-87), hlsjs (-3.841, p_adj 3.2e-128), festive (-3.752, p_adj 3.2e-128), robustmpc (-2.791, p_adj 1.7e-104), pensieve_v12 (-0.677, p_adj 2.3e-13), pensieve_ctrl13 (-0.425, p_adj 4.1e-08)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.516, p_adj 0.00036), festive (-0.412, p_adj 0.022)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.033, p_adj 0.0082), festive (-0.088, p_adj 1.2e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.504, p_adj 5.8e-07), festive (-0.672, p_adj 2.1e-05)


### all / sf2_cz2
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.492 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.468 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.112 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.702, p_adj 1.5e-05)
* B stall_events worse vs robustmpc (-0.073, p_adj 0.0018)
* B any_stall worse vs robustmpc (-0.039, p_adj 0.0097)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.081, p_adj 0.00061), bba0 (-0.541, p_adj 6.5e-40)
* C (trade-off) switches worse vs dashjs_throughput (-3.386, p_adj 2.4e-95), hlsjs (-8.001, p_adj 1e-133), festive (-6.826, p_adj 2.7e-139), robustmpc (-3.077, p_adj 3.1e-70), pensieve_v12 (-1.720, p_adj 8.1e-30), pensieve_ctrl13 (-1.462, p_adj 4.3e-24)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.191, p_adj 4.6e-98), hlsjs (-0.426, p_adj 2e-134), festive (-0.514, p_adj 2.6e-143), robustmpc (-0.202, p_adj 9.7e-94), pensieve_v12 (-0.183, p_adj 4.4e-76), pensieve_ctrl13 (-0.169, p_adj 2.2e-60)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.077, p_adj 2.4e-73), hlsjs (-3.527, p_adj 6.3e-123), festive (-3.438, p_adj 1.7e-123), robustmpc (-2.477, p_adj 3.8e-92), pensieve_v12 (-0.363, p_adj 4.7e-06), pensieve_ctrl13 (-0.111, p_adj 0.005)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.535, p_adj 0.001), festive (-0.431, p_adj 0.026)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.047, p_adj 0.00033), festive (-0.101, p_adj 1.4e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.562, p_adj 1.4e-07), festive (-0.731, p_adj 8.5e-06)


### all / sf2_ff1
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.116
* A1 scenario norway_3g:train: -1.492 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.343 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.795 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.257 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.768, p_adj 1.8e-06)
* B stall_events worse vs robustmpc (-0.091, p_adj 0.00018)
* B any_stall worse vs robustmpc (-0.051, p_adj 0.0015)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.047, p_adj 0.019), bba0 (-0.507, p_adj 6.4e-34)
* C (trade-off) switches worse vs dashjs_throughput (-3.548, p_adj 2.7e-100), hlsjs (-8.164, p_adj 2e-133), festive (-6.989, p_adj 8.9e-139), robustmpc (-3.240, p_adj 1.5e-73), pensieve_v12 (-1.883, p_adj 1.6e-34), pensieve_ctrl13 (-1.625, p_adj 9.3e-28)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.206, p_adj 5.2e-106), hlsjs (-0.441, p_adj 4.7e-133), festive (-0.530, p_adj 1.6e-143), robustmpc (-0.217, p_adj 1.7e-95), pensieve_v12 (-0.199, p_adj 8.6e-81), pensieve_ctrl13 (-0.184, p_adj 4.8e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.246, p_adj 1.7e-79), hlsjs (-3.695, p_adj 2.2e-124), festive (-3.606, p_adj 2e-124), robustmpc (-2.645, p_adj 3.2e-98), pensieve_v12 (-0.531, p_adj 1.8e-09), pensieve_ctrl13 (-0.280, p_adj 2.2e-05)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.601, p_adj 3.3e-05), festive (-0.497, p_adj 0.0066)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.059, p_adj 1.2e-05), festive (-0.114, p_adj 2.7e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.617, p_adj 1.7e-09), festive (-0.786, p_adj 2.1e-06)


### all / sf2_ev48
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* A1 scenario norway_3g:tram per-session vs bola: won 43/107, median -0.018
* A1 scenario norway_3g:train: -1.488 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.023 vs best competitor -2.003
* A1 scenario belgium_4g:train: 6.799 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.272 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.204, p_adj 3.9e-21), bba0 (-0.664, p_adj 1.1e-54)
* C (trade-off) switches worse vs dashjs_throughput (-4.378, p_adj 1.9e-115), dashjs_dynamic (-0.954, p_adj 7.4e-06), hlsjs (-8.993, p_adj 3e-136), festive (-7.818, p_adj 1.2e-141), robustmpc (-4.069, p_adj 1.3e-95), pensieve_v12 (-2.712, p_adj 6.5e-59), pensieve_ctrl13 (-2.454, p_adj 6.8e-50)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.229, p_adj 2.4e-113), hlsjs (-0.464, p_adj 2.8e-136), festive (-0.553, p_adj 4.9e-144), robustmpc (-0.240, p_adj 3.9e-111), pensieve_v12 (-0.222, p_adj 1.2e-89), pensieve_ctrl13 (-0.207, p_adj 8.2e-73)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.695, p_adj 1.4e-91), hlsjs (-4.144, p_adj 1.1e-128), festive (-4.056, p_adj 1.1e-128), robustmpc (-3.094, p_adj 2.5e-107), pensieve_v12 (-0.981, p_adj 6.6e-22), pensieve_ctrl13 (-0.729, p_adj 6.1e-15)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.053, p_adj 0.00024)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.373, p_adj 0.0039), festive (-0.541, p_adj 0.005)


### all / sf2_s3
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.490 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.229 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.094 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.259 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.621, p_adj 0.0008)
* B stall_events worse vs robustmpc (-0.071, p_adj 0.0039)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.130, p_adj 7.2e-09), bba0 (-0.591, p_adj 3.7e-46)
* C (trade-off) switches worse vs dashjs_throughput (-3.644, p_adj 9.4e-106), hlsjs (-8.259, p_adj 1.3e-135), festive (-7.084, p_adj 7e-140), robustmpc (-3.336, p_adj 6.5e-81), pensieve_v12 (-1.978, p_adj 7.8e-38), pensieve_ctrl13 (-1.720, p_adj 1e-29)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.211, p_adj 4.2e-108), hlsjs (-0.447, p_adj 7.6e-136), festive (-0.535, p_adj 1.6e-143), robustmpc (-0.222, p_adj 7.1e-106), pensieve_v12 (-0.204, p_adj 3.5e-82), pensieve_ctrl13 (-0.190, p_adj 1.4e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.239, p_adj 5.4e-81), hlsjs (-3.688, p_adj 3.4e-127), festive (-3.600, p_adj 3.4e-127), robustmpc (-2.638, p_adj 2.6e-100), pensieve_v12 (-0.524, p_adj 1.5e-09), pensieve_ctrl13 (-0.273, p_adj 2.5e-05)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.454, p_adj 0.0038)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.077, p_adj 2.6e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.418, p_adj 7.4e-06), festive (-0.587, p_adj 0.00054)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| ab4 | 3 | 3 | 7 | no |
| sf15 | 3 | 0 | 5 | no |
| sf2 | 2 | 1 | 7 | no |
| sf25 | 3 | 1 | 6 | no |
| sf3 | 1 | 1 | 8 | no |
| sf2_cz2 | 1 | 0 | 8 | no |
| sf2_ff1 | 1 | 1 | 8 | no |
| sf2_ev48 | 3 | 1 | 3 | no |
| sf2_s3 | 2 | 0 | 7 | no |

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


### irish4g / ab4
* A1 mean hard vs bola: tie (+0.303, p 0.1)
* A1 scenario ireland_4g:train_B: -0.245 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.192 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.594, p_adj 3.3e-05), robustmpc (-0.208, p_adj 6.8e-12)
* A2 qoe_sw4 worse vs robustmpc (-0.030, p_adj 0.01)
* B rebuffer_s worse vs robustmpc (-2.153, p_adj 1.9e-28), bola (-2.074, p_adj 6.2e-27)
* B stall_events worse vs robustmpc (-0.337, p_adj 9.4e-24), bola (-0.280, p_adj 1.1e-19)
* B any_stall worse vs robustmpc (-0.256, p_adj 1.2e-28), bola (-0.269, p_adj 2.9e-31)
* B longest_stall_s worse vs bola (-1.790, p_adj 9.7e-27)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.215, p_adj 1.8e-06)
* C (trade-off) switches worse vs dashjs_throughput (-3.422, p_adj 1.8e-62), hlsjs (-8.659, p_adj 3.4e-90), festive (-7.532, p_adj 4.1e-95), robustmpc (-3.275, p_adj 2.1e-47), pensieve_v12 (-2.171, p_adj 1.3e-26), pensieve_ctrl13 (-2.566, p_adj 4.3e-40)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.268, p_adj 4.2e-71), hlsjs (-0.561, p_adj 3.7e-91), festive (-0.658, p_adj 3.3e-97), robustmpc (-0.283, p_adj 3.5e-69), pensieve_v12 (-0.286, p_adj 9e-69), pensieve_ctrl13 (-0.300, p_adj 6.1e-71)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.137, p_adj 4.8e-52), hlsjs (-3.722, p_adj 1.9e-83), festive (-3.651, p_adj 2.2e-83), robustmpc (-2.654, p_adj 5.5e-66), pensieve_v12 (-0.775, p_adj 2.1e-11), pensieve_ctrl13 (-0.859, p_adj 6.1e-14)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.161, p_adj 0.00055), festive (-1.976, p_adj 5.5e-21)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.231, p_adj 2.6e-13)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.088, p_adj 2.4e-06), dashjs_dynamic (-0.214, p_adj 4.8e-22), hlsjs (-0.147, p_adj 6.5e-12), festive (-0.344, p_adj 1.3e-41), pensieve_v12 (-0.147, p_adj 6.5e-11), pensieve_ctrl13 (-0.090, p_adj 2.7e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.946, p_adj 3e-23)


### irish4g / sf15
* A1 mean easy vs bba0: tie (+0.417, p 0.057)
* A1 per-session easy vs bba0: won 20/26, median +0.301, p 0.055
* A1 scenario ireland_4g:train_B: -0.154 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.830, p_adj 0.00023), bola (-0.750, p_adj 0.00023)
* B any_stall worse vs bola (-0.037, p_adj 0.019)
* B longest_stall_s worse vs robustmpc (-0.015, p_adj 1e-21), bola (-0.766, p_adj 3.2e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.184, p_adj 6.7e-14), bba0 (-0.705, p_adj 3e-33)
* C (trade-off) switches worse vs dashjs_throughput (-3.595, p_adj 5.6e-74), hlsjs (-8.832, p_adj 9.2e-93), festive (-7.705, p_adj 2.7e-95), robustmpc (-3.447, p_adj 3.8e-57), pensieve_v12 (-2.344, p_adj 6.9e-34), pensieve_ctrl13 (-2.739, p_adj 7.6e-45)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.244, p_adj 6.3e-76), hlsjs (-0.537, p_adj 2.8e-93), festive (-0.635, p_adj 4.8e-97), robustmpc (-0.259, p_adj 6.3e-76), pensieve_v12 (-0.263, p_adj 6.7e-69), pensieve_ctrl13 (-0.277, p_adj 6.7e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.186, p_adj 3e-55), hlsjs (-3.771, p_adj 9.3e-88), festive (-3.700, p_adj 9.3e-88), robustmpc (-2.703, p_adj 2.4e-70), pensieve_v12 (-0.824, p_adj 1.2e-13), pensieve_ctrl13 (-0.908, p_adj 3.7e-15)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.653, p_adj 0.0062)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.112, p_adj 1.1e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.921, p_adj 4.6e-06)


### irish4g / sf2
* A1 mean easy vs bba0: tie (+0.431, p 0.05)
* A1 scenario ireland_4g:train_B: -0.163 vs best competitor 0.596
* A2 qoe_sw4 worse vs robustmpc (-0.000, p_adj 0.0011)
* B rebuffer_s worse vs robustmpc (-0.861, p_adj 4.8e-05), bola (-0.781, p_adj 5.1e-05)
* B stall_events worse vs robustmpc (-0.069, p_adj 0.039)
* B any_stall worse vs robustmpc (-0.034, p_adj 0.041), bola (-0.047, p_adj 0.0019)
* B longest_stall_s worse vs robustmpc (-0.039, p_adj 7.3e-21), bola (-0.790, p_adj 4.6e-08)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.174, p_adj 4.9e-12), bba0 (-0.696, p_adj 8.7e-33)
* C (trade-off) switches worse vs dashjs_throughput (-3.576, p_adj 2.9e-73), hlsjs (-8.814, p_adj 9.6e-93), festive (-7.686, p_adj 8.2e-95), robustmpc (-3.429, p_adj 8e-57), pensieve_v12 (-2.325, p_adj 2.7e-33), pensieve_ctrl13 (-2.720, p_adj 7.8e-46)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.245, p_adj 3.3e-76), hlsjs (-0.539, p_adj 2.8e-93), festive (-0.636, p_adj 7.1e-97), robustmpc (-0.260, p_adj 4.6e-76), pensieve_v12 (-0.264, p_adj 2.8e-69), pensieve_ctrl13 (-0.278, p_adj 2.5e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.192, p_adj 4.3e-55), hlsjs (-3.776, p_adj 8.4e-88), festive (-3.705, p_adj 8.4e-88), robustmpc (-2.708, p_adj 5.5e-70), pensieve_v12 (-0.829, p_adj 1e-13), pensieve_ctrl13 (-0.914, p_adj 2e-15)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.683, p_adj 0.0023)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.122, p_adj 3.6e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.946, p_adj 1.2e-06)


### irish4g / sf25
* A1 mean easy vs bba0: tie (+0.431, p 0.05)
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.031
* A1 scenario ireland_4g:train_B: -0.140 vs best competitor 0.596
* A2 qoe_sw4 worse vs robustmpc (-0.019, p_adj 0.0029)
* B rebuffer_s worse vs robustmpc (-0.887, p_adj 9.9e-06), bola (-0.807, p_adj 9.9e-06)
* B stall_events worse vs robustmpc (-0.092, p_adj 0.0045)
* B any_stall worse vs robustmpc (-0.039, p_adj 0.022), bola (-0.053, p_adj 0.00082)
* B longest_stall_s worse vs bola (-0.740, p_adj 3.1e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.158, p_adj 4.6e-09), bba0 (-0.679, p_adj 4.7e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.658, p_adj 7.6e-73), hlsjs (-8.895, p_adj 1.4e-92), festive (-7.768, p_adj 4.5e-95), robustmpc (-3.510, p_adj 5e-58), pensieve_v12 (-2.407, p_adj 2.5e-34), pensieve_ctrl13 (-2.802, p_adj 5.6e-48)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.252, p_adj 3.2e-77), hlsjs (-0.545, p_adj 2.5e-93), festive (-0.643, p_adj 7.3e-97), robustmpc (-0.267, p_adj 4.8e-77), pensieve_v12 (-0.271, p_adj 1.8e-70), pensieve_ctrl13 (-0.285, p_adj 1.8e-70)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.225, p_adj 3.6e-55), hlsjs (-3.810, p_adj 5.9e-88), festive (-3.739, p_adj 5.9e-88), robustmpc (-2.742, p_adj 8.9e-71), pensieve_v12 (-0.863, p_adj 2.8e-14), pensieve_ctrl13 (-0.947, p_adj 2.1e-15)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.710, p_adj 0.00081)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.127, p_adj 1.4e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.896, p_adj 6e-06)


### irish4g / sf3
* A1 scenario ireland_4g:train_B: -0.205 vs best competitor 0.596
* A2 qoe_sw4 worse vs robustmpc (-0.040, p_adj 0.011)
* B rebuffer_s worse vs robustmpc (-0.969, p_adj 1.3e-07), bola (-0.889, p_adj 1.8e-07)
* B stall_events worse vs robustmpc (-0.110, p_adj 0.00052), bola (-0.053, p_adj 0.018)
* B any_stall worse vs robustmpc (-0.044, p_adj 0.011), bola (-0.058, p_adj 0.00029)
* B longest_stall_s worse vs robustmpc (-0.048, p_adj 2.1e-18), bola (-0.799, p_adj 6.7e-09)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.135, p_adj 3.4e-06), bba0 (-0.656, p_adj 6.4e-31)
* C (trade-off) switches worse vs dashjs_throughput (-3.705, p_adj 1.4e-73), hlsjs (-8.942, p_adj 1.4e-92), festive (-7.815, p_adj 1.5e-95), robustmpc (-3.558, p_adj 6.2e-58), pensieve_v12 (-2.454, p_adj 1.3e-34), pensieve_ctrl13 (-2.849, p_adj 1.1e-48)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.257, p_adj 5.3e-78), hlsjs (-0.550, p_adj 2.3e-93), festive (-0.647, p_adj 5e-97), robustmpc (-0.271, p_adj 2.2e-77), pensieve_v12 (-0.275, p_adj 1.3e-70), pensieve_ctrl13 (-0.289, p_adj 3.5e-71)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.300, p_adj 1.1e-57), hlsjs (-3.885, p_adj 1.9e-88), festive (-3.814, p_adj 1.9e-88), robustmpc (-2.817, p_adj 2.8e-72), pensieve_v12 (-0.937, p_adj 4.2e-16), pensieve_ctrl13 (-1.022, p_adj 1.2e-17)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.792, p_adj 6.8e-05)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.003, p_adj 0.046)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.132, p_adj 5.8e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.955, p_adj 1.6e-07)


### irish4g / sf2_cz2
* A1 scenario ireland_4g:train_B: -0.112 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-1.004, p_adj 1.7e-07), bola (-0.925, p_adj 6e-07)
* B stall_events worse vs robustmpc (-0.110, p_adj 0.00024), bola (-0.053, p_adj 0.017)
* B any_stall worse vs robustmpc (-0.064, p_adj 0.00019), bola (-0.078, p_adj 1.9e-06)
* B longest_stall_s worse vs robustmpc (-0.140, p_adj 2e-16), bola (-0.891, p_adj 6.5e-10)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.099, p_adj 7.9e-05), bba0 (-0.620, p_adj 3.2e-27)
* C (trade-off) switches worse vs dashjs_throughput (-3.149, p_adj 1.1e-62), hlsjs (-8.386, p_adj 1.2e-91), festive (-7.259, p_adj 1.5e-94), robustmpc (-3.002, p_adj 5.8e-47), pensieve_v12 (-1.898, p_adj 4.9e-24), pensieve_ctrl13 (-2.293, p_adj 2.1e-36)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.218, p_adj 4.7e-67), hlsjs (-0.511, p_adj 1.6e-92), festive (-0.608, p_adj 1.1e-96), robustmpc (-0.233, p_adj 5.6e-67), pensieve_v12 (-0.236, p_adj 1.4e-62), pensieve_ctrl13 (-0.250, p_adj 6.8e-65)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.922, p_adj 9.7e-47), hlsjs (-3.507, p_adj 1.5e-83), festive (-3.436, p_adj 2.5e-84), robustmpc (-2.439, p_adj 3.7e-62), pensieve_v12 (-0.559, p_adj 5.1e-08), pensieve_ctrl13 (-0.644, p_adj 1.6e-09)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.827, p_adj 7.2e-05)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.003, p_adj 0.042)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.153, p_adj 1e-14)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.046, p_adj 3.2e-08)


### irish4g / sf2_ff1
* A1 scenario ireland_4g:train_B: -0.257 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.023, p_adj 0.0051)
* B rebuffer_s worse vs robustmpc (-1.053, p_adj 9.5e-09), bola (-0.973, p_adj 1.4e-08)
* B stall_events worse vs robustmpc (-0.134, p_adj 2.6e-05), bola (-0.076, p_adj 0.0037)
* B any_stall worse vs robustmpc (-0.083, p_adj 7.1e-06), bola (-0.097, p_adj 2e-08)
* B longest_stall_s worse vs robustmpc (-0.176, p_adj 5e-13), bola (-0.927, p_adj 1.1e-11)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.069, p_adj 0.0014), bba0 (-0.590, p_adj 6e-24)
* C (trade-off) switches worse vs dashjs_throughput (-3.398, p_adj 3.2e-68), hlsjs (-8.636, p_adj 8e-92), festive (-7.508, p_adj 1.3e-94), robustmpc (-3.251, p_adj 1e-50), pensieve_v12 (-2.147, p_adj 1.2e-29), pensieve_ctrl13 (-2.542, p_adj 3.1e-42)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.241, p_adj 4.2e-74), hlsjs (-0.534, p_adj 2.2e-92), festive (-0.632, p_adj 7.1e-97), robustmpc (-0.256, p_adj 2.8e-70), pensieve_v12 (-0.260, p_adj 1.2e-68), pensieve_ctrl13 (-0.274, p_adj 5.6e-70)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.127, p_adj 4.3e-52), hlsjs (-3.712, p_adj 3.7e-86), festive (-3.641, p_adj 2.3e-86), robustmpc (-2.644, p_adj 4e-68), pensieve_v12 (-0.764, p_adj 1.9e-12), pensieve_ctrl13 (-0.849, p_adj 6.7e-14)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.876, p_adj 9.7e-06)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.027, p_adj 0.011)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.041, p_adj 0.021), festive (-0.171, p_adj 6.3e-17)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.083, p_adj 5.5e-09)


### irish4g / sf2_ev48
* A1 mean easy vs bba0: tie (+0.401, p 0.068)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.086
* A1 scenario ireland_4g:train_B: -0.272 vs best competitor 0.596
* A2 qoe_sw4 worse vs robustmpc (-0.024, p_adj 0.0072)
* B rebuffer_s worse vs robustmpc (-0.660, p_adj 0.021), bola (-0.580, p_adj 0.0075)
* B longest_stall_s worse vs bola (-0.637, p_adj 6.7e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.228, p_adj 1.5e-18), bba0 (-0.749, p_adj 1.5e-36)
* C (trade-off) switches worse vs dashjs_throughput (-3.993, p_adj 1.5e-76), hlsjs (-9.231, p_adj 4.1e-93), festive (-8.103, p_adj 9.6e-96), robustmpc (-3.846, p_adj 7.7e-62), pensieve_v12 (-2.742, p_adj 5.6e-40), pensieve_ctrl13 (-3.137, p_adj 1.7e-53)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.254, p_adj 7.8e-78), hlsjs (-0.548, p_adj 1.2e-93), festive (-0.645, p_adj 4.8e-97), robustmpc (-0.269, p_adj 7.8e-78), pensieve_v12 (-0.273, p_adj 5e-70), pensieve_ctrl13 (-0.287, p_adj 1.1e-70)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.410, p_adj 4e-58), hlsjs (-3.995, p_adj 6.3e-88), festive (-3.924, p_adj 6.3e-88), robustmpc (-2.927, p_adj 5.5e-71), pensieve_v12 (-1.047, p_adj 1.6e-17), pensieve_ctrl13 (-1.132, p_adj 1.4e-20)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.483, p_adj 0.03)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.107, p_adj 2e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.792, p_adj 0.00013)


### irish4g / sf2_s3
* A1 mean easy vs bba0: tie (+0.431, p 0.05)
* A1 scenario ireland_4g:train_B: -0.259 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.918, p_adj 4.7e-06), bola (-0.839, p_adj 4.7e-06)
* B stall_events worse vs robustmpc (-0.107, p_adj 0.00083), bola (-0.049, p_adj 0.038)
* B any_stall worse vs robustmpc (-0.034, p_adj 0.041), bola (-0.047, p_adj 0.0019)
* B longest_stall_s worse vs bola (-0.738, p_adj 3.4e-08)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.156, p_adj 6.1e-10), bba0 (-0.677, p_adj 7.8e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.425, p_adj 2e-70), hlsjs (-8.663, p_adj 9.7e-93), festive (-7.536, p_adj 8.7e-95), robustmpc (-3.278, p_adj 1.6e-54), pensieve_v12 (-2.175, p_adj 2.5e-30), pensieve_ctrl13 (-2.569, p_adj 1e-41)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.238, p_adj 3.7e-74), hlsjs (-0.531, p_adj 2.8e-93), festive (-0.629, p_adj 7.1e-97), robustmpc (-0.253, p_adj 9.4e-75), pensieve_v12 (-0.257, p_adj 7.1e-67), pensieve_ctrl13 (-0.271, p_adj 3.8e-67)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.088, p_adj 4.1e-52), hlsjs (-3.673, p_adj 2.5e-87), festive (-3.602, p_adj 2.5e-87), robustmpc (-2.605, p_adj 1.3e-68), pensieve_v12 (-0.725, p_adj 1.8e-11), pensieve_ctrl13 (-0.810, p_adj 9e-13)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.741, p_adj 0.0019)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.122, p_adj 3.6e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.894, p_adj 2.2e-06)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| ab4 | 2 | 0 | 2 | no |
| sf15 | 9 | 0 | 0 | no |
| sf2 | 8 | 0 | 0 | no |
| sf25 | 8 | 0 | 0 | no |
| sf3 | 7 | 0 | 0 | no |
| sf2_cz2 | 7 | 0 | 0 | no |
| sf2_ff1 | 6 | 0 | 0 | no |
| sf2_ev48 | 12 | 0 | 0 | no |
| sf2_s3 | 8 | 0 | 0 | no |

### v3pool / E
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.762 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.083, p_adj 0.0011), pensieve_ctrl13 (-0.052, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.130, p_adj 7.2e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.713, p_adj 2.7e-30), dashjs_dynamic (-1.131, p_adj 0.0022), hlsjs (-7.059, p_adj 2.3e-40), festive (-5.785, p_adj 6.8e-43), robustmpc (-3.076, p_adj 1.6e-21), pensieve_v12 (-1.201, p_adj 4.6e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 3.5e-34), hlsjs (-0.248, p_adj 2e-41), festive (-0.318, p_adj 8e-48), robustmpc (-0.135, p_adj 1.4e-24), pensieve_v12 (-0.072, p_adj 9.3e-17)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.405, p_adj 1.4e-27), hlsjs (-3.578, p_adj 1.5e-38), festive (-3.453, p_adj 1.8e-38), robustmpc (-2.564, p_adj 1.6e-30)


### v3pool / ab4
* A1 scenario norway_3g:train: -1.491 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.725 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.083, p_adj 0.0011), pensieve_ctrl13 (-0.052, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.203, p_adj 3e-07)
* C (trade-off) switches worse vs dashjs_throughput (-3.657, p_adj 1.7e-30), dashjs_dynamic (-1.076, p_adj 0.0029), hlsjs (-7.003, p_adj 2.4e-40), festive (-5.730, p_adj 5.5e-43), robustmpc (-3.021, p_adj 8.7e-22), pensieve_v12 (-1.145, p_adj 4e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.125, p_adj 8.4e-36), hlsjs (-0.242, p_adj 2.3e-41), festive (-0.312, p_adj 8e-48), robustmpc (-0.129, p_adj 1.7e-24), pensieve_v12 (-0.066, p_adj 1.7e-16)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.349, p_adj 1.6e-27), hlsjs (-3.522, p_adj 1e-38), festive (-3.398, p_adj 1.2e-38), robustmpc (-2.509, p_adj 1.1e-30)


### v3pool / sf15
* A1 mean easy vs hlsjs: tie (+1.377, p 0.051)
* A1 mean easy vs pensieve_ctrl13: tie (+0.224, p 0.17)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.499 vs best competitor -1.244
* A1 scenario norway_3g:car: 0.556 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.094 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.432, p_adj 6.6e-20)
* C (trade-off) switches worse vs dashjs_throughput (-4.163, p_adj 2.4e-37), dashjs_dynamic (-1.581, p_adj 1.7e-05), hlsjs (-7.509, p_adj 1.9e-43), festive (-6.235, p_adj 1.3e-45), robustmpc (-3.526, p_adj 1.5e-28), pensieve_v12 (-1.651, p_adj 5.6e-10)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.157, p_adj 1.5e-39), hlsjs (-0.274, p_adj 1.5e-44), festive (-0.344, p_adj 1.9e-47), robustmpc (-0.161, p_adj 1.3e-33), pensieve_v12 (-0.098, p_adj 2.2e-19), pensieve_ctrl13 (-0.025, p_adj 0.00037)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.533, p_adj 2.6e-30), hlsjs (-3.706, p_adj 1.2e-40), festive (-3.581, p_adj 1.2e-40), robustmpc (-2.692, p_adj 2.4e-32)


### v3pool / sf2
* A1 mean easy vs hlsjs: tie (+1.377, p 0.051)
* A1 mean easy vs pensieve_ctrl13: tie (+0.224, p 0.17)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.492 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.094 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.421, p_adj 2.3e-19)
* C (trade-off) switches worse vs dashjs_throughput (-4.163, p_adj 2.2e-37), dashjs_dynamic (-1.581, p_adj 2.4e-05), hlsjs (-7.509, p_adj 1.9e-43), festive (-6.235, p_adj 1.1e-45), robustmpc (-3.526, p_adj 2.1e-28), pensieve_v12 (-1.651, p_adj 9e-10)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.159, p_adj 5.4e-40), hlsjs (-0.276, p_adj 1.5e-44), festive (-0.346, p_adj 1.2e-47), robustmpc (-0.163, p_adj 1.4e-34), pensieve_v12 (-0.100, p_adj 7.7e-20), pensieve_ctrl13 (-0.027, p_adj 0.00017)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.571, p_adj 8.7e-31), dashjs_dynamic (-0.457, p_adj 0.04), hlsjs (-3.744, p_adj 5.3e-41), festive (-3.619, p_adj 5.3e-41), robustmpc (-2.730, p_adj 1.9e-33)


### v3pool / sf25
* A1 mean easy vs hlsjs: tie (+1.380, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.227, p 0.16)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.484 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.094 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.410, p_adj 6.3e-19)
* C (trade-off) switches worse vs dashjs_throughput (-4.211, p_adj 5.8e-38), bola (-0.716, p_adj 0.041), dashjs_dynamic (-1.630, p_adj 1.5e-05), hlsjs (-7.557, p_adj 1.5e-43), festive (-6.284, p_adj 1e-45), robustmpc (-3.574, p_adj 9.7e-29), pensieve_v12 (-1.699, p_adj 5.2e-10)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.162, p_adj 1.5e-40), hlsjs (-0.279, p_adj 1.5e-44), festive (-0.349, p_adj 8.1e-48), robustmpc (-0.166, p_adj 3.5e-35), pensieve_v12 (-0.103, p_adj 4.8e-20), pensieve_ctrl13 (-0.030, p_adj 8.9e-05)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.574, p_adj 1.9e-31), dashjs_dynamic (-0.460, p_adj 0.042), hlsjs (-3.747, p_adj 4.4e-41), festive (-3.623, p_adj 4.4e-41), robustmpc (-2.734, p_adj 3.2e-33)


### v3pool / sf3
* A1 mean easy vs pensieve_ctrl13: tie (+0.237, p 0.15)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.351, p 0.051
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.461 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.266 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.394, p_adj 2.2e-18)
* C (trade-off) switches worse vs dashjs_throughput (-4.253, p_adj 4.2e-38), bola (-0.758, p_adj 0.033), dashjs_dynamic (-1.671, p_adj 1.1e-05), hlsjs (-7.599, p_adj 1.7e-43), festive (-6.325, p_adj 8.9e-46), robustmpc (-3.616, p_adj 3.1e-29), pensieve_v12 (-1.740, p_adj 3.9e-10)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.164, p_adj 1.2e-40), hlsjs (-0.281, p_adj 1.5e-44), festive (-0.351, p_adj 5.5e-48), robustmpc (-0.168, p_adj 1.8e-36), pensieve_v12 (-0.105, p_adj 5.2e-20), pensieve_ctrl13 (-0.032, p_adj 3.4e-05)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.578, p_adj 2.3e-31), dashjs_dynamic (-0.464, p_adj 0.044), hlsjs (-3.751, p_adj 4.6e-41), festive (-3.626, p_adj 4.6e-41), robustmpc (-2.737, p_adj 1.6e-33)


### v3pool / sf2_cz2
* A1 mean easy vs hlsjs: tie (+1.399, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.247, p 0.15)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.492 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.468 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.379, p_adj 2.1e-17)
* C (trade-off) switches worse vs dashjs_throughput (-3.869, p_adj 5.2e-34), dashjs_dynamic (-1.287, p_adj 0.00057), hlsjs (-7.215, p_adj 8.3e-43), festive (-5.941, p_adj 3.3e-45), robustmpc (-3.232, p_adj 9.6e-25), pensieve_v12 (-1.356, p_adj 2e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.135, p_adj 7.9e-37), hlsjs (-0.252, p_adj 4.5e-44), festive (-0.322, p_adj 1.2e-47), robustmpc (-0.138, p_adj 7.7e-30), pensieve_v12 (-0.076, p_adj 9.2e-18), pensieve_ctrl13 (-0.003, p_adj 0.0032)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.394, p_adj 6.1e-28), hlsjs (-3.567, p_adj 1.1e-40), festive (-3.443, p_adj 1.1e-40), robustmpc (-2.554, p_adj 2.4e-31)


### v3pool / sf2_ff1
* A1 mean easy vs pensieve_ctrl13: tie (+0.280, p 0.11)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.361, p 0.051
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.116
* A1 scenario norway_3g:train: -1.492 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.343 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.795 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.338, p_adj 7.9e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.855, p_adj 1.4e-33), dashjs_dynamic (-1.273, p_adj 0.0006), hlsjs (-7.201, p_adj 7.4e-42), festive (-5.927, p_adj 1.5e-44), robustmpc (-3.218, p_adj 2.1e-24), pensieve_v12 (-1.343, p_adj 5.1e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.134, p_adj 2.7e-36), hlsjs (-0.251, p_adj 1.2e-42), festive (-0.321, p_adj 1.2e-47), robustmpc (-0.137, p_adj 2.4e-28), pensieve_v12 (-0.074, p_adj 3.9e-17), pensieve_ctrl13 (-0.002, p_adj 0.0041)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.488, p_adj 6.6e-29), hlsjs (-3.661, p_adj 1.5e-39), festive (-3.536, p_adj 1.5e-39), robustmpc (-2.647, p_adj 1.3e-31)


### v3pool / sf2_ev48
* A1 mean easy vs hlsjs: tie (+1.329, p 0.056)
* A1 mean easy vs pensieve_v12: tie (+0.199, p 0.059)
* A1 per-session easy vs pensieve_v12: won 10/11, median +0.265, p 0.053
* A1 mean easy vs pensieve_ctrl13: tie (+0.176, p 0.37)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.054
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* A1 scenario norway_3g:tram per-session vs bola: won 43/107, median -0.018
* A1 scenario norway_3g:train: -1.488 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.023 vs best competitor -2.003
* A1 scenario belgium_4g:train: 6.799 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.155, p_adj 0.00028), bba0 (-0.490, p_adj 2.1e-23)
* C (trade-off) switches worse vs dashjs_throughput (-5.163, p_adj 2.3e-40), bola (-1.668, p_adj 9.1e-05), dashjs_dynamic (-2.581, p_adj 2.6e-09), hlsjs (-8.509, p_adj 4.3e-44), festive (-7.235, p_adj 8.2e-47), robustmpc (-4.526, p_adj 2.7e-35), pensieve_v12 (-2.651, p_adj 1.8e-20), pensieve_ctrl13 (-1.059, p_adj 9.1e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.177, p_adj 4.9e-40), hlsjs (-0.294, p_adj 1.5e-44), festive (-0.364, p_adj 5e-48), robustmpc (-0.180, p_adj 6.2e-36), pensieve_v12 (-0.118, p_adj 7.8e-23), pensieve_ctrl13 (-0.045, p_adj 3.3e-06)
* C (trade-off) oscillations worse vs dashjs_throughput (-3.277, p_adj 7.7e-35), bola (-0.976, p_adj 0.00091), dashjs_dynamic (-1.163, p_adj 0.00022), hlsjs (-4.450, p_adj 5.6e-42), festive (-4.325, p_adj 5.6e-42), robustmpc (-3.436, p_adj 1.7e-37), pensieve_v12 (-0.844, p_adj 5.6e-06)


### v3pool / sf2_s3
* A1 mean easy vs hlsjs: tie (+1.377, p 0.051)
* A1 mean easy vs pensieve_ctrl13: tie (+0.224, p 0.17)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:train: -1.490 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.229 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.094 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.413, p_adj 1e-18)
* C (trade-off) switches worse vs dashjs_throughput (-4.090, p_adj 9.5e-37), dashjs_dynamic (-1.509, p_adj 5.5e-05), hlsjs (-7.436, p_adj 1.6e-43), festive (-6.163, p_adj 1.3e-45), robustmpc (-3.453, p_adj 6e-28), pensieve_v12 (-1.578, p_adj 3.1e-09)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.156, p_adj 6.6e-39), hlsjs (-0.273, p_adj 1.5e-44), festive (-0.343, p_adj 1.2e-47), robustmpc (-0.160, p_adj 1e-33), pensieve_v12 (-0.097, p_adj 5.3e-19), pensieve_ctrl13 (-0.024, p_adj 0.00027)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.547, p_adj 2.1e-30), dashjs_dynamic (-0.433, p_adj 0.047), hlsjs (-3.720, p_adj 5.3e-41), festive (-3.595, p_adj 5.3e-41), robustmpc (-2.706, p_adj 4.1e-33)


## Overall: PASS on all three parts

* E: no (none)
* ab4: no (none)
* sf15: no (none)
* sf2: no (none)
* sf25: no (none)
* sf3: no (none)
* sf2_cz2: no (none)
* sf2_ff1: no (none)
* sf2_ev48: no (none)
* sf2_s3: no (none)
