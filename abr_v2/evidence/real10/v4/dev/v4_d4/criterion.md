# No-weakness criterion (CRITERION.md) on evidence/real10/v4/dev/v4_d4/rows.json


## all (n=879); good-QoE competitors for B: robustmpc

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| cz1_tr1 | 10 | 0 | 0 | no |
| cz1_tr1_ev48 | 11 | 0 | 0 | no |
| cz2_tr1_ev48 | 10 | 0 | 0 | no |
| cz05_tr1_ev48 | 14 | 1 | 0 | no |
| cx1_tr1 | 10 | 0 | 0 | no |
| cx1_tr1_ev48 | 11 | 0 | 0 | no |
| cx2_tr1_ev48 | 10 | 0 | 0 | no |
| cx1_tr15_ev48 | 27 | 6 | 0 | no |
| cz1_tr1_ev16 | 10 | 0 | 0 | no |
| tr1_ev96 | 10 | 1 | 0 | no |
| cx1_tr1_ev48_rb8 | 11 | 0 | 0 | no |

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


### all / cz1_tr1_ev48
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.377
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.024
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.574 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: 0.315 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.238, p_adj 6.8e-33), bba0 (-0.698, p_adj 1.8e-59)
* C (trade-off) switches worse vs dashjs_throughput (-3.878, p_adj 8.3e-113), dashjs_dynamic (-0.455, p_adj 0.0041), hlsjs (-8.494, p_adj 1.4e-137), festive (-7.319, p_adj 4.5e-141), robustmpc (-3.570, p_adj 1e-90)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.220, p_adj 1.4e-107), hlsjs (-0.455, p_adj 5.9e-138), festive (-0.543, p_adj 2.5e-143), robustmpc (-0.231, p_adj 4.9e-109)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.348, p_adj 4.8e-84), hlsjs (-3.797, p_adj 2.3e-128), festive (-3.709, p_adj 2.3e-128), robustmpc (-2.747, p_adj 6.5e-102)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.034, p_adj 0.019)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.435, p_adj 0.046)


### all / cz2_tr1_ev48
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.068
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.128
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.049
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.073
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.969 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: 0.367 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.168, p_adj 9.4e-21), bba0 (-0.629, p_adj 4.2e-50)
* C (trade-off) switches worse vs dashjs_throughput (-3.515, p_adj 1.7e-102), hlsjs (-8.131, p_adj 2.3e-135), festive (-6.956, p_adj 1.1e-140), robustmpc (-3.207, p_adj 1.5e-79)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.193, p_adj 1.4e-96), hlsjs (-0.428, p_adj 4.5e-136), festive (-0.517, p_adj 2.5e-143), robustmpc (-0.204, p_adj 2.7e-99)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.110, p_adj 7e-74), hlsjs (-3.560, p_adj 8.2e-125), festive (-3.471, p_adj 1.2e-125), robustmpc (-2.510, p_adj 7.9e-94)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.057, p_adj 0.00019)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.335, p_adj 0.018), festive (-0.504, p_adj 0.0095)


### all / cz05_tr1_ev48
* A1 mean easy vs bba0: tie (+0.191, p 0.21)
* A1 per-session easy vs bba0: won 24/37, median +0.224, p 0.26
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 16/41, median -0.717
* A1 scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.239
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 12/37, median -0.803
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.449
* A1 scenario ireland_4g:static_A per-session vs bola: won 20/50, median -0.034
* A1 scenario norway_3g:car: 0.483 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.540 vs best competitor 7.680
* A1 scenario ireland_4g:pedestrian_B: 9.102 vs best competitor 9.200
* A1 scenario ireland_4g:train_B: 0.286 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.016, p_adj 0.015)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.322, p_adj 1.4e-50), bba0 (-0.782, p_adj 3.1e-71)
* C (trade-off) switches worse vs dashjs_throughput (-4.399, p_adj 1.2e-123), dashjs_dynamic (-0.976, p_adj 8.1e-08), hlsjs (-9.015, p_adj 2.3e-139), festive (-7.840, p_adj 6.9e-142), robustmpc (-4.091, p_adj 5.8e-106)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.262, p_adj 3.8e-120), hlsjs (-0.497, p_adj 4.2e-139), festive (-0.586, p_adj 1.7e-143), robustmpc (-0.273, p_adj 2e-119)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.747, p_adj 1.4e-97), hlsjs (-4.197, p_adj 7.6e-132), festive (-4.108, p_adj 7.6e-132), robustmpc (-3.147, p_adj 3.5e-113)


### all / cx1_tr1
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
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.195, p_adj 7.7e-24), bba0 (-0.655, p_adj 6.5e-55)
* C (trade-off) switches worse vs dashjs_throughput (-3.427, p_adj 6.4e-105), hlsjs (-8.042, p_adj 1.9e-137), festive (-6.867, p_adj 2.5e-140), robustmpc (-3.118, p_adj 1.6e-79)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.210, p_adj 3.2e-103), hlsjs (-0.445, p_adj 1.8e-137), festive (-0.533, p_adj 5.7e-143), robustmpc (-0.221, p_adj 4e-104)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.043, p_adj 1.1e-74), hlsjs (-3.493, p_adj 4e-127), festive (-3.404, p_adj 4e-127), robustmpc (-2.443, p_adj 2.4e-95)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.042, p_adj 0.004)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.271, p_adj 0.011), festive (-0.440, p_adj 0.027)


