# Round 2 grid, stage 1 (dev-train, seeds [0])


## g8 (reference): score (min z over scored cells) -0.659; losing cells (CI wholly on the comparator's side): ['all/released_fugu/vmaf_mean', 'hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 52.72 [24.36, 85] | 0.28 |
| all (n 150) | dashjs_throughput | vmaf_mean | -0.02503 [-0.2197, 0.1202] | -0.02 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | dashjs_bola | yin_qoe | 37.78 [14.44, 64.75] | 0.24 |
| all (n 150) | dashjs_bola | vmaf_mean | -0.02448 [-0.2218, 0.1356] | -0.02 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | released_robustmpc | yin_qoe | 345.9 [297.7, 400.3] | 1.05 |
| all (n 150) | released_robustmpc | vmaf_mean | 0.9455 [0.5641, 1.323] | 0.40 |
| all (n 150) | released_robustmpc | rebuffer_ratio | -1.748e-05 [-5.244e-05, 0] | 0.08 |
| all (n 150) | released_fugu | yin_qoe | 80.5 [71.37, 89.32] | 1.50 |
| all (n 150) | released_fugu | vmaf_mean | -0.1976 [-0.4602, -0.03051] | -0.14 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.0004608 [-0.001077, -1.806e-05] | 0.14 |
| hard (n 150) | dashjs_throughput | yin_qoe | 465.6 [397.9, 535] | 1.12 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 0.1852 [-0.5003, 0.8022] | 0.05 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.0004441 [-0.001131, 0.0001225] | 0.11 |
| hard (n 150) | dashjs_bola | yin_qoe | 299.4 [248.3, 352.1] | 0.92 |
| hard (n 150) | dashjs_bola | vmaf_mean | -0.388 [-1.226, 0.3642] | -0.08 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | -9.662e-05 [-0.0003529, 0.0001599] | 0.06 |
| hard (n 150) | released_robustmpc | yin_qoe | 400.1 [336.8, 464.9] | 0.97 |
| hard (n 150) | released_robustmpc | vmaf_mean | 0.673 [-0.3598, 1.715] | 0.10 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -0.0003732 [-0.00105, 0.0001267] | 0.10 |
| hard (n 150) | released_fugu | yin_qoe | 884.5 [152.6, 2319] | 0.10 |
| hard (n 150) | released_fugu | vmaf_mean | -3.964 [-4.963, -3.069] | -0.66 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01036 [-0.01677, -0.00559] | 0.29 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 135.5 [125.9, 143.4] | 2.46 |
| all (n 150) | released_bba | vmaf_mean | 1.066 [0.8794, 1.194] | 1.05 |
| all (n 150) | released_bba | rebuffer_ratio | -7.576e-05 [-0.0002273, 0] | 0.08 |
| all (n 150) | released_mpc | yin_qoe | 103.4 [93.91, 112.4] | 1.75 |
| all (n 150) | released_mpc | vmaf_mean | -0.04033 [-0.3117, 0.1257] | -0.03 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.0005987 [-0.001308, -0.0001027] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 192.7 [137, 253.3] | 0.52 |
| hard (n 150) | released_bba | vmaf_mean | -2.24 [-3.042, -1.491] | -0.46 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01065 [-0.01546, -0.006311] | 0.37 |
| hard (n 150) | released_mpc | yin_qoe | 116.7 [86.17, 147.3] | 0.62 |
| hard (n 150) | released_mpc | vmaf_mean | -3.187 [-4.209, -2.275] | -0.53 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006649 [-0.008896, -0.004639] | 0.50 |

Other metrics, ML mean (all / hard): stall_count 0 / 1.86; startup_s 0.8528 / 2.58; switches 2.74 / 20.98; bitrate_kbps 5695 / 2562; p1203 4.449 / 3.378


