# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate x2g_hys10. 1200 windows, 1200 recordings, B=1000, seed 14050. analysis14 90f7ccbe478ddf0f from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 2.26. analysis14 gate: primary_all_rejected True, secondary_ok False (1 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 97.55 | 4.13 | True |
| dashjs_throughput:rebuffer_ratio | 0.002378 | 4.77 | True |
| dashjs_throughput:vmaf_mean | 2.091 | 14.89 | True |
| dashjs_bola:yin_qoe_bitrate | 175.7 | 6.82 | True |
| dashjs_bola:vmaf_mean | 3.77 | 21.25 | True |
| robustmpc:yin_qoe_bitrate | 315.1 | 14.27 | True |
| robustmpc:rebuffer_ratio | 0.01705 | 19.03 | True |
| robustmpc:vmaf_mean | 1.161 | 13.14 | True |
| fugu:yin_qoe_bitrate | 317.9 | 2.26 | True |
| fugu:rebuffer_ratio | 0.03538 | 20.50 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0008757 | 1.73 | - |
| (fugu:vmaf_mean, descriptive) | -0.8652 | -11.37 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs robustmpc: ML advantage -59.58, 95% CI [-100.8, -19.97]
- delivered_bitrate_kbps vs fugu: ML advantage -419.8, 95% CI [-463.4, -378]
- vmaf_p5 vs fugu: ML advantage -1.278, 95% CI [-1.545, -1.002]
- ssim_db_mean vs fugu: ML advantage -0.3163, 95% CI [-0.3518, -0.2832]
- ssim_db_abs_change vs fugu: ML advantage -0.03109, 95% CI [-0.03946, -0.02233]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.63 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=1000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 90f7ccbe478ddf0f.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3785 | 3687 | 97.55 | [50.31, 141.7] | 23.59 | 4.135 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003985 | 0.006363 | 0.002378 | [0.00142, 0.003339] | 0.0004979 | 4.775 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.55 | 90.46 | 2.091 | [1.826, 2.369] | 0.1405 | 14.89 | 0.00100 | 0.00999 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3785 | 3609 | 175.7 | [124.9, 223.7] | 25.77 | 6.821 | 0.00100 | 0.00999 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.55 | 88.78 | 3.77 | [3.408, 4.124] | 0.1775 | 21.25 | 0.00100 | 0.00999 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3785 | 3469 | 315.1 | [271.3, 357.3] | 22.09 | 14.27 | 0.00100 | 0.00999 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003985 | 0.02104 | 0.01705 | [0.01534, 0.01891] | 0.0008963 | 19.03 | 0.00100 | 0.00999 | yes |
| robustmpc | vmaf_mean | superiority | 92.55 | 91.39 | 1.161 | [0.9856, 1.33] | 0.08837 | 13.14 | 0.00100 | 0.00999 | yes |
| fugu | yin_qoe_bitrate | superiority | 3785 | 3467 | 317.9 | [106.2, 668.1] | 140.7 | 2.26 | 0.00100 | 0.00999 | yes |
| fugu | rebuffer_ratio | superiority | 0.003985 | 0.03937 | 0.03538 | [0.03215, 0.03896] | 0.001726 | 20.5 | 0.00100 | 0.00999 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003985 | 0.004861 | 0.0008757 | [-0.0001068, 0.001799] | 0.0005067 | 1.728 | 0.04096 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.55 | 93.42 | -0.8652 | [-1.027, -0.7269] | 0.0761 | -11.37 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 97.55 [50.31, 141.7] | -170.2 [-235.6, -103] | 365.3 [305.2, 419.6] | n/a | 2.646 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002378 [0.00142, 0.003339] | 0.0002052 [0.0001009, 0.0003366] | 0.00455 [0.002555, 0.006386] | n/a | 8.559 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.091 [1.826, 2.369] | 0.2003 [-0.09024, 0.5418] | 3.982 [3.548, 4.407] | n/a | 2.091 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 175.7 [124.9, 223.7] | -153.4 [-225.4, -87.15] | 504.9 [444.1, 565.3] | n/a | 4.87 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.77 [3.408, 4.124] | 0.4353 [0.1395, 0.7837] | 7.105 [6.587, 7.577] | n/a | 3.77 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 315.1 [271.3, 357.3] | 29.18 [-35.27, 89.45] | 601.1 [549.3, 651.4] | n/a | 9.083 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01705 [0.01534, 0.01891] | 0.001218 [0.0006579, 0.001934] | 0.03289 [0.02983, 0.03585] | n/a | 61.39 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.161 [0.9856, 1.33] | -0.0805 [-0.1688, 0.00491] | 2.403 [2.079, 2.717] | n/a | 1.161 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 317.9 [106.2, 668.1] | -145.5 [-213.6, -80.39] | 781.2 [368.7, 1412] | n/a | 9.169 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03538 [0.03215, 0.03896] | 0.001122 [0.0005743, 0.001776] | 0.06965 [0.06447, 0.07475] | n/a | 127.4 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | -170.2 [-235.6, -103] | 0.0002052 [0.0001009, 0.0003366] | 0.2003 [-0.09024, 0.5418] | -153.4 [-225.4, -87.15] | 0.4353 [0.1395, 0.7837] | 29.18 [-35.27, 89.45] | 0.001218 [0.0006579, 0.001934] | -0.0805 [-0.1688, 0.00491] | -145.5 [-213.6, -80.39] | 0.001122 [0.0005743, 0.001776] |
| slow | 600 | 365.3 [305.2, 419.6] | 0.00455 [0.002555, 0.006386] | 3.982 [3.548, 4.407] | 504.9 [444.1, 565.3] | 7.105 [6.587, 7.577] | 601.1 [549.3, 651.4] | 0.03289 [0.02983, 0.03585] | 2.403 [2.079, 2.717] | 781.2 [368.7, 1412] | 0.06965 [0.06447, 0.07475] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3785 [3671, 3898] | 3687 [3567, 3806] | 3609 [3483, 3733] | 3469 [3343, 3590] | 3467 [3089, 3735] | 97.55 [50.31, 141.7] | 175.7 [124.9, 223.7] | 315.1 [271.3, 357.3] | 317.9 [106.2, 668.1] |
| rebuffer_ratio (lower better) | 0.003985 [0.002636, 0.005695] | 0.006363 [0.004937, 0.008053] | 0.004861 [0.003558, 0.006416] | 0.02104 [0.01898, 0.02351] | 0.03937 [0.03549, 0.04396] | 0.002378 [0.00142, 0.003339] | 0.0008757 [-0.0001068, 0.001799] | 0.01705 [0.01534, 0.01891] | 0.03538 [0.03215, 0.03896] |
| vmaf_mean | 92.55 [92.03, 93.02] | 90.46 [89.83, 91.07] | 88.78 [88.12, 89.44] | 91.39 [90.8, 91.96] | 93.42 [92.99, 93.83] | 2.091 [1.826, 2.369] | 3.77 [3.408, 4.124] | 1.161 [0.9856, 1.33] | -0.8652 [-1.027, -0.7269] |
| p1203_o46 | 4.031 [3.992, 4.067] | 3.758 [3.708, 3.806] | 3.681 [3.629, 3.732] | 3.624 [3.571, 3.677] | 3.548 [3.49, 3.605] | 0.2737 [0.2484, 0.3001] | 0.35 [0.3204, 0.3838] | 0.4078 [0.3814, 0.4356] | 0.4837 [0.4497, 0.5203] |
| stall_count (lower better) | 0.3225 [0.21, 0.4725] | 0.8367 [0.705, 0.9992] | 0.6633 [0.5416, 0.8217] | 1.667 [1.519, 1.844] | 3.705 [3.427, 3.998] | 0.5142 [0.4492, 0.5775] | 0.3408 [0.2875, 0.3959] | 1.345 [1.237, 1.461] | 3.382 [3.143, 3.612] |
| stall_duration_s (lower better) | 0.4918 [0.3028, 0.7194] | 0.7395 [0.5362, 0.9937] | 0.5702 [0.3832, 0.8083] | 2.346 [2.082, 2.666] | 7.758 [4.255, 13.73] | 0.2477 [0.1101, 0.3861] | 0.07843 [-0.06788, 0.2219] | 1.854 [1.636, 2.078] | 7.266 [3.842, 13] |
| startup_time_s (lower better) | 0.5852 [0.5129, 0.6774] | 0.5464 [0.4928, 0.6125] | 0.5464 [0.4928, 0.6125] | 0.5852 [0.5129, 0.6774] | 0.5852 [0.5129, 0.6774] | -0.03876 [-0.07449, -0.01003] | -0.03876 [-0.07449, -0.01003] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 3917 [3806, 4026] | 3949 [3834, 4061] | 3884 [3767, 4002] | 3976 [3865, 4084] | 4336 [4233, 4434] | -32.43 [-76.6, 9.796] | 32.14 [-14.76, 74.55] | -59.58 [-100.8, -19.97] | -419.8 [-463.4, -378] |
| switch_count (lower better) | 2.083 [1.979, 2.193] | 6.056 [5.724, 6.381] | 7.677 [7.232, 8.109] | 12.46 [12.02, 12.9] | 13.13 [12.64, 13.64] | 3.973 [3.692, 4.262] | 5.594 [5.195, 6.002] | 10.37 [9.993, 10.78] | 11.05 [10.61, 11.53] |
| switch_magnitude_rungs (lower better) | 4.835 [4.658, 5.003] | 11.66 [11.14, 12.14] | 15.43 [14.67, 16.18] | 17.27 [16.8, 17.75] | 18.15 [17.55, 18.76] | 6.822 [6.316, 7.339] | 10.6 [9.818, 11.34] | 12.44 [11.96, 12.94] | 13.31 [12.68, 13.99] |
| switch_magnitude_kbps (lower better) | 4372 [4191, 4545] | 1.028e+04 [9808, 1.072e+04] | 1.15e+04 [1.096e+04, 1.204e+04] | 1.721e+04 [1.673e+04, 1.774e+04] | 1.928e+04 [1.866e+04, 2.001e+04] | 5905 [5432, 6374] | 7131 [6579, 7662] | 1.284e+04 [1.233e+04, 1.337e+04] | 1.49e+04 [1.423e+04, 1.566e+04] |
| yin_qoe_vmaf | 88.17 [87.14, 89.07] | 84.68 [83.53, 85.74] | 82.03 [80.89, 83.13] | 82.51 [81.23, 83.68] | 74.12 [61.84, 81.52] | 3.491 [3.051, 3.955] | 6.136 [5.581, 6.73] | 5.663 [5.136, 6.19] | 14.05 [7.225, 25.51] |
| worst_stall_s (lower better) | 0.2329 [0.1642, 0.312] | 0.3823 [0.3197, 0.4451] | 0.301 [0.2532, 0.3537] | 1.326 [1.184, 1.49] | 1.868 [1.539, 2.309] | 0.1494 [0.07441, 0.2204] | 0.06814 [0.00276, 0.1374] | 1.093 [0.9544, 1.243] | 1.636 [1.321, 2.061] |
| worst_segment_vmaf | 63.44 [62.82, 64] | 56.56 [55.55, 57.52] | 44.13 [42.91, 45.41] | 58.04 [57.17, 58.86] | 63.33 [62.71, 63.92] | 6.885 [6.063, 7.67] | 19.31 [18.08, 20.49] | 5.407 [4.739, 6.075] | 0.1109 [-0.1338, 0.341] |
| vmaf_p5 | 85.44 [84.55, 86.26] | 78.75 [77.5, 80] | 68.74 [67.16, 70.34] | 80.27 [79.09, 81.41] | 86.72 [85.84, 87.52] | 6.694 [5.923, 7.48] | 16.7 [15.51, 17.79] | 5.17 [4.516, 5.763] | -1.278 [-1.545, -1.002] |
| worst_segment_bitrate_kbps | 558.6 [552.1, 564.9] | 466.6 [455.2, 477.1] | 361.4 [348.4, 374] | 468.7 [457.1, 479.9] | 549.7 [542.2, 556.9] | 91.95 [83.15, 101.4] | 197.2 [184.4, 209.1] | 89.87 [79.94, 99.3] | 8.825 [5.382, 12.54] |
| worst_switch_step_rungs (lower better) | 3.362 [3.272, 3.448] | 4.134 [4.058, 4.205] | 4.662 [4.587, 4.739] | 3.843 [3.757, 3.923] | 4.1 [4.027, 4.166] | 0.7725 [0.7117, 0.8309] | 1.301 [1.212, 1.388] | 0.4817 [0.4208, 0.5442] | 0.7383 [0.6841, 0.7975] |
| redownload_bytes (lower better) | 1.182e+06 [1.094e+06, 1.269e+06] | 3.248e+06 [3.018e+06, 3.496e+06] | 3.398e+06 [3.164e+06, 3.646e+06] | 4.422e+06 [4.184e+06, 4.708e+06] | 2.418e+06 [2.257e+06, 2.598e+06] | 2.066e+06 [1.858e+06, 2.294e+06] | 2.216e+06 [1.989e+06, 2.445e+06] | 3.24e+06 [3.009e+06, 3.495e+06] | 1.236e+06 [1.074e+06, 1.405e+06] |
| total_bytes (lower better) | 5.026e+07 [4.887e+07, 5.16e+07] | 5.399e+07 [5.269e+07, 5.527e+07] | 5.302e+07 [5.172e+07, 5.426e+07] | 5.548e+07 [5.425e+07, 5.668e+07] | 5.787e+07 [5.671e+07, 5.901e+07] | 3.733e+06 [3.153e+06, 4.315e+06] | 2.765e+06 [2.205e+06, 3.357e+06] | 5.222e+06 [4.677e+06, 5.846e+06] | 7.613e+06 [6.994e+06, 8.268e+06] |
| ssim_db_mean | 18.73 [18.62, 18.83] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.14] | 0.1712 [0.1252, 0.2161] | 0.3505 [0.2956, 0.4034] | 0.08463 [0.04843, 0.1196] | -0.3163 [-0.3518, -0.2832] |
| ssim_db_abs_change (lower better) | 0.7063 [0.7003, 0.7129] | 0.8423 [0.8312, 0.8533] | 0.9491 [0.9324, 0.9656] | 0.7177 [0.7084, 0.727] | 0.6752 [0.6662, 0.6848] | 0.136 [0.1256, 0.1465] | 0.2428 [0.2251, 0.2605] | 0.0114 [0.003299, 0.01933] | -0.03109 [-0.03946, -0.02233] |
| puffer_objective | 17.84 [17.68, 17.99] | 17.44 [17.25, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.79, 17.2] | 15.28 [12.88, 16.73] | 0.4035 [0.328, 0.479] | 0.6199 [0.5365, 0.7141] | 0.8375 [0.7383, 0.9346] | 2.56 [1.194, 4.858] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1455 [0.000396, 0.3121] | 1.473 [1.155, 1.694] | 1.01 [0.8405, 1.149] | 6.643 [5.963, 7.534] | 11.73 [10.72, 12.49] | 1.328 (ub 1.531) | 0.8641 (ub 1.006) | 6.497 (ub 7.251) | 11.58 (ub 12.25) |
| stall_duration_s_p99 | 10.73 [5.168, 29.93] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -0.667 (ub 3.747) | -4.151 (ub 0.484) | 7.554 (ub 15.64) | 24.06 (ub 41.19) |
| stall_duration_s_max | 56.06 [40.92, 56.06] | 76.68 [39.47, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 20.62 (ub 32.93) | 18.39 (ub 30.69) | 29.38 (ub 41.68) | 2125 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.016, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.016, 1.226] | 1.102 [1.016, 1.226] | 0 (ub 0.004155) | 0 (ub 0.004155) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.513, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.513, 10.51] | 6.082 [4.513, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 1)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 12 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z).
- pooled / ssim_db_abs_change / fugu: ML advantage -0.03109, p 3.6e-13, Holm 2.9e-11
(uncorrected one-sided 0.05 cells, descriptive: 4 of 80)
(excluded cells, outside the gate family, descriptive: 12 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 97.55 [50.31, 141.7], p 0.000999 | 175.7 [124.9, 223.7], p 0.000999 | 315.1 [271.3, 357.3], p 0.000999 | 317.9 [106.2, 668.1], p 0.000999 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 333.8 [277.2, 385.4], p 0.000999 | 461 [398, 521.3], p 0.000999 | 828.7 [777.4, 882], p 0.000999 | 914.1 [694.8, 1266], p 0.000999 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 110.1 [58.77, 157], p 0.000999 | 178.1 [125.1, 228.2], p 0.000999 | 426.4 [375.6, 476.4], p 0.000999 | 753.8 [339.8, 1455], p 0.000999 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 58.76 [16.7, 98.66], p 0.000999 | 121.1 [76.49, 162.8], p 0.000999 | 237.7 [198, 274.9], p 0.000999 | 274.3 [63.73, 627.9], p 0.000999 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
