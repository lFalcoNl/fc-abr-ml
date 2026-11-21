# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d7/rows.json


## all (n=879); good-QoE competitors for B: robustmpc

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 3 | 1 | 4 | no |
| s1_ff15 | 8 | 0 | 0 | no |
| ab4 | 2 | 1 | 4 | no |
| ab6 | 6 | 0 | 4 | no |
| ab8 | 8 | 0 | 1 | no |
| ad5 | 8 | 0 | 4 | no |
| ad3 | 4 | 0 | 4 | no |
| ab6_ad5 | 7 | 0 | 4 | no |
| ab8_ad5 | 9 | 0 | 1 | no |
| ab6_ad5_ev48 | 8 | 0 | 1 | no |

### all / E
* A1 scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* A1 scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.321, p_adj 6.5e-12)
* B rebuffer_s worse vs robustmpc (-1.962, p_adj 7.1e-32)
* B stall_events worse vs robustmpc (-0.399, p_adj 1.4e-30)
* B any_stall worse vs robustmpc (-0.180, p_adj 4.7e-24)
* B longest_stall_s worse vs robustmpc (-0.593, p_adj 0.00055)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.020, p_adj 0.0072)
* C (trade-off) switches worse vs dashjs_throughput (-3.587, p_adj 4.6e-90), hlsjs (-8.203, p_adj 2.9e-130), festive (-7.027, p_adj 6.1e-138), robustmpc (-3.279, p_adj 5.1e-67)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.242, p_adj 4.3e-101), hlsjs (-0.477, p_adj 7e-131), festive (-0.565, p_adj 4.2e-144), robustmpc (-0.253, p_adj 2.3e-92)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.224, p_adj 3.6e-76), hlsjs (-3.673, p_adj 1.3e-120), festive (-3.585, p_adj 1.3e-120), robustmpc (-2.623, p_adj 1.1e-95)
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
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.815 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.192, p_adj 1.1e-25), bba0 (-0.652, p_adj 9.2e-53)
* C (trade-off) switches worse vs dashjs_throughput (-3.548, p_adj 2e-109), hlsjs (-8.164, p_adj 6.8e-136), festive (-6.989, p_adj 2.6e-140), robustmpc (-3.240, p_adj 1e-80)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.209, p_adj 2.2e-107), hlsjs (-0.444, p_adj 1.1e-135), festive (-0.532, p_adj 5.6e-143), robustmpc (-0.220, p_adj 6.7e-103)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.131, p_adj 5.6e-79), hlsjs (-3.580, p_adj 2.7e-126), festive (-3.491, p_adj 2.7e-126), robustmpc (-2.530, p_adj 3.1e-97)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.044, p_adj 0.0025)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.393, p_adj 0.0015), festive (-0.562, p_adj 0.0045)


### all / ab4
* A1 scenario ireland_4g:train_B: -0.225 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.190 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.046, p_adj 6.2e-16)
* B rebuffer_s worse vs robustmpc (-1.525, p_adj 5.2e-24)
* B stall_events worse vs robustmpc (-0.243, p_adj 4.3e-20)
* B any_stall worse vs robustmpc (-0.180, p_adj 4.7e-24)
* B longest_stall_s worse vs robustmpc (-0.558, p_adj 3.6e-06)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.213, p_adj 8.7e-12)
* C (trade-off) switches worse vs dashjs_throughput (-3.493, p_adj 1.1e-91), hlsjs (-8.108, p_adj 2.6e-130), festive (-6.933, p_adj 7.4e-138), robustmpc (-3.184, p_adj 2.4e-67)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.221, p_adj 1.3e-100), hlsjs (-0.456, p_adj 8.9e-131), festive (-0.544, p_adj 4.2e-144), robustmpc (-0.232, p_adj 7.5e-92)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.201, p_adj 7.7e-78), hlsjs (-3.651, p_adj 8.2e-121), festive (-3.562, p_adj 1.7e-120), robustmpc (-2.601, p_adj 2.9e-95)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-1.358, p_adj 2.9e-21), festive (-1.255, p_adj 2.9e-14)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.177, p_adj 4.7e-13), festive (-0.104, p_adj 4.3e-07)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.056, p_adj 0.00014), bola (-0.188, p_adj 5.6e-27), dashjs_dynamic (-0.148, p_adj 1.4e-18), hlsjs (-0.083, p_adj 2.3e-06), festive (-0.242, p_adj 3.3e-36)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-1.183, p_adj 2.1e-24), festive (-1.352, p_adj 2.2e-18)


### all / ab6
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.052
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* A1 scenario belgium_4g:train: 7.657 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.079 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.570 vs best competitor -5.340
* B rebuffer_s worse vs robustmpc (-1.055, p_adj 9.6e-12)
* B stall_events worse vs robustmpc (-0.148, p_adj 2.8e-09)
* B any_stall worse vs robustmpc (-0.097, p_adj 4.1e-09)
* B longest_stall_s worse vs robustmpc (-0.181, p_adj 1.1e-17)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.371, p_adj 7.1e-23)
* C (trade-off) switches worse vs dashjs_throughput (-3.446, p_adj 2.8e-94), hlsjs (-8.061, p_adj 7e-131), festive (-6.886, p_adj 6.5e-138), robustmpc (-3.138, p_adj 4.6e-69)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.222, p_adj 4.2e-103), hlsjs (-0.457, p_adj 9.9e-131), festive (-0.545, p_adj 4.3e-144), robustmpc (-0.233, p_adj 9.3e-95)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.237, p_adj 5.5e-79), hlsjs (-3.686, p_adj 8.4e-123), festive (-3.597, p_adj 1.2e-122), robustmpc (-2.636, p_adj 1.4e-98)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.887, p_adj 1e-09), festive (-0.784, p_adj 2.1e-06)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.082, p_adj 0.00015), festive (-0.008, p_adj 0.011)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.105, p_adj 1.8e-11), dashjs_dynamic (-0.065, p_adj 4.6e-05), festive (-0.159, p_adj 2.4e-19)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.806, p_adj 1.5e-13), festive (-0.975, p_adj 3.1e-10)