## h1: score (min z over scored cells) -0.610; losing cells (CI wholly on the comparator's side): ['all/released_fugu/vmaf_mean', 'hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 54.57 [25.58, 87.13] | 0.28 |
| all (n 150) | dashjs_throughput | vmaf_mean | 0.02808 [-0.1537, 0.1707] | 0.03 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | dashjs_bola | yin_qoe | 39.63 [15.88, 66.7] | 0.25 |
| all (n 150) | dashjs_bola | vmaf_mean | 0.02863 [-0.1547, 0.1866] | 0.03 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | released_robustmpc | yin_qoe | 347.7 [298.1, 402.2] | 1.05 |
| all (n 150) | released_robustmpc | vmaf_mean | 0.9986 [0.6213, 1.387] | 0.42 |
| all (n 150) | released_robustmpc | rebuffer_ratio | -1.748e-05 [-5.244e-05, 0] | 0.08 |
| all (n 150) | released_fugu | yin_qoe | 82.35 [72.76, 92.16] | 1.42 |
| all (n 150) | released_fugu | vmaf_mean | -0.1445 [-0.3787, -0.003433] | -0.11 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.0004608 [-0.001077, -1.806e-05] | 0.14 |
| hard (n 150) | dashjs_throughput | yin_qoe | 475.1 [407.8, 543.9] | 1.16 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 0.4927 [-0.1774, 1.093] | 0.12 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.0004203 [-0.001114, 0.0001512] | 0.10 |
| hard (n 150) | dashjs_bola | yin_qoe | 309 [257.6, 361.7] | 0.94 |
| hard (n 150) | dashjs_bola | vmaf_mean | -0.08053 [-0.9013, 0.6604] | -0.02 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | -7.28e-05 [-0.0003006, 0.0001725] | 0.05 |
| hard (n 150) | released_robustmpc | yin_qoe | 409.7 [343.4, 476.9] | 0.97 |
| hard (n 150) | released_robustmpc | vmaf_mean | 0.9806 [-0.08961, 2.054] | 0.15 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -0.0003494 [-0.00103, 0.0001653] | 0.09 |
| hard (n 150) | released_fugu | yin_qoe | 894.1 [163.1, 2328] | 0.10 |
| hard (n 150) | released_fugu | vmaf_mean | -3.656 [-4.641, -2.75] | -0.61 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01033 [-0.01674, -0.005581] | 0.29 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 137.3 [129.1, 144.1] | 2.89 |
| all (n 150) | released_bba | vmaf_mean | 1.119 [0.9515, 1.222] | 1.27 |
| all (n 150) | released_bba | rebuffer_ratio | -7.576e-05 [-0.0002273, 0] | 0.08 |
| all (n 150) | released_mpc | yin_qoe | 105.2 [95.24, 114.6] | 1.71 |
| all (n 150) | released_mpc | vmaf_mean | 0.01278 [-0.2324, 0.1558] | 0.01 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.0005987 [-0.001308, -0.0001027] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 202.2 [146.3, 262.8] | 0.55 |
| hard (n 150) | released_bba | vmaf_mean | -1.932 [-2.71, -1.195] | -0.40 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01062 [-0.01543, -0.006297] | 0.37 |
| hard (n 150) | released_mpc | yin_qoe | 126.3 [96.88, 156.6] | 0.69 |
| hard (n 150) | released_mpc | vmaf_mean | -2.879 [-3.899, -1.98] | -0.48 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006626 [-0.008841, -0.004638] | 0.51 |

Other metrics, ML mean (all / hard): stall_count 0 / 1.873; startup_s 0.8881 / 2.853; switches 2.6 / 19.97; bitrate_kbps 5698 / 2580; p1203 4.454 / 3.41


