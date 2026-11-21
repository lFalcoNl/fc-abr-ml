# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d6/rows.json


## all (n=879); good-QoE competitors for B: robustmpc

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| s1_ff15 | 8 | 0 | 0 | no |
| lo_ff15 | 8 | 0 | 0 | no |
| lo_ff1 | 8 | 0 | 1 | no |
| lo_ff1_s0 | 7 | 1 | 0 | no |
| lo_ff1_s3 | 8 | 0 | 1 | no |
| lo_ff1_calm2 | 7 | 0 | 2 | no |
| lo_ff1_ev48 | 8 | 1 | 0 | no |
| lo_ff1_low3 | 9 | 0 | 0 | no |
| ff1 | 8 | 0 | 1 | no |
| lo3_ff1 | 8 | 0 | 1 | no |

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


### all / lo_ff15
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.815 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.192, p_adj 1.8e-25), bba0 (-0.652, p_adj 9.7e-53)
* C (trade-off) switches worse vs dashjs_throughput (-3.535, p_adj 4e-109), hlsjs (-8.150, p_adj 6.8e-136), festive (-6.975, p_adj 4e-140), robustmpc (-3.226, p_adj 1.9e-80)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.209, p_adj 2.2e-107), hlsjs (-0.444, p_adj 1.1e-135), festive (-0.532, p_adj 5.6e-143), robustmpc (-0.220, p_adj 7.4e-103)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.115, p_adj 1.3e-78), hlsjs (-3.564, p_adj 2.7e-126), festive (-3.476, p_adj 2.7e-126), robustmpc (-2.514, p_adj 9.5e-97)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.046, p_adj 0.002)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.393, p_adj 0.0014), festive (-0.562, p_adj 0.0043)


### all / lo_ff1
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* A1 scenario belgium_4g:train: 7.421 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.279 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.528, p_adj 0.015)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.134, p_adj 3.9e-17), bba0 (-0.594, p_adj 2.4e-43)
* C (trade-off) switches worse vs dashjs_throughput (-3.282, p_adj 1e-99), hlsjs (-7.898, p_adj 1e-133), festive (-6.722, p_adj 1.3e-139), robustmpc (-2.974, p_adj 2.6e-70)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.188, p_adj 2.7e-99), hlsjs (-0.423, p_adj 4.4e-133), festive (-0.512, p_adj 5.6e-143), robustmpc (-0.199, p_adj 1.1e-89)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.016, p_adj 2.6e-72), hlsjs (-3.465, p_adj 1.6e-122), festive (-3.377, p_adj 1.6e-122), robustmpc (-2.415, p_adj 6.2e-92)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.072, p_adj 4.8e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.472, p_adj 2.6e-05), festive (-0.641, p_adj 0.0003)


### all / lo_ff1_s0
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 7.411 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: 0.294 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.018, p_adj 0.013)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.155, p_adj 1.9e-20), bba0 (-0.615, p_adj 5.2e-45)
* C (trade-off) switches worse vs dashjs_throughput (-3.445, p_adj 1.8e-102), hlsjs (-8.060, p_adj 1e-133), festive (-6.885, p_adj 1.9e-139), robustmpc (-3.137, p_adj 2.5e-73)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.193, p_adj 7.9e-101), hlsjs (-0.429, p_adj 4.1e-133), festive (-0.517, p_adj 5.6e-143), robustmpc (-0.205, p_adj 3.7e-91)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.144, p_adj 4.3e-75), hlsjs (-3.594, p_adj 1.4e-122), festive (-3.505, p_adj 1.4e-122), robustmpc (-2.544, p_adj 1.1e-93)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.072, p_adj 4.8e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.357, p_adj 0.00015), festive (-0.526, p_adj 0.00082)


### all / lo_ff1_s3
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.239 vs best competitor 11.309
* A1 scenario belgium_4g:train: 7.421 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.289 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.551, p_adj 0.0094)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.120, p_adj 2.1e-14), bba0 (-0.581, p_adj 2.9e-42)
* C (trade-off) switches worse vs dashjs_throughput (-3.111, p_adj 9.3e-95), hlsjs (-7.727, p_adj 1.1e-133), festive (-6.552, p_adj 1.6e-139), robustmpc (-2.803, p_adj 3.9e-66)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.180, p_adj 1.1e-95), hlsjs (-0.416, p_adj 4.5e-133), festive (-0.504, p_adj 5.6e-143), robustmpc (-0.192, p_adj 1.1e-87)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.911, p_adj 1.6e-67), hlsjs (-3.361, p_adj 3.1e-122), festive (-3.272, p_adj 3.1e-122), robustmpc (-2.311, p_adj 2.1e-89)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.384, p_adj 0.041)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.072, p_adj 4.8e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.372, p_adj 5.3e-05), festive (-0.541, p_adj 0.0011)


