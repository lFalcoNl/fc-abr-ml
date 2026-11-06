# R16 C4 kill check (r16_final_c16_rfB4_m0): PASS

Candidate r16_final_c16_rfB4_m0. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.84. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 366.9 | 18.68 | True |
| dashjs_throughput:rebuffer_ratio | 0.004052 | 12.11 | True |
| dashjs_throughput:vmaf_mean | 2.921 | 18.71 | True |
| dashjs_bola:yin_qoe_bitrate | 452.3 | 20.17 | True |
| dashjs_bola:vmaf_mean | 4.756 | 24.30 | True |
| robustmpc:yin_qoe_bitrate | 574 | 34.67 | True |
| robustmpc:rebuffer_ratio | 0.01864 | 23.05 | True |
| robustmpc:vmaf_mean | 1.949 | 21.08 | True |
| fugu:yin_qoe_bitrate | 606.1 | 4.84 | True |
| fugu:rebuffer_ratio | 0.03792 | 21.43 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.002731 | 9.32 | - |
| (fugu:vmaf_mean, descriptive) | -0.1277 | -1.98 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -124.8, 95% CI [-147.7, -102.4]
- vmaf_p5 vs fugu: ML advantage -2.029, 95% CI [-2.344, -1.724]
- ssim_db_mean vs fugu: ML advantage -0.08873, 95% CI [-0.1114, -0.06653]
- ssim_db_abs_change vs fugu: ML advantage -0.01385, 95% CI [-0.0228, -0.004467]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4028 | 3661 | 366.9 | [329, 405.5] | 19.65 | 18.68 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003224 | 0.007276 | 0.004052 | [0.003397, 0.004709] | 0.0003347 | 12.11 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.29 | 90.37 | 2.921 | [2.627, 3.238] | 0.1561 | 18.71 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4028 | 3576 | 452.3 | [408.9, 497.1] | 22.42 | 20.17 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.29 | 88.53 | 4.756 | [4.376, 5.145] | 0.1957 | 24.3 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4028 | 3454 | 574 | [541.5, 606.9] | 16.56 | 34.67 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003224 | 0.02187 | 0.01864 | [0.01707, 0.02023] | 0.0008089 | 23.05 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.29 | 91.34 | 1.949 | [1.771, 2.13] | 0.09246 | 21.08 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4028 | 3422 | 606.1 | [398, 879.9] | 125.3 | 4.836 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003224 | 0.04114 | 0.03792 | [0.03452, 0.04148] | 0.001769 | 21.43 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003224 | 0.005955 | 0.002731 | [0.00216, 0.003304] | 0.000293 | 9.321 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.29 | 93.42 | -0.1277 | [-0.2581, -0.007384] | 0.06443 | -1.983 | 0.98310 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 366.9 [329, 405.5] | 35.94 [-5.051, 83.26] | 697.8 [648, 750.5] | n/a | 10.02 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.004052 [0.003397, 0.004709] | 0.0003363 [0.0001841, 0.0005159] | 0.007768 [0.006555, 0.009021] | n/a | 14.59 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.921 [2.627, 3.238] | 0.3176 [0.05088, 0.6629] | 5.525 [5.09, 5.977] | n/a | 2.921 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 452.3 [408.9, 497.1] | 75.01 [28.75, 127.2] | 829.6 [772.6, 889] | n/a | 12.65 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.756 [4.376, 5.145] | 0.6878 [0.3731, 1.074] | 8.823 [8.336, 9.331] | n/a | 4.756 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 574 [541.5, 606.9] | 235.1 [206.7, 265.2] | 912.9 [869.7, 956.3] | n/a | 16.62 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01864 [0.01707, 0.02023] | 0.001033 [0.0006375, 0.001482] | 0.03625 [0.03389, 0.0387] | n/a | 67.12 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.949 [1.771, 2.13] | 0.08877 [0.02113, 0.1647] | 3.809 [3.537, 4.09] | n/a | 1.949 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 606.1 [398, 879.9] | 61.03 [43.43, 78.04] | 1151 [736.5, 1684] | n/a | 17.71 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03792 [0.03452, 0.04148] | 0.001477 [0.000932, 0.002107] | 0.07435 [0.0692, 0.08002] | n/a | 136.5 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 35.94 [-5.051, 83.26] | 0.0003363 [0.0001841, 0.0005159] | 0.3176 [0.05088, 0.6629] | 75.01 [28.75, 127.2] | 0.6878 [0.3731, 1.074] | 235.1 [206.7, 265.2] | 0.001033 [0.0006375, 0.001482] | 0.08877 [0.02113, 0.1647] | 61.03 [43.43, 78.04] | 0.001477 [0.000932, 0.002107] |
| slow | 600 | 697.8 [648, 750.5] | 0.007768 [0.006555, 0.009021] | 5.525 [5.09, 5.977] | 829.6 [772.6, 889] | 8.823 [8.336, 9.331] | 912.9 [869.7, 956.3] | 0.03625 [0.03389, 0.0387] | 3.809 [3.537, 4.09] | 1151 [736.5, 1684] | 0.07435 [0.0692, 0.08002] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4028 [3921, 4137] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 366.9 [329, 405.5] | 452.3 [408.9, 497.1] | 574 [541.5, 606.9] | 606.1 [398, 879.9] |
| rebuffer_ratio (lower better) | 0.003224 [0.001988, 0.004692] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.004052 [0.003397, 0.004709] | 0.002731 [0.00216, 0.003304] | 0.01864 [0.01707, 0.02023] | 0.03792 [0.03452, 0.04148] |
| vmaf_mean | 93.29 [92.84, 93.72] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 2.921 [2.627, 3.238] | 4.756 [4.376, 5.145] | 1.949 [1.771, 2.13] | -0.1277 [-0.2581, -0.007384] |
| p1203_o46 | 4.106 [4.07, 4.141] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.3796 [0.3516, 0.4075] | 0.4502 [0.417, 0.4831] | 0.5028 [0.4712, 0.5344] | 0.5922 [0.5532, 0.631] |
| stall_count (lower better) | 0.3042 [0.1871, 0.4508] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.675 [0.6017, 0.7488] | 0.4842 [0.43, 0.5367] | 1.528 [1.413, 1.644] | 3.646 [3.4, 3.89] |
| stall_duration_s (lower better) | 0.4067 [0.2319, 0.6178] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.4263 [0.3497, 0.5016] | 0.2788 [0.2091, 0.3465] | 2.021 [1.84, 2.204] | 7.909 [4.446, 12.56] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4205 [4104, 4305] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 271.9 [238, 307] | 342.2 [305.3, 380.3] | 237.4 [213.9, 261.2] | -124.8 [-147.7, -102.4] |
| switch_count (lower better) | 4.624 [4.39, 4.867] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 1.539 [1.273, 1.803] | 3.2 [2.822, 3.562] | 7.98 [7.646, 8.316] | 8.465 [8.09, 8.836] |
| switch_magnitude_rungs (lower better) | 7.263 [7.036, 7.5] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 4.489 [4.044, 4.938] | 8.199 [7.479, 8.9] | 10.15 [9.723, 10.58] | 10.92 [10.36, 11.48] |
| switch_magnitude_kbps (lower better) | 6616 [6438, 6798] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 3708 [3310, 4114] | 4955 [4477, 5432] | 1.055e+04 [1.011e+04, 1.099e+04] | 1.272e+04 [1.208e+04, 1.337e+04] |
| yin_qoe_vmaf | 88.95 [87.98, 89.83] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 4.694 [4.264, 5.14] | 7.489 [6.921, 8.077] | 6.796 [6.285, 7.318] | 16.05 [9.142, 25.27] |
| worst_stall_s (lower better) | 0.1442 [0.1028, 0.1898] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.284 [0.2403, 0.3285] | 0.2425 [0.1983, 0.2877] | 1.219 [1.105, 1.337] | 1.857 [1.527, 2.261] |
| worst_segment_vmaf | 63.47 [62.85, 64.07] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 7.302 [6.521, 8.076] | 19.7 [18.45, 20.94] | 5.756 [5.13, 6.404] | 0.3141 [0.07833, 0.556] |
| vmaf_p5 | 84.57 [83.65, 85.45] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 6.094 [5.313, 6.895] | 16.63 [15.47, 17.77] | 4.416 [3.824, 5.039] | -2.029 [-2.344, -1.724] |
| worst_segment_bitrate_kbps | 557 [549.9, 563.9] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 96.53 [87.48, 105.5] | 201.5 [188.9, 213.9] | 90.51 [81.71, 99.47] | 8.729 [5.716, 11.85] |
| worst_switch_step_rungs (lower better) | 3.205 [3.13, 3.28] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 0.9292 [0.8658, 0.9904] | 1.449 [1.363, 1.534] | 0.6467 [0.5896, 0.7046] | 0.8867 [0.8308, 0.9425] |
| redownload_bytes (lower better) | 3.557e+05 [3.372e+05, 3.75e+05] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | 2.926e+06 [2.685e+06, 3.163e+06] | 3.128e+06 [2.877e+06, 3.38e+06] | 3.923e+06 [3.677e+06, 4.176e+06] | 1.998e+06 [1.829e+06, 2.169e+06] |
| total_bytes (lower better) | 5.298e+07 [5.172e+07, 5.425e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | 8.613e+05 [4.722e+05, 1.236e+06] | -1.779e+05 [-5.788e+05, 2.035e+05] | 2.229e+06 [1.908e+06, 2.554e+06] | 4.694e+06 [4.301e+06, 5.101e+06] |
| ssim_db_mean | 18.96 [18.86, 19.05] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.4109 [0.3676, 0.4567] | 0.6068 [0.5537, 0.6622] | 0.3164 [0.2892, 0.3434] | -0.08873 [-0.1114, -0.06653] |
| ssim_db_abs_change (lower better) | 0.6888 [0.6822, 0.6957] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1552 [0.1435, 0.1671] | 0.2563 [0.2378, 0.2748] | 0.02237 [0.01394, 0.03087] | -0.01385 [-0.0228, -0.004467] |
| puffer_objective | 18.12 [17.97, 18.26] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.7336 [0.6682, 0.8017] | 0.9695 [0.8911, 1.051] | 1.147 [1.055, 1.239] | 3.061 [1.679, 4.913] |
| ssim_db_switch_part (lower better) | 0.1713 [0.1666, 0.1763] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.1465 [0.134, 0.1586] | 0.2678 [0.2467, 0.2885] | 0.1609 [0.1519, 0.1699] | 0.1581 [0.1466, 0.17] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0 [0, 0.1312] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.831 (ub 2.138) | 1.355 (ub 1.479) | 6.479 (ub 6.901) | 11.63 (ub 12.64) |
| stall_duration_s_p99 | 7.548 [4.239, 23.36] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | 3.475 (ub 6.085) | -0.877 (ub 1.913) | 8.462 (ub 17.82) | 29.05 (ub 44.43) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 366.9 [329, 405.5], p 0.0001 | 452.3 [408.9, 497.1], p 0.0001 | 574 [541.5, 606.9], p 0.0001 | 606.1 [398, 879.9], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 515.2 [467.3, 564.2], p 0.0001 | 650.5 [593.3, 708.4], p 0.0001 | 996.1 [951.7, 1041], p 0.0001 | 1115 [900.1, 1401], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 390.1 [350.6, 430.8], p 0.0001 | 466.7 [421.9, 513.1], p 0.0001 | 695.3 [655, 735.6], p 0.0001 | 1081 [664.5, 1633], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 303.6 [271.3, 337.2], p 0.0001 | 371.5 [334.5, 409.7], p 0.0001 | 475 [446.2, 504.1], p 0.0001 | 537.7 [329.4, 811.6], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