## h2: score (min z over scored cells) -0.592; losing cells (CI wholly on the comparator's side): ['hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 56.1 [27.28, 89.03] | 0.29 |
| all (n 150) | dashjs_throughput | vmaf_mean | 0.04129 [-0.1447, 0.1887] | 0.04 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | dashjs_bola | yin_qoe | 41.15 [17.56, 68.28] | 0.26 |
| all (n 150) | dashjs_bola | vmaf_mean | 0.04184 [-0.1412, 0.203] | 0.04 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | released_robustmpc | yin_qoe | 349.2 [300.2, 404.5] | 1.06 |
| all (n 150) | released_robustmpc | vmaf_mean | 1.012 [0.6269, 1.403] | 0.43 |
| all (n 150) | released_robustmpc | rebuffer_ratio | -1.748e-05 [-5.244e-05, 0] | 0.08 |
| all (n 150) | released_fugu | yin_qoe | 83.87 [74.64, 92.97] | 1.50 |
| all (n 150) | released_fugu | vmaf_mean | -0.1313 [-0.3692, 0.01054] | -0.10 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.0004608 [-0.001077, -1.806e-05] | 0.14 |
| hard (n 150) | dashjs_throughput | yin_qoe | 475.1 [406.9, 546.1] | 1.12 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 0.6353 [-0.03954, 1.235] | 0.16 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.0002247 [-0.001013, 0.0004971] | 0.05 |
| hard (n 150) | dashjs_bola | yin_qoe | 308.9 [257, 361.8] | 0.94 |
| hard (n 150) | dashjs_bola | vmaf_mean | 0.0621 [-0.7835, 0.8001] | 0.01 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | 0.0001227 [-0.0001197, 0.000429] | -0.07 |
| hard (n 150) | released_robustmpc | yin_qoe | 409.7 [343.7, 476.7] | 0.96 |
| hard (n 150) | released_robustmpc | vmaf_mean | 1.123 [0.06194, 2.163] | 0.17 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -0.0001539 [-0.0009156, 0.0005431] | 0.03 |
| hard (n 150) | released_fugu | yin_qoe | 894.1 [162.2, 2333] | 0.10 |
| hard (n 150) | released_fugu | vmaf_mean | -3.514 [-4.478, -2.625] | -0.59 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01014 [-0.01655, -0.005358] | 0.28 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 138.8 [130.1, 146] | 2.78 |
| all (n 150) | released_bba | vmaf_mean | 1.132 [0.9627, 1.236] | 1.28 |
| all (n 150) | released_bba | rebuffer_ratio | -7.576e-05 [-0.0002273, 0] | 0.08 |
| all (n 150) | released_mpc | yin_qoe | 106.8 [96.96, 116.3] | 1.73 |
| all (n 150) | released_mpc | vmaf_mean | 0.02599 [-0.22, 0.1735] | 0.02 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.0005987 [-0.001308, -0.0001027] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 202.2 [146.8, 263.5] | 0.54 |
| hard (n 150) | released_bba | vmaf_mean | -1.79 [-2.575, -1.072] | -0.37 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01043 [-0.01534, -0.006114] | 0.36 |
| hard (n 150) | released_mpc | yin_qoe | 126.2 [95.37, 156.5] | 0.66 |
| hard (n 150) | released_mpc | vmaf_mean | -2.737 [-3.737, -1.85] | -0.46 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.00643 [-0.008554, -0.004492] | 0.51 |

Other metrics, ML mean (all / hard): stall_count 0 / 1.9; startup_s 0.967 / 3.201; switches 2.52 / 19.66; bitrate_kbps 5701 / 2602; p1203 4.454 / 3.415


