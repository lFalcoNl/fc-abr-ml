# Round 3 grid, stage 1 (dev-train, seeds [0])


## h2 (reference): score (min z over scored cells) -0.592; losing cells: ['hard/released_fugu/vmaf_mean']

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


## k2: score (min z over scored cells) -0.532; losing cells: ['hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 57.39 [29.01, 89.56] | 0.30 |
| all (n 150) | dashjs_throughput | vmaf_mean | 0.06398 [-0.1261, 0.2148] | 0.06 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 7.772e-06 [0, 2.332e-05] | -0.08 |
| all (n 150) | dashjs_bola | yin_qoe | 42.44 [18.87, 69.72] | 0.26 |
| all (n 150) | dashjs_bola | vmaf_mean | 0.06453 [-0.1203, 0.2332] | 0.06 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 7.772e-06 [0, 2.332e-05] | -0.08 |
| all (n 150) | released_robustmpc | yin_qoe | 350.5 [301.4, 405.9] | 1.06 |
| all (n 150) | released_robustmpc | vmaf_mean | 1.035 [0.6524, 1.426] | 0.43 |
| all (n 150) | released_robustmpc | rebuffer_ratio | -9.708e-06 [-2.912e-05, 0] | 0.08 |
| all (n 150) | released_fugu | yin_qoe | 85.16 [77.18, 93.72] | 1.66 |
| all (n 150) | released_fugu | vmaf_mean | -0.1086 [-0.3449, 0.03177] | -0.08 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.000453 [-0.001056, -1.806e-05] | 0.14 |
| hard (n 150) | dashjs_throughput | yin_qoe | 462.3 [393, 533.2] | 1.09 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 0.9581 [0.2756, 1.558] | 0.24 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -6.922e-05 [-0.0009031, 0.0007487] | 0.01 |
| hard (n 150) | dashjs_bola | yin_qoe | 296.1 [243.9, 349.6] | 0.90 |
| hard (n 150) | dashjs_bola | vmaf_mean | 0.3849 [-0.4564, 1.144] | 0.08 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | 0.0002783 [-5.073e-05, 0.000664] | -0.12 |
| hard (n 150) | released_robustmpc | yin_qoe | 396.8 [331.6, 464.8] | 0.94 |
| hard (n 150) | released_robustmpc | vmaf_mean | 1.446 [0.368, 2.511] | 0.21 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | 1.667e-06 [-0.0008089, 0.0008012] | -0.00 |
| hard (n 150) | released_fugu | yin_qoe | 881.2 [152, 2316] | 0.10 |
| hard (n 150) | released_fugu | vmaf_mean | -3.191 [-4.171, -2.302] | -0.53 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.009981 [-0.01636, -0.005244] | 0.28 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 140.1 [129.9, 148] | 2.44 |
| all (n 150) | released_bba | vmaf_mean | 1.155 [0.9882, 1.257] | 1.31 |
| all (n 150) | released_bba | rebuffer_ratio | -6.799e-05 [-0.0002273, 2.332e-05] | 0.07 |
| all (n 150) | released_mpc | yin_qoe | 108.1 [97.31, 117.9] | 1.64 |
| all (n 150) | released_mpc | vmaf_mean | 0.04868 [-0.2012, 0.1982] | 0.04 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.000591 [-0.001286, -0.0001027] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 189.4 [135.5, 249.8] | 0.51 |
| hard (n 150) | released_bba | vmaf_mean | -1.467 [-2.267, -0.7311] | -0.30 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01027 [-0.01518, -0.005982] | 0.36 |
| hard (n 150) | released_mpc | yin_qoe | 113.4 [83.31, 142.3] | 0.62 |
| hard (n 150) | released_mpc | vmaf_mean | -2.414 [-3.442, -1.515] | -0.40 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006275 [-0.008344, -0.004379] | 0.51 |

Other metrics, ML mean (all / hard): stall_count 0.006667 / 1.907; startup_s 1.012 / 3.91; switches 2.52 / 19.03; bitrate_kbps 5705 / 2615; p1203 4.456 / 3.423


