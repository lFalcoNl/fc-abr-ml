# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d22_xf/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| cz2_xf | 6 | 2 | 0 | no |
| cz3_xf | 6 | 2 | 0 | no |
| noow_xf | 6 | 1 | 0 | no |
| oonly_xf | 6 | 0 | 5 | no |
| ow_xf | 9 | 2 | 0 | no |
| tr05_xf | 8 | 1 | 0 | no |

### all / cz2_xf
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.017
* A1 scenario norway_3g:train: -1.381 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.975 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 11.118 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.268 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.644 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.037, p_adj 4.6e-07), dashjs_dynamic (-0.022, p_adj 0.003)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.276, p_adj 7.2e-30), bba0 (-0.737, p_adj 4.7e-45)
* C (trade-off) switches worse vs dashjs_throughput (-2.669, p_adj 1.9e-64), hlsjs (-7.284, p_adj 2.1e-131), festive (-6.109, p_adj 1.7e-132), robustmpc (-2.361, p_adj 2.8e-45), pensieve_v12 (-1.003, p_adj 5.4e-11), pensieve_ctrl13 (-0.745, p_adj 3.8e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.153, p_adj 2.2e-62), hlsjs (-0.388, p_adj 3.2e-130), festive (-0.477, p_adj 4.5e-141), robustmpc (-0.164, p_adj 7.8e-62), pensieve_v12 (-0.146, p_adj 3.7e-52), pensieve_ctrl13 (-0.132, p_adj 1.5e-35)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.730, p_adj 3.7e-57), hlsjs (-3.180, p_adj 2.3e-115), festive (-3.091, p_adj 2.3e-115), robustmpc (-2.130, p_adj 6e-80)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.060, p_adj 9.2e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.064, p_adj 0.047), festive (-0.233, p_adj 0.022)


### all / cz3_xf
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.017
* A1 scenario norway_3g:train: -1.381 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.975 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 11.118 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.390 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.664 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.037, p_adj 5.6e-06), dashjs_dynamic (-0.023, p_adj 0.022)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.227, p_adj 7.9e-19), bba0 (-0.687, p_adj 7.3e-40)
* C (trade-off) switches worse vs dashjs_throughput (-2.395, p_adj 8.4e-55), hlsjs (-7.010, p_adj 1.7e-130), festive (-5.835, p_adj 1.4e-131), robustmpc (-2.086, p_adj 4e-37), pensieve_v12 (-0.729, p_adj 1e-06), pensieve_ctrl13 (-0.471, p_adj 0.00011)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.138, p_adj 1.9e-53), hlsjs (-0.373, p_adj 5.3e-130), festive (-0.461, p_adj 5e-141), robustmpc (-0.149, p_adj 1.8e-55), pensieve_v12 (-0.131, p_adj 9.7e-47), pensieve_ctrl13 (-0.116, p_adj 1.1e-30)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.523, p_adj 3.7e-47), hlsjs (-2.973, p_adj 3.2e-114), festive (-2.884, p_adj 1e-113), robustmpc (-1.923, p_adj 7e-73)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.034, p_adj 0.015), festive (-0.089, p_adj 3.6e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.185, p_adj 0.00055), festive (-0.354, p_adj 0.00055)


### all / noow_xf
* A1 scenario norway_3g:metro per-session vs bola: won 7/14, median -0.009
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.396
* A1 scenario norway_3g:train: -1.391 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.978 vs best competitor -5.879
* A1 scenario belgium_4g:train: 7.193 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.604 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.025, p_adj 0.00031)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.250, p_adj 4.2e-36), bba0 (-0.710, p_adj 3.1e-49)
* C (trade-off) switches worse vs dashjs_throughput (-3.468, p_adj 4.7e-95), hlsjs (-8.083, p_adj 3.5e-133), festive (-6.908, p_adj 1.6e-136), robustmpc (-3.159, p_adj 6.9e-68), pensieve_v12 (-1.802, p_adj 8.3e-28), pensieve_ctrl13 (-1.544, p_adj 4e-24)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.198, p_adj 6.2e-99), hlsjs (-0.433, p_adj 1.9e-131), festive (-0.521, p_adj 2.8e-143), robustmpc (-0.209, p_adj 1.1e-87), pensieve_v12 (-0.190, p_adj 4.2e-72), pensieve_ctrl13 (-0.176, p_adj 7.2e-55)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.237, p_adj 2.1e-78), hlsjs (-3.686, p_adj 2.5e-121), festive (-3.597, p_adj 3.4e-121), robustmpc (-2.636, p_adj 7e-96), pensieve_v12 (-0.522, p_adj 2.8e-08), pensieve_ctrl13 (-0.271, p_adj 9e-06)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.055, p_adj 0.00041)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.282, p_adj 0.027)