### all / cx1_tr1_ev48
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.377
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.024
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.574 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: 0.315 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.238, p_adj 6.8e-33), bba0 (-0.698, p_adj 1.8e-59)
* C (trade-off) switches worse vs dashjs_throughput (-3.878, p_adj 8.3e-113), dashjs_dynamic (-0.455, p_adj 0.0041), hlsjs (-8.494, p_adj 1.4e-137), festive (-7.319, p_adj 4.5e-141), robustmpc (-3.570, p_adj 1e-90)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.220, p_adj 1.4e-107), hlsjs (-0.455, p_adj 5.9e-138), festive (-0.543, p_adj 2.5e-143), robustmpc (-0.231, p_adj 4.9e-109)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.348, p_adj 4.8e-84), hlsjs (-3.797, p_adj 2.3e-128), festive (-3.709, p_adj 2.3e-128), robustmpc (-2.747, p_adj 6.5e-102)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.034, p_adj 0.019)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.435, p_adj 0.046)


### all / cx2_tr1_ev48
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.068
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.128
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.049
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.073
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.969 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: 0.367 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.168, p_adj 9.4e-21), bba0 (-0.629, p_adj 4.2e-50)
* C (trade-off) switches worse vs dashjs_throughput (-3.515, p_adj 1.7e-102), hlsjs (-8.131, p_adj 2.3e-135), festive (-6.956, p_adj 1.1e-140), robustmpc (-3.207, p_adj 1.5e-79)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.193, p_adj 1.4e-96), hlsjs (-0.428, p_adj 4.5e-136), festive (-0.517, p_adj 2.5e-143), robustmpc (-0.204, p_adj 2.7e-99)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.110, p_adj 7e-74), hlsjs (-3.560, p_adj 8.2e-125), festive (-3.471, p_adj 1.2e-125), robustmpc (-2.510, p_adj 7.9e-94)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.057, p_adj 0.00019)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.335, p_adj 0.018), festive (-0.504, p_adj 0.0095)


### all / cx1_tr15_ev48
* A1 mean easy vs bba0: tie (+0.048, p 0.8)
* A1 per-session easy vs bba0: won 23/37, median +0.143, p 0.76
* A1 per-session hard vs bola: won 144/335, median -0.069, p 0.19
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.170
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.123
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.214
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.125
* A1 scenario norway_3g:train per-session vs bola: won 6/19, median -0.122
* A1 scenario norway_3g:train per-session vs festive: won 8/19, median -0.053
* A1 scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.537
* A1 scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.045
* A1 scenario norway_3g:ferry per-session vs festive: won 9/21, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.096
* A1 scenario norway_3g:tram per-session vs bola: won 34/107, median -0.049
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.876
* A1 scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.337
* A1 scenario ireland_4g:static_A per-session vs bola: won 8/50, median -0.245
* A1 scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.207
* A1 scenario belgium_4g:bus: 13.925 vs best competitor 13.966
* A1 scenario norway_3g:car: 0.303 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.212 vs best competitor 11.309
* A1 scenario belgium_4g:foot: 12.411 vs best competitor 12.498
* A1 scenario belgium_4g:train: 6.506 vs best competitor 7.680
* A1 scenario ireland_4g:pedestrian_B: 8.672 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.536 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.631 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.329 vs best competitor 0.596
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.182, p_adj 2.9e-12)
* A2 log_qoe worse vs dashjs_throughput (-0.025, p_adj 2.4e-13), bola (-0.045, p_adj 3.1e-05)
* A2 p1203_o46 worse vs dashjs_throughput (-0.094, p_adj 4.5e-35), bola (-0.019, p_adj 0.036), dashjs_dynamic (-0.080, p_adj 2.8e-31)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.692, p_adj 6.3e-119), dashjs_dynamic (-0.325, p_adj 6.6e-53), bba0 (-1.152, p_adj 2.4e-91)
* C (trade-off) switches worse vs dashjs_throughput (-1.783, p_adj 4.9e-42), hlsjs (-6.398, p_adj 4.5e-133), festive (-5.223, p_adj 3.2e-129), robustmpc (-1.474, p_adj 6.3e-25)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.089, p_adj 2.6e-21), hlsjs (-0.325, p_adj 4.5e-135), festive (-0.413, p_adj 1.2e-138), robustmpc (-0.101, p_adj 3.7e-31)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.134, p_adj 7.2e-30), hlsjs (-2.584, p_adj 1.4e-114), festive (-2.495, p_adj 4.4e-115), robustmpc (-1.534, p_adj 1.2e-55)


### all / cz1_tr1_ev16
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.123
* A1 scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.096
* A1 scenario norway_3g:tram per-session vs bola: won 40/107, median -0.020
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.055 vs best competitor 11.309
* A1 scenario belgium_4g:train: 6.638 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: -0.298 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.210, p_adj 4.4e-28), bba0 (-0.670, p_adj 3e-56)
* C (trade-off) switches worse vs dashjs_throughput (-3.612, p_adj 1.3e-107), hlsjs (-8.228, p_adj 3.7e-137), festive (-7.052, p_adj 1.6e-140), robustmpc (-3.304, p_adj 3.8e-83)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.211, p_adj 7.7e-105), hlsjs (-0.446, p_adj 1.8e-137), festive (-0.535, p_adj 3.9e-143), robustmpc (-0.222, p_adj 2.5e-105)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.150, p_adj 1.6e-78), hlsjs (-3.600, p_adj 1.6e-127), festive (-3.511, p_adj 1.6e-127), robustmpc (-2.549, p_adj 2.3e-97)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.039, p_adj 0.0078)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.317, p_adj 0.015), festive (-0.486, p_adj 0.016)


