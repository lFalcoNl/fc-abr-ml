# R16 SEL descriptive (r16_final_c12_bro0.0188_lrs0.96): PASS

Candidate r16_final_c12_bro0.0188_lrs0.96. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.55. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 331.1 | 17.36 | True |
| dashjs_throughput:rebuffer_ratio | 0.003687 | 10.36 | True |
| dashjs_throughput:vmaf_mean | 2.924 | 18.40 | True |
| dashjs_bola:yin_qoe_bitrate | 416.6 | 19.20 | True |
| dashjs_bola:vmaf_mean | 4.759 | 24.09 | True |
| robustmpc:yin_qoe_bitrate | 538.2 | 33.89 | True |
| robustmpc:rebuffer_ratio | 0.01828 | 22.88 | True |
| robustmpc:vmaf_mean | 1.952 | 20.34 | True |
| fugu:yin_qoe_bitrate | 570.3 | 4.55 | True |
| fugu:rebuffer_ratio | 0.03755 | 21.42 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.002366 | 6.82 | - |
| (fugu:vmaf_mean, descriptive) | -0.1247 | -1.92 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -162.3, 95% CI [-186.7, -138.5]
- vmaf_p5 vs fugu: ML advantage -1.754, 95% CI [-2.086, -1.423]
- ssim_db_mean vs fugu: ML advantage -0.1114, 95% CI [-0.1349, -0.08799]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3992 | 3661 | 331.1 | [294.6, 369] | 19.07 | 17.36 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003588 | 0.007276 | 0.003687 | [0.002979, 0.004371] | 0.000356 | 10.36 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.29 | 90.37 | 2.924 | [2.624, 3.245] | 0.1589 | 18.4 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3992 | 3576 | 416.6 | [374.7, 459.8] | 21.69 | 19.2 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.29 | 88.53 | 4.759 | [4.377, 5.149] | 0.1976 | 24.09 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3992 | 3454 | 538.2 | [507, 569.9] | 15.88 | 33.89 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003588 | 0.02187 | 0.01828 | [0.01675, 0.01984] | 0.0007988 | 22.88 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.29 | 91.34 | 1.952 | [1.765, 2.142] | 0.09596 | 20.34 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3992 | 3422 | 570.3 | [361.9, 845.5] | 125.4 | 4.547 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003588 | 0.04114 | 0.03755 | [0.0342, 0.0411] | 0.001753 | 21.42 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003588 | 0.005955 | 0.002366 | [0.001657, 0.003012] | 0.0003469 | 6.821 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.29 | 93.42 | -0.1247 | [-0.2577, -0.004122] | 0.06509 | -1.915 | 0.97910 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 331.1 [294.6, 369] | 17.01 [-22.71, 62.97] | 645.3 [595.8, 696.5] | n/a | 9.045 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.003687 [0.002979, 0.004371] | 0.0003593 [0.0001969, 0.0005561] | 0.007015 [0.005648, 0.008326] | n/a | 13.27 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.924 [2.624, 3.245] | 0.2939 [0.02763, 0.6392] | 5.555 [5.103, 6.021] | n/a | 2.924 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 416.6 [374.7, 459.8] | 56.09 [11.23, 106.7] | 777.1 [722.1, 834.3] | n/a | 11.65 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.759 [4.377, 5.149] | 0.6641 [0.3516, 1.049] | 8.853 [8.352, 9.369] | n/a | 4.759 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 538.2 [507, 569.9] | 216.1 [189.2, 244.4] | 860.4 [818.4, 901.7] | n/a | 15.58 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01828 [0.01675, 0.01984] | 0.001056 [0.0006531, 0.001509] | 0.0355 [0.03311, 0.03793] | n/a | 65.8 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.952 [1.765, 2.142] | 0.06506 [-0.00263, 0.14] | 3.839 [3.548, 4.136] | n/a | 1.952 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 570.3 [361.9, 845.5] | 42.1 [21.35, 61.55] | 1098 [683.5, 1631] | n/a | 16.67 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03755 [0.0342, 0.0411] | 0.0015 [0.0009524, 0.00214] | 0.0736 [0.06846, 0.07929] | n/a | 135.2 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 17.01 [-22.71, 62.97] | 0.0003593 [0.0001969, 0.0005561] | 0.2939 [0.02763, 0.6392] | 56.09 [11.23, 106.7] | 0.6641 [0.3516, 1.049] | 216.1 [189.2, 244.4] | 0.001056 [0.0006531, 0.001509] | 0.06506 [-0.00263, 0.14] | 42.1 [21.35, 61.55] | 0.0015 [0.0009524, 0.00214] |
| slow | 600 | 645.3 [595.8, 696.5] | 0.007015 [0.005648, 0.008326] | 5.555 [5.103, 6.021] | 777.1 [722.1, 834.3] | 8.853 [8.352, 9.369] | 860.4 [818.4, 901.7] | 0.0355 [0.03311, 0.03793] | 3.839 [3.548, 4.136] | 1098 [683.5, 1631] | 0.0736 [0.06846, 0.07929] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3992 [3885, 4101] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 331.1 [294.6, 369] | 416.6 [374.7, 459.8] | 538.2 [507, 569.9] | 570.3 [361.9, 845.5] |
| rebuffer_ratio (lower better) | 0.003588 [0.002274, 0.005129] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.003687 [0.002979, 0.004371] | 0.002366 [0.001657, 0.003012] | 0.01828 [0.01675, 0.01984] | 0.03755 [0.0342, 0.0411] |
| vmaf_mean | 93.29 [92.85, 93.71] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 2.924 [2.624, 3.245] | 4.759 [4.377, 5.149] | 1.952 [1.765, 2.142] | -0.1247 [-0.2577, -0.004122] |
| p1203_o46 | 4.1 [4.065, 4.135] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.3739 [0.3458, 0.402] | 0.4445 [0.4114, 0.4775] | 0.4971 [0.4659, 0.5284] | 0.5865 [0.5476, 0.6251] |
| stall_count (lower better) | 0.3258 [0.2083, 0.4721] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.6533 [0.5792, 0.7296] | 0.4625 [0.4062, 0.5175] | 1.506 [1.39, 1.622] | 3.624 [3.38, 3.867] |
| stall_duration_s (lower better) | 0.4522 [0.2677, 0.6753] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.3808 [0.2937, 0.4621] | 0.2333 [0.1442, 0.3128] | 1.976 [1.799, 2.155] | 7.864 [4.39, 12.52] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4167 [4068, 4268] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 234.5 [201.1, 269.3] | 304.8 [268.8, 342.2] | 199.9 [177.4, 223.3] | -162.3 [-186.7, -138.5] |
| switch_count (lower better) | 4.442 [4.225, 4.664] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 1.721 [1.462, 1.978] | 3.382 [3.013, 3.741] | 8.162 [7.829, 8.501] | 8.647 [8.255, 9.031] |
| switch_magnitude_rungs (lower better) | 6.977 [6.768, 7.195] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 4.775 [4.334, 5.216] | 8.485 [7.768, 9.186] | 10.43 [10.01, 10.86] | 11.2 [10.63, 11.78] |
| switch_magnitude_kbps (lower better) | 6414 [6236, 6594] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 3911 [3518, 4311] | 5157 [4678, 5642] | 1.076e+04 [1.032e+04, 1.119e+04] | 1.293e+04 [1.227e+04, 1.359e+04] |
| yin_qoe_vmaf | 88.95 [87.98, 89.82] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 4.694 [4.261, 5.148] | 7.489 [6.924, 8.083] | 6.796 [6.279, 7.314] | 16.05 [9.141, 25.28] |
| worst_stall_s (lower better) | 0.1637 [0.117, 0.2153] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.2644 [0.2209, 0.3096] | 0.2229 [0.176, 0.27] | 1.2 [1.09, 1.313] | 1.838 [1.509, 2.24] |
| worst_segment_vmaf | 63.82 [63.23, 64.37] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 7.646 [6.853, 8.434] | 20.04 [18.8, 21.28] | 6.099 [5.461, 6.759] | 0.6578 [0.4122, 0.9078] |
| vmaf_p5 | 84.85 [83.98, 85.68] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 6.37 [5.579, 7.172] | 16.9 [15.74, 18.04] | 4.691 [4.081, 5.329] | -1.754 [-2.086, -1.423] |
| worst_segment_bitrate_kbps | 560.5 [553.7, 567.1] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 100 [90.84, 109.2] | 205 [192.3, 217.5] | 94.01 [85.2, 103] | 12.23 [8.999, 15.57] |
| worst_switch_step_rungs (lower better) | 3.155 [3.08, 3.23] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 0.9796 [0.9171, 1.04] | 1.499 [1.414, 1.583] | 0.6971 [0.6388, 0.7558] | 0.9371 [0.8817, 0.9929] |
| redownload_bytes (lower better) | 3.491e+05 [3.295e+05, 3.684e+05] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | 2.933e+06 [2.69e+06, 3.173e+06] | 3.135e+06 [2.883e+06, 3.386e+06] | 3.93e+06 [3.684e+06, 4.182e+06] | 2.005e+06 [1.833e+06, 2.176e+06] |
| total_bytes (lower better) | 5.25e+07 [5.125e+07, 5.378e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | 1.342e+06 [9.423e+05, 1.733e+06] | 3.023e+05 [-1.018e+05, 6.891e+05] | 2.709e+06 [2.369e+06, 3.055e+06] | 5.175e+06 [4.742e+06, 5.612e+06] |
| ssim_db_mean | 18.93 [18.84, 19.03] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.3883 [0.3446, 0.4344] | 0.5842 [0.5315, 0.6391] | 0.2937 [0.2667, 0.3206] | -0.1114 [-0.1349, -0.08799] |
| ssim_db_abs_change (lower better) | 0.6783 [0.6723, 0.6847] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1657 [0.1535, 0.1779] | 0.2668 [0.248, 0.2853] | 0.03284 [0.02407, 0.04165] | -0.003374 [-0.01246, 0.006149] |
| puffer_objective | 18.09 [17.94, 18.23] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.703 [0.6358, 0.7718] | 0.9389 [0.8597, 1.021] | 1.116 [1.025, 1.207] | 3.031 [1.645, 4.886] |
| ssim_db_switch_part (lower better) | 0.1581 [0.1545, 0.162] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.1596 [0.1473, 0.1719] | 0.2809 [0.26, 0.3014] | 0.174 [0.1651, 0.1831] | 0.1712 [0.1593, 0.1835] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.001961 [0, 0.1546] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.829 (ub 2.112) | 1.353 (ub 1.449) | 6.477 (ub 6.867) | 11.63 (ub 12.6) |
| stall_duration_s_p99 | 9.768 [4.912, 29.86] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | 1.255 (ub 4.672) | -3.097 (ub 1.151) | 6.243 (ub 16.18) | 26.83 (ub 42.17) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 331.1 [294.6, 369], p 0.0001 | 416.6 [374.7, 459.8], p 0.0001 | 538.2 [507, 569.9], p 0.0001 | 570.3 [361.9, 845.5], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 487.6 [441.8, 535.2], p 0.0001 | 622.9 [567.1, 680.6], p 0.0001 | 968.5 [925.6, 1012], p 0.0001 | 1087 [871.4, 1372], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 351.6 [313.1, 391.7], p 0.0001 | 428.2 [384.4, 474], p 0.0001 | 656.8 [617.9, 695.6], p 0.0001 | 1042 [625.9, 1595], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 269.4 [238.2, 301.7], p 0.0001 | 337.3 [301.8, 374.3], p 0.0001 | 440.8 [413.1, 468.8], p 0.0001 | 503.5 [294.8, 778], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
