# R15 SEL development gate (s2b_f100; SEL rows, results_standin dir): FAIL  [title corrected; content unchanged]

Candidate s2b_f100. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.44. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 489.2 | 19.54 | True |
| dashjs_throughput:rebuffer_ratio | 0.001865 | 4.44 | True |
| dashjs_throughput:vmaf_mean | 3.18 | 19.32 | True |
| dashjs_bola:yin_qoe_bitrate | 567.3 | 20.05 | True |
| dashjs_bola:vmaf_mean | 4.859 | 24.25 | True |
| robustmpc:yin_qoe_bitrate | 706.8 | 32.40 | True |
| robustmpc:rebuffer_ratio | 0.01654 | 19.16 | True |
| robustmpc:vmaf_mean | 2.25 | 21.21 | True |
| fugu:yin_qoe_bitrate | 709.5 | 5.33 | True |
| fugu:rebuffer_ratio | 0.03487 | 21.22 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0003631 | 0.82 | - |
| (fugu:vmaf_mean, descriptive) | 0.2237 | 3.52 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- vmaf_p5 vs fugu: ML advantage -2.178, 95% CI [-2.481, -1.879]
- total_bytes vs dashjs_throughput: ML advantage -1.403e+06, 95% CI [-1.784e+06, -1.037e+06]
- total_bytes vs dashjs_bola: ML advantage -2.371e+06, 95% CI [-2.787e+06, -1.979e+06]
- ssim_db_abs_change vs fugu: ML advantage -0.02589, 95% CI [-0.03459, -0.01694]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.29 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4176 | 3687 | 489.2 | [440.2, 539.3] | 25.03 | 19.54 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004498 | 0.006363 | 0.001865 | [0.001039, 0.002679] | 0.0004196 | 4.445 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.64 | 90.46 | 3.18 | [2.865, 3.507] | 0.1646 | 19.32 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4176 | 3609 | 567.3 | [511.7, 623.3] | 28.29 | 20.05 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.64 | 88.78 | 4.859 | [4.473, 5.255] | 0.2004 | 24.25 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4176 | 3469 | 706.8 | [663.9, 749.4] | 21.81 | 32.4 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004498 | 0.02104 | 0.01654 | [0.01485, 0.01825] | 0.0008635 | 19.16 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.64 | 91.39 | 2.25 | [2.044, 2.461] | 0.1061 | 21.21 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4176 | 3467 | 709.5 | [504.5, 1014] | 133.2 | 5.325 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004498 | 0.03937 | 0.03487 | [0.03172, 0.03817] | 0.001643 | 21.22 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004498 | 0.004861 | 0.0003631 | [-0.0005296, 0.001201] | 0.0004413 | 0.8227 | 0.19998 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.64 | 93.42 | 0.2237 | [0.09223, 0.3419] | 0.0635 | 3.523 | 0.00090 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 489.2 [440.2, 539.3] | 1.521 [-46.7, 56.54] | 976.8 [914.5, 1041] | n/a | 13.27 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001865 [0.001039, 0.002679] | 0.0002313 [0.0001183, 0.0003675] | 0.003499 [0.00183, 0.005096] | n/a | 6.714 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.18 [2.865, 3.507] | 0.2541 [-0.02905, 0.6207] | 6.106 [5.644, 6.562] | n/a | 3.18 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 567.3 [511.7, 623.3] | 18.36 [-34.42, 77.27] | 1116 [1045, 1191] | n/a | 15.72 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.859 [4.473, 5.255] | 0.489 [0.181, 0.8707] | 9.229 [8.742, 9.726] | n/a | 4.859 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 706.8 [663.9, 749.4] | 200.9 [168, 235.7] | 1213 [1158, 1268] | n/a | 20.37 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01654 [0.01485, 0.01825] | 0.001244 [0.0006614, 0.001946] | 0.03184 [0.02895, 0.03476] | n/a | 59.55 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.25 [2.044, 2.461] | -0.02674 [-0.08324, 0.03702] | 4.527 [4.205, 4.855] | n/a | 2.25 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 709.5 [504.5, 1014] | 26.31 [11.13, 42.98] | 1393 [991, 1974] | n/a | 20.47 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03487 [0.03172, 0.03817] | 0.001148 [0.0006098, 0.001793] | 0.0686 [0.0638, 0.07386] | n/a | 125.5 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 1.521 [-46.7, 56.54] | 0.0002313 [0.0001183, 0.0003675] | 0.2541 [-0.02905, 0.6207] | 18.36 [-34.42, 77.27] | 0.489 [0.181, 0.8707] | 200.9 [168, 235.7] | 0.001244 [0.0006614, 0.001946] | -0.02674 [-0.08324, 0.03702] | 26.31 [11.13, 42.98] | 0.001148 [0.0006098, 0.001793] |
| slow | 600 | 976.8 [914.5, 1041] | 0.003499 [0.00183, 0.005096] | 6.106 [5.644, 6.562] | 1116 [1045, 1191] | 9.229 [8.742, 9.726] | 1213 [1158, 1268] | 0.03184 [0.02895, 0.03476] | 4.527 [4.205, 4.855] | 1393 [991, 1974] | 0.0686 [0.0638, 0.07386] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4176 [4073, 4279] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 489.2 [440.2, 539.3] | 567.3 [511.7, 623.3] | 706.8 [663.9, 749.4] | 709.5 [504.5, 1014] |
| rebuffer_ratio (lower better) | 0.004498 [0.003122, 0.00608] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.001865 [0.001039, 0.002679] | 0.0003631 [-0.0005296, 0.001201] | 0.01654 [0.01485, 0.01825] | 0.03487 [0.03172, 0.03817] |
| vmaf_mean | 93.64 [93.21, 94.05] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 3.18 [2.865, 3.507] | 4.859 [4.473, 5.255] | 2.25 [2.044, 2.461] | 0.2237 [0.09223, 0.3419] |
| p1203_o46 | 4.101 [4.064, 4.138] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3436 [0.3144, 0.3727] | 0.42 [0.3849, 0.456] | 0.4777 [0.4458, 0.5093] | 0.5537 [0.5145, 0.5928] |
| stall_count (lower better) | 0.5025 [0.3683, 0.66] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.3342 [0.25, 0.4175] | 0.1608 [0.08, 0.2375] | 1.165 [1.046, 1.283] | 3.203 [2.975, 3.433] |
| stall_duration_s (lower better) | 0.55 [0.3573, 0.777] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.1894 [0.08904, 0.2849] | 0.02017 [-0.0942, 0.1234] | 1.796 [1.599, 1.998] | 7.208 [3.821, 12.3] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4370 [4277, 4465] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 421.1 [378.3, 465.2] | 485.7 [437.9, 533.5] | 394 [361.9, 425.8] | 33.71 [14.09, 53.03] |
| switch_count (lower better) | 5.031 [4.786, 5.278] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.025 [0.7467, 1.301] | 2.646 [2.275, 3.023] | 7.426 [7.088, 7.765] | 8.103 [7.72, 8.488] |
| switch_magnitude_rungs (lower better) | 7.747 [7.483, 8.012] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 3.911 [3.452, 4.377] | 7.684 [6.975, 8.413] | 9.523 [9.1, 9.953] | 10.4 [9.876, 10.94] |
| switch_magnitude_kbps (lower better) | 7280 [7059, 7503] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 2997 [2599, 3405] | 4223 [3752, 4693] | 9931 [9481, 1.038e+04] | 1.2e+04 [1.14e+04, 1.261e+04] |
| yin_qoe_vmaf | 89.17 [88.18, 90.06] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.487 [4.046, 4.948] | 7.132 [6.544, 7.73] | 6.659 [6.137, 7.2] | 15.04 [8.312, 25.13] |
| worst_stall_s (lower better) | 0.207 [0.1587, 0.2606] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.1753 [0.1232, 0.2296] | 0.09405 [0.04124, 0.1443] | 1.119 [0.9905, 1.259] | 1.661 [1.356, 2.053] |
| worst_segment_vmaf | 63.66 [63.06, 64.22] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.098 [6.292, 7.9] | 19.53 [18.29, 20.77] | 5.621 [4.951, 6.303] | 0.3245 [0.08283, 0.5733] |
| vmaf_p5 | 84.54 [83.7, 85.36] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 5.793 [4.991, 6.618] | 15.8 [14.66, 16.95] | 4.27 [3.625, 4.916] | -2.178 [-2.481, -1.879] |
| worst_segment_bitrate_kbps | 558.6 [551.6, 565.4] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 92.01 [82.64, 101.5] | 197.2 [184.6, 210.1] | 89.93 [80.29, 99.36] | 8.882 [5.422, 12.39] |
| worst_switch_step_rungs (lower better) | 2.754 [2.699, 2.809] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 1.38 [1.313, 1.446] | 1.908 [1.829, 1.987] | 1.089 [1.022, 1.157] | 1.346 [1.287, 1.404] |
| redownload_bytes (lower better) | 7.054e+05 [6.583e+05, 7.542e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.543e+06 [2.284e+06, 2.803e+06] | 2.693e+06 [2.426e+06, 2.957e+06] | 3.716e+06 [3.44e+06, 3.993e+06] | 1.712e+06 [1.518e+06, 1.904e+06] |
| total_bytes (lower better) | 5.54e+07 [5.42e+07, 5.661e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | -1.403e+06 [-1.784e+06, -1.037e+06] | -2.371e+06 [-2.787e+06, -1.979e+06] | 8.569e+04 [-1.852e+05, 3.51e+05] | 2.477e+06 [2.227e+06, 2.732e+06] |
| ssim_db_mean | 19.08 [18.99, 19.17] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.5151 [0.4667, 0.5648] | 0.6944 [0.6355, 0.7549] | 0.4285 [0.3959, 0.4608] | 0.02756 [0.006821, 0.04714] |
| ssim_db_abs_change (lower better) | 0.7011 [0.6943, 0.7081] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1412 [0.129, 0.1535] | 0.248 [0.2291, 0.2669] | 0.01659 [0.00786, 0.02541] | -0.02589 [-0.03459, -0.01694] |
| puffer_objective | 18.17 [18.02, 18.32] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.7292 [0.6559, 0.8035] | 0.9455 [0.8561, 1.037] | 1.163 [1.063, 1.264] | 2.885 [1.535, 4.912] |
| ssim_db_switch_part (lower better) | 0.1887 [0.1833, 0.1942] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1266 [0.1139, 0.1398] | 0.2532 [0.2322, 0.2747] | 0.1459 [0.1365, 0.1553] | 0.1403 [0.1294, 0.1518] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.3906 [0.1948, 0.9186] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.082 (ub 1.278) | 0.619 (ub 0.7643) | 6.252 (ub 6.916) | 11.34 (ub 11.93) |
| stall_duration_s_p99 | 9.202 [5.489, 32.19] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 0.8636 (ub 3.365) | -2.62 (ub 0.1224) | 9.085 (ub 13.51) | 25.59 (ub 37.47) |
| stall_duration_s_max | 65.89 [38.78, 65.89] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 10.78 (ub 10.78) | 8.55 (ub 8.55) | 19.54 (ub 19.54) | 2115 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / total_bytes / dashjs_throughput: ML advantage -1.403e+06, p 7.4e-14, Holm 5.9e-12
- pooled / total_bytes / dashjs_bola: ML advantage -2.371e+06, p 3.2e-31, Holm 2.6e-29
(uncorrected one-sided 0.05 cells, descriptive: 4 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 2 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 489.2 [440.2, 539.3], p 0.0001 | 567.3 [511.7, 623.3], p 0.0001 | 706.8 [663.9, 749.4], p 0.0001 | 709.5 [504.5, 1014], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 609 [548.6, 669.7], p 0.0001 | 736.3 [665.1, 806.6], p 0.0001 | 1104 [1047, 1161], p 0.0001 | 1189 [971.7, 1503], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 498.2 [447, 550.2], p 0.0001 | 566.2 [507.3, 624.3], p 0.0001 | 814.5 [763.4, 864.7], p 0.0001 | 1142 [735.3, 1749], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 407.2 [364.6, 451.1], p 0.0001 | 469.6 [421.4, 517.6], p 0.0001 | 586.1 [547.5, 624.5], p 0.0001 | 622.8 [418.5, 927.2], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