### all / ab8
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.116
* A1 scenario norway_3g:metro per-session vs bola: won 5/14, median -0.061
* A1 scenario norway_3g:tram per-session vs bola: won 47/107, median -0.016
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.166
* A1 scenario norway_3g:car: 0.499 vs best competitor 0.588
* A1 scenario belgium_4g:train: 7.188 vs best competitor 7.680
* A1 scenario ireland_4g:bus_A: 2.608 vs best competitor 2.701
* A1 scenario ireland_4g:train_B: -0.020 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.642, p_adj 0.0017)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.043, p_adj 0.0016), bba0 (-0.503, p_adj 1.4e-34)
* C (trade-off) switches worse vs dashjs_throughput (-3.571, p_adj 7.7e-103), hlsjs (-8.187, p_adj 1.7e-132), festive (-7.011, p_adj 3.5e-139), robustmpc (-3.263, p_adj 1e-75)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.227, p_adj 3.4e-111), hlsjs (-0.462, p_adj 1e-132), festive (-0.551, p_adj 6.2e-144), robustmpc (-0.238, p_adj 2.2e-101)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.272, p_adj 1.4e-82), hlsjs (-3.721, p_adj 5.4e-125), festive (-3.633, p_adj 5.4e-125), robustmpc (-2.671, p_adj 8.2e-101)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.475, p_adj 0.0069)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.075, p_adj 1.1e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.522, p_adj 6.3e-06), festive (-0.691, p_adj 9.2e-05)


### all / ad5
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.116
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.065
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* A1 scenario belgium_4g:train: 7.521 vs best competitor 7.680
* A1 scenario ireland_4g:bus_A: 2.671 vs best competitor 2.701
* A1 scenario ireland_4g:train_B: -0.068 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.475 vs best competitor -5.340
* B rebuffer_s worse vs robustmpc (-0.957, p_adj 4.8e-10)
* B stall_events worse vs robustmpc (-0.125, p_adj 5.5e-07)
* B any_stall worse vs robustmpc (-0.077, p_adj 9.2e-07)
* B longest_stall_s worse vs robustmpc (-0.115, p_adj 1.4e-18)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.419, p_adj 6e-28)
* C (trade-off) switches worse vs dashjs_throughput (-3.637, p_adj 2e-106), hlsjs (-8.253, p_adj 2.5e-133), festive (-7.077, p_adj 9.8e-140), robustmpc (-3.329, p_adj 1.7e-78)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.236, p_adj 3.8e-113), hlsjs (-0.471, p_adj 1.6e-133), festive (-0.560, p_adj 6.2e-144), robustmpc (-0.247, p_adj 1.3e-106)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.279, p_adj 1e-83), hlsjs (-3.728, p_adj 3.5e-124), festive (-3.639, p_adj 3.5e-124), robustmpc (-2.678, p_adj 1.9e-100)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.790, p_adj 2.3e-08), festive (-0.686, p_adj 2.6e-05)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.059, p_adj 0.005)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.085, p_adj 1.3e-08), dashjs_dynamic (-0.046, p_adj 0.0026), festive (-0.140, p_adj 2.8e-16)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.740, p_adj 1.4e-12), festive (-0.909, p_adj 7.7e-10)


### all / ad3
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.112
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario ireland_4g:train_B: -0.221 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.941 vs best competitor -5.340
* B rebuffer_s worse vs robustmpc (-1.392, p_adj 3e-21)
* B stall_events worse vs robustmpc (-0.214, p_adj 1.1e-16)
* B any_stall worse vs robustmpc (-0.159, p_adj 3.9e-20)
* B longest_stall_s worse vs robustmpc (-0.492, p_adj 2.1e-07)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.272, p_adj 2.6e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.603, p_adj 2.5e-97), hlsjs (-8.218, p_adj 5.7e-132), festive (-7.043, p_adj 1.9e-139), robustmpc (-3.295, p_adj 2e-72)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.231, p_adj 1.2e-103), hlsjs (-0.466, p_adj 1.1e-132), festive (-0.554, p_adj 2.9e-144), robustmpc (-0.242, p_adj 3.8e-98)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.251, p_adj 6.6e-81), hlsjs (-3.701, p_adj 8.8e-123), festive (-3.612, p_adj 2.7e-122), robustmpc (-2.651, p_adj 1.2e-97)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-1.225, p_adj 4.6e-18), festive (-1.121, p_adj 2.1e-12)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs bola (-0.148, p_adj 3.5e-10), festive (-0.074, p_adj 2.1e-05)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.035, p_adj 0.017), bola (-0.167, p_adj 6e-23), dashjs_dynamic (-0.127, p_adj 1.6e-14), hlsjs (-0.063, p_adj 0.00033), festive (-0.222, p_adj 4.7e-32)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-1.117, p_adj 4.7e-22), festive (-1.286, p_adj 3.6e-17)


