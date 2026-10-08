# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d20/rows.json


## all (n=879); good-QoE competitors for B: robustmpc, pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 5 | 1 | 6 | no |
| ow05_ff12 | 2 | 1 | 0 | no |
| fq05 | 27 | 6 | 0 | no |
| fq10 | 18 | 2 | 0 | no |
| fq20 | 11 | 2 | 0 | no |
| fq05_m2 | 32 | 7 | 0 | no |
| fq10_m2 | 22 | 4 | 0 | no |
| fq20_m2 | 12 | 2 | 0 | no |
| E_fq10 | 14 | 1 | 4 | no |
| E_fq20 | 12 | 1 | 6 | no |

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


### all / fq05
* A1 mean easy vs bba0: tie (+0.070, p 0.83)
* A1 per-session easy vs bba0: won 24/37, median +0.265, p 0.25
* A1 mean easy vs pensieve_v12: tie (+1.107, p 0.056)
* A1 mean easy vs pensieve_ctrl13: tie (+0.961, p 0.079)
* A1 per-session easy vs pensieve_ctrl13: won 25/37, median +0.296, p 0.064
* A1 mean hard vs bola: tie (+0.249, p 0.056)
* A1 per-session hard vs bola: won 178/335, median +0.031, p 0.061
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.082
* A1 scenario ireland_5g:driving per-session vs dashjs_throughput: won 17/37, median -0.510
* A1 scenario ireland_5g:driving per-session vs bola: won 18/37, median -0.039
* A1 scenario ireland_5g:driving per-session vs bba0: won 12/37, median -1.043
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.090
* A1 scenario norway_3g:tram per-session vs bola: won 50/107, median -0.022
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.163
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.410
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.213
* A1 scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.165
* A1 scenario belgium_4g:bus: 12.819 vs best competitor 13.966
* A1 scenario norway_3g:train: -1.424 vs best competitor -1.244
* A1 scenario ireland_5g:driving: 4.698 vs best competitor 5.205
* A1 scenario norway_3g:metro: -6.078 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 10.744 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 12.443 vs best competitor 12.498
* A1 scenario belgium_4g:train: 6.733 vs best competitor 8.808
* A1 scenario ireland_4g:pedestrian_B: 8.844 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 1.988 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -5.722 vs best competitor -5.340
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.279, p_adj 0.0094)
* A2 log_qoe worse vs dashjs_throughput (-0.026, p_adj 0.00045), bola (-0.047, p_adj 0.027)
* A2 p1203_o46 worse vs dashjs_throughput (-0.081, p_adj 3.7e-16), bola (-0.006, p_adj 0.00014), dashjs_dynamic (-0.067, p_adj 9e-11)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.734, p_adj 6.6e-54), dashjs_dynamic (-0.367, p_adj 4e-09), bba0 (-1.194, p_adj 6.3e-60), pensieve_v12 (-0.071, p_adj 1.3e-08)
* C (trade-off) switches worse vs dashjs_throughput (-3.011, p_adj 9.6e-67), hlsjs (-7.627, p_adj 7.9e-132), festive (-6.452, p_adj 7.9e-132), robustmpc (-2.703, p_adj 6.5e-54), pensieve_v12 (-1.346, p_adj 4.9e-17), pensieve_ctrl13 (-1.088, p_adj 1.3e-11)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.140, p_adj 3e-43), hlsjs (-0.376, p_adj 9.1e-131), festive (-0.464, p_adj 2.3e-137), robustmpc (-0.152, p_adj 1.7e-46), pensieve_v12 (-0.133, p_adj 2.1e-34), pensieve_ctrl13 (-0.119, p_adj 1.5e-23)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.481, p_adj 9.9e-77), hlsjs (-3.931, p_adj 5.7e-122), festive (-3.842, p_adj 9.8e-122), robustmpc (-2.881, p_adj 5.3e-97), pensieve_v12 (-0.767, p_adj 1.9e-12), pensieve_ctrl13 (-0.515, p_adj 3.8e-07)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.067, p_adj 2.7e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.126, p_adj 0.022), festive (-0.295, p_adj 0.047)


### all / fq10
* A1 mean easy vs bba0: tie (+0.366, p 0.16)
* A1 per-session easy vs bba0: won 26/37, median +0.265, p 0.084
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_5g:driving per-session vs bba0: won 14/37, median -0.692
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.024
* A1 scenario norway_3g:tram per-session vs bola: won 50/107, median -0.020
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.288
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.059
* A1 scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.071
* A1 scenario belgium_4g:bus: 13.757 vs best competitor 13.966
* A1 scenario norway_3g:train: -1.421 vs best competitor -1.244
* A1 scenario ireland_5g:driving: 5.190 vs best competitor 5.205
* A1 scenario belgium_4g:bicycle: 11.289 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.169 vs best competitor 8.808
* A1 scenario ireland_4g:pedestrian_B: 9.192 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.022 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -5.555 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.064, p_adj 7.8e-12), dashjs_dynamic (-0.049, p_adj 4.2e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.583, p_adj 1.8e-41), dashjs_dynamic (-0.216, p_adj 0.0029), bba0 (-1.043, p_adj 7.5e-55), pensieve_ctrl13 (-0.191, p_adj 0.0012)
* C (trade-off) switches worse vs dashjs_throughput (-3.067, p_adj 1.2e-73), hlsjs (-7.683, p_adj 9.2e-132), festive (-6.507, p_adj 7.6e-134), robustmpc (-2.759, p_adj 3.4e-57), pensieve_v12 (-1.402, p_adj 3e-19), pensieve_ctrl13 (-1.143, p_adj 1.6e-13)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.149, p_adj 2.7e-51), hlsjs (-0.384, p_adj 1.9e-130), festive (-0.472, p_adj 3.6e-140), robustmpc (-0.160, p_adj 6.3e-54), pensieve_v12 (-0.142, p_adj 6.9e-41), pensieve_ctrl13 (-0.127, p_adj 1.5e-28)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.333, p_adj 1.2e-76), hlsjs (-3.783, p_adj 9e-122), festive (-3.694, p_adj 9e-122), robustmpc (-2.733, p_adj 7.3e-95), pensieve_v12 (-0.619, p_adj 7.2e-10), pensieve_ctrl13 (-0.367, p_adj 2.2e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.080, p_adj 5.7e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.169, p_adj 0.0035), festive (-0.338, p_adj 0.019)


### all / fq20
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.184
* A1 scenario norway_3g:tram per-session vs bola: won 52/107, median -0.012
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.196
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.059
* A1 scenario ireland_4g:train_A per-session vs bola: won 19/42, median -0.048
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.348 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.309 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -5.352 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.045, p_adj 1.1e-07), dashjs_dynamic (-0.031, p_adj 0.00064)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.412, p_adj 1.4e-30), bba0 (-0.872, p_adj 4.9e-49), pensieve_ctrl13 (-0.020, p_adj 1.2e-07)
* C (trade-off) switches worse vs dashjs_throughput (-3.238, p_adj 4.4e-80), hlsjs (-7.853, p_adj 9.1e-132), festive (-6.678, p_adj 6.3e-136), robustmpc (-2.929, p_adj 1.3e-63), pensieve_v12 (-1.572, p_adj 4.9e-24), pensieve_ctrl13 (-1.314, p_adj 3.6e-17)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.166, p_adj 2.3e-64), hlsjs (-0.402, p_adj 2.9e-130), festive (-0.490, p_adj 5.4e-142), robustmpc (-0.177, p_adj 1.1e-66), pensieve_v12 (-0.159, p_adj 1.6e-53), pensieve_ctrl13 (-0.145, p_adj 1.1e-36)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.309, p_adj 2.3e-76), hlsjs (-3.759, p_adj 1.2e-121), festive (-3.670, p_adj 1.1e-121), robustmpc (-2.709, p_adj 4.5e-95), pensieve_v12 (-0.595, p_adj 8.2e-10), pensieve_ctrl13 (-0.344, p_adj 2.9e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.030, p_adj 0.034), festive (-0.084, p_adj 1.6e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.236, p_adj 0.00095), festive (-0.405, p_adj 0.0047)


