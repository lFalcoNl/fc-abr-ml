# R15 SEL development gate (ho_n3cb3; SEL rows, results_standin dir): PASS  [title corrected; content unchanged]

Candidate ho_n3cb3. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git 6f48192f (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.34. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 359.1 | 17.84 | True |
| dashjs_throughput:rebuffer_ratio | 0.002726 | 7.06 | True |
| dashjs_throughput:vmaf_mean | 2.997 | 18.63 | True |
| dashjs_bola:yin_qoe_bitrate | 437.3 | 18.99 | True |
| dashjs_bola:vmaf_mean | 4.676 | 23.89 | True |
| robustmpc:yin_qoe_bitrate | 576.7 | 34.78 | True |
| robustmpc:rebuffer_ratio | 0.0174 | 20.04 | True |
| robustmpc:vmaf_mean | 2.066 | 20.28 | True |
| fugu:yin_qoe_bitrate | 579.5 | 4.34 | True |
| fugu:rebuffer_ratio | 0.03573 | 21.31 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001224 | 3.16 | - |
| (fugu:vmaf_mean, descriptive) | 0.04009 | 0.63 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -116.4, 95% CI [-139.2, -93.88]
- vmaf_p5 vs fugu: ML advantage -1.433, 95% CI [-1.736, -1.132]
- ssim_db_mean vs fugu: ML advantage -0.06953, 95% CI [-0.09157, -0.04757]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.00 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4046 | 3687 | 359.1 | [320.7, 399.3] | 20.13 | 17.84 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003637 | 0.006363 | 0.002726 | [0.001952, 0.003467] | 0.0003863 | 7.056 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.46 | 90.46 | 2.997 | [2.687, 3.318] | 0.1609 | 18.63 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4046 | 3609 | 437.3 | [392.4, 482.9] | 23.03 | 18.99 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.46 | 88.78 | 4.676 | [4.301, 5.064] | 0.1957 | 23.89 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4046 | 3469 | 576.7 | [543.7, 609.9] | 16.58 | 34.78 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003637 | 0.02104 | 0.0174 | [0.01569, 0.01915] | 0.0008684 | 20.04 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.46 | 91.39 | 2.066 | [1.867, 2.268] | 0.1019 | 20.28 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4046 | 3467 | 579.5 | [374.5, 884.6] | 133.5 | 4.341 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003637 | 0.03937 | 0.03573 | [0.03251, 0.03911] | 0.001677 | 21.31 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003637 | 0.004861 | 0.001224 | [0.000434, 0.001955] | 0.0003869 | 3.163 | 0.00220 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.46 | 93.42 | 0.04009 | [-0.0908, 0.1589] | 0.0641 | 0.6254 | 0.26097 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 359.1 [320.7, 399.3] | 34.01 [-8.791, 84.16] | 684.3 [631.9, 738] | n/a | 9.741 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002726 [0.001952, 0.003467] | 0.0002403 [0.0001283, 0.0003746] | 0.005211 [0.003717, 0.006682] | n/a | 9.812 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.997 [2.687, 3.318] | 0.3269 [0.04851, 0.6867] | 5.666 [5.209, 6.122] | n/a | 2.997 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 437.3 [392.4, 482.9] | 50.85 [3.899, 105.4] | 823.8 [764, 884.8] | n/a | 12.12 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.676 [4.301, 5.064] | 0.5618 [0.2553, 0.9421] | 8.789 [8.296, 9.287] | n/a | 4.676 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 576.7 [543.7, 609.9] | 233.4 [206.2, 263.1] | 920 [875.8, 964.2] | n/a | 16.62 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0174 [0.01569, 0.01915] | 0.001253 [0.0006718, 0.001956] | 0.03355 [0.03074, 0.03643] | n/a | 62.65 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.066 [1.867, 2.268] | 0.04601 [-0.009354, 0.1089] | 4.087 [3.763, 4.416] | n/a | 2.066 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 579.5 [374.5, 884.6] | 58.8 [39.55, 77.38] | 1100 [693.6, 1682] | n/a | 16.72 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03573 [0.03251, 0.03911] | 0.001157 [0.0006125, 0.001806] | 0.07031 [0.06544, 0.07569] | n/a | 128.6 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 34.01 [-8.791, 84.16] | 0.0002403 [0.0001283, 0.0003746] | 0.3269 [0.04851, 0.6867] | 50.85 [3.899, 105.4] | 0.5618 [0.2553, 0.9421] | 233.4 [206.2, 263.1] | 0.001253 [0.0006718, 0.001956] | 0.04601 [-0.009354, 0.1089] | 58.8 [39.55, 77.38] | 0.001157 [0.0006125, 0.001806] |
| slow | 600 | 684.3 [631.9, 738] | 0.005211 [0.003717, 0.006682] | 5.666 [5.209, 6.122] | 823.8 [764, 884.8] | 8.789 [8.296, 9.287] | 920 [875.8, 964.2] | 0.03355 [0.03074, 0.03643] | 4.087 [3.763, 4.416] | 1100 [693.6, 1682] | 0.07031 [0.06544, 0.07569] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4046 [3940, 4154] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 359.1 [320.7, 399.3] | 437.3 [392.4, 482.9] | 576.7 [543.7, 609.9] | 579.5 [374.5, 884.6] |
| rebuffer_ratio (lower better) | 0.003637 [0.002351, 0.005137] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002726 [0.001952, 0.003467] | 0.001224 [0.000434, 0.001955] | 0.0174 [0.01569, 0.01915] | 0.03573 [0.03251, 0.03911] |
| vmaf_mean | 93.46 [93.02, 93.87] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.997 [2.687, 3.318] | 4.676 [4.301, 5.064] | 2.066 [1.867, 2.268] | 0.04009 [-0.0908, 0.1589] |
| p1203_o46 | 4.112 [4.076, 4.147] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.354 [0.3256, 0.3827] | 0.4304 [0.3962, 0.4655] | 0.4881 [0.4565, 0.5194] | 0.564 [0.5252, 0.6034] |
| stall_count (lower better) | 0.3579 [0.2375, 0.5075] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4788 [0.4083, 0.5498] | 0.3054 [0.245, 0.3635] | 1.31 [1.199, 1.423] | 3.347 [3.112, 3.583] |
| stall_duration_s (lower better) | 0.4519 [0.2725, 0.6667] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2876 [0.1934, 0.3771] | 0.1183 [0.01829, 0.2101] | 1.894 [1.699, 2.097] | 7.306 [3.914, 12.4] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4220 [4120, 4320] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 271 [237, 306.6] | 335.5 [297.3, 374.5] | 243.8 [220.4, 267.3] | -116.4 [-139.2, -93.88] |
| switch_count (lower better) | 4.37 [4.16, 4.583] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.686 [1.422, 1.948] | 3.306 [2.942, 3.67] | 8.086 [7.743, 8.426] | 8.764 [8.361, 9.16] |
| switch_magnitude_rungs (lower better) | 6.984 [6.787, 7.188] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.673 [4.213, 5.143] | 8.446 [7.721, 9.179] | 10.29 [9.855, 10.71] | 11.16 [10.6, 11.73] |
| switch_magnitude_kbps (lower better) | 6496 [6326, 6668] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3781 [3377, 4198] | 5006 [4524, 5484] | 1.071e+04 [1.027e+04, 1.117e+04] | 1.278e+04 [1.215e+04, 1.342e+04] |
| yin_qoe_vmaf | 89.23 [88.27, 90.09] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.549 [4.113, 5.001] | 7.193 [6.626, 7.776] | 6.72 [6.186, 7.265] | 15.11 [8.365, 25.22] |
| worst_stall_s (lower better) | 0.1689 [0.123, 0.2208] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.2134 [0.1633, 0.2651] | 0.1321 [0.0832, 0.1797] | 1.157 [1.028, 1.299] | 1.7 [1.393, 2.091] |
| worst_segment_vmaf | 63.89 [63.31, 64.43] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.327 [6.537, 8.129] | 19.76 [18.52, 20.99] | 5.849 [5.18, 6.518] | 0.5532 [0.303, 0.7886] |
| vmaf_p5 | 85.29 [84.45, 86.1] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 6.539 [5.741, 7.364] | 16.55 [15.39, 17.69] | 5.016 [4.366, 5.674] | -1.433 [-1.736, -1.132] |
| worst_segment_bitrate_kbps | 561.7 [554.9, 568.3] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 95.09 [85.84, 104.5] | 200.3 [187.9, 213.1] | 93 [83.55, 102.3] | 11.96 [8.71, 15.36] |
| worst_switch_step_rungs (lower better) | 3.208 [3.134, 3.282] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.9258 [0.8648, 0.9869] | 1.454 [1.369, 1.539] | 0.635 [0.5765, 0.695] | 0.8917 [0.8396, 0.9444] |
| redownload_bytes (lower better) | 3.506e+05 [3.325e+05, 3.689e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.898e+06 [2.651e+06, 3.145e+06] | 3.048e+06 [2.792e+06, 3.3e+06] | 4.071e+06 [3.809e+06, 4.335e+06] | 2.067e+06 [1.889e+06, 2.242e+06] |
| total_bytes (lower better) | 5.315e+07 [5.189e+07, 5.441e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 8.409e+05 [4.343e+05, 1.236e+06] | -1.275e+05 [-5.335e+05, 2.601e+05] | 2.33e+06 [1.99e+06, 2.672e+06] | 4.721e+06 [4.316e+06, 5.133e+06] |
| ssim_db_mean | 18.98 [18.89, 19.07] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.418 [0.3741, 0.4644] | 0.5973 [0.543, 0.6526] | 0.3314 [0.3031, 0.3598] | -0.06953 [-0.09157, -0.04757] |
| ssim_db_abs_change (lower better) | 0.679 [0.673, 0.6852] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1633 [0.1506, 0.176] | 0.2702 [0.2506, 0.2896] | 0.03876 [0.02938, 0.04805] | -0.003732 [-0.01289, 0.005543] |
| puffer_objective | 18.13 [17.98, 18.28] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.6931 [0.6253, 0.7629] | 0.9094 [0.8272, 0.9927] | 1.127 [1.03, 1.226] | 2.849 [1.498, 4.88] |
| ssim_db_switch_part (lower better) | 0.1598 [0.1564, 0.1634] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1555 [0.1429, 0.1685] | 0.2821 [0.2608, 0.3035] | 0.1748 [0.1654, 0.1843] | 0.1692 [0.1575, 0.1812] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1308 [0.03303, 0.2721] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.342 (ub 1.53) | 0.8788 (ub 0.9854) | 6.512 (ub 7.199) | 11.6 (ub 12.25) |
| stall_duration_s_p99 | 9.395 [4.362, 30.49] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 0.6711 (ub 4.584) | -2.813 (ub 1.455) | 8.892 (ub 14.57) | 25.4 (ub 40.46) |
| stall_duration_s_max | 62.69 [33.61, 62.69] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 13.99 (ub 13.99) | 11.75 (ub 11.75) | 22.74 (ub 22.74) | 2119 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 359.1 [320.7, 399.3], p 0.0001 | 437.3 [392.4, 482.9], p 0.0001 | 576.7 [543.7, 609.9], p 0.0001 | 579.5 [374.5, 884.6], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 510.4 [461.2, 560.4], p 0.0001 | 637.6 [577.4, 696.8], p 0.0001 | 1005 [959.6, 1051], p 0.0001 | 1091 [875.7, 1405], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 374.1 [333.8, 416], p 0.0001 | 442.1 [395, 489.5], p 0.0001 | 690.4 [649.3, 731.6], p 0.0001 | 1018 [611.2, 1629], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 294.6 [261.5, 329.1], p 0.0001 | 356.9 [318.5, 395.8], p 0.0001 | 473.5 [444.3, 502.6], p 0.0001 | 510.1 [306.1, 816], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
