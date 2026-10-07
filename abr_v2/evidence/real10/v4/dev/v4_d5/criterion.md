# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d5/rows.json


## all (n=879); good-QoE competitors for B: robustmpc

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 3 | 1 | 4 | no |
| cz1_tr1 | 10 | 0 | 0 | no |
| s1 | 10 | 0 | 0 | no |
| s1_ff2 | 8 | 0 | 0 | no |
| s1_ff15 | 8 | 0 | 0 | no |
| s1_ff2_low3 | 9 | 0 | 0 | no |
| s1_ff2_low6 | 9 | 0 | 0 | no |
| s1_ff2_low3_ev48 | 13 | 0 | 0 | no |
| s3_ff2_low3 | 10 | 0 | 0 | no |
| s0_ff2_low3 | 9 | 0 | 0 | no |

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


### all / cz1_tr1
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 10.995 vs best competitor 11.309
* A1 scenario belgium_4g:train: 6.666 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.221 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.195, p_adj 4.6e-24), bba0 (-0.656, p_adj 6.1e-55)
* C (trade-off) switches worse vs dashjs_throughput (-3.443, p_adj 3e-105), hlsjs (-8.058, p_adj 1.9e-137), festive (-6.883, p_adj 1.7e-140), robustmpc (-3.134, p_adj 8.3e-80)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.210, p_adj 3.2e-103), hlsjs (-0.445, p_adj 1.8e-137), festive (-0.533, p_adj 5.7e-143), robustmpc (-0.221, p_adj 3.6e-104)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.060, p_adj 3.8e-75), hlsjs (-3.510, p_adj 4.1e-127), festive (-3.421, p_adj 4.1e-127), robustmpc (-2.460, p_adj 7.4e-96)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.041, p_adj 0.005)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.271, p_adj 0.012), festive (-0.440, p_adj 0.028)


### all / s1
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.223 vs best competitor 11.309
* A1 scenario belgium_4g:train: 6.666 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.218, p_adj 3.1e-28), bba0 (-0.678, p_adj 5.2e-57)
* C (trade-off) switches worse vs dashjs_throughput (-3.630, p_adj 1.7e-110), hlsjs (-8.246, p_adj 1.8e-137), festive (-7.071, p_adj 1.4e-140), robustmpc (-3.322, p_adj 1.7e-84)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.218, p_adj 3.5e-108), hlsjs (-0.453, p_adj 1.8e-137), festive (-0.542, p_adj 5.7e-143), robustmpc (-0.229, p_adj 9.1e-107)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.176, p_adj 5.8e-81), hlsjs (-3.626, p_adj 1.4e-127), festive (-3.537, p_adj 1.4e-127), robustmpc (-2.576, p_adj 1.1e-98)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.041, p_adj 0.005)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.354, p_adj 0.012), festive (-0.523, p_adj 0.012)


### all / s1_ff2
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.666 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.207, p_adj 7.9e-28), bba0 (-0.667, p_adj 4.9e-55)
* C (trade-off) switches worse vs dashjs_throughput (-3.588, p_adj 2.4e-110), hlsjs (-8.204, p_adj 2.2e-136), festive (-7.028, p_adj 2.3e-140), robustmpc (-3.280, p_adj 5.1e-82)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.214, p_adj 1.1e-107), hlsjs (-0.449, p_adj 1.8e-136), festive (-0.537, p_adj 5.6e-143), robustmpc (-0.225, p_adj 6.8e-104)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.158, p_adj 2e-80), hlsjs (-3.608, p_adj 9e-127), festive (-3.519, p_adj 9e-127), robustmpc (-2.557, p_adj 6.7e-98)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.043, p_adj 0.0032)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.362, p_adj 0.0099), festive (-0.531, p_adj 0.012)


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