### all / tr1_ev96
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.213
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.128
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.027
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.049
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.088
* A1 scenario norway_3g:tram per-session vs bola: won 37/107, median -0.049
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.029
* A1 scenario norway_3g:car: 0.445 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.993 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: 0.356 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.019, p_adj 0.0043)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.156, p_adj 4.7e-19), bba0 (-0.616, p_adj 1e-46)
* C (trade-off) switches worse vs dashjs_throughput (-3.562, p_adj 7.9e-99), hlsjs (-8.177, p_adj 8.7e-135), festive (-7.002, p_adj 4.3e-141), robustmpc (-3.254, p_adj 2.3e-76)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.187, p_adj 5.8e-92), hlsjs (-0.422, p_adj 5.2e-135), festive (-0.511, p_adj 1.7e-143), robustmpc (-0.198, p_adj 1.8e-93)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.200, p_adj 2.9e-73), hlsjs (-3.650, p_adj 3.3e-124), festive (-3.561, p_adj 1.4e-124), robustmpc (-2.600, p_adj 5.4e-94)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.078, p_adj 5.8e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs bola (-0.414, p_adj 0.00053), festive (-0.583, p_adj 0.00044)


### all / cx1_tr1_ev48_rb8
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.377
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.027
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.048
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.014
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.622 vs best competitor 7.680
* A1 scenario ireland_4g:train_B: 0.310 vs best competitor 0.596
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.248, p_adj 6.1e-35), bba0 (-0.708, p_adj 2.2e-60)
* C (trade-off) switches worse vs dashjs_throughput (-3.875, p_adj 3.1e-112), dashjs_dynamic (-0.452, p_adj 0.0045), hlsjs (-8.490, p_adj 1.4e-137), festive (-7.315, p_adj 3.3e-141), robustmpc (-3.567, p_adj 1.1e-90)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.223, p_adj 6.6e-108), hlsjs (-0.458, p_adj 5.9e-138), festive (-0.546, p_adj 2.5e-143), robustmpc (-0.234, p_adj 4.5e-110)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.396, p_adj 3.3e-85), hlsjs (-3.845, p_adj 1.6e-128), festive (-3.757, p_adj 1.6e-128), robustmpc (-2.795, p_adj 5.5e-103)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.033, p_adj 0.024)


## irish4g (n=590); good-QoE competitors for B: robustmpc, bola

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| cz1_tr1 | 4 | 0 | 4 | no |
| cz1_tr1_ev48 | 5 | 1 | 1 | no |
| cz2_tr1_ev48 | 3 | 1 | 6 | no |
| cz05_tr1_ev48 | 6 | 2 | 0 | no |
| cx1_tr1 | 4 | 0 | 4 | no |
| cx1_tr1_ev48 | 5 | 1 | 1 | no |
| cx2_tr1_ev48 | 3 | 1 | 6 | no |
| cx1_tr15_ev48 | 11 | 6 | 0 | no |
| cz1_tr1_ev16 | 4 | 1 | 3 | no |
| tr1_ev96 | 2 | 2 | 6 | no |
| cx1_tr1_ev48_rb8 | 5 | 1 | 1 | no |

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


### irish4g / cz1_tr1_ev48
* A1 mean easy vs bba0: tie (+0.339, p 0.11)
* A1 per-session easy vs bba0: won 16/26, median +0.265, p 0.17
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.024
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario ireland_4g:train_B: 0.315 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.017, p_adj 0.011)
* B longest_stall_s worse vs bola (-0.503, p_adj 0.0029)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.251, p_adj 6.9e-22), bba0 (-0.773, p_adj 1.1e-38)
* C (trade-off) switches worse vs dashjs_throughput (-3.641, p_adj 1.2e-74), hlsjs (-8.878, p_adj 6.1e-94), festive (-7.751, p_adj 1.6e-95), robustmpc (-3.493, p_adj 9.6e-60)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.246, p_adj 1.8e-74), hlsjs (-0.539, p_adj 2.9e-94), festive (-0.637, p_adj 8e-97), robustmpc (-0.261, p_adj 1.4e-77)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.134, p_adj 3.1e-53), hlsjs (-3.719, p_adj 1.1e-87), festive (-3.647, p_adj 8.6e-88), robustmpc (-2.651, p_adj 2e-68)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.093, p_adj 2.3e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.659, p_adj 0.001)


### irish4g / cz2_tr1_ev48
* A1 per-session easy vs bba0: won 18/26, median +0.350, p 0.058
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.073
* A1 scenario ireland_4g:train_B: 0.367 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.015, p_adj 0.021)
* B rebuffer_s worse vs robustmpc (-0.639, p_adj 0.0043), bola (-0.559, p_adj 0.0038)
* B stall_events worse vs robustmpc (-0.078, p_adj 0.011)
* B any_stall worse vs robustmpc (-0.036, p_adj 0.035), bola (-0.049, p_adj 0.0042)
* B longest_stall_s worse vs bola (-0.591, p_adj 0.00026)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.172, p_adj 3.8e-12), bba0 (-0.694, p_adj 2.5e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.231, p_adj 2.6e-66), hlsjs (-8.468, p_adj 1.2e-92), festive (-7.341, p_adj 3.2e-95), robustmpc (-3.083, p_adj 7.7e-51)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.216, p_adj 1.1e-66), hlsjs (-0.510, p_adj 2e-93), festive (-0.607, p_adj 7.9e-97), robustmpc (-0.231, p_adj 3.4e-70)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.856, p_adj 1.7e-45), hlsjs (-3.441, p_adj 3.9e-84), festive (-3.369, p_adj 4.8e-85), robustmpc (-2.373, p_adj 4.7e-61)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.461, p_adj 0.015)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.124, p_adj 7.7e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.747, p_adj 3.3e-05)


