# Round 3 grid, stage 2 (dev-train, seeds [0, 1, 2, 3, 4])


## h2 (reference): score (min z over scored cells) -0.622; losing cells: ['hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 54.78 [25.91, 87.79] | 0.28 |
| all (n 150) | dashjs_throughput | vmaf_mean | 0.03754 [-0.132, 0.1797] | 0.04 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 4.079e-05 [0, 0.0001202] | -0.09 |
| all (n 150) | dashjs_bola | yin_qoe | 39.83 [16.07, 67.4] | 0.24 |
| all (n 150) | dashjs_bola | vmaf_mean | 0.03809 [-0.1329, 0.1946] | 0.04 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 4.079e-05 [0, 0.0001202] | -0.09 |
| all (n 150) | released_robustmpc | yin_qoe | 347.9 [298.9, 403.4] | 1.05 |
| all (n 150) | released_robustmpc | vmaf_mean | 1.008 [0.6344, 1.392] | 0.43 |
| all (n 150) | released_robustmpc | rebuffer_ratio | 2.331e-05 [-4.581e-05, 0.0001157] | -0.05 |
| all (n 150) | released_fugu | yin_qoe | 82.55 [74.88, 90.84] | 1.68 |
| all (n 150) | released_fugu | vmaf_mean | -0.135 [-0.365, 0.004839] | -0.11 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.00042 [-0.0009585, -1.806e-05] | 0.15 |
| hard (n 150) | dashjs_throughput | yin_qoe | 467.3 [400.2, 535.4] | 1.13 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 0.6311 [0.02468, 1.182] | 0.17 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.0002487 [-0.0009864, 0.0003778] | 0.06 |
| hard (n 150) | dashjs_bola | yin_qoe | 301.1 [251, 351.9] | 0.95 |
| hard (n 150) | dashjs_bola | vmaf_mean | 0.05784 [-0.7074, 0.7469] | 0.01 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | 9.873e-05 [-0.0001178, 0.0003554] | -0.07 |
| hard (n 150) | released_robustmpc | yin_qoe | 401.9 [337.1, 468.1] | 0.96 |
| hard (n 150) | released_robustmpc | vmaf_mean | 1.119 [0.1165, 2.119] | 0.18 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -0.0001779 [-0.0009081, 0.0004393] | 0.04 |
| hard (n 150) | released_fugu | yin_qoe | 886.3 [156.1, 2322] | 0.10 |
| hard (n 150) | released_fugu | vmaf_mean | -3.518 [-4.453, -2.668] | -0.62 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01016 [-0.01657, -0.005405] | 0.28 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 137.5 [128.6, 145.1] | 2.64 |
| all (n 150) | released_bba | vmaf_mean | 1.128 [0.9756, 1.232] | 1.35 |
| all (n 150) | released_bba | rebuffer_ratio | -3.496e-05 [-0.0002259, 0.000118] | 0.03 |
| all (n 150) | released_mpc | yin_qoe | 105.4 [95.73, 114.8] | 1.73 |
| all (n 150) | released_mpc | vmaf_mean | 0.02224 [-0.2186, 0.1688] | 0.02 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.000558 [-0.001217, -9.618e-05] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 194.4 [140.3, 255.2] | 0.53 |
| hard (n 150) | released_bba | vmaf_mean | -1.794 [-2.539, -1.1] | -0.40 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01045 [-0.01532, -0.006149] | 0.36 |
| hard (n 150) | released_mpc | yin_qoe | 118.5 [89.15, 147.1] | 0.66 |
| hard (n 150) | released_mpc | vmaf_mean | -2.741 [-3.693, -1.905] | -0.48 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006454 [-0.008582, -0.004521] | 0.51 |

Other metrics, ML mean (all / hard): stall_count 0.004 / 1.903; startup_s 0.9365 / 3.185; switches 2.576 / 19.64; bitrate_kbps 5701 / 2602; p1203 4.453 / 3.412


