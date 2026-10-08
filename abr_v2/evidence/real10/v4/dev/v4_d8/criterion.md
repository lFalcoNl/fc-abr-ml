# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d8/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| ab4 | 4 | 1 | 6 | no |
| open | 30 | 4 | 0 | no |
| rl | 31 | 4 | 0 | no |
| rl_ab4 | 32 | 4 | 0 | no |
| rl_ab6 | 36 | 4 | 0 | no |
| rl_ab8 | 40 | 5 | 1 | no |
| rl_ev48 | 52 | 8 | 0 | no |
| rl_ad3 | 32 | 4 | 0 | no |
| rl_ab6_ev48 | 54 | 8 | 0 | no |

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
* A1 scenario belgium_4g:train: 8.711 vs best competitor 8.808
* A1 scenario ireland_4g:train_B: -0.225 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.190 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.046, p_adj 6.2e-16)
* B rebuffer_s worse vs robustmpc (-1.525, p_adj 1.5e-23)
* B stall_events worse vs robustmpc (-0.243, p_adj 6.5e-20)
* B any_stall worse vs robustmpc (-0.180, p_adj 1.4e-23), pensieve_v12 (-0.126, p_adj 1.2e-13), pensieve_ctrl13 (-0.077, p_adj 1.3e-06)
* B longest_stall_s worse vs robustmpc (-0.558, p_adj 5.3e-06)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.213, p_adj 8.7e-12)
* C (trade-off) switches worse vs dashjs_throughput (-3.493, p_adj 1.4e-91), hlsjs (-8.108, p_adj 3.4e-130), festive (-6.933, p_adj 9.5e-138), robustmpc (-3.184, p_adj 3.1e-67), pensieve_v12 (-1.827, p_adj 5.6e-29), pensieve_ctrl13 (-1.569, p_adj 1.6e-24)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.221, p_adj 1.7e-100), hlsjs (-0.456, p_adj 1.1e-130), festive (-0.544, p_adj 5.4e-144), robustmpc (-0.232, p_adj 9.6e-92), pensieve_v12 (-0.214, p_adj 7.3e-80), pensieve_ctrl13 (-0.199, p_adj 5.1e-66)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.201, p_adj 9.9e-78), hlsjs (-3.651, p_adj 1.1e-120), festive (-3.562, p_adj 2.2e-120), robustmpc (-2.601, p_adj 3.7e-95), pensieve_v12 (-0.487, p_adj 6.9e-08), pensieve_ctrl13 (-0.235, p_adj 0.00015)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-1.358, p_adj 2.9e-21), festive (-1.255, p_adj 2.9e-14)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.177, p_adj 4.7e-13), festive (-0.104, p_adj 4.3e-07)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.056, p_adj 0.00014), bola (-0.188, p_adj 5.6e-27), dashjs_dynamic (-0.148, p_adj 1.4e-18), hlsjs (-0.083, p_adj 2.3e-06), festive (-0.242, p_adj 3.3e-36)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-1.183, p_adj 2.1e-24), festive (-1.352, p_adj 2.2e-18)


### all / open
* A1 mean hard vs bola: tie (+0.367, p 0.08)
* A1 per-session hard vs bola: won 162/335, median -0.066, p 0.0001
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* A1 scenario norway_3g:train per-session vs bola: won 9/19, median -0.092
* A1 scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 9/21, median -0.045
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.245
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.149
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 4/14, median -0.047
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 2/14, median -0.112
* A1 scenario norway_3g:tram per-session vs bola: won 27/107, median -0.163
* A1 scenario norway_3g:tram per-session vs festive: won 33/107, median -0.098
* A1 scenario norway_3g:tram per-session vs robustmpc: won 49/107, median -0.031
* A1 scenario norway_3g:tram per-session vs pensieve_v12: won 43/107, median -0.008
* A1 scenario norway_3g:tram per-session vs pensieve_ctrl13: won 31/107, median -0.029
* A1 scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.508
* A1 scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.388
* A1 scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.147
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 18/50, median -0.131
* A1 scenario norway_3g:metro: -5.945 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.183 vs best competitor 0.588
* A1 scenario belgium_4g:train: 8.131 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.958 vs best competitor -0.926
* A1 scenario ireland_4g:bus_A: 2.454 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.498 vs best competitor 1.853
* A1 scenario ireland_4g:train_A: -5.395 vs best competitor -5.340
* A2 log_qoe worse vs dashjs_throughput (-0.045, p_adj 1.2e-10), bola (-0.066, p_adj 8e-05)
* A2 p1203_o46 worse vs dashjs_throughput (-0.065, p_adj 1.5e-22), dashjs_dynamic (-0.051, p_adj 3.9e-18)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.221, p_adj 8.6e-37), bba0 (-0.682, p_adj 7.7e-43)
* C (trade-off) switches worse vs dashjs_throughput (-2.532, p_adj 1.8e-70), hlsjs (-7.148, p_adj 1.4e-129), festive (-5.973, p_adj 4.6e-133), robustmpc (-2.224, p_adj 1.8e-46), pensieve_v12 (-0.867, p_adj 2e-08), pensieve_ctrl13 (-0.609, p_adj 4.5e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.145, p_adj 3e-59), hlsjs (-0.380, p_adj 3.7e-130), festive (-0.468, p_adj 4.3e-137), robustmpc (-0.156, p_adj 1.5e-58), pensieve_v12 (-0.138, p_adj 1.4e-47), pensieve_ctrl13 (-0.123, p_adj 3e-34)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.352, p_adj 5.1e-48), hlsjs (-2.801, p_adj 1.8e-117), festive (-2.712, p_adj 3.5e-115), robustmpc (-1.751, p_adj 2e-69)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.055, p_adj 0.0016)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.414, p_adj 0.005), festive (-0.583, p_adj 0.0069)


### all / rl
* A1 mean hard vs bola: tie (+0.330, p 0.11)
* A1 per-session hard vs bola: won 159/335, median -0.075, p 0.00055
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* A1 scenario norway_3g:train per-session vs festive: won 8/19, median -0.073
* A1 scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.182
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.071
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* A1 scenario norway_3g:tram per-session vs bola: won 26/107, median -0.090
* A1 scenario norway_3g:tram per-session vs festive: won 43/107, median -0.037
* A1 scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.002
* A1 scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.508
* A1 scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* A1 scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.115
* A1 scenario norway_3g:train: -1.371 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.024 vs best competitor -2.003
* A1 scenario norway_3g:metro: -6.001 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.191 vs best competitor 0.588
* A1 scenario belgium_4g:train: 8.131 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.966 vs best competitor -0.926
* A1 scenario ireland_4g:bus_A: 2.455 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.508 vs best competitor 1.853
* A1 scenario ireland_4g:train_A: -5.403 vs best competitor -5.340
* A2 log_qoe worse vs dashjs_throughput (-0.022, p_adj 4.4e-06), bola (-0.042, p_adj 0.026)
* A2 p1203_o46 worse vs dashjs_throughput (-0.068, p_adj 1.6e-24), dashjs_dynamic (-0.053, p_adj 7e-20)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.196, p_adj 8.7e-33), bba0 (-0.656, p_adj 7e-41)
* C (trade-off) switches worse vs dashjs_throughput (-3.596, p_adj 4.3e-102), hlsjs (-8.212, p_adj 2.8e-132), festive (-7.036, p_adj 1.8e-140), robustmpc (-3.288, p_adj 1.5e-76), pensieve_v12 (-1.931, p_adj 1e-34), pensieve_ctrl13 (-1.672, p_adj 2.2e-29)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.156, p_adj 5.1e-79), hlsjs (-0.391, p_adj 2.7e-132), festive (-0.480, p_adj 5.8e-144), robustmpc (-0.167, p_adj 8.3e-78), pensieve_v12 (-0.149, p_adj 2.1e-64), pensieve_ctrl13 (-0.134, p_adj 2.7e-46)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.934, p_adj 4.6e-69), hlsjs (-3.383, p_adj 9.6e-122), festive (-3.295, p_adj 2.2e-121), robustmpc (-2.333, p_adj 2.7e-90), pensieve_v12 (-0.220, p_adj 0.0086)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.076, p_adj 4.3e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.444, p_adj 0.00068), festive (-0.612, p_adj 0.0019)


### all / rl_ab4
* A1 mean hard vs bola: tie (+0.285, p 0.17)
* A1 per-session hard vs bola: won 157/335, median -0.102, p 0.0035
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* A1 scenario norway_3g:train per-session vs festive: won 8/19, median -0.073
* A1 scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.182
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.073
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* A1 scenario norway_3g:tram per-session vs bola: won 26/107, median -0.090
* A1 scenario norway_3g:tram per-session vs festive: won 43/107, median -0.037
* A1 scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.002
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.223
* A1 scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* A1 scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.125
* A1 scenario norway_3g:train: -1.373 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.023 vs best competitor -2.003
* A1 scenario norway_3g:metro: -6.002 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.191 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.412 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.080 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.966 vs best competitor -0.926
* A1 scenario ireland_4g:bus_A: 2.556 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.508 vs best competitor 1.853
* A1 scenario ireland_4g:train_A: -5.425 vs best competitor -5.340
* A2 log_qoe worse vs dashjs_throughput (-0.025, p_adj 4.9e-09), bola (-0.045, p_adj 0.0012)
* A2 p1203_o46 worse vs dashjs_throughput (-0.084, p_adj 1.3e-28), dashjs_dynamic (-0.070, p_adj 5.9e-24)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.339, p_adj 9.3e-47), bba0 (-0.799, p_adj 9e-52)
* C (trade-off) switches worse vs dashjs_throughput (-3.327, p_adj 1.2e-93), hlsjs (-7.942, p_adj 2.8e-132), festive (-6.767, p_adj 1e-140), robustmpc (-3.018, p_adj 2.9e-69), pensieve_v12 (-1.661, p_adj 6.7e-27), pensieve_ctrl13 (-1.403, p_adj 1.4e-22)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.132, p_adj 5.5e-64), hlsjs (-0.367, p_adj 3.1e-132), festive (-0.456, p_adj 5.9e-144), robustmpc (-0.143, p_adj 2.3e-71), pensieve_v12 (-0.125, p_adj 1.7e-51), pensieve_ctrl13 (-0.110, p_adj 2.2e-35)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.795, p_adj 6.8e-64), hlsjs (-3.245, p_adj 1.2e-121), festive (-3.156, p_adj 1.8e-121), robustmpc (-2.195, p_adj 8.1e-86)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.076, p_adj 4.3e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.274, p_adj 0.0067), festive (-0.443, p_adj 0.012)


