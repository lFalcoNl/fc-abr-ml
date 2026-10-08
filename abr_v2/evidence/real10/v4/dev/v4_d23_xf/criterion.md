# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d23_xf/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| cz15g2_xf | 6 | 2 | 0 | no |
| cz2g1_xf | 6 | 2 | 0 | no |
| cz2g2_xf | 6 | 2 | 0 | no |
| cz2g2_noow_xf | 6 | 1 | 0 | no |
| owg2_xf | 7 | 2 | 0 | no |

### all / cz15g2_xf
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.013
* A1 scenario norway_3g:tram per-session vs bola: won 47/107, median -0.020
* A1 scenario norway_3g:train: -1.346 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.039 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.166 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.644 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.041, p_adj 2.9e-08), dashjs_dynamic (-0.027, p_adj 0.00017)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.309, p_adj 3.4e-39), bba0 (-0.770, p_adj 2.2e-47)
* C (trade-off) switches worse vs dashjs_throughput (-2.999, p_adj 2.1e-73), hlsjs (-7.614, p_adj 3.1e-132), festive (-6.439, p_adj 4.5e-134), robustmpc (-2.691, p_adj 2e-54), pensieve_v12 (-1.333, p_adj 8.1e-17), pensieve_ctrl13 (-1.075, p_adj 2e-13)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.165, p_adj 8e-67), hlsjs (-0.400, p_adj 8.6e-131), festive (-0.488, p_adj 4.1e-141), robustmpc (-0.176, p_adj 8.3e-69), pensieve_v12 (-0.157, p_adj 1.6e-55), pensieve_ctrl13 (-0.143, p_adj 3.8e-39)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.942, p_adj 9.9e-65), hlsjs (-3.391, p_adj 9.5e-118), festive (-3.303, p_adj 1.5e-117), robustmpc (-2.341, p_adj 2.6e-86), pensieve_v12 (-0.228, p_adj 0.0033)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.048, p_adj 0.0019)


### all / cz2g1_xf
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


### all / cz2g2_xf
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.013
* A1 scenario norway_3g:tram per-session vs bola: won 47/107, median -0.020
* A1 scenario norway_3g:train: -1.344 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.049 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.213 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.652 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.040, p_adj 1.8e-07), dashjs_dynamic (-0.026, p_adj 0.0012)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.287, p_adj 8.5e-33), bba0 (-0.747, p_adj 4.8e-45)
* C (trade-off) switches worse vs dashjs_throughput (-2.868, p_adj 1.7e-68), hlsjs (-7.484, p_adj 2e-131), festive (-6.308, p_adj 3e-133), robustmpc (-2.560, p_adj 8.4e-50), pensieve_v12 (-1.203, p_adj 2.9e-14), pensieve_ctrl13 (-0.944, p_adj 3.4e-11)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.156, p_adj 4.7e-62), hlsjs (-0.391, p_adj 3.4e-130), festive (-0.480, p_adj 9.3e-141), robustmpc (-0.167, p_adj 1.5e-63), pensieve_v12 (-0.149, p_adj 3.2e-53), pensieve_ctrl13 (-0.134, p_adj 5.4e-37)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.842, p_adj 1.1e-59), hlsjs (-3.291, p_adj 5.6e-116), festive (-3.203, p_adj 1e-115), robustmpc (-2.241, p_adj 7.6e-82)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.059, p_adj 0.00017)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.247, p_adj 0.038)


