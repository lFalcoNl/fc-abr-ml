# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d19/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| ow05_ff12 | 2 | 1 | 0 | no |
| orb3 | 6 | 3 | 0 | no |
| orb25 | 6 | 3 | 0 | no |
| orb35 | 9 | 2 | 0 | no |
| ozs0 | 3 | 1 | 0 | no |
| ozs1 | 2 | 1 | 0 | no |
| orb3_ozs0 | 7 | 3 | 0 | no |
| orb3_ff11 | 7 | 2 | 0 | no |
| orb3_ow1 | 7 | 3 | 0 | no |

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


### all / orb3
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.386 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.094, p_adj 4.8e-18), bola (-0.018, p_adj 0.046), dashjs_dynamic (-0.079, p_adj 2.2e-12)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.397, p_adj 4.1e-27), bba0 (-0.857, p_adj 3.4e-50), pensieve_ctrl13 (-0.005, p_adj 2.4e-09)
* C (trade-off) switches worse vs dashjs_throughput (-2.471, p_adj 7.3e-59), hlsjs (-7.086, p_adj 3.5e-131), festive (-5.911, p_adj 1.2e-134), robustmpc (-2.163, p_adj 5.5e-42), pensieve_v12 (-0.805, p_adj 1.4e-08), pensieve_ctrl13 (-0.547, p_adj 3.3e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.134, p_adj 4.7e-53), hlsjs (-0.369, p_adj 5.3e-130), festive (-0.458, p_adj 9.6e-143), robustmpc (-0.145, p_adj 4.7e-59), pensieve_v12 (-0.127, p_adj 1.6e-46), pensieve_ctrl13 (-0.112, p_adj 7.1e-33)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.721, p_adj 4e-55), hlsjs (-3.171, p_adj 6.2e-119), festive (-3.082, p_adj 6.2e-119), robustmpc (-2.121, p_adj 1.5e-79)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.077, p_adj 1.6e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.241, p_adj 0.0088), festive (-0.410, p_adj 0.0058)


### all / orb25
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.309 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.077, p_adj 5.5e-14), bola (-0.001, p_adj 0.00015), dashjs_dynamic (-0.062, p_adj 2.1e-09)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.353, p_adj 5.5e-24), bba0 (-0.813, p_adj 4.1e-48)
* C (trade-off) switches worse vs dashjs_throughput (-2.647, p_adj 8.2e-65), hlsjs (-7.263, p_adj 3e-131), festive (-6.088, p_adj 4.8e-135), robustmpc (-2.339, p_adj 1.3e-46), pensieve_v12 (-0.982, p_adj 1.4e-11), pensieve_ctrl13 (-0.724, p_adj 2.3e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.146, p_adj 8.7e-59), hlsjs (-0.381, p_adj 5.2e-130), festive (-0.470, p_adj 9.6e-143), robustmpc (-0.157, p_adj 2.1e-62), pensieve_v12 (-0.139, p_adj 5.4e-50), pensieve_ctrl13 (-0.125, p_adj 1.2e-35)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.832, p_adj 8.1e-61), hlsjs (-3.281, p_adj 1.4e-119), festive (-3.192, p_adj 1.4e-119), robustmpc (-2.231, p_adj 5.6e-83), pensieve_v12 (-0.117, p_adj 0.047)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.078, p_adj 1e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.252, p_adj 0.0075), festive (-0.421, p_adj 0.0044)


### all / orb35
* A1 mean easy vs bba0: tie (+0.472, p 0.054)
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.020
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.019 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.388 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.110, p_adj 3.1e-22), dashjs_dynamic (-0.096, p_adj 3.8e-16)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.459, p_adj 1.5e-31), dashjs_dynamic (-0.092, p_adj 0.042), bba0 (-0.919, p_adj 5.2e-53), pensieve_ctrl13 (-0.067, p_adj 6.9e-07)
* C (trade-off) switches worse vs dashjs_throughput (-2.280, p_adj 1.2e-50), hlsjs (-6.895, p_adj 1.2e-130), festive (-5.720, p_adj 1.1e-133), robustmpc (-1.972, p_adj 1.2e-35), pensieve_v12 (-0.614, p_adj 6.8e-06), pensieve_ctrl13 (-0.356, p_adj 0.0058)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.120, p_adj 8.3e-45), hlsjs (-0.355, p_adj 6.2e-130), festive (-0.444, p_adj 1.3e-142), robustmpc (-0.131, p_adj 5.2e-52), pensieve_v12 (-0.113, p_adj 8.1e-41), pensieve_ctrl13 (-0.099, p_adj 3e-27)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.605, p_adj 2.2e-49), hlsjs (-3.055, p_adj 1.1e-117), festive (-2.966, p_adj 1.2e-117), robustmpc (-2.005, p_adj 4.6e-75)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.072, p_adj 7.7e-06)