### all / oonly_xf
* A1 scenario norway_3g:metro per-session vs bola: won 7/14, median -0.011
* A1 scenario norway_3g:train: -1.364 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.974 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 10.887 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.394 vs best competitor 8.808
* A1 scenario ireland_4g:train_A: -5.654 vs best competitor -5.340
* B rebuffer_s worse vs robustmpc (-0.919, p_adj 7e-13)
* B stall_events worse vs robustmpc (-0.207, p_adj 1.5e-13)
* B any_stall worse vs robustmpc (-0.111, p_adj 1.6e-11), pensieve_v12 (-0.058, p_adj 0.00059)
* B longest_stall_s worse vs robustmpc (-0.092, p_adj 1.3e-11)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.279, p_adj 5.7e-10)
* C (trade-off) switches worse vs dashjs_throughput (-2.653, p_adj 7.8e-59), hlsjs (-7.268, p_adj 1.9e-129), festive (-6.093, p_adj 3.4e-133), robustmpc (-2.345, p_adj 2.4e-44), pensieve_v12 (-0.987, p_adj 1.1e-09), pensieve_ctrl13 (-0.729, p_adj 1.7e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.182, p_adj 6.4e-70), hlsjs (-0.417, p_adj 2.9e-130), festive (-0.505, p_adj 1.6e-141), robustmpc (-0.193, p_adj 9.4e-72), pensieve_v12 (-0.175, p_adj 1.6e-58), pensieve_ctrl13 (-0.160, p_adj 2.2e-43)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.763, p_adj 3.4e-57), hlsjs (-3.213, p_adj 3.6e-117), festive (-3.124, p_adj 4.7e-117), robustmpc (-2.163, p_adj 1e-84)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.752, p_adj 3.1e-11), festive (-0.648, p_adj 6.9e-08)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.141, p_adj 5.2e-07), festive (-0.067, p_adj 0.00084)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.119, p_adj 1.1e-13), dashjs_dynamic (-0.080, p_adj 6.6e-07), festive (-0.174, p_adj 1.3e-22)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.717, p_adj 3.4e-16), festive (-0.886, p_adj 1.2e-14)


### all / ow_xf
* A1 per-session easy vs bba0: won 23/37, median +0.265, p 0.055
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.017
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median +0.000
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.396
* A1 scenario norway_3g:train: -1.388 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.975 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 11.138 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.193 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.607 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.044, p_adj 4.9e-09), dashjs_dynamic (-0.030, p_adj 1.7e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.342, p_adj 1.8e-43), bba0 (-0.803, p_adj 6.7e-51)
* C (trade-off) switches worse vs dashjs_throughput (-3.001, p_adj 2.2e-74), hlsjs (-7.617, p_adj 4e-132), festive (-6.441, p_adj 6.8e-134), robustmpc (-2.693, p_adj 5.1e-55), pensieve_v12 (-1.336, p_adj 1.8e-16), pensieve_ctrl13 (-1.077, p_adj 2.6e-13)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.173, p_adj 2.1e-73), hlsjs (-0.409, p_adj 5.6e-131), festive (-0.497, p_adj 1.3e-141), robustmpc (-0.184, p_adj 2.1e-71), pensieve_v12 (-0.166, p_adj 4.8e-57), pensieve_ctrl13 (-0.152, p_adj 3.5e-40)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.009, p_adj 1.5e-68), hlsjs (-3.458, p_adj 3.1e-118), festive (-3.370, p_adj 4.7e-118), robustmpc (-2.408, p_adj 3.6e-89), pensieve_v12 (-0.295, p_adj 0.00043), pensieve_ctrl13 (-0.043, p_adj 0.023)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.046, p_adj 0.0029)


