# R16 SEL descriptive (r16_final_c06_n3c_k5.59): FAIL

Candidate r16_final_c06_n3c_k5.59. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 5.48. analysis14 gate: primary_all_rejected True, secondary_ok False (4 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 448.3 | 18.69 | True |
| dashjs_throughput:rebuffer_ratio | 0.002555 | 6.56 | True |
| dashjs_throughput:vmaf_mean | 3.029 | 18.61 | True |
| dashjs_bola:yin_qoe_bitrate | 533.7 | 19.83 | True |
| dashjs_bola:vmaf_mean | 4.863 | 24.06 | True |
| robustmpc:yin_qoe_bitrate | 655.4 | 31.79 | True |
| robustmpc:rebuffer_ratio | 0.01715 | 21.57 | True |
| robustmpc:vmaf_mean | 2.056 | 20.61 | True |
| fugu:yin_qoe_bitrate | 687.4 | 5.48 | True |
| fugu:rebuffer_ratio | 0.03642 | 21.14 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001234 | 3.32 | - |
| (fugu:vmaf_mean, descriptive) | -0.02038 | -0.31 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -21.31, 95% CI [-42.29, -0.4368]
- vmaf_p5 vs fugu: ML advantage -2.786, 95% CI [-3.144, -2.442]
- redownload_bytes vs fugu: ML advantage -9.991e+05, 95% CI [-1.342e+06, -6.725e+05]
- total_bytes vs dashjs_throughput: ML advantage -3.485e+06, 95% CI [-3.868e+06, -3.116e+06]
- total_bytes vs dashjs_bola: ML advantage -4.524e+06, 95% CI [-4.925e+06, -4.145e+06]
- total_bytes vs robustmpc: ML advantage -2.117e+06, 95% CI [-2.421e+06, -1.811e+06]
- ssim_db_mean vs fugu: ML advantage -0.02932, 95% CI [-0.051, -0.008273]
- ssim_db_abs_change vs fugu: ML advantage -0.02202, 95% CI [-0.03068, -0.01271]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4109 | 3661 | 448.3 | [402, 495.4] | 23.98 | 18.69 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.00472 | 0.007276 | 0.002555 | [0.001768, 0.003302] | 0.0003898 | 6.556 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.4 | 90.37 | 3.029 | [2.722, 3.355] | 0.1628 | 18.61 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4109 | 3576 | 533.7 | [481.6, 587.2] | 26.91 | 19.83 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.4 | 88.53 | 4.863 | [4.475, 5.266] | 0.2021 | 24.06 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4109 | 3454 | 655.4 | [614.8, 696] | 20.62 | 31.79 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.00472 | 0.02187 | 0.01715 | [0.01564, 0.0187] | 0.0007949 | 21.57 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.4 | 91.34 | 2.056 | [1.863, 2.252] | 0.09976 | 20.61 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4109 | 3422 | 687.4 | [480.5, 963.5] | 125.6 | 5.475 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.00472 | 0.04114 | 0.03642 | [0.03315, 0.03993] | 0.001722 | 21.14 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.00472 | 0.005955 | 0.001234 | [0.0004695, 0.001937] | 0.0003722 | 3.317 | 0.00130 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.4 | 93.42 | -0.02038 | [-0.1518, 0.1004] | 0.06476 | -0.3148 | 0.61564 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 448.3 [402, 495.4] | -17.78 [-62.74, 32.88] | 914.3 [853.1, 977] | n/a | 12.24 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002555 [0.001768, 0.003302] | 0.0003562 [0.0001922, 0.0005539] | 0.004755 [0.003202, 0.006195] | n/a | 9.2 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.029 [2.722, 3.355] | 0.1431 [-0.1264, 0.4933] | 5.914 [5.458, 6.382] | n/a | 3.029 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 533.7 [481.6, 587.2] | 21.29 [-30.22, 78.89] | 1046 [977.5, 1116] | n/a | 14.93 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.863 [4.475, 5.266] | 0.5132 [0.1948, 0.9033] | 9.212 [8.715, 9.731] | n/a | 4.863 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 655.4 [614.8, 696] | 181.3 [150.6, 214.1] | 1129 [1077, 1181] | n/a | 18.97 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01715 [0.01564, 0.0187] | 0.001053 [0.0006477, 0.001507] | 0.03324 [0.03072, 0.03576] | n/a | 61.73 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.056 [1.863, 2.252] | -0.0858 [-0.1551, -0.008702] | 4.198 [3.909, 4.495] | n/a | 2.056 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 687.4 [480.5, 963.5] | 7.299 [-8.197, 23.84] | 1368 [953.6, 1902] | n/a | 20.09 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03642 [0.03315, 0.03993] | 0.001497 [0.0009463, 0.002135] | 0.07134 [0.06627, 0.07699] | n/a | 131.1 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | -17.78 [-62.74, 32.88] | 0.0003562 [0.0001922, 0.0005539] | 0.1431 [-0.1264, 0.4933] | 21.29 [-30.22, 78.89] | 0.5132 [0.1948, 0.9033] | 181.3 [150.6, 214.1] | 0.001053 [0.0006477, 0.001507] | -0.0858 [-0.1551, -0.008702] | 7.299 [-8.197, 23.84] | 0.001497 [0.0009463, 0.002135] |
| slow | 600 | 914.3 [853.1, 977] | 0.004755 [0.003202, 0.006195] | 5.914 [5.458, 6.382] | 1046 [977.5, 1116] | 9.212 [8.715, 9.731] | 1129 [1077, 1181] | 0.03324 [0.03072, 0.03576] | 4.198 [3.909, 4.495] | 1368 [953.6, 1902] | 0.07134 [0.06627, 0.07699] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4109 [4007, 4214] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 448.3 [402, 495.4] | 533.7 [481.6, 587.2] | 655.4 [614.8, 696] | 687.4 [480.5, 963.5] |
| rebuffer_ratio (lower better) | 0.00472 [0.003337, 0.006322] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.002555 [0.001768, 0.003302] | 0.001234 [0.0004695, 0.001937] | 0.01715 [0.01564, 0.0187] | 0.03642 [0.03315, 0.03993] |
| vmaf_mean | 93.4 [92.96, 93.81] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 3.029 [2.722, 3.355] | 4.863 [4.475, 5.266] | 2.056 [1.863, 2.252] | -0.02038 [-0.1518, 0.1004] |
| p1203_o46 | 4.079 [4.042, 4.116] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.353 [0.3244, 0.3818] | 0.4236 [0.3898, 0.4568] | 0.4762 [0.4446, 0.5077] | 0.5656 [0.5268, 0.6045] |
| stall_count (lower better) | 0.4954 [0.3654, 0.6504] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.4838 [0.4025, 0.5633] | 0.2929 [0.2254, 0.3575] | 1.336 [1.22, 1.45] | 3.455 [3.221, 3.687] |
| stall_duration_s (lower better) | 0.5765 [0.3794, 0.8104] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.2566 [0.1609, 0.3434] | 0.109 [0.01281, 0.1943] | 1.851 [1.675, 2.033] | 7.739 [4.26, 12.4] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4308 [4214, 4403] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 375.5 [334.3, 417.4] | 445.7 [400.9, 491.7] | 340.9 [311.4, 370.7] | -21.31 [-42.29, -0.4368] |
| switch_count (lower better) | 5.25 [5.022, 5.485] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 0.9137 [0.6404, 1.185] | 2.574 [2.187, 2.949] | 7.355 [7.019, 7.7] | 7.84 [7.457, 8.22] |
| switch_magnitude_rungs (lower better) | 7.799 [7.542, 8.058] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 3.952 [3.516, 4.391] | 7.662 [6.965, 8.339] | 9.612 [9.21, 10.02] | 10.38 [9.847, 10.93] |
| switch_magnitude_kbps (lower better) | 7259 [7053, 7472] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 3066 [2684, 3444] | 4312 [3858, 4770] | 9911 [9491, 1.033e+04] | 1.208e+04 [1.146e+04, 1.269e+04] |
| yin_qoe_vmaf | 88.76 [87.75, 89.66] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 4.501 [4.062, 4.953] | 7.296 [6.723, 7.893] | 6.604 [6.09, 7.12] | 15.86 [8.942, 25.07] |
| worst_stall_s (lower better) | 0.242 [0.1875, 0.3011] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.1861 [0.1346, 0.2383] | 0.1446 [0.09334, 0.1951] | 1.122 [1.011, 1.236] | 1.759 [1.433, 2.158] |
| worst_segment_vmaf | 63.6 [63.01, 64.16] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 7.433 [6.65, 8.213] | 19.83 [18.6, 21.06] | 5.886 [5.252, 6.535] | 0.4444 [0.1814, 0.7084] |
| vmaf_p5 | 83.81 [82.96, 84.64] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 5.337 [4.553, 6.14] | 15.87 [14.72, 17] | 3.659 [3.045, 4.294] | -2.786 [-3.144, -2.442] |
| worst_segment_bitrate_kbps | 554.7 [547.5, 561.6] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 94.19 [85.24, 103] | 199.1 [186.6, 211.4] | 88.17 [79.51, 96.97] | 6.392 [3.14, 9.707] |
| worst_switch_step_rungs (lower better) | 2.686 [2.64, 2.731] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 1.448 [1.387, 1.51] | 1.968 [1.897, 2.04] | 1.166 [1.102, 1.231] | 1.406 [1.349, 1.463] |
| redownload_bytes (lower better) | 3.353e+06 [3.151e+06, 3.558e+06] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | -7.111e+04 [-4.633e+05, 3.133e+05] | 1.309e+05 [-2.712e+05, 5.236e+05] | 9.256e+05 [5.291e+05, 1.316e+06] | -9.991e+05 [-1.342e+06, -6.725e+05] |
| total_bytes (lower better) | 5.733e+07 [5.6e+07, 5.866e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | -3.485e+06 [-3.868e+06, -3.116e+06] | -4.524e+06 [-4.925e+06, -4.145e+06] | -2.117e+06 [-2.421e+06, -1.811e+06] | 3.484e+05 [-3.588e+04, 7.314e+05] |
| ssim_db_mean | 19.02 [18.93, 19.11] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.4703 [0.4228, 0.5201] | 0.6662 [0.6086, 0.7259] | 0.3758 [0.3451, 0.4066] | -0.02932 [-0.051, -0.008273] |
| ssim_db_abs_change (lower better) | 0.697 [0.6902, 0.7039] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1471 [0.1357, 0.1586] | 0.2481 [0.2301, 0.2658] | 0.0142 [0.006191, 0.0222] | -0.02202 [-0.03068, -0.01271] |
| puffer_objective | 18.1 [17.94, 18.25] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.7171 [0.6452, 0.7897] | 0.953 [0.868, 1.041] | 1.13 [1.037, 1.227] | 3.045 [1.66, 4.894] |
| ssim_db_switch_part (lower better) | 0.1869 [0.1815, 0.1926] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.1308 [0.1186, 0.143] | 0.2521 [0.2314, 0.2724] | 0.1452 [0.1365, 0.1542] | 0.1424 [0.1312, 0.1542] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.5579 [0.344, 0.8087] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.273 (ub 1.613) | 0.7975 (ub 1.012) | 5.921 (ub 6.353) | 11.08 (ub 12.02) |
| stall_duration_s_p99 | 9.1 [5.837, 33.88] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | 1.923 (ub 3.975) | -2.429 (ub -0.3101) | 6.911 (ub 15.69) | 27.5 (ub 40.92) |
| stall_duration_s_max | 71.4 [39.65, 71.4] | 77.32 [39.91, 77.32] | 75.79 [39.9, 75.79] | 62.2 [36.46, 62.2] | 1729 [287.5, 1729] | 5.918 (ub 5.918) | 4.385 (ub 4.385) | -9.199 (ub -0.2914) | 1657 (ub 1684) |
| startup_time_s_p90 | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 0 (ub 0.0147) | 0 (ub 0.0147) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.138 [4.553, 10.53] | 5.69 [4.405, 7.137] | 5.69 [4.405, 7.137] | 6.138 [4.553, 10.53] | 6.138 [4.553, 10.53] | -0.4478 (ub 0.5756) | -0.4478 (ub 0.5756) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.89 [12.93, 22.89] | 14.91 [8.692, 14.91] | 14.91 [8.692, 14.91] | 22.89 [12.93, 22.89] | 22.89 [12.93, 22.89] | -7.978 (ub 0) | -7.978 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 4)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / redownload_bytes / fugu: ML advantage -9.991e+05, p 1.9e-09, Holm 1.5e-07
- pooled / total_bytes / dashjs_throughput: ML advantage -3.485e+06, p 1.8e-74, Holm 1.4e-72
- pooled / total_bytes / dashjs_bola: ML advantage -4.524e+06, p 2.3e-115, Holm 1.8e-113
- pooled / total_bytes / robustmpc: ML advantage -2.117e+06, p 1.4e-42, Holm 1.1e-40
(uncorrected one-sided 0.05 cells, descriptive: 6 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 448.3 [402, 495.4], p 0.0001 | 533.7 [481.6, 587.2], p 0.0001 | 655.4 [614.8, 696], p 0.0001 | 687.4 [480.5, 963.5], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 570.9 [514.3, 628], p 0.0001 | 706.2 [639.4, 773.4], p 0.0001 | 1052 [999.9, 1105], p 0.0001 | 1171 [953.8, 1459], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 461.3 [412.6, 510.5], p 0.0001 | 537.9 [484.2, 593.7], p 0.0001 | 766.5 [718.3, 814.9], p 0.0001 | 1152 [737, 1706], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 374.6 [334.5, 415.6], p 0.0001 | 442.5 [397.7, 488.7], p 0.0001 | 546 [509.7, 582.3], p 0.0001 | 608.7 [401.3, 885.3], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