## h3: score (min z over scored cells) -0.662; losing cells (CI wholly on the comparator's side): ['all/released_fugu/vmaf_mean', 'hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 54.75 [25.06, 89.25] | 0.27 |
| all (n 150) | dashjs_throughput | vmaf_mean | -0.002606 [-0.2064, 0.1501] | -0.00 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | dashjs_bola | yin_qoe | 39.81 [15.35, 68.06] | 0.24 |
| all (n 150) | dashjs_bola | vmaf_mean | -0.002056 [-0.2059, 0.1662] | -0.00 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | released_robustmpc | yin_qoe | 347.9 [298.4, 403.1] | 1.05 |
| all (n 150) | released_robustmpc | vmaf_mean | 0.9679 [0.5659, 1.361] | 0.40 |
| all (n 150) | released_robustmpc | rebuffer_ratio | -1.748e-05 [-5.244e-05, 0] | 0.08 |
| all (n 150) | released_fugu | yin_qoe | 82.53 [73.75, 91.58] | 1.52 |
| all (n 150) | released_fugu | vmaf_mean | -0.1752 [-0.4333, -0.01938] | -0.12 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.0004608 [-0.001077, -1.806e-05] | 0.14 |
| hard (n 150) | dashjs_throughput | yin_qoe | 491.6 [424.1, 561.7] | 1.18 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 0.1557 [-0.5331, 0.7792] | 0.04 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.0003205 [-0.001078, 0.0003815] | 0.07 |
| hard (n 150) | dashjs_bola | yin_qoe | 325.4 [274.2, 378.2] | 1.00 |
| hard (n 150) | dashjs_bola | vmaf_mean | -0.4175 [-1.26, 0.3398] | -0.09 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | 2.697e-05 [-0.0001661, 0.000253] | -0.02 |
| hard (n 150) | released_robustmpc | yin_qoe | 426.2 [362.1, 493] | 1.03 |
| hard (n 150) | released_robustmpc | vmaf_mean | 0.6435 [-0.3918, 1.658] | 0.10 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -0.0002496 [-0.0009865, 0.0004366] | 0.06 |
| hard (n 150) | released_fugu | yin_qoe | 910.6 [177.4, 2346] | 0.11 |
| hard (n 150) | released_fugu | vmaf_mean | -3.993 [-4.972, -3.081] | -0.66 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01023 [-0.01657, -0.005462] | 0.29 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 137.5 [130.1, 143.9] | 3.20 |
| all (n 150) | released_bba | vmaf_mean | 1.088 [0.8925, 1.211] | 1.07 |
| all (n 150) | released_bba | rebuffer_ratio | -7.576e-05 [-0.0002273, 0] | 0.08 |
| all (n 150) | released_mpc | yin_qoe | 105.4 [96.46, 114.3] | 1.85 |
| all (n 150) | released_mpc | vmaf_mean | -0.01791 [-0.289, 0.1444] | -0.01 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.0005987 [-0.001308, -0.0001027] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 218.7 [164.3, 278.8] | 0.59 |
| hard (n 150) | released_bba | vmaf_mean | -2.269 [-3.07, -1.532] | -0.46 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01053 [-0.0154, -0.006184] | 0.37 |
| hard (n 150) | released_mpc | yin_qoe | 142.8 [110.4, 175.5] | 0.71 |
| hard (n 150) | released_mpc | vmaf_mean | -3.216 [-4.229, -2.306] | -0.53 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006526 [-0.008695, -0.004541] | 0.50 |

Other metrics, ML mean (all / hard): stall_count 0 / 1.86; startup_s 0.849 / 2.585; switches 2.587 / 18.34; bitrate_kbps 5696 / 2568; p1203 4.455 / 3.447


## h4: score (min z over scored cells) -0.652; losing cells (CI wholly on the comparator's side): ['all/released_fugu/vmaf_mean', 'hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 57.86 [26.51, 93.7] | 0.28 |
| all (n 150) | dashjs_throughput | vmaf_mean | 0.01084 [-0.1907, 0.1628] | 0.01 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | dashjs_bola | yin_qoe | 42.92 [16.56, 73.18] | 0.24 |
| all (n 150) | dashjs_bola | vmaf_mean | 0.01139 [-0.1882, 0.1792] | 0.01 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | released_robustmpc | yin_qoe | 351 [300.7, 407] | 1.04 |
| all (n 150) | released_robustmpc | vmaf_mean | 0.9814 [0.5853, 1.372] | 0.40 |
| all (n 150) | released_robustmpc | rebuffer_ratio | -1.748e-05 [-5.244e-05, 0] | 0.08 |
| all (n 150) | released_fugu | yin_qoe | 85.63 [76.83, 96] | 1.47 |
| all (n 150) | released_fugu | vmaf_mean | -0.1617 [-0.4167, -0.009606] | -0.12 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.0004608 [-0.001077, -1.806e-05] | 0.14 |
| hard (n 150) | dashjs_throughput | yin_qoe | 504.6 [434.4, 575.7] | 1.17 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 0.1435 [-0.5568, 0.7793] | 0.03 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.0002679 [-0.0009884, 0.000332] | 0.06 |
| hard (n 150) | dashjs_bola | yin_qoe | 338.4 [286.4, 391.4] | 1.03 |
| hard (n 150) | dashjs_bola | vmaf_mean | -0.4297 [-1.281, 0.3423] | -0.09 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | 7.959e-05 [-0.0001616, 0.0003683] | -0.05 |
| hard (n 150) | released_robustmpc | yin_qoe | 439.2 [373.8, 506.5] | 1.06 |
| hard (n 150) | released_robustmpc | vmaf_mean | 0.6314 [-0.4069, 1.636] | 0.10 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -0.000197 [-0.0009032, 0.0003705] | 0.05 |
| hard (n 150) | released_fugu | yin_qoe | 923.6 [191.8, 2357] | 0.11 |
| hard (n 150) | released_fugu | vmaf_mean | -4.006 [-5.009, -3.087] | -0.65 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01018 [-0.01658, -0.005422] | 0.29 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 140.6 [133.9, 146.9] | 3.46 |
| all (n 150) | released_bba | vmaf_mean | 1.102 [0.9115, 1.218] | 1.11 |
| all (n 150) | released_bba | rebuffer_ratio | -7.576e-05 [-0.0002273, 0] | 0.08 |
| all (n 150) | released_mpc | yin_qoe | 108.5 [100.1, 117.2] | 1.95 |
| all (n 150) | released_mpc | vmaf_mean | -0.004458 [-0.2664, 0.15] | -0.00 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.0005987 [-0.001308, -0.0001027] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 231.7 [177.5, 292.8] | 0.64 |
| hard (n 150) | released_bba | vmaf_mean | -2.282 [-3.115, -1.507] | -0.45 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01047 [-0.01531, -0.006173] | 0.36 |
| hard (n 150) | released_mpc | yin_qoe | 155.8 [125.1, 186] | 0.82 |
| hard (n 150) | released_mpc | vmaf_mean | -3.228 [-4.263, -2.294] | -0.52 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006473 [-0.008657, -0.004513] | 0.50 |