### all / tr05_xf
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.017
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.149
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.106
* A1 scenario norway_3g:train: -1.385 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.975 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 11.128 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.118 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.617 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.036, p_adj 0.00017)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.235, p_adj 3e-16), bba0 (-0.695, p_adj 2.2e-43)
* C (trade-off) switches worse vs dashjs_throughput (-3.579, p_adj 5.8e-86), hlsjs (-8.195, p_adj 1e-132), festive (-7.019, p_adj 1.8e-135), robustmpc (-3.271, p_adj 8.6e-68), pensieve_v12 (-1.914, p_adj 1.2e-27), pensieve_ctrl13 (-1.655, p_adj 1e-22)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.225, p_adj 1.7e-86), hlsjs (-0.460, p_adj 4.2e-131), festive (-0.548, p_adj 7.4e-142), robustmpc (-0.236, p_adj 3.3e-84), pensieve_v12 (-0.218, p_adj 8.6e-72), pensieve_ctrl13 (-0.203, p_adj 3.7e-52)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.481, p_adj 1.6e-82), hlsjs (-3.931, p_adj 2e-121), festive (-3.842, p_adj 2e-121), robustmpc (-2.881, p_adj 1.1e-99), pensieve_v12 (-0.767, p_adj 3.4e-12), pensieve_ctrl13 (-0.515, p_adj 6.7e-09)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.058, p_adj 0.00016)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.286, p_adj 0.012)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| cz2_xf | 3 | 2 | 1 | no |
| cz3_xf | 1 | 2 | 5 | no |
| noow_xf | 4 | 2 | 1 | no |
| oonly_xf | 1 | 1 | 8 | no |
| ow_xf | 4 | 2 | 0 | no |
| tr05_xf | 5 | 2 | 1 | no |

### irish4g / cz2_xf
* A1 mean easy vs bba0: tie (+0.544, p 0.056)
* A1 per-session easy vs bba0: won 19/26, median +0.388, p 0.073
* A1 scenario ireland_4g:bus_A: 2.644 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.054, p_adj 1.6e-09), dashjs_dynamic (-0.043, p_adj 8.3e-07)
* B longest_stall_s worse vs bola (-0.132, p_adj 0.016)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.358, p_adj 4.7e-28), bba0 (-0.879, p_adj 3.2e-32)
* C (trade-off) switches worse vs dashjs_throughput (-2.442, p_adj 8.7e-40), hlsjs (-7.680, p_adj 4.1e-92), festive (-6.553, p_adj 2.9e-92), robustmpc (-2.295, p_adj 6.4e-29), pensieve_v12 (-1.192, p_adj 1.1e-10), pensieve_ctrl13 (-1.586, p_adj 1.8e-18)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.173, p_adj 6.8e-40), hlsjs (-0.466, p_adj 6.6e-91), festive (-0.564, p_adj 9.9e-96), robustmpc (-0.188, p_adj 2.4e-46), pensieve_v12 (-0.191, p_adj 7.7e-45), pensieve_ctrl13 (-0.205, p_adj 2.4e-46)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.578, p_adj 1.1e-34), hlsjs (-3.163, p_adj 1.2e-80), festive (-3.092, p_adj 1.2e-80), robustmpc (-2.095, p_adj 3.5e-54), pensieve_v12 (-0.215, p_adj 0.0096), pensieve_ctrl13 (-0.300, p_adj 0.00093)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.103, p_adj 1.1e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.288, p_adj 0.0024)


