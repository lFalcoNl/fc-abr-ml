# R16 SEL descriptive (r16_final_c04_n3cb_k5.59_rdk0.000529): FAIL

Candidate r16_final_c04_n3cb_k5.59_rdk0.000529. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 5.73. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 480.1 | 19.81 | True |
| dashjs_throughput:rebuffer_ratio | 0.002721 | 8.31 | True |
| dashjs_throughput:vmaf_mean | 3.157 | 19.41 | True |
| dashjs_bola:yin_qoe_bitrate | 565.5 | 20.68 | True |
| dashjs_bola:vmaf_mean | 4.991 | 24.61 | True |
| robustmpc:yin_qoe_bitrate | 687.2 | 32.22 | True |
| robustmpc:rebuffer_ratio | 0.01731 | 22.55 | True |
| robustmpc:vmaf_mean | 2.184 | 21.80 | True |
| fugu:yin_qoe_bitrate | 719.2 | 5.73 | True |
| fugu:rebuffer_ratio | 0.03658 | 21.26 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0014 | 4.46 | - |
| (fugu:vmaf_mean, descriptive) | 0.1076 | 1.68 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- vmaf_p5 vs fugu: ML advantage -2.294, 95% CI [-2.627, -1.971]
- total_bytes vs dashjs_throughput: ML advantage -1.176e+06, 95% CI [-1.537e+06, -8.32e+05]
- total_bytes vs dashjs_bola: ML advantage -2.216e+06, 95% CI [-2.624e+06, -1.837e+06]
- ssim_db_abs_change vs fugu: ML advantage -0.0293, 95% CI [-0.03799, -0.02001]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4141 | 3661 | 480.1 | [432.7, 528.3] | 24.24 | 19.81 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004554 | 0.007276 | 0.002721 | [0.002089, 0.003368] | 0.0003276 | 8.306 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.52 | 90.37 | 3.157 | [2.849, 3.485] | 0.1626 | 19.41 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4141 | 3576 | 565.5 | [512.5, 619.8] | 27.35 | 20.68 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.52 | 88.53 | 4.991 | [4.6, 5.395] | 0.2028 | 24.61 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4141 | 3454 | 687.2 | [645.8, 729.3] | 21.33 | 32.22 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004554 | 0.02187 | 0.01731 | [0.01583, 0.01882] | 0.0007676 | 22.55 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.52 | 91.34 | 2.184 | [1.99, 2.379] | 0.1002 | 21.8 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4141 | 3422 | 719.2 | [511.4, 995.8] | 125.5 | 5.733 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004554 | 0.04114 | 0.03658 | [0.0333, 0.04009] | 0.001721 | 21.26 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004554 | 0.005955 | 0.0014 | [0.0007688, 0.002002] | 0.0003139 | 4.46 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.52 | 93.42 | 0.1076 | [-0.02328, 0.2264] | 0.06421 | 1.675 | 0.05249 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 480.1 [432.7, 528.3] | -9.31 [-54.77, 42.59] | 969.5 [909.9, 1031] | n/a | 13.11 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002721 [0.002089, 0.003368] | 0.0003453 [0.0001893, 0.0005319] | 0.005097 [0.003863, 0.006345] | n/a | 9.796 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.157 [2.849, 3.485] | 0.2275 [-0.04277, 0.575] | 6.086 [5.636, 6.548] | n/a | 3.157 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 565.5 [512.5, 619.8] | 29.76 [-22.71, 87.6] | 1101 [1034, 1171] | n/a | 15.82 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.991 [4.6, 5.395] | 0.5976 [0.2763, 0.9872] | 9.384 [8.889, 9.904] | n/a | 4.991 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 687.2 [645.8, 729.3] | 189.8 [156.9, 225.2] | 1185 [1133, 1236] | n/a | 19.9 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01731 [0.01583, 0.01882] | 0.001042 [0.0006412, 0.001495] | 0.03358 [0.03129, 0.03594] | n/a | 62.32 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.184 [1.99, 2.379] | -0.001399 [-0.07335, 0.07913] | 4.37 [4.086, 4.662] | n/a | 2.184 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 719.2 [511.4, 995.8] | 15.77 [1.649, 31.67] | 1423 [1009, 1955] | n/a | 21.02 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03658 [0.0333, 0.04009] | 0.001486 [0.0009377, 0.002118] | 0.07168 [0.06665, 0.0773] | n/a | 131.7 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | -9.31 [-54.77, 42.59] | 0.0003453 [0.0001893, 0.0005319] | 0.2275 [-0.04277, 0.575] | 29.76 [-22.71, 87.6] | 0.5976 [0.2763, 0.9872] | 189.8 [156.9, 225.2] | 0.001042 [0.0006412, 0.001495] | -0.001399 [-0.07335, 0.07913] | 15.77 [1.649, 31.67] | 0.001486 [0.0009377, 0.002118] |
| slow | 600 | 969.5 [909.9, 1031] | 0.005097 [0.003863, 0.006345] | 6.086 [5.636, 6.548] | 1101 [1034, 1171] | 9.384 [8.889, 9.904] | 1185 [1133, 1236] | 0.03358 [0.03129, 0.03594] | 4.37 [4.086, 4.662] | 1423 [1009, 1955] | 0.07168 [0.06665, 0.0773] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4141 [4038, 4245] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 480.1 [432.7, 528.3] | 565.5 [512.5, 619.8] | 687.2 [645.8, 729.3] | 719.2 [511.4, 995.8] |
| rebuffer_ratio (lower better) | 0.004554 [0.003221, 0.006097] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.002721 [0.002089, 0.003368] | 0.0014 [0.0007688, 0.002002] | 0.01731 [0.01583, 0.01882] | 0.03658 [0.0333, 0.04009] |
| vmaf_mean | 93.52 [93.09, 93.94] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 3.157 [2.849, 3.485] | 4.991 [4.6, 5.395] | 2.184 [1.99, 2.379] | 0.1076 [-0.02328, 0.2264] |
| p1203_o46 | 4.089 [4.051, 4.126] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.3631 [0.3343, 0.3921] | 0.4337 [0.4002, 0.467] | 0.4862 [0.4546, 0.5179] | 0.5757 [0.537, 0.6147] |
| stall_count (lower better) | 0.5008 [0.3713, 0.6562] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.4783 [0.3975, 0.5571] | 0.2875 [0.2204, 0.3513] | 1.331 [1.217, 1.445] | 3.449 [3.218, 3.68] |
| stall_duration_s (lower better) | 0.5514 [0.3641, 0.7763] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.2816 [0.2111, 0.3537] | 0.1341 [0.05915, 0.2035] | 1.876 [1.706, 2.049] | 7.764 [4.294, 12.43] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4341 [4247, 4435] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 408 [366.4, 450.4] | 478.3 [432.5, 525.3] | 373.5 [342.2, 405.1] | 11.28 [-8.525, 30.76] |
| switch_count (lower better) | 5.191 [4.947, 5.438] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 0.9721 [0.7104, 1.236] | 2.632 [2.261, 2.995] | 7.413 [7.088, 7.748] | 7.898 [7.524, 8.266] |
| switch_magnitude_rungs (lower better) | 7.942 [7.672, 8.215] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 3.809 [3.377, 4.242] | 7.519 [6.834, 8.192] | 9.468 [9.062, 9.88] | 10.24 [9.709, 10.78] |
| switch_magnitude_kbps (lower better) | 7421 [7195, 7647] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 2904 [2531, 3281] | 4151 [3702, 4603] | 9749 [9333, 1.018e+04] | 1.192e+04 [1.132e+04, 1.252e+04] |
| yin_qoe_vmaf | 88.93 [87.94, 89.82] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 4.67 [4.246, 5.113] | 7.465 [6.901, 8.057] | 6.773 [6.26, 7.287] | 16.03 [9.136, 25.26] |
| worst_stall_s (lower better) | 0.2319 [0.1813, 0.2885] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.1963 [0.1554, 0.2396] | 0.1548 [0.107, 0.2013] | 1.132 [1.024, 1.244] | 1.769 [1.442, 2.168] |
| worst_segment_vmaf | 63.55 [62.94, 64.11] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 7.376 [6.578, 8.163] | 19.77 [18.53, 21.02] | 5.829 [5.177, 6.499] | 0.3873 [0.1114, 0.6622] |
| vmaf_p5 | 84.31 [83.46, 85.13] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 5.829 [5.04, 6.633] | 16.36 [15.21, 17.51] | 4.151 [3.537, 4.785] | -2.294 [-2.627, -1.971] |
| worst_segment_bitrate_kbps | 553.6 [546.4, 560.6] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 93.08 [84.13, 101.9] | 198 [185.4, 210.5] | 87.06 [78.34, 95.97] | 5.282 [1.743, 8.794] |
| worst_switch_step_rungs (lower better) | 2.688 [2.638, 2.735] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 1.447 [1.383, 1.511] | 1.966 [1.89, 2.042] | 1.164 [1.098, 1.23] | 1.404 [1.345, 1.463] |
| redownload_bytes (lower better) | 7.017e+05 [6.541e+05, 7.505e+05] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | 2.58e+06 [2.325e+06, 2.835e+06] | 2.782e+06 [2.515e+06, 3.046e+06] | 3.577e+06 [3.314e+06, 3.846e+06] | 1.652e+06 [1.464e+06, 1.841e+06] |
| total_bytes (lower better) | 5.502e+07 [5.382e+07, 5.623e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | -1.176e+06 [-1.537e+06, -8.32e+05] | -2.216e+06 [-2.624e+06, -1.837e+06] | 1.91e+05 [-5.113e+04, 4.31e+05] | 2.657e+06 [2.403e+06, 2.916e+06] |
| ssim_db_mean | 19.05 [18.96, 19.14] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.5017 [0.4543, 0.5512] | 0.6976 [0.6388, 0.758] | 0.4072 [0.3758, 0.4389] | 0.002083 [-0.01889, 0.02202] |
| ssim_db_abs_change (lower better) | 0.7043 [0.6974, 0.7113] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1398 [0.1285, 0.1512] | 0.2409 [0.223, 0.2586] | 0.006916 [-0.000962, 0.01502] | -0.0293 [-0.03799, -0.02001] |
| puffer_objective | 18.14 [17.98, 18.28] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.7514 [0.6834, 0.8216] | 0.9873 [0.9052, 1.072] | 1.165 [1.072, 1.259] | 3.079 [1.696, 4.928] |
| ssim_db_switch_part (lower better) | 0.193 [0.1873, 0.1988] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.1248 [0.1127, 0.137] | 0.2461 [0.2256, 0.2662] | 0.1392 [0.1305, 0.1481] | 0.1364 [0.1253, 0.1481] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.676 [0.4097, 0.9402] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.155 (ub 1.449) | 0.6794 (ub 0.8848) | 5.803 (ub 6.202) | 10.96 (ub 11.9) |
| stall_duration_s_p99 | 9.068 [5.736, 24.37] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | 1.955 (ub 4.679) | -2.397 (ub 0.02885) | 6.943 (ub 15.67) | 27.53 (ub 45.8) |
| stall_duration_s_max | 71.4 [35.44, 71.4] | 77.32 [39.91, 77.32] | 75.79 [39.9, 75.79] | 62.2 [36.46, 62.2] | 1729 [287.5, 1729] | 5.918 (ub 5.918) | 4.385 (ub 4.385) | -9.199 (ub -0.2914) | 1657 (ub 1684) |
| startup_time_s_p90 | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 0 (ub 0.0147) | 0 (ub 0.0147) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.138 [4.553, 10.53] | 5.69 [4.405, 7.137] | 5.69 [4.405, 7.137] | 6.138 [4.553, 10.53] | 6.138 [4.553, 10.53] | -0.4478 (ub 0.5756) | -0.4478 (ub 0.5756) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.89 [12.93, 22.89] | 14.91 [8.692, 14.91] | 14.91 [8.692, 14.91] | 22.89 [12.93, 22.89] | 22.89 [12.93, 22.89] | -7.978 (ub 0) | -7.978 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / total_bytes / dashjs_throughput: ML advantage -1.176e+06, p 4.1e-11, Holm 3.2e-09
- pooled / total_bytes / dashjs_bola: ML advantage -2.216e+06, p 1.2e-28, Holm 9.9e-27
(uncorrected one-sided 0.05 cells, descriptive: 4 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 2 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 480.1 [432.7, 528.3], p 0.0001 | 565.5 [512.5, 619.8], p 0.0001 | 687.2 [645.8, 729.3], p 0.0001 | 719.2 [511.4, 995.8], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 596.3 [538.5, 654.3], p 0.0001 | 731.5 [664.5, 799.4], p 0.0001 | 1077 [1023, 1131], p 0.0001 | 1196 [979.2, 1484], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 494.6 [445.5, 544.6], p 0.0001 | 571.2 [516.4, 627.4], p 0.0001 | 799.8 [750.8, 849], p 0.0001 | 1185 [769.3, 1739], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 399.8 [358.9, 441.4], p 0.0001 | 467.6 [422, 514.4], p 0.0001 | 571.2 [534.1, 608.4], p 0.0001 | 633.8 [426.3, 911], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