### all / ab6_ad5
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.116
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.065
* A1 scenario norway_3g:tram per-session vs bola: won 50/107, median -0.020
* A1 scenario belgium_4g:train: 7.521 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.110 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.459 vs best competitor -5.340
* B rebuffer_s worse vs robustmpc (-0.835, p_adj 7.7e-07)
* B stall_events worse vs robustmpc (-0.086, p_adj 0.00034)
* B any_stall worse vs robustmpc (-0.049, p_adj 0.0012)
* B longest_stall_s worse vs robustmpc (-0.033, p_adj 4.8e-25)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.472, p_adj 5.6e-33)
* C (trade-off) switches worse vs dashjs_throughput (-3.612, p_adj 2.5e-105), hlsjs (-8.228, p_adj 1.9e-133), festive (-7.052, p_adj 9.7e-140), robustmpc (-3.304, p_adj 5.3e-78)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.234, p_adj 3.1e-112), hlsjs (-0.469, p_adj 1.7e-133), festive (-0.558, p_adj 6.2e-144), robustmpc (-0.245, p_adj 1e-106)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.288, p_adj 1.6e-83), hlsjs (-3.737, p_adj 1.2e-125), festive (-3.648, p_adj 1.2e-125), robustmpc (-2.687, p_adj 1.5e-101)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.668, p_adj 2.2e-05), festive (-0.564, p_adj 0.0016)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.057, p_adj 5.3e-05), festive (-0.111, p_adj 1.3e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.658, p_adj 1.1e-09), festive (-0.827, p_adj 8e-08)


### all / ab8_ad5
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.116
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.061
* A1 scenario norway_3g:tram per-session vs bola: won 45/107, median -0.020
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.149
* A1 scenario norway_3g:car: 0.499 vs best competitor 0.588
* A1 scenario belgium_4g:train: 7.208 vs best competitor 7.680
* A1 scenario ireland_4g:bus_A: 2.670 vs best competitor 2.701
* A1 scenario ireland_4g:train_B: -0.040 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.586, p_adj 0.0052)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.076, p_adj 4e-06), bba0 (-0.536, p_adj 4.6e-39)
* C (trade-off) switches worse vs dashjs_throughput (-3.684, p_adj 1.4e-108), dashjs_dynamic (-0.261, p_adj 0.042), hlsjs (-8.299, p_adj 5.5e-134), festive (-7.124, p_adj 5.8e-140), robustmpc (-3.375, p_adj 1e-81)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.236, p_adj 5.7e-116), hlsjs (-0.472, p_adj 1.9e-134), festive (-0.560, p_adj 9.1e-144), robustmpc (-0.248, p_adj 3.8e-109)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.330, p_adj 5.4e-86), hlsjs (-3.779, p_adj 4e-127), festive (-3.691, p_adj 3.3e-127), robustmpc (-2.729, p_adj 2.4e-103)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.419, p_adj 0.026)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.067, p_adj 9.6e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.468, p_adj 3.5e-05), festive (-0.637, p_adj 0.00023)


### all / ab6_ad5_ev48
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.128
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.069
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.093
* A1 scenario norway_3g:tram per-session vs bola: won 43/107, median -0.029
* A1 scenario belgium_4g:train: 7.150 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: 0.515 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.563, p_adj 0.021)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.069, p_adj 0.00011), bba0 (-0.529, p_adj 2.3e-39)
* C (trade-off) switches worse vs dashjs_throughput (-4.210, p_adj 4.1e-113), dashjs_dynamic (-0.787, p_adj 3.3e-05), hlsjs (-8.826, p_adj 9.2e-135), festive (-7.651, p_adj 2.6e-142), robustmpc (-3.902, p_adj 2.5e-93)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.245, p_adj 6.8e-114), hlsjs (-0.480, p_adj 6.1e-135), festive (-0.568, p_adj 3.8e-144), robustmpc (-0.256, p_adj 3.3e-110)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.628, p_adj 3e-91), hlsjs (-4.077, p_adj 1.2e-127), festive (-3.989, p_adj 1.2e-127), robustmpc (-3.027, p_adj 1.1e-106)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.074, p_adj 2.3e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.502, p_adj 6.7e-05), festive (-0.671, p_adj 0.00011)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| s1_ff15 | 4 | 0 | 3 | no |
| ab4 | 3 | 3 | 7 | no |
| ab6 | 2 | 3 | 8 | no |
| ab8 | 3 | 0 | 7 | no |
| ad5 | 3 | 2 | 8 | no |
| ad3 | 3 | 4 | 7 | no |
| ab6_ad5 | 2 | 2 | 8 | no |
| ab8_ad5 | 3 | 1 | 4 | no |
| ab6_ad5_ev48 | 1 | 2 | 7 | no |