### all / lo_ff1_calm2
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.008
* A1 scenario norway_3g:car: 0.538 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* A1 scenario belgium_4g:train: 7.472 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.231 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.633, p_adj 0.00039)
* B stall_events worse vs robustmpc (-0.047, p_adj 0.039)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.091, p_adj 9.3e-10), bba0 (-0.551, p_adj 1.9e-39)
* C (trade-off) switches worse vs dashjs_throughput (-2.952, p_adj 2.6e-89), hlsjs (-7.568, p_adj 1.2e-132), festive (-6.392, p_adj 1.1e-138), robustmpc (-2.644, p_adj 4e-60)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.173, p_adj 2.1e-89), hlsjs (-0.408, p_adj 7.4e-133), festive (-0.497, p_adj 1.4e-142), robustmpc (-0.184, p_adj 3.2e-82)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.768, p_adj 1.4e-62), hlsjs (-3.217, p_adj 2.3e-119), festive (-3.129, p_adj 5.2e-120), robustmpc (-2.167, p_adj 5.4e-82)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs bola (-0.465, p_adj 0.014)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs bola (-0.035, p_adj 0.0092), festive (-0.090, p_adj 2.2e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.541, p_adj 3.6e-07), festive (-0.709, p_adj 7.4e-06)


### all / lo_ff1_ev48
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.123
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 7.166 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: 0.348 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.013, p_adj 0.037)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.194, p_adj 1.4e-26), bba0 (-0.655, p_adj 4.8e-50)
* C (trade-off) switches worse vs dashjs_throughput (-3.721, p_adj 7.3e-108), dashjs_dynamic (-0.298, p_adj 0.021), hlsjs (-8.337, p_adj 1.2e-134), festive (-7.162, p_adj 1e-140), robustmpc (-3.413, p_adj 6.6e-84)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.204, p_adj 3.5e-102), hlsjs (-0.439, p_adj 1.3e-134), festive (-0.527, p_adj 2.5e-143), robustmpc (-0.215, p_adj 4.4e-99)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.296, p_adj 2.1e-80), hlsjs (-3.745, p_adj 6.5e-125), festive (-3.656, p_adj 4.4e-125), robustmpc (-2.695, p_adj 6.8e-99)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.055, p_adj 0.00035)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.423, p_adj 0.0026), festive (-0.592, p_adj 0.0026)


### all / lo_ff1_low3
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* A1 scenario norway_3g:tram per-session vs bola: won 31/107, median -0.078
* A1 scenario norway_3g:tram per-session vs festive: won 43/107, median -0.033
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* A1 scenario belgium_4g:train: 7.421 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.280 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.155, p_adj 1.1e-24), bba0 (-0.615, p_adj 4e-45)
* C (trade-off) switches worse vs dashjs_throughput (-2.102, p_adj 4.4e-54), hlsjs (-6.718, p_adj 4.2e-128), festive (-5.543, p_adj 1.7e-123), robustmpc (-1.794, p_adj 9.5e-31)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.180, p_adj 5.8e-87), hlsjs (-0.415, p_adj 6e-131), festive (-0.504, p_adj 8.3e-140), robustmpc (-0.191, p_adj 1.2e-77)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.332, p_adj 6.5e-45), hlsjs (-2.782, p_adj 2e-112), festive (-2.693, p_adj 1.6e-109), robustmpc (-1.732, p_adj 1e-63)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.064, p_adj 6.6e-05)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.460, p_adj 0.00011), festive (-0.629, p_adj 0.00057)


