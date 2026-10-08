# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d18/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| o3_t2 | 3 | 1 | 0 | no |
| ow02 | 3 | 1 | 0 | no |
| ow05 | 3 | 1 | 0 | no |
| ow1 | 4 | 1 | 0 | no |
| or2 | 7 | 2 | 0 | no |
| or2_ow05 | 7 | 2 | 0 | no |
| or3_ow05 | 10 | 2 | 0 | no |
| ow05_ff14 | 3 | 1 | 0 | no |
| ow05_ff12 | 2 | 1 | 0 | no |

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


### all / ow02
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.407 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.030, p_adj 0.00039)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.226, p_adj 2.3e-16), bba0 (-0.687, p_adj 7.8e-45)
* C (trade-off) switches worse vs dashjs_throughput (-3.331, p_adj 2.8e-85), hlsjs (-7.947, p_adj 3.3e-132), festive (-6.771, p_adj 2.7e-136), robustmpc (-3.023, p_adj 1e-65), pensieve_v12 (-1.666, p_adj 3.7e-26), pensieve_ctrl13 (-1.407, p_adj 5e-20)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.183, p_adj 4.6e-77), hlsjs (-0.418, p_adj 7.8e-131), festive (-0.506, p_adj 5.3e-143), robustmpc (-0.194, p_adj 5.6e-78), pensieve_v12 (-0.176, p_adj 5e-64), pensieve_ctrl13 (-0.161, p_adj 1.9e-48)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.174, p_adj 6.8e-73), hlsjs (-3.623, p_adj 1.2e-120), festive (-3.535, p_adj 1.2e-120), robustmpc (-2.573, p_adj 8.7e-92), pensieve_v12 (-0.460, p_adj 4.4e-07), pensieve_ctrl13 (-0.208, p_adj 0.00086)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.032, p_adj 0.021), festive (-0.086, p_adj 4.2e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.292, p_adj 0.0006), festive (-0.461, p_adj 0.00074)


### all / ow05
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.030, p_adj 0.00028)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.231, p_adj 1.8e-16), bba0 (-0.691, p_adj 7.2e-45)
* C (trade-off) switches worse vs dashjs_throughput (-3.313, p_adj 6.9e-85), hlsjs (-7.928, p_adj 3.5e-132), festive (-6.753, p_adj 2.2e-136), robustmpc (-3.005, p_adj 5.2e-66), pensieve_v12 (-1.647, p_adj 1e-25), pensieve_ctrl13 (-1.389, p_adj 1.9e-19)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.183, p_adj 1.4e-77), hlsjs (-0.418, p_adj 1e-130), festive (-0.507, p_adj 5.9e-143), robustmpc (-0.194, p_adj 6.6e-78), pensieve_v12 (-0.176, p_adj 5.5e-64), pensieve_ctrl13 (-0.162, p_adj 1.5e-48)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.166, p_adj 4.6e-73), hlsjs (-3.615, p_adj 1.7e-120), festive (-3.527, p_adj 1.7e-120), robustmpc (-2.565, p_adj 6e-92), pensieve_v12 (-0.452, p_adj 5.2e-07), pensieve_ctrl13 (-0.200, p_adj 0.0013)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.032, p_adj 0.021), festive (-0.086, p_adj 4.2e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.304, p_adj 0.00044), festive (-0.473, p_adj 0.00044)


### all / ow1
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:tram per-session vs bola: won 52/107, median -0.004
* A1 scenario norway_3g:train: -1.404 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.031, p_adj 0.00043)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.234, p_adj 1.4e-16), bba0 (-0.694, p_adj 7.3e-45)
* C (trade-off) switches worse vs dashjs_throughput (-3.287, p_adj 3.7e-84), hlsjs (-7.902, p_adj 6.4e-132), festive (-6.727, p_adj 3.4e-136), robustmpc (-2.978, p_adj 5.7e-65), pensieve_v12 (-1.621, p_adj 4.2e-25), pensieve_ctrl13 (-1.363, p_adj 6.4e-19)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.182, p_adj 7.3e-77), hlsjs (-0.417, p_adj 7.7e-131), festive (-0.506, p_adj 1.1e-142), robustmpc (-0.193, p_adj 3.8e-77), pensieve_v12 (-0.175, p_adj 1.1e-63), pensieve_ctrl13 (-0.161, p_adj 5.1e-48)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.152, p_adj 3.6e-72), hlsjs (-3.602, p_adj 2.7e-120), festive (-3.513, p_adj 5.3e-120), robustmpc (-2.552, p_adj 1.4e-91), pensieve_v12 (-0.438, p_adj 8.5e-07), pensieve_ctrl13 (-0.187, p_adj 0.0017)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.032, p_adj 0.021), festive (-0.086, p_adj 4.2e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.274, p_adj 0.00084), festive (-0.443, p_adj 0.00084)


