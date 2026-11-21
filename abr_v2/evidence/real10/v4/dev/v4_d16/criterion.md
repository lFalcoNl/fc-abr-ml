# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d16/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| c_rb8 | 4 | 0 | 1 | no |
| o3 | 4 | 0 | 1 | no |
| o3_z0 | 6 | 0 | 1 | no |
| o3_t2 | 4 | 1 | 0 | no |
| o3_z0_t2 | 5 | 1 | 0 | no |
| o5_z0_t2 | 11 | 2 | 0 | no |
| bsf5 | 4 | 0 | 1 | no |
| o3_z0_t2_bsf5 | 5 | 1 | 0 | no |
| E_o3_z0_t2 | 6 | 0 | 6 | no |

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
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.504 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.227 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.462, p_adj 0.0033)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.145, p_adj 2.8e-10), bba0 (-0.605, p_adj 2.2e-43)
* C (trade-off) switches worse vs dashjs_throughput (-3.803, p_adj 9.4e-107), dashjs_dynamic (-0.380, p_adj 0.014), hlsjs (-8.419, p_adj 2.3e-133), festive (-7.243, p_adj 4.1e-139), robustmpc (-3.495, p_adj 1.4e-78), pensieve_v12 (-2.138, p_adj 3.8e-40), pensieve_ctrl13 (-1.879, p_adj 1.2e-31)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.210, p_adj 1.7e-105), hlsjs (-0.445, p_adj 6.8e-132), festive (-0.534, p_adj 1.1e-143), robustmpc (-0.221, p_adj 5.5e-98), pensieve_v12 (-0.203, p_adj 2e-79), pensieve_ctrl13 (-0.188, p_adj 5.6e-64)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.387, p_adj 1.3e-83), hlsjs (-3.836, p_adj 2.6e-123), festive (-3.747, p_adj 2.6e-123), robustmpc (-2.786, p_adj 1.1e-98), pensieve_v12 (-0.672, p_adj 9e-13), pensieve_ctrl13 (-0.421, p_adj 1.8e-07)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.295, p_adj 0.015)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.033, p_adj 0.0094), festive (-0.088, p_adj 1.4e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.453, p_adj 1.3e-05), festive (-0.622, p_adj 0.00011)


### all / o3
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.157 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.381, p_adj 0.018)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.154, p_adj 1.1e-12), bba0 (-0.615, p_adj 4.7e-44)
* C (trade-off) switches worse vs dashjs_throughput (-3.758, p_adj 6.5e-106), dashjs_dynamic (-0.334, p_adj 0.022), hlsjs (-8.373, p_adj 2.8e-133), festive (-7.198, p_adj 5.9e-139), robustmpc (-3.449, p_adj 3.7e-78), pensieve_v12 (-2.092, p_adj 7.7e-39), pensieve_ctrl13 (-1.834, p_adj 1e-30)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.208, p_adj 2.9e-105), hlsjs (-0.443, p_adj 8.4e-132), festive (-0.531, p_adj 1.6e-143), robustmpc (-0.219, p_adj 2.1e-97), pensieve_v12 (-0.201, p_adj 1.8e-78), pensieve_ctrl13 (-0.186, p_adj 1.5e-62)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.377, p_adj 6.6e-83), hlsjs (-3.826, p_adj 2.1e-123), festive (-3.737, p_adj 2.1e-123), robustmpc (-2.776, p_adj 1.6e-98), pensieve_v12 (-0.662, p_adj 4.9e-12), pensieve_ctrl13 (-0.411, p_adj 2.7e-07)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.027, p_adj 0.033), festive (-0.082, p_adj 9.6e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.427, p_adj 5.6e-05), festive (-0.596, p_adj 0.00028)


### all / o3_z0
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.000
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.047
* A1 scenario norway_3g:train: -1.428 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: 0.141 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.368, p_adj 0.037)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.162, p_adj 2.2e-14), bba0 (-0.623, p_adj 1.1e-44)
* C (trade-off) switches worse vs dashjs_throughput (-3.832, p_adj 1.9e-107), dashjs_dynamic (-0.408, p_adj 0.0094), hlsjs (-8.447, p_adj 2.5e-133), festive (-7.272, p_adj 3.4e-139), robustmpc (-3.523, p_adj 1.1e-79), pensieve_v12 (-2.166, p_adj 7.3e-41), pensieve_ctrl13 (-1.908, p_adj 4e-32)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.211, p_adj 1.7e-106), hlsjs (-0.446, p_adj 8.1e-132), festive (-0.534, p_adj 1.1e-143), robustmpc (-0.222, p_adj 9e-98), pensieve_v12 (-0.204, p_adj 1.3e-79), pensieve_ctrl13 (-0.189, p_adj 1.1e-63)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.430, p_adj 2e-84), hlsjs (-3.879, p_adj 1.3e-123), festive (-3.791, p_adj 1.3e-123), robustmpc (-2.829, p_adj 2.6e-99), pensieve_v12 (-0.716, p_adj 1.5e-13), pensieve_ctrl13 (-0.464, p_adj 3.3e-08)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.080, p_adj 1.9e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.424, p_adj 9.7e-05), festive (-0.593, p_adj 0.00037)