### irish4g / cz3_xf
* A1 scenario ireland_4g:bus_A: 2.664 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.056, p_adj 2.9e-08), dashjs_dynamic (-0.045, p_adj 1.6e-05)
* B rebuffer_s worse vs robustmpc (-0.153, p_adj 0.039), bola (-0.073, p_adj 0.039)
* B any_stall worse vs robustmpc (-0.056, p_adj 0.0013), bola (-0.069, p_adj 0.00011)
* B longest_stall_s worse vs bola (-0.306, p_adj 7.9e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.301, p_adj 1.4e-18), bba0 (-0.823, p_adj 1.4e-28)
* C (trade-off) switches worse vs dashjs_throughput (-2.112, p_adj 1.1e-32), hlsjs (-7.349, p_adj 1.8e-91), festive (-6.222, p_adj 1.8e-91), robustmpc (-1.964, p_adj 2.3e-22), pensieve_v12 (-0.861, p_adj 9.5e-07), pensieve_ctrl13 (-1.256, p_adj 9.1e-13)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.155, p_adj 8.4e-34), hlsjs (-0.448, p_adj 1.1e-90), festive (-0.546, p_adj 1.1e-95), robustmpc (-0.170, p_adj 4.8e-41), pensieve_v12 (-0.174, p_adj 6.4e-40), pensieve_ctrl13 (-0.188, p_adj 4.8e-41)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.342, p_adj 1.2e-27), hlsjs (-2.927, p_adj 1.9e-79), festive (-2.856, p_adj 2.7e-79), robustmpc (-1.859, p_adj 2e-48)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.144, p_adj 4.1e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.461, p_adj 2.4e-05)


### irish4g / noow_xf
* A1 mean easy vs bba0: tie (+0.422, p 0.14)
* A1 per-session easy vs bba0: won 14/26, median +0.233, p 0.27
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.396
* A1 scenario ireland_4g:bus_A: 2.604 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.036, p_adj 1.4e-05), dashjs_dynamic (-0.025, p_adj 0.00039)
* B longest_stall_s worse vs bola (-0.198, p_adj 0.043)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.315, p_adj 3.8e-34), bba0 (-0.836, p_adj 1.8e-35)
* C (trade-off) switches worse vs dashjs_throughput (-3.427, p_adj 2e-65), hlsjs (-8.664, p_adj 7.6e-93), festive (-7.537, p_adj 3.6e-95), robustmpc (-3.280, p_adj 4.3e-48), pensieve_v12 (-2.176, p_adj 1.2e-26), pensieve_ctrl13 (-2.571, p_adj 1.9e-39)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.231, p_adj 1.4e-68), hlsjs (-0.524, p_adj 1.3e-91), festive (-0.622, p_adj 1e-96), robustmpc (-0.246, p_adj 1e-66), pensieve_v12 (-0.250, p_adj 5.6e-63), pensieve_ctrl13 (-0.264, p_adj 1.1e-63)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.192, p_adj 1e-51), hlsjs (-3.776, p_adj 1.6e-84), festive (-3.705, p_adj 1.6e-84), robustmpc (-2.708, p_adj 8.6e-68), pensieve_v12 (-0.829, p_adj 3.8e-12), pensieve_ctrl13 (-0.914, p_adj 2.2e-15)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.092, p_adj 1.8e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.353, p_adj 0.0048)