### all / or2
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.111
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.010
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.196
* A1 scenario norway_3g:train: -1.439 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.089 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.833 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.461 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.072, p_adj 3.5e-12), dashjs_dynamic (-0.058, p_adj 4.7e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.369, p_adj 3.8e-25), bba0 (-0.830, p_adj 2.9e-56)
* C (trade-off) switches worse vs dashjs_throughput (-2.861, p_adj 4.1e-72), hlsjs (-7.477, p_adj 4.4e-133), festive (-6.301, p_adj 5.8e-137), robustmpc (-2.553, p_adj 1.9e-52), pensieve_v12 (-1.196, p_adj 8.1e-16), pensieve_ctrl13 (-0.937, p_adj 1.8e-10)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.156, p_adj 1.3e-66), hlsjs (-0.391, p_adj 2.9e-132), festive (-0.480, p_adj 1.1e-142), robustmpc (-0.167, p_adj 8.5e-69), pensieve_v12 (-0.149, p_adj 7.5e-53), pensieve_ctrl13 (-0.135, p_adj 9e-40)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.909, p_adj 6.1e-64), hlsjs (-3.358, p_adj 7.6e-122), festive (-3.270, p_adj 2e-121), robustmpc (-2.308, p_adj 1.6e-86), pensieve_v12 (-0.195, p_adj 0.0046)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.074, p_adj 2.3e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.232, p_adj 0.013), festive (-0.401, p_adj 0.007)


### all / or2_ow05
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.111
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.010
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.196
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.013 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.840 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.432 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.073, p_adj 3.3e-12), dashjs_dynamic (-0.059, p_adj 5.2e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.380, p_adj 3.2e-25), bba0 (-0.840, p_adj 1.2e-56)
* C (trade-off) switches worse vs dashjs_throughput (-2.834, p_adj 4.1e-71), hlsjs (-7.449, p_adj 4.8e-133), festive (-6.274, p_adj 4e-137), robustmpc (-2.526, p_adj 5e-52), pensieve_v12 (-1.168, p_adj 3.5e-15), pensieve_ctrl13 (-0.910, p_adj 5.5e-10)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.156, p_adj 2.6e-66), hlsjs (-0.391, p_adj 4.2e-132), festive (-0.480, p_adj 6.7e-143), robustmpc (-0.167, p_adj 1.1e-68), pensieve_v12 (-0.149, p_adj 1.3e-52), pensieve_ctrl13 (-0.134, p_adj 1.7e-39)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.889, p_adj 9.8e-63), hlsjs (-3.338, p_adj 1.5e-120), festive (-3.249, p_adj 3.3e-120), robustmpc (-2.288, p_adj 3.7e-86), pensieve_v12 (-0.174, p_adj 0.0071)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.073, p_adj 3.6e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.226, p_adj 0.018), festive (-0.395, p_adj 0.01)