### irish4g / E
* A1 mean hard vs bola: tie (+0.261, p 0.19)
* A1 scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* A1 scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.984, p_adj 0.0071), robustmpc (-0.598, p_adj 3.6e-07)
* A2 qoe_sw4 worse vs robustmpc (-0.090, p_adj 0.017)
* B rebuffer_s worse vs robustmpc (-2.751, p_adj 4.3e-36), bola (-2.671, p_adj 3.5e-34)
* B stall_events worse vs robustmpc (-0.554, p_adj 2.5e-33), bola (-0.497, p_adj 1.7e-30)
* B any_stall worse vs robustmpc (-0.256, p_adj 1.2e-28), bola (-0.269, p_adj 2.9e-31)
* B longest_stall_s worse vs bola (-1.816, p_adj 1.4e-29)
* C (trade-off) switches worse vs dashjs_throughput (-3.525, p_adj 3.3e-61), hlsjs (-8.763, p_adj 2.8e-90), festive (-7.636, p_adj 2e-95), robustmpc (-3.378, p_adj 4.1e-47)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.296, p_adj 1.7e-72), hlsjs (-0.589, p_adj 2.8e-91), festive (-0.687, p_adj 2.6e-97), robustmpc (-0.311, p_adj 5.5e-70)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.136, p_adj 4.9e-50), hlsjs (-3.720, p_adj 1.6e-83), festive (-3.649, p_adj 1.6e-83), robustmpc (-2.653, p_adj 1.1e-66)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.759, p_adj 2.1e-08), festive (-2.574, p_adj 6.5e-26)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.085, p_adj 0.011), festive (-0.447, p_adj 1.5e-20)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.088, p_adj 2.1e-06), dashjs_dynamic (-0.214, p_adj 3.4e-22), hlsjs (-0.147, p_adj 4.6e-12), festive (-0.344, p_adj 9.4e-42)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.971, p_adj 8.3e-25)


### irish4g / s1_ff15
* A1 mean easy vs bba0: tie (+0.411, p 0.061)
* A1 per-session easy vs bba0: won 19/26, median +0.301, p 0.066
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.675, p_adj 0.0048), bola (-0.595, p_adj 0.0048)
* B longest_stall_s worse vs bola (-0.662, p_adj 1.6e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.213, p_adj 2.1e-18), bba0 (-0.735, p_adj 1.8e-35)
* C (trade-off) switches worse vs dashjs_throughput (-3.488, p_adj 1.4e-73), hlsjs (-8.725, p_adj 9.9e-93), festive (-7.598, p_adj 2.7e-95), robustmpc (-3.341, p_adj 1.9e-56)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.240, p_adj 1.2e-74), hlsjs (-0.533, p_adj 2.7e-93), festive (-0.631, p_adj 8e-97), robustmpc (-0.255, p_adj 1e-74)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.076, p_adj 5.4e-52), hlsjs (-3.661, p_adj 1.3e-86), festive (-3.590, p_adj 1.3e-86), robustmpc (-2.593, p_adj 5.3e-68)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.098, p_adj 9.3e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.818, p_adj 7.1e-05)


### irish4g / ab4
* A1 mean hard vs bola: tie (+0.305, p 0.1)
* A1 scenario ireland_4g:train_B: -0.225 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -6.190 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.586, p_adj 2.9e-05), robustmpc (-0.200, p_adj 7.3e-12)
* A2 qoe_sw4 worse vs robustmpc (-0.028, p_adj 0.0099)
* B rebuffer_s worse vs robustmpc (-2.145, p_adj 1.4e-28), bola (-2.065, p_adj 7.4e-27)
* B stall_events worse vs robustmpc (-0.337, p_adj 6.6e-24), bola (-0.280, p_adj 1.5e-19)
* B any_stall worse vs robustmpc (-0.256, p_adj 1.2e-28), bola (-0.269, p_adj 2.9e-31)
* B longest_stall_s worse vs bola (-1.785, p_adj 8.1e-27)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.216, p_adj 1.6e-06)
* C (trade-off) switches worse vs dashjs_throughput (-3.412, p_adj 1.5e-62), hlsjs (-8.649, p_adj 2.6e-90), festive (-7.522, p_adj 3.2e-95), robustmpc (-3.264, p_adj 3.4e-47)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.268, p_adj 3.3e-71), hlsjs (-0.561, p_adj 2.9e-91), festive (-0.658, p_adj 2.6e-97), robustmpc (-0.282, p_adj 3.4e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.131, p_adj 6.8e-52), hlsjs (-3.715, p_adj 2.2e-83), festive (-3.644, p_adj 2.5e-83), robustmpc (-2.647, p_adj 5.6e-66)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.153, p_adj 0.00058), festive (-1.968, p_adj 3.9e-21)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.231, p_adj 2.4e-13)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.088, p_adj 2.1e-06), dashjs_dynamic (-0.214, p_adj 3.4e-22), hlsjs (-0.147, p_adj 4.6e-12), festive (-0.344, p_adj 9.4e-42)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.941, p_adj 1.7e-23)


### irish4g / ab6
* A1 scenario ireland_4g:train_B: -0.079 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.570 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.113, p_adj 9.8e-13)
* A2 p1203_o46 worse vs dashjs_throughput (-0.026, p_adj 0.0087)
* A2 qoe_sw4 worse vs robustmpc (-0.011, p_adj 0.015)
* B rebuffer_s worse vs robustmpc (-1.485, p_adj 1.7e-15), bola (-1.405, p_adj 1.6e-14)
* B stall_events worse vs robustmpc (-0.219, p_adj 5.4e-12), bola (-0.161, p_adj 5.3e-09)
* B any_stall worse vs robustmpc (-0.149, p_adj 9.5e-13), bola (-0.163, p_adj 1.6e-15)
* B longest_stall_s worse vs robustmpc (-0.486, p_adj 5.6e-07), bola (-1.237, p_adj 1.3e-15)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.417, p_adj 6.9e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.368, p_adj 3.3e-64), hlsjs (-8.605, p_adj 1.9e-90), festive (-7.478, p_adj 3.2e-95), robustmpc (-3.220, p_adj 9.9e-49)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.267, p_adj 7.5e-73), hlsjs (-0.560, p_adj 3e-91), festive (-0.658, p_adj 2.6e-97), robustmpc (-0.282, p_adj 6.8e-72)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.192, p_adj 4.1e-53), hlsjs (-3.776, p_adj 1.8e-85), festive (-3.705, p_adj 1.8e-85), robustmpc (-2.708, p_adj 7.9e-70)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-1.308, p_adj 3.5e-11)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.112, p_adj 1.2e-06)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.107, p_adj 1.9e-07), festive (-0.237, p_adj 1.6e-24)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.392, p_adj 4.9e-14)