### all / rl_ab6
* A1 mean easy vs bba0: tie (+0.409, p 0.052)
* A1 mean hard vs bola: tie (+0.252, p 0.22)
* A1 per-session hard vs bola: won 156/335, median -0.105, p 0.023
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.016
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* A1 scenario norway_3g:train per-session vs festive: won 9/19, median -0.033
* A1 scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.180
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.073
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* A1 scenario norway_3g:tram per-session vs bola: won 26/107, median -0.086
* A1 scenario norway_3g:tram per-session vs festive: won 44/107, median -0.029
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.155
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.223
* A1 scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* A1 scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.125
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.108
* A1 scenario norway_3g:bus: 0.260 vs best competitor 0.274
* A1 scenario norway_3g:train: -1.267 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.030 vs best competitor -2.003
* A1 scenario norway_3g:metro: -6.001 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.191 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.412 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.107 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.956 vs best competitor -0.926
* A1 scenario ireland_4g:pedestrian_B: 9.143 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.544 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.509 vs best competitor 1.853
* A1 scenario ireland_4g:train_A: -5.389 vs best competitor -5.340
* A2 log_qoe worse vs dashjs_throughput (-0.034, p_adj 4.3e-12), bola (-0.054, p_adj 4.5e-05)
* A2 p1203_o46 worse vs dashjs_throughput (-0.091, p_adj 1.3e-31), dashjs_dynamic (-0.077, p_adj 1e-29)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.455, p_adj 2.7e-66), dashjs_dynamic (-0.089, p_adj 3.2e-12), bba0 (-0.916, p_adj 5.1e-65), pensieve_ctrl13 (-0.064, p_adj 0.0022)
* C (trade-off) switches worse vs dashjs_throughput (-3.141, p_adj 3.6e-87), hlsjs (-7.757, p_adj 3.6e-132), festive (-6.581, p_adj 2.3e-140), robustmpc (-2.833, p_adj 4.2e-64), pensieve_v12 (-1.476, p_adj 8.6e-22), pensieve_ctrl13 (-1.217, p_adj 7.9e-18)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.120, p_adj 7.6e-56), hlsjs (-0.355, p_adj 3.4e-132), festive (-0.443, p_adj 7.5e-144), robustmpc (-0.131, p_adj 4.5e-65), pensieve_v12 (-0.112, p_adj 3.3e-45), pensieve_ctrl13 (-0.098, p_adj 2.9e-30)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.685, p_adj 3.9e-58), hlsjs (-3.134, p_adj 3.5e-121), festive (-3.046, p_adj 1.2e-120), robustmpc (-2.084, p_adj 2.4e-81)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.050, p_adj 0.0019)


### all / rl_ab8
* A1 mean easy vs bba0: tie (+0.187, p 0.41)
* A1 per-session easy vs bba0: won 26/37, median +0.265, p 0.26
* A1 mean hard vs bola: tie (+0.177, p 0.39)
* A1 per-session hard vs bola: won 144/335, median -0.143, p 0.17
* A1 mean hard vs robustmpc: tie (+0.357, p 0.073)
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.036
* A1 scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.172
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.016
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* A1 scenario norway_3g:train per-session vs festive: won 9/19, median -0.033
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.051
* A1 scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.071
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.180
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.076
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 6/14, median -0.005
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.061
* A1 scenario norway_3g:tram per-session vs bola: won 25/107, median -0.082
* A1 scenario norway_3g:tram per-session vs festive: won 43/107, median -0.029
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.869
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.230
* A1 scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* A1 scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.133
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 20/50, median -0.094
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.108
* A1 scenario ireland_4g:train_A per-session vs bola: won 18/42, median -0.072
* A1 scenario norway_3g:bus: 0.260 vs best competitor 0.274
* A1 scenario norway_3g:train: -1.263 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.032 vs best competitor -2.003
* A1 scenario norway_3g:metro: -6.002 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.191 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.187 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.366 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.961 vs best competitor -0.926
* A1 scenario ireland_4g:pedestrian_B: 8.746 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.524 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.503 vs best competitor 1.853
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.194, p_adj 7.9e-10)
* A2 log_qoe worse vs dashjs_throughput (-0.047, p_adj 1e-18), bola (-0.067, p_adj 3.2e-08)
* A2 p1203_o46 worse vs dashjs_throughput (-0.091, p_adj 2.5e-31), dashjs_dynamic (-0.077, p_adj 8.3e-31)
* B rebuffer_s worse vs robustmpc (-0.051, p_adj 0.0005)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.682, p_adj 3e-100), dashjs_dynamic (-0.315, p_adj 9.5e-48), bba0 (-1.142, p_adj 8.2e-93), pensieve_v12 (-0.019, p_adj 3.6e-08)
* C (trade-off) switches worse vs dashjs_throughput (-2.772, p_adj 4e-76), hlsjs (-7.388, p_adj 9.9e-133), festive (-6.213, p_adj 1.4e-139), robustmpc (-2.464, p_adj 7.3e-54), pensieve_v12 (-1.107, p_adj 1.2e-13), pensieve_ctrl13 (-0.849, p_adj 4.9e-11)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.096, p_adj 3.2e-42), hlsjs (-0.332, p_adj 1.3e-132), festive (-0.420, p_adj 1.8e-143), robustmpc (-0.108, p_adj 1.9e-51), pensieve_v12 (-0.089, p_adj 5.6e-34), pensieve_ctrl13 (-0.075, p_adj 1.2e-20)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.413, p_adj 3.7e-44), hlsjs (-2.862, p_adj 4.2e-117), festive (-2.774, p_adj 2.4e-116), robustmpc (-1.812, p_adj 6.7e-69)


### all / rl_ev48
* A1 mean easy vs bba0: tie (-0.268, p 0.23)
* A1 per-session easy vs bba0: won 21/37, median +0.184, p 0.58
* A1 mean easy vs pensieve_v12: tie (+0.769, p 0.11)
* A1 per-session easy vs pensieve_v12: won 26/37, median +0.198, p 0.083
* A1 mean easy vs pensieve_ctrl13: tie (+0.623, p 0.17)
* A1 per-session easy vs pensieve_ctrl13: won 25/37, median +0.214, p 0.16
* A1 mean hard vs bola: tie (+0.120, p 0.54)
* A1 per-session hard vs bola: won 131/335, median -0.212, p 0.7
* A1 mean hard vs robustmpc: tie (+0.301, p 0.15)
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.277
* A1 scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.354
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.186
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.008
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 2/11, median -0.049
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.139
* A1 scenario norway_3g:train per-session vs festive: won 8/19, median -0.082
* A1 scenario norway_3g:train per-session vs pensieve_ctrl13: won 9/19, median -0.012
* A1 scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.349
* A1 scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.116
* A1 scenario norway_3g:ferry per-session vs pensieve_v12: won 10/21, median -0.012
* A1 scenario norway_3g:ferry per-session vs pensieve_ctrl13: won 10/21, median -0.065
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.174
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.078
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 6/14, median -0.007
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.089
* A1 scenario norway_3g:tram per-session vs bola: won 27/107, median -0.106
* A1 scenario norway_3g:tram per-session vs festive: won 42/107, median -0.053
* A1 scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.001
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 5/18, median -1.347
* A1 scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.394
* A1 scenario ireland_4g:static_A per-session vs bola: won 3/50, median -0.502
* A1 scenario ireland_4g:static_A per-session vs festive: won 15/50, median -0.209
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 13/50, median -0.234
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.113
* A1 scenario ireland_4g:pedestrian_A per-session vs bola: won 55/114, median -0.060
* A1 scenario belgium_4g:car: 14.032 vs best competitor 14.100
* A1 scenario norway_3g:bus: 0.238 vs best competitor 0.274
* A1 scenario norway_3g:train: -1.356 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.020 vs best competitor -2.003
* A1 scenario norway_3g:metro: -5.980 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.177 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.257 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 12.424 vs best competitor 12.498
* A1 scenario belgium_4g:train: 6.706 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.936 vs best competitor -0.926
* A1 scenario ireland_4g:pedestrian_B: 8.097 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.345 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.381 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.354 vs best competitor 0.596
* A1 scenario ireland_4g:pedestrian_A: 2.415 vs best competitor 2.646
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.352, p_adj 2.3e-31)
* A2 log_qoe worse vs dashjs_throughput (-0.097, p_adj 4.9e-36), bola (-0.117, p_adj 1.8e-22), dashjs_dynamic (-0.039, p_adj 1.1e-07), robustmpc (-0.066, p_adj 4.1e-12)
* A2 p1203_o46 worse vs dashjs_throughput (-0.122, p_adj 1.5e-42), bola (-0.046, p_adj 6.9e-09), dashjs_dynamic (-0.108, p_adj 3.1e-42)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.787, p_adj 1.8e-123), dashjs_dynamic (-0.420, p_adj 2.3e-74), bba0 (-1.247, p_adj 1.5e-102), pensieve_v12 (-0.124, p_adj 0.0046), pensieve_ctrl13 (-0.395, p_adj 1.8e-07)
* C (trade-off) switches worse vs dashjs_throughput (-4.231, p_adj 1.2e-120), dashjs_dynamic (-0.808, p_adj 1.1e-05), hlsjs (-8.846, p_adj 1e-136), festive (-7.671, p_adj 4.9e-141), robustmpc (-3.923, p_adj 7.7e-100), pensieve_v12 (-2.565, p_adj 6.7e-55), pensieve_ctrl13 (-2.307, p_adj 1.8e-46)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.173, p_adj 2.9e-75), hlsjs (-0.408, p_adj 3.6e-136), festive (-0.497, p_adj 6.9e-143), robustmpc (-0.184, p_adj 1.5e-84), pensieve_v12 (-0.166, p_adj 3.5e-64), pensieve_ctrl13 (-0.151, p_adj 3.3e-43)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.287, p_adj 8.5e-86), hlsjs (-3.736, p_adj 1.1e-128), festive (-3.647, p_adj 3.3e-128), robustmpc (-2.686, p_adj 2.1e-102), pensieve_v12 (-0.572, p_adj 5e-11), pensieve_ctrl13 (-0.321, p_adj 1.2e-06)