### all / o3_t2
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* A1 scenario norway_3g:train: -1.439 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.028, p_adj 0.00028)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.240, p_adj 2.4e-20), bba0 (-0.700, p_adj 4.2e-46)
* C (trade-off) switches worse vs dashjs_throughput (-3.336, p_adj 1.5e-87), hlsjs (-7.951, p_adj 4.6e-133), festive (-6.776, p_adj 4.5e-137), robustmpc (-3.027, p_adj 3e-67), pensieve_v12 (-1.670, p_adj 6.7e-27), pensieve_ctrl13 (-1.412, p_adj 3.7e-20)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.185, p_adj 9.2e-81), hlsjs (-0.421, p_adj 2.3e-131), festive (-0.509, p_adj 1.2e-142), robustmpc (-0.196, p_adj 3.2e-83), pensieve_v12 (-0.178, p_adj 3.3e-64), pensieve_ctrl13 (-0.164, p_adj 6.8e-49)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.209, p_adj 2.4e-75), hlsjs (-3.659, p_adj 1e-121), festive (-3.570, p_adj 1.2e-121), robustmpc (-2.609, p_adj 3.6e-93), pensieve_v12 (-0.495, p_adj 6.9e-08), pensieve_ctrl13 (-0.243, p_adj 0.00031)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.075, p_adj 7.3e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.292, p_adj 0.00079), festive (-0.461, p_adj 0.00079)


### all / o3_z0_t2
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* A1 scenario norway_3g:train: -1.388 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.029, p_adj 0.00021)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.247, p_adj 3.8e-21), bba0 (-0.707, p_adj 2.3e-46)
* C (trade-off) switches worse vs dashjs_throughput (-3.398, p_adj 2.6e-90), hlsjs (-8.014, p_adj 3.2e-133), festive (-6.838, p_adj 1.7e-137), robustmpc (-3.090, p_adj 9.8e-70), pensieve_v12 (-1.733, p_adj 7.9e-29), pensieve_ctrl13 (-1.474, p_adj 9.9e-22)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.187, p_adj 2e-82), hlsjs (-0.422, p_adj 2.2e-131), festive (-0.511, p_adj 5.3e-143), robustmpc (-0.198, p_adj 3.7e-84), pensieve_v12 (-0.180, p_adj 2.8e-65), pensieve_ctrl13 (-0.166, p_adj 4.8e-50)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.246, p_adj 2.5e-76), hlsjs (-3.695, p_adj 3.8e-122), festive (-3.606, p_adj 3.8e-122), robustmpc (-2.645, p_adj 1.7e-94), pensieve_v12 (-0.531, p_adj 1.1e-08), pensieve_ctrl13 (-0.280, p_adj 9.9e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.075, p_adj 7.3e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.283, p_adj 0.0011), festive (-0.452, p_adj 0.0011)


### all / o5_z0_t2
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.012
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.085
* A1 scenario norway_3g:tram per-session vs bola: won 42/107, median -0.029
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* A1 scenario norway_3g:train: -1.432 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.890 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 11.026 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.510 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.046, p_adj 1e-08), dashjs_dynamic (-0.031, p_adj 0.00019)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.337, p_adj 2.3e-35), bba0 (-0.798, p_adj 1.3e-49)
* C (trade-off) switches worse vs dashjs_throughput (-3.047, p_adj 2.4e-77), hlsjs (-7.662, p_adj 7.6e-133), festive (-6.487, p_adj 1e-134), robustmpc (-2.738, p_adj 1.6e-59), pensieve_v12 (-1.381, p_adj 1.9e-19), pensieve_ctrl13 (-1.123, p_adj 7.4e-14)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.167, p_adj 1.5e-65), hlsjs (-0.402, p_adj 1.1e-130), festive (-0.490, p_adj 3.4e-141), robustmpc (-0.178, p_adj 1.1e-71), pensieve_v12 (-0.160, p_adj 3.6e-55), pensieve_ctrl13 (-0.145, p_adj 1.3e-38)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.113, p_adj 1.8e-69), hlsjs (-3.562, p_adj 4.5e-121), festive (-3.473, p_adj 2.1e-120), robustmpc (-2.512, p_adj 1.8e-89), pensieve_v12 (-0.398, p_adj 7.7e-06), pensieve_ctrl13 (-0.147, p_adj 0.014)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.055, p_adj 0.00038)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.203, p_adj 0.018), festive (-0.372, p_adj 0.0067)