### irish4g / oonly_xf
* A1 scenario ireland_4g:train_A: -5.654 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.029, p_adj 0.035)
* B rebuffer_s worse vs robustmpc (-1.223, p_adj 1.3e-15), bola (-1.143, p_adj 2.8e-15)
* B stall_events worse vs robustmpc (-0.310, p_adj 4.8e-18), bola (-0.253, p_adj 5.4e-13)
* B any_stall worse vs robustmpc (-0.168, p_adj 5e-16), bola (-0.181, p_adj 6.2e-18)
* B longest_stall_s worse vs robustmpc (-0.292, p_adj 9.3e-05), bola (-1.043, p_adj 1.1e-17)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.306, p_adj 1.3e-05)
* C (trade-off) switches worse vs dashjs_throughput (-2.527, p_adj 3.3e-37), hlsjs (-7.764, p_adj 1.7e-90), festive (-6.637, p_adj 8.4e-93), robustmpc (-2.380, p_adj 9.6e-30), pensieve_v12 (-1.276, p_adj 5.8e-11), pensieve_ctrl13 (-1.671, p_adj 5.6e-19)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.219, p_adj 7.8e-49), hlsjs (-0.512, p_adj 9.1e-91), festive (-0.610, p_adj 3.5e-96), robustmpc (-0.234, p_adj 6.3e-56), pensieve_v12 (-0.238, p_adj 1.6e-52), pensieve_ctrl13 (-0.252, p_adj 1.3e-54)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.719, p_adj 1.3e-37), hlsjs (-3.303, p_adj 5.4e-82), festive (-3.232, p_adj 5.4e-82), robustmpc (-2.236, p_adj 1.6e-59), pensieve_v12 (-0.356, p_adj 0.00019), pensieve_ctrl13 (-0.441, p_adj 9.1e-06)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-1.046, p_adj 1.1e-12)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.203, p_adj 8.4e-09)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.125, p_adj 2.1e-09), hlsjs (-0.059, p_adj 0.0049), festive (-0.256, p_adj 3.2e-27), pensieve_v12 (-0.059, p_adj 0.0077)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.199, p_adj 2.5e-17)


### irish4g / ow_xf
* A1 mean easy vs bba0: tie (+0.411, p 0.15)
* A1 per-session easy vs bba0: won 14/26, median +0.171, p 0.33
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.396
* A1 scenario ireland_4g:bus_A: 2.607 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.062, p_adj 3e-11), dashjs_dynamic (-0.051, p_adj 9.1e-10)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.436, p_adj 4.8e-40), bba0 (-0.958, p_adj 6.8e-37)
* C (trade-off) switches worse vs dashjs_throughput (-2.861, p_adj 1.1e-47), hlsjs (-8.098, p_adj 2.7e-92), festive (-6.971, p_adj 2.2e-93), robustmpc (-2.714, p_adj 3.9e-37), pensieve_v12 (-1.610, p_adj 7.4e-16), pensieve_ctrl13 (-2.005, p_adj 8.6e-26)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.199, p_adj 1.9e-48), hlsjs (-0.493, p_adj 3.9e-91), festive (-0.590, p_adj 6e-96), robustmpc (-0.214, p_adj 1.2e-53), pensieve_v12 (-0.218, p_adj 9.9e-49), pensieve_ctrl13 (-0.232, p_adj 4.7e-50)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.932, p_adj 3.3e-44), hlsjs (-3.517, p_adj 3.1e-82), festive (-3.446, p_adj 3.1e-82), robustmpc (-2.449, p_adj 2.8e-62), pensieve_v12 (-0.569, p_adj 3.5e-07), pensieve_ctrl13 (-0.654, p_adj 3.2e-09)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.083, p_adj 1.6e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.206, p_adj 0.021)


### irish4g / tr05_xf
* A1 mean easy vs bba0: tie (+0.445, p 0.11)
* A1 per-session easy vs bba0: won 14/26, median +0.131, p 0.22
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.149
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.106
* A1 scenario ireland_4g:bus_A: 2.617 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.048, p_adj 6.7e-06), dashjs_dynamic (-0.037, p_adj 0.00045)
* B longest_stall_s worse vs bola (-0.217, p_adj 0.023)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.286, p_adj 1.6e-14), bba0 (-0.808, p_adj 9e-30)
* C (trade-off) switches worse vs dashjs_throughput (-3.647, p_adj 1.7e-58), hlsjs (-8.885, p_adj 1.8e-92), festive (-7.758, p_adj 4.5e-94), robustmpc (-3.500, p_adj 5.2e-49), pensieve_v12 (-2.397, p_adj 9.6e-28), pensieve_ctrl13 (-2.792, p_adj 2.8e-38)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.268, p_adj 1.4e-60), hlsjs (-0.561, p_adj 3e-91), festive (-0.659, p_adj 3.4e-96), robustmpc (-0.283, p_adj 6.2e-65), pensieve_v12 (-0.287, p_adj 1.6e-61), pensieve_ctrl13 (-0.301, p_adj 1.6e-61)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.561, p_adj 4e-57), hlsjs (-4.146, p_adj 5.8e-85), festive (-4.075, p_adj 5.8e-85), robustmpc (-3.078, p_adj 3.7e-71), pensieve_v12 (-1.198, p_adj 1.8e-18), pensieve_ctrl13 (-1.283, p_adj 5.9e-22)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.100, p_adj 2.9e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.373, p_adj 0.0014)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| cz2_xf | 5 | 0 | 0 | no |
| cz3_xf | 6 | 0 | 0 | no |
| noow_xf | 7 | 0 | 0 | no |
| oonly_xf | 5 | 0 | 1 | no |
| ow_xf | 9 | 0 | 0 | no |
| tr05_xf | 8 | 0 | 0 | no |