### all / or3_ow05
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.116
* A1 scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.025
* A1 scenario norway_3g:metro per-session vs bola: won 7/14, median -0.007
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.012
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario norway_3g:train: -1.421 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 10.891 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.866 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.452 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.107, p_adj 3.3e-21), dashjs_dynamic (-0.093, p_adj 1.3e-14)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.516, p_adj 1.8e-36), dashjs_dynamic (-0.150, p_adj 2.1e-05), bba0 (-0.977, p_adj 1.7e-67), pensieve_ctrl13 (-0.125, p_adj 6.9e-05)
* C (trade-off) switches worse vs dashjs_throughput (-2.394, p_adj 2.5e-57), hlsjs (-7.009, p_adj 1.5e-133), festive (-5.834, p_adj 1.1e-136), robustmpc (-2.085, p_adj 4.2e-40), pensieve_v12 (-0.728, p_adj 1.1e-07), pensieve_ctrl13 (-0.470, p_adj 0.00013)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.126, p_adj 8e-52), hlsjs (-0.361, p_adj 7.3e-133), festive (-0.450, p_adj 7.1e-143), robustmpc (-0.137, p_adj 4.8e-60), pensieve_v12 (-0.119, p_adj 3.9e-42), pensieve_ctrl13 (-0.104, p_adj 1.1e-29)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.606, p_adj 4.8e-49), hlsjs (-3.056, p_adj 1.1e-117), festive (-2.967, p_adj 2.5e-117), robustmpc (-2.006, p_adj 7.7e-75)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.050, p_adj 0.0012)


### all / ow05_ff14
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.162 vs best competitor 8.808
* A2 p1203_o46 worse vs dashjs_throughput (-0.029, p_adj 0.00043)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.244, p_adj 1e-18), bba0 (-0.704, p_adj 1.2e-46)
* C (trade-off) switches worse vs dashjs_throughput (-3.342, p_adj 1.2e-86), hlsjs (-7.958, p_adj 3.3e-132), festive (-6.783, p_adj 1.8e-136), robustmpc (-3.034, p_adj 8.9e-68), pensieve_v12 (-1.677, p_adj 1.8e-26), pensieve_ctrl13 (-1.419, p_adj 4.1e-20)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.186, p_adj 4.7e-81), hlsjs (-0.421, p_adj 2.1e-131), festive (-0.510, p_adj 5.9e-143), robustmpc (-0.197, p_adj 6.4e-81), pensieve_v12 (-0.179, p_adj 5.7e-65), pensieve_ctrl13 (-0.165, p_adj 4.5e-49)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.179, p_adj 5.3e-74), hlsjs (-3.628, p_adj 4.1e-121), festive (-3.539, p_adj 5.4e-121), robustmpc (-2.578, p_adj 1.3e-92), pensieve_v12 (-0.464, p_adj 2.4e-07), pensieve_ctrl13 (-0.213, p_adj 0.00089)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.027, p_adj 0.046), festive (-0.082, p_adj 1.6e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.283, p_adj 0.00081), festive (-0.452, p_adj 0.00081)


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


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| o3_t2 | 2 | 2 | 5 | no |
| ow02 | 2 | 2 | 5 | no |
| ow05 | 2 | 2 | 5 | no |
| ow1 | 2 | 2 | 5 | no |
| or2 | 4 | 2 | 3 | no |
| or2_ow05 | 4 | 2 | 3 | no |
| or3_ow05 | 4 | 3 | 0 | no |
| ow05_ff14 | 2 | 2 | 5 | no |
| ow05_ff12 | 1 | 2 | 5 | no |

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


### irish4g / ow02
* A1 mean easy vs bba0: tie (+0.473, p 0.055)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* A2 p1203_o46 worse vs dashjs_throughput (-0.050, p_adj 1.5e-06), dashjs_dynamic (-0.038, p_adj 0.0002)
* B rebuffer_s worse vs robustmpc (-0.272, p_adj 0.025), bola (-0.192, p_adj 0.025)
* B any_stall worse vs robustmpc (-0.056, p_adj 0.0019), bola (-0.069, p_adj 7.6e-05)
* B longest_stall_s worse vs bola (-0.435, p_adj 7.3e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.296, p_adj 9.2e-18), bba0 (-0.817, p_adj 4.1e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.212, p_adj 2.4e-56), hlsjs (-8.449, p_adj 5.5e-91), festive (-7.322, p_adj 5.3e-94), robustmpc (-3.064, p_adj 1.6e-45), pensieve_v12 (-1.961, p_adj 6.3e-24), pensieve_ctrl13 (-2.356, p_adj 7.9e-35)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.213, p_adj 6.3e-52), hlsjs (-0.507, p_adj 4.2e-91), festive (-0.604, p_adj 8.3e-97), robustmpc (-0.228, p_adj 6.1e-59), pensieve_v12 (-0.232, p_adj 1.3e-53), pensieve_ctrl13 (-0.246, p_adj 2.1e-56)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.059, p_adj 9.8e-47), hlsjs (-3.644, p_adj 7.5e-84), festive (-3.573, p_adj 7.5e-84), robustmpc (-2.576, p_adj 1.8e-63), pensieve_v12 (-0.697, p_adj 1e-09), pensieve_ctrl13 (-0.781, p_adj 2.3e-11)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.094, p_adj 0.044)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.144, p_adj 9e-13)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.590, p_adj 1.5e-05)