### all / fq05_m2
* A1 mean easy vs dashjs_throughput: tie (+0.514, p 0.13)
* A1 mean easy vs bba0: tie (-0.064, p 0.86)
* A1 per-session easy vs bba0: won 24/37, median +0.265, p 0.41
* A1 mean easy vs pensieve_v12: tie (+0.973, p 0.11)
* A1 per-session easy vs pensieve_v12: won 26/37, median +0.265, p 0.073
* A1 mean easy vs pensieve_ctrl13: tie (+0.827, p 0.15)
* A1 per-session easy vs pensieve_ctrl13: won 26/37, median +0.296, p 0.081
* A1 mean hard vs bola: tie (+0.226, p 0.07)
* A1 per-session hard vs bola: won 162/335, median -0.004, p 0.55
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.170
* A1 scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.123
* A1 scenario ireland_5g:driving per-session vs dashjs_throughput: won 15/37, median -0.696
* A1 scenario ireland_5g:driving per-session vs bola: won 16/37, median -0.345
* A1 scenario ireland_5g:driving per-session vs bba0: won 11/37, median -1.840
* A1 scenario norway_3g:metro per-session vs bola: won 2/14, median -0.079
* A1 scenario norway_3g:tram per-session vs bola: won 48/107, median -0.024
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.302
* A1 scenario ireland_4g:bus_A per-session vs bola: won 2/17, median -0.419
* A1 scenario ireland_4g:bus_A per-session vs robustmpc: won 8/17, median -0.069
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.139
* A1 scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.110
* A1 scenario belgium_4g:bus: 12.214 vs best competitor 13.966
* A1 scenario belgium_4g:tram: 10.581 vs best competitor 10.857
* A1 scenario ireland_5g:static: 10.936 vs best competitor 11.180
* A1 scenario norway_3g:train: -1.438 vs best competitor -1.244
* A1 scenario ireland_5g:driving: 4.269 vs best competitor 5.205
* A1 scenario norway_3g:metro: -5.951 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 10.775 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 11.899 vs best competitor 12.498
* A1 scenario belgium_4g:train: 7.207 vs best competitor 8.808
* A1 scenario ireland_4g:pedestrian_B: 8.737 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 1.774 vs best competitor 2.701
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.412, p_adj 8.2e-06), pensieve_ctrl13 (-0.101, p_adj 0.0005)
* A2 log_qoe worse vs dashjs_throughput (-0.042, p_adj 1.6e-06), bola (-0.063, p_adj 0.00015)
* A2 p1203_o46 worse vs dashjs_throughput (-0.091, p_adj 3.3e-19), bola (-0.016, p_adj 0.008), dashjs_dynamic (-0.077, p_adj 1.2e-13)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.878, p_adj 3e-66), bola (-0.072, p_adj 0.019), dashjs_dynamic (-0.512, p_adj 4e-20), bba0 (-1.339, p_adj 3.8e-66), pensieve_v12 (-0.216, p_adj 6.2e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.139, p_adj 1.9e-70), hlsjs (-7.754, p_adj 5e-133), festive (-6.579, p_adj 6.6e-133), robustmpc (-2.830, p_adj 3.6e-58), pensieve_v12 (-1.473, p_adj 4.1e-18), pensieve_ctrl13 (-1.215, p_adj 1.5e-12)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.148, p_adj 2.4e-43), hlsjs (-0.384, p_adj 8.8e-132), festive (-0.472, p_adj 6.7e-137), robustmpc (-0.160, p_adj 7.5e-49), pensieve_v12 (-0.141, p_adj 3.8e-36), pensieve_ctrl13 (-0.127, p_adj 1.3e-24)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.747, p_adj 9.9e-86), hlsjs (-4.197, p_adj 1.2e-125), festive (-4.108, p_adj 3.4e-125), robustmpc (-3.147, p_adj 6.1e-105), pensieve_v12 (-1.033, p_adj 2.6e-17), pensieve_ctrl13 (-0.782, p_adj 2.9e-11)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.042, p_adj 0.0059)


### all / fq10_m2
* A1 mean easy vs bba0: tie (+0.321, p 0.23)
* A1 per-session easy vs bba0: won 26/37, median +0.265, p 0.11
* A1 per-session hard vs bola: won 171/335, median +0.006, p 0.077
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_5g:driving per-session vs dashjs_throughput: won 18/37, median -0.053
* A1 scenario ireland_5g:driving per-session vs bola: won 17/37, median -0.039
* A1 scenario ireland_5g:driving per-session vs bba0: won 13/37, median -0.969
* A1 scenario norway_3g:metro per-session vs bola: won 2/14, median -0.090
* A1 scenario norway_3g:tram per-session vs bola: won 50/107, median -0.022
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* A1 scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.437
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.046
* A1 scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.123
* A1 scenario belgium_4g:bus: 13.578 vs best competitor 13.966
* A1 scenario norway_3g:train: -1.428 vs best competitor -1.244
* A1 scenario ireland_5g:driving: 4.861 vs best competitor 5.205
* A1 scenario norway_3g:metro: -6.084 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 10.911 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.624 vs best competitor 8.808
* A1 scenario ireland_4g:pedestrian_B: 9.150 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 1.732 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -5.616 vs best competitor -5.340
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.240, p_adj 0.012)
* A2 log_qoe worse vs dashjs_throughput (-0.012, p_adj 0.0025)
* A2 p1203_o46 worse vs dashjs_throughput (-0.071, p_adj 1.9e-15), dashjs_dynamic (-0.057, p_adj 2.8e-10)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.678, p_adj 1.2e-53), dashjs_dynamic (-0.311, p_adj 8.7e-09), bba0 (-1.138, p_adj 8e-59), pensieve_v12 (-0.015, p_adj 5.9e-10)
* C (trade-off) switches worse vs dashjs_throughput (-3.248, p_adj 2.4e-76), hlsjs (-7.863, p_adj 1.9e-132), festive (-6.688, p_adj 2.6e-133), robustmpc (-2.940, p_adj 1.2e-60), pensieve_v12 (-1.582, p_adj 7.7e-22), pensieve_ctrl13 (-1.324, p_adj 2.2e-15)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.156, p_adj 7e-53), hlsjs (-0.392, p_adj 6.8e-132), festive (-0.480, p_adj 9.6e-139), robustmpc (-0.168, p_adj 1.1e-54), pensieve_v12 (-0.149, p_adj 1.5e-40), pensieve_ctrl13 (-0.135, p_adj 1.9e-28)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.598, p_adj 2.2e-80), hlsjs (-4.048, p_adj 2.4e-123), festive (-3.959, p_adj 2.6e-123), robustmpc (-2.998, p_adj 5.1e-100), pensieve_v12 (-0.884, p_adj 3.4e-15), pensieve_ctrl13 (-0.633, p_adj 5.1e-09)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.061, p_adj 0.00012)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.162, p_adj 0.02), festive (-0.331, p_adj 0.032)


### all / fq20_m2
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.547
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.038
* A1 scenario norway_3g:tram per-session vs bola: won 50/107, median -0.022
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.345
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.059
* A1 scenario ireland_4g:train_A per-session vs bola: won 19/42, median -0.048
* A1 scenario norway_3g:train: -1.412 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.416 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.278 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 2.138 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -5.443 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.048, p_adj 1.6e-09), dashjs_dynamic (-0.034, p_adj 5.7e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.473, p_adj 7.2e-38), bba0 (-0.933, p_adj 9.9e-52), pensieve_ctrl13 (-0.081, p_adj 1.1e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.321, p_adj 9.3e-82), hlsjs (-7.936, p_adj 2.5e-132), festive (-6.761, p_adj 1.9e-135), robustmpc (-3.013, p_adj 1.6e-64), pensieve_v12 (-1.655, p_adj 8.4e-25), pensieve_ctrl13 (-1.397, p_adj 1.6e-18)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.173, p_adj 2.5e-64), hlsjs (-0.408, p_adj 8.7e-131), festive (-0.497, p_adj 5.2e-142), robustmpc (-0.184, p_adj 1.7e-66), pensieve_v12 (-0.166, p_adj 1.7e-52), pensieve_ctrl13 (-0.152, p_adj 2.2e-37)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.464, p_adj 4e-79), hlsjs (-3.914, p_adj 5.6e-123), festive (-3.825, p_adj 5.6e-123), robustmpc (-2.863, p_adj 4.4e-98), pensieve_v12 (-0.750, p_adj 9.1e-13), pensieve_ctrl13 (-0.498, p_adj 1.3e-07)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.075, p_adj 1.5e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.222, p_adj 0.0034), festive (-0.391, p_adj 0.01)