### all / cz2g2_noow_xf
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.015
* A1 scenario norway_3g:tram per-session vs bola: won 49/107, median -0.016
* A1 scenario norway_3g:train: -1.398 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.213 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.649 vs best competitor 2.701
* A1 scenario ireland_4g:train_B: 0.464 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.021, p_adj 0.0019)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.193, p_adj 3.8e-25), bba0 (-0.653, p_adj 2.9e-43)
* C (trade-off) switches worse vs dashjs_throughput (-3.275, p_adj 9.3e-88), hlsjs (-7.891, p_adj 1.7e-132), festive (-6.716, p_adj 2.1e-136), robustmpc (-2.967, p_adj 2.9e-61), pensieve_v12 (-1.610, p_adj 2.3e-24), pensieve_ctrl13 (-1.352, p_adj 1.6e-20)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.178, p_adj 2.4e-84), hlsjs (-0.413, p_adj 1e-130), festive (-0.502, p_adj 1.8e-142), robustmpc (-0.189, p_adj 1.9e-79), pensieve_v12 (-0.171, p_adj 1.2e-67), pensieve_ctrl13 (-0.156, p_adj 6.9e-51)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.026, p_adj 9.3e-69), hlsjs (-3.476, p_adj 1e-118), festive (-3.387, p_adj 1.8e-118), robustmpc (-2.425, p_adj 1.9e-88), pensieve_v12 (-0.312, p_adj 0.00021), pensieve_ctrl13 (-0.060, p_adj 0.019)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.069, p_adj 1.1e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.159, p_adj 0.021), festive (-0.328, p_adj 0.014)


### all / owg2_xf
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.013
* A1 scenario norway_3g:tram per-session vs bola: won 46/107, median -0.022
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.289
* A1 scenario norway_3g:train: -1.350 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.029 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.247 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.623 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.048, p_adj 1.3e-09), dashjs_dynamic (-0.033, p_adj 5.6e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.345, p_adj 2.7e-45), bba0 (-0.805, p_adj 3.7e-50)
* C (trade-off) switches worse vs dashjs_throughput (-3.185, p_adj 1.6e-78), hlsjs (-7.801, p_adj 1.3e-132), festive (-6.626, p_adj 9.3e-135), robustmpc (-2.877, p_adj 9.6e-60), pensieve_v12 (-1.520, p_adj 1.9e-20), pensieve_ctrl13 (-1.262, p_adj 1.3e-16)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.176, p_adj 2e-74), hlsjs (-0.411, p_adj 5.3e-131), festive (-0.500, p_adj 2.6e-141), robustmpc (-0.187, p_adj 7.6e-73), pensieve_v12 (-0.169, p_adj 5.3e-58), pensieve_ctrl13 (-0.155, p_adj 4.3e-41)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.100, p_adj 9.3e-71), hlsjs (-3.549, p_adj 9.3e-119), festive (-3.461, p_adj 9.3e-119), robustmpc (-2.499, p_adj 2.2e-91), pensieve_v12 (-0.386, p_adj 1.3e-05), pensieve_ctrl13 (-0.134, p_adj 0.0037)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.042, p_adj 0.0062)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| cz15g2_xf | 3 | 2 | 0 | no |
| cz2g1_xf | 3 | 2 | 1 | no |
| cz2g2_xf | 3 | 2 | 1 | no |
| cz2g2_noow_xf | 3 | 2 | 2 | no |
| owg2_xf | 4 | 2 | 0 | no |

### irish4g / cz15g2_xf
* A1 mean easy vs bba0: tie (+0.460, p 0.094)
* A1 per-session easy vs bba0: won 18/26, median +0.245, p 0.11
* A1 scenario ireland_4g:bus_A: 2.644 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.059, p_adj 7.9e-11), dashjs_dynamic (-0.048, p_adj 2.6e-08)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.398, p_adj 1.6e-34), bba0 (-0.919, p_adj 2.9e-34)
* C (trade-off) switches worse vs dashjs_throughput (-2.783, p_adj 8.7e-46), hlsjs (-8.020, p_adj 2.7e-92), festive (-6.893, p_adj 6.9e-93), robustmpc (-2.636, p_adj 1.6e-35), pensieve_v12 (-1.532, p_adj 1.2e-14), pensieve_ctrl13 (-1.927, p_adj 1.7e-25)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.185, p_adj 2.7e-43), hlsjs (-0.478, p_adj 4.2e-91), festive (-0.575, p_adj 7.6e-96), robustmpc (-0.199, p_adj 5.1e-51), pensieve_v12 (-0.203, p_adj 3.4e-47), pensieve_ctrl13 (-0.217, p_adj 5.2e-49)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.815, p_adj 5.3e-40), hlsjs (-3.400, p_adj 8.7e-82), festive (-3.329, p_adj 9.3e-82), robustmpc (-2.332, p_adj 1.8e-59), pensieve_v12 (-0.453, p_adj 4.8e-05), pensieve_ctrl13 (-0.537, p_adj 3.3e-07)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.092, p_adj 1.8e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.265, p_adj 0.015)