### all / ff1
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* A1 scenario belgium_4g:train: 7.421 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.279 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.525, p_adj 0.018)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.134, p_adj 2.6e-17), bba0 (-0.594, p_adj 2.3e-43)
* C (trade-off) switches worse vs dashjs_throughput (-3.296, p_adj 5e-100), hlsjs (-7.911, p_adj 9.9e-134), festive (-6.736, p_adj 8.3e-140), robustmpc (-2.987, p_adj 1.3e-70)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.188, p_adj 2.7e-99), hlsjs (-0.423, p_adj 4.4e-133), festive (-0.512, p_adj 5.6e-143), robustmpc (-0.199, p_adj 1e-89)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.032, p_adj 1.1e-72), hlsjs (-3.481, p_adj 1.6e-122), festive (-3.392, p_adj 1.6e-122), robustmpc (-2.431, p_adj 2e-92)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.071, p_adj 6.5e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.472, p_adj 2.8e-05), festive (-0.641, p_adj 0.00031)


### all / lo3_ff1
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* A1 scenario belgium_4g:train: 7.421 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.279 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.528, p_adj 0.015)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.134, p_adj 3.9e-17), bba0 (-0.594, p_adj 2.4e-43)
* C (trade-off) switches worse vs dashjs_throughput (-3.282, p_adj 1e-99), hlsjs (-7.898, p_adj 1e-133), festive (-6.722, p_adj 1.3e-139), robustmpc (-2.974, p_adj 2.6e-70)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.188, p_adj 2.7e-99), hlsjs (-0.423, p_adj 4.4e-133), festive (-0.512, p_adj 5.6e-143), robustmpc (-0.199, p_adj 1.1e-89)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.016, p_adj 2.6e-72), hlsjs (-3.465, p_adj 1.6e-122), festive (-3.377, p_adj 1.6e-122), robustmpc (-2.415, p_adj 6.2e-92)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.072, p_adj 4.8e-06)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.472, p_adj 2.6e-05), festive (-0.641, p_adj 0.0003)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| s1_ff15 | 4 | 0 | 3 | no |
| lo_ff15 | 4 | 0 | 3 | no |
| lo_ff1 | 2 | 1 | 7 | no |
| lo_ff1_s0 | 2 | 2 | 5 | no |
| lo_ff1_s3 | 2 | 1 | 7 | no |
| lo_ff1_calm2 | 1 | 0 | 8 | no |
| lo_ff1_ev48 | 4 | 2 | 5 | no |
| lo_ff1_low3 | 2 | 1 | 6 | no |
| ff1 | 2 | 1 | 7 | no |
| lo3_ff1 | 2 | 1 | 7 | no |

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


### irish4g / lo_ff15
* A1 mean easy vs bba0: tie (+0.411, p 0.061)
* A1 per-session easy vs bba0: won 19/26, median +0.301, p 0.066
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.680, p_adj 0.0039), bola (-0.600, p_adj 0.0039)
* B longest_stall_s worse vs bola (-0.663, p_adj 1.5e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.213, p_adj 2.8e-18), bba0 (-0.734, p_adj 1.9e-35)
* C (trade-off) switches worse vs dashjs_throughput (-3.478, p_adj 1.9e-73), hlsjs (-8.715, p_adj 9.9e-93), festive (-7.588, p_adj 2.8e-95), robustmpc (-3.331, p_adj 2.4e-56)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.240, p_adj 1.1e-74), hlsjs (-0.533, p_adj 2.7e-93), festive (-0.631, p_adj 8e-97), robustmpc (-0.255, p_adj 1e-74)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.064, p_adj 9.7e-52), hlsjs (-3.649, p_adj 1.3e-86), festive (-3.578, p_adj 1.3e-86), robustmpc (-2.581, p_adj 7.7e-68)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.100, p_adj 6.3e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.818, p_adj 6.5e-05)


### irish4g / lo_ff1
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario ireland_4g:train_B: -0.279 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.020, p_adj 0.0055)
* B rebuffer_s worse vs robustmpc (-0.818, p_adj 4.4e-05), bola (-0.739, p_adj 5.4e-05)
* B stall_events worse vs robustmpc (-0.073, p_adj 0.024)
* B any_stall worse vs robustmpc (-0.046, p_adj 0.009), bola (-0.059, p_adj 0.00057)
* B longest_stall_s worse vs robustmpc (-0.023, p_adj 1.6e-19), bola (-0.774, p_adj 1.2e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.154, p_adj 3.2e-12), bba0 (-0.675, p_adj 2.3e-29)
* C (trade-off) switches worse vs dashjs_throughput (-3.249, p_adj 6.3e-68), hlsjs (-8.486, p_adj 7e-92), festive (-7.359, p_adj 2.1e-95), robustmpc (-3.102, p_adj 6.4e-50)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.224, p_adj 1.8e-70), hlsjs (-0.517, p_adj 1.6e-92), festive (-0.614, p_adj 7.9e-97), robustmpc (-0.239, p_adj 1e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.966, p_adj 1.5e-47), hlsjs (-3.551, p_adj 1.2e-84), festive (-3.480, p_adj 1.2e-84), robustmpc (-2.483, p_adj 5.4e-65)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.641, p_adj 0.0032)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.134, p_adj 1.8e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.930, p_adj 1.8e-06)