### irish4g / cz05_tr1_ev48
* A1 mean easy vs bba0: tie (+0.107, p 0.59)
* A1 per-session easy vs bba0: won 15/26, median +0.204, p 0.73
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.449
* A1 scenario ireland_4g:static_A per-session vs bola: won 20/50, median -0.034
* A1 scenario ireland_4g:pedestrian_B: 9.102 vs best competitor 9.200
* A1 scenario ireland_4g:train_B: 0.286 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.023, p_adj 0.0024), dashjs_dynamic (-0.012, p_adj 0.036)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.338, p_adj 1.2e-34), bba0 (-0.859, p_adj 7.1e-46)
* C (trade-off) switches worse vs dashjs_throughput (-4.202, p_adj 8e-83), dashjs_dynamic (-0.366, p_adj 0.037), hlsjs (-9.439, p_adj 8.8e-95), festive (-8.312, p_adj 4.3e-96), robustmpc (-4.054, p_adj 1.7e-71)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.288, p_adj 9.1e-83), hlsjs (-0.582, p_adj 9.4e-95), festive (-0.679, p_adj 5.5e-97), robustmpc (-0.303, p_adj 2.2e-84)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.568, p_adj 1.9e-63), hlsjs (-4.153, p_adj 8.8e-90), festive (-4.081, p_adj 8.8e-90), robustmpc (-3.085, p_adj 7.3e-78)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.061, p_adj 0.00042)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.440, p_adj 0.031)


### irish4g / cx1_tr1
* A1 mean easy vs bba0: tie (+0.385, p 0.065)
* A1 per-session easy vs bba0: won 19/26, median +0.330, p 0.073
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario ireland_4g:train_B: -0.221 vs best competitor 0.596
* B rebuffer_s worse vs robustmpc (-0.724, p_adj 0.0031), bola (-0.644, p_adj 0.0027)
* B stall_events worse vs robustmpc (-0.081, p_adj 0.015)
* B longest_stall_s worse vs bola (-0.532, p_adj 0.00025)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.211, p_adj 8.6e-17), bba0 (-0.732, p_adj 4.8e-36)
* C (trade-off) switches worse vs dashjs_throughput (-3.314, p_adj 2.2e-69), hlsjs (-8.551, p_adj 9.6e-94), festive (-7.424, p_adj 1.9e-95), robustmpc (-3.166, p_adj 2.3e-54)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.237, p_adj 5.3e-72), hlsjs (-0.530, p_adj 5.5e-94), festive (-0.628, p_adj 8e-97), robustmpc (-0.252, p_adj 2.2e-75)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.949, p_adj 1.4e-47), hlsjs (-3.534, p_adj 8.1e-87), festive (-3.463, p_adj 8.1e-87), robustmpc (-2.466, p_adj 8.6e-66)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.098, p_adj 9.3e-08)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.688, p_adj 0.00044)


### irish4g / cx1_tr1_ev48
* A1 mean easy vs bba0: tie (+0.339, p 0.11)
* A1 per-session easy vs bba0: won 16/26, median +0.265, p 0.17
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.024
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario ireland_4g:train_B: 0.315 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.017, p_adj 0.011)
* B longest_stall_s worse vs bola (-0.503, p_adj 0.0029)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.251, p_adj 6.9e-22), bba0 (-0.773, p_adj 1.1e-38)
* C (trade-off) switches worse vs dashjs_throughput (-3.641, p_adj 1.2e-74), hlsjs (-8.878, p_adj 6.1e-94), festive (-7.751, p_adj 1.6e-95), robustmpc (-3.493, p_adj 9.6e-60)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.246, p_adj 1.8e-74), hlsjs (-0.539, p_adj 2.9e-94), festive (-0.637, p_adj 8e-97), robustmpc (-0.261, p_adj 1.4e-77)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.134, p_adj 3.1e-53), hlsjs (-3.719, p_adj 1.1e-87), festive (-3.647, p_adj 8.6e-88), robustmpc (-2.651, p_adj 2e-68)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.093, p_adj 2.3e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.659, p_adj 0.001)


### irish4g / cx2_tr1_ev48
* A1 per-session easy vs bba0: won 18/26, median +0.350, p 0.058
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.073
* A1 scenario ireland_4g:train_B: 0.367 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.015, p_adj 0.021)
* B rebuffer_s worse vs robustmpc (-0.639, p_adj 0.0043), bola (-0.559, p_adj 0.0038)
* B stall_events worse vs robustmpc (-0.078, p_adj 0.011)
* B any_stall worse vs robustmpc (-0.036, p_adj 0.035), bola (-0.049, p_adj 0.0042)
* B longest_stall_s worse vs bola (-0.591, p_adj 0.00026)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.172, p_adj 3.8e-12), bba0 (-0.694, p_adj 2.5e-32)
* C (trade-off) switches worse vs dashjs_throughput (-3.231, p_adj 2.6e-66), hlsjs (-8.468, p_adj 1.2e-92), festive (-7.341, p_adj 3.2e-95), robustmpc (-3.083, p_adj 7.7e-51)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.216, p_adj 1.1e-66), hlsjs (-0.510, p_adj 2e-93), festive (-0.607, p_adj 7.9e-97), robustmpc (-0.231, p_adj 3.4e-70)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.856, p_adj 1.7e-45), hlsjs (-3.441, p_adj 3.9e-84), festive (-3.369, p_adj 4.8e-85), robustmpc (-2.373, p_adj 4.7e-61)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.461, p_adj 0.015)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.124, p_adj 7.7e-11)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.747, p_adj 3.3e-05)