### all / s1_ff2_low3
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* A1 scenario norway_3g:tram per-session vs bola: won 31/107, median -0.086
* A1 scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.666 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.151 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.227, p_adj 2.9e-36), bba0 (-0.688, p_adj 3.8e-57)
* C (trade-off) switches worse vs dashjs_throughput (-2.397, p_adj 1e-64), hlsjs (-7.013, p_adj 2.5e-131), festive (-5.837, p_adj 2.6e-125), robustmpc (-2.089, p_adj 4.6e-40)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.206, p_adj 2.1e-95), hlsjs (-0.441, p_adj 2.2e-134), festive (-0.530, p_adj 8.1e-140), robustmpc (-0.217, p_adj 2.9e-91)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.462, p_adj 1.3e-52), hlsjs (-2.911, p_adj 1.1e-116), festive (-2.823, p_adj 1e-113), robustmpc (-1.861, p_adj 2.9e-69)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.036, p_adj 0.016)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.350, p_adj 0.021), festive (-0.519, p_adj 0.021)


### all / s1_ff2_low6
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* A1 scenario norway_3g:tram per-session vs bola: won 31/107, median -0.078
* A1 scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.666 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.151 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.227, p_adj 4.7e-36), bba0 (-0.687, p_adj 4.6e-57)
* C (trade-off) switches worse vs dashjs_throughput (-2.398, p_adj 7.7e-65), hlsjs (-7.014, p_adj 2.2e-131), festive (-5.838, p_adj 1.8e-125), robustmpc (-2.090, p_adj 4.2e-40)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.206, p_adj 2e-95), hlsjs (-0.441, p_adj 2.1e-134), festive (-0.530, p_adj 8.8e-140), robustmpc (-0.217, p_adj 2.7e-91)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.458, p_adj 2e-52), hlsjs (-2.908, p_adj 7.4e-117), festive (-2.819, p_adj 6.1e-114), robustmpc (-1.858, p_adj 5.5e-69)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.038, p_adj 0.013)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.366, p_adj 0.013), festive (-0.535, p_adj 0.013)


### all / s1_ff2_low3_ev48
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario norway_3g:train per-session vs bola: won 9/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.173
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.143
* A1 scenario norway_3g:metro per-session vs festive: won 7/14, median -0.008
* A1 scenario norway_3g:tram per-session vs bola: won 30/107, median -0.098
* A1 scenario norway_3g:tram per-session vs festive: won 39/107, median -0.045
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.002
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.574 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: 0.403 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.270, p_adj 4.6e-43), bba0 (-0.730, p_adj 1.2e-61)
* C (trade-off) switches worse vs dashjs_throughput (-2.662, p_adj 4.4e-72), hlsjs (-7.278, p_adj 3.6e-132), festive (-6.102, p_adj 3.8e-128), robustmpc (-2.354, p_adj 2.3e-49)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.215, p_adj 1e-98), hlsjs (-0.450, p_adj 6.5e-135), festive (-0.538, p_adj 4.2e-140), robustmpc (-0.226, p_adj 1.6e-96)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.597, p_adj 2.1e-58), hlsjs (-3.047, p_adj 1.3e-119), festive (-2.958, p_adj 6.7e-117), robustmpc (-1.997, p_adj 6.9e-75)


### all / s3_ff2_low3
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* A1 scenario norway_3g:tram per-session vs bola: won 31/107, median -0.086
* A1 scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.178 vs best competitor 11.309
* A1 scenario belgium_4g:train: 6.666 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.235 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.211, p_adj 1.4e-32), bba0 (-0.672, p_adj 1.1e-55)
* C (trade-off) switches worse vs dashjs_throughput (-2.240, p_adj 5.7e-60), hlsjs (-6.856, p_adj 2.6e-131), festive (-5.680, p_adj 7e-125), robustmpc (-1.932, p_adj 1.1e-36)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.200, p_adj 6.3e-91), hlsjs (-0.435, p_adj 2.2e-134), festive (-0.523, p_adj 8.1e-140), robustmpc (-0.211, p_adj 8.2e-89)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.357, p_adj 1.9e-47), hlsjs (-2.807, p_adj 1.4e-116), festive (-2.718, p_adj 1.7e-113), robustmpc (-1.757, p_adj 6.2e-66)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.036, p_adj 0.016)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.264, p_adj 0.021)


