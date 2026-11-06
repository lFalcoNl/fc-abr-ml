# R16 SEL descriptive (r16_final_c11_bro0.0188): PASS

Candidate r16_final_c11_bro0.0188. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.81. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 363.4 | 18.48 | True |
| dashjs_throughput:rebuffer_ratio | 0.003392 | 9.63 | True |
| dashjs_throughput:vmaf_mean | 3.017 | 18.79 | True |
| dashjs_bola:yin_qoe_bitrate | 448.8 | 19.95 | True |
| dashjs_bola:vmaf_mean | 4.852 | 24.33 | True |
| robustmpc:yin_qoe_bitrate | 570.5 | 34.48 | True |
| robustmpc:rebuffer_ratio | 0.01798 | 22.61 | True |
| robustmpc:vmaf_mean | 2.045 | 20.89 | True |
| fugu:yin_qoe_bitrate | 602.5 | 4.81 | True |
| fugu:rebuffer_ratio | 0.03726 | 21.43 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.002071 | 5.98 | - |
| (fugu:vmaf_mean, descriptive) | -0.03172 | -0.49 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -126.9, 95% CI [-150, -104.4]
- vmaf_p5 vs fugu: ML advantage -1.433, 95% CI [-1.766, -1.108]
- ssim_db_mean vs fugu: ML advantage -0.08249, 95% CI [-0.1052, -0.06041]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4024 | 3661 | 363.4 | [325.5, 402.5] | 19.66 | 18.48 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003884 | 0.007276 | 0.003392 | [0.002701, 0.004065] | 0.0003521 | 9.633 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.38 | 90.37 | 3.017 | [2.714, 3.342] | 0.1606 | 18.79 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4024 | 3576 | 448.8 | [405.4, 493.6] | 22.49 | 19.95 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.38 | 88.53 | 4.852 | [4.466, 5.248] | 0.1994 | 24.33 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4024 | 3454 | 570.5 | [537.7, 603.5] | 16.55 | 34.48 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003884 | 0.02187 | 0.01798 | [0.01644, 0.01954] | 0.0007955 | 22.61 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.38 | 91.34 | 2.045 | [1.854, 2.238] | 0.09791 | 20.89 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4024 | 3422 | 602.5 | [394.1, 876.6] | 125.3 | 4.807 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003884 | 0.04114 | 0.03726 | [0.03394, 0.04079] | 0.001738 | 21.43 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003884 | 0.005955 | 0.002071 | [0.00139, 0.002725] | 0.0003461 | 5.984 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.38 | 93.42 | -0.03172 | [-0.164, 0.0879] | 0.06462 | -0.4908 | 0.68083 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 363.4 [325.5, 402.5] | 32.33 [-8.499, 79.11] | 694.4 [644.4, 747.1] | n/a | 9.926 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.003392 [0.002701, 0.004065] | 0.0003384 [0.0001875, 0.0005182] | 0.006446 [0.005103, 0.007751] | n/a | 12.21 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.017 [2.714, 3.342] | 0.315 [0.04927, 0.6611] | 5.719 [5.262, 6.189] | n/a | 3.017 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 448.8 [405.4, 493.6] | 71.41 [25, 123.7] | 826.2 [769.6, 885.1] | n/a | 12.55 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.852 [4.466, 5.248] | 0.6852 [0.3711, 1.071] | 9.018 [8.514, 9.539] | n/a | 4.852 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 570.5 [537.7, 603.5] | 231.4 [203.4, 261.3] | 909.5 [866.4, 953.2] | n/a | 16.52 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01798 [0.01644, 0.01954] | 0.001035 [0.0006394, 0.001485] | 0.03493 [0.03252, 0.03736] | n/a | 64.74 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.045 [1.854, 2.238] | 0.08615 [0.01815, 0.1614] | 4.004 [3.709, 4.306] | n/a | 2.045 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 602.5 [394.1, 876.6] | 57.42 [40.17, 74.39] | 1148 [732.8, 1680] | n/a | 17.61 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03726 [0.03394, 0.04079] | 0.001479 [0.0009343, 0.002111] | 0.07303 [0.06798, 0.07864] | n/a | 134.1 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 32.33 [-8.499, 79.11] | 0.0003384 [0.0001875, 0.0005182] | 0.315 [0.04927, 0.6611] | 71.41 [25, 123.7] | 0.6852 [0.3711, 1.071] | 231.4 [203.4, 261.3] | 0.001035 [0.0006394, 0.001485] | 0.08615 [0.01815, 0.1614] | 57.42 [40.17, 74.39] | 0.001479 [0.0009343, 0.002111] |
| slow | 600 | 694.4 [644.4, 747.1] | 0.006446 [0.005103, 0.007751] | 5.719 [5.262, 6.189] | 826.2 [769.6, 885.1] | 9.018 [8.514, 9.539] | 909.5 [866.4, 953.2] | 0.03493 [0.03252, 0.03736] | 4.004 [3.709, 4.306] | 1148 [732.8, 1680] | 0.07303 [0.06798, 0.07864] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4024 [3918, 4133] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 363.4 [325.5, 402.5] | 448.8 [405.4, 493.6] | 570.5 [537.7, 603.5] | 602.5 [394.1, 876.6] |
| rebuffer_ratio (lower better) | 0.003884 [0.002547, 0.00544] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.003392 [0.002701, 0.004065] | 0.002071 [0.00139, 0.002725] | 0.01798 [0.01644, 0.01954] | 0.03726 [0.03394, 0.04079] |
| vmaf_mean | 93.38 [92.95, 93.8] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 3.017 [2.714, 3.342] | 4.852 [4.466, 5.248] | 2.045 [1.854, 2.238] | -0.03172 [-0.164, 0.0879] |
| p1203_o46 | 4.103 [4.066, 4.138] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.3763 [0.3478, 0.4048] | 0.4469 [0.4131, 0.4799] | 0.4995 [0.468, 0.5312] | 0.5889 [0.5499, 0.6279] |
| stall_count (lower better) | 0.365 [0.2425, 0.5142] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.6142 [0.5375, 0.6908] | 0.4233 [0.3617, 0.4821] | 1.467 [1.352, 1.583] | 3.585 [3.343, 3.826] |
| stall_duration_s (lower better) | 0.4833 [0.2962, 0.7069] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.3497 [0.2674, 0.4283] | 0.2022 [0.1165, 0.282] | 1.944 [1.767, 2.124] | 7.832 [4.357, 12.49] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4203 [4103, 4303] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 269.9 [235.8, 305.1] | 340.1 [303, 378.7] | 235.3 [211.7, 259.2] | -126.9 [-150, -104.4] |
| switch_count (lower better) | 4.419 [4.204, 4.64] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 1.744 [1.487, 1.999] | 3.405 [3.039, 3.762] | 8.185 [7.855, 8.523] | 8.67 [8.285, 9.052] |
| switch_magnitude_rungs (lower better) | 6.98 [6.775, 7.192] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 4.771 [4.337, 5.214] | 8.481 [7.77, 9.178] | 10.43 [10.01, 10.86] | 11.2 [10.63, 11.77] |
| switch_magnitude_kbps (lower better) | 6467 [6290, 6645] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 3858 [3465, 4256] | 5104 [4631, 5582] | 1.07e+04 [1.027e+04, 1.114e+04] | 1.287e+04 [1.223e+04, 1.352e+04] |
| yin_qoe_vmaf | 88.99 [88.01, 89.88] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 4.732 [4.3, 5.182] | 7.528 [6.962, 8.121] | 6.835 [6.319, 7.357] | 16.09 [9.186, 25.31] |
| worst_stall_s (lower better) | 0.1812 [0.1321, 0.2365] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.247 [0.2011, 0.2946] | 0.2055 [0.1576, 0.2545] | 1.182 [1.071, 1.296] | 1.82 [1.49, 2.221] |
| worst_segment_vmaf | 63.88 [63.3, 64.43] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 7.713 [6.91, 8.498] | 20.11 [18.87, 21.35] | 6.166 [5.522, 6.836] | 0.7246 [0.4757, 0.9797] |
| vmaf_p5 | 85.17 [84.31, 85.99] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 6.691 [5.886, 7.508] | 17.23 [16.05, 18.38] | 5.012 [4.402, 5.656] | -1.433 [-1.766, -1.108] |
| worst_segment_bitrate_kbps | 559.9 [553.1, 566.7] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 99.46 [90.28, 108.6] | 204.4 [191.7, 216.9] | 93.45 [84.51, 102.5] | 11.67 [8.538, 14.93] |
| worst_switch_step_rungs (lower better) | 3.17 [3.095, 3.246] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 0.9637 [0.9025, 1.024] | 1.483 [1.397, 1.568] | 0.6813 [0.6242, 0.7408] | 0.9213 [0.8671, 0.9762] |
| redownload_bytes (lower better) | 3.513e+05 [3.319e+05, 3.705e+05] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | 2.931e+06 [2.69e+06, 3.169e+06] | 3.133e+06 [2.881e+06, 3.387e+06] | 3.927e+06 [3.68e+06, 4.18e+06] | 2.003e+06 [1.831e+06, 2.175e+06] |
| total_bytes (lower better) | 5.295e+07 [5.17e+07, 5.421e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | 8.973e+05 [5.09e+05, 1.271e+06] | -1.419e+05 [-5.453e+05, 2.411e+05] | 2.265e+06 [1.945e+06, 2.593e+06] | 4.73e+06 [4.331e+06, 5.139e+06] |
| ssim_db_mean | 18.96 [18.87, 19.06] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.4172 [0.3735, 0.4635] | 0.613 [0.5592, 0.6693] | 0.3226 [0.2948, 0.3501] | -0.08249 [-0.1052, -0.06041] |
| ssim_db_abs_change (lower better) | 0.6804 [0.6743, 0.6868] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1636 [0.1515, 0.1758] | 0.2647 [0.2461, 0.2833] | 0.03076 [0.02208, 0.03943] | -0.005464 [-0.01442, 0.004024] |
| puffer_objective | 18.1 [17.95, 18.25] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.7174 [0.6504, 0.7861] | 0.9533 [0.8736, 1.037] | 1.131 [1.039, 1.223] | 3.045 [1.66, 4.901] |
| ssim_db_switch_part (lower better) | 0.1596 [0.1561, 0.1634] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.1581 [0.146, 0.1702] | 0.2794 [0.2586, 0.2998] | 0.1725 [0.1635, 0.1815] | 0.1697 [0.1579, 0.1818] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.05855 [0, 0.3448] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.773 (ub 2.021) | 1.297 (ub 1.412) | 6.421 (ub 6.783) | 11.57 (ub 12.47) |
| stall_duration_s_p99 | 9.555 [5.164, 29.62] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | 1.467 (ub 3.975) | -2.884 (ub 0.335) | 6.455 (ub 15.47) | 27.04 (ub 40.77) |
| stall_duration_s_max | 65.21 [34.51, 65.21] | 77.32 [39.91, 77.32] | 75.79 [39.9, 75.79] | 62.2 [36.46, 62.2] | 1729 [287.5, 1729] | 12.11 (ub 12.11) | 10.58 (ub 10.58) | -3.008 (ub -0.2914) | 1663 (ub 1684) |
| startup_time_s_p90 | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 0 (ub 0.0147) | 0 (ub 0.0147) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.138 [4.553, 10.53] | 5.69 [4.405, 7.137] | 5.69 [4.405, 7.137] | 6.138 [4.553, 10.53] | 6.138 [4.553, 10.53] | -0.4478 (ub 0.5756) | -0.4478 (ub 0.5756) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.89 [12.93, 22.89] | 14.91 [8.692, 14.91] | 14.91 [8.692, 14.91] | 22.89 [12.93, 22.89] | 22.89 [12.93, 22.89] | -7.978 (ub 0) | -7.978 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 363.4 [325.5, 402.5], p 0.0001 | 448.8 [405.4, 493.6], p 0.0001 | 570.5 [537.7, 603.5], p 0.0001 | 602.5 [394.1, 876.6], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 517.7 [469.7, 566.5], p 0.0001 | 653 [595.6, 711.7], p 0.0001 | 998.6 [953.5, 1044], p 0.0001 | 1117 [902.3, 1403], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 382 [341.9, 422.9], p 0.0001 | 458.6 [412.9, 505.5], p 0.0001 | 687.2 [646.9, 727.4], p 0.0001 | 1072 [656, 1624], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 298.2 [266, 331.5], p 0.0001 | 366.1 [329.3, 404.3], p 0.0001 | 469.6 [440.6, 498.6], p 0.0001 | 532.3 [323.8, 806.9], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