### all / bsf5
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.504 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.227 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.467, p_adj 0.0023)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.141, p_adj 7.9e-10), bba0 (-0.602, p_adj 4.1e-43)
* C (trade-off) switches worse vs dashjs_throughput (-3.788, p_adj 2.5e-106), dashjs_dynamic (-0.365, p_adj 0.017), hlsjs (-8.404, p_adj 2.5e-133), festive (-7.229, p_adj 3e-139), robustmpc (-3.480, p_adj 4.2e-78), pensieve_v12 (-2.123, p_adj 1.2e-39), pensieve_ctrl13 (-1.865, p_adj 1.4e-31)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.210, p_adj 1.4e-105), hlsjs (-0.445, p_adj 7e-132), festive (-0.533, p_adj 1.6e-143), robustmpc (-0.221, p_adj 1.8e-97), pensieve_v12 (-0.203, p_adj 3.4e-79), pensieve_ctrl13 (-0.188, p_adj 9e-64)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.362, p_adj 4.7e-83), hlsjs (-3.811, p_adj 6.9e-123), festive (-3.722, p_adj 6.9e-123), robustmpc (-2.761, p_adj 6.3e-98), pensieve_v12 (-0.647, p_adj 4.5e-12), pensieve_ctrl13 (-0.396, p_adj 3.6e-07)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.300, p_adj 0.011)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.033, p_adj 0.0094), festive (-0.088, p_adj 1.4e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.457, p_adj 8.5e-06), festive (-0.626, p_adj 8.1e-05)


### all / o3_z0_t2_bsf5
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* A1 scenario norway_3g:train: -1.388 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.028, p_adj 0.0003)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.243, p_adj 1.8e-20), bba0 (-0.703, p_adj 4.3e-46)
* C (trade-off) switches worse vs dashjs_throughput (-3.380, p_adj 8e-90), hlsjs (-7.995, p_adj 3.7e-133), festive (-6.820, p_adj 1.8e-137), robustmpc (-3.072, p_adj 4e-69), pensieve_v12 (-1.714, p_adj 2.9e-28), pensieve_ctrl13 (-1.456, p_adj 1.5e-21)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.187, p_adj 3.7e-82), hlsjs (-0.422, p_adj 2.3e-131), festive (-0.510, p_adj 7.6e-143), robustmpc (-0.198, p_adj 7.1e-84), pensieve_v12 (-0.180, p_adj 4.8e-65), pensieve_ctrl13 (-0.165, p_adj 5e-50)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.217, p_adj 2.2e-75), hlsjs (-3.667, p_adj 1e-121), festive (-3.578, p_adj 1e-121), robustmpc (-2.617, p_adj 1.1e-93), pensieve_v12 (-0.503, p_adj 4.3e-08), pensieve_ctrl13 (-0.251, p_adj 0.0002)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.075, p_adj 7.3e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.293, p_adj 0.00068), festive (-0.462, p_adj 0.00054)


### all / E_o3_z0_t2
* A1 scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* A1 scenario norway_3g:train: -1.373 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 10.852 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.762 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.677 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -6.133 vs best competitor -5.340
* B rebuffer_s worse vs robustmpc (-1.379, p_adj 9.7e-22)
* B stall_events worse vs robustmpc (-0.324, p_adj 5.8e-23)
* B any_stall worse vs robustmpc (-0.157, p_adj 5.6e-19), pensieve_v12 (-0.104, p_adj 8.1e-10), pensieve_ctrl13 (-0.055, p_adj 0.00053)
* B longest_stall_s worse vs robustmpc (-0.396, p_adj 0.00011)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.172, p_adj 2.3e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.197, p_adj 2e-75), hlsjs (-7.812, p_adj 4.7e-130), festive (-6.637, p_adj 4.1e-136), robustmpc (-2.889, p_adj 1.2e-58), pensieve_v12 (-1.531, p_adj 9.9e-20), pensieve_ctrl13 (-1.273, p_adj 1.9e-17)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.212, p_adj 1.3e-80), hlsjs (-0.447, p_adj 3e-130), festive (-0.535, p_adj 3.5e-143), robustmpc (-0.223, p_adj 1.3e-79), pensieve_v12 (-0.205, p_adj 1.6e-67), pensieve_ctrl13 (-0.190, p_adj 6e-54)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.091, p_adj 2.1e-69), hlsjs (-3.540, p_adj 6.9e-119), festive (-3.452, p_adj 6.9e-119), robustmpc (-2.490, p_adj 8.7e-91), pensieve_v12 (-0.377, p_adj 5.9e-05), pensieve_ctrl13 (-0.125, p_adj 0.0078)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-1.212, p_adj 5.6e-20), festive (-1.108, p_adj 6.2e-13)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.258, p_adj 1.6e-15), festive (-0.184, p_adj 6.3e-09)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.033, p_adj 0.027), bola (-0.165, p_adj 2.8e-21), dashjs_dynamic (-0.125, p_adj 1.8e-13), hlsjs (-0.060, p_adj 0.00041), festive (-0.220, p_adj 5.8e-31)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-1.021, p_adj 3.1e-24), festive (-1.190, p_adj 1.5e-19)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| c_rb8 | 1 | 1 | 5 | no |
| o3 | 1 | 1 | 5 | no |
| o3_z0 | 2 | 1 | 5 | no |
| o3_t2 | 1 | 2 | 3 | no |
| o3_z0_t2 | 3 | 2 | 3 | no |
| o5_z0_t2 | 5 | 2 | 1 | no |
| bsf5 | 1 | 1 | 5 | no |
| o3_z0_t2_bsf5 | 3 | 2 | 5 | no |
| E_o3_z0_t2 | 2 | 2 | 7 | no |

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
* A1 scenario ireland_4g:train_B: -0.227 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.020, p_adj 0.03)
* B rebuffer_s worse vs robustmpc (-0.590, p_adj 0.00041), bola (-0.510, p_adj 0.00041)
* B any_stall worse vs robustmpc (-0.042, p_adj 0.015), bola (-0.056, p_adj 0.00069)
* B longest_stall_s worse vs bola (-0.662, p_adj 7.1e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.188, p_adj 3.8e-12), bba0 (-0.710, p_adj 1.4e-31)
* C (trade-off) switches worse vs dashjs_throughput (-3.737, p_adj 8.2e-74), hlsjs (-8.975, p_adj 1e-91), festive (-7.847, p_adj 3.8e-95), robustmpc (-3.590, p_adj 3.4e-55), pensieve_v12 (-2.486, p_adj 3.4e-35), pensieve_ctrl13 (-2.881, p_adj 4e-46)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.247, p_adj 1.3e-73), hlsjs (-0.540, p_adj 5.3e-92), festive (-0.638, p_adj 6.9e-97), robustmpc (-0.262, p_adj 4e-73), pensieve_v12 (-0.266, p_adj 1.5e-67), pensieve_ctrl13 (-0.280, p_adj 3.6e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.305, p_adj 1.3e-55), hlsjs (-3.890, p_adj 1.4e-85), festive (-3.819, p_adj 1.4e-85), robustmpc (-2.822, p_adj 5.9e-69), pensieve_v12 (-0.942, p_adj 7.7e-16), pensieve_ctrl13 (-1.027, p_adj 5e-17)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.413, p_adj 0.0017)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.131, p_adj 1.5e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.818, p_adj 2.2e-06)


