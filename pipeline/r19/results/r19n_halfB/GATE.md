# R19 simulator development check (r19n, none_j0, 2000 windows): PASS

Candidate R19_r19n_none_j0_halfB. 2000 windows, 1883 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.69. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 334.7 | 21.97 | True |
| dashjs_throughput:rebuffer_ratio | 0.001156 | 3.69 | True |
| dashjs_throughput:vmaf_mean | 2.87 | 25.97 | True |
| dashjs_bola:yin_qoe_bitrate | 389.1 | 23.26 | True |
| dashjs_bola:vmaf_mean | 4.135 | 30.71 | True |
| robustmpc:yin_qoe_bitrate | 600.9 | 44.49 | True |
| robustmpc:rebuffer_ratio | 0.01958 | 25.62 | True |
| robustmpc:vmaf_mean | 2.289 | 25.73 | True |
| fugu:yin_qoe_bitrate | 561.1 | 10.02 | True |
| fugu:rebuffer_ratio | 0.03462 | 28.53 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0002885 | 1.00 | - |
| (fugu:vmaf_mean, descriptive) | 0.4649 | 8.95 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -27.35, 95% CI [-46.43, -8.528]
- total_bytes vs dashjs_bola: ML advantage -3.997e+05, 95% CI [-6.792e+05, -1.263e+05]
- ssim_db_abs_change vs fugu: ML advantage -0.01347, 95% CI [-0.02018, -0.006628]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.00 | 0.01 | 0.01 | 0.02 | 0.20 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

