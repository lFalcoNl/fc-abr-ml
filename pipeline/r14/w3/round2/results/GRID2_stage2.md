# Round 2 grid, stage 2 (dev-train, seeds [0, 1, 2, 3, 4])


## g8 (reference): score (min z over scored cells) -0.677; losing cells (CI wholly on the comparator's side): ['all/released_fugu/vmaf_mean', 'hard/released_fugu/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 50.35 [22.34, 82.64] | 0.27 |
| all (n 150) | dashjs_throughput | vmaf_mean | -0.0165 [-0.2015, 0.1285] | -0.02 |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 2.089e-05 [0, 6.266e-05] | -0.08 |
| all (n 150) | dashjs_bola | yin_qoe | 35.41 [12.34, 61.74] | 0.23 |
| all (n 150) | dashjs_bola | vmaf_mean | -0.01595 [-0.2062, 0.143] | -0.01 |
| all (n 150) | dashjs_bola | rebuffer_ratio | 2.089e-05 [0, 6.266e-05] | -0.08 |
| all (n 150) | released_robustmpc | yin_qoe | 343.5 [295.4, 397.3] | 1.05 |
| all (n 150) | released_robustmpc | vmaf_mean | 0.954 [0.5808, 1.329] | 0.41 |
| all (n 150) | released_robustmpc | rebuffer_ratio | 3.407e-06 [-5.244e-05, 6.266e-05] | -0.01 |
| all (n 150) | released_fugu | yin_qoe | 78.13 [68.59, 87.27] | 1.38 |
| all (n 150) | released_fugu | vmaf_mean | -0.1891 [-0.4448, -0.02815] | -0.14 |
| all (n 150) | released_fugu | rebuffer_ratio | -0.0004399 [-0.001007, -1.806e-05] | 0.15 |
| hard (n 150) | dashjs_throughput | yin_qoe | 471.1 [404.2, 539.2] | 1.15 |
| hard (n 150) | dashjs_throughput | vmaf_mean | 0.2283 [-0.4, 0.8004] | 0.06 |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.0004571 [-0.00114, 7.325e-05] | 0.12 |
| hard (n 150) | dashjs_bola | yin_qoe | 304.9 [254.4, 355.5] | 0.96 |
| hard (n 150) | dashjs_bola | vmaf_mean | -0.345 [-1.125, 0.3607] | -0.08 |
| hard (n 150) | dashjs_bola | rebuffer_ratio | -0.0001097 [-0.0003483, 7.149e-05] | 0.08 |
| hard (n 150) | released_robustmpc | yin_qoe | 405.7 [342.1, 471.3] | 0.99 |
| hard (n 150) | released_robustmpc | vmaf_mean | 0.7161 [-0.2959, 1.732] | 0.11 |
| hard (n 150) | released_robustmpc | rebuffer_ratio | -0.0003862 [-0.001049, 9.003e-05] | 0.10 |
| hard (n 150) | released_fugu | yin_qoe | 890.1 [159.8, 2324] | 0.10 |
| hard (n 150) | released_fugu | vmaf_mean | -3.921 [-4.876, -3.049] | -0.68 |
| hard (n 150) | released_fugu | rebuffer_ratio | -0.01037 [-0.0168, -0.00558] | 0.29 |

Descriptive (not scored):

| stratum | comparator | metric | ML-minus-comp mean [95% CI] | z |
|---|---|---|---|---|
| all (n 150) | released_bba | yin_qoe | 133.1 [123.7, 140.9] | 2.46 |
| all (n 150) | released_bba | vmaf_mean | 1.074 [0.8998, 1.197] | 1.11 |
| all (n 150) | released_bba | rebuffer_ratio | -5.487e-05 [-0.0002273, 6.266e-05] | 0.06 |
| all (n 150) | released_mpc | yin_qoe | 101 [90.83, 110.8] | 1.59 |
| all (n 150) | released_mpc | vmaf_mean | -0.0318 [-0.2936, 0.1299] | -0.02 |
| all (n 150) | released_mpc | rebuffer_ratio | -0.0005779 [-0.001258, -0.0001027] | 0.15 |
| hard (n 150) | released_bba | yin_qoe | 198.2 [144.8, 258] | 0.54 |
| hard (n 150) | released_bba | vmaf_mean | -2.197 [-2.982, -1.489] | -0.47 |
| hard (n 150) | released_bba | rebuffer_ratio | -0.01066 [-0.01547, -0.006335] | 0.37 |
| hard (n 150) | released_mpc | yin_qoe | 122.3 [93.77, 150.8] | 0.70 |
| hard (n 150) | released_mpc | vmaf_mean | -3.144 [-4.127, -2.277] | -0.54 |
| hard (n 150) | released_mpc | rebuffer_ratio | -0.006662 [-0.008903, -0.004664] | 0.50 |

Other metrics, ML mean (all / hard): stall_count 0.001333 / 1.868; startup_s 0.8443 / 2.623; switches 2.84 / 20.7; bitrate_kbps 5693 / 2570; p1203 4.451 / 3.371


## h2: score (min z over scored cells) -0.622; losing cells (CI wholly on the comparator's side): ['hard/released_fugu/vmaf_mean']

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


Selected (max score among feasible variants of the pool; if none feasible, max score overall): h2; feasible: none