### irish4g / o3
* A1 scenario ireland_4g:train_B: 0.157 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.021, p_adj 0.021)
* B rebuffer_s worse vs robustmpc (-0.482, p_adj 0.0016), bola (-0.403, p_adj 0.0016)
* B any_stall worse vs robustmpc (-0.041, p_adj 0.019), bola (-0.054, p_adj 0.00096)
* B longest_stall_s worse vs bola (-0.621, p_adj 4.6e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.196, p_adj 2.8e-13), bba0 (-0.717, p_adj 8e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.727, p_adj 2.4e-73), hlsjs (-8.964, p_adj 1.3e-91), festive (-7.837, p_adj 3.3e-95), robustmpc (-3.580, p_adj 3.1e-55), pensieve_v12 (-2.476, p_adj 4.8e-35), pensieve_ctrl13 (-2.871, p_adj 2.1e-46)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.245, p_adj 1.4e-73), hlsjs (-0.538, p_adj 5.2e-92), festive (-0.636, p_adj 6.9e-97), robustmpc (-0.260, p_adj 6.5e-73), pensieve_v12 (-0.264, p_adj 3.4e-67), pensieve_ctrl13 (-0.278, p_adj 6.4e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.303, p_adj 3.4e-55), hlsjs (-3.888, p_adj 1.2e-85), festive (-3.817, p_adj 1.2e-85), robustmpc (-2.820, p_adj 7.5e-69), pensieve_v12 (-0.941, p_adj 3.2e-15), pensieve_ctrl13 (-1.025, p_adj 2.8e-17)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.305, p_adj 0.01)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.129, p_adj 2.1e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.776, p_adj 8.6e-06)


### irish4g / o3_z0
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.047
* A1 scenario ireland_4g:train_B: 0.141 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.023, p_adj 0.012)
* B rebuffer_s worse vs robustmpc (-0.479, p_adj 0.0022), bola (-0.399, p_adj 0.0022)
* B any_stall worse vs robustmpc (-0.041, p_adj 0.019), bola (-0.054, p_adj 0.00096)
* B longest_stall_s worse vs bola (-0.618, p_adj 6.5e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.204, p_adj 2e-14), bba0 (-0.726, p_adj 3.5e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.797, p_adj 3e-74), hlsjs (-9.034, p_adj 1.1e-91), festive (-7.907, p_adj 2.2e-95), robustmpc (-3.649, p_adj 4.3e-56), pensieve_v12 (-2.546, p_adj 4.3e-36), pensieve_ctrl13 (-2.941, p_adj 1.3e-47)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.248, p_adj 1.2e-74), hlsjs (-0.542, p_adj 5.2e-92), festive (-0.639, p_adj 6.9e-97), robustmpc (-0.263, p_adj 2.8e-73), pensieve_v12 (-0.267, p_adj 1.1e-67), pensieve_ctrl13 (-0.281, p_adj 1.4e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.349, p_adj 4.4e-56), hlsjs (-3.934, p_adj 8.7e-86), festive (-3.863, p_adj 8.7e-86), robustmpc (-2.866, p_adj 4.2e-69), pensieve_v12 (-0.986, p_adj 5.3e-16), pensieve_ctrl13 (-1.071, p_adj 4.5e-18)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.302, p_adj 0.011)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.129, p_adj 2.1e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.774, p_adj 1.1e-05)