### irish4g / cz2g1_xf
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


### irish4g / cz2g2_xf
* A1 mean easy vs bba0: tie (+0.530, p 0.051)
* A1 per-session easy vs bba0: won 19/26, median +0.388, p 0.062
* A1 scenario ireland_4g:bus_A: 2.652 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.057, p_adj 9.6e-10), dashjs_dynamic (-0.046, p_adj 6.8e-07)
* B longest_stall_s worse vs bola (-0.150, p_adj 0.04)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.369, p_adj 3.1e-29), bba0 (-0.890, p_adj 2.2e-32)
* C (trade-off) switches worse vs dashjs_throughput (-2.637, p_adj 2.4e-42), hlsjs (-7.875, p_adj 6.4e-92), festive (-6.747, p_adj 2.9e-92), robustmpc (-2.490, p_adj 5.9e-32), pensieve_v12 (-1.386, p_adj 1.3e-12), pensieve_ctrl13 (-1.781, p_adj 1.4e-22)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.176, p_adj 8.3e-40), hlsjs (-0.469, p_adj 7.2e-91), festive (-0.566, p_adj 1.2e-95), robustmpc (-0.190, p_adj 3.2e-47), pensieve_v12 (-0.194, p_adj 4.6e-45), pensieve_ctrl13 (-0.208, p_adj 1.5e-47)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.708, p_adj 1.9e-36), hlsjs (-3.293, p_adj 1.6e-80), festive (-3.222, p_adj 2e-80), robustmpc (-2.225, p_adj 1.5e-55), pensieve_v12 (-0.346, p_adj 0.0018), pensieve_ctrl13 (-0.431, p_adj 2e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.105, p_adj 9.4e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.305, p_adj 0.0042)


### irish4g / cz2g2_noow_xf
* A1 per-session easy vs bba0: won 19/26, median +0.469, p 0.062
* A1 scenario ireland_4g:bus_A: 2.649 vs best competitor 2.701
* A1 scenario ireland_4g:train_B: 0.464 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.031, p_adj 8.3e-05), dashjs_dynamic (-0.020, p_adj 0.011)
* B any_stall worse vs bola (-0.041, p_adj 0.023)
* B longest_stall_s worse vs bola (-0.265, p_adj 0.0079)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.243, p_adj 9.2e-23), bba0 (-0.764, p_adj 8e-31)
* C (trade-off) switches worse vs dashjs_throughput (-3.129, p_adj 1e-58), hlsjs (-8.366, p_adj 2.2e-92), festive (-7.239, p_adj 1.9e-94), robustmpc (-2.981, p_adj 3e-41), pensieve_v12 (-1.878, p_adj 1.7e-21), pensieve_ctrl13 (-2.273, p_adj 1.6e-34)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.205, p_adj 1e-57), hlsjs (-0.499, p_adj 2.5e-91), festive (-0.596, p_adj 2.2e-96), robustmpc (-0.220, p_adj 3.9e-60), pensieve_v12 (-0.224, p_adj 2.1e-58), pensieve_ctrl13 (-0.238, p_adj 1.5e-60)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.942, p_adj 3.9e-44), hlsjs (-3.527, p_adj 6e-83), festive (-3.456, p_adj 6.2e-83), robustmpc (-2.459, p_adj 5.7e-61), pensieve_v12 (-0.580, p_adj 8.9e-07), pensieve_ctrl13 (-0.664, p_adj 1.1e-09)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.115, p_adj 4.3e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.421, p_adj 0.0016)