### irish4g / ow05
* A1 mean easy vs bba0: tie (+0.473, p 0.055)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* A2 p1203_o46 worse vs dashjs_throughput (-0.051, p_adj 9.2e-07), dashjs_dynamic (-0.040, p_adj 0.00011)
* B rebuffer_s worse vs robustmpc (-0.286, p_adj 0.021), bola (-0.206, p_adj 0.021)
* B any_stall worse vs robustmpc (-0.056, p_adj 0.0019), bola (-0.069, p_adj 7.6e-05)
* B longest_stall_s worse vs bola (-0.452, p_adj 5.3e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.304, p_adj 7.7e-18), bba0 (-0.825, p_adj 3.9e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.208, p_adj 3.3e-56), hlsjs (-8.446, p_adj 5.9e-91), festive (-7.319, p_adj 4.6e-94), robustmpc (-3.061, p_adj 7.1e-46), pensieve_v12 (-1.958, p_adj 9.1e-24), pensieve_ctrl13 (-2.353, p_adj 1.5e-34)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.214, p_adj 6.8e-52), hlsjs (-0.507, p_adj 5.6e-91), festive (-0.604, p_adj 8.1e-97), robustmpc (-0.228, p_adj 4.8e-59), pensieve_v12 (-0.232, p_adj 1.2e-53), pensieve_ctrl13 (-0.246, p_adj 1.3e-56)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.058, p_adj 7.1e-47), hlsjs (-3.642, p_adj 1.1e-83), festive (-3.571, p_adj 1.1e-83), robustmpc (-2.575, p_adj 1.3e-63), pensieve_v12 (-0.695, p_adj 1e-09), pensieve_ctrl13 (-0.780, p_adj 3.1e-11)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.109, p_adj 0.043)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.144, p_adj 9e-13)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.608, p_adj 6.5e-06)


### irish4g / ow1
* A1 mean easy vs bba0: tie (+0.473, p 0.055)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* A2 p1203_o46 worse vs dashjs_throughput (-0.052, p_adj 1.6e-06), dashjs_dynamic (-0.041, p_adj 0.00019)
* B rebuffer_s worse vs robustmpc (-0.186, p_adj 0.032), bola (-0.106, p_adj 0.032)
* B any_stall worse vs robustmpc (-0.056, p_adj 0.0019), bola (-0.069, p_adj 7.6e-05)
* B longest_stall_s worse vs bola (-0.409, p_adj 0.00014)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.308, p_adj 7.5e-18), bba0 (-0.829, p_adj 3.9e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.181, p_adj 1.2e-55), hlsjs (-8.419, p_adj 8e-91), festive (-7.292, p_adj 7.6e-94), robustmpc (-3.034, p_adj 5.4e-45), pensieve_v12 (-1.931, p_adj 3.3e-23), pensieve_ctrl13 (-2.325, p_adj 7.4e-34)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.213, p_adj 1.4e-51), hlsjs (-0.506, p_adj 4.2e-91), festive (-0.603, p_adj 1.1e-96), robustmpc (-0.227, p_adj 2.8e-58), pensieve_v12 (-0.231, p_adj 3.4e-53), pensieve_ctrl13 (-0.245, p_adj 3.4e-56)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.044, p_adj 3.7e-46), hlsjs (-3.629, p_adj 2.1e-83), festive (-3.558, p_adj 2.1e-83), robustmpc (-2.561, p_adj 2.7e-63), pensieve_v12 (-0.681, p_adj 2.2e-09), pensieve_ctrl13 (-0.766, p_adj 4e-11)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.009, p_adj 0.049)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.144, p_adj 9e-13)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.565, p_adj 1.5e-05)