### v3pool / cz2_xf
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.017
* A1 scenario norway_3g:train: -1.381 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.975 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 11.118 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.268 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.110, p_adj 0.00018), bba0 (-0.446, p_adj 3.2e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.131, p_adj 4.1e-26), dashjs_dynamic (-0.550, p_adj 0.043), hlsjs (-6.478, p_adj 9e-40), festive (-5.204, p_adj 6.8e-41), robustmpc (-2.495, p_adj 1.1e-17), pensieve_v12 (-0.619, p_adj 0.038)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.113, p_adj 6.1e-30), hlsjs (-0.229, p_adj 5e-41), festive (-0.299, p_adj 5.3e-47), robustmpc (-0.116, p_adj 2.4e-19), pensieve_v12 (-0.053, p_adj 2e-10)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.042, p_adj 4.5e-24), hlsjs (-3.215, p_adj 2.6e-36), festive (-3.090, p_adj 3.7e-36), robustmpc (-2.201, p_adj 3.8e-27)


### v3pool / cz3_xf
* A1 mean easy vs pensieve_ctrl13: tie (+0.339, p 0.079)
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.017
* A1 scenario norway_3g:train: -1.381 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.975 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 11.118 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.390 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.074, p_adj 0.0044), bba0 (-0.410, p_adj 1.3e-14)
* C (trade-off) switches worse vs dashjs_throughput (-2.972, p_adj 1.1e-23), hlsjs (-6.318, p_adj 1.3e-39), festive (-5.045, p_adj 7.2e-41), robustmpc (-2.336, p_adj 3e-16)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.102, p_adj 1.3e-27), hlsjs (-0.219, p_adj 5e-41), festive (-0.289, p_adj 5.3e-47), robustmpc (-0.105, p_adj 1.7e-18), pensieve_v12 (-0.043, p_adj 9.8e-10)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.893, p_adj 3.6e-21), hlsjs (-3.066, p_adj 8e-36), festive (-2.941, p_adj 8e-36), robustmpc (-2.052, p_adj 1.2e-25)


### v3pool / noow_xf
* A1 mean easy vs hlsjs: tie (+1.380, p 0.05)
* A1 mean easy vs pensieve_ctrl13: tie (+0.227, p 0.26)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.052
* A1 scenario norway_3g:metro per-session vs bola: won 7/14, median -0.009
* A1 scenario norway_3g:train: -1.391 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.978 vs best competitor -5.879
* A1 scenario belgium_4g:train: 7.193 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.118, p_adj 0.00016), bba0 (-0.454, p_adj 1.1e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.550, p_adj 2.9e-31), dashjs_dynamic (-0.969, p_adj 0.002), hlsjs (-6.896, p_adj 1.1e-40), festive (-5.623, p_adj 7.5e-42), robustmpc (-2.913, p_adj 2.7e-21), pensieve_v12 (-1.038, p_adj 0.00041)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.129, p_adj 1.6e-35), hlsjs (-0.246, p_adj 4.7e-42), festive (-0.316, p_adj 1.5e-47), robustmpc (-0.133, p_adj 1.8e-22), pensieve_v12 (-0.070, p_adj 3.6e-13)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.329, p_adj 3.1e-28), hlsjs (-3.502, p_adj 2.9e-38), festive (-3.377, p_adj 4.1e-38), robustmpc (-2.488, p_adj 1e-29)