### all / rl_ad3
* A1 per-session hard vs bola: won 149/335, median -0.124, p 0.043
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 17/41, median -0.213
* A1 scenario ireland_5g:static per-session vs hlsjs: won 15/41, median -0.250
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* A1 scenario norway_3g:train per-session vs festive: won 8/19, median -0.073
* A1 scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.182
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.073
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* A1 scenario norway_3g:tram per-session vs bola: won 26/107, median -0.090
* A1 scenario norway_3g:tram per-session vs festive: won 43/107, median -0.029
* A1 scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.002
* A1 scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.393
* A1 scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* A1 scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.125
* A1 scenario norway_3g:train: -1.371 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.022 vs best competitor -2.003
* A1 scenario norway_3g:metro: -6.002 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.191 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.412 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.417 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.966 vs best competitor -0.926
* A1 scenario ireland_4g:bus_A: 2.498 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.497 vs best competitor 1.853
* A1 scenario ireland_4g:train_A: -5.466 vs best competitor -5.340
* A2 log_qoe worse vs dashjs_throughput (-0.026, p_adj 1.6e-11), bola (-0.046, p_adj 2.5e-05)
* A2 p1203_o46 worse vs dashjs_throughput (-0.086, p_adj 6.2e-29), dashjs_dynamic (-0.072, p_adj 5.4e-26)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.461, p_adj 6.6e-60), dashjs_dynamic (-0.095, p_adj 2.7e-13), bba0 (-0.922, p_adj 2.4e-64), pensieve_ctrl13 (-0.070, p_adj 0.0026)
* C (trade-off) switches worse vs dashjs_throughput (-3.164, p_adj 1.8e-91), hlsjs (-7.779, p_adj 4.8e-134), festive (-6.604, p_adj 7.2e-141), robustmpc (-2.856, p_adj 1.3e-67), pensieve_v12 (-1.498, p_adj 3.1e-23), pensieve_ctrl13 (-1.240, p_adj 1.9e-19)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.125, p_adj 1.6e-55), hlsjs (-0.361, p_adj 1.7e-133), festive (-0.449, p_adj 6.4e-144), robustmpc (-0.137, p_adj 1.5e-65), pensieve_v12 (-0.118, p_adj 2.5e-48), pensieve_ctrl13 (-0.104, p_adj 4.4e-31)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.621, p_adj 3.4e-56), hlsjs (-3.071, p_adj 3.5e-121), festive (-2.982, p_adj 4.6e-121), robustmpc (-2.020, p_adj 1.9e-79)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.055, p_adj 0.00085)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.189, p_adj 0.027), festive (-0.358, p_adj 0.027)


### all / rl_ab6_ev48
* A1 mean easy vs bba0: tie (-0.267, p 0.22)
* A1 per-session easy vs bba0: won 21/37, median +0.184, p 0.58
* A1 mean easy vs pensieve_v12: tie (+0.770, p 0.11)
* A1 per-session easy vs pensieve_v12: won 26/37, median +0.198, p 0.083
* A1 mean easy vs pensieve_ctrl13: tie (+0.624, p 0.17)
* A1 per-session easy vs pensieve_ctrl13: won 25/37, median +0.214, p 0.16
* A1 mean hard vs bola: tie (+0.232, p 0.19)
* A1 per-session hard vs bola: won 133/335, median -0.208, p 0.59
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.322
* A1 scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.354
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.186
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.008
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 2/11, median -0.049
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.139
* A1 scenario norway_3g:train per-session vs festive: won 9/19, median -0.037
* A1 scenario norway_3g:train per-session vs pensieve_ctrl13: won 9/19, median -0.012
* A1 scenario ireland_5g:driving per-session vs dashjs_throughput: won 18/37, median -0.009
* A1 scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.410
* A1 scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.116
* A1 scenario norway_3g:ferry per-session vs pensieve_v12: won 10/21, median -0.012
* A1 scenario norway_3g:ferry per-session vs pensieve_ctrl13: won 10/21, median -0.065
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.174
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.082
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 6/14, median -0.007
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.089
* A1 scenario norway_3g:tram per-session vs bola: won 27/107, median -0.102
* A1 scenario norway_3g:tram per-session vs festive: won 42/107, median -0.053
* A1 scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.001
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 5/18, median -1.347
* A1 scenario ireland_4g:bus_B per-session vs dashjs_throughput: won 6/12, median -0.171
* A1 scenario ireland_4g:bus_B per-session vs bba0: won 6/12, median -0.062
* A1 scenario ireland_4g:car_B per-session vs bba0: won 35/75, median -0.102
* A1 scenario ireland_4g:car_B per-session vs pensieve_ctrl13: won 37/75, median -0.102
* A1 scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.333
* A1 scenario ireland_4g:static_A per-session vs bola: won 3/50, median -0.502
* A1 scenario ireland_4g:static_A per-session vs festive: won 15/50, median -0.209
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 13/50, median -0.234
* A1 scenario ireland_4g:pedestrian_A per-session vs bola: won 55/114, median -0.058
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.003
* A1 scenario belgium_4g:car: 14.032 vs best competitor 14.100
* A1 scenario norway_3g:bus: 0.238 vs best competitor 0.274
* A1 scenario norway_3g:train: -1.251 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.020 vs best competitor -2.003
* A1 scenario norway_3g:metro: -5.980 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.177 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 10.907 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 12.391 vs best competitor 12.498
* A1 scenario belgium_4g:train: 6.547 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.934 vs best competitor -0.926
* A1 scenario ireland_4g:pedestrian_B: 8.100 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.312 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.381 vs best competitor 1.853
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.381, p_adj 1.6e-32)
* A2 log_qoe worse vs dashjs_throughput (-0.086, p_adj 4.2e-35), bola (-0.106, p_adj 1.1e-22), dashjs_dynamic (-0.028, p_adj 9.9e-08), robustmpc (-0.055, p_adj 2.2e-12)
* A2 p1203_o46 worse vs dashjs_throughput (-0.125, p_adj 7.6e-44), bola (-0.050, p_adj 5.1e-10), dashjs_dynamic (-0.111, p_adj 3.2e-43)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.867, p_adj 3e-125), bola (-0.061, p_adj 1.6e-07), dashjs_dynamic (-0.501, p_adj 2.3e-83), bba0 (-1.328, p_adj 1.2e-106), pensieve_v12 (-0.204, p_adj 0.037), pensieve_ctrl13 (-0.476, p_adj 6.2e-09)
* C (trade-off) switches worse vs dashjs_throughput (-3.919, p_adj 5.8e-114), dashjs_dynamic (-0.496, p_adj 0.0048), hlsjs (-8.535, p_adj 1e-136), festive (-7.359, p_adj 6.9e-141), robustmpc (-3.611, p_adj 6e-95), pensieve_v12 (-2.254, p_adj 2.5e-46), pensieve_ctrl13 (-1.995, p_adj 6.1e-39)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.149, p_adj 3.9e-62), hlsjs (-0.384, p_adj 3.7e-136), festive (-0.473, p_adj 8e-143), robustmpc (-0.160, p_adj 4.4e-76), pensieve_v12 (-0.142, p_adj 3.9e-52), pensieve_ctrl13 (-0.128, p_adj 8.4e-34)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.093, p_adj 1.7e-77), hlsjs (-3.543, p_adj 1.4e-128), festive (-3.454, p_adj 4.4e-128), robustmpc (-2.493, p_adj 2.8e-98), pensieve_v12 (-0.379, p_adj 1.5e-06), pensieve_ctrl13 (-0.127, p_adj 0.0014)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| ab4 | 3 | 3 | 7 | no |
| open | 10 | 4 | 5 | no |
| rl | 10 | 4 | 6 | no |
| rl_ab4 | 12 | 4 | 3 | no |
| rl_ab6 | 15 | 6 | 1 | no |
| rl_ab8 | 15 | 6 | 1 | no |
| rl_ev48 | 24 | 9 | 0 | no |
| rl_ad3 | 11 | 3 | 1 | no |
| rl_ab6_ev48 | 26 | 8 | 0 | no |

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
* A1 mean hard vs bola: tie (+0.305, p 0.1)
* A1 scenario ireland_4g:train_B: -0.225 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.190 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.586, p_adj 2.9e-05), robustmpc (-0.200, p_adj 7.1e-12)
* A2 qoe_sw4 worse vs robustmpc (-0.028, p_adj 0.0099)
* B rebuffer_s worse vs robustmpc (-2.145, p_adj 1.4e-28), bola (-2.065, p_adj 7.4e-27)
* B stall_events worse vs robustmpc (-0.337, p_adj 6.6e-24), bola (-0.280, p_adj 1.5e-19)
* B any_stall worse vs robustmpc (-0.256, p_adj 1.2e-28), bola (-0.269, p_adj 2.9e-31)
* B longest_stall_s worse vs bola (-1.785, p_adj 8.1e-27)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.216, p_adj 1.6e-06)
* C (trade-off) switches worse vs dashjs_throughput (-3.412, p_adj 1.9e-62), hlsjs (-8.649, p_adj 3.4e-90), festive (-7.522, p_adj 4.1e-95), robustmpc (-3.264, p_adj 4.3e-47), pensieve_v12 (-2.161, p_adj 1.7e-26), pensieve_ctrl13 (-2.556, p_adj 6.8e-40)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.268, p_adj 4.3e-71), hlsjs (-0.561, p_adj 3.7e-91), festive (-0.658, p_adj 3.3e-97), robustmpc (-0.282, p_adj 3.6e-69), pensieve_v12 (-0.286, p_adj 9.9e-69), pensieve_ctrl13 (-0.300, p_adj 6.3e-71)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.131, p_adj 8.8e-52), hlsjs (-3.715, p_adj 2.8e-83), festive (-3.644, p_adj 3.2e-83), robustmpc (-2.647, p_adj 7.2e-66), pensieve_v12 (-0.768, p_adj 2.4e-11), pensieve_ctrl13 (-0.853, p_adj 7.2e-14)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.153, p_adj 0.00058), festive (-1.968, p_adj 5.5e-21)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.231, p_adj 2.6e-13)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.088, p_adj 2.4e-06), dashjs_dynamic (-0.214, p_adj 4.8e-22), hlsjs (-0.147, p_adj 6.5e-12), festive (-0.344, p_adj 1.3e-41), pensieve_v12 (-0.147, p_adj 6.5e-11), pensieve_ctrl13 (-0.090, p_adj 2.7e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.941, p_adj 2.4e-23)