### all / ozs0
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.012
* A1 scenario norway_3g:train: -1.357 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.032, p_adj 0.00014)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.213, p_adj 8.3e-15), bba0 (-0.674, p_adj 1.8e-42)
* C (trade-off) switches worse vs dashjs_throughput (-3.320, p_adj 2.4e-84), hlsjs (-7.935, p_adj 2.2e-131), festive (-6.760, p_adj 6e-136), robustmpc (-3.011, p_adj 1e-65), pensieve_v12 (-1.654, p_adj 7.1e-26), pensieve_ctrl13 (-1.396, p_adj 1.3e-19)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.182, p_adj 6.6e-76), hlsjs (-0.417, p_adj 4.5e-130), festive (-0.506, p_adj 5.3e-143), robustmpc (-0.193, p_adj 5.4e-77), pensieve_v12 (-0.175, p_adj 3.1e-64), pensieve_ctrl13 (-0.161, p_adj 1.3e-47)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.195, p_adj 4.2e-73), hlsjs (-3.644, p_adj 5.8e-120), festive (-3.555, p_adj 5.8e-120), robustmpc (-2.594, p_adj 1e-92), pensieve_v12 (-0.480, p_adj 1.5e-07), pensieve_ctrl13 (-0.229, p_adj 0.00073)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.039, p_adj 0.0055), festive (-0.093, p_adj 5.4e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.302, p_adj 0.00025), festive (-0.471, p_adj 0.0003)


### all / ozs1
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.033, p_adj 0.00014)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.213, p_adj 1.2e-14), bba0 (-0.673, p_adj 2e-42)
* C (trade-off) switches worse vs dashjs_throughput (-3.280, p_adj 2.7e-83), hlsjs (-7.895, p_adj 2.4e-131), festive (-6.720, p_adj 1e-135), robustmpc (-2.972, p_adj 1.2e-64), pensieve_v12 (-1.614, p_adj 9.5e-25), pensieve_ctrl13 (-1.356, p_adj 1e-18)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.182, p_adj 1.6e-75), hlsjs (-0.417, p_adj 4.6e-130), festive (-0.505, p_adj 8.5e-143), robustmpc (-0.193, p_adj 1.1e-76), pensieve_v12 (-0.175, p_adj 7.3e-64), pensieve_ctrl13 (-0.160, p_adj 4e-47)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.165, p_adj 1.3e-72), hlsjs (-3.614, p_adj 7.6e-120), festive (-3.526, p_adj 7.6e-120), robustmpc (-2.564, p_adj 6.8e-92), pensieve_v12 (-0.451, p_adj 6.4e-07), pensieve_ctrl13 (-0.199, p_adj 0.0017)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.039, p_adj 0.0055), festive (-0.093, p_adj 5.4e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.312, p_adj 0.00018), festive (-0.480, p_adj 0.00025)


### all / orb3_ozs0
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.012
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* A1 scenario norway_3g:train: -1.357 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.386 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.093, p_adj 4e-18), bola (-0.018, p_adj 0.047), dashjs_dynamic (-0.079, p_adj 2.1e-12)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.397, p_adj 2.4e-27), bba0 (-0.857, p_adj 3e-50), pensieve_ctrl13 (-0.005, p_adj 2.6e-09)
* C (trade-off) switches worse vs dashjs_throughput (-2.513, p_adj 5.7e-60), hlsjs (-7.129, p_adj 3.1e-131), festive (-5.953, p_adj 6.7e-135), robustmpc (-2.205, p_adj 4.7e-43), pensieve_v12 (-0.848, p_adj 2.6e-09), pensieve_ctrl13 (-0.589, p_adj 9.4e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.134, p_adj 2.1e-53), hlsjs (-0.370, p_adj 5.1e-130), festive (-0.458, p_adj 5.9e-143), robustmpc (-0.146, p_adj 2.1e-59), pensieve_v12 (-0.127, p_adj 7.3e-47), pensieve_ctrl13 (-0.113, p_adj 2.8e-33)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.753, p_adj 1e-55), hlsjs (-3.203, p_adj 4.7e-119), festive (-3.114, p_adj 4.7e-119), robustmpc (-2.152, p_adj 1.6e-80)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.077, p_adj 1.6e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.232, p_adj 0.011), festive (-0.401, p_adj 0.0066)