### all / s0_ff2_low3
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* A1 scenario norway_3g:tram per-session vs bola: won 31/107, median -0.086
* A1 scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.653 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: 0.397 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.253, p_adj 2.2e-40), bba0 (-0.713, p_adj 2.5e-59)
* C (trade-off) switches worse vs dashjs_throughput (-2.555, p_adj 7.6e-68), hlsjs (-7.171, p_adj 2.4e-131), festive (-5.995, p_adj 1.9e-125), robustmpc (-2.247, p_adj 2.6e-43)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.212, p_adj 9e-97), hlsjs (-0.447, p_adj 2.1e-134), festive (-0.536, p_adj 8.1e-140), robustmpc (-0.223, p_adj 2.7e-92)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.573, p_adj 1.2e-55), hlsjs (-3.023, p_adj 2.6e-117), festive (-2.934, p_adj 9.5e-115), robustmpc (-1.973, p_adj 7.7e-72)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.036, p_adj 0.016)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 4 | 3 | 7 | no |
| cz1_tr1 | 4 | 0 | 4 | no |
| s1 | 4 | 0 | 3 | no |
| s1_ff2 | 4 | 0 | 3 | no |
| s1_ff15 | 4 | 0 | 3 | no |
| s1_ff2_low3 | 4 | 0 | 1 | no |
| s1_ff2_low6 | 4 | 0 | 3 | no |
| s1_ff2_low3_ev48 | 5 | 1 | 1 | no |
| s3_ff2_low3 | 4 | 0 | 3 | no |
| s0_ff2_low3 | 4 | 1 | 1 | no |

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


### irish4g / cz1_tr1
* A1 mean easy vs bba0: tie (+0.385, p 0.065)
* A1 per-session easy vs bba0: won 19/26, median +0.330, p 0.073
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario ireland_4g:train_B: -0.221 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.719, p_adj 0.004), bola (-0.639, p_adj 0.0034)
* B stall_events worse vs robustmpc (-0.078, p_adj 0.02)
* B longest_stall_s worse vs bola (-0.532, p_adj 0.00027)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.211, p_adj 6.2e-17), bba0 (-0.732, p_adj 4.6e-36)
* C (trade-off) switches worse vs dashjs_throughput (-3.327, p_adj 1.6e-69), hlsjs (-8.564, p_adj 9.6e-94), festive (-7.437, p_adj 1.8e-95), robustmpc (-3.180, p_adj 1.8e-54)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.237, p_adj 5.8e-72), hlsjs (-0.530, p_adj 5.5e-94), festive (-0.628, p_adj 8e-97), robustmpc (-0.252, p_adj 2.2e-75)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.963, p_adj 6.2e-48), hlsjs (-3.547, p_adj 8.2e-87), festive (-3.476, p_adj 8.2e-87), robustmpc (-2.480, p_adj 5.8e-66)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.097, p_adj 1.4e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.687, p_adj 0.00048)


### irish4g / s1
* A1 mean easy vs bba0: tie (+0.371, p 0.076)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.086
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.614, p_adj 0.042), bola (-0.534, p_adj 0.042)
* B longest_stall_s worse vs bola (-0.609, p_adj 0.00024)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.238, p_adj 1.7e-20), bba0 (-0.759, p_adj 1.1e-37)
* C (trade-off) switches worse vs dashjs_throughput (-3.549, p_adj 2.1e-74), hlsjs (-8.786, p_adj 9.6e-94), festive (-7.659, p_adj 1.7e-95), robustmpc (-3.402, p_adj 2.2e-58)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.247, p_adj 2e-75), hlsjs (-0.541, p_adj 5.4e-94), festive (-0.638, p_adj 8e-97), robustmpc (-0.262, p_adj 3.6e-77)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.112, p_adj 3.3e-53), hlsjs (-3.697, p_adj 2.8e-87), festive (-3.625, p_adj 2.8e-87), robustmpc (-2.629, p_adj 1.6e-68)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.097, p_adj 1.4e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.765, p_adj 0.00023)