### irish4g / lo_ff1_s0
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario ireland_4g:train_B: 0.294 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.029, p_adj 0.00059), dashjs_dynamic (-0.018, p_adj 0.035)
* B rebuffer_s worse vs robustmpc (-0.434, p_adj 0.0004), bola (-0.354, p_adj 0.0004)
* B any_stall worse vs robustmpc (-0.046, p_adj 0.009), bola (-0.059, p_adj 0.00057)
* B longest_stall_s worse vs bola (-0.611, p_adj 9e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.180, p_adj 1.2e-14), bba0 (-0.701, p_adj 1.3e-30)
* C (trade-off) switches worse vs dashjs_throughput (-3.458, p_adj 8.7e-71), hlsjs (-8.695, p_adj 7e-92), festive (-7.568, p_adj 2.1e-95), robustmpc (-3.310, p_adj 8.5e-53)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.231, p_adj 1.1e-71), hlsjs (-0.525, p_adj 1.5e-92), festive (-0.622, p_adj 7.9e-97), robustmpc (-0.246, p_adj 1e-69)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.127, p_adj 4.7e-50), hlsjs (-3.712, p_adj 8e-85), festive (-3.641, p_adj 8e-85), robustmpc (-2.644, p_adj 1.4e-66)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.257, p_adj 0.012)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.134, p_adj 1.8e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.767, p_adj 5.9e-06)


### irish4g / lo_ff1_s3
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario ireland_4g:train_B: -0.289 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.019, p_adj 0.0067)
* B rebuffer_s worse vs robustmpc (-0.874, p_adj 5.5e-06), bola (-0.794, p_adj 5.5e-06)
* B stall_events worse vs robustmpc (-0.112, p_adj 0.00051), bola (-0.054, p_adj 0.012)
* B any_stall worse vs robustmpc (-0.046, p_adj 0.009), bola (-0.059, p_adj 0.00057)
* B longest_stall_s worse vs bola (-0.677, p_adj 3.6e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.135, p_adj 1e-09), bba0 (-0.657, p_adj 1.8e-28)
* C (trade-off) switches worse vs dashjs_throughput (-3.034, p_adj 1.7e-63), hlsjs (-8.271, p_adj 6.9e-92), festive (-7.144, p_adj 2.2e-95), robustmpc (-2.886, p_adj 1.7e-46)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.214, p_adj 8e-68), hlsjs (-0.507, p_adj 1.6e-92), festive (-0.605, p_adj 7.9e-97), robustmpc (-0.229, p_adj 1.8e-67)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.837, p_adj 1.5e-43), hlsjs (-3.422, p_adj 1.6e-84), festive (-3.351, p_adj 1.6e-84), robustmpc (-2.354, p_adj 5.2e-63)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.697, p_adj 0.0019)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.134, p_adj 1.8e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.832, p_adj 4.8e-06)