### all / orb3_ff11
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.618 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.415 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.098, p_adj 5.6e-19), dashjs_dynamic (-0.083, p_adj 1.1e-12)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.371, p_adj 2.2e-24), bba0 (-0.832, p_adj 2.9e-47)
* C (trade-off) switches worse vs dashjs_throughput (-2.449, p_adj 5.6e-58), hlsjs (-7.065, p_adj 6.6e-131), festive (-5.890, p_adj 1.4e-134), robustmpc (-2.141, p_adj 4.5e-41), pensieve_v12 (-0.784, p_adj 2.2e-08), pensieve_ctrl13 (-0.526, p_adj 4.5e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 3.2e-51), hlsjs (-0.366, p_adj 7.8e-130), festive (-0.455, p_adj 9.6e-143), robustmpc (-0.142, p_adj 8.9e-57), pensieve_v12 (-0.124, p_adj 6.1e-46), pensieve_ctrl13 (-0.109, p_adj 2.3e-32)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.694, p_adj 7.4e-54), hlsjs (-3.143, p_adj 3.7e-118), festive (-3.055, p_adj 3.9e-118), robustmpc (-2.093, p_adj 6.8e-78)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.033, p_adj 0.021), festive (-0.088, p_adj 1.1e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.264, p_adj 0.0024), festive (-0.433, p_adj 0.002)


### all / orb3_ow1
* A1 scenario norway_3g:tram per-session vs bola: won 52/107, median -0.004
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.382
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* A1 scenario norway_3g:train: -1.404 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.102 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.384 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.094, p_adj 9.4e-18), bola (-0.019, p_adj 0.029), dashjs_dynamic (-0.080, p_adj 5.5e-12)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.401, p_adj 3.6e-27), bba0 (-0.861, p_adj 2.5e-50), pensieve_ctrl13 (-0.009, p_adj 4.2e-09)
* C (trade-off) switches worse vs dashjs_throughput (-2.440, p_adj 2.8e-58), hlsjs (-7.056, p_adj 6.4e-131), festive (-5.881, p_adj 1.6e-134), robustmpc (-2.132, p_adj 4.4e-41), pensieve_v12 (-0.775, p_adj 3.7e-08), pensieve_ctrl13 (-0.516, p_adj 7.8e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.133, p_adj 2.9e-52), hlsjs (-0.368, p_adj 3.9e-130), festive (-0.457, p_adj 1.8e-142), robustmpc (-0.144, p_adj 7.2e-58), pensieve_v12 (-0.126, p_adj 4.2e-46), pensieve_ctrl13 (-0.111, p_adj 2.7e-32)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.701, p_adj 9.6e-54), hlsjs (-3.150, p_adj 1.7e-118), festive (-3.061, p_adj 2.8e-118), robustmpc (-2.100, p_adj 7.6e-79)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.077, p_adj 1.4e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.218, p_adj 0.012), festive (-0.387, p_adj 0.0072)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| ow05_ff12 | 1 | 2 | 5 | no |
| orb3 | 5 | 3 | 3 | no |
| orb25 | 4 | 2 | 3 | no |
| orb35 | 7 | 3 | 2 | no |
| ozs0 | 1 | 2 | 6 | no |
| ozs1 | 1 | 2 | 5 | no |
| orb3_ozs0 | 5 | 3 | 3 | no |
| orb3_ff11 | 6 | 3 | 3 | no |
| orb3_ow1 | 5 | 2 | 3 | no |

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