Other metrics, ML mean (all / hard): stall_count 0 / 1.9; startup_s 0.869 / 2.655; switches 2.427 / 16.85; bitrate_kbps 5699 / 2572; p1203 4.456 / 3.432


## h5: score (min z over scored cells) -0.599; losing cells (CI wholly on the comparator's side): ['all/released_fugu/vmaf_mean', 'hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 52.55 [24.03, 85.22] | 0.27 |
| all (n 150) | dashjs_throughput | vmaf_mean | 0.009964 [-0.177, 0.1514] | 0.01 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | dashjs_bola | yin_qoe | 37.6 [14.18, 64.69] | 0.24 |
| all (n 150) | dashjs_bola | vmaf_mean | 0.01051 [-0.174, 0.1652] | 0.01 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | released_robustmpc | yin_qoe | 345.7 [297.1, 400] | 1.05 |
| all (n 150) | released_robustmpc | vmaf_mean | 0.9805 [0.5998, 1.365] | 0.42 |
| all (n 150) | released_robustmpc | rebuffer_ratio | -1.748e-05 [-5.244e-05, 0] | 0.08 |
| all (n 150) | released_fugu | yin_qoe | 80.32 [70.41, 89.85] | 1.38 |
| all (n 150) | released_fugu | vmaf_mean | -0.1626 [-0.4032, -0.0145] | -0.12 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.0004608 [-0.001077, -1.806e-05] | 0.14 |
| hard (n 150) | dashjs_throughput | yin_qoe | 471.8 [406.1, 539.2] | 1.17 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 0.5223 [-0.1567, 1.138] | 0.13 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.0004694 [-0.001156, 7.074e-05] | 0.12 |
| hard (n 150) | dashjs_bola | yin_qoe | 305.7 [256.2, 356.5] | 0.96 |
| hard (n 150) | dashjs_bola | vmaf_mean | -0.05088 [-0.8923, 0.7045] | -0.01 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | -0.000122 [-0.0004253, 0.0001571] | 0.07 |
| hard (n 150) | released_robustmpc | yin_qoe | 406.4 [341.9, 472.8] | 0.97 |
| hard (n 150) | released_robustmpc | vmaf_mean | 1.01 [-0.06909, 2.086] | 0.15 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -0.0003985 [-0.001065, 9.528e-05] | 0.10 |
| hard (n 150) | released_fugu | yin_qoe | 890.8 [160.9, 2325] | 0.10 |
| hard (n 150) | released_fugu | vmaf_mean | -3.627 [-4.603, -2.713] | -0.60 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01038 [-0.01679, -0.005615] | 0.29 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 135.3 [126.5, 142.4] | 2.70 |
| all (n 150) | released_bba | vmaf_mean | 1.101 [0.9275, 1.211] | 1.21 |
| all (n 150) | released_bba | rebuffer_ratio | -7.576e-05 [-0.0002273, 0] | 0.08 |
| all (n 150) | released_mpc | yin_qoe | 103.2 [93.47, 112.5] | 1.70 |
| all (n 150) | released_mpc | vmaf_mean | -0.005338 [-0.2588, 0.1434] | -0.00 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.0005987 [-0.001308, -0.0001027] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 198.9 [145.8, 259.3] | 0.55 |
| hard (n 150) | released_bba | vmaf_mean | -1.903 [-2.697, -1.16] | -0.39 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01067 [-0.01547, -0.006324] | 0.37 |
| hard (n 150) | released_mpc | yin_qoe | 123 [95.12, 150.5] | 0.72 |
| hard (n 150) | released_mpc | vmaf_mean | -2.85 [-3.875, -1.936] | -0.47 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006675 [-0.00893, -0.004683] | 0.50 |

