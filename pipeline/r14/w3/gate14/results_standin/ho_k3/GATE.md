# R15 SEL development gate (ho_k3; SEL rows, results_standin dir): PASS  [title corrected; content unchanged]

Candidate ho_k3. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git 6f48192f (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.33. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 357.4 | 17.71 | True |
| dashjs_throughput:rebuffer_ratio | 0.0028 | 7.07 | True |
| dashjs_throughput:vmaf_mean | 3.01 | 18.61 | True |
| dashjs_bola:yin_qoe_bitrate | 435.6 | 18.93 | True |
| dashjs_bola:vmaf_mean | 4.689 | 23.90 | True |
| robustmpc:yin_qoe_bitrate | 575 | 34.19 | True |
| robustmpc:rebuffer_ratio | 0.01748 | 19.96 | True |
| robustmpc:vmaf_mean | 2.079 | 20.26 | True |
| fugu:yin_qoe_bitrate | 577.7 | 4.33 | True |
| fugu:rebuffer_ratio | 0.03581 | 21.30 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001298 | 3.22 | - |
| (fugu:vmaf_mean, descriptive) | 0.05307 | 0.83 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -118, 95% CI [-141.2, -94.87]
- vmaf_p5 vs fugu: ML advantage -1.45, 95% CI [-1.771, -1.126]
- ssim_db_mean vs fugu: ML advantage -0.07009, 95% CI [-0.09259, -0.0478]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.94 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4044 | 3687 | 357.4 | [318.8, 397.5] | 20.18 | 17.71 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003563 | 0.006363 | 0.0028 | [0.001997, 0.003562] | 0.0003958 | 7.073 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.47 | 90.46 | 3.01 | [2.7, 3.332] | 0.1617 | 18.61 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4044 | 3609 | 435.6 | [390.9, 481.1] | 23.01 | 18.93 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.47 | 88.78 | 4.689 | [4.314, 5.078] | 0.1962 | 23.9 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4044 | 3469 | 575 | [541.7, 608.1] | 16.82 | 34.19 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003563 | 0.02104 | 0.01748 | [0.01576, 0.01923] | 0.0008755 | 19.96 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.47 | 91.39 | 2.079 | [1.881, 2.283] | 0.1026 | 20.26 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4044 | 3467 | 577.7 | [373, 883.5] | 133.6 | 4.325 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003563 | 0.03937 | 0.03581 | [0.03258, 0.03919] | 0.001681 | 21.3 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003563 | 0.004861 | 0.001298 | [0.0004706, 0.002066] | 0.0004026 | 3.223 | 0.00160 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.47 | 93.42 | 0.05307 | [-0.07895, 0.172] | 0.06402 | 0.8289 | 0.20248 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 357.4 [318.8, 397.5] | 32.49 [-10.52, 82.2] | 682.3 [630, 735.9] | n/a | 9.693 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.0028 [0.001997, 0.003562] | 0.0002403 [0.0001283, 0.0003746] | 0.005359 [0.003802, 0.006863] | n/a | 10.08 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.01 [2.7, 3.332] | 0.327 [0.04808, 0.6865] | 5.692 [5.228, 6.151] | n/a | 3.01 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 435.6 [390.9, 481.1] | 49.34 [1.925, 104] | 821.8 [762.6, 882.1] | n/a | 12.07 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.689 [4.314, 5.078] | 0.562 [0.2557, 0.9412] | 8.815 [8.326, 9.311] | n/a | 4.689 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 575 [541.7, 608.1] | 231.9 [203.7, 262.1] | 918.1 [872.8, 963.3] | n/a | 16.57 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01748 [0.01576, 0.01923] | 0.001253 [0.0006718, 0.001956] | 0.0337 [0.03086, 0.03659] | n/a | 62.91 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.079 [1.881, 2.283] | 0.0462 [-0.01025, 0.1107] | 4.112 [3.784, 4.442] | n/a | 2.079 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 577.7 [373, 883.5] | 57.28 [37.48, 76.31] | 1098 [691.8, 1680] | n/a | 16.66 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03581 [0.03258, 0.03919] | 0.001157 [0.0006125, 0.001806] | 0.07046 [0.06556, 0.07584] | n/a | 128.9 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 32.49 [-10.52, 82.2] | 0.0002403 [0.0001283, 0.0003746] | 0.327 [0.04808, 0.6865] | 49.34 [1.925, 104] | 0.562 [0.2557, 0.9412] | 231.9 [203.7, 262.1] | 0.001253 [0.0006718, 0.001956] | 0.0462 [-0.01025, 0.1107] | 57.28 [37.48, 76.31] | 0.001157 [0.0006125, 0.001806] |
| slow | 600 | 682.3 [630, 735.9] | 0.005359 [0.003802, 0.006863] | 5.692 [5.228, 6.151] | 821.8 [762.6, 882.1] | 8.815 [8.326, 9.311] | 918.1 [872.8, 963.3] | 0.0337 [0.03086, 0.03659] | 4.112 [3.784, 4.442] | 1098 [691.8, 1680] | 0.07046 [0.06556, 0.07584] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4044 [3938, 4152] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 357.4 [318.8, 397.5] | 435.6 [390.9, 481.1] | 575 [541.7, 608.1] | 577.7 [373, 883.5] |
| rebuffer_ratio (lower better) | 0.003563 [0.002266, 0.005078] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.0028 [0.001997, 0.003562] | 0.001298 [0.0004706, 0.002066] | 0.01748 [0.01576, 0.01923] | 0.03581 [0.03258, 0.03919] |
| vmaf_mean | 93.47 [93.04, 93.88] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 3.01 [2.7, 3.332] | 4.689 [4.314, 5.078] | 2.079 [1.881, 2.283] | 0.05307 [-0.07895, 0.172] |
| p1203_o46 | 4.113 [4.077, 4.147] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3548 [0.3263, 0.3836] | 0.4312 [0.3967, 0.4664] | 0.4889 [0.457, 0.5202] | 0.5648 [0.5258, 0.604] |
| stall_count (lower better) | 0.3533 [0.2325, 0.5008] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4833 [0.4116, 0.555] | 0.31 [0.2483, 0.3692] | 1.314 [1.202, 1.428] | 3.352 [3.117, 3.586] |
| stall_duration_s (lower better) | 0.4436 [0.2645, 0.6587] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2959 [0.196, 0.3892] | 0.1266 [0.01997, 0.2246] | 1.902 [1.702, 2.109] | 7.314 [3.92, 12.41] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4218 [4119, 4319] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 269.4 [235, 304.8] | 334 [295.9, 372.9] | 242.3 [218.3, 266] | -118 [-141.2, -94.87] |
| switch_count (lower better) | 4.394 [4.181, 4.61] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.662 [1.399, 1.923] | 3.283 [2.917, 3.646] | 8.062 [7.72, 8.402] | 8.74 [8.337, 9.137] |
| switch_magnitude_rungs (lower better) | 7.008 [6.804, 7.215] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.649 [4.187, 5.118] | 8.422 [7.702, 9.15] | 10.26 [9.832, 10.69] | 11.14 [10.57, 11.71] |
| switch_magnitude_kbps (lower better) | 6527 [6348, 6709] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3750 [3343, 4166] | 4975 [4489, 5457] | 1.068e+04 [1.023e+04, 1.114e+04] | 1.275e+04 [1.211e+04, 1.34e+04] |
| yin_qoe_vmaf | 89.26 [88.31, 90.11] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.581 [4.136, 5.037] | 7.226 [6.649, 7.813] | 6.753 [6.212, 7.296] | 15.14 [8.387, 25.26] |
| worst_stall_s (lower better) | 0.1633 [0.1172, 0.2153] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.219 [0.1686, 0.2707] | 0.1377 [0.08624, 0.1876] | 1.163 [1.033, 1.303] | 1.705 [1.396, 2.098] |
| worst_segment_vmaf | 63.93 [63.34, 64.47] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.366 [6.563, 8.175] | 19.79 [18.55, 21.03] | 5.888 [5.214, 6.567] | 0.5919 [0.3393, 0.8387] |
| vmaf_p5 | 85.27 [84.43, 86.09] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 6.522 [5.7, 7.357] | 16.53 [15.35, 17.68] | 4.998 [4.334, 5.671] | -1.45 [-1.771, -1.126] |
| worst_segment_bitrate_kbps | 562.1 [555.3, 568.6] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 95.47 [86.18, 105] | 200.7 [188.2, 213.5] | 93.39 [83.8, 102.9] | 12.34 [8.987, 15.91] |
| worst_switch_step_rungs (lower better) | 3.207 [3.131, 3.282] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.9275 [0.8633, 0.9908] | 1.456 [1.37, 1.542] | 0.6367 [0.5758, 0.6983] | 0.8933 [0.8392, 0.9475] |
| redownload_bytes (lower better) | 3.518e+05 [3.318e+05, 3.719e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.897e+06 [2.65e+06, 3.143e+06] | 3.046e+06 [2.79e+06, 3.298e+06] | 4.07e+06 [3.808e+06, 4.336e+06] | 2.066e+06 [1.888e+06, 2.242e+06] |
| total_bytes (lower better) | 5.313e+07 [5.187e+07, 5.439e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 8.64e+05 [4.521e+05, 1.262e+06] | -1.044e+05 [-5.136e+05, 2.84e+05] | 2.353e+06 [2.007e+06, 2.7e+06] | 4.744e+06 [4.339e+06, 5.157e+06] |
| ssim_db_mean | 18.98 [18.89, 19.07] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.4174 [0.3733, 0.4637] | 0.5968 [0.5425, 0.6515] | 0.3309 [0.3025, 0.3595] | -0.07009 [-0.09259, -0.0478] |
| ssim_db_abs_change (lower better) | 0.6777 [0.6715, 0.6842] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1646 [0.1517, 0.1775] | 0.2714 [0.2519, 0.2911] | 0.04002 [0.03057, 0.04951] | -0.002465 [-0.01165, 0.007017] |
| puffer_objective | 18.14 [17.99, 18.28] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.6971 [0.628, 0.7672] | 0.9134 [0.8302, 0.9975] | 1.131 [1.033, 1.231] | 2.853 [1.504, 4.887] |
| ssim_db_switch_part (lower better) | 0.1596 [0.1559, 0.1635] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1557 [0.1429, 0.1689] | 0.2823 [0.2609, 0.3041] | 0.175 [0.1654, 0.1847] | 0.1694 [0.1577, 0.1815] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.02657 [0, 0.2373] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.446 (ub 1.599) | 0.983 (ub 1.07) | 6.616 (ub 7.308) | 11.7 (ub 12.31) |
| stall_duration_s_p99 | 10.53 [4.457, 32.19] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -0.4624 (ub 4.685) | -3.946 (ub 1.333) | 7.759 (ub 15.59) | 24.26 (ub 40.67) |
| stall_duration_s_max | 57.82 [34.46, 57.82] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 18.86 (ub 18.86) | 16.63 (ub 16.63) | 27.61 (ub 27.61) | 2124 (ub 2138) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 357.4 [318.8, 397.5], p 0.0001 | 435.6 [390.9, 481.1], p 0.0001 | 575 [541.7, 608.1], p 0.0001 | 577.7 [373, 883.5], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 507.4 [458, 557.8], p 0.0001 | 634.6 [574.4, 694], p 0.0001 | 1002 [956, 1049], p 0.0001 | 1088 [873.7, 1402], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 372.8 [332.3, 414.7], p 0.0001 | 440.9 [393.8, 488.2], p 0.0001 | 689.1 [647.7, 730.8], p 0.0001 | 1017 [609.7, 1627], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 293.3 [260.2, 327.9], p 0.0001 | 355.7 [317.3, 394.5], p 0.0001 | 472.2 [442.3, 501.4], p 0.0001 | 508.8 [304.2, 815], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