## k3: score (min z over scored cells) -0.480; losing cells: ['hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 57.59 [29.73, 89.38] | 0.31 |
| all (n 150) | dashjs_throughput | vmaf_mean | 0.1428 [0.05055, 0.2515] | 0.22 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 3.189e-05 [0, 9.567e-05] | -0.08 |
| all (n 150) | dashjs_bola | yin_qoe | 42.65 [19.7, 69.4] | 0.27 |
| all (n 150) | dashjs_bola | vmaf_mean | 0.1434 [0.04228, 0.2695] | 0.20 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 3.189e-05 [0, 9.567e-05] | -0.08 |
| all (n 150) | released_robustmpc | yin_qoe | 350.7 [301.9, 406] | 1.07 |
| all (n 150) | released_robustmpc | vmaf_mean | 1.113 [0.8051, 1.465] | 0.54 |
| all (n 150) | released_robustmpc | rebuffer_ratio | 1.441e-05 [-5.244e-05, 9.567e-05] | -0.03 |
| all (n 150) | released_fugu | yin_qoe | 85.37 [76.96, 94.51] | 1.59 |
| all (n 150) | released_fugu | vmaf_mean | -0.02975 [-0.1137, 0.03538] | -0.06 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.0004289 [-0.000983, -1.806e-05] | 0.15 |
| hard (n 150) | dashjs_throughput | yin_qoe | 489.6 [424.5, 556.9] | 1.22 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 2.73 [2.313, 3.153] | 1.01 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -9.317e-05 [-0.000876, 0.0006374] | 0.02 |
| hard (n 150) | dashjs_bola | yin_qoe | 323.4 [274.6, 373.3] | 1.05 |
| hard (n 150) | dashjs_bola | vmaf_mean | 2.157 [1.726, 2.579] | 0.81 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | 0.0002543 [-6.563e-05, 0.0006824] | -0.11 |
| hard (n 150) | released_robustmpc | yin_qoe | 424.1 [361.4, 488.5] | 1.05 |
| hard (n 150) | released_robustmpc | vmaf_mean | 3.218 [2.453, 3.997] | 0.67 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -2.229e-05 [-0.0007835, 0.0006742] | 0.00 |
| hard (n 150) | released_fugu | yin_qoe | 908.5 [179.7, 2342] | 0.11 |
| hard (n 150) | released_fugu | vmaf_mean | -1.419 [-1.906, -0.99] | -0.48 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01001 [-0.01625, -0.005339] | 0.29 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 140.3 [129.4, 149.4] | 2.22 |
| all (n 150) | released_bba | vmaf_mean | 1.234 [1.178, 1.279] | 3.77 |
| all (n 150) | released_bba | rebuffer_ratio | -4.387e-05 [-0.0002273, 9.567e-05] | 0.04 |
| all (n 150) | released_mpc | yin_qoe | 108.3 [97.03, 118.4] | 1.59 |
| all (n 150) | released_mpc | vmaf_mean | 0.1275 [0.03295, 0.2008] | 0.24 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.0005669 [-0.001235, -0.0001027] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 216.7 [163, 276.1] | 0.60 |
| hard (n 150) | released_bba | vmaf_mean | 0.3051 [-0.0685, 0.6296] | 0.14 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.0103 [-0.01503, -0.006143] | 0.37 |
| hard (n 150) | released_mpc | yin_qoe | 140.7 [114.3, 167.3] | 0.85 |
| hard (n 150) | released_mpc | vmaf_mean | -0.6417 [-1.07, -0.2618] | -0.25 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006299 [-0.00841, -0.00438] | 0.50 |

Other metrics, ML mean (all / hard): stall_count 0.006667 / 1.887; startup_s 1.027 / 4.041; switches 2.26 / 18.27; bitrate_kbps 5705 / 2626; p1203 4.457 / 3.525


## k5: score (min z over scored cells) -0.578; losing cells: ['hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 56.87 [27.6, 89.96] | 0.29 |
| all (n 150) | dashjs_throughput | vmaf_mean | 0.04731 [-0.1448, 0.191] | 0.05 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 3.838e-05 [0, 0.0001002] | -0.11 |
| all (n 150) | dashjs_bola | yin_qoe | 41.93 [17.92, 69.31] | 0.26 |
| all (n 150) | dashjs_bola | vmaf_mean | 0.04785 [-0.1399, 0.2064] | 0.04 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 3.838e-05 [0, 0.0001003] | -0.11 |
| all (n 150) | released_robustmpc | yin_qoe | 350 [300.4, 405.2] | 1.05 |
| all (n 150) | released_robustmpc | vmaf_mean | 1.018 [0.6202, 1.421] | 0.41 |
| all (n 150) | released_robustmpc | rebuffer_ratio | 2.09e-05 [-2.195e-05, 8.465e-05] | -0.06 |
| all (n 150) | released_fugu | yin_qoe | 84.65 [75.93, 93.59] | 1.58 |
| all (n 150) | released_fugu | vmaf_mean | -0.1253 [-0.3649, 0.01486] | -0.09 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.0004224 [-0.0009731, -1.448e-05] | 0.14 |
| hard (n 150) | dashjs_throughput | yin_qoe | 474.7 [406.1, 545.8] | 1.12 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 0.7614 [0.09749, 1.362] | 0.19 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.0002765 [-0.001001, 0.0003419] | 0.06 |
| hard (n 150) | dashjs_bola | yin_qoe | 308.5 [257.5, 361] | 0.95 |
| hard (n 150) | dashjs_bola | vmaf_mean | 0.1882 [-0.6429, 0.9149] | 0.04 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | 7.095e-05 [-0.0002372, 0.0004211] | -0.03 |
| hard (n 150) | released_robustmpc | yin_qoe | 409.2 [342.8, 477] | 0.97 |
| hard (n 150) | released_robustmpc | vmaf_mean | 1.249 [0.2018, 2.262] | 0.19 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -0.0002056 [-0.0009288, 0.0003759] | 0.05 |
| hard (n 150) | released_fugu | yin_qoe | 893.6 [162.8, 2330] | 0.10 |
| hard (n 150) | released_fugu | vmaf_mean | -3.388 [-4.343, -2.513] | -0.58 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01019 [-0.01666, -0.005375] | 0.28 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 139.6 [131.3, 146.4] | 2.96 |
| all (n 150) | released_bba | vmaf_mean | 1.138 [0.9558, 1.245] | 1.22 |
| all (n 150) | released_bba | rebuffer_ratio | -3.738e-05 [-0.0002201, 9.242e-05] | 0.04 |
| all (n 150) | released_mpc | yin_qoe | 107.5 [98.07, 116.9] | 1.77 |
| all (n 150) | released_mpc | vmaf_mean | 0.032 [-0.219, 0.1824] | 0.02 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.0005604 [-0.001225, -9.989e-05] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 201.8 [146.5, 263.9] | 0.54 |
| hard (n 150) | released_bba | vmaf_mean | -1.664 [-2.442, -0.9467] | -0.35 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01048 [-0.01532, -0.006194] | 0.36 |
| hard (n 150) | released_mpc | yin_qoe | 125.8 [94.12, 156.7] | 0.65 |
| hard (n 150) | released_mpc | vmaf_mean | -2.611 [-3.594, -1.727] | -0.44 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006482 [-0.008656, -0.004543] | 0.51 |