### irish4g / o3_t2
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* A2 p1203_o46 worse vs dashjs_throughput (-0.045, p_adj 3.5e-06), dashjs_dynamic (-0.034, p_adj 0.0006)
* B any_stall worse vs robustmpc (-0.036, p_adj 0.037), bola (-0.049, p_adj 0.0038)
* B longest_stall_s worse vs bola (-0.422, p_adj 0.00016)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.311, p_adj 1.3e-20), bba0 (-0.833, p_adj 1.2e-33)
* C (trade-off) switches worse vs dashjs_throughput (-3.188, p_adj 3.8e-57), hlsjs (-8.425, p_adj 1.8e-91), festive (-7.298, p_adj 6.1e-94), robustmpc (-3.041, p_adj 1.2e-45), pensieve_v12 (-1.937, p_adj 1e-23), pensieve_ctrl13 (-2.332, p_adj 8.3e-34)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.215, p_adj 6.5e-54), hlsjs (-0.509, p_adj 1.3e-91), festive (-0.606, p_adj 1.5e-96), robustmpc (-0.230, p_adj 1.6e-61), pensieve_v12 (-0.234, p_adj 1.2e-53), pensieve_ctrl13 (-0.248, p_adj 8.4e-56)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.086, p_adj 1.6e-48), hlsjs (-3.671, p_adj 2.4e-84), festive (-3.600, p_adj 2.4e-84), robustmpc (-2.603, p_adj 7e-64), pensieve_v12 (-0.724, p_adj 2.3e-10), pensieve_ctrl13 (-0.808, p_adj 9.7e-12)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.124, p_adj 1.5e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.577, p_adj 3e-05)


### irish4g / o3_z0_t2
* A1 mean easy vs bba0: tie (+0.456, p 0.055)
* A1 per-session easy vs bba0: won 18/26, median +0.362, p 0.069
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* A2 p1203_o46 worse vs dashjs_throughput (-0.047, p_adj 2.6e-06), dashjs_dynamic (-0.036, p_adj 0.00038)
* B any_stall worse vs robustmpc (-0.036, p_adj 0.037), bola (-0.049, p_adj 0.0038)
* B longest_stall_s worse vs bola (-0.410, p_adj 0.00019)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.319, p_adj 5.1e-21), bba0 (-0.840, p_adj 8.2e-34)
* C (trade-off) switches worse vs dashjs_throughput (-3.244, p_adj 2.9e-59), hlsjs (-8.481, p_adj 1.5e-91), festive (-7.354, p_adj 4.2e-94), robustmpc (-3.097, p_adj 2.7e-47), pensieve_v12 (-1.993, p_adj 5.8e-25), pensieve_ctrl13 (-2.388, p_adj 2.1e-35)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.217, p_adj 2.4e-55), hlsjs (-0.511, p_adj 1.2e-91), festive (-0.608, p_adj 1.2e-96), robustmpc (-0.232, p_adj 2.4e-62), pensieve_v12 (-0.236, p_adj 3e-54), pensieve_ctrl13 (-0.250, p_adj 1.5e-56)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.110, p_adj 4.6e-49), hlsjs (-3.695, p_adj 1.7e-84), festive (-3.624, p_adj 1.7e-84), robustmpc (-2.627, p_adj 1e-64), pensieve_v12 (-0.747, p_adj 1.3e-10), pensieve_ctrl13 (-0.832, p_adj 3.3e-12)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.124, p_adj 1.5e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.565, p_adj 3.2e-05)


### irish4g / o5_z0_t2
* A1 mean easy vs bba0: tie (+0.456, p 0.055)
* A1 per-session easy vs bba0: won 18/26, median +0.362, p 0.069
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* A1 scenario ireland_4g:bus_A: 2.510 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.067, p_adj 4.9e-11), dashjs_dynamic (-0.056, p_adj 3e-08)
* B longest_stall_s worse vs bola (-0.321, p_adj 0.0033)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.408, p_adj 2.2e-28), bba0 (-0.929, p_adj 4.7e-35)
* C (trade-off) switches worse vs dashjs_throughput (-2.831, p_adj 5.6e-49), hlsjs (-8.068, p_adj 2.5e-91), festive (-6.941, p_adj 3.1e-92), robustmpc (-2.683, p_adj 2.1e-39), pensieve_v12 (-1.580, p_adj 9.8e-17), pensieve_ctrl13 (-1.975, p_adj 1.1e-25)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.195, p_adj 1.9e-44), hlsjs (-0.489, p_adj 3e-91), festive (-0.586, p_adj 1.1e-95), robustmpc (-0.210, p_adj 2.9e-53), pensieve_v12 (-0.214, p_adj 2e-46), pensieve_ctrl13 (-0.228, p_adj 6.8e-48)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.925, p_adj 4.4e-44), hlsjs (-3.510, p_adj 2e-83), festive (-3.439, p_adj 2.8e-83), robustmpc (-2.442, p_adj 2e-61), pensieve_v12 (-0.563, p_adj 6.5e-07), pensieve_ctrl13 (-0.647, p_adj 4.6e-08)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.108, p_adj 2.1e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.476, p_adj 0.00036)