Other metrics, ML mean (all / hard): stall_count 0 / 1.86; startup_s 0.8714 / 2.818; switches 2.727 / 20.05; bitrate_kbps 5695 / 2563; p1203 4.454 / 3.405


## h6: score (min z over scored cells) -0.733; losing cells (CI wholly on the comparator's side): ['all/released_fugu/vmaf_mean', 'hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 53.19 [25.7, 84.22] | 0.29 |
| all (n 150) | dashjs_throughput | vmaf_mean | 0.05186 [-0.03238, 0.1474] | 0.09 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | dashjs_bola | yin_qoe | 38.25 [15.97, 64.47] | 0.25 |
| all (n 150) | dashjs_bola | vmaf_mean | 0.05241 [-0.04387, 0.1696] | 0.08 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | released_robustmpc | yin_qoe | 346.3 [298, 399.7] | 1.07 |
| all (n 150) | released_robustmpc | vmaf_mean | 1.022 [0.729, 1.362] | 0.51 |
| all (n 150) | released_robustmpc | rebuffer_ratio | -1.748e-05 [-5.244e-05, 0] | 0.08 |
| all (n 150) | released_fugu | yin_qoe | 80.96 [71.5, 90.33] | 1.41 |
| all (n 150) | released_fugu | vmaf_mean | -0.1207 [-0.2388, -0.02676] | -0.18 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.0004608 [-0.001077, -1.806e-05] | 0.14 |
| hard (n 150) | dashjs_throughput | yin_qoe | 496.2 [432.9, 561.5] | 1.27 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 1.808 [1.396, 2.228] | 0.68 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.000223 [-0.0009751, 0.0004616] | 0.05 |
| hard (n 150) | dashjs_bola | yin_qoe | 330 [282.6, 378.9] | 1.09 |
| hard (n 150) | dashjs_bola | vmaf_mean | 1.234 [0.8153, 1.66] | 0.47 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | 0.0001245 [-0.0002619, 0.0006114] | -0.05 |
| hard (n 150) | released_robustmpc | yin_qoe | 430.7 [369.8, 493.4] | 1.10 |
| hard (n 150) | released_robustmpc | vmaf_mean | 2.296 [1.571, 3.033] | 0.50 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -0.0001521 [-0.000891, 0.0004886] | 0.03 |
| hard (n 150) | released_fugu | yin_qoe | 915.1 [183.1, 2349] | 0.11 |
| hard (n 150) | released_fugu | vmaf_mean | -2.341 [-2.866, -1.871] | -0.73 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01014 [-0.01643, -0.005477] | 0.29 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 135.9 [125.1, 145.6] | 2.13 |
| all (n 150) | released_bba | vmaf_mean | 1.143 [1.055, 1.213] | 2.31 |
| all (n 150) | released_bba | rebuffer_ratio | -7.576e-05 [-0.0002273, 0] | 0.08 |
| all (n 150) | released_mpc | yin_qoe | 103.9 [93.6, 113.3] | 1.64 |
| all (n 150) | released_mpc | vmaf_mean | 0.03655 [-0.08472, 0.1289] | 0.05 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.0005987 [-0.001308, -0.0001027] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 223.3 [167.8, 283.1] | 0.60 |
| hard (n 150) | released_bba | vmaf_mean | -0.6175 [-1.012, -0.2535] | -0.26 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01043 [-0.01514, -0.006257] | 0.38 |
| hard (n 150) | released_mpc | yin_qoe | 147.3 [118.2, 176.3] | 0.82 |
| hard (n 150) | released_mpc | vmaf_mean | -1.564 [-2.042, -1.141] | -0.54 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006428 [-0.008602, -0.004477] | 0.50 |

