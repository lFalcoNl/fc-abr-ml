# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d21_xf_xf/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| ow05_ff12 | 2 | 1 | 0 | no |
| E_xf | 5 | 0 | 5 | no |
| ow_xf | 9 | 2 | 0 | no |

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


### all / ow05_ff12
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.033, p_adj 0.00014)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.213, p_adj 1.2e-14), bba0 (-0.673, p_adj 2e-42)
* C (trade-off) switches worse vs dashjs_throughput (-3.280, p_adj 2.7e-83), hlsjs (-7.895, p_adj 2.4e-131), festive (-6.720, p_adj 1e-135), robustmpc (-2.972, p_adj 1.2e-64), pensieve_v12 (-1.614, p_adj 9.5e-25), pensieve_ctrl13 (-1.356, p_adj 1e-18)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.182, p_adj 1.6e-75), hlsjs (-0.417, p_adj 4.6e-130), festive (-0.505, p_adj 8.5e-143), robustmpc (-0.193, p_adj 1.1e-76), pensieve_v12 (-0.175, p_adj 7.3e-64), pensieve_ctrl13 (-0.160, p_adj 4e-47)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.165, p_adj 1.3e-72), hlsjs (-3.614, p_adj 7.6e-120), festive (-3.526, p_adj 7.6e-120), robustmpc (-2.564, p_adj 6.8e-92), pensieve_v12 (-0.451, p_adj 6.4e-07), pensieve_ctrl13 (-0.199, p_adj 0.0017)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.039, p_adj 0.0055), festive (-0.093, p_adj 5.4e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.312, p_adj 0.00018), festive (-0.480, p_adj 0.00025)


### all / E_xf
* A1 scenario norway_3g:metro per-session vs bola: won 7/14, median -0.005
* A1 scenario norway_3g:train: -1.463 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.973 vs best competitor -5.879
* A1 scenario belgium_4g:train: 8.394 vs best competitor 8.808
* A1 scenario ireland_4g:train_A: -5.730 vs best competitor -5.340
* B rebuffer_s worse vs robustmpc (-1.426, p_adj 2.6e-19)
* B stall_events worse vs robustmpc (-0.251, p_adj 9.3e-18)
* B any_stall worse vs robustmpc (-0.127, p_adj 1.8e-14), pensieve_v12 (-0.074, p_adj 1.1e-05)
* B longest_stall_s worse vs robustmpc (-0.346, p_adj 1.4e-09)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.129, p_adj 1.4e-06)
* C (trade-off) switches worse vs dashjs_throughput (-3.181, p_adj 6.5e-80), hlsjs (-7.796, p_adj 1.1e-130), festive (-6.621, p_adj 5.3e-137), robustmpc (-2.873, p_adj 1.4e-57), pensieve_v12 (-1.515, p_adj 3.3e-21), pensieve_ctrl13 (-1.257, p_adj 5.5e-18)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.212, p_adj 4.3e-94), hlsjs (-0.447, p_adj 6.1e-131), festive (-0.536, p_adj 1.2e-143), robustmpc (-0.223, p_adj 4.2e-88), pensieve_v12 (-0.205, p_adj 5.1e-77), pensieve_ctrl13 (-0.191, p_adj 5.7e-61)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.006, p_adj 1.4e-67), hlsjs (-3.455, p_adj 1e-119), festive (-3.366, p_adj 2.7e-119), robustmpc (-2.405, p_adj 2e-91), pensieve_v12 (-0.291, p_adj 0.00016), pensieve_ctrl13 (-0.040, p_adj 0.014)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-1.259, p_adj 1.4e-17), festive (-1.155, p_adj 6.1e-12)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.185, p_adj 1.2e-10), festive (-0.111, p_adj 1.2e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.135, p_adj 1.5e-17), dashjs_dynamic (-0.096, p_adj 8.9e-10), festive (-0.190, p_adj 2.7e-26)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.971, p_adj 1.3e-19), festive (-1.140, p_adj 2.4e-17)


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


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| ow05_ff12 | 1 | 2 | 5 | no |
| E_xf | 1 | 1 | 8 | no |
| ow_xf | 4 | 2 | 0 | no |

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


### irish4g / ow05_ff12
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.052
* A2 p1203_o46 worse vs dashjs_throughput (-0.055, p_adj 4.5e-07), dashjs_dynamic (-0.044, p_adj 4.5e-05)
* B rebuffer_s worse vs robustmpc (-0.301, p_adj 0.0094), bola (-0.221, p_adj 0.0094)
* B any_stall worse vs robustmpc (-0.066, p_adj 0.00035), bola (-0.080, p_adj 9e-06)
* B longest_stall_s worse vs bola (-0.463, p_adj 1.7e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.282, p_adj 8.9e-16), bba0 (-0.804, p_adj 2.9e-30)
* C (trade-off) switches worse vs dashjs_throughput (-3.183, p_adj 1.7e-55), hlsjs (-8.420, p_adj 1.4e-90), festive (-7.293, p_adj 5.1e-94), robustmpc (-3.036, p_adj 4e-45), pensieve_v12 (-1.932, p_adj 4.4e-23), pensieve_ctrl13 (-2.327, p_adj 6.8e-34)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.213, p_adj 1.1e-50), hlsjs (-0.506, p_adj 1.1e-90), festive (-0.604, p_adj 8.1e-97), robustmpc (-0.228, p_adj 3.1e-58), pensieve_v12 (-0.232, p_adj 7.6e-54), pensieve_ctrl13 (-0.246, p_adj 7.2e-56)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.068, p_adj 7.7e-47), hlsjs (-3.653, p_adj 5e-83), festive (-3.581, p_adj 5e-83), robustmpc (-2.585, p_adj 6.4e-64), pensieve_v12 (-0.705, p_adj 7.6e-10), pensieve_ctrl13 (-0.790, p_adj 4.6e-11)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.124, p_adj 0.025)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.154, p_adj 6.3e-14)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.619, p_adj 2.8e-06)