### irish4g / open
* A1 mean hard vs bola: tie (+0.151, p 0.59)
* A1 per-session hard vs bola: won 114/241, median -0.082, p 0.012
* A1 mean hard vs robustmpc: tie (+0.337, p 0.21)
* A1 scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.508
* A1 scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.388
* A1 scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.147
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 18/50, median -0.131
* A1 scenario ireland_4g:bus_A: 2.454 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.498 vs best competitor 1.853
* A1 scenario ireland_4g:train_A: -5.395 vs best competitor -5.340
* A2 log_qoe worse vs dashjs_throughput (-0.009, p_adj 0.008)
* A2 p1203_o46 worse vs dashjs_throughput (-0.095, p_adj 7.5e-26), bola (-0.020, p_adj 0.02), dashjs_dynamic (-0.084, p_adj 5.1e-25)
* B rebuffer_s worse vs robustmpc (-0.855, p_adj 0.012), bola (-0.775, p_adj 0.0098)
* B stall_events worse vs robustmpc (-0.069, p_adj 0.036)
* B any_stall worse vs bola (-0.046, p_adj 0.028)
* B longest_stall_s worse vs bola (-0.729, p_adj 5.3e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.252, p_adj 7e-25), bba0 (-0.774, p_adj 9.6e-30)
* C (trade-off) switches worse vs dashjs_throughput (-3.175, p_adj 1.1e-63), hlsjs (-8.412, p_adj 3.2e-91), festive (-7.285, p_adj 7.2e-96), robustmpc (-3.027, p_adj 4.4e-50), pensieve_v12 (-1.924, p_adj 9.5e-23), pensieve_ctrl13 (-2.319, p_adj 1.7e-35)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.176, p_adj 1.1e-52), hlsjs (-0.470, p_adj 1e-91), festive (-0.567, p_adj 5.8e-97), robustmpc (-0.191, p_adj 8.1e-58), pensieve_v12 (-0.195, p_adj 7.4e-56), pensieve_ctrl13 (-0.209, p_adj 6.5e-57)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.619, p_adj 7.3e-40), hlsjs (-3.203, p_adj 5.3e-84), festive (-3.132, p_adj 5.3e-84), robustmpc (-2.136, p_adj 1.1e-59), pensieve_v12 (-0.256, p_adj 0.0052), pensieve_ctrl13 (-0.341, p_adj 8.7e-06)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.678, p_adj 0.019)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.120, p_adj 1.3e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.885, p_adj 6.5e-05)


### irish4g / rl
* A1 mean hard vs bola: tie (+0.146, p 0.6)
* A1 per-session hard vs bola: won 114/241, median -0.066, p 0.014
* A1 mean hard vs robustmpc: tie (+0.332, p 0.22)
* A1 scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.508
* A1 scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* A1 scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.115
* A1 scenario ireland_4g:bus_A: 2.455 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.508 vs best competitor 1.853
* A1 scenario ireland_4g:train_A: -5.403 vs best competitor -5.340
* A2 log_qoe worse vs dashjs_throughput (-0.001, p_adj 0.041)
* A2 p1203_o46 worse vs dashjs_throughput (-0.096, p_adj 2.2e-26), bola (-0.021, p_adj 0.013), dashjs_dynamic (-0.085, p_adj 1e-25)
* B rebuffer_s worse vs robustmpc (-0.883, p_adj 0.0048), bola (-0.803, p_adj 0.0047)
* B stall_events worse vs robustmpc (-0.085, p_adj 0.0075)
* B any_stall worse vs robustmpc (-0.042, p_adj 0.017), bola (-0.056, p_adj 0.0046)
* B longest_stall_s worse vs bola (-0.718, p_adj 5.6e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.244, p_adj 6.1e-24), bba0 (-0.765, p_adj 2.4e-29)
* C (trade-off) switches worse vs dashjs_throughput (-3.471, p_adj 1.4e-69), hlsjs (-8.708, p_adj 1.5e-91), festive (-7.581, p_adj 5.5e-96), robustmpc (-3.324, p_adj 6.2e-54), pensieve_v12 (-2.220, p_adj 3.9e-29), pensieve_ctrl13 (-2.615, p_adj 4.2e-44)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.180, p_adj 9.5e-56), hlsjs (-0.473, p_adj 5.6e-92), festive (-0.571, p_adj 3.6e-97), robustmpc (-0.195, p_adj 5.6e-60), pensieve_v12 (-0.199, p_adj 9.8e-58), pensieve_ctrl13 (-0.213, p_adj 9.5e-60)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.807, p_adj 5.3e-44), hlsjs (-3.392, p_adj 1.5e-84), festive (-3.320, p_adj 1.5e-84), robustmpc (-2.324, p_adj 3e-63), pensieve_v12 (-0.444, p_adj 6.6e-05), pensieve_ctrl13 (-0.529, p_adj 1.4e-08)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.706, p_adj 0.012)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.131, p_adj 3.7e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.873, p_adj 7.2e-05)


### irish4g / rl_ab4
* A1 mean easy vs bba0: tie (+0.543, p 0.054)
* A1 per-session easy vs bba0: won 18/26, median +0.459, p 0.077
* A1 mean hard vs bola: tie (+0.104, p 0.71)
* A1 per-session hard vs bola: won 112/241, median -0.104, p 0.065
* A1 mean hard vs robustmpc: tie (+0.291, p 0.28)
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.223
* A1 scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* A1 scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.125
* A1 scenario ireland_4g:bus_A: 2.556 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.508 vs best competitor 1.853
* A1 scenario ireland_4g:train_A: -5.425 vs best competitor -5.340
* A2 log_qoe worse vs dashjs_throughput (-0.002, p_adj 0.0013)
* A2 p1203_o46 worse vs dashjs_throughput (-0.117, p_adj 2.3e-30), bola (-0.042, p_adj 9e-05), dashjs_dynamic (-0.106, p_adj 7.1e-30)
* B any_stall worse vs robustmpc (-0.042, p_adj 0.017), bola (-0.056, p_adj 0.0046)
* B longest_stall_s worse vs bola (-0.447, p_adj 0.0012)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.430, p_adj 3.8e-35), dashjs_dynamic (-0.011, p_adj 0.0052), bba0 (-0.951, p_adj 5e-38)
* C (trade-off) switches worse vs dashjs_throughput (-3.122, p_adj 1.9e-61), hlsjs (-8.359, p_adj 1.5e-91), festive (-7.232, p_adj 5.5e-96), robustmpc (-2.975, p_adj 1.2e-47), pensieve_v12 (-1.871, p_adj 9.8e-22), pensieve_ctrl13 (-2.266, p_adj 1.8e-35)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.148, p_adj 4.1e-42), hlsjs (-0.442, p_adj 6.1e-92), festive (-0.539, p_adj 3.6e-97), robustmpc (-0.163, p_adj 1.1e-54), pensieve_v12 (-0.167, p_adj 1.5e-45), pensieve_ctrl13 (-0.181, p_adj 6.4e-48)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.642, p_adj 1.3e-39), hlsjs (-3.227, p_adj 2.4e-84), festive (-3.156, p_adj 2.4e-84), robustmpc (-2.159, p_adj 1e-59), pensieve_v12 (-0.280, p_adj 0.012), pensieve_ctrl13 (-0.364, p_adj 1.5e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.131, p_adj 3.7e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.603, p_adj 0.00099)