### irish4g / ab8
* A1 scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.166
* A1 scenario ireland_4g:bus_A: 2.608 vs best competitor 2.701
* A1 scenario ireland_4g:train_B: -0.020 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.891, p_adj 2.3e-05), bola (-0.812, p_adj 2.3e-05)
* B stall_events worse vs robustmpc (-0.071, p_adj 0.029)
* B any_stall worse vs robustmpc (-0.039, p_adj 0.026), bola (-0.053, p_adj 0.0015)
* B longest_stall_s worse vs robustmpc (-0.034, p_adj 2.9e-19), bola (-0.785, p_adj 3.7e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.052, p_adj 0.013), bba0 (-0.574, p_adj 2e-23)
* C (trade-off) switches worse vs dashjs_throughput (-3.586, p_adj 1.3e-70), hlsjs (-8.824, p_adj 5.4e-91), festive (-7.697, p_adj 1.3e-95), robustmpc (-3.439, p_adj 2.6e-55)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.269, p_adj 4.3e-77), hlsjs (-0.562, p_adj 3.3e-92), festive (-0.659, p_adj 2.6e-97), robustmpc (-0.284, p_adj 1e-75)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.232, p_adj 1.7e-55), hlsjs (-3.817, p_adj 1.2e-86), festive (-3.746, p_adj 1.2e-86), robustmpc (-2.749, p_adj 4.3e-71)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.714, p_adj 0.0012)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.127, p_adj 3.3e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.941, p_adj 1.5e-06)


### irish4g / ad5
* A1 scenario ireland_4g:bus_A: 2.671 vs best competitor 2.701
* A1 scenario ireland_4g:train_B: -0.068 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.475 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.041, p_adj 2.4e-12)
* A2 qoe_sw4 worse vs robustmpc (-0.026, p_adj 0.0094)
* B rebuffer_s worse vs robustmpc (-1.382, p_adj 3.3e-13), bola (-1.302, p_adj 3.3e-13)
* B stall_events worse vs robustmpc (-0.200, p_adj 1.5e-10), bola (-0.142, p_adj 1.2e-07)
* B any_stall worse vs robustmpc (-0.129, p_adj 5.2e-11), bola (-0.142, p_adj 3.5e-13)
* B longest_stall_s worse vs robustmpc (-0.399, p_adj 9.9e-08), bola (-1.150, p_adj 1.2e-14)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.445, p_adj 3e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.519, p_adj 1.2e-71), hlsjs (-8.756, p_adj 2.5e-91), festive (-7.629, p_adj 1.3e-95), robustmpc (-3.371, p_adj 4e-54)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.272, p_adj 6.1e-78), hlsjs (-0.565, p_adj 3.2e-92), festive (-0.663, p_adj 3.8e-97), robustmpc (-0.287, p_adj 1.1e-75)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.180, p_adj 1.2e-54), hlsjs (-3.764, p_adj 1.3e-84), festive (-3.693, p_adj 1.3e-84), robustmpc (-2.697, p_adj 5.5e-69)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-1.205, p_adj 7.6e-10)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.093, p_adj 6.7e-06)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.086, p_adj 1e-05), festive (-0.217, p_adj 1.5e-22)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.306, p_adj 5.7e-13)


### irish4g / ad3
* A1 mean hard vs bola: tie (+0.336, p 0.079)
* A1 scenario ireland_4g:train_B: -0.221 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.941 vs best competitor -5.340
* A2 qoe_mu50 worse vs bola (-0.452, p_adj 5.5e-06), robustmpc (-0.065, p_adj 1.7e-13)
* A2 p1203_o46 worse vs dashjs_throughput (-0.025, p_adj 0.05)
* A2 qoe_sw4 worse vs robustmpc (-0.015, p_adj 0.0082)
* B rebuffer_s worse vs robustmpc (-1.963, p_adj 5.3e-26), bola (-1.884, p_adj 4.5e-24)
* B stall_events worse vs robustmpc (-0.312, p_adj 1.3e-21), bola (-0.254, p_adj 2.6e-17)
* B any_stall worse vs robustmpc (-0.237, p_adj 2.6e-26), bola (-0.251, p_adj 5.4e-28)
* B longest_stall_s worse vs bola (-1.657, p_adj 1.6e-24)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.268, p_adj 2.4e-08)
* C (trade-off) switches worse vs dashjs_throughput (-3.431, p_adj 3.5e-63), hlsjs (-8.668, p_adj 2.3e-90), festive (-7.541, p_adj 2.3e-95), robustmpc (-3.283, p_adj 7.6e-48)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.266, p_adj 1.4e-70), hlsjs (-0.559, p_adj 3e-91), festive (-0.657, p_adj 2.6e-97), robustmpc (-0.281, p_adj 2.8e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.129, p_adj 8.2e-52), hlsjs (-3.714, p_adj 3.1e-83), festive (-3.642, p_adj 5.3e-83), robustmpc (-2.646, p_adj 4e-66)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-1.786, p_adj 4.9e-19)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.205, p_adj 8.6e-12)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_throughput (-0.069, p_adj 0.00019), dashjs_dynamic (-0.195, p_adj 8.7e-19), hlsjs (-0.129, p_adj 1.2e-09), festive (-0.325, p_adj 5.2e-39)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.813, p_adj 8.5e-22)