### all / E_fq10
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.051
* A1 scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.327
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.078
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.351
* A1 scenario ireland_4g:train_A per-session vs bola: won 18/42, median -0.111
* A1 scenario belgium_4g:bus: 13.794 vs best competitor 13.966
* A1 scenario norway_3g:train: -1.520 vs best competitor -1.244
* A1 scenario norway_3g:metro: -6.269 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 11.413 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 12.440 vs best competitor 12.498
* A1 scenario belgium_4g:train: 8.109 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 1.825 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -6.122 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.029, p_adj 0.039)
* B rebuffer_s worse vs robustmpc (-0.691, p_adj 8.3e-12)
* B stall_events worse vs robustmpc (-0.213, p_adj 1.4e-13)
* B any_stall worse vs robustmpc (-0.115, p_adj 1.7e-11), pensieve_v12 (-0.061, p_adj 0.00025)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.655, p_adj 4.6e-23)
* C (trade-off) switches worse vs dashjs_throughput (-3.615, p_adj 2.2e-82), hlsjs (-8.231, p_adj 1e-132), festive (-7.056, p_adj 4.3e-138), robustmpc (-3.307, p_adj 5.9e-67), pensieve_v12 (-1.950, p_adj 9.6e-28), pensieve_ctrl13 (-1.692, p_adj 5.8e-24)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.212, p_adj 1e-72), hlsjs (-0.448, p_adj 5.8e-132), festive (-0.536, p_adj 2.7e-142), robustmpc (-0.224, p_adj 5e-75), pensieve_v12 (-0.205, p_adj 6.7e-59), pensieve_ctrl13 (-0.191, p_adj 3.3e-48)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.894, p_adj 8e-88), hlsjs (-4.344, p_adj 5e-125), festive (-4.255, p_adj 7.9e-125), robustmpc (-3.294, p_adj 3e-104), pensieve_v12 (-1.180, p_adj 4.1e-21), pensieve_ctrl13 (-0.928, p_adj 4.3e-15)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.524, p_adj 3.3e-11), festive (-0.420, p_adj 3.6e-06)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.147, p_adj 1.2e-07), festive (-0.073, p_adj 0.0005)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.123, p_adj 6.7e-15), dashjs_dynamic (-0.083, p_adj 8.6e-08), festive (-0.177, p_adj 3.4e-23)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.541, p_adj 3.9e-15), festive (-0.710, p_adj 7.3e-11)


### all / E_fq20
* A1 mean hard vs bola: tie (+0.324, p 0.25)
* A1 mean hard vs robustmpc: tie (+0.504, p 0.057)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.488
* A1 scenario ireland_4g:bus_A per-session vs robustmpc: won 8/17, median -0.336
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.020
* A1 scenario norway_3g:train: -1.503 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.978 vs best competitor -5.879
* A1 scenario belgium_4g:train: 8.606 vs best competitor 8.808
* A1 scenario ireland_4g:bus_A: 1.898 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -6.249 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.027, p_adj 1.2e-11)
* B rebuffer_s worse vs robustmpc (-1.335, p_adj 3.7e-18)
* B stall_events worse vs robustmpc (-0.284, p_adj 1.2e-19)
* B any_stall worse vs robustmpc (-0.143, p_adj 3.9e-16), pensieve_v12 (-0.090, p_adj 9.3e-08), pensieve_ctrl13 (-0.041, p_adj 0.0097)
* B longest_stall_s worse vs robustmpc (-0.311, p_adj 8.1e-09)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.389, p_adj 5e-12)
* C (trade-off) switches worse vs dashjs_throughput (-3.622, p_adj 2.4e-87), hlsjs (-8.238, p_adj 7.3e-131), festive (-7.063, p_adj 2.4e-138), robustmpc (-3.314, p_adj 1.5e-68), pensieve_v12 (-1.957, p_adj 6e-30), pensieve_ctrl13 (-1.699, p_adj 1.9e-25)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.220, p_adj 6.2e-85), hlsjs (-0.455, p_adj 3.7e-131), festive (-0.544, p_adj 2.1e-143), robustmpc (-0.231, p_adj 3.7e-84), pensieve_v12 (-0.213, p_adj 1.3e-68), pensieve_ctrl13 (-0.198, p_adj 2.6e-56)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.664, p_adj 7.7e-85), hlsjs (-4.114, p_adj 2.1e-123), festive (-4.025, p_adj 2.1e-123), robustmpc (-3.064, p_adj 5.6e-103), pensieve_v12 (-0.950, p_adj 4.3e-18), pensieve_ctrl13 (-0.699, p_adj 3.9e-12)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-1.168, p_adj 4.6e-17), festive (-1.064, p_adj 1.3e-10)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.218, p_adj 3.1e-13), festive (-0.144, p_adj 9.7e-07)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.151, p_adj 4.7e-20), dashjs_dynamic (-0.111, p_adj 3.8e-12), hlsjs (-0.047, p_adj 0.0055), festive (-0.206, p_adj 1.4e-28)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.936, p_adj 1.8e-19), festive (-1.105, p_adj 1.7e-14)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| ow05_ff12 | 1 | 2 | 5 | no |
| fq05 | 12 | 4 | 2 | no |
| fq10 | 9 | 3 | 3 | no |
| fq20 | 7 | 2 | 3 | no |
| fq05_m2 | 14 | 6 | 0 | no |
| fq10_m2 | 11 | 4 | 2 | no |
| fq20_m2 | 7 | 3 | 3 | no |
| E_fq10 | 4 | 2 | 8 | no |
| E_fq20 | 7 | 2 | 8 | no |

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


### irish4g / fq05
* A1 mean easy vs bba0: tie (+0.036, p 0.93)
* A1 per-session easy vs bba0: won 15/26, median +0.204, p 0.52
* A1 per-session easy vs pensieve_ctrl13: won 17/26, median +0.296, p 0.058
* A1 mean hard vs bola: tie (+0.281, p 0.099)
* A1 per-session hard vs bola: won 129/241, median +0.057, p 0.12
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.163
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.410
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.213
* A1 scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.165
* A1 scenario ireland_4g:pedestrian_B: 8.844 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 1.988 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -5.722 vs best competitor -5.340
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.316, p_adj 0.00016)
* A2 log_qoe worse vs dashjs_throughput (-0.022, p_adj 0.0069)
* A2 p1203_o46 worse vs dashjs_throughput (-0.120, p_adj 3.8e-20), dashjs_dynamic (-0.109, p_adj 1.2e-17)
* B any_stall worse vs bola (-0.049, p_adj 0.0071)
* B longest_stall_s worse vs bola (-0.199, p_adj 0.0086)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.866, p_adj 3e-45), dashjs_dynamic (-0.447, p_adj 2.9e-08), bba0 (-1.388, p_adj 1.4e-42)
* C (trade-off) switches worse vs dashjs_throughput (-2.656, p_adj 5.8e-39), hlsjs (-7.893, p_adj 7e-90), festive (-6.766, p_adj 3.3e-90), robustmpc (-2.508, p_adj 4.7e-32), pensieve_v12 (-1.405, p_adj 4.4e-13), pensieve_ctrl13 (-1.800, p_adj 1e-19)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.149, p_adj 5.1e-24), hlsjs (-0.442, p_adj 8e-90), festive (-0.539, p_adj 2.8e-93), robustmpc (-0.163, p_adj 7.5e-30), pensieve_v12 (-0.167, p_adj 2.1e-27), pensieve_ctrl13 (-0.181, p_adj 1.9e-28)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.286, p_adj 8.5e-48), hlsjs (-3.871, p_adj 1.2e-82), festive (-3.800, p_adj 1.2e-82), robustmpc (-2.803, p_adj 4e-65), pensieve_v12 (-0.924, p_adj 5.1e-13), pensieve_ctrl13 (-1.008, p_adj 1.3e-13)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.124, p_adj 1.1e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.355, p_adj 0.0059)