### irish4g / rl_ab6
* A1 mean easy vs bba0: tie (+0.208, p 0.42)
* A1 per-session easy vs bba0: won 17/26, median +0.265, p 0.45
* A1 mean hard vs bola: tie (+0.058, p 0.84)
* A1 per-session hard vs bola: won 110/241, median -0.118, p 0.26
* A1 mean hard vs robustmpc: tie (+0.244, p 0.38)
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.155
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.223
* A1 scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* A1 scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.125
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.108
* A1 scenario ireland_4g:pedestrian_B: 9.143 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.544 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.509 vs best competitor 1.853
* A1 scenario ireland_4g:train_A: -5.389 vs best competitor -5.340
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.055, p_adj 0.019)
* A2 log_qoe worse vs dashjs_throughput (-0.015, p_adj 5.5e-06), bola (-0.044, p_adj 0.032)
* A2 p1203_o46 worse vs dashjs_throughput (-0.125, p_adj 8.4e-34), bola (-0.049, p_adj 2.7e-07), dashjs_dynamic (-0.114, p_adj 1e-34)
* B longest_stall_s worse vs bola (-0.400, p_adj 0.02)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.577, p_adj 1.9e-50), dashjs_dynamic (-0.157, p_adj 2.3e-10), bba0 (-1.098, p_adj 5.6e-48), pensieve_ctrl13 (-0.092, p_adj 0.047)
* C (trade-off) switches worse vs dashjs_throughput (-2.920, p_adj 1.3e-56), hlsjs (-8.158, p_adj 1.1e-91), festive (-7.031, p_adj 1.1e-95), robustmpc (-2.773, p_adj 1.5e-43), pensieve_v12 (-1.669, p_adj 1.1e-17), pensieve_ctrl13 (-2.064, p_adj 1.9e-30)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.134, p_adj 5.5e-36), hlsjs (-0.428, p_adj 6.4e-92), festive (-0.525, p_adj 3.9e-97), robustmpc (-0.149, p_adj 1.4e-49), pensieve_v12 (-0.153, p_adj 4.1e-40), pensieve_ctrl13 (-0.167, p_adj 4.1e-43)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.515, p_adj 2.2e-35), hlsjs (-3.100, p_adj 7.5e-84), festive (-3.029, p_adj 7.5e-84), robustmpc (-2.032, p_adj 5.5e-56), pensieve_ctrl13 (-0.237, p_adj 0.0013)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.097, p_adj 1.1e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.556, p_adj 0.0063)


### irish4g / rl_ab8
* A1 mean easy vs bba0: tie (-0.067, p 0.84)
* A1 per-session easy vs bba0: won 15/26, median +0.265, p 0.85
* A1 mean hard vs bola: tie (+0.025, p 0.93)
* A1 per-session hard vs bola: won 101/241, median -0.167, p 0.74
* A1 mean hard vs robustmpc: tie (+0.211, p 0.45)
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.869
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.230
* A1 scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* A1 scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.133
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 20/50, median -0.094
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.108
* A1 scenario ireland_4g:train_A per-session vs bola: won 18/42, median -0.072
* A1 scenario ireland_4g:pedestrian_B: 8.746 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.524 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.503 vs best competitor 1.853
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.272, p_adj 4.5e-13)
* A2 log_qoe worse vs dashjs_throughput (-0.027, p_adj 4.4e-10), bola (-0.057, p_adj 0.0015)
* A2 p1203_o46 worse vs dashjs_throughput (-0.125, p_adj 9.3e-33), bola (-0.049, p_adj 3.5e-08), dashjs_dynamic (-0.114, p_adj 3.8e-35)
* B rebuffer_s worse vs robustmpc (-0.126, p_adj 0.022)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.849, p_adj 4.3e-77), dashjs_dynamic (-0.429, p_adj 6.2e-40), bba0 (-1.370, p_adj 7.5e-68)
* C (trade-off) switches worse vs dashjs_throughput (-2.395, p_adj 1.9e-45), hlsjs (-7.632, p_adj 4.3e-92), festive (-6.505, p_adj 3.7e-95), robustmpc (-2.247, p_adj 2.3e-33), pensieve_v12 (-1.144, p_adj 8.3e-10), pensieve_ctrl13 (-1.539, p_adj 2.6e-20)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.100, p_adj 2.1e-23), hlsjs (-0.393, p_adj 3.4e-92), festive (-0.491, p_adj 6.7e-97), robustmpc (-0.115, p_adj 7.9e-37), pensieve_v12 (-0.118, p_adj 6.9e-28), pensieve_ctrl13 (-0.132, p_adj 8.9e-31)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.124, p_adj 2e-23), hlsjs (-2.708, p_adj 3.2e-79), festive (-2.637, p_adj 3.2e-79), robustmpc (-1.641, p_adj 5.5e-44)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.042, p_adj 0.019)


### irish4g / rl_ev48
* A1 mean easy vs dashjs_throughput: tie (+0.210, p 0.14)
* A1 per-session easy vs dashjs_throughput: won 16/26, median +0.258, p 0.18
* A1 mean easy vs bba0: WORSE (-0.601, p 0.042)
* A1 per-session easy vs bba0: won 13/26, median -0.112, p 0.1
* A1 per-session easy vs hlsjs: won 14/26, median +0.577, p 0.11
* A1 mean easy vs pensieve_v12: tie (+1.059, p 0.12)
* A1 per-session easy vs pensieve_v12: won 18/26, median +0.381, p 0.12
* A1 mean easy vs pensieve_ctrl13: tie (+0.861, p 0.18)
* A1 per-session easy vs pensieve_ctrl13: won 17/26, median +0.352, p 0.24
* A1 mean hard vs bola: tie (-0.041, p 0.88)
* A1 per-session hard vs bola: won 90/241, median -0.247, p 0.12
* A1 mean hard vs robustmpc: tie (+0.145, p 0.61)
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 5/18, median -1.347
* A1 scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.394
* A1 scenario ireland_4g:static_A per-session vs bola: won 3/50, median -0.502
* A1 scenario ireland_4g:static_A per-session vs festive: won 15/50, median -0.209
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 13/50, median -0.234
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.113
* A1 scenario ireland_4g:pedestrian_A per-session vs bola: won 55/114, median -0.060
* A1 scenario ireland_4g:pedestrian_B: 8.097 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.345 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.381 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.354 vs best competitor 0.596
* A1 scenario ireland_4g:pedestrian_A: 2.415 vs best competitor 2.646
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.471, p_adj 1.8e-34)
* A2 log_qoe worse vs dashjs_throughput (-0.083, p_adj 7.8e-23), bola (-0.113, p_adj 1.7e-13), dashjs_dynamic (-0.025, p_adj 0.001), robustmpc (-0.061, p_adj 8.3e-07)
* A2 p1203_o46 worse vs dashjs_throughput (-0.161, p_adj 6.6e-43), bola (-0.085, p_adj 2.3e-19), dashjs_dynamic (-0.150, p_adj 7.3e-46)
* A2 qoe_sw4 worse vs robustmpc (-0.254, p_adj 0.0092)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.982, p_adj 3e-94), bola (-0.049, p_adj 0.00062), dashjs_dynamic (-0.563, p_adj 1.9e-66), bba0 (-1.503, p_adj 2e-74), pensieve_ctrl13 (-0.498, p_adj 7.8e-07)
* C (trade-off) switches worse vs dashjs_throughput (-4.085, p_adj 2e-82), hlsjs (-9.322, p_adj 4.1e-94), festive (-8.195, p_adj 3.3e-96), robustmpc (-3.937, p_adj 3.5e-71), pensieve_v12 (-2.834, p_adj 7.6e-43), pensieve_ctrl13 (-3.229, p_adj 3.2e-56)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.190, p_adj 3.3e-50), hlsjs (-0.483, p_adj 6.8e-94), festive (-0.580, p_adj 5.9e-97), robustmpc (-0.204, p_adj 1.6e-64), pensieve_v12 (-0.208, p_adj 3.4e-54), pensieve_ctrl13 (-0.222, p_adj 9.8e-55)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.098, p_adj 7e-56), hlsjs (-3.683, p_adj 4.2e-89), festive (-3.612, p_adj 4.2e-89), robustmpc (-2.615, p_adj 9e-72), pensieve_v12 (-0.736, p_adj 1.7e-11), pensieve_ctrl13 (-0.820, p_adj 3.7e-14)