### irish4g / ab6_ad5
* A1 scenario ireland_4g:train_B: -0.110 vs best competitor 0.596
* A1 scenario ireland_4g:train_A: -5.459 vs best competitor -5.340
* A2 p1203_o46 worse vs dashjs_throughput (-0.015, p_adj 0.031)
* A2 qoe_sw4 worse vs robustmpc (-0.032, p_adj 0.017)
* B rebuffer_s worse vs robustmpc (-1.211, p_adj 1.6e-09), bola (-1.131, p_adj 1.6e-09)
* B stall_events worse vs robustmpc (-0.147, p_adj 1.4e-06), bola (-0.090, p_adj 0.00024)
* B any_stall worse vs robustmpc (-0.088, p_adj 2.1e-06), bola (-0.102, p_adj 2.1e-08)
* B longest_stall_s worse vs robustmpc (-0.277, p_adj 2.3e-12), bola (-1.028, p_adj 9.6e-12)
* C (trade-off) bitrate_mbps worse vs bba0 (-0.521, p_adj 6.8e-21)
* C (trade-off) switches worse vs dashjs_throughput (-3.486, p_adj 1.2e-70), hlsjs (-8.724, p_adj 2.3e-91), festive (-7.597, p_adj 1.4e-95), robustmpc (-3.339, p_adj 1.9e-53)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.269, p_adj 2.9e-77), hlsjs (-0.562, p_adj 3.3e-92), festive (-0.659, p_adj 3.8e-97), robustmpc (-0.284, p_adj 1.2e-75)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.197, p_adj 1.6e-54), hlsjs (-3.781, p_adj 6.1e-86), festive (-3.710, p_adj 6.1e-86), robustmpc (-2.714, p_adj 2.8e-70)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-1.034, p_adj 5.2e-07)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.041, p_adj 0.0012)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs dashjs_dynamic (-0.046, p_adj 0.014), festive (-0.176, p_adj 3.1e-17)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.184, p_adj 2e-10)


### irish4g / ab8_ad5
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.149
* A1 scenario ireland_4g:bus_A: 2.670 vs best competitor 2.701
* A1 scenario ireland_4g:train_B: -0.040 vs best competitor 0.596
* A2 qoe_sw4 worse vs robustmpc (-0.012, p_adj 0.0077)
* B rebuffer_s worse vs robustmpc (-0.851, p_adj 0.00011), bola (-0.771, p_adj 8.1e-05)
* B any_stall worse vs bola (-0.042, p_adj 0.0098)
* B longest_stall_s worse vs bola (-0.749, p_adj 1.1e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.080, p_adj 0.00036), bba0 (-0.601, p_adj 1.1e-25)
* C (trade-off) switches worse vs dashjs_throughput (-3.641, p_adj 4e-73), hlsjs (-8.878, p_adj 1.1e-91), festive (-7.751, p_adj 1.2e-95), robustmpc (-3.493, p_adj 7.5e-58)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.273, p_adj 1.5e-79), hlsjs (-0.566, p_adj 1.1e-92), festive (-0.664, p_adj 3.8e-97), robustmpc (-0.288, p_adj 9.7e-78)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.253, p_adj 3e-56), hlsjs (-3.837, p_adj 4.5e-87), festive (-3.766, p_adj 2.4e-87), robustmpc (-2.769, p_adj 2e-71)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.674, p_adj 0.0032)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.117, p_adj 4.2e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.905, p_adj 4.5e-06)


### irish4g / ab6_ad5_ev48
* A1 scenario ireland_4g:train_B: 0.515 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.015, p_adj 0.033)
* A2 qoe_sw4 worse vs robustmpc (-0.003, p_adj 0.026)
* B rebuffer_s worse vs robustmpc (-0.859, p_adj 1.5e-05), bola (-0.780, p_adj 1.5e-05)
* B stall_events worse vs robustmpc (-0.085, p_adj 0.0043)
* B any_stall worse vs robustmpc (-0.056, p_adj 0.0011), bola (-0.069, p_adj 7.6e-05)
* B longest_stall_s worse vs robustmpc (-0.034, p_adj 3.3e-18), bola (-0.785, p_adj 4.6e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.050, p_adj 0.027), bba0 (-0.571, p_adj 9.7e-24)
* C (trade-off) switches worse vs dashjs_throughput (-3.932, p_adj 2.4e-74), hlsjs (-9.169, p_adj 5.4e-92), festive (-8.042, p_adj 9.2e-97), robustmpc (-3.785, p_adj 1.3e-60)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.277, p_adj 1.7e-78), hlsjs (-0.571, p_adj 8.7e-93), festive (-0.668, p_adj 2.6e-97), robustmpc (-0.292, p_adj 3.2e-77)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.398, p_adj 5e-59), hlsjs (-3.983, p_adj 3.7e-87), festive (-3.912, p_adj 2.4e-87), robustmpc (-2.915, p_adj 1.3e-71)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.682, p_adj 0.00025)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.144, p_adj 4.3e-13)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.941, p_adj 3.5e-07)