### irish4g / fq10
* A1 mean easy vs bba0: tie (+0.277, p 0.41)
* A1 per-session easy vs bba0: won 17/26, median +0.265, p 0.27
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.288
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.059
* A1 scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.071
* A1 scenario ireland_4g:pedestrian_B: 9.192 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.022 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -5.555 vs best competitor -5.340
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.201, p_adj 0.027)
* A2 p1203_o46 worse vs dashjs_throughput (-0.097, p_adj 1.2e-15), dashjs_dynamic (-0.085, p_adj 2.3e-13)
* B any_stall worse vs robustmpc (-0.049, p_adj 0.0073), bola (-0.063, p_adj 0.00046)
* B longest_stall_s worse vs bola (-0.277, p_adj 0.00053)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.731, p_adj 9.1e-39), dashjs_dynamic (-0.312, p_adj 0.00026), bba0 (-1.253, p_adj 1.1e-39)
* C (trade-off) switches worse vs dashjs_throughput (-2.761, p_adj 6.9e-45), hlsjs (-7.998, p_adj 1.5e-90), festive (-6.871, p_adj 2.2e-92), robustmpc (-2.614, p_adj 2.4e-36), pensieve_v12 (-1.510, p_adj 2e-15), pensieve_ctrl13 (-1.905, p_adj 1.8e-23)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.159, p_adj 3.2e-29), hlsjs (-0.452, p_adj 3e-90), festive (-0.550, p_adj 3.4e-95), robustmpc (-0.174, p_adj 9.5e-37), pensieve_v12 (-0.178, p_adj 2.5e-32), pensieve_ctrl13 (-0.192, p_adj 2.9e-33)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.163, p_adj 5.3e-48), hlsjs (-3.747, p_adj 5.1e-84), festive (-3.676, p_adj 5.1e-84), robustmpc (-2.680, p_adj 1e-64), pensieve_v12 (-0.800, p_adj 2.7e-11), pensieve_ctrl13 (-0.885, p_adj 4.4e-12)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.137, p_adj 3.2e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.432, p_adj 0.0007)


### irish4g / fq20
* A1 mean easy vs bba0: tie (+0.408, p 0.19)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.12
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.196
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.059
* A1 scenario ireland_4g:train_A per-session vs bola: won 19/42, median -0.048
* A1 scenario ireland_4g:bus_A: 2.309 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -5.352 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.071, p_adj 1.3e-10), dashjs_dynamic (-0.060, p_adj 1.6e-08)
* B any_stall worse vs robustmpc (-0.056, p_adj 0.0025), bola (-0.069, p_adj 0.00011)
* B longest_stall_s worse vs bola (-0.349, p_adj 0.00018)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.536, p_adj 7.5e-31), bba0 (-1.057, p_adj 9.8e-36), pensieve_ctrl13 (-0.051, p_adj 0.011)
* C (trade-off) switches worse vs dashjs_throughput (-3.044, p_adj 9.9e-52), hlsjs (-8.281, p_adj 9.8e-91), festive (-7.154, p_adj 1.6e-93), robustmpc (-2.897, p_adj 8.5e-43), pensieve_v12 (-1.793, p_adj 2.7e-21), pensieve_ctrl13 (-2.188, p_adj 6.5e-30)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.188, p_adj 6.8e-41), hlsjs (-0.481, p_adj 2.2e-90), festive (-0.579, p_adj 2.7e-96), robustmpc (-0.203, p_adj 1.2e-48), pensieve_v12 (-0.207, p_adj 2.5e-44), pensieve_ctrl13 (-0.221, p_adj 2.7e-44)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.181, p_adj 5.9e-49), hlsjs (-3.766, p_adj 3.6e-84), festive (-3.695, p_adj 2.6e-84), robustmpc (-2.698, p_adj 9.1e-66), pensieve_v12 (-0.819, p_adj 6.3e-12), pensieve_ctrl13 (-0.903, p_adj 8e-13)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.144, p_adj 2.9e-12)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.505, p_adj 0.0002)


### irish4g / fq05_m2
* A1 mean easy vs bba0: tie (-0.038, p 0.93)
* A1 per-session easy vs bba0: won 15/26, median +0.204, p 0.71
* A1 per-session easy vs pensieve_v12: won 18/26, median +0.327, p 0.058
* A1 mean easy vs pensieve_ctrl13: tie (+1.424, p 0.06)
* A1 per-session easy vs pensieve_ctrl13: won 18/26, median +0.296, p 0.058
* A1 mean hard vs bola: tie (+0.310, p 0.052)
* A1 per-session hard vs bola: won 118/241, median -0.004, p 0.43
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.302
* A1 scenario ireland_4g:bus_A per-session vs bola: won 2/17, median -0.419
* A1 scenario ireland_4g:bus_A per-session vs robustmpc: won 8/17, median -0.069
* A1 scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.139
* A1 scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.110
* A1 scenario ireland_4g:pedestrian_B: 8.737 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 1.774 vs best competitor 2.701
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.431, p_adj 1.1e-07), pensieve_ctrl13 (-0.022, p_adj 0.0048)
* A2 log_qoe worse vs dashjs_throughput (-0.035, p_adj 0.00043), bola (-0.065, p_adj 0.02)
* A2 p1203_o46 worse vs dashjs_throughput (-0.128, p_adj 1.6e-23), dashjs_dynamic (-0.117, p_adj 3.1e-20)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.998, p_adj 5.5e-53), dashjs_dynamic (-0.579, p_adj 1.9e-15), bba0 (-1.520, p_adj 1.1e-46), pensieve_v12 (-0.118, p_adj 0.0044)
* C (trade-off) switches worse vs dashjs_throughput (-2.781, p_adj 8.1e-41), hlsjs (-8.019, p_adj 1.2e-90), festive (-6.892, p_adj 5.3e-91), robustmpc (-2.634, p_adj 1.9e-34), pensieve_v12 (-1.531, p_adj 3.5e-13), pensieve_ctrl13 (-1.925, p_adj 2e-20)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.153, p_adj 7.9e-24), hlsjs (-0.446, p_adj 1.9e-90), festive (-0.543, p_adj 1.1e-92), robustmpc (-0.167, p_adj 1e-30), pensieve_v12 (-0.171, p_adj 9.1e-28), pensieve_ctrl13 (-0.185, p_adj 7.8e-29)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.580, p_adj 4e-53), hlsjs (-4.164, p_adj 5.7e-85), festive (-4.093, p_adj 7.9e-85), robustmpc (-3.097, p_adj 4.1e-71), pensieve_v12 (-1.217, p_adj 1.8e-16), pensieve_ctrl13 (-1.302, p_adj 3.5e-18)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.095, p_adj 6.9e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.184, p_adj 0.032)