### irish4g / lo_ff1_calm2
* A1 scenario ireland_4g:train_B: -0.231 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.936, p_adj 1.2e-06), bola (-0.856, p_adj 2.3e-06)
* B stall_events worse vs robustmpc (-0.112, p_adj 0.0003), bola (-0.054, p_adj 0.019)
* B any_stall worse vs robustmpc (-0.066, p_adj 0.00021), bola (-0.080, p_adj 7.3e-06)
* B longest_stall_s worse vs robustmpc (-0.098, p_adj 1.1e-16), bola (-0.849, p_adj 3.7e-09)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.098, p_adj 5.5e-06), bba0 (-0.620, p_adj 4.4e-26)
* C (trade-off) switches worse vs dashjs_throughput (-2.844, p_adj 5.4e-59), hlsjs (-8.081, p_adj 3.8e-91), festive (-6.954, p_adj 1.1e-94), robustmpc (-2.697, p_adj 3.2e-41)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.206, p_adj 5.7e-63), hlsjs (-0.499, p_adj 2.5e-92), festive (-0.596, p_adj 1.2e-96), robustmpc (-0.220, p_adj 5.7e-63)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.671, p_adj 7e-40), hlsjs (-3.256, p_adj 9.3e-82), festive (-3.185, p_adj 1.2e-82), robustmpc (-2.188, p_adj 2.1e-56)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.759, p_adj 0.00035)
* C (trade-off) stall_events (vs competitors below the best QoE) worse vs festive (-0.005, p_adj 0.027)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.154, p_adj 6.9e-14)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-1.005, p_adj 3.9e-08)


### irish4g / lo_ff1_ev48
* A1 mean easy vs bba0: tie (+0.462, p 0.051)
* A1 per-session easy vs bba0: won 18/26, median +0.311, p 0.071
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario ireland_4g:train_B: 0.348 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.025, p_adj 0.0017), dashjs_dynamic (-0.014, p_adj 0.024)
* B rebuffer_s worse vs robustmpc (-0.640, p_adj 0.0029), bola (-0.560, p_adj 0.0029)
* B any_stall worse vs robustmpc (-0.034, p_adj 0.048), bola (-0.047, p_adj 0.007)
* B longest_stall_s worse vs bola (-0.691, p_adj 2e-05)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.210, p_adj 1.4e-17), bba0 (-0.731, p_adj 3.5e-33)
* C (trade-off) switches worse vs dashjs_throughput (-3.510, p_adj 9.8e-72), hlsjs (-8.747, p_adj 2.4e-92), festive (-7.620, p_adj 1.9e-95), robustmpc (-3.363, p_adj 2.5e-55)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.234, p_adj 3.7e-72), hlsjs (-0.527, p_adj 7.6e-93), festive (-0.624, p_adj 7.9e-97), robustmpc (-0.248, p_adj 2.7e-72)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.100, p_adj 2.5e-51), hlsjs (-3.685, p_adj 2.1e-85), festive (-3.614, p_adj 1.2e-85), robustmpc (-2.617, p_adj 1e-66)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.463, p_adj 0.015)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.122, p_adj 1.7e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.847, p_adj 1.6e-05)


### irish4g / lo_ff1_low3
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* A1 scenario ireland_4g:train_B: -0.280 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.019, p_adj 0.0067)
* B rebuffer_s worse vs robustmpc (-0.796, p_adj 0.00011), bola (-0.716, p_adj 0.00011)
* B any_stall worse vs robustmpc (-0.041, p_adj 0.021), bola (-0.054, p_adj 0.0022)
* B longest_stall_s worse vs robustmpc (-0.019, p_adj 5.9e-20), bola (-0.770, p_adj 1.8e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.160, p_adj 1.7e-13), bba0 (-0.681, p_adj 1.1e-29)
* C (trade-off) switches worse vs dashjs_throughput (-2.890, p_adj 2e-60), hlsjs (-8.127, p_adj 1.2e-91), festive (-7.000, p_adj 2.1e-94), robustmpc (-2.742, p_adj 1.1e-44)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.221, p_adj 5.4e-69), hlsjs (-0.515, p_adj 2.7e-92), festive (-0.612, p_adj 1.2e-96), robustmpc (-0.236, p_adj 1.2e-67)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.734, p_adj 1.4e-42), hlsjs (-3.319, p_adj 1.4e-83), festive (-3.247, p_adj 6.6e-83), robustmpc (-2.251, p_adj 6e-61)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.619, p_adj 0.0055)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.129, p_adj 1.2e-10)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.925, p_adj 2.3e-06)