### irish4g / cx1_tr15_ev48
* A1 mean easy vs bba0: tie (-0.147, p 0.52)
* A1 per-session easy vs bba0: won 14/26, median +0.163, p 0.51
* A1 per-session hard vs bola: won 103/241, median -0.076, p 0.51
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.876
* A1 scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.337
* A1 scenario ireland_4g:static_A per-session vs bola: won 8/50, median -0.245
* A1 scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.207
* A1 scenario ireland_4g:pedestrian_B: 8.672 vs best competitor 9.200
* A1 scenario ireland_4g:bus_A: 2.536 vs best competitor 2.701
* A1 scenario ireland_4g:static_A: 1.631 vs best competitor 1.853
* A1 scenario ireland_4g:train_B: 0.329 vs best competitor 0.596
* A2 qoe_mu4.3 worse vs dashjs_throughput (-0.229, p_adj 8.9e-16)
* A2 log_qoe worse vs dashjs_throughput (-0.009, p_adj 2.3e-08), bola (-0.039, p_adj 0.02)
* A2 p1203_o46 worse vs dashjs_throughput (-0.127, p_adj 4.4e-37), bola (-0.051, p_adj 7.3e-08), dashjs_dynamic (-0.115, p_adj 5.4e-36)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.835, p_adj 9.6e-89), dashjs_dynamic (-0.416, p_adj 3e-42), bba0 (-1.356, p_adj 3.6e-65)
* C (trade-off) switches worse vs dashjs_throughput (-1.093, p_adj 6.7e-17), hlsjs (-6.331, p_adj 8.9e-92), festive (-5.203, p_adj 1.5e-87), robustmpc (-0.946, p_adj 6.5e-09)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.083, p_adj 2.7e-09), hlsjs (-0.376, p_adj 1.3e-92), festive (-0.474, p_adj 1.5e-94), robustmpc (-0.098, p_adj 1.1e-18)
* C (trade-off) oscillations worse vs dashjs_throughput (-0.619, p_adj 4e-10), hlsjs (-2.203, p_adj 2.8e-76), festive (-2.132, p_adj 4.5e-77), robustmpc (-1.136, p_adj 2.7e-28)


### irish4g / cz1_tr1_ev16
* A1 mean easy vs bba0: tie (+0.385, p 0.065)
* A1 per-session easy vs bba0: won 19/26, median +0.330, p 0.073
* A1 scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* A1 scenario ireland_4g:train_B: -0.298 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.014, p_adj 0.03)
* B rebuffer_s worse vs robustmpc (-0.689, p_adj 0.006), bola (-0.609, p_adj 0.0046)
* B longest_stall_s worse vs bola (-0.558, p_adj 0.00014)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.225, p_adj 3.8e-19), bba0 (-0.747, p_adj 7.4e-37)
* C (trade-off) switches worse vs dashjs_throughput (-3.400, p_adj 1.2e-70), hlsjs (-8.637, p_adj 9.5e-94), festive (-7.510, p_adj 1.8e-95), robustmpc (-3.253, p_adj 1.3e-55)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.237, p_adj 1.3e-72), hlsjs (-0.531, p_adj 5.4e-94), festive (-0.628, p_adj 8e-97), robustmpc (-0.252, p_adj 7e-76)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.978, p_adj 6.6e-50), hlsjs (-3.563, p_adj 2.5e-87), festive (-3.492, p_adj 2.5e-87), robustmpc (-2.495, p_adj 3.3e-66)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.097, p_adj 1e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.713, p_adj 0.00038)


### irish4g / tr1_ev96
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.029
* A1 scenario ireland_4g:train_B: 0.356 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.033, p_adj 6.8e-05), dashjs_dynamic (-0.022, p_adj 0.0018)
* B rebuffer_s worse vs robustmpc (-0.693, p_adj 0.00019), bola (-0.613, p_adj 0.00019)
* B stall_events worse vs robustmpc (-0.093, p_adj 0.0017)
* B any_stall worse vs robustmpc (-0.064, p_adj 0.00022), bola (-0.078, p_adj 6.7e-06)
* B longest_stall_s worse vs bola (-0.661, p_adj 2.7e-06)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.154, p_adj 4.6e-10), bba0 (-0.675, p_adj 1.3e-29)
* C (trade-off) switches worse vs dashjs_throughput (-3.231, p_adj 1.3e-62), hlsjs (-8.468, p_adj 1.3e-91), festive (-7.341, p_adj 1.3e-95), robustmpc (-3.083, p_adj 5.4e-48)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.209, p_adj 6.2e-62), hlsjs (-0.502, p_adj 1.5e-92), festive (-0.599, p_adj 5.4e-97), robustmpc (-0.223, p_adj 1.4e-66)
* C (trade-off) oscillations worse vs dashjs_throughput (-1.914, p_adj 1.5e-44), hlsjs (-3.498, p_adj 2.3e-84), festive (-3.427, p_adj 1.2e-84), robustmpc (-2.431, p_adj 4.6e-61)
* C (trade-off) rebuffer_s (vs competitors below the best QoE) worse vs festive (-0.516, p_adj 0.0024)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.153, p_adj 1.9e-14)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.816, p_adj 1.4e-06)


### irish4g / cx1_tr1_ev48_rb8
* A1 mean easy vs bba0: tie (+0.312, p 0.14)
* A1 per-session easy vs bba0: won 15/26, median +0.224, p 0.21
* A1 scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.048
* A1 scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.014
* A1 scenario ireland_4g:train_B: 0.310 vs best competitor 0.596
* A2 p1203_o46 worse vs dashjs_throughput (-0.019, p_adj 0.0064)
* B longest_stall_s worse vs bola (-0.371, p_adj 0.02)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.266, p_adj 1e-23), bba0 (-0.787, p_adj 2e-39)
* C (trade-off) switches worse vs dashjs_throughput (-3.644, p_adj 7.3e-74), hlsjs (-8.881, p_adj 6.2e-94), festive (-7.754, p_adj 1.1e-95), robustmpc (-3.497, p_adj 1.1e-59)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.251, p_adj 1.1e-74), hlsjs (-0.544, p_adj 2.9e-94), festive (-0.641, p_adj 8e-97), robustmpc (-0.265, p_adj 2.2e-78)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.205, p_adj 2.5e-54), hlsjs (-3.790, p_adj 7.4e-88), festive (-3.719, p_adj 6e-88), robustmpc (-2.722, p_adj 1.6e-69)
* C (trade-off) any_stall (vs competitors below the best QoE) worse vs festive (-0.092, p_adj 3.3e-07)
* C (trade-off) longest_stall_s (vs competitors below the best QoE) worse vs festive (-0.527, p_adj 0.0054)