### irish4g / fq10_m2
* A1 mean easy vs bba0: tie (+0.248, p 0.46)
* A1 per-session easy vs bba0: won 17/26, median +0.265, p 0.29
* A1 mean hard vs bola: tie (+0.288, p 0.087)
* A1 per-session hard vs bola: won 125/241, median +0.041, p 0.15
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* A1 scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.437
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.046
* A1 scenario ireland_4g:train_A per-session vs bola: won 17/42, median -0.123
* A1 scenario ireland_4g:pedestrian_B: 9.150 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 1.732 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -5.616 vs best competitor -5.340
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.289, p_adj 0.0001)
* A2 log_qoe worse vs dashjs_throughput (-0.006, p_adj 0.019)
* A2 p1203_o46 worse vs dashjs_throughput (-0.105, p_adj 9.7e-20), dashjs_dynamic (-0.094, p_adj 9e-18)
* B any_stall worse vs bola (-0.044, p_adj 0.017)
* B longest_stall_s worse vs bola (-0.256, p_adj 0.0063)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.820, p_adj 1.4e-45), dashjs_dynamic (-0.401, p_adj 3e-08), bba0 (-1.342, p_adj 2.8e-42)
* C (trade-off) switches worse vs dashjs_throughput (-2.942, p_adj 2.7e-47), hlsjs (-8.180, p_adj 9.2e-91), festive (-7.053, p_adj 4.5e-92), robustmpc (-2.795, p_adj 2.9e-38), pensieve_v12 (-1.692, p_adj 5.7e-17), pensieve_ctrl13 (-2.086, p_adj 1.3e-24)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.165, p_adj 7.4e-31), hlsjs (-0.459, p_adj 5.6e-91), festive (-0.556, p_adj 3.5e-94), robustmpc (-0.180, p_adj 1.7e-36), pensieve_v12 (-0.184, p_adj 2.6e-32), pensieve_ctrl13 (-0.198, p_adj 1.1e-33)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.434, p_adj 5.1e-51), hlsjs (-4.019, p_adj 2.3e-84), festive (-3.947, p_adj 2.3e-84), robustmpc (-2.951, p_adj 9.1e-68), pensieve_v12 (-1.071, p_adj 3e-15), pensieve_ctrl13 (-1.156, p_adj 3.7e-16)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.119, p_adj 4.4e-09)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.412, p_adj 0.0028)


### irish4g / fq20_m2
* A1 mean easy vs bba0: tie (+0.373, p 0.24)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.12
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.345
* A1 scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.059
* A1 scenario ireland_4g:train_A per-session vs bola: won 19/42, median -0.048
* A1 scenario ireland_4g:bus_A: 2.138 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -5.443 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.077, p_adj 3.6e-13), bola (-0.001, p_adj 0.02), dashjs_dynamic (-0.065, p_adj 2.2e-10)
* B any_stall worse vs robustmpc (-0.044, p_adj 0.016), bola (-0.058, p_adj 0.0012)
* B longest_stall_s worse vs bola (-0.330, p_adj 0.00062)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.604, p_adj 8.1e-36), dashjs_dynamic (-0.185, p_adj 0.017), bba0 (-1.125, p_adj 1.5e-37)
* C (trade-off) switches worse vs dashjs_throughput (-3.097, p_adj 7.4e-52), hlsjs (-8.334, p_adj 9.9e-91), festive (-7.207, p_adj 2.1e-93), robustmpc (-2.949, p_adj 1.5e-42), pensieve_v12 (-1.846, p_adj 5.7e-21), pensieve_ctrl13 (-2.241, p_adj 2.3e-30)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.191, p_adj 1.8e-40), hlsjs (-0.484, p_adj 2.1e-90), festive (-0.581, p_adj 2.6e-96), robustmpc (-0.206, p_adj 1.3e-47), pensieve_v12 (-0.209, p_adj 4.1e-42), pensieve_ctrl13 (-0.223, p_adj 3.9e-43)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.334, p_adj 2.4e-50), hlsjs (-3.919, p_adj 1.3e-84), festive (-3.847, p_adj 1.3e-84), robustmpc (-2.851, p_adj 3.5e-67), pensieve_v12 (-0.971, p_adj 3e-14), pensieve_ctrl13 (-1.056, p_adj 8.8e-16)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.132, p_adj 5.6e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.485, p_adj 0.00054)


### irish4g / E_fq10
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.351
* A1 scenario ireland_4g:train_A per-session vs bola: won 18/42, median -0.111
* A1 scenario ireland_4g:bus_A: 1.825 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -6.122 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.053, p_adj 0.00051), dashjs_dynamic (-0.042, p_adj 0.023)
* B rebuffer_s worse vs robustmpc (-0.915, p_adj 1.3e-14), bola (-0.835, p_adj 3.6e-15)
* B stall_events worse vs robustmpc (-0.314, p_adj 7.8e-17), bola (-0.256, p_adj 5.9e-13)
* B any_stall worse vs robustmpc (-0.171, p_adj 5e-16), bola (-0.185, p_adj 2.8e-19)
* B longest_stall_s worse vs robustmpc (-0.071, p_adj 0.00044), bola (-0.822, p_adj 9.3e-17)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.737, p_adj 1e-13)
* C (trade-off) switches worse vs dashjs_throughput (-3.286, p_adj 6.9e-51), hlsjs (-8.524, p_adj 1.2e-90), festive (-7.397, p_adj 8.1e-95), robustmpc (-3.139, p_adj 1.8e-42), pensieve_v12 (-2.036, p_adj 1.6e-20), pensieve_ctrl13 (-2.431, p_adj 6.6e-33)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.233, p_adj 2.1e-46), hlsjs (-0.526, p_adj 1.2e-90), festive (-0.623, p_adj 2e-96), robustmpc (-0.248, p_adj 3.5e-52), pensieve_v12 (-0.251, p_adj 9.2e-47), pensieve_ctrl13 (-0.265, p_adj 3.1e-50)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.751, p_adj 5.9e-56), hlsjs (-4.336, p_adj 6.1e-85), festive (-4.264, p_adj 6.1e-85), robustmpc (-3.268, p_adj 5.4e-71), pensieve_v12 (-1.388, p_adj 6.7e-20), pensieve_ctrl13 (-1.473, p_adj 3.4e-23)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.738, p_adj 7.8e-10)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.207, p_adj 1.3e-08)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.129, p_adj 8.7e-11), hlsjs (-0.063, p_adj 0.0013), festive (-0.259, p_adj 1.6e-28), pensieve_v12 (-0.063, p_adj 0.005)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.978, p_adj 9.8e-14)


### irish4g / E_fq20
* A1 mean hard vs bola: tie (+0.143, p 0.71)
* A1 mean hard vs robustmpc: tie (+0.330, p 0.37)
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.488
* A1 scenario ireland_4g:bus_A per-session vs robustmpc: won 8/17, median -0.336
* A1 scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.020
* A1 scenario ireland_4g:bus_A: 1.898 vs best competitor 2.701
* A1 scenario ireland_4g:train_A: -6.249 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.489, p_adj 0.0034), robustmpc (-0.103, p_adj 4.2e-11)
* B rebuffer_s worse vs robustmpc (-1.842, p_adj 1.1e-21), bola (-1.762, p_adj 1.7e-21)
* B stall_events worse vs robustmpc (-0.402, p_adj 7.1e-23), bola (-0.344, p_adj 2.3e-19)
* B any_stall worse vs robustmpc (-0.205, p_adj 3.6e-20), bola (-0.219, p_adj 5.6e-24)
* B longest_stall_s worse vs robustmpc (-0.632, p_adj 0.034), bola (-1.383, p_adj 2.6e-21)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.441, p_adj 4.9e-07)
* C (trade-off) switches worse vs dashjs_throughput (-3.441, p_adj 2.2e-56), hlsjs (-8.678, p_adj 3.4e-90), festive (-7.551, p_adj 3e-95), robustmpc (-3.293, p_adj 4e-46), pensieve_v12 (-2.190, p_adj 2e-25), pensieve_ctrl13 (-2.585, p_adj 5.8e-38)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.255, p_adj 1.4e-56), hlsjs (-0.548, p_adj 7.8e-91), festive (-0.645, p_adj 7.9e-97), robustmpc (-0.269, p_adj 3.3e-61), pensieve_v12 (-0.273, p_adj 3e-57), pensieve_ctrl13 (-0.287, p_adj 1.1e-59)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.600, p_adj 2.2e-55), hlsjs (-4.185, p_adj 1.6e-84), festive (-4.114, p_adj 1.5e-84), robustmpc (-3.117, p_adj 4.8e-71), pensieve_v12 (-1.237, p_adj 1.8e-20), pensieve_ctrl13 (-1.322, p_adj 6.7e-23)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-1.665, p_adj 1.8e-15)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.295, p_adj 4.7e-12)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.037, p_adj 0.048), dashjs_dynamic (-0.163, p_adj 1e-14), hlsjs (-0.097, p_adj 1.3e-06), festive (-0.293, p_adj 9.9e-34), pensieve_v12 (-0.097, p_adj 1.4e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.539, p_adj 1.6e-18)