### irish4g / s1_ff2
* A1 mean easy vs bba0: tie (+0.376, p 0.072)
* A1 per-session easy vs bba0: won 19/26, median +0.301, p 0.073
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.621, p_adj 0.035), bola (-0.541, p_adj 0.035)
* B longest_stall_s worse vs bola (-0.616, p_adj 0.00024)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.230, p_adj 3.6e-20), bba0 (-0.751, p_adj 5.2e-37)
* C (trade-off) switches worse vs dashjs_throughput (-3.510, p_adj 4.9e-74), hlsjs (-8.747, p_adj 4.3e-93), festive (-7.620, p_adj 2.6e-95), robustmpc (-3.363, p_adj 9.1e-57)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.244, p_adj 5.2e-75), hlsjs (-0.537, p_adj 1.7e-93), festive (-0.634, p_adj 8e-97), robustmpc (-0.258, p_adj 3e-75)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.093, p_adj 1.1e-52), hlsjs (-3.678, p_adj 8.7e-87), festive (-3.607, p_adj 8.7e-87), robustmpc (-2.610, p_adj 4.1e-68)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.097, p_adj 1.4e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.772, p_adj 0.00024)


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


### irish4g / s1_ff2_low3
* A1 mean easy vs bba0: tie (+0.376, p 0.072)
* A1 per-session easy vs bba0: won 19/26, median +0.301, p 0.073
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* A1 scenario ireland_4g:train_B: -0.151 vs best competitor 0.596
* B longest_stall_s worse vs bola (-0.612, p_adj 0.00032)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.236, p_adj 1.3e-21), bba0 (-0.757, p_adj 2.3e-37)
* C (trade-off) switches worse vs dashjs_throughput (-3.141, p_adj 1.1e-66), hlsjs (-8.378, p_adj 7.1e-93), festive (-7.251, p_adj 2.4e-94), robustmpc (-2.993, p_adj 2.2e-51)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.241, p_adj 1.2e-73), hlsjs (-0.535, p_adj 2.7e-93), festive (-0.632, p_adj 1.2e-96), robustmpc (-0.256, p_adj 2.9e-74)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.853, p_adj 2e-47), hlsjs (-3.437, p_adj 7.5e-86), festive (-3.366, p_adj 4.8e-85), robustmpc (-2.369, p_adj 5.4e-64)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.093, p_adj 4.6e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.768, p_adj 0.00027)


### irish4g / s1_ff2_low6
* A1 mean easy vs bba0: tie (+0.376, p 0.072)
* A1 per-session easy vs bba0: won 19/26, median +0.301, p 0.073
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* A1 scenario ireland_4g:train_B: -0.151 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.627, p_adj 0.038), bola (-0.548, p_adj 0.038)
* B longest_stall_s worse vs bola (-0.636, p_adj 0.00015)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.235, p_adj 1.4e-21), bba0 (-0.757, p_adj 2.5e-37)
* C (trade-off) switches worse vs dashjs_throughput (-3.141, p_adj 8.8e-67), hlsjs (-8.378, p_adj 7.1e-93), festive (-7.251, p_adj 2.3e-94), robustmpc (-2.993, p_adj 3.1e-51)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.241, p_adj 1.2e-73), hlsjs (-0.535, p_adj 2.6e-93), festive (-0.632, p_adj 1.2e-96), robustmpc (-0.256, p_adj 3e-74)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.851, p_adj 2.3e-47), hlsjs (-3.436, p_adj 7.5e-86), festive (-3.364, p_adj 4.9e-85), robustmpc (-2.368, p_adj 9.5e-64)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.093, p_adj 4.6e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.792, p_adj 0.00012)