### irish4g / ff1
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario ireland_4g:train_B: -0.279 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.020, p_adj 0.0058)
* B rebuffer_s worse vs robustmpc (-0.813, p_adj 6e-05), bola (-0.733, p_adj 6.9e-05)
* B stall_events worse vs robustmpc (-0.069, p_adj 0.033)
* B any_stall worse vs robustmpc (-0.044, p_adj 0.012), bola (-0.058, p_adj 0.00079)
* B longest_stall_s worse vs robustmpc (-0.023, p_adj 1.5e-19), bola (-0.774, p_adj 1.3e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.154, p_adj 2.5e-12), bba0 (-0.675, p_adj 2.2e-29)
* C (trade-off) switches worse vs dashjs_throughput (-3.259, p_adj 4.4e-68), hlsjs (-8.497, p_adj 7e-92), festive (-7.369, p_adj 2e-95), robustmpc (-3.112, p_adj 4.8e-50)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.224, p_adj 2e-70), hlsjs (-0.517, p_adj 1.6e-92), festive (-0.614, p_adj 7.9e-97), robustmpc (-0.239, p_adj 1.1e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.978, p_adj 8.2e-48), hlsjs (-3.563, p_adj 1.2e-84), festive (-3.492, p_adj 1.2e-84), robustmpc (-2.495, p_adj 3.7e-65)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.636, p_adj 0.0037)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.132, p_adj 1.9e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.929, p_adj 2e-06)


### irish4g / lo3_ff1
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* A1 scenario ireland_4g:train_B: -0.279 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.020, p_adj 0.0055)
* B rebuffer_s worse vs robustmpc (-0.818, p_adj 4.4e-05), bola (-0.739, p_adj 5.4e-05)
* B stall_events worse vs robustmpc (-0.073, p_adj 0.024)
* B any_stall worse vs robustmpc (-0.046, p_adj 0.009), bola (-0.059, p_adj 0.00057)
* B longest_stall_s worse vs robustmpc (-0.023, p_adj 1.6e-19), bola (-0.774, p_adj 1.2e-07)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.154, p_adj 3.2e-12), bba0 (-0.675, p_adj 2.3e-29)
* C (trade-off) switches worse vs dashjs_throughput (-3.249, p_adj 6.3e-68), hlsjs (-8.486, p_adj 7e-92), festive (-7.359, p_adj 2.1e-95), robustmpc (-3.102, p_adj 6.4e-50)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.224, p_adj 1.8e-70), hlsjs (-0.517, p_adj 1.6e-92), festive (-0.614, p_adj 7.9e-97), robustmpc (-0.239, p_adj 1e-68)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.966, p_adj 1.5e-47), hlsjs (-3.551, p_adj 1.2e-84), festive (-3.480, p_adj 1.2e-84), robustmpc (-2.483, p_adj 5.4e-65)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.641, p_adj 0.0032)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.134, p_adj 1.8e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.930, p_adj 1.8e-06)


## v3pool (n=289); good-QoE competitors for B: robustmpc

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| s1_ff15 | 7 | 0 | 0 | no |
| lo_ff15 | 7 | 0 | 0 | no |
| lo_ff1 | 7 | 0 | 0 | no |
| lo_ff1_s0 | 6 | 0 | 0 | no |
| lo_ff1_s3 | 7 | 0 | 0 | no |
| lo_ff1_calm2 | 7 | 0 | 0 | no |
| lo_ff1_ev48 | 7 | 0 | 0 | no |
| lo_ff1_low3 | 8 | 2 | 0 | no |
| ff1 | 7 | 0 | 0 | no |
| lo3_ff1 | 7 | 0 | 0 | no |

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


### v3pool / lo_ff15
* A1 mean easy vs hlsjs: tie (+1.366, p 0.05)
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.815 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.148, p_adj 1.3e-10), bba0 (-0.484, p_adj 4e-22)
* C (trade-off) switches worse vs dashjs_throughput (-3.651, p_adj 3.8e-37), dashjs_dynamic (-1.069, p_adj 0.0006), hlsjs (-6.997, p_adj 8.4e-44), festive (-5.723, p_adj 1.2e-45), robustmpc (-3.014, p_adj 1e-25)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.144, p_adj 7.8e-39), hlsjs (-0.261, p_adj 1.1e-44), festive (-0.331, p_adj 3e-47), robustmpc (-0.148, p_adj 4.7e-30)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.218, p_adj 1e-28), hlsjs (-3.391, p_adj 4.8e-41), festive (-3.266, p_adj 4.8e-41), robustmpc (-2.377, p_adj 1.5e-30)