### irish4g / or2
* A1 mean easy vs bba0: tie (+0.473, p 0.055)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.196
* A1 scenario ireland_4g:bus_A: 2.461 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.104, p_adj 1.1e-16), dashjs_dynamic (-0.093, p_adj 4.9e-13)
* B any_stall worse vs robustmpc (-0.041, p_adj 0.022), bola (-0.054, p_adj 0.0019)
* B longest_stall_s worse vs bola (-0.350, p_adj 0.0039)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.471, p_adj 1.6e-25), bba0 (-0.992, p_adj 7e-40)
* C (trade-off) switches worse vs dashjs_throughput (-2.510, p_adj 3.7e-42), hlsjs (-7.747, p_adj 5.6e-91), festive (-6.620, p_adj 1.8e-93), robustmpc (-2.363, p_adj 6e-31), pensieve_v12 (-1.259, p_adj 2.6e-12), pensieve_ctrl13 (-1.654, p_adj 5.5e-19)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.174, p_adj 1.4e-41), hlsjs (-0.467, p_adj 3.3e-91), festive (-0.564, p_adj 1.2e-96), robustmpc (-0.188, p_adj 1.6e-48), pensieve_v12 (-0.192, p_adj 1.7e-42), pensieve_ctrl13 (-0.206, p_adj 4.1e-46)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.683, p_adj 9.3e-38), hlsjs (-3.268, p_adj 1.2e-83), festive (-3.197, p_adj 1.2e-83), robustmpc (-2.200, p_adj 2.1e-57), pensieve_v12 (-0.320, p_adj 0.00032), pensieve_ctrl13 (-0.405, p_adj 9.6e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.129, p_adj 1.7e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.505, p_adj 0.00023)


### irish4g / or2_ow05
* A1 mean easy vs bba0: tie (+0.473, p 0.055)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.196
* A1 scenario ireland_4g:bus_A: 2.432 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.107, p_adj 9.7e-17), dashjs_dynamic (-0.096, p_adj 6.1e-13)
* B any_stall worse vs robustmpc (-0.039, p_adj 0.029), bola (-0.053, p_adj 0.0029)
* B longest_stall_s worse vs bola (-0.341, p_adj 0.0055)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.487, p_adj 1.6e-25), bba0 (-1.008, p_adj 3.2e-40), pensieve_ctrl13 (-0.002, p_adj 0.0016)
* C (trade-off) switches worse vs dashjs_throughput (-2.503, p_adj 9.6e-42), hlsjs (-7.741, p_adj 4.1e-91), festive (-6.614, p_adj 8.9e-94), robustmpc (-2.356, p_adj 6e-31), pensieve_v12 (-1.253, p_adj 4e-12), pensieve_ctrl13 (-1.647, p_adj 7.9e-19)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.173, p_adj 3.9e-41), hlsjs (-0.466, p_adj 4.7e-91), festive (-0.563, p_adj 9.3e-97), robustmpc (-0.188, p_adj 1.4e-48), pensieve_v12 (-0.191, p_adj 3.2e-42), pensieve_ctrl13 (-0.205, p_adj 5.3e-46)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.668, p_adj 8.2e-37), hlsjs (-3.253, p_adj 1.1e-82), festive (-3.181, p_adj 1.1e-82), robustmpc (-2.185, p_adj 2.1e-57), pensieve_v12 (-0.305, p_adj 0.00046), pensieve_ctrl13 (-0.390, p_adj 0.00019)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.127, p_adj 3.4e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.496, p_adj 0.00038)