Other metrics, ML mean (all / hard): stall_count 0 / 1.867; startup_s 0.8528 / 2.583; switches 2.553 / 19.95; bitrate_kbps 5696 / 2574; p1203 4.452 / 3.465


## h7: score (min z over scored cells) -0.600; losing cells (CI wholly on the comparator's side): ['hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 56.16 [26.98, 89.62] | 0.29 |
| all (n 150) | dashjs_throughput | vmaf_mean | 0.03308 [-0.1516, 0.1727] | 0.03 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 1.136e-05 [0, 3.109e-05] | -0.11 |
| all (n 150) | dashjs_bola | yin_qoe | 41.22 [16.94, 69.53] | 0.25 |
| all (n 150) | dashjs_bola | vmaf_mean | 0.03363 [-0.1474, 0.1915] | 0.03 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 1.136e-05 [0, 3.048e-05] | -0.11 |
| all (n 150) | released_robustmpc | yin_qoe | 349.3 [299.8, 405] | 1.05 |
| all (n 150) | released_robustmpc | vmaf_mean | 1.004 [0.6208, 1.392] | 0.42 |
| all (n 150) | released_robustmpc | rebuffer_ratio | -6.123e-06 [-2.912e-05, 1.075e-05] | 0.05 |
| all (n 150) | released_fugu | yin_qoe | 83.94 [76.63, 92.24] | 1.77 |
| all (n 150) | released_fugu | vmaf_mean | -0.1395 [-0.3823, 0.009449] | -0.11 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.0004495 [-0.001055, -1.448e-05] | 0.14 |
| hard (n 150) | dashjs_throughput | yin_qoe | 490.4 [421.4, 561] | 1.17 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 0.5643 [-0.1085, 1.176] | 0.14 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.000243 [-0.00102, 0.0004467] | 0.05 |
| hard (n 150) | dashjs_bola | yin_qoe | 324.2 [273.2, 377.5] | 0.99 |
| hard (n 150) | dashjs_bola | vmaf_mean | -0.008942 [-0.8487, 0.7402] | -0.00 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | 0.0001045 [-0.00012, 0.0003983] | -0.06 |
| hard (n 150) | released_robustmpc | yin_qoe | 425 [359.1, 493.3] | 1.01 |
| hard (n 150) | released_robustmpc | vmaf_mean | 1.052 [0.02522, 2.081] | 0.16 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -0.0001721 [-0.0009148, 0.0004996] | 0.04 |
| hard (n 150) | released_fugu | yin_qoe | 909.4 [178.2, 2346] | 0.11 |
| hard (n 150) | released_fugu | vmaf_mean | -3.585 [-4.567, -2.683] | -0.60 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01016 [-0.01654, -0.005363] | 0.28 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 138.9 [131, 145.5] | 3.05 |
| all (n 150) | released_bba | vmaf_mean | 1.124 [0.9523, 1.235] | 1.23 |
| all (n 150) | released_bba | rebuffer_ratio | -6.44e-05 [-0.0002273, 2.63e-05] | 0.07 |
| all (n 150) | released_mpc | yin_qoe | 106.8 [97.89, 115.5] | 1.88 |
| all (n 150) | released_mpc | vmaf_mean | 0.01778 [-0.232, 0.1712] | 0.01 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.0005874 [-0.00128, -9.991e-05] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 217.5 [163.9, 277.8] | 0.60 |
| hard (n 150) | released_bba | vmaf_mean | -1.861 [-2.654, -1.121] | -0.38 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01045 [-0.01535, -0.006127] | 0.36 |
| hard (n 150) | released_mpc | yin_qoe | 141.5 [113.1, 170] | 0.80 |
| hard (n 150) | released_mpc | vmaf_mean | -2.808 [-3.812, -1.902] | -0.47 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006448 [-0.00859, -0.004521] | 0.51 |