### irish4g / orb3
* A1 mean easy vs bba0: tie (+0.485, p 0.087)
* A1 per-session easy vs bba0: won 18/26, median +0.265, p 0.096
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* A1 scenario ireland_4g:bus_A: 2.386 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.136, p_adj 1.2e-23), bola (-0.060, p_adj 0.033), dashjs_dynamic (-0.125, p_adj 2e-20)
* B any_stall worse vs robustmpc (-0.044, p_adj 0.018), bola (-0.058, p_adj 0.0013)
* B longest_stall_s worse vs bola (-0.364, p_adj 0.0022)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.528, p_adj 1.3e-28), dashjs_dynamic (-0.109, p_adj 0.047), bba0 (-1.049, p_adj 1e-37), pensieve_ctrl13 (-0.044, p_adj 0.0049)
* C (trade-off) switches worse vs dashjs_throughput (-2.073, p_adj 4.2e-33), hlsjs (-7.310, p_adj 1.4e-90), festive (-6.183, p_adj 3.5e-93), robustmpc (-1.925, p_adj 5.3e-24), pensieve_v12 (-0.822, p_adj 1e-06), pensieve_ctrl13 (-1.217, p_adj 2e-12)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.149, p_adj 2e-32), hlsjs (-0.442, p_adj 1.3e-90), festive (-0.540, p_adj 9.2e-97), robustmpc (-0.164, p_adj 8.3e-43), pensieve_v12 (-0.168, p_adj 3.5e-38), pensieve_ctrl13 (-0.182, p_adj 1.7e-40)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.475, p_adj 1.9e-31), hlsjs (-3.059, p_adj 3.3e-82), festive (-2.988, p_adj 3.3e-82), robustmpc (-1.992, p_adj 5.3e-52), pensieve_ctrl13 (-0.197, p_adj 0.039)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.132, p_adj 3e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.519, p_adj 0.00016)


### irish4g / orb25
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.058
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* A1 scenario ireland_4g:bus_A: 2.309 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.112, p_adj 7.8e-19), dashjs_dynamic (-0.101, p_adj 1.3e-16)
* B any_stall worse vs robustmpc (-0.046, p_adj 0.014), bola (-0.059, p_adj 0.00099)
* B longest_stall_s worse vs bola (-0.380, p_adj 0.0018)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.466, p_adj 5.1e-25), bba0 (-0.987, p_adj 1.3e-35)
* C (trade-off) switches worse vs dashjs_throughput (-2.308, p_adj 1.7e-38), hlsjs (-7.546, p_adj 1.4e-90), festive (-6.419, p_adj 1.6e-93), robustmpc (-2.161, p_adj 4.4e-28), pensieve_v12 (-1.058, p_adj 1.2e-09), pensieve_ctrl13 (-1.453, p_adj 4.7e-16)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.166, p_adj 1.2e-36), hlsjs (-0.459, p_adj 1.3e-90), festive (-0.557, p_adj 9.2e-97), robustmpc (-0.181, p_adj 6.3e-46), pensieve_v12 (-0.184, p_adj 1.3e-41), pensieve_ctrl13 (-0.198, p_adj 7.8e-44)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.622, p_adj 2.1e-36), hlsjs (-3.207, p_adj 1.1e-82), festive (-3.136, p_adj 9.9e-83), robustmpc (-2.139, p_adj 1.7e-55), pensieve_v12 (-0.259, p_adj 0.003), pensieve_ctrl13 (-0.344, p_adj 0.00089)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.134, p_adj 1.9e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.535, p_adj 0.00011)