### v3pool / lo_ff1
* A1 mean easy vs hlsjs: tie (+1.388, p 0.051)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* A1 scenario belgium_4g:train: 7.421 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.093, p_adj 7.1e-08), bba0 (-0.429, p_adj 4e-19)
* C (trade-off) switches worse vs dashjs_throughput (-3.349, p_adj 1.9e-33), dashjs_dynamic (-0.768, p_adj 0.0091), hlsjs (-6.696, p_adj 2.4e-42), festive (-5.422, p_adj 7.5e-45), robustmpc (-2.713, p_adj 5.9e-22)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.115, p_adj 1.2e-34), hlsjs (-0.231, p_adj 9.4e-43), festive (-0.302, p_adj 3e-47), robustmpc (-0.118, p_adj 9.2e-24)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.118, p_adj 1.5e-26), hlsjs (-3.291, p_adj 2e-39), festive (-3.166, p_adj 2e-39), robustmpc (-2.277, p_adj 1.4e-28)


### v3pool / lo_ff1_s0
* A1 mean easy vs hlsjs: tie (+1.388, p 0.051)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:train: 7.411 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.104, p_adj 1.8e-09), bba0 (-0.440, p_adj 2.4e-19)
* C (trade-off) switches worse vs dashjs_throughput (-3.419, p_adj 2.2e-33), dashjs_dynamic (-0.837, p_adj 0.0059), hlsjs (-6.765, p_adj 2.9e-42), festive (-5.491, p_adj 1.5e-44), robustmpc (-2.782, p_adj 4.2e-22)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.116, p_adj 1.3e-34), hlsjs (-0.233, p_adj 9.2e-43), festive (-0.303, p_adj 3e-47), robustmpc (-0.119, p_adj 9.5e-24)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.180, p_adj 7.2e-27), hlsjs (-3.353, p_adj 2.8e-39), festive (-3.228, p_adj 2.8e-39), robustmpc (-2.339, p_adj 1e-28)


### v3pool / lo_ff1_s3
* A1 mean easy vs hlsjs: tie (+1.388, p 0.051)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.239 vs best competitor 11.309
* A1 scenario belgium_4g:train: 7.421 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.089, p_adj 7e-08), bba0 (-0.425, p_adj 9.1e-19)
* C (trade-off) switches worse vs dashjs_throughput (-3.270, p_adj 7.7e-33), dashjs_dynamic (-0.689, p_adj 0.016), hlsjs (-6.616, p_adj 2.4e-42), festive (-5.343, p_adj 7.8e-45), robustmpc (-2.633, p_adj 3.9e-21)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.112, p_adj 1e-33), hlsjs (-0.229, p_adj 9.4e-43), festive (-0.299, p_adj 3e-47), robustmpc (-0.116, p_adj 6.3e-23)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.062, p_adj 8.6e-26), hlsjs (-3.235, p_adj 2.9e-39), festive (-3.111, p_adj 2.9e-39), robustmpc (-2.221, p_adj 5.2e-28)


### v3pool / lo_ff1_calm2
* A1 mean easy vs hlsjs: tie (+1.388, p 0.051)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 53/107, median -0.008
* A1 scenario norway_3g:car: 0.538 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* A1 scenario belgium_4g:train: 7.472 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.076, p_adj 1e-06), bba0 (-0.412, p_adj 1.2e-18)
* C (trade-off) switches worse vs dashjs_throughput (-3.173, p_adj 6.9e-32), dashjs_dynamic (-0.592, p_adj 0.025), hlsjs (-6.519, p_adj 4e-42), festive (-5.246, p_adj 8.9e-45), robustmpc (-2.536, p_adj 2e-20)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.107, p_adj 1.1e-32), hlsjs (-0.224, p_adj 9.8e-43), festive (-0.294, p_adj 4.4e-47), robustmpc (-0.110, p_adj 1.5e-21)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.965, p_adj 2.4e-24), hlsjs (-3.138, p_adj 5e-39), festive (-3.014, p_adj 6.1e-39), robustmpc (-2.125, p_adj 4.1e-27)


