# R16 C4 kill check (r16_final_c15_rfB4_m0.2): PASS

Candidate r16_final_c15_rfB4_m0.2. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.81. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 363.5 | 18.60 | True |
| dashjs_throughput:rebuffer_ratio | 0.004272 | 13.51 | True |
| dashjs_throughput:vmaf_mean | 2.865 | 18.50 | True |
| dashjs_bola:yin_qoe_bitrate | 448.9 | 20.11 | True |
| dashjs_bola:vmaf_mean | 4.699 | 24.14 | True |
| robustmpc:yin_qoe_bitrate | 570.6 | 34.74 | True |
| robustmpc:rebuffer_ratio | 0.01886 | 23.44 | True |
| robustmpc:vmaf_mean | 1.892 | 20.90 | True |
| fugu:yin_qoe_bitrate | 602.6 | 4.81 | True |
| fugu:rebuffer_ratio | 0.03814 | 21.44 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.002951 | 10.86 | - |
| (fugu:vmaf_mean, descriptive) | -0.1842 | -2.87 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -128.2, 95% CI [-150.9, -106.1]
- vmaf_p5 vs fugu: ML advantage -2.457, 95% CI [-2.765, -2.162]
- ssim_db_mean vs fugu: ML advantage -0.0952, 95% CI [-0.1177, -0.07317]
- ssim_db_abs_change vs fugu: ML advantage -0.01978, 95% CI [-0.02879, -0.01044]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4024 | 3661 | 363.5 | [326.1, 402.1] | 19.54 | 18.6 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003004 | 0.007276 | 0.004272 | [0.003658, 0.004892] | 0.0003162 | 13.51 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.23 | 90.37 | 2.865 | [2.573, 3.179] | 0.1548 | 18.5 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4024 | 3576 | 448.9 | [405.7, 493.2] | 22.33 | 20.11 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.23 | 88.53 | 4.699 | [4.324, 5.085] | 0.1946 | 24.14 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4024 | 3454 | 570.6 | [538.6, 603.1] | 16.43 | 34.74 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003004 | 0.02187 | 0.01886 | [0.01731, 0.02044] | 0.0008049 | 23.44 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.23 | 91.34 | 1.892 | [1.718, 2.071] | 0.09055 | 20.9 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4024 | 3422 | 602.6 | [394.8, 876.9] | 125.4 | 4.807 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003004 | 0.04114 | 0.03814 | [0.03473, 0.04175] | 0.001779 | 21.44 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003004 | 0.005955 | 0.002951 | [0.002417, 0.003488] | 0.0002717 | 10.86 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.23 | 93.42 | -0.1842 | [-0.3139, -0.06434] | 0.06412 | -2.872 | 0.99920 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 363.5 [326.1, 402.1] | 35.19 [-5.744, 82.49] | 691.8 [642.3, 744.3] | n/a | 9.928 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.004272 [0.003658, 0.004892] | 0.0003363 [0.0001841, 0.0005159] | 0.008208 [0.007086, 0.009374] | n/a | 15.38 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.865 [2.573, 3.179] | 0.3154 [0.04891, 0.6606] | 5.414 [4.98, 5.862] | n/a | 2.865 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 448.9 [405.7, 493.2] | 74.26 [28.15, 126.5] | 823.6 [766.7, 882.5] | n/a | 12.55 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.699 [4.324, 5.085] | 0.6855 [0.371, 1.071] | 8.713 [8.224, 9.218] | n/a | 4.699 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 570.6 [538.6, 603.1] | 234.3 [206.1, 264.5] | 906.9 [864.2, 950] | n/a | 16.52 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01886 [0.01731, 0.02044] | 0.001033 [0.0006375, 0.001482] | 0.03669 [0.03434, 0.0391] | n/a | 67.91 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.892 [1.718, 2.071] | 0.0865 [0.01878, 0.1623] | 3.698 [3.429, 3.975] | n/a | 1.892 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 602.6 [394.8, 876.9] | 60.27 [42.61, 77.43] | 1145 [729.9, 1679] | n/a | 17.61 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03814 [0.03473, 0.04175] | 0.001477 [0.000932, 0.002107] | 0.07479 [0.06961, 0.0805] | n/a | 137.3 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 35.19 [-5.744, 82.49] | 0.0003363 [0.0001841, 0.0005159] | 0.3154 [0.04891, 0.6606] | 74.26 [28.15, 126.5] | 0.6855 [0.371, 1.071] | 234.3 [206.1, 264.5] | 0.001033 [0.0006375, 0.001482] | 0.0865 [0.01878, 0.1623] | 60.27 [42.61, 77.43] | 0.001477 [0.000932, 0.002107] |
| slow | 600 | 691.8 [642.3, 744.3] | 0.008208 [0.007086, 0.009374] | 5.414 [4.98, 5.862] | 823.6 [766.7, 882.5] | 8.713 [8.224, 9.218] | 906.9 [864.2, 950] | 0.03669 [0.03434, 0.0391] | 3.698 [3.429, 3.975] | 1145 [729.9, 1679] | 0.07479 [0.06961, 0.0805] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4024 [3918, 4133] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 363.5 [326.1, 402.1] | 448.9 [405.7, 493.2] | 570.6 [538.6, 603.1] | 602.6 [394.8, 876.9] |
| rebuffer_ratio (lower better) | 0.003004 [0.001817, 0.004425] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.004272 [0.003658, 0.004892] | 0.002951 [0.002417, 0.003488] | 0.01886 [0.01731, 0.02044] | 0.03814 [0.03473, 0.04175] |
| vmaf_mean | 93.23 [92.78, 93.67] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 2.865 [2.573, 3.179] | 4.699 [4.324, 5.085] | 1.892 [1.718, 2.071] | -0.1842 [-0.3139, -0.06434] |
| p1203_o46 | 4.105 [4.07, 4.14] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.3791 [0.3509, 0.407] | 0.4497 [0.4166, 0.4825] | 0.5022 [0.471, 0.5338] | 0.5917 [0.5526, 0.6305] |
| stall_count (lower better) | 0.2817 [0.1663, 0.4279] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.6975 [0.6254, 0.7712] | 0.5067 [0.4537, 0.5592] | 1.55 [1.435, 1.667] | 3.668 [3.421, 3.912] |
| stall_duration_s (lower better) | 0.379 [0.2097, 0.585] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.454 [0.3836, 0.5251] | 0.3065 [0.2449, 0.369] | 2.049 [1.87, 2.23] | 7.937 [4.471, 12.59] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4201 [4101, 4301] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 268.5 [234.7, 303.5] | 338.8 [301.9, 376.9] | 234 [210.6, 257.7] | -128.2 [-150.9, -106.1] |
| switch_count (lower better) | 4.676 [4.439, 4.919] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 1.487 [1.22, 1.75] | 3.147 [2.774, 3.514] | 7.928 [7.597, 8.258] | 8.413 [8.038, 8.786] |
| switch_magnitude_rungs (lower better) | 7.367 [7.133, 7.609] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 4.384 [3.939, 4.827] | 8.094 [7.384, 8.79] | 10.04 [9.627, 10.46] | 10.81 [10.26, 11.37] |
| switch_magnitude_kbps (lower better) | 6688 [6503, 6873] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 3637 [3240, 4039] | 4884 [4407, 5363] | 1.048e+04 [1.005e+04, 1.092e+04] | 1.265e+04 [1.202e+04, 1.33e+04] |
| yin_qoe_vmaf | 88.92 [87.96, 89.79] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 4.66 [4.242, 5.102] | 7.456 [6.895, 8.04] | 6.763 [6.258, 7.274] | 16.02 [9.115, 25.26] |
| worst_stall_s (lower better) | 0.1335 [0.09434, 0.1771] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.2947 [0.2519, 0.3395] | 0.2532 [0.2095, 0.298] | 1.23 [1.116, 1.349] | 1.868 [1.536, 2.274] |
| worst_segment_vmaf | 63.07 [62.4, 63.71] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 6.895 [6.121, 7.662] | 19.29 [18.06, 20.53] | 5.349 [4.732, 5.979] | -0.09287 [-0.3559, 0.164] |
| vmaf_p5 | 84.14 [83.2, 85.05] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 5.666 [4.891, 6.46] | 16.2 [15.06, 17.32] | 3.988 [3.412, 4.594] | -2.457 [-2.765, -2.162] |
| worst_segment_bitrate_kbps | 553.5 [546.1, 560.8] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 93.04 [84.23, 102] | 198 [185.3, 210.5] | 87.03 [78.36, 95.85] | 5.244 [2.044, 8.569] |
| worst_switch_step_rungs (lower better) | 3.228 [3.154, 3.301] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 0.9062 [0.8429, 0.9683] | 1.426 [1.339, 1.512] | 0.6238 [0.5667, 0.6821] | 0.8638 [0.8087, 0.9192] |
| redownload_bytes (lower better) | 3.654e+05 [3.468e+05, 3.846e+05] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | 2.917e+06 [2.676e+06, 3.154e+06] | 3.119e+06 [2.866e+06, 3.371e+06] | 3.913e+06 [3.668e+06, 4.166e+06] | 1.989e+06 [1.819e+06, 2.159e+06] |
| total_bytes (lower better) | 5.295e+07 [5.169e+07, 5.422e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | 8.936e+05 [5.024e+05, 1.269e+06] | -1.456e+05 [-5.472e+05, 2.349e+05] | 2.261e+06 [1.941e+06, 2.588e+06] | 4.727e+06 [4.333e+06, 5.133e+06] |
| ssim_db_mean | 18.95 [18.86, 19.05] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.4045 [0.3612, 0.4503] | 0.6003 [0.5473, 0.6555] | 0.3099 [0.2832, 0.3367] | -0.0952 [-0.1177, -0.07317] |
| ssim_db_abs_change (lower better) | 0.6947 [0.6878, 0.7018] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1493 [0.1377, 0.1609] | 0.2504 [0.232, 0.2686] | 0.01644 [0.008127, 0.02477] | -0.01978 [-0.02879, -0.01044] |
| puffer_objective | 18.12 [17.97, 18.26] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.7324 [0.668, 0.7994] | 0.9683 [0.8904, 1.049] | 1.146 [1.055, 1.237] | 3.06 [1.678, 4.914] |
| ssim_db_switch_part (lower better) | 0.1773 [0.1722, 0.1827] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.1404 [0.128, 0.1526] | 0.2617 [0.2408, 0.2823] | 0.1548 [0.1458, 0.1639] | 0.1521 [0.1406, 0.1639] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0 [0, 0] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.831 (ub 2.17) | 1.355 (ub 1.507) | 6.479 (ub 6.904) | 11.63 (ub 12.65) |
| stall_duration_s_p99 | 8.099 [3.831, 17.41] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | 2.924 (ub 6.233) | -1.428 (ub 2.381) | 7.911 (ub 18.55) | 28.5 (ub 47.94) |
| stall_duration_s_max | 65.21 [34.51, 65.21] | 77.32 [39.91, 77.32] | 75.79 [39.9, 75.79] | 62.2 [36.46, 62.2] | 1729 [287.5, 1729] | 12.11 (ub 12.11) | 10.58 (ub 10.58) | -3.008 (ub -0.2914) | 1663 (ub 1684) |
| startup_time_s_p90 | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 0 (ub 0.0147) | 0 (ub 0.0147) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.138 [4.553, 10.53] | 5.69 [4.405, 7.137] | 5.69 [4.405, 7.137] | 6.138 [4.553, 10.53] | 6.138 [4.553, 10.53] | -0.4478 (ub 0.5756) | -0.4478 (ub 0.5756) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.89 [12.93, 22.89] | 14.91 [8.692, 14.91] | 14.91 [8.692, 14.91] | 22.89 [12.93, 22.89] | 22.89 [12.93, 22.89] | -7.978 (ub 0) | -7.978 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 363.5 [326.1, 402.1], p 0.0001 | 448.9 [405.7, 493.2], p 0.0001 | 570.6 [538.6, 603.1], p 0.0001 | 602.6 [394.8, 876.9], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 509 [461.4, 557.7], p 0.0001 | 644.2 [587.2, 702.2], p 0.0001 | 989.9 [945.8, 1035], p 0.0001 | 1109 [893.5, 1395], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 388.4 [349, 428.7], p 0.0001 | 464.9 [420.3, 511.1], p 0.0001 | 693.5 [653.4, 733], p 0.0001 | 1079 [663.3, 1631], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 301.7 [269.4, 334.9], p 0.0001 | 369.5 [332.9, 407.3], p 0.0001 | 473.1 [444.3, 501.9], p 0.0001 | 535.8 [327.5, 809.9], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