### irish4g / orb35
* A1 mean easy vs bba0: tie (+0.341, p 0.28)
* A1 per-session easy vs bba0: won 17/26, median +0.265, p 0.25
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.020
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* A1 scenario ireland_4g:bus_A: 2.388 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.158, p_adj 2e-28), bola (-0.083, p_adj 8.9e-05), dashjs_dynamic (-0.147, p_adj 5.2e-25)
* B any_stall worse vs bola (-0.049, p_adj 0.0085)
* B longest_stall_s worse vs bola (-0.193, p_adj 0.026)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.613, p_adj 3.3e-33), dashjs_dynamic (-0.193, p_adj 0.00023), bba0 (-1.134, p_adj 1.7e-40)
* C (trade-off) switches worse vs dashjs_throughput (-1.815, p_adj 4.5e-26), hlsjs (-7.053, p_adj 3.1e-90), festive (-5.925, p_adj 2.5e-92), robustmpc (-1.668, p_adj 2.5e-18), pensieve_v12 (-0.564, p_adj 0.00036), pensieve_ctrl13 (-0.959, p_adj 6.3e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.130, p_adj 1.1e-25), hlsjs (-0.424, p_adj 1.6e-90), festive (-0.521, p_adj 1.1e-96), robustmpc (-0.145, p_adj 2.5e-36), pensieve_v12 (-0.149, p_adj 1.1e-32), pensieve_ctrl13 (-0.163, p_adj 4.6e-34)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.324, p_adj 1.5e-26), hlsjs (-2.908, p_adj 4.2e-81), festive (-2.837, p_adj 4.2e-81), robustmpc (-1.841, p_adj 1.6e-47)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.124, p_adj 1.8e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.349, p_adj 0.0018)


### irish4g / ozs0
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.052
* A2 p1203_o46 worse vs dashjs_throughput (-0.055, p_adj 4.5e-07), dashjs_dynamic (-0.044, p_adj 4.4e-05)
* B rebuffer_s worse vs robustmpc (-0.294, p_adj 0.01), bola (-0.215, p_adj 0.01)
* B stall_events worse vs robustmpc (-0.064, p_adj 0.042)
* B any_stall worse vs robustmpc (-0.066, p_adj 0.00035), bola (-0.080, p_adj 9e-06)
* B longest_stall_s worse vs bola (-0.452, p_adj 2e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.282, p_adj 8.7e-16), bba0 (-0.803, p_adj 2.9e-30)
* C (trade-off) switches worse vs dashjs_throughput (-3.208, p_adj 5.4e-56), hlsjs (-8.446, p_adj 1.4e-90), festive (-7.319, p_adj 4.9e-94), robustmpc (-3.061, p_adj 1.7e-45), pensieve_v12 (-1.958, p_adj 1.6e-23), pensieve_ctrl13 (-2.353, p_adj 1.6e-34)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.213, p_adj 6.4e-51), hlsjs (-0.507, p_adj 1.1e-90), festive (-0.604, p_adj 7.5e-97), robustmpc (-0.228, p_adj 1.9e-58), pensieve_v12 (-0.232, p_adj 5.8e-54), pensieve_ctrl13 (-0.246, p_adj 5e-56)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.085, p_adj 5.1e-47), hlsjs (-3.669, p_adj 5.1e-83), festive (-3.598, p_adj 5.1e-83), robustmpc (-2.602, p_adj 2.7e-64), pensieve_v12 (-0.722, p_adj 5.1e-10), pensieve_ctrl13 (-0.807, p_adj 2.5e-11)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.117, p_adj 0.025)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.154, p_adj 6.3e-14)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.607, p_adj 3.1e-06)


### irish4g / ozs1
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


### irish4g / orb3_ozs0
* A1 mean easy vs bba0: tie (+0.485, p 0.087)
* A1 per-session easy vs bba0: won 18/26, median +0.265, p 0.096
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* A1 scenario ireland_4g:bus_A: 2.386 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.136, p_adj 1.2e-23), bola (-0.060, p_adj 0.033), dashjs_dynamic (-0.124, p_adj 1.8e-20)
* B any_stall worse vs robustmpc (-0.044, p_adj 0.018), bola (-0.058, p_adj 0.0013)
* B longest_stall_s worse vs bola (-0.352, p_adj 0.0025)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.528, p_adj 1.3e-28), dashjs_dynamic (-0.108, p_adj 0.047), bba0 (-1.049, p_adj 1e-37), pensieve_ctrl13 (-0.043, p_adj 0.0048)
* C (trade-off) switches worse vs dashjs_throughput (-2.102, p_adj 1.2e-33), hlsjs (-7.339, p_adj 1.4e-90), festive (-6.212, p_adj 3.4e-93), robustmpc (-1.954, p_adj 2.3e-24), pensieve_v12 (-0.851, p_adj 5.4e-07), pensieve_ctrl13 (-1.246, p_adj 7e-13)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.149, p_adj 1.3e-32), hlsjs (-0.443, p_adj 1.3e-90), festive (-0.540, p_adj 8.5e-97), robustmpc (-0.164, p_adj 4.9e-43), pensieve_v12 (-0.168, p_adj 2.7e-38), pensieve_ctrl13 (-0.182, p_adj 1.2e-40)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.493, p_adj 1.1e-31), hlsjs (-3.078, p_adj 3.3e-82), festive (-3.007, p_adj 3.3e-82), robustmpc (-2.010, p_adj 1.7e-52), pensieve_ctrl13 (-0.215, p_adj 0.03)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.132, p_adj 3e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.508, p_adj 0.00017)