## v3pool (n=289); good-QoE competitors for B: pensieve_v12, pensieve_ctrl13

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 2 | 0 | 2 | no |
| ow05_ff12 | 3 | 0 | 0 | no |
| fq05 | 36 | 4 | 0 | no |
| fq10 | 20 | 1 | 0 | no |
| fq20 | 8 | 0 | 0 | no |
| fq05_m2 | 42 | 5 | 0 | no |
| fq10_m2 | 28 | 3 | 0 | no |
| fq20_m2 | 14 | 0 | 0 | no |
| E_fq10 | 22 | 0 | 1 | no |
| E_fq20 | 5 | 0 | 2 | no |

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


### v3pool / fq05
* A1 mean pooled vs pensieve_v12: tie (+0.178, p 0.28)
* A1 mean easy vs dashjs_throughput: tie (+0.177, p 0.76)
* A1 per-session easy vs dashjs_throughput: won 7/11, median +0.080, p 0.72
* A1 mean easy vs bola: tie (+1.305, p 0.073)
* A1 per-session easy vs bola: won 9/11, median +1.122, p 0.087
* A1 mean easy vs dashjs_dynamic: tie (+1.231, p 0.12)
* A1 per-session easy vs dashjs_dynamic: won 9/11, median +1.059, p 0.14
* A1 mean easy vs bba0: tie (+0.148, p 0.82)
* A1 per-session easy vs bba0: won 9/11, median +0.367, p 0.31
* A1 mean easy vs hlsjs: tie (+0.843, p 0.29)
* A1 per-session easy vs hlsjs: won 8/11, median +0.567, p 0.13
* A1 mean easy vs robustmpc: tie (+0.820, p 0.16)
* A1 per-session easy vs robustmpc: won 9/11, median +0.970, p 0.14
* A1 mean easy vs pensieve_v12: tie (-0.287, p 0.57)
* A1 per-session easy vs pensieve_v12: won 8/11, median +0.265, p 0.37
* A1 mean easy vs pensieve_ctrl13: tie (-0.310, p 0.57)
* A1 per-session easy vs pensieve_ctrl13: won 8/11, median +0.296, p 0.76
* A1 mean medium vs pensieve_v12: tie (+0.108, p 0.38)
* A1 mean hard vs bola: tie (+0.167, p 0.33)
* A1 per-session hard vs bola: won 49/94, median +0.018, p 0.35
* A1 mean hard vs pensieve_v12: tie (+0.368, p 0.38)
* A1 per-session hard vs pensieve_v12: won 63/94, median +0.151, p 0.077
* A1 mean hard vs pensieve_ctrl13: tie (+0.450, p 0.24)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.082
* A1 scenario ireland_5g:driving per-session vs dashjs_throughput: won 17/37, median -0.510
* A1 scenario ireland_5g:driving per-session vs bola: won 18/37, median -0.039
* A1 scenario ireland_5g:driving per-session vs bba0: won 12/37, median -1.043
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.090
* A1 scenario norway_3g:tram per-session vs bola: won 50/107, median -0.022
* A1 scenario belgium_4g:bus: 12.819 vs best competitor 13.966
* A1 scenario norway_3g:train: -1.424 vs best competitor -1.244
* A1 scenario ireland_5g:driving: 4.698 vs best competitor 5.205
* A1 scenario norway_3g:metro: -6.078 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 10.744 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 12.443 vs best competitor 12.498
* A1 scenario belgium_4g:train: 6.733 vs best competitor 8.808
* A2 qoe_mu4.3 worse vs pensieve_v12 (-0.179, p_adj 0.0007), pensieve_ctrl13 (-0.095, p_adj 0.00088)
* A2 log_qoe worse vs dashjs_throughput (-0.036, p_adj 0.03), bola (-0.037, p_adj 0.028)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.465, p_adj 2.5e-10), dashjs_dynamic (-0.205, p_adj 0.025), bba0 (-0.800, p_adj 8.8e-21), pensieve_v12 (-0.246, p_adj 8.8e-07), pensieve_ctrl13 (-0.262, p_adj 0.00015)
* C (trade-off) switches worse vs dashjs_throughput (-3.737, p_adj 1.3e-29), dashjs_dynamic (-1.156, p_adj 0.00099), hlsjs (-7.083, p_adj 1.5e-42), festive (-5.810, p_adj 1.5e-42), robustmpc (-3.100, p_adj 1.6e-23), pensieve_v12 (-1.225, p_adj 2.7e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.124, p_adj 1.3e-28), hlsjs (-0.241, p_adj 6.9e-43), festive (-0.311, p_adj 8.1e-47), robustmpc (-0.127, p_adj 6.8e-23), pensieve_v12 (-0.064, p_adj 7.8e-11)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.879, p_adj 1.8e-30), bola (-0.578, p_adj 0.017), dashjs_dynamic (-0.765, p_adj 0.0026), hlsjs (-4.052, p_adj 2.1e-40), festive (-3.927, p_adj 2.1e-40), robustmpc (-3.038, p_adj 2.8e-33), pensieve_v12 (-0.446, p_adj 0.039)


### v3pool / fq10
* A1 mean easy vs dashjs_throughput: tie (+0.603, p 0.086)
* A1 per-session easy vs dashjs_throughput: won 7/11, median +0.080, p 0.22
* A1 mean easy vs bba0: tie (+0.575, p 0.19)
* A1 per-session easy vs bba0: won 9/11, median +0.367, p 0.13
* A1 mean easy vs hlsjs: tie (+1.269, p 0.081)
* A1 per-session easy vs hlsjs: won 8/11, median +0.567, p 0.093
* A1 mean easy vs pensieve_v12: tie (+0.140, p 0.46)
* A1 per-session easy vs pensieve_v12: won 8/11, median +0.265, p 0.28
* A1 mean easy vs pensieve_ctrl13: tie (+0.117, p 0.62)
* A1 per-session easy vs pensieve_ctrl13: won 8/11, median +0.296, p 0.64
* A1 mean hard vs pensieve_v12: tie (+0.595, p 0.1)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_5g:driving per-session vs bba0: won 14/37, median -0.692
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.024
* A1 scenario norway_3g:tram per-session vs bola: won 50/107, median -0.020
* A1 scenario belgium_4g:bus: 13.757 vs best competitor 13.966
* A1 scenario norway_3g:train: -1.421 vs best competitor -1.244
* A1 scenario ireland_5g:driving: 5.190 vs best competitor 5.205
* A1 scenario belgium_4g:bicycle: 11.289 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.169 vs best competitor 8.808
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.024, p_adj 0.0023)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.280, p_adj 9.8e-06), bba0 (-0.616, p_adj 7.6e-18), pensieve_v12 (-0.062, p_adj 6.9e-11), pensieve_ctrl13 (-0.078, p_adj 9.2e-08)
* C (trade-off) switches worse vs dashjs_throughput (-3.692, p_adj 2.6e-30), dashjs_dynamic (-1.111, p_adj 0.0018), hlsjs (-7.038, p_adj 1.7e-41), festive (-5.765, p_adj 3.6e-42), robustmpc (-3.055, p_adj 2.6e-22), pensieve_v12 (-1.180, p_adj 2.9e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.128, p_adj 5e-32), hlsjs (-0.245, p_adj 2.2e-42), festive (-0.315, p_adj 9.2e-47), robustmpc (-0.131, p_adj 2e-22), pensieve_v12 (-0.069, p_adj 8e-13)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.682, p_adj 4.7e-30), dashjs_dynamic (-0.567, p_adj 0.029), hlsjs (-3.855, p_adj 7e-39), festive (-3.730, p_adj 7.1e-39), robustmpc (-2.841, p_adj 1.4e-31)