### v3pool / lo_ff1_ev48
* A1 mean easy vs hlsjs: tie (+1.351, p 0.054)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.123
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 7.166 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.162, p_adj 1.2e-13), bba0 (-0.498, p_adj 8.4e-22)
* C (trade-off) switches worse vs dashjs_throughput (-4.152, p_adj 1.4e-37), bola (-0.657, p_adj 0.036), dashjs_dynamic (-1.571, p_adj 9.9e-06), hlsjs (-7.498, p_adj 2.3e-43), festive (-6.225, p_adj 2.8e-46), robustmpc (-3.516, p_adj 3.9e-30)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.142, p_adj 3.3e-35), hlsjs (-0.259, p_adj 5.1e-44), festive (-0.329, p_adj 1.2e-47), robustmpc (-0.146, p_adj 9.2e-30)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.696, p_adj 1.1e-30), dashjs_dynamic (-0.581, p_adj 0.021), hlsjs (-3.869, p_adj 7.3e-41), festive (-3.744, p_adj 7.3e-41), robustmpc (-2.855, p_adj 1.7e-33)


### v3pool / lo_ff1_low3
* A1 mean easy vs hlsjs: tie (+1.388, p 0.051)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* A1 scenario norway_3g:tram per-session vs bola: won 31/107, median -0.078
* A1 scenario norway_3g:tram per-session vs festive: won 43/107, median -0.033
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* A1 scenario belgium_4g:train: 7.421 vs best competitor 7.680
* A2 log_qoe worse vs dashjs_throughput (-0.038, p_adj 0.0049), bola (-0.040, p_adj 0.048)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.145, p_adj 7.1e-16), bba0 (-0.481, p_adj 4e-20)
* C (trade-off) switches worse vs dashjs_throughput (-0.495, p_adj 0.012), hlsjs (-3.841, p_adj 1.4e-33), festive (-2.567, p_adj 2.5e-21)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.096, p_adj 5e-18), hlsjs (-0.213, p_adj 2.2e-40), festive (-0.283, p_adj 1.4e-40), robustmpc (-0.100, p_adj 1.7e-08)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.512, p_adj 4.3e-05), hlsjs (-1.685, p_adj 7.7e-30), festive (-1.561, p_adj 2.1e-26), robustmpc (-0.671, p_adj 2.2e-06)


### v3pool / ff1
* A1 mean easy vs hlsjs: tie (+1.388, p 0.051)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* A1 scenario belgium_4g:train: 7.421 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.093, p_adj 6e-08), bba0 (-0.429, p_adj 4e-19)
* C (trade-off) switches worse vs dashjs_throughput (-3.370, p_adj 1.4e-33), dashjs_dynamic (-0.789, p_adj 0.008), hlsjs (-6.716, p_adj 2.3e-42), festive (-5.443, p_adj 7.5e-45), robustmpc (-2.734, p_adj 4e-22)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.115, p_adj 1.1e-34), hlsjs (-0.232, p_adj 9.4e-43), festive (-0.302, p_adj 2.9e-47), robustmpc (-0.118, p_adj 8.4e-24)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.142, p_adj 1.2e-26), hlsjs (-3.315, p_adj 1.9e-39), festive (-3.190, p_adj 1.9e-39), robustmpc (-2.301, p_adj 6.9e-29)


### v3pool / lo3_ff1
* A1 mean easy vs hlsjs: tie (+1.388, p 0.051)
* A1 scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* A1 scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* A1 scenario belgium_4g:train: 7.421 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.093, p_adj 7.1e-08), bba0 (-0.429, p_adj 4e-19)
* C (trade-off) switches worse vs dashjs_throughput (-3.349, p_adj 1.9e-33), dashjs_dynamic (-0.768, p_adj 0.0091), hlsjs (-6.696, p_adj 2.4e-42), festive (-5.422, p_adj 7.5e-45), robustmpc (-2.713, p_adj 5.9e-22)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.115, p_adj 1.2e-34), hlsjs (-0.231, p_adj 9.4e-43), festive (-0.302, p_adj 3e-47), robustmpc (-0.118, p_adj 9.2e-24)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.118, p_adj 1.5e-26), hlsjs (-3.291, p_adj 2e-39), festive (-3.166, p_adj 2e-39), robustmpc (-2.277, p_adj 1.4e-28)


## Overall: PASS on all three parts

* s1_ff15: no (none)
* lo_ff15: no (none)
* lo_ff1: no (none)
* lo_ff1_s0: no (none)
* lo_ff1_s3: no (none)
* lo_ff1_calm2: no (none)
* lo_ff1_ev48: no (none)
* lo_ff1_low3: no (none)
* ff1: no (none)
* lo3_ff1: no (none)