### irish4g / or3_ow05
* A1 mean easy vs bba0: tie (+0.393, p 0.13)
* A1 per-session easy vs bba0: won 18/26, median +0.265, p 0.14
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* A1 scenario ireland_4g:bus_A: 2.452 vs best competitor 2.701
* A2 p1203_o46 worse vs dashjs_throughput (-0.145, p_adj 1.9e-25), bola (-0.070, p_adj 0.039), dashjs_dynamic (-0.134, p_adj 5.1e-21)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.653, p_adj 2.8e-34), dashjs_dynamic (-0.234, p_adj 9e-07), bba0 (-1.174, p_adj 8.9e-48)
* C (trade-off) switches worse vs dashjs_throughput (-1.936, p_adj 4.5e-30), hlsjs (-7.173, p_adj 1.7e-91), festive (-6.046, p_adj 2.3e-93), robustmpc (-1.788, p_adj 9.2e-21), pensieve_v12 (-0.685, p_adj 3.2e-05), pensieve_ctrl13 (-1.080, p_adj 2.7e-10)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.134, p_adj 1.2e-30), hlsjs (-0.427, p_adj 1.6e-91), festive (-0.525, p_adj 9.5e-97), robustmpc (-0.149, p_adj 3.7e-40), pensieve_v12 (-0.152, p_adj 3.5e-33), pensieve_ctrl13 (-0.167, p_adj 4.7e-36)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.308, p_adj 5.4e-26), hlsjs (-2.893, p_adj 5.8e-80), festive (-2.822, p_adj 8.4e-80), robustmpc (-1.825, p_adj 8.5e-47)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.095, p_adj 1.1e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.340, p_adj 0.011)


### irish4g / ow05_ff14
* A1 mean easy vs bba0: tie (+0.452, p 0.053)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.067
* A2 p1203_o46 worse vs dashjs_throughput (-0.048, p_adj 2e-06), dashjs_dynamic (-0.037, p_adj 0.00027)
* B rebuffer_s worse vs robustmpc (-0.278, p_adj 0.029), bola (-0.199, p_adj 0.029)
* B any_stall worse vs robustmpc (-0.049, p_adj 0.0064), bola (-0.063, p_adj 0.00029)
* B longest_stall_s worse vs bola (-0.444, p_adj 8.9e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.315, p_adj 1e-19), bba0 (-0.837, p_adj 3.4e-33)
* C (trade-off) switches worse vs dashjs_throughput (-3.236, p_adj 1.6e-57), hlsjs (-8.473, p_adj 8.5e-91), festive (-7.346, p_adj 4e-94), robustmpc (-3.088, p_adj 1.9e-47), pensieve_v12 (-1.985, p_adj 2.3e-24), pensieve_ctrl13 (-2.380, p_adj 3.6e-35)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.216, p_adj 1.6e-54), hlsjs (-0.510, p_adj 1.8e-91), festive (-0.607, p_adj 8.2e-97), robustmpc (-0.231, p_adj 4.1e-61), pensieve_v12 (-0.235, p_adj 1.6e-54), pensieve_ctrl13 (-0.249, p_adj 5.1e-57)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.066, p_adj 1e-47), hlsjs (-3.651, p_adj 3e-84), festive (-3.580, p_adj 3e-84), robustmpc (-2.583, p_adj 2.9e-64), pensieve_v12 (-0.703, p_adj 3.7e-10), pensieve_ctrl13 (-0.788, p_adj 2.2e-11)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.137, p_adj 5.2e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.600, p_adj 1.1e-05)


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


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| o3_t2 | 5 | 0 | 0 | no |
| ow02 | 5 | 0 | 0 | no |
| ow05 | 5 | 0 | 0 | no |
| ow1 | 6 | 0 | 0 | no |
| or2 | 7 | 0 | 0 | no |
| or2_ow05 | 7 | 0 | 0 | no |
| or3_ow05 | 10 | 0 | 0 | no |
| ow05_ff14 | 5 | 0 | 0 | no |
| ow05_ff12 | 3 | 0 | 0 | no |

### v3pool / E
* A1 scenario norway_3g:train: -1.478 vs best competitor -1.244
* A1 scenario belgium_4g:train: 8.762 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.083, p_adj 0.0011), pensieve_ctrl13 (-0.052, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.130, p_adj 7.2e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.713, p_adj 2.7e-30), dashjs_dynamic (-1.131, p_adj 0.0022), hlsjs (-7.059, p_adj 2.3e-40), festive (-5.785, p_adj 6.8e-43), robustmpc (-3.076, p_adj 1.6e-21), pensieve_v12 (-1.201, p_adj 4.6e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 3.5e-34), hlsjs (-0.248, p_adj 2e-41), festive (-0.318, p_adj 8e-48), robustmpc (-0.135, p_adj 1.4e-24), pensieve_v12 (-0.072, p_adj 9.3e-17)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.405, p_adj 1.4e-27), hlsjs (-3.578, p_adj 1.5e-38), festive (-3.453, p_adj 1.8e-38), robustmpc (-2.564, p_adj 1.6e-30)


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