2000 windows, 1883 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4007 | 3673 | 334.7 | [305.4, 365] | 15.24 | 21.97 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004153 | 0.005309 | 0.001156 | [0.0005233, 0.001748] | 0.0003135 | 3.687 | 0.00050 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.89 | 90.02 | 2.87 | [2.658, 3.093] | 0.1105 | 25.97 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4007 | 3618 | 389.1 | [357.1, 422.4] | 16.73 | 23.26 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.89 | 88.76 | 4.135 | [3.876, 4.404] | 0.1346 | 30.71 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4007 | 3406 | 600.9 | [575, 627.3] | 13.51 | 44.49 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004153 | 0.02373 | 0.01958 | [0.01811, 0.02113] | 0.0007643 | 25.62 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.89 | 90.6 | 2.289 | [2.117, 2.471] | 0.08897 | 25.73 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4007 | 3446 | 561.1 | [464, 679.9] | 56.02 | 10.02 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004153 | 0.03878 | 0.03462 | [0.03229, 0.03706] | 0.001214 | 28.53 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004153 | 0.004442 | 0.0002885 | [-0.0003, 0.0008434] | 0.0002886 | 0.9997 | 0.15888 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.89 | 92.43 | 0.4649 | [0.3632, 0.5661] | 0.05196 | 8.948 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 334.7 [305.4, 365] | 47.96 [23.16, 75.42] | 617 [572.2, 664] | n/a | 9.114 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001156 [0.0005233, 0.001748] | 0.0001245 [5.091e-05, 0.0002224] | 0.00217 [0.0009457, 0.00335] | n/a | 4.16 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.87 [2.658, 3.093] | 0.1969 [0.09024, 0.3261] | 5.501 [5.168, 5.846] | n/a | 2.87 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 389.1 [357.1, 422.4] | 69.17 [40.54, 100.3] | 704 [655.9, 753.8] | n/a | 10.75 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.135 [3.876, 4.404] | 0.4022 [0.2652, 0.5575] | 7.809 [7.43, 8.185] | n/a | 4.135 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 600.9 [575, 627.3] | 246.3 [228.7, 264.9] | 949.9 [912.8, 987.1] | n/a | 17.64 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01958 [0.01811, 0.02113] | 0.0004777 [0.0002763, 0.0007048] | 0.03838 [0.03602, 0.04082] | n/a | 70.49 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.289 [2.117, 2.471] | 0.1311 [0.09145, 0.1757] | 4.413 [4.13, 4.699] | n/a | 2.289 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 561.1 [464, 679.9] | 126.9 [114.4, 139.4] | 988.4 [799.2, 1229] | n/a | 16.28 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03462 [0.03229, 0.03706] | 0.0006671 [0.0003302, 0.001064] | 0.06804 [0.0646, 0.07177] | n/a | 124.6 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 992 | 47.96 [23.16, 75.42] | 0.0001245 [5.091e-05, 0.0002224] | 0.1969 [0.09024, 0.3261] | 69.17 [40.54, 100.3] | 0.4022 [0.2652, 0.5575] | 246.3 [228.7, 264.9] | 0.0004777 [0.0002763, 0.0007048] | 0.1311 [0.09145, 0.1757] | 126.9 [114.4, 139.4] | 0.0006671 [0.0003302, 0.001064] |
| slow | 1008 | 617 [572.2, 664] | 0.00217 [0.0009457, 0.00335] | 5.501 [5.168, 5.846] | 704 [655.9, 753.8] | 7.809 [7.43, 8.185] | 949.9 [912.8, 987.1] | 0.03838 [0.03602, 0.04082] | 4.413 [4.13, 4.699] | 988.4 [799.2, 1229] | 0.06804 [0.0646, 0.07177] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4007 [3914, 4101] | 3673 [3568, 3778] | 3618 [3513, 3724] | 3406 [3299, 3512] | 3446 [3273, 3606] | 334.7 [305.4, 365] | 389.1 [357.1, 422.4] | 600.9 [575, 627.3] | 561.1 [464, 679.9] |
| rebuffer_ratio (lower better) | 0.004153 [0.003037, 0.0054] | 0.005309 [0.004161, 0.006594] | 0.004442 [0.00337, 0.005637] | 0.02373 [0.02183, 0.02572] | 0.03878 [0.03575, 0.04203] | 0.001156 [0.0005233, 0.001748] | 0.0002885 [-0.0003, 0.0008434] | 0.01958 [0.01811, 0.02113] | 0.03462 [0.03229, 0.03706] |
| vmaf_mean | 92.89 [92.51, 93.25] | 90.02 [89.48, 90.53] | 88.76 [88.2, 89.29] | 90.6 [90.1, 91.09] | 92.43 [92.01, 92.82] | 2.87 [2.658, 3.093] | 4.135 [3.876, 4.404] | 2.289 [2.117, 2.471] | 0.4649 [0.3632, 0.5661] |
| p1203_o46 | 4.046 [4.012, 4.078] | 3.759 [3.718, 3.799] | 3.706 [3.664, 3.748] | 3.575 [3.528, 3.619] | 3.502 [3.45, 3.553] | 0.2871 [0.2666, 0.3079] | 0.3398 [0.3163, 0.3637] | 0.4712 [0.4453, 0.4974] | 0.5441 [0.5123, 0.577] |
| stall_count (lower better) | 0.4625 [0.3504, 0.584] | 0.7085 [0.6039, 0.8241] | 0.576 [0.4788, 0.6853] | 1.873 [1.737, 2.016] | 3.686 [3.468, 3.91] | 0.246 [0.1718, 0.3164] | 0.1135 [0.04502, 0.177] | 1.411 [1.304, 1.516] | 3.223 [3.037, 3.409] |
| stall_duration_s (lower better) | 0.5372 [0.3584, 0.7471] | 0.6636 [0.4722, 0.8891] | 0.561 [0.3783, 0.7717] | 2.696 [2.433, 2.974] | 6.381 [4.667, 8.495] | 0.1263 [0.04594, 0.202] | 0.0238 [-0.04767, 0.09029] | 2.159 [1.986, 2.34] | 5.844 [4.284, 7.779] |
| startup_time_s (lower better) | 0.6335 [0.5718, 0.7023] | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.6335 [0.5718, 0.7023] | 0.6335 [0.5718, 0.7023] | -0.04416 [-0.07503, -0.01907] | -0.04416 [-0.07503, -0.01907] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4185 [4096, 4273] | 3909 [3809, 4007] | 3867 [3769, 3965] | 3917 [3823, 4011] | 4212 [4119, 4302] | 276.1 [250.5, 302.9] | 317.5 [289.5, 345.8] | 267.7 [248.9, 286.7] | -27.35 [-46.43, -8.528] |
| switch_count (lower better) | 4.09 [3.912, 4.27] | 5.519 [5.264, 5.772] | 6.757 [6.419, 7.094] | 12.45 [12.1, 12.81] | 13.04 [12.62, 13.47] | 1.429 [1.215, 1.643] | 2.667 [2.374, 2.955] | 8.363 [8.075, 8.65] | 8.954 [8.633, 9.285] |
| switch_magnitude_rungs (lower better) | 6.889 [6.721, 7.06] | 10.3 [9.921, 10.69] | 13.11 [12.56, 13.67] | 16.82 [16.45, 17.2] | 17.79 [17.3, 18.29] | 3.41 [3.062, 3.758] | 6.22 [5.699, 6.737] | 9.934 [9.592, 10.27] | 10.9 [10.46, 11.36] |
| switch_magnitude_kbps (lower better) | 6300 [6148, 6457] | 9008 [8664, 9365] | 1.002e+04 [9606, 1.043e+04] | 1.619e+04 [1.579e+04, 1.659e+04] | 1.798e+04 [1.743e+04, 1.854e+04] | 2709 [2401, 3021] | 3718 [3354, 4085] | 9888 [9514, 1.025e+04] | 1.168e+04 [1.117e+04, 1.22e+04] |
| yin_qoe_vmaf | 88.33 [87.5, 89.11] | 84.38 [83.45, 85.28] | 82.37 [81.42, 83.28] | 80.77 [79.63, 81.84] | 75.52 [71.01, 79.26] | 3.951 [3.641, 4.266] | 5.965 [5.577, 6.354] | 7.567 [7.096, 8.06] | 12.81 [9.693, 16.66] |
| worst_stall_s (lower better) | 0.2112 [0.165, 0.2617] | 0.2918 [0.2513, 0.3346] | 0.2645 [0.2284, 0.3018] | 1.424 [1.294, 1.563] | 1.876 [1.592, 2.194] | 0.08059 [0.0321, 0.1235] | 0.0533 [0.005201, 0.09602] | 1.212 [1.099, 1.331] | 1.665 [1.398, 1.964] |
| worst_segment_vmaf | 63.33 [62.87, 63.78] | 56.75 [55.92, 57.56] | 44.78 [43.71, 45.81] | 57.73 [56.98, 58.47] | 62.08 [61.49, 62.64] | 6.583 [6.007, 7.174] | 18.55 [17.58, 19.55] | 5.603 [5.077, 6.137] | 1.251 [0.9986, 1.521] |
| vmaf_p5 | 84.92 [84.21, 85.6] | 78.87 [77.8, 79.9] | 69.82 [68.52, 71.07] | 79.47 [78.47, 80.44] | 85.09 [84.28, 85.87] | 6.052 [5.507, 6.626] | 15.1 [14.27, 15.96] | 5.449 [4.95, 5.976] | -0.1741 [-0.4375, 0.1005] |
| worst_segment_bitrate_kbps | 548.9 [542.8, 554.8] | 470.5 [461.1, 479.4] | 367.8 [356.8, 378.5] | 468.9 [459.5, 478.1] | 531 [523.6, 538.2] | 78.45 [72.15, 84.99] | 181.1 [171.1, 191.2] | 80.02 [73.42, 86.83] | 17.9 [15, 20.88] |
| worst_switch_step_rungs (lower better) | 3.424 [3.353, 3.493] | 3.994 [3.926, 4.06] | 4.468 [4.403, 4.533] | 3.75 [3.682, 3.818] | 3.985 [3.924, 4.045] | 0.5705 [0.5234, 0.6173] | 1.045 [0.9775, 1.114] | 0.3265 [0.2832, 0.369] | 0.561 [0.5192, 0.6018] |
| redownload_bytes (lower better) | 1.899e+05 [1.8e+05, 2e+05] | 2.787e+06 [2.604e+06, 2.974e+06] | 2.947e+06 [2.756e+06, 3.142e+06] | 3.829e+06 [3.636e+06, 4.026e+06] | 2.15e+06 [2.017e+06, 2.285e+06] | 2.597e+06 [2.416e+06, 2.786e+06] | 2.757e+06 [2.566e+06, 2.952e+06] | 3.639e+06 [3.448e+06, 3.837e+06] | 1.96e+06 [1.825e+06, 2.097e+06] |
| total_bytes (lower better) | 5.253e+07 [5.142e+07, 5.363e+07] | 5.279e+07 [5.165e+07, 5.393e+07] | 5.213e+07 [5.096e+07, 5.327e+07] | 5.407e+07 [5.296e+07, 5.515e+07] | 5.593e+07 [5.488e+07, 5.697e+07] | 2.642e+05 [-1508, 5.289e+05] | -3.997e+05 [-6.792e+05, -1.263e+05] | 1.54e+06 [1.284e+06, 1.798e+06] | 3.401e+06 [3.097e+06, 3.707e+06] |
| ssim_db_mean | 18.91 [18.82, 18.99] | 18.49 [18.39, 18.59] | 18.36 [18.26, 18.47] | 18.54 [18.44, 18.63] | 18.88 [18.79, 18.97] | 0.4183 [0.3885, 0.4487] | 0.5442 [0.5084, 0.5808] | 0.3701 [0.3484, 0.3929] | 0.02969 [0.01175, 0.04737] |
| ssim_db_abs_change (lower better) | 0.6874 [0.6825, 0.6923] | 0.8231 [0.8149, 0.8315] | 0.8975 [0.8861, 0.909] | 0.7055 [0.6981, 0.713] | 0.6739 [0.6668, 0.6812] | 0.1357 [0.1271, 0.1444] | 0.2101 [0.1973, 0.223] | 0.01809 [0.01132, 0.025] | -0.01347 [-0.02018, -0.006628] |
| puffer_objective | 18.02 [17.88, 18.15] | 17.42 [17.26, 17.57] | 17.26 [17.11, 17.41] | 16.77 [16.58, 16.95] | 15.67 [14.8, 16.38] | 0.6018 [0.5525, 0.6515] | 0.7595 [0.7051, 0.814] | 1.251 [1.171, 1.335] | 2.354 [1.73, 3.123] |
| ssim_db_switch_part (lower better) | 0.1599 [0.157, 0.163] | 0.2824 [0.2733, 0.2913] | 0.3763 [0.3619, 0.3911] | 0.3241 [0.317, 0.3313] | 0.3235 [0.3144, 0.3328] | 0.1225 [0.1132, 0.1316] | 0.2164 [0.2017, 0.2313] | 0.1642 [0.1569, 0.1715] | 0.1636 [0.1544, 0.1729] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.2309 [0.1018, 0.4866] | 0.9809 [0.7758, 1.25] | 0.8366 [0.6505, 1.038] | 7.659 [7.007, 8.18] | 11.68 [10.93, 12.26] | 0.75 (ub 0.9454) | 0.6057 (ub 0.7655) | 7.428 (ub 7.797) | 11.45 (ub 11.89) |
| stall_duration_s_p99 | 8.709 [6.4, 16.5] | 9.075 [6.426, 12.28] | 6.33 [5.104, 9.081] | 23.3 [18.43, 30.69] | 28.94 [25.01, 47.95] | 0.366 (ub 1.682) | -2.379 (ub -0.6017) | 14.59 (ub 16.18) | 20.23 (ub 26.59) |
| stall_duration_s_max | 109.8 [49.48, 109.8] | 117.7 [51.24, 117.7] | 117.7 [51.24, 117.7] | 109.8 [65.04, 109.8] | 1376 [677.6, 1376] | 7.892 (ub 23.26) | 7.892 (ub 9.436) | 0 (ub 0) | 1266 (ub 1266) |
| startup_time_s_p90 | 1.448 [1.267, 1.613] | 1.448 [1.278, 1.609] | 1.448 [1.278, 1.609] | 1.448 [1.267, 1.613] | 1.448 [1.267, 1.613] | 0.000427 (ub 0.03742) | 0.000427 (ub 0.03742) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 5.222 [3.929, 8.341] | 4.639 [3.403, 7.075] | 4.639 [3.403, 7.075] | 5.222 [3.929, 8.341] | 5.222 [3.929, 8.341] | -0.5832 (ub 0.0716) | -0.5832 (ub 0.0716) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 30.42 [13.04, 30.42] | 20.12 [9.214, 20.12] | 20.12 [9.214, 20.12] | 30.42 [13.04, 30.42] | 30.42 [13.04, 30.42] | -10.3 (ub -3.737) | -10.3 (ub -3.737) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 3 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 2 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 334.7 [305.4, 365], p 0.0001 | 389.1 [357.1, 422.4], p 0.0001 | 600.9 [575, 627.3], p 0.0001 | 561.1 [464, 679.9], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 443.1 [405.1, 482.2], p 0.0001 | 537.9 [494.4, 582.8], p 0.0001 | 996.5 [959.9, 1033], p 0.0001 | 1028 [920.7, 1155], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 339.7 [308.7, 371.3], p 0.0001 | 387.9 [355, 422.2], p 0.0001 | 730.4 [698, 764.1], p 0.0001 | 911.8 [721.5, 1146], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 274.8 [249.5, 300.9], p 0.0001 | 316.5 [289.2, 344.9], p 0.0001 | 496.1 [473.5, 519.2], p 0.0001 | 485 [388.3, 602.8], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