### irish4g / s1_ff2_low3_ev48
* A1 mean easy vs bba0: tie (+0.341, p 0.11)
* A1 per-session easy vs bba0: won 17/26, median +0.265, p 0.16
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.002
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario ireland_4g:train_B: 0.403 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.013, p_adj 0.036)
* B longest_stall_s worse vs bola (-0.557, p_adj 0.0028)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.273, p_adj 6.8e-26), bba0 (-0.795, p_adj 1e-39)
* C (trade-off) switches worse vs dashjs_throughput (-3.358, p_adj 5.8e-69), hlsjs (-8.595, p_adj 2.1e-93), festive (-7.468, p_adj 1.7e-94), robustmpc (-3.210, p_adj 6.8e-56)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.247, p_adj 3.8e-75), hlsjs (-0.541, p_adj 9.6e-94), festive (-0.638, p_adj 1.2e-96), robustmpc (-0.262, p_adj 1.8e-76)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.944, p_adj 2.1e-49), hlsjs (-3.529, p_adj 8.8e-87), festive (-3.458, p_adj 3.6e-86), robustmpc (-2.461, p_adj 1.4e-65)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.086, p_adj 1.6e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.712, p_adj 0.00097)


### irish4g / s3_ff2_low3
* A1 mean easy vs bba0: tie (+0.376, p 0.072)
* A1 per-session easy vs bba0: won 19/26, median +0.301, p 0.073
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* A1 scenario ireland_4g:train_B: -0.235 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.674, p_adj 0.017), bola (-0.594, p_adj 0.01)
* B longest_stall_s worse vs bola (-0.528, p_adj 0.00029)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.217, p_adj 8.8e-19), bba0 (-0.739, p_adj 2.7e-36)
* C (trade-off) switches worse vs dashjs_throughput (-2.963, p_adj 1.3e-62), hlsjs (-8.200, p_adj 7.1e-93), festive (-7.073, p_adj 2.6e-94), robustmpc (-2.815, p_adj 8.6e-49)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.234, p_adj 1.3e-70), hlsjs (-0.527, p_adj 2.7e-93), festive (-0.624, p_adj 1.2e-96), robustmpc (-0.248, p_adj 7e-73)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.717, p_adj 6.7e-43), hlsjs (-3.302, p_adj 1e-85), festive (-3.231, p_adj 6.8e-85), robustmpc (-2.234, p_adj 9.5e-62)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.093, p_adj 4.6e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.684, p_adj 0.00092)


### irish4g / s0_ff2_low3
* A1 mean easy vs bba0: tie (+0.352, p 0.094)
* A1 per-session easy vs bba0: won 18/26, median +0.301, p 0.14
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario ireland_4g:train_B: 0.397 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.013, p_adj 0.035)
* B longest_stall_s worse vs bola (-0.461, p_adj 0.0017)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.268, p_adj 6.5e-25), bba0 (-0.790, p_adj 4e-39)
* C (trade-off) switches worse vs dashjs_throughput (-3.351, p_adj 6.2e-69), hlsjs (-8.588, p_adj 7.2e-93), festive (-7.461, p_adj 3.2e-94), robustmpc (-3.203, p_adj 3e-54)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.249, p_adj 2e-74), hlsjs (-0.542, p_adj 2.6e-93), festive (-0.640, p_adj 1.2e-96), robustmpc (-0.264, p_adj 5.1e-75)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.992, p_adj 1.4e-49), hlsjs (-3.576, p_adj 5.5e-86), festive (-3.505, p_adj 2.3e-85), robustmpc (-2.508, p_adj 9.9e-66)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.093, p_adj 4.6e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.617, p_adj 0.00068)


## v3pool (n=289); good-QoE competitors for B: robustmpc

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| E | 0 | 0 | 0 | **PASS** |
| cz1_tr1 | 13 | 0 | 0 | no |
| s1 | 13 | 0 | 0 | no |
| s1_ff2 | 10 | 0 | 0 | no |
| s1_ff15 | 7 | 0 | 0 | no |
| s1_ff2_low3 | 11 | 2 | 0 | no |
| s1_ff2_low6 | 11 | 2 | 0 | no |
| s1_ff2_low3_ev48 | 15 | 2 | 0 | no |
| s3_ff2_low3 | 12 | 2 | 0 | no |
| s0_ff2_low3 | 11 | 2 | 0 | no |