### irish4g / orb3_ff11
* A1 mean easy vs bba0: tie (+0.561, p 0.056)
* A1 per-session easy vs bba0: won 19/26, median +0.469, p 0.073
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* A1 scenario ireland_4g:bus_A: 2.415 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.143, p_adj 5.8e-25), bola (-0.067, p_adj 0.0079), dashjs_dynamic (-0.132, p_adj 2.2e-21)
* B any_stall worse vs robustmpc (-0.059, p_adj 0.0015), bola (-0.073, p_adj 7.6e-05)
* B longest_stall_s worse vs bola (-0.398, p_adj 0.00047)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.494, p_adj 1.1e-25), bba0 (-1.016, p_adj 3.8e-35), pensieve_ctrl13 (-0.010, p_adj 0.00083)
* C (trade-off) switches worse vs dashjs_throughput (-2.047, p_adj 2.9e-32), hlsjs (-7.285, p_adj 2.2e-90), festive (-6.158, p_adj 4e-93), robustmpc (-1.900, p_adj 3.6e-23), pensieve_v12 (-0.797, p_adj 1.6e-06), pensieve_ctrl13 (-1.192, p_adj 3.6e-12)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.145, p_adj 4.1e-31), hlsjs (-0.439, p_adj 2e-90), festive (-0.536, p_adj 9.2e-97), robustmpc (-0.160, p_adj 1e-40), pensieve_v12 (-0.164, p_adj 4.6e-38), pensieve_ctrl13 (-0.178, p_adj 2.2e-40)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.434, p_adj 3.8e-30), hlsjs (-3.019, p_adj 1.4e-81), festive (-2.947, p_adj 1.4e-81), robustmpc (-1.951, p_adj 3.1e-50)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.147, p_adj 7e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.553, p_adj 3.7e-05)


### irish4g / orb3_ow1
* A1 mean easy vs bba0: tie (+0.485, p 0.087)
* A1 per-session easy vs bba0: won 18/26, median +0.265, p 0.096
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.382
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* A1 scenario ireland_4g:bus_A: 2.384 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.136, p_adj 2e-23), dashjs_dynamic (-0.125, p_adj 7.1e-20)
* B any_stall worse vs robustmpc (-0.044, p_adj 0.018), bola (-0.058, p_adj 0.0013)
* B longest_stall_s worse vs bola (-0.330, p_adj 0.0034)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.533, p_adj 1.5e-28), dashjs_dynamic (-0.114, p_adj 0.043), bba0 (-1.054, p_adj 7.3e-38), pensieve_ctrl13 (-0.049, p_adj 0.0066)
* C (trade-off) switches worse vs dashjs_throughput (-2.054, p_adj 4.1e-33), hlsjs (-7.292, p_adj 1.9e-90), festive (-6.164, p_adj 4.8e-93), robustmpc (-1.907, p_adj 1e-23), pensieve_v12 (-0.803, p_adj 1.5e-06), pensieve_ctrl13 (-1.198, p_adj 6.4e-12)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.148, p_adj 5.3e-32), hlsjs (-0.442, p_adj 1e-90), festive (-0.539, p_adj 1.2e-96), robustmpc (-0.163, p_adj 1.4e-41), pensieve_v12 (-0.167, p_adj 8.5e-38), pensieve_ctrl13 (-0.181, p_adj 5.6e-40)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.451, p_adj 2.8e-30), hlsjs (-3.036, p_adj 6.9e-82), festive (-2.964, p_adj 6.9e-82), robustmpc (-1.968, p_adj 2.5e-51)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.132, p_adj 2.8e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.486, p_adj 0.00021)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| ow05_ff12 | 3 | 0 | 0 | no |
| orb3 | 4 | 0 | 0 | no |
| orb25 | 4 | 0 | 0 | no |
| orb35 | 4 | 0 | 0 | no |
| ozs0 | 4 | 0 | 0 | no |
| ozs1 | 3 | 0 | 0 | no |
| orb3_ozs0 | 5 | 0 | 0 | no |
| orb3_ff11 | 3 | 0 | 0 | no |
| orb3_ow1 | 5 | 0 | 0 | no |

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