## v3pool (n=289); good-QoE competitors for B: robustmpc

| variant | A1 QoE checks failed | A2 QoE variants worse | B stalls worse vs good-QoE | PASS |
|---|---|---|---|---|
| cz1_tr1 | 13 | 0 | 0 | no |
| cz1_tr1_ev48 | 13 | 0 | 0 | no |
| cz2_tr1_ev48 | 13 | 0 | 0 | no |
| cz05_tr1_ev48 | 14 | 1 | 0 | no |
| cx1_tr1 | 13 | 0 | 0 | no |
| cx1_tr1_ev48 | 13 | 0 | 0 | no |
| cx2_tr1_ev48 | 13 | 0 | 0 | no |
| cx1_tr15_ev48 | 23 | 3 | 0 | no |
| cz1_tr1_ev16 | 13 | 0 | 0 | no |
| tr1_ev96 | 12 | 0 | 0 | no |
| cx1_tr1_ev48_rb8 | 13 | 0 | 0 | no |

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


### v3pool / cz1_tr1_ev48
* A1 per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* A1 mean easy vs bba0: tie (+0.545, p 0.066)
* A1 per-session easy vs bba0: won 9/11, median +0.245, p 0.084
* A1 mean easy vs hlsjs: tie (+1.240, p 0.076)
* A1 per-session easy vs hlsjs: won 7/11, median +0.444, p 0.12
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.377
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.574 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.210, p_adj 1.3e-15), bba0 (-0.546, p_adj 2.2e-26)
* C (trade-off) switches worse vs dashjs_throughput (-4.363, p_adj 1.4e-39), bola (-0.869, p_adj 0.0093), dashjs_dynamic (-1.782, p_adj 6.1e-07), hlsjs (-7.709, p_adj 1.4e-44), festive (-6.436, p_adj 1.3e-46), robustmpc (-3.727, p_adj 1.7e-32)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.166, p_adj 2.8e-38), hlsjs (-0.283, p_adj 2.5e-45), festive (-0.353, p_adj 1.2e-47), robustmpc (-0.170, p_adj 4.8e-34)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.785, p_adj 2.4e-32), bola (-0.484, p_adj 0.029), dashjs_dynamic (-0.671, p_adj 0.01), hlsjs (-3.958, p_adj 5.3e-42), festive (-3.834, p_adj 5.3e-42), robustmpc (-2.945, p_adj 7.3e-35)


### v3pool / cz2_tr1_ev48
* A1 per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* A1 mean easy vs bba0: tie (+0.568, p 0.07)
* A1 per-session easy vs bba0: won 9/11, median +0.245, p 0.084
* A1 mean easy vs hlsjs: tie (+1.262, p 0.077)
* A1 per-session easy vs hlsjs: won 7/11, median +0.444, p 0.12
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.068
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.128
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.049
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.969 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.160, p_adj 8.1e-14), bba0 (-0.496, p_adj 2.9e-23)
* C (trade-off) switches worse vs dashjs_throughput (-4.097, p_adj 1.4e-37), bola (-0.602, p_adj 0.047), dashjs_dynamic (-1.516, p_adj 2.3e-05), hlsjs (-7.443, p_adj 8e-44), festive (-6.170, p_adj 1.6e-46), robustmpc (-3.460, p_adj 3e-30)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.145, p_adj 5.3e-35), hlsjs (-0.262, p_adj 1.1e-44), festive (-0.332, p_adj 1.2e-47), robustmpc (-0.149, p_adj 1.1e-31)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.630, p_adj 1.1e-29), dashjs_dynamic (-0.516, p_adj 0.042), hlsjs (-3.803, p_adj 5e-42), festive (-3.678, p_adj 5e-42), robustmpc (-2.789, p_adj 6.3e-34)


### v3pool / cz05_tr1_ev48
* A1 mean easy vs dashjs_throughput: tie (+0.418, p 0.066)
* A1 per-session easy vs dashjs_throughput: won 6/11, median +0.323, p 0.15
* A1 mean easy vs bba0: tie (+0.390, p 0.077)
* A1 per-session easy vs bba0: won 9/11, median +0.245, p 0.085
* A1 mean easy vs hlsjs: tie (+1.084, p 0.097)
* A1 per-session easy vs hlsjs: won 7/11, median +0.160, p 0.24
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 16/41, median -0.717
* A1 scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.239
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 12/37, median -0.803
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario norway_3g:car: 0.483 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.540 vs best competitor 7.680
* A2 log_qoe worse vs dashjs_throughput (-0.019, p_adj 0.032)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.289, p_adj 2.2e-20), dashjs_dynamic (-0.030, p_adj 5.7e-07), bba0 (-0.625, p_adj 7.8e-33)
* C (trade-off) switches worse vs dashjs_throughput (-4.803, p_adj 3e-42), bola (-1.308, p_adj 0.00016), dashjs_dynamic (-2.221, p_adj 5.8e-10), hlsjs (-8.149, p_adj 1.2e-45), festive (-6.875, p_adj 6.5e-47), robustmpc (-4.166, p_adj 4.6e-36)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.208, p_adj 7.6e-42), hlsjs (-0.325, p_adj 5.5e-46), festive (-0.395, p_adj 1.2e-47), robustmpc (-0.212, p_adj 6.3e-36)
* C (trade-off) oscillations worse vs dashjs_throughput (-3.114, p_adj 1.2e-35), bola (-0.813, p_adj 0.0012), dashjs_dynamic (-1.000, p_adj 0.00036), hlsjs (-4.287, p_adj 1.8e-43), festive (-4.163, p_adj 1.8e-43), robustmpc (-3.273, p_adj 6e-37)