### v3pool / E
* C (trade-off) bitrate_mbps worse vs bba0 (-0.130, p_adj 7.2e-05)
* C (trade-off) switches worse vs dashjs_throughput (-3.713, p_adj 2.1e-30), dashjs_dynamic (-1.131, p_adj 0.002), hlsjs (-7.059, p_adj 1.8e-40), festive (-5.785, p_adj 5.3e-43), robustmpc (-3.076, p_adj 1.2e-21)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 2.7e-34), hlsjs (-0.248, p_adj 1.6e-41), festive (-0.318, p_adj 6.2e-48), robustmpc (-0.135, p_adj 1.1e-24)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.405, p_adj 1.1e-27), hlsjs (-3.578, p_adj 1.2e-38), festive (-3.453, p_adj 1.4e-38), robustmpc (-2.564, p_adj 1.3e-30)


### v3pool / cz1_tr1
* A1 per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* A1 mean easy vs bba0: tie (+0.583, p 0.063)
* A1 per-session easy vs bba0: won 9/11, median +0.265, p 0.084
* A1 mean easy vs hlsjs: tie (+1.277, p 0.072)
* A1 per-session easy vs hlsjs: won 7/11, median +0.444, p 0.11
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 10.995 vs best competitor 11.309
* A1 scenario belgium_4g:train: 6.666 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.163, p_adj 1.8e-10), bba0 (-0.499, p_adj 2.3e-24)
* C (trade-off) switches worse vs dashjs_throughput (-3.678, p_adj 3.4e-37), dashjs_dynamic (-1.097, p_adj 0.00049), hlsjs (-7.024, p_adj 2.2e-44), festive (-5.751, p_adj 6.9e-46), robustmpc (-3.042, p_adj 7.5e-27)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.154, p_adj 2.8e-37), hlsjs (-0.271, p_adj 2.5e-45), festive (-0.341, p_adj 3e-47), robustmpc (-0.158, p_adj 6.3e-31)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.260, p_adj 4.3e-29), hlsjs (-3.433, p_adj 1.1e-41), festive (-3.308, p_adj 1.1e-41), robustmpc (-2.419, p_adj 1.9e-31)


### v3pool / s1
* A1 per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* A1 mean easy vs bba0: tie (+0.583, p 0.063)
* A1 per-session easy vs bba0: won 9/11, median +0.265, p 0.084
* A1 mean easy vs hlsjs: tie (+1.277, p 0.072)
* A1 per-session easy vs hlsjs: won 7/11, median +0.444, p 0.11
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.223 vs best competitor 11.309
* A1 scenario belgium_4g:train: 6.666 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.177, p_adj 5.4e-11), bba0 (-0.513, p_adj 4.7e-25)
* C (trade-off) switches worse vs dashjs_throughput (-3.796, p_adj 8.8e-38), dashjs_dynamic (-1.215, p_adj 0.00014), hlsjs (-7.142, p_adj 2.2e-44), festive (-5.869, p_adj 6.5e-46), robustmpc (-3.159, p_adj 1.1e-27)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.158, p_adj 5.7e-39), hlsjs (-0.275, p_adj 2.5e-45), festive (-0.345, p_adj 3e-47), robustmpc (-0.162, p_adj 4e-31)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.308, p_adj 1.6e-29), hlsjs (-3.481, p_adj 1.1e-41), festive (-3.356, p_adj 1.1e-41), robustmpc (-2.467, p_adj 8.1e-32)