### v3pool / orb3
* A1 mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.128, p_adj 0.011), bba0 (-0.464, p_adj 4.4e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.284, p_adj 2.4e-27), dashjs_dynamic (-0.702, p_adj 0.026), hlsjs (-6.630, p_adj 1.3e-40), festive (-5.356, p_adj 4.2e-42), robustmpc (-2.647, p_adj 2e-19), pensieve_v12 (-0.772, p_adj 0.0042)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.103, p_adj 3.5e-29), hlsjs (-0.220, p_adj 3.3e-41), festive (-0.290, p_adj 2.2e-47), robustmpc (-0.107, p_adj 3.7e-21), pensieve_v12 (-0.044, p_adj 1.5e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.225, p_adj 2.7e-25), hlsjs (-3.398, p_adj 3.3e-38), festive (-3.273, p_adj 4.5e-38), robustmpc (-2.384, p_adj 1.2e-28)


### v3pool / orb25
* A1 mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.123, p_adj 0.012), bba0 (-0.459, p_adj 3.9e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.339, p_adj 9.1e-28), dashjs_dynamic (-0.758, p_adj 0.021), hlsjs (-6.685, p_adj 1.3e-40), festive (-5.412, p_adj 4.2e-42), robustmpc (-2.702, p_adj 8.8e-20), pensieve_v12 (-0.827, p_adj 0.0028)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.106, p_adj 1.1e-30), hlsjs (-0.223, p_adj 3.3e-41), festive (-0.293, p_adj 2.2e-47), robustmpc (-0.109, p_adj 2.7e-21), pensieve_v12 (-0.046, p_adj 1.3e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.260, p_adj 6.6e-26), hlsjs (-3.433, p_adj 3.3e-38), festive (-3.308, p_adj 4.5e-38), robustmpc (-2.419, p_adj 9.3e-29)


### v3pool / orb35
* A1 mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.019 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.146, p_adj 0.0077), bba0 (-0.482, p_adj 2.7e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.228, p_adj 1.3e-26), dashjs_dynamic (-0.647, p_adj 0.038), hlsjs (-6.574, p_adj 1.4e-40), festive (-5.301, p_adj 4.6e-42), robustmpc (-2.592, p_adj 5e-19), pensieve_v12 (-0.716, p_adj 0.0076)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.099, p_adj 7.9e-28), hlsjs (-0.216, p_adj 3.3e-41), festive (-0.286, p_adj 2.2e-47), robustmpc (-0.103, p_adj 6e-21), pensieve_v12 (-0.040, p_adj 6.7e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.180, p_adj 9.6e-25), hlsjs (-3.353, p_adj 3.2e-38), festive (-3.228, p_adj 4.4e-38), robustmpc (-2.339, p_adj 2.1e-28)


### v3pool / ozs0
* A1 mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.012
* A1 scenario norway_3g:train: -1.357 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.073, p_adj 0.045), bba0 (-0.408, p_adj 2.3e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.547, p_adj 1.1e-29), dashjs_dynamic (-0.965, p_adj 0.0041), hlsjs (-6.893, p_adj 9.6e-41), festive (-5.619, p_adj 2.1e-42), robustmpc (-2.910, p_adj 1.3e-21), pensieve_v12 (-1.035, p_adj 0.00013)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.118, p_adj 2.4e-33), hlsjs (-0.235, p_adj 3.3e-41), festive (-0.305, p_adj 1.5e-47), robustmpc (-0.122, p_adj 3e-22), pensieve_v12 (-0.059, p_adj 2.1e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.419, p_adj 1.3e-27), hlsjs (-3.592, p_adj 2.3e-38), festive (-3.467, p_adj 3.3e-38), robustmpc (-2.578, p_adj 6.3e-30)