### v3pool / ow02
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.407 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.420, p_adj 1.8e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.574, p_adj 2.8e-30), dashjs_dynamic (-0.993, p_adj 0.0035), hlsjs (-6.920, p_adj 4e-41), festive (-5.647, p_adj 6.9e-43), robustmpc (-2.938, p_adj 1.2e-21), pensieve_v12 (-1.062, p_adj 0.00015)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.120, p_adj 2.8e-33), hlsjs (-0.237, p_adj 2.2e-41), festive (-0.307, p_adj 1.5e-47), robustmpc (-0.124, p_adj 2.3e-22), pensieve_v12 (-0.061, p_adj 2.1e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.408, p_adj 1.3e-27), hlsjs (-3.581, p_adj 2.3e-38), festive (-3.457, p_adj 3e-38), robustmpc (-2.567, p_adj 8.4e-30)


### v3pool / ow05
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.418, p_adj 1.7e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.526, p_adj 5.3e-30), dashjs_dynamic (-0.945, p_adj 0.0049), hlsjs (-6.872, p_adj 4e-41), festive (-5.599, p_adj 7.5e-43), robustmpc (-2.889, p_adj 1.4e-21), pensieve_v12 (-1.014, p_adj 0.00024)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.121, p_adj 5.1e-34), hlsjs (-0.238, p_adj 2.2e-41), festive (-0.308, p_adj 1.5e-47), robustmpc (-0.124, p_adj 2.5e-22), pensieve_v12 (-0.062, p_adj 2.7e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.388, p_adj 1.1e-27), hlsjs (-3.561, p_adj 2.3e-38), festive (-3.436, p_adj 3e-38), robustmpc (-2.547, p_adj 8.8e-30)


### v3pool / ow1
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:tram per-session vs bola: won 52/107, median -0.004
* A1 scenario norway_3g:train: -1.404 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.257 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.083, p_adj 0.047), bba0 (-0.418, p_adj 1.7e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.502, p_adj 7.2e-30), dashjs_dynamic (-0.920, p_adj 0.0062), hlsjs (-6.848, p_adj 4.7e-41), festive (-5.574, p_adj 5.5e-43), robustmpc (-2.865, p_adj 2.2e-21), pensieve_v12 (-0.990, p_adj 0.00031)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.120, p_adj 1.8e-33), hlsjs (-0.237, p_adj 2.2e-41), festive (-0.307, p_adj 1.4e-47), robustmpc (-0.123, p_adj 2e-22), pensieve_v12 (-0.061, p_adj 3.4e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.374, p_adj 1.7e-27), hlsjs (-3.547, p_adj 2.2e-38), festive (-3.422, p_adj 4.2e-38), robustmpc (-2.533, p_adj 1e-29)


### v3pool / or2
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.111
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.010
* A1 scenario norway_3g:train: -1.439 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.089 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.833 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.161, p_adj 0.0088), bba0 (-0.497, p_adj 2.5e-20)
* C (trade-off) switches worse vs dashjs_throughput (-3.578, p_adj 1.2e-31), dashjs_dynamic (-0.997, p_adj 0.005), hlsjs (-6.924, p_adj 2.2e-42), festive (-5.651, p_adj 1.8e-44), robustmpc (-2.941, p_adj 8.1e-23), pensieve_v12 (-1.066, p_adj 6.7e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.121, p_adj 1.5e-33), hlsjs (-0.237, p_adj 4.5e-43), festive (-0.307, p_adj 1.4e-47), robustmpc (-0.124, p_adj 9.8e-25), pensieve_v12 (-0.061, p_adj 1.3e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.370, p_adj 1.2e-27), hlsjs (-3.543, p_adj 1.8e-39), festive (-3.419, p_adj 2.8e-39), robustmpc (-2.529, p_adj 2.4e-30)