### v3pool / s1_ff2
* A1 per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.083
* A1 per-session easy vs bba0: won 9/11, median +0.265, p 0.081
* A1 mean easy vs hlsjs: tie (+1.321, p 0.061)
* A1 per-session easy vs hlsjs: won 8/11, median +0.444, p 0.058
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.666 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.159, p_adj 8e-11), bba0 (-0.495, p_adj 1.2e-22)
* C (trade-off) switches worse vs dashjs_throughput (-3.747, p_adj 5.8e-38), dashjs_dynamic (-1.166, p_adj 0.00021), hlsjs (-7.093, p_adj 5.5e-44), festive (-5.820, p_adj 7.6e-46), robustmpc (-3.111, p_adj 7.2e-27)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.152, p_adj 5.8e-39), hlsjs (-0.269, p_adj 7.8e-45), festive (-0.339, p_adj 2.9e-47), robustmpc (-0.156, p_adj 1.9e-30)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.291, p_adj 1.6e-29), hlsjs (-3.464, p_adj 2.3e-41), festive (-3.339, p_adj 2.3e-41), robustmpc (-2.450, p_adj 2e-31)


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


### v3pool / s1_ff2_low3
* A1 per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.083
* A1 per-session easy vs bba0: won 9/11, median +0.265, p 0.081
* A1 mean easy vs hlsjs: tie (+1.321, p 0.061)
* A1 per-session easy vs hlsjs: won 8/11, median +0.444, p 0.058
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* A1 scenario norway_3g:tram per-session vs bola: won 31/107, median -0.086
* A1 scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.666 vs best competitor 7.680
* A2 log_qoe worse vs dashjs_throughput (-0.047, p_adj 0.001), bola (-0.048, p_adj 0.018)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.211, p_adj 4.9e-19), bba0 (-0.547, p_adj 2.4e-24)
* C (trade-off) switches worse vs dashjs_throughput (-0.879, p_adj 3.4e-05), hlsjs (-4.225, p_adj 1.4e-36), festive (-2.952, p_adj 1.1e-23)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.134, p_adj 8e-22), hlsjs (-0.251, p_adj 3.4e-42), festive (-0.321, p_adj 8.5e-41), robustmpc (-0.137, p_adj 9.9e-13)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.664, p_adj 1.8e-07), hlsjs (-1.837, p_adj 3.9e-32), festive (-1.713, p_adj 1.3e-28), robustmpc (-0.824, p_adj 3.6e-08)


### v3pool / s1_ff2_low6
* A1 per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.083
* A1 per-session easy vs bba0: won 9/11, median +0.265, p 0.081
* A1 mean easy vs hlsjs: tie (+1.321, p 0.061)
* A1 per-session easy vs hlsjs: won 8/11, median +0.444, p 0.058
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* A1 scenario norway_3g:tram per-session vs bola: won 31/107, median -0.078
* A1 scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.666 vs best competitor 7.680
* A2 log_qoe worse vs dashjs_throughput (-0.043, p_adj 0.0023), bola (-0.044, p_adj 0.029)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.209, p_adj 6.3e-19), bba0 (-0.545, p_adj 2.9e-24)
* C (trade-off) switches worse vs dashjs_throughput (-0.882, p_adj 3.2e-05), hlsjs (-4.228, p_adj 1e-36), festive (-2.955, p_adj 7.1e-24)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.134, p_adj 8e-22), hlsjs (-0.251, p_adj 3.4e-42), festive (-0.321, p_adj 5.9e-41), robustmpc (-0.138, p_adj 7.3e-13)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.657, p_adj 2.3e-07), hlsjs (-1.830, p_adj 2.6e-32), festive (-1.706, p_adj 7.4e-29), robustmpc (-0.817, p_adj 4e-08)