### irish4g / owg2_xf
* A1 mean easy vs bba0: tie (+0.424, p 0.13)
* A1 per-session easy vs bba0: won 15/26, median +0.171, p 0.21
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.289
* A1 scenario ireland_4g:bus_A: 2.623 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.066, p_adj 5.8e-12), dashjs_dynamic (-0.054, p_adj 4e-10)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.437, p_adj 3.6e-40), bba0 (-0.958, p_adj 1e-36)
* C (trade-off) switches worse vs dashjs_throughput (-3.032, p_adj 3.5e-50), hlsjs (-8.269, p_adj 2.4e-92), festive (-7.142, p_adj 2.3e-93), robustmpc (-2.885, p_adj 4.8e-40), pensieve_v12 (-1.781, p_adj 6.1e-18), pensieve_ctrl13 (-2.176, p_adj 3.8e-29)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.202, p_adj 2.8e-49), hlsjs (-0.495, p_adj 3.8e-91), festive (-0.593, p_adj 6.9e-96), robustmpc (-0.217, p_adj 2.5e-54), pensieve_v12 (-0.221, p_adj 2.5e-49), pensieve_ctrl13 (-0.235, p_adj 2e-50)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.029, p_adj 2e-45), hlsjs (-3.614, p_adj 2.2e-82), festive (-3.542, p_adj 2.2e-82), robustmpc (-2.546, p_adj 6.4e-64), pensieve_v12 (-0.666, p_adj 2.9e-08), pensieve_ctrl13 (-0.751, p_adj 4.4e-11)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.083, p_adj 1.4e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.220, p_adj 0.04)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| cz15g2_xf | 7 | 0 | 0 | no |
| cz2g1_xf | 5 | 0 | 0 | no |
| cz2g2_xf | 6 | 0 | 0 | no |
| cz2g2_noow_xf | 5 | 0 | 0 | no |
| owg2_xf | 7 | 0 | 0 | no |

### v3pool / cz15g2_xf
* A1 mean easy vs pensieve_ctrl13: tie (+0.301, p 0.061)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.054
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.013
* A1 scenario norway_3g:tram per-session vs bola: won 47/107, median -0.020
* A1 scenario norway_3g:train: -1.346 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.039 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.166 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.130, p_adj 2.2e-07), bba0 (-0.466, p_adj 2.5e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.439, p_adj 3.9e-29), dashjs_dynamic (-0.858, p_adj 0.0061), hlsjs (-6.785, p_adj 1.7e-40), festive (-5.512, p_adj 5.7e-42), robustmpc (-2.803, p_adj 2.4e-20), pensieve_v12 (-0.927, p_adj 0.00069)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.124, p_adj 1.2e-30), hlsjs (-0.240, p_adj 8.2e-42), festive (-0.310, p_adj 6.7e-47), robustmpc (-0.127, p_adj 3.7e-21), pensieve_v12 (-0.064, p_adj 1.3e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.201, p_adj 2.4e-26), hlsjs (-3.374, p_adj 2.7e-37), festive (-3.249, p_adj 2.8e-37), robustmpc (-2.360, p_adj 2.4e-28)


### v3pool / cz2g1_xf
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.017
* A1 scenario norway_3g:train: -1.381 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.975 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 11.118 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.268 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.110, p_adj 0.00018), bba0 (-0.446, p_adj 3.2e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.131, p_adj 4.1e-26), dashjs_dynamic (-0.550, p_adj 0.043), hlsjs (-6.478, p_adj 9e-40), festive (-5.204, p_adj 6.8e-41), robustmpc (-2.495, p_adj 1.1e-17), pensieve_v12 (-0.619, p_adj 0.038)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.113, p_adj 6.1e-30), hlsjs (-0.229, p_adj 5e-41), festive (-0.299, p_adj 5.3e-47), robustmpc (-0.116, p_adj 2.4e-19), pensieve_v12 (-0.053, p_adj 2e-10)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.042, p_adj 4.5e-24), hlsjs (-3.215, p_adj 2.6e-36), festive (-3.090, p_adj 3.7e-36), robustmpc (-2.201, p_adj 3.8e-27)