### irish4g / bsf5
* A1 scenario ireland_4g:train_B: -0.227 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.019, p_adj 0.033)
* B rebuffer_s worse vs robustmpc (-0.598, p_adj 0.00025), bola (-0.518, p_adj 0.00025)
* B any_stall worse vs robustmpc (-0.042, p_adj 0.015), bola (-0.056, p_adj 0.00069)
* B longest_stall_s worse vs bola (-0.668, p_adj 4.3e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.184, p_adj 1.2e-11), bba0 (-0.706, p_adj 2.2e-31)
* C (trade-off) switches worse vs dashjs_throughput (-3.725, p_adj 1.3e-73), hlsjs (-8.963, p_adj 9.5e-92), festive (-7.836, p_adj 2.7e-95), robustmpc (-3.578, p_adj 5.6e-55), pensieve_v12 (-2.475, p_adj 7e-35), pensieve_ctrl13 (-2.869, p_adj 2.4e-46)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.247, p_adj 1.2e-73), hlsjs (-0.540, p_adj 5.3e-92), festive (-0.638, p_adj 6.9e-97), robustmpc (-0.262, p_adj 7.4e-73), pensieve_v12 (-0.265, p_adj 2e-67), pensieve_ctrl13 (-0.280, p_adj 4.6e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.275, p_adj 2.4e-55), hlsjs (-3.859, p_adj 3e-85), festive (-3.788, p_adj 3e-85), robustmpc (-2.792, p_adj 1.7e-68), pensieve_v12 (-0.912, p_adj 3.7e-15), pensieve_ctrl13 (-0.997, p_adj 9.7e-17)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.421, p_adj 0.0011)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.131, p_adj 1.5e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.824, p_adj 1.4e-06)


### irish4g / o3_z0_t2_bsf5
* A1 mean easy vs bba0: tie (+0.456, p 0.055)
* A1 per-session easy vs bba0: won 18/26, median +0.362, p 0.069
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* A2 p1203_o46 worse vs dashjs_throughput (-0.046, p_adj 3.9e-06), dashjs_dynamic (-0.035, p_adj 0.00064)
* B rebuffer_s worse vs robustmpc (-0.260, p_adj 0.044), bola (-0.180, p_adj 0.044)
* B any_stall worse vs robustmpc (-0.036, p_adj 0.037), bola (-0.049, p_adj 0.0038)
* B longest_stall_s worse vs bola (-0.424, p_adj 0.0001)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.314, p_adj 2.3e-20), bba0 (-0.835, p_adj 1.2e-33)
* C (trade-off) switches worse vs dashjs_throughput (-3.227, p_adj 5.1e-59), hlsjs (-8.464, p_adj 1.5e-91), festive (-7.337, p_adj 4.3e-94), robustmpc (-3.080, p_adj 5.6e-47), pensieve_v12 (-1.976, p_adj 1.5e-24), pensieve_ctrl13 (-2.371, p_adj 1.9e-35)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.217, p_adj 3.9e-55), hlsjs (-0.510, p_adj 1.2e-91), festive (-0.608, p_adj 1.2e-96), robustmpc (-0.232, p_adj 2.9e-62), pensieve_v12 (-0.236, p_adj 3.8e-54), pensieve_ctrl13 (-0.250, p_adj 1.4e-56)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.075, p_adj 2.1e-48), hlsjs (-3.659, p_adj 3.5e-84), festive (-3.588, p_adj 3.5e-84), robustmpc (-2.592, p_adj 3.5e-64), pensieve_v12 (-0.712, p_adj 5.2e-10), pensieve_ctrl13 (-0.797, p_adj 8e-12)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.124, p_adj 1.5e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.580, p_adj 1.2e-05)