### v3pool / s1_ff2_low3_ev48
* A1 per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.083
* A1 mean easy vs bba0: tie (+0.590, p 0.052)
* A1 per-session easy vs bba0: won 9/11, median +0.245, p 0.081
* A1 mean easy vs hlsjs: tie (+1.284, p 0.064)
* A1 per-session easy vs hlsjs: won 8/11, median +0.444, p 0.073
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario norway_3g:train per-session vs bola: won 9/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.173
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.143
* A1 scenario norway_3g:metro per-session vs festive: won 7/14, median -0.008
* A1 scenario norway_3g:tram per-session vs bola: won 30/107, median -0.098
* A1 scenario norway_3g:tram per-session vs festive: won 39/107, median -0.045
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.574 vs best competitor 7.680
* A2 log_qoe worse vs dashjs_throughput (-0.072, p_adj 3.6e-06), bola (-0.073, p_adj 0.0003)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.263, p_adj 8.5e-22), dashjs_dynamic (-0.003, p_adj 7e-07), bba0 (-0.598, p_adj 5.4e-27)
* C (trade-off) switches worse vs dashjs_throughput (-1.242, p_adj 5.5e-08), hlsjs (-4.588, p_adj 9.4e-38), festive (-3.315, p_adj 1.5e-27), robustmpc (-0.606, p_adj 0.023)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.148, p_adj 1.5e-23), hlsjs (-0.265, p_adj 4e-42), festive (-0.335, p_adj 8.9e-42), robustmpc (-0.152, p_adj 6.9e-16)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.889, p_adj 1.4e-10), hlsjs (-2.062, p_adj 4.1e-34), festive (-1.938, p_adj 4.2e-31), robustmpc (-1.048, p_adj 2.8e-11)


### v3pool / s3_ff2_low3
* A1 per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.083
* A1 per-session easy vs bba0: won 9/11, median +0.265, p 0.081
* A1 mean easy vs hlsjs: tie (+1.321, p 0.061)
* A1 per-session easy vs hlsjs: won 8/11, median +0.444, p 0.058
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* A1 scenario norway_3g:tram per-session vs bola: won 31/107, median -0.086
* A1 scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.178 vs best competitor 11.309
* A1 scenario belgium_4g:train: 6.666 vs best competitor 7.680
* A2 log_qoe worse vs dashjs_throughput (-0.043, p_adj 0.0016), bola (-0.044, p_adj 0.022)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.199, p_adj 3.8e-18), bba0 (-0.535, p_adj 7.1e-24)
* C (trade-off) switches worse vs dashjs_throughput (-0.765, p_adj 0.00014), hlsjs (-4.111, p_adj 1.4e-36), festive (-2.837, p_adj 2.2e-23)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.131, p_adj 1.8e-20), hlsjs (-0.247, p_adj 3.4e-42), festive (-0.317, p_adj 8.5e-41), robustmpc (-0.134, p_adj 4.5e-12)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.623, p_adj 5.8e-07), hlsjs (-1.796, p_adj 3.8e-32), festive (-1.671, p_adj 1.5e-28), robustmpc (-0.782, p_adj 9.4e-08)


### v3pool / s0_ff2_low3
* A1 per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.083
* A1 per-session easy vs bba0: won 9/11, median +0.265, p 0.081
* A1 mean easy vs hlsjs: tie (+1.321, p 0.061)
* A1 per-session easy vs hlsjs: won 8/11, median +0.444, p 0.058
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* A1 scenario norway_3g:tram per-session vs bola: won 31/107, median -0.086
* A1 scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.653 vs best competitor 7.680
* A2 log_qoe worse vs dashjs_throughput (-0.052, p_adj 0.00055), bola (-0.053, p_adj 0.008)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.221, p_adj 1e-19), bba0 (-0.557, p_adj 1.3e-24)
* C (trade-off) switches worse vs dashjs_throughput (-0.931, p_adj 2.1e-05), hlsjs (-4.277, p_adj 1.4e-36), festive (-3.003, p_adj 7.7e-24)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.136, p_adj 7e-22), hlsjs (-0.253, p_adj 3.4e-42), festive (-0.323, p_adj 8.5e-41), robustmpc (-0.140, p_adj 8.3e-13)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.720, p_adj 3.9e-08), hlsjs (-1.893, p_adj 1.2e-32), festive (-1.768, p_adj 3.1e-29), robustmpc (-0.879, p_adj 1.2e-08)


## Overall: PASS on all three parts

* E: no (v3pool)
* cz1_tr1: no (none)
* s1: no (none)
* s1_ff2: no (none)
* s1_ff15: no (none)
* s1_ff2_low3: no (none)
* s1_ff2_low6: no (none)
* s1_ff2_low3_ev48: no (none)
* s3_ff2_low3: no (none)
* s0_ff2_low3: no (none)