## v3pool (n=289); good-QoE competitors for B: robustmpc

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 0 | 0 | 0 | **PASS** |
| s1_ff15 | 7 | 0 | 0 | no |
| ab4 | 0 | 0 | 0 | **PASS** |
| ab6 | 4 | 0 | 0 | no |
| ab8 | 5 | 0 | 0 | no |
| ad5 | 5 | 0 | 0 | no |
| ad3 | 2 | 0 | 0 | no |
| ab6_ad5 | 5 | 0 | 0 | no |
| ab8_ad5 | 6 | 0 | 0 | no |
| ab6_ad5_ev48 | 7 | 0 | 0 | no |

### v3pool / E
* C (trade-off) bitrate_mbps worse vs bba0 (-0.130, p_adj 7.2e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.713, p_adj 2.1e-30), dashjs_dynamic (-1.131, p_adj 0.002), hlsjs (-7.059, p_adj 1.8e-40), festive (-5.785, p_adj 5.3e-43), robustmpc (-3.076, p_adj 1.2e-21)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 2.7e-34), hlsjs (-0.248, p_adj 1.6e-41), festive (-0.318, p_adj 6.2e-48), robustmpc (-0.135, p_adj 1.1e-24)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.405, p_adj 1.1e-27), hlsjs (-3.578, p_adj 1.2e-38), festive (-3.453, p_adj 1.4e-38), robustmpc (-2.564, p_adj 1.3e-30)


### v3pool / s1_ff15
* A1 mean easy vs hlsjs: tie (+1.366, p 0.05)
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.815 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.148, p_adj 1.1e-10), bba0 (-0.484, p_adj 4e-22)
* C (trade-off) switches worse vs dashjs_throughput (-3.671, p_adj 2.7e-37), dashjs_dynamic (-1.090, p_adj 0.00051), hlsjs (-7.017, p_adj 8.3e-44), festive (-5.744, p_adj 8.3e-46), robustmpc (-3.035, p_adj 7e-26)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.145, p_adj 7.4e-39), hlsjs (-0.261, p_adj 1.1e-44), festive (-0.331, p_adj 2.9e-47), robustmpc (-0.148, p_adj 4.4e-30)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.242, p_adj 8.6e-29), hlsjs (-3.415, p_adj 4.8e-41), festive (-3.291, p_adj 4.8e-41), robustmpc (-2.401, p_adj 7.2e-31)


### v3pool / ab4
* C (trade-off) bitrate_mbps worse vs bba0 (-0.205, p_adj 2.3e-07)
* C (trade-off) switches worse vs dashjs_throughput (-3.657, p_adj 1.3e-30), dashjs_dynamic (-1.076, p_adj 0.0026), hlsjs (-7.003, p_adj 1.9e-40), festive (-5.730, p_adj 4.3e-43), robustmpc (-3.021, p_adj 7e-22)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.125, p_adj 7.1e-36), hlsjs (-0.242, p_adj 1.8e-41), festive (-0.312, p_adj 6.2e-48), robustmpc (-0.128, p_adj 1.3e-24)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.346, p_adj 1.6e-27), hlsjs (-3.519, p_adj 7.8e-39), festive (-3.394, p_adj 9.3e-39), robustmpc (-2.505, p_adj 8.4e-31)


### v3pool / ab6
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 6/14, median -0.052
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* A1 scenario belgium_4g:train: 7.657 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs bba0 (-0.278, p_adj 1.1e-10)
* C (trade-off) switches worse vs dashjs_throughput (-3.606, p_adj 1.3e-31), dashjs_dynamic (-1.024, p_adj 0.0027), hlsjs (-6.952, p_adj 1.2e-40), festive (-5.678, p_adj 3.6e-43), robustmpc (-2.969, p_adj 3.5e-22)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.129, p_adj 2.3e-36), hlsjs (-0.246, p_adj 2.1e-41), festive (-0.316, p_adj 6.3e-48), robustmpc (-0.133, p_adj 1.5e-24)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.329, p_adj 1.8e-27), hlsjs (-3.502, p_adj 7.8e-39), festive (-3.377, p_adj 9.4e-39), robustmpc (-2.488, p_adj 2e-30)


### v3pool / ab8
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.116
* A1 scenario norway_3g:metro per-session vs bola: won 5/14, median -0.061
* A1 scenario norway_3g:tram per-session vs bola: won 47/107, median -0.016
* A1 scenario norway_3g:car: 0.499 vs best competitor 0.588
* A1 scenario belgium_4g:train: 7.188 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.023, p_adj 0.04), bba0 (-0.359, p_adj 7.9e-15)
* C (trade-off) switches worse vs dashjs_throughput (-3.540, p_adj 9.1e-34), dashjs_dynamic (-0.958, p_adj 0.0043), hlsjs (-6.886, p_adj 1.1e-41), festive (-5.612, p_adj 4.2e-44), robustmpc (-2.903, p_adj 2.2e-22)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.142, p_adj 6e-40), hlsjs (-0.259, p_adj 3.1e-42), festive (-0.329, p_adj 9.2e-48), robustmpc (-0.146, p_adj 1.5e-27)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.353, p_adj 8.1e-29), hlsjs (-3.526, p_adj 7.9e-40), festive (-3.401, p_adj 8.4e-40), robustmpc (-2.512, p_adj 2.1e-31)