### irish4g / rl_ad3
* A1 mean easy vs bba0: tie (+0.517, p 0.065)
* A1 per-session easy vs bba0: won 18/26, median +0.408, p 0.11
* A1 mean hard vs bola: tie (+0.264, p 0.065)
* A1 per-session hard vs bola: won 107/241, median -0.145, p 0.28
* A1 scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.393
* A1 scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.380
* A1 scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.143
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.125
* A1 scenario ireland_4g:bus_A: 2.498 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.497 vs best competitor 1.853
* A1 scenario ireland_4g:train_A: -5.466 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.120, p_adj 3.1e-31), bola (-0.045, p_adj 1.3e-05), dashjs_dynamic (-0.109, p_adj 3e-31)
* B longest_stall_s worse vs bola (-0.326, p_adj 0.004)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.539, p_adj 9e-44), dashjs_dynamic (-0.120, p_adj 6.7e-08), bba0 (-1.060, p_adj 3.2e-43), pensieve_ctrl13 (-0.055, p_adj 0.0068)
* C (trade-off) switches worse vs dashjs_throughput (-2.836, p_adj 4.6e-57), hlsjs (-8.073, p_adj 1e-91), festive (-6.946, p_adj 8e-96), robustmpc (-2.688, p_adj 1.9e-43), pensieve_v12 (-1.585, p_adj 9.6e-17), pensieve_ctrl13 (-1.980, p_adj 1.1e-29)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.130, p_adj 1.5e-33), hlsjs (-0.424, p_adj 7e-92), festive (-0.521, p_adj 3.7e-97), robustmpc (-0.145, p_adj 1.8e-46), pensieve_v12 (-0.149, p_adj 2.8e-39), pensieve_ctrl13 (-0.163, p_adj 2.3e-41)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.410, p_adj 6.9e-33), hlsjs (-2.995, p_adj 6.9e-83), festive (-2.924, p_adj 6.9e-83), robustmpc (-1.927, p_adj 5.4e-53), pensieve_ctrl13 (-0.132, p_adj 0.017)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.108, p_adj 1.4e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.481, p_adj 0.002)


### irish4g / rl_ab6_ev48
* A1 mean easy vs dashjs_throughput: tie (+0.213, p 0.14)
* A1 per-session easy vs dashjs_throughput: won 16/26, median +0.258, p 0.18
* A1 mean easy vs bba0: WORSE (-0.599, p 0.043)
* A1 per-session easy vs bba0: won 13/26, median -0.112, p 0.1
* A1 per-session easy vs hlsjs: won 14/26, median +0.577, p 0.11
* A1 mean easy vs pensieve_v12: tie (+1.061, p 0.12)
* A1 per-session easy vs pensieve_v12: won 18/26, median +0.381, p 0.12
* A1 mean easy vs pensieve_ctrl13: tie (+0.863, p 0.18)
* A1 per-session easy vs pensieve_ctrl13: won 17/26, median +0.352, p 0.24
* A1 mean hard vs bola: tie (+0.121, p 0.61)
* A1 per-session hard vs bola: won 90/241, median -0.247, p 0.1
* A1 mean hard vs robustmpc: tie (+0.307, p 0.19)
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 5/18, median -1.347
* A1 scenario ireland_4g:bus_B per-session vs dashjs_throughput: won 6/12, median -0.171
* A1 scenario ireland_4g:bus_B per-session vs bba0: won 6/12, median -0.062
* A1 scenario ireland_4g:car_B per-session vs bba0: won 35/75, median -0.102
* A1 scenario ireland_4g:car_B per-session vs pensieve_ctrl13: won 37/75, median -0.102
* A1 scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.333
* A1 scenario ireland_4g:static_A per-session vs bola: won 3/50, median -0.502
* A1 scenario ireland_4g:static_A per-session vs festive: won 15/50, median -0.209
* A1 scenario ireland_4g:static_A per-session vs robustmpc: won 13/50, median -0.234
* A1 scenario ireland_4g:pedestrian_A per-session vs bola: won 55/114, median -0.058
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.003
* A1 scenario ireland_4g:pedestrian_B: 8.100 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.312 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.381 vs best competitor 1.853
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.504, p_adj 5.9e-35)
* A2 log_qoe worse vs dashjs_throughput (-0.066, p_adj 4.6e-22), bola (-0.095, p_adj 1.5e-13), dashjs_dynamic (-0.008, p_adj 0.0011), robustmpc (-0.044, p_adj 4.8e-07)
* A2 p1203_o46 worse vs dashjs_throughput (-0.166, p_adj 1.4e-44), bola (-0.091, p_adj 6.7e-21), dashjs_dynamic (-0.155, p_adj 3.1e-46)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-1.085, p_adj 1.3e-94), bola (-0.152, p_adj 3.9e-11), dashjs_dynamic (-0.666, p_adj 2.7e-72), bba0 (-1.606, p_adj 1.5e-77), pensieve_ctrl13 (-0.601, p_adj 3.5e-08)
* C (trade-off) switches worse vs dashjs_throughput (-3.732, p_adj 2.7e-77), hlsjs (-8.969, p_adj 4e-94), festive (-7.842, p_adj 3.3e-96), robustmpc (-3.585, p_adj 5e-67), pensieve_v12 (-2.481, p_adj 6.5e-36), pensieve_ctrl13 (-2.876, p_adj 1.6e-50)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.159, p_adj 7.6e-39), hlsjs (-0.452, p_adj 6.9e-94), festive (-0.550, p_adj 6.3e-97), robustmpc (-0.174, p_adj 7.2e-57), pensieve_v12 (-0.177, p_adj 4.8e-43), pensieve_ctrl13 (-0.192, p_adj 5e-45)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.881, p_adj 9.5e-50), hlsjs (-3.466, p_adj 3.7e-89), festive (-3.395, p_adj 3.7e-89), robustmpc (-2.398, p_adj 1e-68), pensieve_v12 (-0.519, p_adj 3.2e-07), pensieve_ctrl13 (-0.603, p_adj 1.1e-09)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| ab4 | 2 | 0 | 2 | no |
| open | 22 | 4 | 0 | no |
| rl | 23 | 2 | 0 | no |
| rl_ab4 | 24 | 3 | 0 | no |
| rl_ab6 | 24 | 4 | 0 | no |
| rl_ab8 | 33 | 6 | 0 | no |
| rl_ev48 | 43 | 6 | 0 | no |
| rl_ad3 | 26 | 4 | 0 | no |
| rl_ab6_ev48 | 44 | 5 | 0 | no |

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
* A1 scenario belgium_4g:train: 8.711 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.083, p_adj 0.0011), pensieve_ctrl13 (-0.052, p_adj 0.019)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.205, p_adj 2.2e-07)
* C (trade-off) switches worse vs dashjs_throughput (-3.657, p_adj 1.7e-30), dashjs_dynamic (-1.076, p_adj 0.0029), hlsjs (-7.003, p_adj 2.4e-40), festive (-5.730, p_adj 5.5e-43), robustmpc (-3.021, p_adj 8.9e-22), pensieve_v12 (-1.145, p_adj 3.9e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.125, p_adj 9.1e-36), hlsjs (-0.242, p_adj 2.3e-41), festive (-0.312, p_adj 8e-48), robustmpc (-0.128, p_adj 1.7e-24), pensieve_v12 (-0.066, p_adj 1.7e-16)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.346, p_adj 2e-27), hlsjs (-3.519, p_adj 1e-38), festive (-3.394, p_adj 1.2e-38), robustmpc (-2.505, p_adj 1.1e-30)


### v3pool / open
* A1 per-session medium vs pensieve_ctrl13: won 84/184, median -0.012, p 0.35
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* A1 scenario norway_3g:train per-session vs bola: won 9/19, median -0.092
* A1 scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 9/21, median -0.045
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.245
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.149
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 4/14, median -0.047
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 2/14, median -0.112
* A1 scenario norway_3g:tram per-session vs bola: won 27/107, median -0.163
* A1 scenario norway_3g:tram per-session vs festive: won 33/107, median -0.098
* A1 scenario norway_3g:tram per-session vs robustmpc: won 49/107, median -0.031
* A1 scenario norway_3g:tram per-session vs pensieve_v12: won 43/107, median -0.008
* A1 scenario norway_3g:tram per-session vs pensieve_ctrl13: won 31/107, median -0.029
* A1 scenario norway_3g:metro: -5.945 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.183 vs best competitor 0.588
* A1 scenario belgium_4g:train: 8.131 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.958 vs best competitor -0.926
* A2 log_qoe worse vs dashjs_throughput (-0.120, p_adj 3.1e-12), bola (-0.122, p_adj 1.1e-07), dashjs_dynamic (-0.064, p_adj 0.00015), robustmpc (-0.071, p_adj 0.0001)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.158, p_adj 2.7e-15), bba0 (-0.494, p_adj 1.2e-16)
* C (trade-off) switches worse vs dashjs_throughput (-1.221, p_adj 2.9e-09), hlsjs (-4.567, p_adj 1.8e-37), festive (-3.294, p_adj 4.4e-33), robustmpc (-0.585, p_adj 0.013)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.080, p_adj 7.5e-06), hlsjs (-0.197, p_adj 8.4e-40), festive (-0.267, p_adj 2.3e-35)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.806, p_adj 8.5e-10), hlsjs (-1.979, p_adj 4.3e-35), festive (-1.855, p_adj 8.3e-32), robustmpc (-0.965, p_adj 1.1e-11)


### v3pool / rl
* A1 per-session hard vs bola: won 45/94, median -0.104, p 0.014
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* A1 scenario norway_3g:train per-session vs festive: won 8/19, median -0.073
* A1 scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.182
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.071
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* A1 scenario norway_3g:tram per-session vs bola: won 26/107, median -0.090
* A1 scenario norway_3g:tram per-session vs festive: won 43/107, median -0.037
* A1 scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.002
* A1 scenario norway_3g:train: -1.371 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.024 vs best competitor -2.003
* A1 scenario norway_3g:metro: -6.001 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.191 vs best competitor 0.588
* A1 scenario belgium_4g:train: 8.131 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.966 vs best competitor -0.926
* A2 log_qoe worse vs dashjs_throughput (-0.065, p_adj 8.6e-07), bola (-0.066, p_adj 0.00062)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.097, p_adj 4.2e-12), bba0 (-0.433, p_adj 4.9e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.851, p_adj 4.2e-34), dashjs_dynamic (-1.270, p_adj 0.00076), hlsjs (-7.197, p_adj 1.1e-41), festive (-5.924, p_adj 3.6e-45), robustmpc (-3.215, p_adj 3e-24), pensieve_v12 (-1.339, p_adj 1.5e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.106, p_adj 1.3e-27), hlsjs (-0.223, p_adj 6e-42), festive (-0.293, p_adj 9.8e-48), robustmpc (-0.110, p_adj 3.3e-19), pensieve_v12 (-0.047, p_adj 1e-11)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.194, p_adj 1.6e-26), hlsjs (-3.367, p_adj 9.8e-39), festive (-3.242, p_adj 2.4e-38), robustmpc (-2.353, p_adj 1.1e-28)