### v3pool / oonly_xf
* A1 scenario norway_3g:metro per-session vs bola: won 7/14, median -0.011
* A1 scenario norway_3g:train: -1.364 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.974 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 10.887 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.394 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.055, p_adj 0.042)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.223, p_adj 4.3e-07)
* C (trade-off) switches worse vs dashjs_throughput (-2.910, p_adj 4.4e-23), hlsjs (-6.256, p_adj 2.4e-39), festive (-4.983, p_adj 5.8e-41), robustmpc (-2.273, p_adj 5.6e-16)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.105, p_adj 3.7e-29), hlsjs (-0.222, p_adj 2.4e-41), festive (-0.292, p_adj 3.5e-47), robustmpc (-0.108, p_adj 9.7e-20), pensieve_v12 (-0.046, p_adj 2.9e-09)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.855, p_adj 3.6e-21), hlsjs (-3.028, p_adj 1.8e-36), festive (-2.903, p_adj 3.6e-36), robustmpc (-2.014, p_adj 9.6e-27)


### v3pool / ow_xf
* A1 mean easy vs hlsjs: tie (+1.380, p 0.05)
* A1 mean easy vs pensieve_ctrl13: tie (+0.227, p 0.26)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.052
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.017
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median +0.000
* A1 scenario norway_3g:train: -1.388 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.975 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 11.138 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.193 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.150, p_adj 3.1e-06), bba0 (-0.486, p_adj 3.4e-17)
* C (trade-off) switches worse vs dashjs_throughput (-3.287, p_adj 4.1e-28), dashjs_dynamic (-0.706, p_adj 0.016), hlsjs (-6.633, p_adj 2.6e-40), festive (-5.360, p_adj 3.1e-41), robustmpc (-2.651, p_adj 2.6e-19), pensieve_v12 (-0.775, p_adj 0.009)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.120, p_adj 2.6e-32), hlsjs (-0.237, p_adj 5.7e-42), festive (-0.307, p_adj 2.5e-47), robustmpc (-0.123, p_adj 7.1e-21), pensieve_v12 (-0.061, p_adj 1.9e-11)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.166, p_adj 6e-26), hlsjs (-3.339, p_adj 1.9e-37), festive (-3.215, p_adj 2.9e-37), robustmpc (-2.325, p_adj 1.9e-28)


### v3pool / tr05_xf
* A1 mean easy vs hlsjs: tie (+1.380, p 0.05)
* A1 mean easy vs pensieve_ctrl13: tie (+0.227, p 0.26)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.052
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.017
* A1 scenario norway_3g:train: -1.385 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.975 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 11.128 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.118 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.129, p_adj 0.00045), bba0 (-0.465, p_adj 3e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.439, p_adj 8.6e-29), dashjs_dynamic (-0.858, p_adj 0.0065), hlsjs (-6.785, p_adj 1.4e-40), festive (-5.512, p_adj 5.1e-42), robustmpc (-2.803, p_adj 2.2e-20), pensieve_v12 (-0.927, p_adj 0.0026)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.136, p_adj 7.1e-33), hlsjs (-0.253, p_adj 5.4e-42), festive (-0.323, p_adj 2.5e-47), robustmpc (-0.140, p_adj 3.3e-22), pensieve_v12 (-0.077, p_adj 5.2e-13)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.318, p_adj 5.7e-27), hlsjs (-3.491, p_adj 8.8e-38), festive (-3.367, p_adj 1.1e-37), robustmpc (-2.478, p_adj 9.1e-30)


## Overall: PASS on all three parts

* cz2_xf: no (none)
* cz3_xf: no (none)
* noow_xf: no (none)
* oonly_xf: no (none)
* ow_xf: no (none)
* tr05_xf: no (none)