### irish4g / E_o3_z0_t2
* A1 scenario ireland_4g:bus_A: 2.677 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -6.133 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.299, p_adj 0.0014)
* A2 p1203_o46 worse vs dashjs_throughput (-0.035, p_adj 0.0092)
* B rebuffer_s worse vs robustmpc (-1.932, p_adj 2e-26), bola (-1.852, p_adj 7.2e-26)
* B stall_events worse vs robustmpc (-0.475, p_adj 8.2e-28), bola (-0.417, p_adj 3.8e-23)
* B any_stall worse vs robustmpc (-0.234, p_adj 2.4e-25), bola (-0.247, p_adj 5.4e-27)
* B longest_stall_s worse vs bola (-1.522, p_adj 1e-26)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.158, p_adj 0.021)
* C (trade-off) switches worse vs dashjs_throughput (-3.039, p_adj 2.9e-48), hlsjs (-8.276, p_adj 5.3e-90), festive (-7.149, p_adj 3.4e-94), robustmpc (-2.892, p_adj 2.2e-39), pensieve_v12 (-1.788, p_adj 1e-17), pensieve_ctrl13 (-2.183, p_adj 3.3e-31)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.255, p_adj 1.4e-56), hlsjs (-0.548, p_adj 8.4e-91), festive (-0.646, p_adj 7.7e-97), robustmpc (-0.270, p_adj 1.8e-60), pensieve_v12 (-0.274, p_adj 2.2e-57), pensieve_ctrl13 (-0.288, p_adj 7.8e-61)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.951, p_adj 4e-44), hlsjs (-3.536, p_adj 5.5e-82), festive (-3.464, p_adj 5.5e-82), robustmpc (-2.468, p_adj 7.3e-62), pensieve_v12 (-0.588, p_adj 4.4e-07), pensieve_ctrl13 (-0.673, p_adj 3e-10)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-1.755, p_adj 4.3e-19)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.368, p_adj 1.5e-15)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.066, p_adj 0.00057), dashjs_dynamic (-0.192, p_adj 7.9e-18), hlsjs (-0.125, p_adj 1.6e-09), festive (-0.322, p_adj 2.2e-37), pensieve_v12 (-0.125, p_adj 2.9e-08), pensieve_ctrl13 (-0.068, p_adj 0.0014)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.678, p_adj 4e-24)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| c_rb8 | 5 | 0 | 0 | no |
| o3 | 5 | 0 | 0 | no |
| o3_z0 | 6 | 0 | 0 | no |
| o3_t2 | 5 | 0 | 0 | no |
| o3_z0_t2 | 6 | 0 | 0 | no |
| o5_z0_t2 | 10 | 0 | 0 | no |
| bsf5 | 5 | 0 | 0 | no |
| o3_z0_t2_bsf5 | 6 | 0 | 0 | no |
| E_o3_z0_t2 | 4 | 0 | 1 | no |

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
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.504 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.391, p_adj 8.7e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.938, p_adj 2.5e-34), dashjs_dynamic (-1.356, p_adj 0.00028), hlsjs (-7.284, p_adj 6.3e-42), festive (-6.010, p_adj 2.4e-44), robustmpc (-3.301, p_adj 6.4e-25), pensieve_v12 (-1.426, p_adj 2.4e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.134, p_adj 5.4e-37), hlsjs (-0.251, p_adj 1.1e-41), festive (-0.321, p_adj 8e-48), robustmpc (-0.137, p_adj 7.1e-27), pensieve_v12 (-0.075, p_adj 9.3e-17), pensieve_ctrl13 (-0.002, p_adj 0.0025)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.554, p_adj 1.5e-29), dashjs_dynamic (-0.439, p_adj 0.046), hlsjs (-3.727, p_adj 3e-39), festive (-3.602, p_adj 3e-39), robustmpc (-2.713, p_adj 2.8e-31)


### v3pool / o3
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.405, p_adj 2.6e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.820, p_adj 5.5e-34), dashjs_dynamic (-1.239, p_adj 0.00055), hlsjs (-7.166, p_adj 6.7e-42), festive (-5.893, p_adj 3.1e-44), robustmpc (-3.183, p_adj 2.1e-24), pensieve_v12 (-1.308, p_adj 2e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 9.5e-37), hlsjs (-0.248, p_adj 1.3e-41), festive (-0.318, p_adj 1.2e-47), robustmpc (-0.134, p_adj 1.9e-26), pensieve_v12 (-0.072, p_adj 6e-16)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.526, p_adj 2.9e-29), hlsjs (-3.699, p_adj 3.7e-39), festive (-3.574, p_adj 3.7e-39), robustmpc (-2.685, p_adj 3.4e-31)


### v3pool / o3_z0
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.000
* A1 scenario norway_3g:train: -1.428 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.413, p_adj 1.5e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.903, p_adj 1.5e-34), dashjs_dynamic (-1.322, p_adj 0.00027), hlsjs (-7.249, p_adj 6.2e-42), festive (-5.976, p_adj 2.4e-44), robustmpc (-3.266, p_adj 4.6e-25), pensieve_v12 (-1.391, p_adj 3.4e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.133, p_adj 7e-37), hlsjs (-0.250, p_adj 1.3e-41), festive (-0.320, p_adj 8.1e-48), robustmpc (-0.137, p_adj 1.8e-26), pensieve_v12 (-0.074, p_adj 1.3e-16), pensieve_ctrl13 (-0.001, p_adj 0.011)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.595, p_adj 7.2e-30), dashjs_dynamic (-0.481, p_adj 0.032), hlsjs (-3.768, p_adj 2.7e-39), festive (-3.644, p_adj 2.7e-39), robustmpc (-2.754, p_adj 1.3e-31)


### v3pool / o3_t2
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.439 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.095, p_adj 0.014), bba0 (-0.430, p_adj 1.4e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.637, p_adj 9.4e-32), dashjs_dynamic (-1.055, p_adj 0.0029), hlsjs (-6.983, p_adj 8.2e-42), festive (-5.709, p_adj 8.5e-44), robustmpc (-3.000, p_adj 6e-23), pensieve_v12 (-1.125, p_adj 3.2e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.124, p_adj 8.2e-34), hlsjs (-0.240, p_adj 1.6e-41), festive (-0.310, p_adj 1.4e-47), robustmpc (-0.127, p_adj 1.9e-25), pensieve_v12 (-0.064, p_adj 1.5e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.460, p_adj 2.6e-28), hlsjs (-3.633, p_adj 5.8e-39), festive (-3.509, p_adj 8.2e-39), robustmpc (-2.619, p_adj 1e-30)