### v3pool / rl_ab4
* A1 per-session hard vs bola: won 45/94, median -0.067, p 0.019
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* A1 scenario norway_3g:train per-session vs festive: won 8/19, median -0.073
* A1 scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.182
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.073
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* A1 scenario norway_3g:tram per-session vs bola: won 26/107, median -0.090
* A1 scenario norway_3g:tram per-session vs festive: won 43/107, median -0.037
* A1 scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.002
* A1 scenario norway_3g:train: -1.373 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.023 vs best competitor -2.003
* A1 scenario norway_3g:metro: -6.002 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.191 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.412 vs best competitor 11.464
* A1 scenario belgium_4g:train: 8.080 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.966 vs best competitor -0.926
* A2 log_qoe worse vs dashjs_throughput (-0.071, p_adj 6.8e-08), bola (-0.072, p_adj 0.00016)
* A2 p1203_o46 worse vs dashjs_throughput (-0.015, p_adj 0.043)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.153, p_adj 2.8e-15), bba0 (-0.489, p_adj 5.1e-17)
* C (trade-off) switches worse vs dashjs_throughput (-3.744, p_adj 1e-33), dashjs_dynamic (-1.163, p_adj 0.0017), hlsjs (-7.090, p_adj 1.1e-41), festive (-5.817, p_adj 2.2e-45), robustmpc (-3.107, p_adj 3.6e-23), pensieve_v12 (-1.232, p_adj 8.5e-07)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.098, p_adj 1.5e-27), hlsjs (-0.215, p_adj 6.3e-42), festive (-0.285, p_adj 1e-47), robustmpc (-0.102, p_adj 1.3e-18), pensieve_v12 (-0.039, p_adj 1e-10)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.107, p_adj 1e-25), hlsjs (-3.280, p_adj 6.7e-39), festive (-3.156, p_adj 1.7e-38), robustmpc (-2.266, p_adj 1.1e-27)


### v3pool / rl_ab6
* A1 per-session hard vs bola: won 46/94, median -0.067, p 0.024
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.016
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* A1 scenario norway_3g:train per-session vs festive: won 9/19, median -0.033
* A1 scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.180
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.073
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* A1 scenario norway_3g:tram per-session vs bola: won 26/107, median -0.086
* A1 scenario norway_3g:tram per-session vs festive: won 44/107, median -0.029
* A1 scenario norway_3g:bus: 0.260 vs best competitor 0.274
* A1 scenario norway_3g:train: -1.267 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.030 vs best competitor -2.003
* A1 scenario norway_3g:metro: -6.001 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.191 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.412 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.107 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.956 vs best competitor -0.926
* A2 log_qoe worse vs dashjs_throughput (-0.073, p_adj 8.2e-08), bola (-0.074, p_adj 9.4e-05), robustmpc (-0.023, p_adj 0.049)
* A2 p1203_o46 worse vs dashjs_throughput (-0.022, p_adj 0.04)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.208, p_adj 7.8e-19), bba0 (-0.544, p_adj 7.4e-20)
* C (trade-off) switches worse vs dashjs_throughput (-3.592, p_adj 5.5e-32), dashjs_dynamic (-1.010, p_adj 0.0053), hlsjs (-6.938, p_adj 1.7e-41), festive (-5.664, p_adj 2.7e-45), robustmpc (-2.955, p_adj 4.8e-22), pensieve_v12 (-1.080, p_adj 1.3e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.089, p_adj 8e-26), hlsjs (-0.206, p_adj 6.6e-42), festive (-0.276, p_adj 1.1e-47), robustmpc (-0.093, p_adj 6.2e-18), pensieve_v12 (-0.030, p_adj 9.7e-10)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.031, p_adj 3.7e-24), hlsjs (-3.204, p_adj 6.8e-39), festive (-3.080, p_adj 2.6e-38), robustmpc (-2.190, p_adj 6.4e-27)


### v3pool / rl_ab8
* A1 mean easy vs hlsjs: tie (+1.480, p 0.053)
* A1 mean easy vs pensieve_v12: tie (+0.350, p 0.054)
* A1 mean easy vs pensieve_ctrl13: tie (+0.327, p 0.22)
* A1 per-session easy vs pensieve_ctrl13: won 10/11, median +0.378, p 0.057
* A1 per-session medium vs bola: won 92/184, median -0.004, p 1.2e-06
* A1 mean medium vs pensieve_v12: tie (+0.188, p 0.082)
* A1 per-session hard vs bola: won 43/94, median -0.115, p 0.064
* A1 per-session hard vs pensieve_ctrl13: won 48/94, median +0.003, p 0.078
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.036
* A1 scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.172
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.016
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* A1 scenario norway_3g:train per-session vs festive: won 9/19, median -0.033
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.051
* A1 scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.071
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.180
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.076
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 6/14, median -0.005
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.061
* A1 scenario norway_3g:tram per-session vs bola: won 25/107, median -0.082
* A1 scenario norway_3g:tram per-session vs festive: won 43/107, median -0.029
* A1 scenario norway_3g:bus: 0.260 vs best competitor 0.274
* A1 scenario norway_3g:train: -1.263 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.032 vs best competitor -2.003
* A1 scenario norway_3g:metro: -6.002 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.191 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.187 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.366 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.961 vs best competitor -0.926
* A2 qoe_mu4.3 worse vs pensieve_v12 (-0.008, p_adj 2.2e-05)
* A2 log_qoe worse vs dashjs_throughput (-0.088, p_adj 3.5e-10), bola (-0.089, p_adj 2.2e-06), dashjs_dynamic (-0.032, p_adj 0.0069), robustmpc (-0.038, p_adj 0.005)
* A2 p1203_o46 worse vs dashjs_throughput (-0.022, p_adj 0.036)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.341, p_adj 1.3e-25), dashjs_dynamic (-0.081, p_adj 1.5e-11), bba0 (-0.677, p_adj 8.5e-27), pensieve_v12 (-0.122, p_adj 3.7e-09)
* C (trade-off) switches worse vs dashjs_throughput (-3.543, p_adj 5.1e-32), dashjs_dynamic (-0.962, p_adj 0.0092), hlsjs (-6.889, p_adj 7.9e-42), festive (-5.616, p_adj 3.8e-45), robustmpc (-2.907, p_adj 1.2e-21), pensieve_v12 (-1.031, p_adj 4.2e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.090, p_adj 1e-26), hlsjs (-0.207, p_adj 4.7e-42), festive (-0.277, p_adj 1.1e-47), robustmpc (-0.093, p_adj 1.9e-17), pensieve_v12 (-0.030, p_adj 2.2e-09)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.003, p_adj 1.8e-22), hlsjs (-3.176, p_adj 3.1e-39), festive (-3.052, p_adj 1.3e-38), robustmpc (-2.163, p_adj 3.7e-26)