### v3pool / cz2g2_xf
* A1 mean easy vs pensieve_ctrl13: tie (+0.357, p 0.057)
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.013
* A1 scenario norway_3g:tram per-session vs bola: won 47/107, median -0.020
* A1 scenario norway_3g:train: -1.344 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.049 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.213 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.119, p_adj 2.2e-06), bba0 (-0.455, p_adj 3e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.339, p_adj 1.1e-27), dashjs_dynamic (-0.758, p_adj 0.014), hlsjs (-6.685, p_adj 4.2e-40), festive (-5.412, p_adj 1e-41), robustmpc (-2.702, p_adj 2.6e-19), pensieve_v12 (-0.827, p_adj 0.0026)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.116, p_adj 8.7e-30), hlsjs (-0.233, p_adj 4.8e-41), festive (-0.303, p_adj 9.7e-47), robustmpc (-0.119, p_adj 2.6e-20), pensieve_v12 (-0.056, p_adj 5.3e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.114, p_adj 6.8e-25), hlsjs (-3.287, p_adj 8.2e-37), festive (-3.163, p_adj 8.6e-37), robustmpc (-2.273, p_adj 1.3e-27)


### v3pool / cz2g2_noow_xf
* A1 mean easy vs pensieve_ctrl13: tie (+0.357, p 0.057)
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.015
* A1 scenario norway_3g:tram per-session vs bola: won 49/107, median -0.016
* A1 scenario norway_3g:train: -1.398 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.213 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.091, p_adj 0.00012), bba0 (-0.427, p_adj 1e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.574, p_adj 7.8e-31), dashjs_dynamic (-0.993, p_adj 0.0022), hlsjs (-6.920, p_adj 1.1e-40), festive (-5.647, p_adj 1.3e-42), robustmpc (-2.938, p_adj 1.9e-21), pensieve_v12 (-1.062, p_adj 6.1e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.122, p_adj 1.2e-32), hlsjs (-0.239, p_adj 3.7e-41), festive (-0.309, p_adj 4.1e-47), robustmpc (-0.126, p_adj 8.3e-22), pensieve_v12 (-0.063, p_adj 5.4e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.197, p_adj 3.5e-26), hlsjs (-3.370, p_adj 4.4e-37), festive (-3.246, p_adj 4.6e-37), robustmpc (-2.356, p_adj 7.5e-29)


### v3pool / owg2_xf
* A1 mean easy vs pensieve_ctrl13: tie (+0.290, p 0.069)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.052
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.013
* A1 scenario norway_3g:tram per-session vs bola: won 46/107, median -0.022
* A1 scenario norway_3g:train: -1.350 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.029 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.247 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.157, p_adj 5.4e-08), bba0 (-0.493, p_adj 1.3e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.498, p_adj 9.1e-30), dashjs_dynamic (-0.917, p_adj 0.0043), hlsjs (-6.844, p_adj 8.2e-41), festive (-5.571, p_adj 3.5e-42), robustmpc (-2.862, p_adj 3.6e-21), pensieve_v12 (-0.986, p_adj 0.00024)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.123, p_adj 4e-32), hlsjs (-0.240, p_adj 5.5e-42), festive (-0.310, p_adj 4.6e-47), robustmpc (-0.127, p_adj 8.8e-22), pensieve_v12 (-0.064, p_adj 7.2e-13)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.246, p_adj 4.3e-27), hlsjs (-3.419, p_adj 8.9e-38), festive (-3.294, p_adj 9.8e-38), robustmpc (-2.405, p_adj 5.5e-29)


## Overall: PASS on all three parts

* cz15g2_xf: no (none)
* cz2g1_xf: no (none)
* cz2g2_xf: no (none)
* cz2g2_noow_xf: no (none)
* owg2_xf: no (none)