### v3pool / cx1_tr1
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
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.163, p_adj 2.2e-10), bba0 (-0.499, p_adj 2.3e-24)
* C (trade-off) switches worse vs dashjs_throughput (-3.657, p_adj 4.8e-37), dashjs_dynamic (-1.076, p_adj 0.00057), hlsjs (-7.003, p_adj 2.2e-44), festive (-5.730, p_adj 1e-45), robustmpc (-3.021, p_adj 1.1e-26)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.154, p_adj 3e-37), hlsjs (-0.271, p_adj 2.5e-45), festive (-0.341, p_adj 3e-47), robustmpc (-0.157, p_adj 6.8e-31)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.235, p_adj 5.1e-29), hlsjs (-3.408, p_adj 1.1e-41), festive (-3.284, p_adj 1.1e-41), robustmpc (-2.394, p_adj 4.1e-31)


### v3pool / cx1_tr1_ev48
* A1 per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* A1 mean easy vs bba0: tie (+0.545, p 0.066)
* A1 per-session easy vs bba0: won 9/11, median +0.245, p 0.084
* A1 mean easy vs hlsjs: tie (+1.240, p 0.076)
* A1 per-session easy vs hlsjs: won 7/11, median +0.444, p 0.12
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.377
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.574 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.210, p_adj 1.3e-15), bba0 (-0.546, p_adj 2.2e-26)
* C (trade-off) switches worse vs dashjs_throughput (-4.363, p_adj 1.4e-39), bola (-0.869, p_adj 0.0093), dashjs_dynamic (-1.782, p_adj 6.1e-07), hlsjs (-7.709, p_adj 1.4e-44), festive (-6.436, p_adj 1.3e-46), robustmpc (-3.727, p_adj 1.7e-32)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.166, p_adj 2.8e-38), hlsjs (-0.283, p_adj 2.5e-45), festive (-0.353, p_adj 1.2e-47), robustmpc (-0.170, p_adj 4.8e-34)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.785, p_adj 2.4e-32), bola (-0.484, p_adj 0.029), dashjs_dynamic (-0.671, p_adj 0.01), hlsjs (-3.958, p_adj 5.3e-42), festive (-3.834, p_adj 5.3e-42), robustmpc (-2.945, p_adj 7.3e-35)


### v3pool / cx2_tr1_ev48
* A1 per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* A1 mean easy vs bba0: tie (+0.568, p 0.07)
* A1 per-session easy vs bba0: won 9/11, median +0.245, p 0.084
* A1 mean easy vs hlsjs: tie (+1.262, p 0.077)
* A1 per-session easy vs hlsjs: won 7/11, median +0.444, p 0.12
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.068
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.128
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.049
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.969 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.160, p_adj 8.1e-14), bba0 (-0.496, p_adj 2.9e-23)
* C (trade-off) switches worse vs dashjs_throughput (-4.097, p_adj 1.4e-37), bola (-0.602, p_adj 0.047), dashjs_dynamic (-1.516, p_adj 2.3e-05), hlsjs (-7.443, p_adj 8e-44), festive (-6.170, p_adj 1.6e-46), robustmpc (-3.460, p_adj 3e-30)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.145, p_adj 5.3e-35), hlsjs (-0.262, p_adj 1.1e-44), festive (-0.332, p_adj 1.2e-47), robustmpc (-0.149, p_adj 1.1e-31)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.630, p_adj 1.1e-29), dashjs_dynamic (-0.516, p_adj 0.042), hlsjs (-3.803, p_adj 5e-42), festive (-3.678, p_adj 5e-42), robustmpc (-2.789, p_adj 6.3e-34)


### v3pool / cx1_tr15_ev48
* A1 mean easy vs dashjs_throughput: tie (+0.538, p 0.067)
* A1 per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.13
* A1 mean easy vs bba0: tie (+0.510, p 0.11)
* A1 per-session easy vs bba0: won 9/11, median +0.122, p 0.13
* A1 mean easy vs hlsjs: tie (+1.205, p 0.091)
* A1 per-session easy vs hlsjs: won 7/11, median +0.360, p 0.17
* A1 per-session hard vs bola: won 41/94, median -0.059, p 0.17
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.170
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.123
* A1 scenario norway_3g:bus per-session vs bola: won 3/11, median -0.214
* A1 scenario norway_3g:bus per-session vs festive: won 4/11, median -0.125
* A1 scenario norway_3g:train per-session vs bola: won 6/19, median -0.122
* A1 scenario norway_3g:train per-session vs festive: won 8/19, median -0.053
* A1 scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.537
* A1 scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.045
* A1 scenario norway_3g:ferry per-session vs festive: won 9/21, median -0.051
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.096
* A1 scenario norway_3g:tram per-session vs bola: won 34/107, median -0.049
* A1 scenario belgium_4g:bus: 13.925 vs best competitor 13.966
* A1 scenario norway_3g:car: 0.303 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.212 vs best competitor 11.309
* A1 scenario belgium_4g:foot: 12.411 vs best competitor 12.498
* A1 scenario belgium_4g:train: 6.506 vs best competitor 7.680
* A2 log_qoe worse vs dashjs_throughput (-0.056, p_adj 3.2e-06), bola (-0.057, p_adj 0.00021)
* A2 p1203_o46 worse vs dashjs_throughput (-0.028, p_adj 0.033)
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.399, p_adj 1.2e-30), dashjs_dynamic (-0.140, p_adj 1.6e-13), bba0 (-0.735, p_adj 3.3e-31)
* C (trade-off) switches worse vs dashjs_throughput (-3.190, p_adj 5.7e-28), hlsjs (-6.536, p_adj 1.2e-42), festive (-5.263, p_adj 6e-43), robustmpc (-2.554, p_adj 2e-19)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.102, p_adj 1e-20), hlsjs (-0.219, p_adj 5.7e-44), festive (-0.289, p_adj 4.1e-45), robustmpc (-0.106, p_adj 3e-17)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.187, p_adj 3.7e-23), hlsjs (-3.360, p_adj 8.4e-40), festive (-3.235, p_adj 9.3e-40), robustmpc (-2.346, p_adj 2.1e-28)