Other metrics, ML mean (all / hard): stall_count 0.01333 / 1.933; startup_s 0.9696 / 3.254; switches 2.447 / 17.58; bitrate_kbps 5703 / 2604; p1203 4.453 / 3.439


## h8: score (min z over scored cells) -0.602; losing cells (CI wholly on the comparator's side): ['hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 57.48 [28.05, 90.89] | 0.29 |
| all (n 150) | dashjs_throughput | vmaf_mean | 0.1191 [0.02991, 0.2278] | 0.19 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 7.772e-06 [0, 2.332e-05] | -0.08 |
| all (n 150) | dashjs_bola | yin_qoe | 42.53 [18.29, 70.66] | 0.26 |
| all (n 150) | dashjs_bola | vmaf_mean | 0.1197 [0.01791, 0.2458] | 0.17 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 7.772e-06 [0, 2.332e-05] | -0.08 |
| all (n 150) | released_robustmpc | yin_qoe | 350.6 [301, 406.5] | 1.05 |
| all (n 150) | released_robustmpc | vmaf_mean | 1.09 [0.7886, 1.438] | 0.53 |
| all (n 150) | released_robustmpc | rebuffer_ratio | -9.708e-06 [-2.912e-05, 0] | 0.08 |
| all (n 150) | released_fugu | yin_qoe | 85.25 [77.79, 93.81] | 1.75 |
| all (n 150) | released_fugu | vmaf_mean | -0.05346 [-0.1463, 0.01963] | -0.10 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.000453 [-0.001056, -1.806e-05] | 0.14 |
| hard (n 150) | dashjs_throughput | yin_qoe | 512.2 [448.3, 578.9] | 1.29 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 2.32 [1.899, 2.738] | 0.87 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.0003015 [-0.001018, 0.0003115] | 0.07 |
| hard (n 150) | dashjs_bola | yin_qoe | 346 [297.6, 395] | 1.12 |
| hard (n 150) | dashjs_bola | vmaf_mean | 1.747 [1.33, 2.166] | 0.67 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | 4.601e-05 [-0.0002444, 0.0003882] | -0.02 |
| hard (n 150) | released_robustmpc | yin_qoe | 446.7 [384.1, 512] | 1.11 |
| hard (n 150) | released_robustmpc | vmaf_mean | 2.808 [2.075, 3.569] | 0.60 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -0.0002306 [-0.0009362, 0.0003253] | 0.06 |
| hard (n 150) | released_fugu | yin_qoe | 931.1 [201, 2365] | 0.11 |
| hard (n 150) | released_fugu | vmaf_mean | -1.829 [-2.331, -1.382] | -0.60 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01021 [-0.01659, -0.005454] | 0.29 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 140.2 [132, 147.8] | 2.86 |
| all (n 150) | released_bba | vmaf_mean | 1.21 [1.141, 1.265] | 3.06 |
| all (n 150) | released_bba | rebuffer_ratio | -6.799e-05 [-0.0002273, 2.332e-05] | 0.07 |
| all (n 150) | released_mpc | yin_qoe | 108.1 [99.45, 116.8] | 1.95 |
| all (n 150) | released_mpc | vmaf_mean | 0.1038 [0.00473, 0.1824] | 0.18 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.000591 [-0.001286, -0.0001027] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 239.3 [185, 298.4] | 0.66 |
| hard (n 150) | released_bba | vmaf_mean | -0.1047 [-0.4961, 0.2445] | -0.05 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01051 [-0.01527, -0.006321] | 0.38 |
| hard (n 150) | released_mpc | yin_qoe | 163.3 [137.7, 188.9] | 1.02 |
| hard (n 150) | released_mpc | vmaf_mean | -1.052 [-1.489, -0.651] | -0.40 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006507 [-0.008674, -0.004533] | 0.50 |

Other metrics, ML mean (all / hard): stall_count 0.006667 / 1.9; startup_s 0.9843 / 3.347; switches 2.227 / 16.91; bitrate_kbps 5704 / 2614; p1203 4.457 / 3.504


Selected (max score among feasible variants of the pool; if none feasible, max score overall): h2; feasible: none
