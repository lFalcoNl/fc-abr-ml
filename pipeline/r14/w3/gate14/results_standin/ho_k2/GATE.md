# R15 SEL development gate (ho_k2; SEL rows, results_standin dir): PASS  [title corrected; content unchanged]

Candidate ho_k2. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git 6f48192f (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.36. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 361 | 17.84 | True |
| dashjs_throughput:rebuffer_ratio | 0.002676 | 7.10 | True |
| dashjs_throughput:vmaf_mean | 2.997 | 18.62 | True |
| dashjs_bola:yin_qoe_bitrate | 439.2 | 18.91 | True |
| dashjs_bola:vmaf_mean | 4.676 | 23.88 | True |
| robustmpc:yin_qoe_bitrate | 578.6 | 34.43 | True |
| robustmpc:rebuffer_ratio | 0.01735 | 20.08 | True |
| robustmpc:vmaf_mean | 2.067 | 20.25 | True |
| fugu:yin_qoe_bitrate | 581.3 | 4.36 | True |
| fugu:rebuffer_ratio | 0.03568 | 21.32 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001174 | 3.17 | - |
| (fugu:vmaf_mean, descriptive) | 0.04073 | 0.63 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -114.5, 95% CI [-137.5, -92.13]
- vmaf_p5 vs fugu: ML advantage -1.439, 95% CI [-1.757, -1.123]
- ssim_db_mean vs fugu: ML advantage -0.06776, 95% CI [-0.09018, -0.04596]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.93 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4048 | 3687 | 361 | [322, 401.2] | 20.23 | 17.84 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003687 | 0.006363 | 0.002676 | [0.001925, 0.003404] | 0.0003769 | 7.099 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.46 | 90.46 | 2.997 | [2.687, 3.317] | 0.161 | 18.62 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4048 | 3609 | 439.2 | [393.8, 485.4] | 23.22 | 18.91 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.46 | 88.78 | 4.676 | [4.301, 5.065] | 0.1958 | 23.88 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4048 | 3469 | 578.6 | [545.3, 612.3] | 16.81 | 34.43 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003687 | 0.02104 | 0.01735 | [0.01566, 0.01909] | 0.0008643 | 20.08 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.46 | 91.39 | 2.067 | [1.869, 2.269] | 0.1021 | 20.25 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4048 | 3467 | 581.3 | [376.5, 886.5] | 133.5 | 4.355 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003687 | 0.03937 | 0.03568 | [0.03247, 0.03904] | 0.001674 | 21.32 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003687 | 0.004861 | 0.001174 | [0.0004226, 0.001886] | 0.0003707 | 3.167 | 0.00180 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.46 | 93.42 | 0.04073 | [-0.09115, 0.1603] | 0.0645 | 0.6315 | 0.25927 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 361 [322, 401.2] | 34.81 [-7.874, 84.55] | 687.1 [634.4, 740.7] | n/a | 9.79 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002676 [0.001925, 0.003404] | 0.0002403 [0.0001283, 0.0003746] | 0.005111 [0.003652, 0.006567] | n/a | 9.633 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.997 [2.687, 3.317] | 0.3277 [0.04869, 0.6883] | 5.667 [5.207, 6.124] | n/a | 2.997 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 439.2 [393.8, 485.4] | 51.65 [4.672, 106.4] | 826.7 [765.5, 889] | n/a | 12.17 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.676 [4.301, 5.065] | 0.5626 [0.2585, 0.9431] | 8.79 [8.296, 9.287] | n/a | 4.676 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 578.6 [545.3, 612.3] | 234.2 [206.7, 264] | 922.9 [877.3, 968.5] | n/a | 16.68 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01735 [0.01566, 0.01909] | 0.001253 [0.0006718, 0.001956] | 0.03345 [0.03064, 0.03635] | n/a | 62.47 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.067 [1.869, 2.269] | 0.04689 [-0.009035, 0.1105] | 4.087 [3.763, 4.414] | n/a | 2.067 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 581.3 [376.5, 886.5] | 59.6 [39.71, 78.83] | 1103 [696.6, 1686] | n/a | 16.77 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03568 [0.03247, 0.03904] | 0.001157 [0.0006125, 0.001806] | 0.07021 [0.06533, 0.07558] | n/a | 128.5 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 34.81 [-7.874, 84.55] | 0.0002403 [0.0001283, 0.0003746] | 0.3277 [0.04869, 0.6883] | 51.65 [4.672, 106.4] | 0.5626 [0.2585, 0.9431] | 234.2 [206.7, 264] | 0.001253 [0.0006718, 0.001956] | 0.04689 [-0.009035, 0.1105] | 59.6 [39.71, 78.83] | 0.001157 [0.0006125, 0.001806] |
| slow | 600 | 687.1 [634.4, 740.7] | 0.005111 [0.003652, 0.006567] | 5.667 [5.207, 6.124] | 826.7 [765.5, 889] | 8.79 [8.296, 9.287] | 922.9 [877.3, 968.5] | 0.03345 [0.03064, 0.03635] | 4.087 [3.763, 4.414] | 1103 [696.6, 1686] | 0.07021 [0.06533, 0.07558] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4048 [3942, 4156] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 361 [322, 401.2] | 439.2 [393.8, 485.4] | 578.6 [545.3, 612.3] | 581.3 [376.5, 886.5] |
| rebuffer_ratio (lower better) | 0.003687 [0.002387, 0.005193] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002676 [0.001925, 0.003404] | 0.001174 [0.0004226, 0.001886] | 0.01735 [0.01566, 0.01909] | 0.03568 [0.03247, 0.03904] |
| vmaf_mean | 93.46 [93.02, 93.87] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.997 [2.687, 3.317] | 4.676 [4.301, 5.065] | 2.067 [1.869, 2.269] | 0.04073 [-0.09115, 0.1603] |
| p1203_o46 | 4.112 [4.076, 4.147] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3543 [0.3256, 0.383] | 0.4307 [0.3963, 0.4659] | 0.4884 [0.4565, 0.5199] | 0.5643 [0.5248, 0.6033] |
| stall_count (lower better) | 0.3608 [0.2392, 0.51] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4758 [0.4058, 0.5458] | 0.3025 [0.2433, 0.36] | 1.307 [1.194, 1.421] | 3.344 [3.11, 3.577] |
| stall_duration_s (lower better) | 0.4565 [0.2783, 0.6711] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2829 [0.1957, 0.369] | 0.1137 [0.02093, 0.2001] | 1.889 [1.694, 2.089] | 7.301 [3.911, 12.4] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4222 [4122, 4322] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 272.9 [238.8, 308.7] | 337.5 [299.3, 377.3] | 245.8 [221.9, 269.9] | -114.5 [-137.5, -92.13] |
| switch_count (lower better) | 4.393 [4.17, 4.621] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.663 [1.387, 1.936] | 3.283 [2.909, 3.659] | 8.063 [7.715, 8.407] | 8.741 [8.335, 9.14] |
| switch_magnitude_rungs (lower better) | 7.012 [6.798, 7.231] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.646 [4.179, 5.12] | 8.419 [7.689, 9.154] | 10.26 [9.818, 10.69] | 11.13 [10.57, 11.71] |
| switch_magnitude_kbps (lower better) | 6499 [6317, 6682] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3778 [3368, 4199] | 5003 [4507, 5488] | 1.071e+04 [1.025e+04, 1.118e+04] | 1.278e+04 [1.214e+04, 1.342e+04] |
| yin_qoe_vmaf | 89.21 [88.25, 90.08] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.534 [4.103, 4.984] | 7.179 [6.615, 7.758] | 6.706 [6.177, 7.245] | 15.09 [8.341, 25.21] |
| worst_stall_s (lower better) | 0.1748 [0.1253, 0.2302] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.2075 [0.1541, 0.2619] | 0.1262 [0.07446, 0.1748] | 1.152 [1.02, 1.295] | 1.694 [1.387, 2.086] |
| worst_segment_vmaf | 63.9 [63.32, 64.45] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.343 [6.54, 8.15] | 19.77 [18.53, 21.01] | 5.866 [5.193, 6.549] | 0.5695 [0.3064, 0.8156] |
| vmaf_p5 | 85.28 [84.43, 86.11] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 6.533 [5.737, 7.352] | 16.54 [15.38, 17.69] | 5.009 [4.352, 5.665] | -1.439 [-1.757, -1.123] |
| worst_segment_bitrate_kbps | 562.1 [555.2, 568.6] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 95.44 [86.13, 105] | 200.7 [188.2, 213.5] | 93.35 [83.74, 102.9] | 12.31 [8.783, 15.96] |
| worst_switch_step_rungs (lower better) | 3.204 [3.128, 3.28] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.93 [0.8675, 0.9934] | 1.458 [1.372, 1.546] | 0.6392 [0.5775, 0.7008] | 0.8958 [0.8417, 0.95] |
| redownload_bytes (lower better) | 3.532e+05 [3.333e+05, 3.736e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.895e+06 [2.647e+06, 3.143e+06] | 3.045e+06 [2.79e+06, 3.298e+06] | 4.069e+06 [3.806e+06, 4.333e+06] | 2.064e+06 [1.887e+06, 2.241e+06] |
| total_bytes (lower better) | 5.318e+07 [5.192e+07, 5.444e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 8.082e+05 [3.977e+05, 1.207e+06] | -1.602e+05 [-5.713e+05, 2.295e+05] | 2.297e+06 [1.953e+06, 2.646e+06] | 4.688e+06 [4.284e+06, 5.102e+06] |
| ssim_db_mean | 18.98 [18.89, 19.07] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.4198 [0.3755, 0.4659] | 0.5991 [0.5449, 0.6545] | 0.3332 [0.3048, 0.3618] | -0.06776 [-0.09018, -0.04596] |
| ssim_db_abs_change (lower better) | 0.6796 [0.6734, 0.686] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1627 [0.15, 0.1755] | 0.2696 [0.25, 0.2893] | 0.03815 [0.02863, 0.04765] | -0.004339 [-0.01358, 0.0051] |
| puffer_objective | 18.13 [17.98, 18.27] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.6924 [0.6249, 0.7617] | 0.9087 [0.8274, 0.9908] | 1.126 [1.03, 1.224] | 2.848 [1.497, 4.886] |
| ssim_db_switch_part (lower better) | 0.1607 [0.1569, 0.1646] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1546 [0.142, 0.1676] | 0.2812 [0.2599, 0.3029] | 0.1739 [0.1643, 0.1835] | 0.1683 [0.1566, 0.1805] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0 [0, 0.2064] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.473 (ub 1.612) | 1.01 (ub 1.079) | 6.643 (ub 7.323) | 11.73 (ub 12.33) |
| stall_duration_s_p99 | 9.505 [5.234, 26.95] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 0.5606 (ub 4.054) | -2.923 (ub 0.6065) | 8.782 (ub 15.29) | 25.29 (ub 40.84) |
| stall_duration_s_max | 65.89 [33.61, 65.89] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 10.78 (ub 10.78) | 8.55 (ub 8.55) | 19.54 (ub 19.54) | 2115 (ub 2138) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 361 [322, 401.2], p 0.0001 | 439.2 [393.8, 485.4], p 0.0001 | 578.6 [545.3, 612.3], p 0.0001 | 581.3 [376.5, 886.5], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 512.1 [461.9, 562.5], p 0.0001 | 639.3 [578.7, 699.3], p 0.0001 | 1007 [960.6, 1054], p 0.0001 | 1092 [878, 1405], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 375.6 [335.1, 417.6], p 0.0001 | 443.7 [396.2, 491.4], p 0.0001 | 691.9 [650.6, 733.6], p 0.0001 | 1019 [612.6, 1630], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 295.7 [262.4, 330.3], p 0.0001 | 358 [319.1, 397.2], p 0.0001 | 474.6 [445, 503.9], p 0.0001 | 511.2 [306.4, 817.1], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