### v3pool / rl_ev48
* A1 per-session pooled vs pensieve_ctrl13: won 158/289, median +0.012, p 0.055
* A1 per-session easy vs dashjs_throughput: won 8/11, median +0.537, p 0.05
* A1 mean easy vs hlsjs: tie (+1.213, p 0.058)
* A1 per-session easy vs hlsjs: won 8/11, median +0.564, p 0.05
* A1 mean easy vs pensieve_v12: tie (+0.083, p 0.61)
* A1 per-session easy vs pensieve_v12: won 8/11, median +0.184, p 0.32
* A1 mean easy vs pensieve_ctrl13: tie (+0.060, p 0.8)
* A1 per-session easy vs pensieve_ctrl13: won 8/11, median +0.204, p 0.29
* A1 mean medium vs pensieve_v12: tie (+0.197, p 0.091)
* A1 per-session medium vs pensieve_ctrl13: won 102/184, median +0.014, p 0.33
* A1 per-session hard vs bola: won 41/94, median -0.122, p 0.14
* A1 per-session hard vs pensieve_ctrl13: won 48/94, median +0.004, p 0.1
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.277
* A1 scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.354
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.186
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.008
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 2/11, median -0.049
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.139
* A1 scenario norway_3g:train per-session vs festive: won 8/19, median -0.082
* A1 scenario norway_3g:train per-session vs pensieve_ctrl13: won 9/19, median -0.012
* A1 scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.349
* A1 scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.116
* A1 scenario norway_3g:ferry per-session vs pensieve_v12: won 10/21, median -0.012
* A1 scenario norway_3g:ferry per-session vs pensieve_ctrl13: won 10/21, median -0.065
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.174
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.078
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 6/14, median -0.007
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.089
* A1 scenario norway_3g:tram per-session vs bola: won 27/107, median -0.106
* A1 scenario norway_3g:tram per-session vs festive: won 42/107, median -0.053
* A1 scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.001
* A1 scenario belgium_4g:car: 14.032 vs best competitor 14.100
* A1 scenario norway_3g:bus: 0.238 vs best competitor 0.274
* A1 scenario norway_3g:train: -1.356 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.020 vs best competitor -2.003
* A1 scenario norway_3g:metro: -5.980 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.177 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.257 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 12.424 vs best competitor 12.498
* A1 scenario belgium_4g:train: 6.706 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.936 vs best competitor -0.926
* A2 qoe_mu4.3 worse vs pensieve_v12 (-0.083, p_adj 0.032)
* A2 log_qoe worse vs dashjs_throughput (-0.125, p_adj 1.9e-14), bola (-0.127, p_adj 4.3e-10), dashjs_dynamic (-0.069, p_adj 9.2e-06), robustmpc (-0.076, p_adj 1.1e-06)
* A2 p1203_o46 worse vs dashjs_throughput (-0.042, p_adj 0.0063)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.388, p_adj 2.6e-28), dashjs_dynamic (-0.129, p_adj 2.2e-12), bba0 (-0.724, p_adj 2.6e-29), pensieve_v12 (-0.169, p_adj 0.00015), pensieve_ctrl13 (-0.185, p_adj 0.0024)
* C (trade-off) switches worse vs dashjs_throughput (-4.529, p_adj 8e-40), bola (-1.035, p_adj 0.0076), dashjs_dynamic (-1.948, p_adj 1.3e-06), hlsjs (-7.875, p_adj 2.1e-43), festive (-6.602, p_adj 1.9e-45), robustmpc (-3.893, p_adj 1.3e-30), pensieve_v12 (-2.017, p_adj 8.8e-14)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.139, p_adj 1.1e-30), hlsjs (-0.256, p_adj 1.5e-43), festive (-0.326, p_adj 5.3e-47), robustmpc (-0.143, p_adj 7.7e-22), pensieve_v12 (-0.080, p_adj 3.7e-13)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.671, p_adj 2e-31), dashjs_dynamic (-0.557, p_adj 0.046), hlsjs (-3.844, p_adj 1.1e-40), festive (-3.720, p_adj 2e-40), robustmpc (-2.830, p_adj 4.2e-32)


### v3pool / rl_ad3
* A1 mean medium vs pensieve_v12: tie (+0.188, p 0.07)
* A1 per-session hard vs bola: won 42/94, median -0.106, p 0.061
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 17/41, median -0.213
* A1 scenario ireland_5g:static per-session vs hlsjs: won 15/41, median -0.250
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 5/11, median -0.012
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 3/11, median -0.020
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.106
* A1 scenario norway_3g:train per-session vs festive: won 8/19, median -0.073
* A1 scenario norway_3g:ferry per-session vs bola: won 7/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.061
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.182
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.073
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 5/14, median -0.009
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.058
* A1 scenario norway_3g:tram per-session vs bola: won 26/107, median -0.090
* A1 scenario norway_3g:tram per-session vs festive: won 43/107, median -0.029
* A1 scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.002
* A1 scenario norway_3g:train: -1.371 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.022 vs best competitor -2.003
* A1 scenario norway_3g:metro: -6.002 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.191 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.412 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.417 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.966 vs best competitor -0.926
* A2 log_qoe worse vs dashjs_throughput (-0.085, p_adj 9.3e-10), bola (-0.086, p_adj 4.2e-06), dashjs_dynamic (-0.029, p_adj 0.0069), robustmpc (-0.035, p_adj 0.0054)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.303, p_adj 5.9e-20), dashjs_dynamic (-0.043, p_adj 2.5e-09), bba0 (-0.639, p_adj 9.4e-28), pensieve_v12 (-0.084, p_adj 5.7e-09)
* C (trade-off) switches worse vs dashjs_throughput (-3.834, p_adj 9.9e-36), dashjs_dynamic (-1.253, p_adj 0.00066), hlsjs (-7.180, p_adj 2.5e-43), festive (-5.907, p_adj 1e-45), robustmpc (-3.197, p_adj 1.7e-25), pensieve_v12 (-1.322, p_adj 7.2e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.115, p_adj 5.9e-29), hlsjs (-0.232, p_adj 4.4e-43), festive (-0.302, p_adj 1.1e-47), robustmpc (-0.119, p_adj 7.3e-22), pensieve_v12 (-0.056, p_adj 2e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.052, p_adj 9.6e-25), hlsjs (-3.225, p_adj 6.8e-40), festive (-3.100, p_adj 1.1e-39), robustmpc (-2.211, p_adj 7.6e-28)


### v3pool / rl_ab6_ev48
* A1 per-session pooled vs pensieve_ctrl13: won 157/289, median +0.008, p 0.085
* A1 per-session easy vs dashjs_throughput: won 8/11, median +0.537, p 0.05
* A1 mean easy vs hlsjs: tie (+1.213, p 0.058)
* A1 per-session easy vs hlsjs: won 8/11, median +0.564, p 0.05
* A1 mean easy vs pensieve_v12: tie (+0.083, p 0.61)
* A1 per-session easy vs pensieve_v12: won 8/11, median +0.184, p 0.32
* A1 mean easy vs pensieve_ctrl13: tie (+0.060, p 0.8)
* A1 per-session easy vs pensieve_ctrl13: won 8/11, median +0.204, p 0.29
* A1 mean medium vs pensieve_v12: tie (+0.179, p 0.12)
* A1 per-session medium vs pensieve_ctrl13: won 102/184, median +0.008, p 0.38
* A1 per-session hard vs bola: won 43/94, median -0.126, p 0.2
* A1 per-session hard vs pensieve_ctrl13: won 47/94, median -0.004, p 0.12
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.322
* A1 scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.354
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.186
* A1 scenario norway_3g:bus per-session vs pensieve_v12: won 4/11, median -0.008
* A1 scenario norway_3g:bus per-session vs pensieve_ctrl13: won 2/11, median -0.049
* A1 scenario norway_3g:train per-session vs bola: won 7/19, median -0.139
* A1 scenario norway_3g:train per-session vs festive: won 9/19, median -0.037
* A1 scenario norway_3g:train per-session vs pensieve_ctrl13: won 9/19, median -0.012
* A1 scenario ireland_5g:driving per-session vs dashjs_throughput: won 18/37, median -0.009
* A1 scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.410
* A1 scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* A1 scenario norway_3g:ferry per-session vs festive: won 7/21, median -0.116
* A1 scenario norway_3g:ferry per-session vs pensieve_v12: won 10/21, median -0.012
* A1 scenario norway_3g:ferry per-session vs pensieve_ctrl13: won 10/21, median -0.065
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.174
* A1 scenario norway_3g:metro per-session vs festive: won 6/14, median -0.082
* A1 scenario norway_3g:metro per-session vs pensieve_v12: won 6/14, median -0.007
* A1 scenario norway_3g:metro per-session vs pensieve_ctrl13: won 3/14, median -0.089
* A1 scenario norway_3g:tram per-session vs bola: won 27/107, median -0.102
* A1 scenario norway_3g:tram per-session vs festive: won 42/107, median -0.053
* A1 scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.001
* A1 scenario belgium_4g:car: 14.032 vs best competitor 14.100
* A1 scenario norway_3g:bus: 0.238 vs best competitor 0.274
* A1 scenario norway_3g:train: -1.251 vs best competitor -1.244
* A1 scenario norway_3g:ferry: -2.020 vs best competitor -2.003
* A1 scenario norway_3g:metro: -5.980 vs best competitor -5.879
* A1 scenario norway_3g:car: 0.177 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 10.907 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 12.391 vs best competitor 12.498
* A1 scenario belgium_4g:train: 6.547 vs best competitor 8.808
* A1 scenario norway_3g:tram: -0.934 vs best competitor -0.926
* A2 log_qoe worse vs dashjs_throughput (-0.126, p_adj 2.3e-14), bola (-0.127, p_adj 2.3e-10), dashjs_dynamic (-0.070, p_adj 5.8e-06), robustmpc (-0.076, p_adj 1e-06)
* A2 p1203_o46 worse vs dashjs_throughput (-0.042, p_adj 0.006)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.423, p_adj 9.4e-30), dashjs_dynamic (-0.163, p_adj 2.5e-15), bba0 (-0.758, p_adj 6.4e-30), pensieve_v12 (-0.204, p_adj 0.00054), pensieve_ctrl13 (-0.220, p_adj 0.0012)
* C (trade-off) switches worse vs dashjs_throughput (-4.301, p_adj 3.3e-38), bola (-0.806, p_adj 0.027), dashjs_dynamic (-1.720, p_adj 1.3e-05), hlsjs (-7.647, p_adj 2.6e-43), festive (-6.374, p_adj 2.4e-45), robustmpc (-3.664, p_adj 9.3e-30), pensieve_v12 (-1.789, p_adj 4.4e-12)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.129, p_adj 1.6e-29), hlsjs (-0.246, p_adj 1.6e-43), festive (-0.316, p_adj 6e-47), robustmpc (-0.133, p_adj 2.1e-21), pensieve_v12 (-0.070, p_adj 2.1e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.526, p_adj 3.8e-29), hlsjs (-3.699, p_adj 1.6e-40), festive (-3.574, p_adj 3.1e-40), robustmpc (-2.685, p_adj 3.6e-31)


## Overall: PASS on all three parts

* E: no (none)
* ab4: no (none)
* open: no (none)
* rl: no (none)
* rl_ab4: no (none)
* rl_ab6: no (none)
* rl_ab8: no (none)
* rl_ev48: no (none)
* rl_ad3: no (none)
* rl_ab6_ev48: no (none)