### v3pool / or2_ow05
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.111
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.010
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.013 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.840 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.161, p_adj 0.0058), bba0 (-0.497, p_adj 1.8e-20)
* C (trade-off) switches worse vs dashjs_throughput (-3.509, p_adj 5.7e-31), dashjs_dynamic (-0.927, p_adj 0.0079), hlsjs (-6.855, p_adj 3.3e-42), festive (-5.581, p_adj 3.7e-44), robustmpc (-2.872, p_adj 2e-22), pensieve_v12 (-0.997, p_adj 0.00018)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.122, p_adj 4.7e-34), hlsjs (-0.239, p_adj 4.5e-43), festive (-0.309, p_adj 1.5e-47), robustmpc (-0.125, p_adj 1.7e-24), pensieve_v12 (-0.062, p_adj 2.7e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.339, p_adj 1.7e-27), hlsjs (-3.512, p_adj 3.4e-39), festive (-3.388, p_adj 4.6e-39), robustmpc (-2.498, p_adj 5.9e-30)


### v3pool / or3_ow05
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.116
* A1 scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.025
* A1 scenario norway_3g:metro per-session vs bola: won 7/14, median -0.007
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.012
* A1 scenario norway_3g:train: -1.421 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 10.891 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.866 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.238, p_adj 1.1e-05), bba0 (-0.574, p_adj 4.2e-24), pensieve_v12 (-0.019, p_adj 9.3e-13), pensieve_ctrl13 (-0.035, p_adj 6.2e-11)
* C (trade-off) switches worse vs dashjs_throughput (-3.329, p_adj 3.6e-29), dashjs_dynamic (-0.747, p_adj 0.024), hlsjs (-6.675, p_adj 1.8e-42), festive (-5.401, p_adj 3.3e-44), robustmpc (-2.692, p_adj 3.3e-21), pensieve_v12 (-0.817, p_adj 0.00091)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.110, p_adj 7.7e-30), hlsjs (-0.227, p_adj 3.2e-43), festive (-0.297, p_adj 1.5e-47), robustmpc (-0.113, p_adj 2.1e-25), pensieve_v12 (-0.050, p_adj 1.2e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.215, p_adj 6e-25), hlsjs (-3.388, p_adj 4.8e-39), festive (-3.263, p_adj 6.7e-39), robustmpc (-2.374, p_adj 6.4e-29)


### v3pool / ow05_ff14
* A1 mean easy vs hlsjs: tie (+1.455, p 0.052)
* A1 mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.162 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.098, p_adj 0.029), bba0 (-0.433, p_adj 3.4e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.561, p_adj 2e-30), dashjs_dynamic (-0.979, p_adj 0.0037), hlsjs (-6.907, p_adj 3.2e-41), festive (-5.633, p_adj 7.9e-43), robustmpc (-2.924, p_adj 8.3e-22), pensieve_v12 (-1.048, p_adj 0.00017)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.124, p_adj 2.3e-34), hlsjs (-0.241, p_adj 2.2e-41), festive (-0.311, p_adj 1.5e-47), robustmpc (-0.128, p_adj 4.7e-23), pensieve_v12 (-0.065, p_adj 2.1e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.408, p_adj 8.8e-28), hlsjs (-3.581, p_adj 2.3e-38), festive (-3.457, p_adj 3e-38), robustmpc (-2.567, p_adj 7.6e-30)


### v3pool / ow05_ff12
* A1 mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs bba0 (-0.407, p_adj 2.6e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.478, p_adj 3.9e-29), dashjs_dynamic (-0.896, p_adj 0.0066), hlsjs (-6.824, p_adj 1.2e-40), festive (-5.550, p_adj 3.8e-42), robustmpc (-2.841, p_adj 5.7e-21), pensieve_v12 (-0.965, p_adj 0.00043)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.118, p_adj 3.9e-33), hlsjs (-0.235, p_adj 3.3e-41), festive (-0.305, p_adj 2.2e-47), robustmpc (-0.121, p_adj 3.9e-22), pensieve_v12 (-0.058, p_adj 4.1e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.363, p_adj 2.6e-27), hlsjs (-3.536, p_adj 3.3e-38), festive (-3.412, p_adj 4.4e-38), robustmpc (-2.522, p_adj 1.8e-29)


## Overall: PASS on all three parts

* E: no (none)
* o3_t2: no (none)
* ow02: no (none)
* ow05: no (none)
* ow1: no (none)
* or2: no (none)
* or2_ow05: no (none)
* or3_ow05: no (none)
* ow05_ff14: no (none)
* ow05_ff12: no (none)