### v3pool / fq20
* A1 mean easy vs hlsjs: tie (+1.466, p 0.05)
* A1 mean easy vs pensieve_ctrl13: tie (+0.314, p 0.11)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.184
* A1 scenario norway_3g:tram per-session vs bola: won 52/107, median -0.012
* A1 scenario norway_3g:train: -1.409 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.348 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.359 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.159, p_adj 0.0015), bba0 (-0.495, p_adj 2.7e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.633, p_adj 9.2e-30), dashjs_dynamic (-1.052, p_adj 0.0023), hlsjs (-6.979, p_adj 4e-41), festive (-5.706, p_adj 4.2e-43), robustmpc (-2.997, p_adj 3.2e-22), pensieve_v12 (-1.121, p_adj 0.00011)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.122, p_adj 2.3e-31), hlsjs (-0.238, p_adj 4.5e-42), festive (-0.308, p_adj 3.1e-47), robustmpc (-0.125, p_adj 3.1e-22), pensieve_v12 (-0.062, p_adj 3.4e-13)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.571, p_adj 6.5e-29), dashjs_dynamic (-0.457, p_adj 0.034), hlsjs (-3.744, p_adj 7.6e-39), festive (-3.619, p_adj 7.6e-39), robustmpc (-2.730, p_adj 7.5e-31)


### v3pool / fq05_m2
* A1 mean pooled vs pensieve_v12: tie (+0.058, p 0.79)
* A1 mean pooled vs pensieve_ctrl13: tie (+0.216, p 0.25)
* A1 mean easy vs dashjs_throughput: tie (-0.098, p 0.92)
* A1 per-session easy vs dashjs_throughput: won 7/11, median +0.080, p 0.74
* A1 mean easy vs bola: tie (+1.030, p 0.29)
* A1 per-session easy vs bola: won 9/11, median +1.122, p 0.22
* A1 mean easy vs dashjs_dynamic: tie (+0.956, p 0.37)
* A1 per-session easy vs dashjs_dynamic: won 9/11, median +1.059, p 0.22
* A1 mean easy vs bba0: tie (-0.126, p 0.92)
* A1 per-session easy vs bba0: won 9/11, median +0.367, p 0.36
* A1 mean easy vs hlsjs: tie (+0.568, p 0.56)
* A1 per-session easy vs hlsjs: won 7/11, median +0.199, p 0.33
* A1 mean easy vs robustmpc: tie (+0.546, p 0.52)
* A1 per-session easy vs robustmpc: won 9/11, median +0.970, p 0.36
* A1 mean easy vs pensieve_v12: tie (-0.562, p 0.51)
* A1 per-session easy vs pensieve_v12: won 8/11, median +0.265, p 0.39
* A1 mean easy vs pensieve_ctrl13: tie (-0.584, p 0.51)
* A1 per-session easy vs pensieve_ctrl13: won 8/11, median +0.296, p 0.79
* A1 mean medium vs pensieve_v12: tie (+0.017, p 0.92)
* A1 mean medium vs pensieve_ctrl13: tie (+0.225, p 0.25)
* A1 mean hard vs bola: tie (+0.009, p 0.96)
* A1 per-session hard vs bola: won 44/94, median -0.014, p 0.87
* A1 mean hard vs robustmpc: tie (+0.173, p 0.4)
* A1 mean hard vs pensieve_v12: tie (+0.210, p 0.67)
* A1 per-session hard vs pensieve_v12: won 61/94, median +0.133, p 0.14
* A1 mean hard vs pensieve_ctrl13: tie (+0.291, p 0.51)
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.170
* A1 scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.123
* A1 scenario ireland_5g:driving per-session vs dashjs_throughput: won 15/37, median -0.696
* A1 scenario ireland_5g:driving per-session vs bola: won 16/37, median -0.345
* A1 scenario ireland_5g:driving per-session vs bba0: won 11/37, median -1.840
* A1 scenario norway_3g:metro per-session vs bola: won 2/14, median -0.079
* A1 scenario norway_3g:tram per-session vs bola: won 48/107, median -0.024
* A1 scenario belgium_4g:bus: 12.214 vs best competitor 13.966
* A1 scenario belgium_4g:tram: 10.581 vs best competitor 10.857
* A1 scenario ireland_5g:static: 10.936 vs best competitor 11.180
* A1 scenario norway_3g:train: -1.438 vs best competitor -1.244
* A1 scenario ireland_5g:driving: 4.269 vs best competitor 5.205
* A1 scenario norway_3g:metro: -5.951 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 10.775 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 11.899 vs best competitor 12.498
* A1 scenario belgium_4g:train: 7.207 vs best competitor 8.808
* A2 qoe_mu4.3 worse vs pensieve_v12 (-0.347, p_adj 0.0081), pensieve_ctrl13 (-0.263, p_adj 0.0095)
* A2 log_qoe worse vs dashjs_throughput (-0.056, p_adj 0.0014), bola (-0.058, p_adj 0.00038)
* A2 qoe_sw2 worse vs pensieve_v12 (-0.023, p_adj 0.026)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.634, p_adj 1.3e-14), dashjs_dynamic (-0.374, p_adj 4.5e-05), bba0 (-0.970, p_adj 1.9e-23), pensieve_v12 (-0.415, p_adj 3.2e-05), pensieve_ctrl13 (-0.431, p_adj 0.0042)
* C (trade-off) switches worse vs dashjs_throughput (-3.869, p_adj 1.4e-31), dashjs_dynamic (-1.287, p_adj 0.0004), hlsjs (-7.215, p_adj 4.5e-43), festive (-5.941, p_adj 9e-43), robustmpc (-3.232, p_adj 2.8e-25), pensieve_v12 (-1.356, p_adj 2.6e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.140, p_adj 9.3e-30), hlsjs (-0.257, p_adj 4.7e-43), festive (-0.327, p_adj 5.4e-47), robustmpc (-0.144, p_adj 1.1e-24), pensieve_v12 (-0.081, p_adj 4e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-3.090, p_adj 2.5e-34), bola (-0.789, p_adj 0.0026), dashjs_dynamic (-0.976, p_adj 0.00038), hlsjs (-4.263, p_adj 1.1e-41), festive (-4.138, p_adj 1.2e-41), robustmpc (-3.249, p_adj 2.2e-35), pensieve_v12 (-0.657, p_adj 0.0026)


### v3pool / fq10_m2
* A1 mean pooled vs pensieve_v12: tie (+0.245, p 0.098)
* A1 mean easy vs dashjs_throughput: tie (+0.522, p 0.17)
* A1 per-session easy vs dashjs_throughput: won 7/11, median +0.080, p 0.3
* A1 mean easy vs bba0: tie (+0.494, p 0.3)
* A1 per-session easy vs bba0: won 9/11, median +0.367, p 0.2
* A1 mean easy vs hlsjs: tie (+1.188, p 0.12)
* A1 per-session easy vs hlsjs: won 8/11, median +0.567, p 0.096
* A1 mean easy vs pensieve_v12: tie (+0.058, p 0.83)
* A1 per-session easy vs pensieve_v12: won 8/11, median +0.265, p 0.37
* A1 mean easy vs pensieve_ctrl13: tie (+0.035, p 0.9)
* A1 per-session easy vs pensieve_ctrl13: won 8/11, median +0.296, p 0.7
* A1 mean medium vs pensieve_v12: tie (+0.160, p 0.15)
* A1 mean hard vs bola: tie (+0.231, p 0.15)
* A1 per-session hard vs bola: won 46/94, median -0.009, p 0.41
* A1 mean hard vs pensieve_v12: tie (+0.433, p 0.26)
* A1 mean hard vs pensieve_ctrl13: tie (+0.514, p 0.14)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_5g:driving per-session vs dashjs_throughput: won 18/37, median -0.053
* A1 scenario ireland_5g:driving per-session vs bola: won 17/37, median -0.039
* A1 scenario ireland_5g:driving per-session vs bba0: won 13/37, median -0.969
* A1 scenario norway_3g:metro per-session vs bola: won 2/14, median -0.090
* A1 scenario norway_3g:tram per-session vs bola: won 50/107, median -0.022
* A1 scenario belgium_4g:bus: 13.578 vs best competitor 13.966
* A1 scenario norway_3g:train: -1.428 vs best competitor -1.244
* A1 scenario ireland_5g:driving: 4.861 vs best competitor 5.205
* A1 scenario norway_3g:metro: -6.084 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 10.911 vs best competitor 11.464
* A1 scenario belgium_4g:train: 6.624 vs best competitor 8.808
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.140, p_adj 0.04), pensieve_v12 (-0.115, p_adj 9.1e-05), pensieve_ctrl13 (-0.031, p_adj 3.3e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.387, p_adj 6.4e-10), bba0 (-0.723, p_adj 7.4e-20), pensieve_v12 (-0.168, p_adj 8.7e-08), pensieve_ctrl13 (-0.184, p_adj 4.9e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.872, p_adj 1.8e-30), dashjs_dynamic (-1.291, p_adj 0.00051), hlsjs (-7.218, p_adj 3.4e-42), festive (-5.945, p_adj 3.4e-42), robustmpc (-3.235, p_adj 9.4e-24), pensieve_v12 (-1.360, p_adj 2.8e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.138, p_adj 2.3e-30), hlsjs (-0.255, p_adj 1e-42), festive (-0.325, p_adj 1.1e-46), robustmpc (-0.142, p_adj 3.8e-24), pensieve_v12 (-0.079, p_adj 1.3e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.934, p_adj 6.1e-31), bola (-0.633, p_adj 0.012), dashjs_dynamic (-0.820, p_adj 0.0035), hlsjs (-4.107, p_adj 2.9e-40), festive (-3.983, p_adj 2.9e-40), robustmpc (-3.093, p_adj 1.5e-33), pensieve_v12 (-0.502, p_adj 0.013)