Other metrics, ML mean (all / hard): stall_count 0.02 / 1.92; startup_s 0.9761 / 3.454; switches 2.507 / 18.99; bitrate_kbps 5702 / 2607; p1203 4.45 / 3.42


## k6: score (min z over scored cells) -0.537; losing cells: ['hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 57.36 [28.91, 89.44] | 0.30 |
| all (n 150) | dashjs_throughput | vmaf_mean | 0.05252 [-0.1473, 0.2074] | 0.05 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | dashjs_bola | yin_qoe | 42.41 [18.78, 69.77] | 0.26 |
| all (n 150) | dashjs_bola | vmaf_mean | 0.05307 [-0.1422, 0.2241] | 0.05 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 0 [0, 0] | - |
| all (n 150) | released_robustmpc | yin_qoe | 350.5 [301.4, 406.1] | 1.06 |
| all (n 150) | released_robustmpc | vmaf_mean | 1.023 [0.6308, 1.418] | 0.42 |
| all (n 150) | released_robustmpc | rebuffer_ratio | -1.748e-05 [-5.244e-05, 0] | 0.08 |
| all (n 150) | released_fugu | yin_qoe | 85.13 [77.03, 93.81] | 1.65 |
| all (n 150) | released_fugu | vmaf_mean | -0.12 [-0.3665, 0.02727] | -0.09 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.0004608 [-0.001077, -1.806e-05] | 0.14 |
| hard (n 150) | dashjs_throughput | yin_qoe | 460.1 [390.5, 532] | 1.07 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 0.9772 [0.3124, 1.568] | 0.24 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.0001601 [-0.0009486, 0.0006075] | 0.03 |
| hard (n 150) | dashjs_bola | yin_qoe | 293.9 [241.3, 347.7] | 0.89 |
| hard (n 150) | dashjs_bola | vmaf_mean | 0.404 [-0.4307, 1.152] | 0.08 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | 0.0001874 [-6.111e-05, 0.0004885] | -0.11 |
| hard (n 150) | released_robustmpc | yin_qoe | 394.6 [328.9, 461.3] | 0.94 |
| hard (n 150) | released_robustmpc | vmaf_mean | 1.465 [0.4163, 2.509] | 0.22 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -8.92e-05 [-0.0008711, 0.0006591] | 0.02 |
| hard (n 150) | released_fugu | yin_qoe | 879 [149.4, 2313] | 0.10 |
| hard (n 150) | released_fugu | vmaf_mean | -3.172 [-4.118, -2.294] | -0.54 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01007 [-0.01643, -0.005331] | 0.28 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 140.1 [130.1, 148] | 2.45 |
| all (n 150) | released_bba | vmaf_mean | 1.143 [0.9618, 1.253] | 1.21 |
| all (n 150) | released_bba | rebuffer_ratio | -7.576e-05 [-0.0002273, 0] | 0.08 |
| all (n 150) | released_mpc | yin_qoe | 108 [97.31, 118.2] | 1.62 |
| all (n 150) | released_mpc | vmaf_mean | 0.03722 [-0.2245, 0.1943] | 0.03 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.0005987 [-0.001308, -0.0001027] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 187.2 [131.9, 247.3] | 0.50 |
| hard (n 150) | released_bba | vmaf_mean | -1.448 [-2.241, -0.7243] | -0.30 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01036 [-0.01524, -0.006045] | 0.36 |
| hard (n 150) | released_mpc | yin_qoe | 111.2 [81.49, 140.3] | 0.61 |
| hard (n 150) | released_mpc | vmaf_mean | -2.395 [-3.392, -1.509] | -0.40 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006365 [-0.008517, -0.004403] | 0.50 |

Other metrics, ML mean (all / hard): stall_count 0 / 1.933; startup_s 1.016 / 4.025; switches 2.5 / 18.93; bitrate_kbps 5706 / 2618; p1203 4.457 / 3.435


Selected (max score among feasible; if none feasible, max score overall): k3; feasible: none