### v3pool / o3_z0_t2
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* A1 scenario norway_3g:train: -1.388 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.099, p_adj 0.0062), bba0 (-0.435, p_adj 1.1e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.713, p_adj 2.2e-32), dashjs_dynamic (-1.131, p_adj 0.0016), hlsjs (-7.059, p_adj 6.1e-42), festive (-5.785, p_adj 4.6e-44), robustmpc (-3.076, p_adj 9.6e-24), pensieve_v12 (-1.201, p_adj 7.9e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.125, p_adj 5e-34), hlsjs (-0.242, p_adj 1.6e-41), festive (-0.312, p_adj 9.4e-48), robustmpc (-0.129, p_adj 1.4e-25), pensieve_v12 (-0.066, p_adj 7.2e-15)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.522, p_adj 9.6e-29), hlsjs (-3.696, p_adj 3.7e-39), festive (-3.571, p_adj 3.7e-39), robustmpc (-2.682, p_adj 3.3e-31)


### v3pool / o5_z0_t2
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.012
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.085
* A1 scenario norway_3g:tram per-session vs bola: won 42/107, median -0.029
* A1 scenario norway_3g:train: -1.432 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.890 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 11.026 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.193, p_adj 6.8e-11), bba0 (-0.529, p_adj 3.5e-19)
* C (trade-off) switches worse vs dashjs_throughput (-3.488, p_adj 9.9e-30), dashjs_dynamic (-0.907, p_adj 0.0088), hlsjs (-6.834, p_adj 7.2e-42), festive (-5.561, p_adj 2.1e-43), robustmpc (-2.851, p_adj 2.7e-21), pensieve_v12 (-0.976, p_adj 0.0002)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.108, p_adj 5.6e-29), hlsjs (-0.225, p_adj 3.3e-41), festive (-0.295, p_adj 1.9e-47), robustmpc (-0.112, p_adj 1.7e-22), pensieve_v12 (-0.049, p_adj 4.7e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.495, p_adj 8.4e-27), hlsjs (-3.668, p_adj 5.8e-39), festive (-3.543, p_adj 1.2e-38), robustmpc (-2.654, p_adj 1.1e-29)


### v3pool / bsf5
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:train: -1.504 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.389, p_adj 9.1e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.917, p_adj 4.2e-34), dashjs_dynamic (-1.336, p_adj 0.00036), hlsjs (-7.263, p_adj 7.5e-42), festive (-5.990, p_adj 2.5e-44), robustmpc (-3.280, p_adj 1.3e-24), pensieve_v12 (-1.405, p_adj 3.7e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.133, p_adj 5.5e-37), hlsjs (-0.250, p_adj 1.1e-41), festive (-0.320, p_adj 1.2e-47), robustmpc (-0.137, p_adj 1.2e-26), pensieve_v12 (-0.074, p_adj 9.5e-17), pensieve_ctrl13 (-0.001, p_adj 0.0027)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.540, p_adj 3.2e-29), hlsjs (-3.713, p_adj 3.8e-39), festive (-3.588, p_adj 3.8e-39), robustmpc (-2.699, p_adj 5.6e-31)


### v3pool / o3_z0_t2_bsf5
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* A1 scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* A1 scenario norway_3g:train: -1.388 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.438 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.097, p_adj 0.0071), bba0 (-0.433, p_adj 1.2e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.692, p_adj 4e-32), dashjs_dynamic (-1.111, p_adj 0.0021), hlsjs (-7.038, p_adj 7.3e-42), festive (-5.765, p_adj 5.7e-44), robustmpc (-3.055, p_adj 1.9e-23), pensieve_v12 (-1.180, p_adj 1.2e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.125, p_adj 5.4e-34), hlsjs (-0.241, p_adj 1.6e-41), festive (-0.311, p_adj 1.4e-47), robustmpc (-0.128, p_adj 2.5e-25), pensieve_v12 (-0.065, p_adj 7.4e-15)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.509, p_adj 2e-28), hlsjs (-3.682, p_adj 4.6e-39), festive (-3.557, p_adj 4.6e-39), robustmpc (-2.668, p_adj 6.5e-31)


### v3pool / E_o3_z0_t2
* A1 scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* A1 scenario norway_3g:train: -1.373 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 10.852 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.762 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.059, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.200, p_adj 2.7e-06)
* C (trade-off) switches worse vs dashjs_throughput (-3.519, p_adj 1.3e-28), dashjs_dynamic (-0.938, p_adj 0.0067), hlsjs (-6.865, p_adj 2.3e-40), festive (-5.592, p_adj 1.6e-42), robustmpc (-2.882, p_adj 9e-21), pensieve_v12 (-1.007, p_adj 0.00056)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.123, p_adj 6.3e-32), hlsjs (-0.240, p_adj 2.8e-41), festive (-0.310, p_adj 9.3e-48), robustmpc (-0.127, p_adj 3.2e-23), pensieve_v12 (-0.064, p_adj 2.9e-15)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.377, p_adj 1.2e-26), hlsjs (-3.550, p_adj 1.8e-38), festive (-3.426, p_adj 2.3e-38), robustmpc (-2.536, p_adj 2.6e-30)


## Overall: PASS on all three parts

* E: no (none)
* c_rb8: no (none)
* o3: no (none)
* o3_z0: no (none)
* o3_t2: no (none)
* o3_z0_t2: no (none)
* o5_z0_t2: no (none)
* bsf5: no (none)
* o3_z0_t2_bsf5: no (none)
* E_o3_z0_t2: no (none)