### irish4g / E_xf
* A1 scenario ireland_4g:train_A: -5.730 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.264, p_adj 2.2e-11)
* B rebuffer_s worse vs robustmpc (-1.940, p_adj 1.2e-22), bola (-1.860, p_adj 1.7e-22)
* B stall_events worse vs robustmpc (-0.353, p_adj 1.2e-21), bola (-0.295, p_adj 9e-17)
* B any_stall worse vs robustmpc (-0.181, p_adj 1.9e-18), bola (-0.195, p_adj 8.9e-21)
* B longest_stall_s worse vs robustmpc (-0.661, p_adj 0.00086), bola (-1.411, p_adj 5.1e-21)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.112, p_adj 0.0026)
* C (trade-off) switches worse vs dashjs_throughput (-3.090, p_adj 1.6e-53), hlsjs (-8.327, p_adj 7.9e-91), festive (-7.200, p_adj 1.3e-94), robustmpc (-2.942, p_adj 7.1e-40), pensieve_v12 (-1.839, p_adj 8.9e-21), pensieve_ctrl13 (-2.234, p_adj 5.1e-32)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.259, p_adj 9e-68), hlsjs (-0.552, p_adj 2.7e-91), festive (-0.650, p_adj 5.1e-97), robustmpc (-0.274, p_adj 3.1e-68), pensieve_v12 (-0.278, p_adj 3.1e-68), pensieve_ctrl13 (-0.292, p_adj 1e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.953, p_adj 1e-44), hlsjs (-3.537, p_adj 1.3e-83), festive (-3.466, p_adj 1.3e-83), robustmpc (-2.469, p_adj 5.7e-64), pensieve_v12 (-0.590, p_adj 2.8e-08), pensieve_ctrl13 (-0.675, p_adj 1.8e-10)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-1.762, p_adj 4.7e-17)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.246, p_adj 6.2e-11)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.139, p_adj 9.8e-12), hlsjs (-0.073, p_adj 0.00062), festive (-0.269, p_adj 4.3e-30), pensieve_v12 (-0.073, p_adj 0.00091)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.567, p_adj 5.2e-20)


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


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| ow05_ff12 | 3 | 0 | 0 | no |
| E_xf | 4 | 0 | 2 | no |
| ow_xf | 9 | 0 | 0 | no |

### v3pool / E
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.762 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.083, p_adj 0.0011), pensieve_ctrl13 (-0.052, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.130, p_adj 7.2e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.713, p_adj 2.7e-30), dashjs_dynamic (-1.131, p_adj 0.0022), hlsjs (-7.059, p_adj 2.3e-40), festive (-5.785, p_adj 6.8e-43), robustmpc (-3.076, p_adj 1.6e-21), pensieve_v12 (-1.201, p_adj 4.6e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 3.5e-34), hlsjs (-0.248, p_adj 2e-41), festive (-0.318, p_adj 8e-48), robustmpc (-0.135, p_adj 1.4e-24), pensieve_v12 (-0.072, p_adj 9.3e-17)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.405, p_adj 1.4e-27), hlsjs (-3.578, p_adj 1.5e-38), festive (-3.453, p_adj 1.8e-38), robustmpc (-2.564, p_adj 1.6e-30)


### v3pool / ow05_ff12
* A1 mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.407, p_adj 2.6e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.478, p_adj 3.9e-29), dashjs_dynamic (-0.896, p_adj 0.0066), hlsjs (-6.824, p_adj 1.2e-40), festive (-5.550, p_adj 3.8e-42), robustmpc (-2.841, p_adj 5.7e-21), pensieve_v12 (-0.965, p_adj 0.00043)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.118, p_adj 3.9e-33), hlsjs (-0.235, p_adj 3.3e-41), festive (-0.305, p_adj 2.2e-47), robustmpc (-0.121, p_adj 3.9e-22), pensieve_v12 (-0.058, p_adj 4.1e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.363, p_adj 2.6e-27), hlsjs (-3.536, p_adj 3.3e-38), festive (-3.412, p_adj 4.4e-38), robustmpc (-2.522, p_adj 1.8e-29)


### v3pool / E_xf
* A1 scenario norway_3g:metro per-session vs bola: won 7/14, median -0.005
* A1 scenario norway_3g:train: -1.463 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.973 vs best competitor -5.879
* A1 scenario belgium_4g:train: 8.394 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.076, p_adj 0.0046), pensieve_ctrl13 (-0.045, p_adj 0.047)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.163, p_adj 1.4e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.367, p_adj 8.9e-28), dashjs_dynamic (-0.785, p_adj 0.014), hlsjs (-6.713, p_adj 2.2e-40), festive (-5.439, p_adj 7.7e-43), robustmpc (-2.730, p_adj 4.1e-19), pensieve_v12 (-0.855, p_adj 0.0031)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.116, p_adj 7e-33), hlsjs (-0.233, p_adj 1.7e-41), festive (-0.303, p_adj 8.6e-48), robustmpc (-0.120, p_adj 3.7e-22), pensieve_v12 (-0.057, p_adj 6.3e-13)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.114, p_adj 2.1e-24), hlsjs (-3.287, p_adj 1.6e-37), festive (-3.163, p_adj 3.3e-37), robustmpc (-2.273, p_adj 4.8e-29)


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


## Overall: PASS on all three parts

* E: no (none)
* ow05_ff12: no (none)
* E_xf: no (none)
* ow_xf: no (none)