## k3: score (min z over scored cells) -0.498; losing cells: ['hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 57.98 [29.76, 90.05] | 0.31 |
| all (n 150) | dashjs_throughput | vmaf_mean | 0.1386 [0.05023, 0.2457] | 0.22 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 1.346e-05 [0, 3.727e-05] | -0.10 |
| all (n 150) | dashjs_bola | yin_qoe | 43.04 [19.7, 70.12] | 0.27 |
| all (n 150) | dashjs_bola | vmaf_mean | 0.1391 [0.04087, 0.2627] | 0.20 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 1.346e-05 [0, 3.727e-05] | -0.10 |
| all (n 150) | released_robustmpc | yin_qoe | 351.1 [302.1, 406.7] | 1.06 |
| all (n 150) | released_robustmpc | vmaf_mean | 1.109 [0.802, 1.463] | 0.53 |
| all (n 150) | released_robustmpc | rebuffer_ratio | -4.021e-06 [-4.311e-05, 3.105e-05] | 0.02 |
| all (n 150) | released_fugu | yin_qoe | 85.76 [77.95, 94.12] | 1.72 |
| all (n 150) | released_fugu | vmaf_mean | -0.034 [-0.1162, 0.02996] | -0.07 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.0004473 [-0.001035, -1.806e-05] | 0.14 |
| hard (n 150) | dashjs_throughput | yin_qoe | 490.6 [427.7, 556.8] | 1.25 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 2.73 [2.333, 3.129] | 1.07 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -6.451e-06 [-0.0008199, 0.000792] | 0.00 |
| hard (n 150) | dashjs_bola | yin_qoe | 324.5 [276.7, 373] | 1.08 |
| hard (n 150) | dashjs_bola | vmaf_mean | 2.156 [1.762, 2.567] | 0.86 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | 0.000341 [-1.063e-05, 0.0008313] | -0.13 |
| hard (n 150) | released_robustmpc | yin_qoe | 425.2 [362, 489.8] | 1.05 |
| hard (n 150) | released_robustmpc | vmaf_mean | 3.218 [2.469, 4.005] | 0.67 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | 6.443e-05 [-0.0007285, 0.0008361] | -0.01 |
| hard (n 150) | released_fugu | yin_qoe | 909.6 [180.9, 2342] | 0.11 |
| hard (n 150) | released_fugu | vmaf_mean | -1.419 [-1.891, -0.9994] | -0.50 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.009919 [-0.01614, -0.005305] | 0.28 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 140.7 [130.3, 149.6] | 2.28 |
| all (n 150) | released_bba | vmaf_mean | 1.229 [1.171, 1.278] | 3.65 |
| all (n 150) | released_bba | rebuffer_ratio | -6.23e-05 [-0.0002273, 3.416e-05] | 0.07 |
| all (n 150) | released_mpc | yin_qoe | 108.7 [98.19, 118.4] | 1.68 |
| all (n 150) | released_mpc | vmaf_mean | 0.1233 [0.03177, 0.1963] | 0.24 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.0005853 [-0.001275, -0.0001027] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 217.7 [165.8, 276.6] | 0.61 |
| hard (n 150) | released_bba | vmaf_mean | 0.3045 [-0.05192, 0.6218] | 0.15 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01021 [-0.01495, -0.006067] | 0.37 |
| hard (n 150) | released_mpc | yin_qoe | 141.8 [116, 167] | 0.90 |
| hard (n 150) | released_mpc | vmaf_mean | -0.6422 [-1.048, -0.2752] | -0.26 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006212 [-0.008312, -0.00432] | 0.50 |

Other metrics, ML mean (all / hard): stall_count 0.005333 / 1.896; startup_s 1.021 / 3.993; switches 2.303 / 18.55; bitrate_kbps 5705 / 2624; p1203 4.457 / 3.522


Selected (max score among feasible; if none feasible, max score overall): k3; feasible: none