### v3pool / cz1_tr1_ev16
* A1 per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* A1 mean easy vs bba0: tie (+0.575, p 0.067)
* A1 per-session easy vs bba0: won 9/11, median +0.245, p 0.084
* A1 mean easy vs hlsjs: tie (+1.269, p 0.074)
* A1 per-session easy vs hlsjs: won 7/11, median +0.444, p 0.12
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.100
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.123
* A1 scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.096
* A1 scenario norway_3g:tram per-session vs bola: won 40/107, median -0.020
* A1 scenario norway_3g:car: 0.508 vs best competitor 0.588
* A1 scenario belgium_4g:bicycle: 11.055 vs best competitor 11.309
* A1 scenario belgium_4g:train: 6.638 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.178, p_adj 9.4e-13), bba0 (-0.514, p_adj 6e-25)
* C (trade-off) switches worse vs dashjs_throughput (-4.045, p_adj 2.2e-38), dashjs_dynamic (-1.464, p_adj 2e-05), hlsjs (-7.391, p_adj 3.3e-44), festive (-6.118, p_adj 5.3e-46), robustmpc (-3.408, p_adj 4e-29)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.157, p_adj 9.4e-38), hlsjs (-0.274, p_adj 2.5e-45), festive (-0.344, p_adj 2e-47), robustmpc (-0.161, p_adj 1.1e-31)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.502, p_adj 2.6e-30), hlsjs (-3.675, p_adj 1.6e-41), festive (-3.550, p_adj 1.6e-41), robustmpc (-2.661, p_adj 1.3e-32)


### v3pool / tr1_ev96
* A1 per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.07
* A1 mean easy vs bba0: tie (+0.653, p 0.061)
* A1 mean easy vs hlsjs: tie (+1.347, p 0.068)
* A1 per-session easy vs hlsjs: won 7/11, median +0.444, p 0.083
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.213
* A1 scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.128
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.027
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.049
* A1 scenario norway_3g:metro per-session vs bola: won 3/14, median -0.088
* A1 scenario norway_3g:tram per-session vs bola: won 37/107, median -0.049
* A1 scenario norway_3g:car: 0.445 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.993 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.160, p_adj 1.3e-14), bba0 (-0.496, p_adj 2.4e-23)
* C (trade-off) switches worse vs dashjs_throughput (-4.239, p_adj 1.6e-37), bola (-0.744, p_adj 0.03), dashjs_dynamic (-1.657, p_adj 1e-05), hlsjs (-7.585, p_adj 3.5e-44), festive (-6.311, p_adj 1.5e-46), robustmpc (-3.602, p_adj 7.9e-30)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.143, p_adj 2.7e-36), hlsjs (-0.260, p_adj 2.8e-44), festive (-0.330, p_adj 1.2e-47), robustmpc (-0.147, p_adj 1.5e-29)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.785, p_adj 7e-30), bola (-0.484, p_adj 0.045), dashjs_dynamic (-0.671, p_adj 0.014), hlsjs (-3.958, p_adj 2.9e-41), festive (-3.834, p_adj 2.9e-41), robustmpc (-2.945, p_adj 5.9e-34)


### v3pool / cx1_tr1_ev48_rb8
* A1 per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* A1 mean easy vs bba0: tie (+0.545, p 0.066)
* A1 per-session easy vs bba0: won 9/11, median +0.245, p 0.084
* A1 mean easy vs hlsjs: tie (+1.240, p 0.076)
* A1 per-session easy vs hlsjs: won 7/11, median +0.444, p 0.12
* A1 scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.377
* A1 scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* A1 scenario norway_3g:train per-session vs bola: won 8/19, median -0.027
* A1 scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* A1 scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* A1 scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* A1 scenario norway_3g:car: 0.489 vs best competitor 0.588
* A1 scenario belgium_4g:train: 6.622 vs best competitor 7.680
* C (trade-off) bitrate_mbps worse vs dashjs_throughput (-0.212, p_adj 8.2e-16), bba0 (-0.548, p_adj 1.9e-26)
* C (trade-off) switches worse vs dashjs_throughput (-4.346, p_adj 1.2e-39), bola (-0.851, p_adj 0.0095), dashjs_dynamic (-1.765, p_adj 7.1e-07), hlsjs (-7.692, p_adj 1.4e-44), festive (-6.419, p_adj 1.3e-46), robustmpc (-3.709, p_adj 1.7e-32)
* C (trade-off) smoothness worse vs dashjs_throughput (-0.165, p_adj 2.6e-38), hlsjs (-0.282, p_adj 2.5e-45), festive (-0.352, p_adj 1.2e-47), robustmpc (-0.169, p_adj 4.9e-34)
* C (trade-off) oscillations worse vs dashjs_throughput (-2.785, p_adj 2.1e-32), bola (-0.484, p_adj 0.026), dashjs_dynamic (-0.671, p_adj 0.009), hlsjs (-3.958, p_adj 5.4e-42), festive (-3.834, p_adj 5.4e-42), robustmpc (-2.945, p_adj 7.1e-35)


## Overall: PASS on all three parts

* cz1_tr1: no (none)
* cz1_tr1_ev48: no (none)
* cz2_tr1_ev48: no (none)
* cz05_tr1_ev48: no (none)
* cx1_tr1: no (none)
* cx1_tr1_ev48: no (none)
* cx2_tr1_ev48: no (none)
* cx1_tr15_ev48: no (none)
* cz1_tr1_ev16: no (none)
* tr1_ev96: no (none)
* cx1_tr1_ev48_rb8: no (none)