### v3pool / ozs1
* A1 mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.407, p_adj 2.6e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.478, p_adj 3.9e-29), dashjs_dynamic (-0.896, p_adj 0.0066), hlsjs (-6.824, p_adj 1.2e-40), festive (-5.550, p_adj 3.8e-42), robustmpc (-2.841, p_adj 5.7e-21), pensieve_v12 (-0.965, p_adj 0.00043)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.118, p_adj 3.9e-33), hlsjs (-0.235, p_adj 3.3e-41), festive (-0.305, p_adj 2.2e-47), robustmpc (-0.121, p_adj 3.9e-22), pensieve_v12 (-0.058, p_adj 4.1e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.363, p_adj 2.6e-27), hlsjs (-3.536, p_adj 3.3e-38), festive (-3.412, p_adj 4.4e-38), robustmpc (-2.522, p_adj 1.8e-29)


### v3pool / orb3_ozs0
* A1 mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.012
* A1 scenario norway_3g:train: -1.357 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.130, p_adj 0.0085), bba0 (-0.465, p_adj 3.9e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.353, p_adj 7e-28), dashjs_dynamic (-0.772, p_adj 0.02), hlsjs (-6.699, p_adj 1e-40), festive (-5.426, p_adj 2.3e-42), robustmpc (-2.716, p_adj 4.4e-20), pensieve_v12 (-0.841, p_adj 0.0015)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.104, p_adj 2.2e-29), hlsjs (-0.220, p_adj 3.3e-41), festive (-0.290, p_adj 1.5e-47), robustmpc (-0.107, p_adj 2.8e-21), pensieve_v12 (-0.044, p_adj 7.8e-13)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.284, p_adj 1.3e-25), hlsjs (-3.457, p_adj 2.2e-38), festive (-3.332, p_adj 3.4e-38), robustmpc (-2.443, p_adj 4e-29)


### v3pool / orb3_ff11
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.618 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.120, p_adj 0.02), bba0 (-0.456, p_adj 5.2e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.270, p_adj 2.5e-27), dashjs_dynamic (-0.689, p_adj 0.029), hlsjs (-6.616, p_adj 1.3e-40), festive (-5.343, p_adj 4.3e-42), robustmpc (-2.633, p_adj 2.4e-19), pensieve_v12 (-0.758, p_adj 0.0043)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.101, p_adj 7e-29), hlsjs (-0.218, p_adj 3.3e-41), festive (-0.288, p_adj 2.2e-47), robustmpc (-0.105, p_adj 5.6e-21), pensieve_v12 (-0.042, p_adj 1.9e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.225, p_adj 2.3e-25), hlsjs (-3.398, p_adj 3.3e-38), festive (-3.273, p_adj 4.5e-38), robustmpc (-2.384, p_adj 1.2e-28)


### v3pool / orb3_ow1
* A1 mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* A1 scenario norway_3g:tram per-session vs bola: won 52/107, median -0.004
* A1 scenario norway_3g:train: -1.404 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.102 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.130, p_adj 0.0099), bba0 (-0.466, p_adj 4.5e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.228, p_adj 9.1e-27), dashjs_dynamic (-0.647, p_adj 0.041), hlsjs (-6.574, p_adj 1.5e-40), festive (-5.301, p_adj 3.4e-42), robustmpc (-2.592, p_adj 8.3e-19), pensieve_v12 (-0.716, p_adj 0.0079)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.101, p_adj 1.1e-28), hlsjs (-0.218, p_adj 3.3e-41), festive (-0.288, p_adj 2.1e-47), robustmpc (-0.105, p_adj 2.9e-21), pensieve_v12 (-0.042, p_adj 2.5e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.211, p_adj 4e-25), hlsjs (-3.384, p_adj 3.2e-38), festive (-3.260, p_adj 6.4e-38), robustmpc (-2.370, p_adj 1.4e-28)


## Overall: PASS on all three parts

* E: no (none)
* ow05_ff12: no (none)
* orb3: no (none)
* orb25: no (none)
* orb35: no (none)
* ozs0: no (none)
* ozs1: no (none)
* orb3_ozs0: no (none)
* orb3_ff11: no (none)
* orb3_ow1: no (none)