### v3pool / fq20_m2
* A1 per-session easy vs dashjs_throughput: won 8/11, median +0.813, p 0.067
* A1 mean easy vs bba0: tie (+0.731, p 0.054)
* A1 per-session easy vs bba0: won 9/11, median +0.367, p 0.057
* A1 mean easy vs hlsjs: tie (+1.425, p 0.056)
* A1 mean easy vs pensieve_ctrl13: tie (+0.273, p 0.17)
* A1 per-session easy vs pensieve_ctrl13: won 9/11, median +0.296, p 0.067
* A1 mean hard vs pensieve_v12: tie (+0.676, p 0.056)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.547
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.038
* A1 scenario norway_3g:tram per-session vs bola: won 50/107, median -0.022
* A1 scenario norway_3g:train: -1.412 vs best competitor -1.244
* A1 scenario belgium_4g:bicycle: 11.416 vs best competitor 11.464
* A1 scenario belgium_4g:train: 7.278 vs best competitor 8.808
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.205, p_adj 2.1e-05), bba0 (-0.541, p_adj 3.5e-17), pensieve_ctrl13 (-0.002, p_adj 2.8e-10)
* C (trade-off) switches worse vs dashjs_throughput (-3.779, p_adj 2.3e-31), dashjs_dynamic (-1.197, p_adj 0.00083), hlsjs (-7.125, p_adj 9e-42), festive (-5.851, p_adj 7.9e-43), robustmpc (-3.142, p_adj 2.1e-23), pensieve_v12 (-1.266, p_adj 1.7e-05)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.137, p_adj 2.8e-32), hlsjs (-0.254, p_adj 1.4e-42), festive (-0.324, p_adj 3.6e-47), robustmpc (-0.141, p_adj 2.8e-24), pensieve_v12 (-0.078, p_adj 1.1e-14)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.730, p_adj 1.7e-30), bola (-0.429, p_adj 0.046), dashjs_dynamic (-0.616, p_adj 0.014), hlsjs (-3.903, p_adj 1.1e-39), festive (-3.779, p_adj 1.1e-39), robustmpc (-2.889, p_adj 2.4e-32)


### v3pool / E_fq10
* A1 mean easy vs dashjs_throughput: tie (+0.644, p 0.094)
* A1 per-session easy vs dashjs_throughput: won 8/11, median +0.365, p 0.11
* A1 mean easy vs bba0: tie (+0.616, p 0.16)
* A1 per-session easy vs bba0: won 9/11, median +0.306, p 0.17
* A1 mean easy vs hlsjs: tie (+1.310, p 0.093)
* A1 per-session easy vs hlsjs: won 8/11, median +0.648, p 0.093
* A1 mean easy vs pensieve_v12: tie (+0.181, p 0.35)
* A1 per-session easy vs pensieve_v12: won 9/11, median +0.296, p 0.17
* A1 mean easy vs pensieve_ctrl13: tie (+0.158, p 0.48)
* A1 per-session easy vs pensieve_ctrl13: won 8/11, median +0.296, p 0.4
* A1 mean hard vs pensieve_v12: tie (+0.605, p 0.13)
* A1 mean hard vs pensieve_ctrl13: tie (+0.687, p 0.051)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.051
* A1 scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.327
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.078
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* A1 scenario belgium_4g:bus: 13.794 vs best competitor 13.966
* A1 scenario norway_3g:train: -1.520 vs best competitor -1.244
* A1 scenario norway_3g:metro: -6.269 vs best competitor -5.879
* A1 scenario belgium_4g:bicycle: 11.413 vs best competitor 11.464
* A1 scenario belgium_4g:foot: 12.440 vs best competitor 12.498
* A1 scenario belgium_4g:train: 8.109 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.059, p_adj 0.023)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.490, p_adj 1.1e-13)
* C (trade-off) switches worse vs dashjs_throughput (-4.287, p_adj 5.5e-33), bola (-0.792, p_adj 0.032), dashjs_dynamic (-1.706, p_adj 2e-05), hlsjs (-7.633, p_adj 1.2e-42), festive (-6.360, p_adj 1.2e-43), robustmpc (-3.651, p_adj 6.2e-26), pensieve_v12 (-1.775, p_adj 1.1e-08)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.171, p_adj 2.3e-34), hlsjs (-0.288, p_adj 2.6e-43), festive (-0.358, p_adj 2.9e-47), robustmpc (-0.175, p_adj 3.5e-29), pensieve_v12 (-0.112, p_adj 1e-17), pensieve_ctrl13 (-0.039, p_adj 0.0012)
* C (trade-off) oscillations worse vs dashjs_throughput (-3.187, p_adj 2.2e-33), bola (-0.886, p_adj 0.0012), dashjs_dynamic (-1.073, p_adj 0.00045), hlsjs (-4.360, p_adj 3.6e-41), festive (-4.235, p_adj 3.6e-41), robustmpc (-3.346, p_adj 9.3e-35), pensieve_v12 (-0.754, p_adj 0.00089)


### v3pool / E_fq20
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* A1 scenario norway_3g:train: -1.503 vs best competitor -1.244
* A1 scenario norway_3g:metro: -5.978 vs best competitor -5.879
* A1 scenario belgium_4g:train: 8.606 vs best competitor 8.808
* B any_stall worse vs pensieve_v12 (-0.076, p_adj 0.0024), pensieve_ctrl13 (-0.045, p_adj 0.037)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.282, p_adj 2.2e-08)
* C (trade-off) switches worse vs dashjs_throughput (-3.993, p_adj 1.8e-32), dashjs_dynamic (-1.412, p_adj 0.00028), hlsjs (-7.339, p_adj 3.1e-41), festive (-6.066, p_adj 1e-43), robustmpc (-3.356, p_adj 6.3e-24), pensieve_v12 (-1.481, p_adj 1.6e-06)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.149, p_adj 1.6e-35), hlsjs (-0.266, p_adj 1.7e-42), festive (-0.336, p_adj 1.2e-47), robustmpc (-0.152, p_adj 2.3e-27), pensieve_v12 (-0.090, p_adj 2.2e-17), pensieve_ctrl13 (-0.017, p_adj 0.0018)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.796, p_adj 5.1e-31), bola (-0.495, p_adj 0.032), dashjs_dynamic (-0.682, p_adj 0.012), hlsjs (-3.969, p_adj 5.8e-40), festive (-3.844, p_adj 7.1e-40), robustmpc (-2.955, p_adj 2.6e-33)


## Overall: PASS on all three parts

* E: no (none)
* ow05_ff12: no (none)
* fq05: no (none)
* fq10: no (none)
* fq20: no (none)
* fq05_m2: no (none)
* fq10_m2: no (none)
* fq20_m2: no (none)
* E_fq10: no (none)
* E_fq20: no (none)
