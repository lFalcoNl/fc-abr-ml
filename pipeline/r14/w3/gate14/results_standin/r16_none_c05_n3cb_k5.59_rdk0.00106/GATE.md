# R16 SEL descriptive (r16_none_c05_n3cb_k5.59_rdk0.00106): FAIL

Candidate r16_none_c05_n3cb_k5.59_rdk0.00106. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 5.17. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 553.3 | 23.50 | True |
| dashjs_throughput:rebuffer_ratio | 0.00193 | 5.17 | True |
| dashjs_throughput:vmaf_mean | 3.299 | 20.47 | True |
| dashjs_bola:yin_qoe_bitrate | 631.5 | 23.44 | True |
| dashjs_bola:vmaf_mean | 4.978 | 25.24 | True |
| robustmpc:yin_qoe_bitrate | 770.9 | 38.16 | True |
| robustmpc:rebuffer_ratio | 0.01661 | 19.90 | True |
| robustmpc:vmaf_mean | 2.369 | 23.38 | True |
| fugu:yin_qoe_bitrate | 773.7 | 5.82 | True |
| fugu:rebuffer_ratio | 0.03494 | 21.18 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0004283 | 1.18 | - |
| (fugu:vmaf_mean, descriptive) | 0.3428 | 5.46 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- vmaf_p5 vs fugu: ML advantage -1.42, 95% CI [-1.743, -1.112]
- total_bytes vs dashjs_throughput: ML advantage -1.789e+06, 95% CI [-2.151e+06, -1.439e+06]
- total_bytes vs dashjs_bola: ML advantage -2.757e+06, 95% CI [-3.156e+06, -2.385e+06]
- total_bytes vs robustmpc: ML advantage -3.003e+05, 95% CI [-5.612e+05, -4.749e+04]
- ssim_db_abs_change vs fugu: ML advantage -0.02897, 95% CI [-0.03768, -0.02001]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.35 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4240 | 3687 | 553.3 | [507.4, 600] | 23.55 | 23.5 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004433 | 0.006363 | 0.00193 | [0.001196, 0.002658] | 0.0003736 | 5.167 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.76 | 90.46 | 3.299 | [2.99, 3.621] | 0.1612 | 20.47 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4240 | 3609 | 631.5 | [578.7, 684.6] | 26.95 | 23.44 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.76 | 88.78 | 4.978 | [4.599, 5.368] | 0.1972 | 25.24 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4240 | 3469 | 770.9 | [731.2, 810.3] | 20.2 | 38.16 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004433 | 0.02104 | 0.01661 | [0.01497, 0.01828] | 0.0008346 | 19.9 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.76 | 91.39 | 2.369 | [2.171, 2.57] | 0.1013 | 23.38 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4240 | 3467 | 773.7 | [569.4, 1077] | 133 | 5.819 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004433 | 0.03937 | 0.03494 | [0.03178, 0.03825] | 0.00165 | 21.18 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004433 | 0.004861 | 0.0004283 | [-0.0003021, 0.001113] | 0.0003628 | 1.18 | 0.11969 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.76 | 93.42 | 0.3428 | [0.2124, 0.4575] | 0.06279 | 5.46 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 553.3 [507.4, 600] | 128.5 [81.98, 181.3] | 978.2 [917.4, 1041] | n/a | 15.01 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.00193 [0.001196, 0.002658] | 0.0002111 [0.000106, 0.0003401] | 0.003649 [0.002174, 0.00511] | n/a | 6.949 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.299 [2.99, 3.621] | 0.4882 [0.2042, 0.8509] | 6.111 [5.66, 6.554] | n/a | 3.299 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 631.5 [578.7, 684.6] | 145.4 [93.93, 202.8] | 1118 [1048, 1191] | n/a | 17.5 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.978 [4.599, 5.368] | 0.7231 [0.416, 1.105] | 9.234 [8.749, 9.724] | n/a | 4.978 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 770.9 [731.2, 810.3] | 327.9 [297, 361] | 1214 [1162, 1267] | n/a | 22.22 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01661 [0.01497, 0.01828] | 0.001224 [0.0006416, 0.001924] | 0.03199 [0.02927, 0.03474] | n/a | 59.78 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.369 [2.171, 2.57] | 0.2073 [0.1518, 0.2708] | 4.531 [4.222, 4.848] | n/a | 2.369 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 773.7 [569.4, 1077] | 153.3 [138.1, 169.6] | 1394 [990.9, 1980] | n/a | 22.32 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03494 [0.03178, 0.03825] | 0.001127 [0.0005958, 0.001765] | 0.06875 [0.06391, 0.074] | n/a | 125.8 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 128.5 [81.98, 181.3] | 0.0002111 [0.000106, 0.0003401] | 0.4882 [0.2042, 0.8509] | 145.4 [93.93, 202.8] | 0.7231 [0.416, 1.105] | 327.9 [297, 361] | 0.001224 [0.0006416, 0.001924] | 0.2073 [0.1518, 0.2708] | 153.3 [138.1, 169.6] | 0.001127 [0.0005958, 0.001765] |
| slow | 600 | 978.2 [917.4, 1041] | 0.003649 [0.002174, 0.00511] | 6.111 [5.66, 6.554] | 1118 [1048, 1191] | 9.234 [8.749, 9.724] | 1214 [1162, 1267] | 0.03199 [0.02927, 0.03474] | 4.531 [4.222, 4.848] | 1394 [990.9, 1980] | 0.06875 [0.06391, 0.074] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4240 [4135, 4347] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 553.3 [507.4, 600] | 631.5 [578.7, 684.6] | 770.9 [731.2, 810.3] | 773.7 [569.4, 1077] |
| rebuffer_ratio (lower better) | 0.004433 [0.003135, 0.005963] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.00193 [0.001196, 0.002658] | 0.0004283 [-0.0003021, 0.001113] | 0.01661 [0.01497, 0.01828] | 0.03494 [0.03178, 0.03825] |
| vmaf_mean | 93.76 [93.32, 94.18] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 3.299 [2.99, 3.621] | 4.978 [4.599, 5.368] | 2.369 [2.171, 2.57] | 0.3428 [0.2124, 0.4575] |
| p1203_o46 | 4.108 [4.07, 4.145] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3504 [0.3218, 0.3793] | 0.4267 [0.3922, 0.4617] | 0.4844 [0.4526, 0.5159] | 0.5604 [0.5213, 0.5993] |
| stall_count (lower better) | 0.4925 [0.365, 0.6442] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.3442 [0.2667, 0.4208] | 0.1708 [0.09917, 0.2383] | 1.175 [1.061, 1.289] | 3.212 [2.983, 3.443] |
| stall_duration_s (lower better) | 0.5329 [0.3518, 0.7511] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2065 [0.1223, 0.2907] | 0.03729 [-0.05131, 0.1188] | 1.813 [1.623, 2.009] | 7.225 [3.842, 12.31] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4439 [4341, 4536] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 489.6 [449.1, 531.3] | 554.2 [509, 600.2] | 462.4 [432.8, 491.6] | 102.2 [83.66, 120.2] |
| switch_count (lower better) | 4.843 [4.577, 5.113] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.213 [0.9425, 1.482] | 2.834 [2.471, 3.202] | 7.614 [7.289, 7.942] | 8.292 [7.933, 8.651] |
| switch_magnitude_rungs (lower better) | 8.041 [7.756, 8.328] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 3.617 [3.157, 4.088] | 7.39 [6.681, 8.103] | 9.229 [8.807, 9.653] | 10.11 [9.587, 10.65] |
| switch_magnitude_kbps (lower better) | 7581 [7343, 7822] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 2696 [2300, 3094] | 3921 [3459, 4385] | 9629 [9181, 1.008e+04] | 1.17e+04 [1.11e+04, 1.23e+04] |
| yin_qoe_vmaf | 89.29 [88.31, 90.17] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.607 [4.183, 5.049] | 7.252 [6.687, 7.827] | 6.779 [6.267, 7.304] | 15.16 [8.425, 25.27] |
| worst_stall_s (lower better) | 0.2205 [0.172, 0.2761] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.1618 [0.1066, 0.2195] | 0.08053 [0.02789, 0.1293] | 1.106 [0.977, 1.246] | 1.648 [1.343, 2.042] |
| worst_segment_vmaf | 63.61 [63, 64.18] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.049 [6.252, 7.838] | 19.48 [18.24, 20.71] | 5.571 [4.91, 6.235] | 0.2752 [0.03336, 0.5089] |
| vmaf_p5 | 85.3 [84.44, 86.15] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 6.552 [5.778, 7.352] | 16.56 [15.41, 17.69] | 5.028 [4.404, 5.653] | -1.42 [-1.743, -1.112] |
| worst_segment_bitrate_kbps | 557.8 [550.7, 564.7] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 91.21 [81.79, 100.6] | 196.4 [184, 209.1] | 89.12 [79.78, 98.31] | 8.079 [4.63, 11.62] |
| worst_switch_step_rungs (lower better) | 3.486 [3.402, 3.567] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.6483 [0.5842, 0.7133] | 1.177 [1.086, 1.268] | 0.3575 [0.2992, 0.4175] | 0.6142 [0.5575, 0.6717] |
| redownload_bytes (lower better) | 2.51e+05 [2.31e+05, 2.716e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.997e+06 [2.752e+06, 3.244e+06] | 3.147e+06 [2.893e+06, 3.396e+06] | 4.171e+06 [3.907e+06, 4.434e+06] | 2.167e+06 [1.992e+06, 2.341e+06] |
| total_bytes (lower better) | 5.578e+07 [5.456e+07, 5.701e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | -1.789e+06 [-2.151e+06, -1.439e+06] | -2.757e+06 [-3.156e+06, -2.385e+06] | -3.003e+05 [-5.612e+05, -4.749e+04] | 2.091e+06 [1.833e+06, 2.358e+06] |
| ssim_db_mean | 19.14 [19.05, 19.23] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.5775 [0.5317, 0.6253] | 0.7568 [0.7002, 0.8149] | 0.4909 [0.4613, 0.5202] | 0.08997 [0.07008, 0.1086] |
| ssim_db_abs_change (lower better) | 0.7042 [0.6971, 0.7116] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1381 [0.1262, 0.1505] | 0.2449 [0.2263, 0.2637] | 0.01352 [0.004937, 0.02224] | -0.02897 [-0.03768, -0.02001] |
| puffer_objective | 18.24 [18.08, 18.38] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.7954 [0.7271, 0.8657] | 1.012 [0.9281, 1.096] | 1.229 [1.134, 1.326] | 2.951 [1.603, 4.982] |
| ssim_db_switch_part (lower better) | 0.1962 [0.1901, 0.2024] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1191 [0.1064, 0.1321] | 0.2457 [0.2246, 0.2669] | 0.1384 [0.1289, 0.148] | 0.1328 [0.1219, 0.1442] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.7257 [0.3299, 0.9253] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 0.7473 (ub 1.055) | 0.2838 (ub 0.6141) | 5.917 (ub 6.667) | 11 (ub 11.7) |
| stall_duration_s_p99 | 8.485 [5.263, 26.67] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 1.581 (ub 4.074) | -1.903 (ub 0.8732) | 9.802 (ub 14.22) | 26.31 (ub 41.5) |
| stall_duration_s_max | 65.89 [37.31, 65.89] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 10.78 (ub 10.78) | 8.55 (ub 8.55) | 19.54 (ub 19.54) | 2115 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / total_bytes / dashjs_throughput: ML advantage -1.789e+06, p 4.5e-23, Holm 3.6e-21
- pooled / total_bytes / dashjs_bola: ML advantage -2.757e+06, p 5.8e-45, Holm 4.6e-43
(uncorrected one-sided 0.05 cells, descriptive: 5 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 2 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 553.3 [507.4, 600], p 0.0001 | 631.5 [578.7, 684.6], p 0.0001 | 770.9 [731.2, 810.3], p 0.0001 | 773.7 [569.4, 1077], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 661.2 [604.3, 718.8], p 0.0001 | 788.4 [721.4, 855.8], p 0.0001 | 1156 [1102, 1210], p 0.0001 | 1241 [1025, 1554], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 563.4 [515.2, 611.8], p 0.0001 | 631.5 [576.4, 686.2], p 0.0001 | 879.7 [832, 927], p 0.0001 | 1207 [801.5, 1814], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 466.9 [427.5, 507.3], p 0.0001 | 529.3 [483.8, 574.6], p 0.0001 | 645.8 [610.4, 680.6], p 0.0001 | 682.5 [478.6, 987], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