### v3pool / ad5
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.116
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.065
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* A1 scenario belgium_4g:train: 7.521 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs bba0 (-0.368, p_adj 3.6e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.879, p_adj 2.6e-36), dashjs_dynamic (-1.298, p_adj 0.00026), hlsjs (-7.225, p_adj 8.9e-43), festive (-5.952, p_adj 7.4e-45), robustmpc (-3.242, p_adj 4.5e-26)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.162, p_adj 3.6e-40), hlsjs (-0.279, p_adj 1.6e-43), festive (-0.349, p_adj 6.3e-48), robustmpc (-0.166, p_adj 2.7e-33)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.481, p_adj 8e-31), hlsjs (-3.654, p_adj 7.7e-41), festive (-3.529, p_adj 7.7e-41), robustmpc (-2.640, p_adj 4.7e-33)


### v3pool / ad3
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.112
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* C (trade-off) bitrate_mbps worse vs bba0 (-0.279, p_adj 8.7e-12)
* C (trade-off) switches worse vs dashjs_throughput (-3.955, p_adj 9.3e-36), dashjs_dynamic (-1.374, p_adj 0.00025), hlsjs (-7.301, p_adj 1.4e-42), festive (-6.028, p_adj 8.2e-45), robustmpc (-3.318, p_adj 3.2e-26)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.158, p_adj 5.9e-40), hlsjs (-0.275, p_adj 1.4e-43), festive (-0.345, p_adj 4.3e-48), robustmpc (-0.162, p_adj 3.3e-32)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.502, p_adj 9.6e-31), hlsjs (-3.675, p_adj 1.1e-40), festive (-3.550, p_adj 1.1e-40), robustmpc (-2.661, p_adj 5.3e-33)


### v3pool / ab6_ad5
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.116
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.065
* A1 scenario norway_3g:tram per-session vs bola: won 50/107, median -0.020
* A1 scenario belgium_4g:train: 7.521 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs bba0 (-0.374, p_adj 2.3e-16)
* C (trade-off) switches worse vs dashjs_throughput (-3.869, p_adj 2.5e-36), dashjs_dynamic (-1.287, p_adj 0.00024), hlsjs (-7.215, p_adj 8e-43), festive (-5.941, p_adj 5.9e-45), robustmpc (-3.232, p_adj 3e-26)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.163, p_adj 2.5e-40), hlsjs (-0.280, p_adj 1.7e-43), festive (-0.350, p_adj 6.3e-48), robustmpc (-0.166, p_adj 9.8e-34)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.474, p_adj 1e-30), hlsjs (-3.647, p_adj 7.7e-41), festive (-3.522, p_adj 7.7e-41), robustmpc (-2.633, p_adj 7.3e-33)


### v3pool / ab8_ad5
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.116
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.061
* A1 scenario norway_3g:tram per-session vs bola: won 45/107, median -0.020
* A1 scenario norway_3g:car: 0.499 vs best competitor 0.588
* A1 scenario belgium_4g:train: 7.208 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.068, p_adj 0.0017), bba0 (-0.404, p_adj 7.5e-18)
* C (trade-off) switches worse vs dashjs_throughput (-3.772, p_adj 4.8e-37), dashjs_dynamic (-1.190, p_adj 0.00039), hlsjs (-7.118, p_adj 6.1e-43), festive (-5.844, p_adj 5.6e-45), robustmpc (-3.135, p_adj 1.2e-25)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.162, p_adj 2e-41), hlsjs (-0.279, p_adj 8.7e-44), festive (-0.349, p_adj 9.2e-48), robustmpc (-0.166, p_adj 9.3e-34)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.488, p_adj 1.5e-31), hlsjs (-3.661, p_adj 2.9e-41), festive (-3.536, p_adj 2.9e-41), robustmpc (-2.647, p_adj 1.9e-33)


### v3pool / ab6_ad5_ev48
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.128
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.069
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.093
* A1 scenario norway_3g:tram per-session vs bola: won 43/107, median -0.029
* A1 scenario belgium_4g:train: 7.150 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.109, p_adj 4.9e-05), bba0 (-0.445, p_adj 5e-21)
* C (trade-off) switches worse vs dashjs_throughput (-4.779, p_adj 2.6e-40), bola (-1.284, p_adj 0.00095), dashjs_dynamic (-2.197, p_adj 2.8e-08), hlsjs (-8.125, p_adj 8.8e-44), festive (-6.851, p_adj 1.6e-46), robustmpc (-4.142, p_adj 2.2e-34)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.178, p_adj 3.2e-40), hlsjs (-0.295, p_adj 6.6e-44), festive (-0.365, p_adj 5.6e-48), robustmpc (-0.182, p_adj 7.1e-36)
* C (trade-off) oscillations worse vs dashjs_throughput (-3.097, p_adj 9.5e-34), bola (-0.796, p_adj 0.0038), dashjs_dynamic (-0.983, p_adj 0.00079), hlsjs (-4.270, p_adj 1.3e-41), festive (-4.145, p_adj 1.7e-41), robustmpc (-3.256, p_adj 2.2e-36)


## Overall: PASS on all three parts

* E: no (v3pool)
* s1_ff15: no (none)
* ab4: no (v3pool)
* ab6: no (none)
* ab8: no (none)
* ad5: no (none)
* ad3: no (none)
* ab6_ad5: no (none)
* ab8_ad5: no (none)
* ab6_ad5_ev48: no (none)
