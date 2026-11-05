# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate k50_l80_j2. 1200 windows, 1200 recordings, B=1000, seed 14050. analysis14 56f269c163cc1dcd from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.39. analysis14 gate: primary_all_rejected True, secondary_ok False (6 violations of 92 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 266.8 | 15.10 | True |
| dashjs_throughput:rebuffer_ratio | 0.001779 | 4.39 | True |
| dashjs_throughput:vmaf_mean | 2.371 | 17.43 | True |
| dashjs_bola:yin_qoe_bitrate | 345 | 17.36 | True |
| dashjs_bola:vmaf_mean | 4.05 | 23.09 | True |
| robustmpc:yin_qoe_bitrate | 479.1 | 32.78 | True |
| robustmpc:rebuffer_ratio | 0.02067 | 21.83 | True |
| robustmpc:vmaf_mean | 1.233 | 16.31 | True |
| fugu:yin_qoe_bitrate | 448.3 | 4.39 | True |
| fugu:rebuffer_ratio | 0.039 | 22.05 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0002773 | 0.74 | - |
| (fugu:vmaf_mean, descriptive) | -0.6119 | -9.03 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -214, 95% CI [-244.6, -187.3]
- worst_segment_vmaf vs fugu: ML advantage -1.331, 95% CI [-1.676, -1.002]
- vmaf_p5 vs fugu: ML advantage -1.64, 95% CI [-1.937, -1.35]
- worst_segment_bitrate_kbps vs fugu: ML advantage -13.86, 95% CI [-18.92, -8.65]
- total_bytes vs dashjs_bola: ML advantage -4.356e+05, 95% CI [-8.311e+05, -2.623e+04]
- ssim_db_mean vs fugu: ML advantage -0.1696, 95% CI [-0.1959, -0.1461]
- ssim_db_abs_change vs robustmpc: ML advantage -0.01314, 95% CI [-0.02138, -0.004968]
- ssim_db_abs_change vs fugu: ML advantage -0.06709, 95% CI [-0.07519, -0.05787]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.00 | 0.06 | 0.61 | 0.07 | 0.20 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=1000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 56f269c163cc1dcd.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3954 | 3687 | 266.8 | [231.4, 299.6] | 17.68 | 15.1 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004584 | 0.006363 | 0.001779 | [0.001008, 0.00256] | 0.0004057 | 4.385 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.83 | 90.46 | 2.371 | [2.115, 2.64] | 0.136 | 17.43 | 0.00100 | 0.00999 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3954 | 3609 | 345 | [307.5, 384.3] | 19.87 | 17.36 | 0.00100 | 0.00999 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.83 | 88.78 | 4.05 | [3.709, 4.398] | 0.1754 | 23.09 | 0.00100 | 0.00999 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3954 | 3475 | 479.1 | [450.6, 509.2] | 14.61 | 32.78 | 0.00100 | 0.00999 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004584 | 0.02525 | 0.02067 | [0.01886, 0.02258] | 0.0009467 | 21.83 | 0.00100 | 0.00999 | yes |
| robustmpc | vmaf_mean | superiority | 92.83 | 91.6 | 1.233 | [1.092, 1.381] | 0.07559 | 16.31 | 0.00100 | 0.00999 | yes |
| fugu | yin_qoe_bitrate | superiority | 3954 | 3506 | 448.3 | [304, 677.8] | 102.1 | 4.389 | 0.00100 | 0.00999 | yes |
| fugu | rebuffer_ratio | superiority | 0.004584 | 0.04358 | 0.039 | [0.03575, 0.04257] | 0.001769 | 22.05 | 0.00100 | 0.00999 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004584 | 0.004861 | 0.0002773 | [-0.0004729, 0.0009552] | 0.0003729 | 0.7436 | 0.22378 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.83 | 93.44 | -0.6119 | [-0.749, -0.4924] | 0.06774 | -9.033 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 266.8 [231.4, 299.6] | 61.65 [18.76, 106.3] | 472 [424.1, 519.7] | n/a | 7.237 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001779 [0.001008, 0.00256] | 0.0001454 [1.459e-05, 0.00029] | 0.003413 [0.001914, 0.004941] | n/a | 6.405 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.371 [2.115, 2.64] | 0.4493 [0.1558, 0.7826] | 4.293 [3.885, 4.687] | n/a | 2.371 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 345 [307.5, 384.3] | 78.5 [30.91, 126.8] | 611.5 [555.9, 670.8] | n/a | 9.56 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.05 [3.709, 4.398] | 0.6842 [0.3884, 1.053] | 7.416 [6.911, 7.881] | n/a | 4.05 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 479.1 [450.6, 509.2] | 240.7 [215.2, 266.1] | 717.4 [673, 763.7] | n/a | 13.79 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.02067 [0.01886, 0.02258] | 0.001196 [0.0006204, 0.001909] | 0.04013 [0.03688, 0.04321] | n/a | 74.4 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.233 [1.092, 1.381] | 0.1437 [0.09125, 0.1996] | 2.322 [2.065, 2.581] | n/a | 1.233 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 448.3 [304, 677.8] | 90.1 [63.77, 116.7] | 806.5 [526.7, 1273] | n/a | 12.79 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.039 [0.03575, 0.04257] | 0.001182 [0.0005922, 0.001822] | 0.07682 [0.0719, 0.08183] | n/a | 140.4 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 61.65 [18.76, 106.3] | 0.0001454 [1.459e-05, 0.00029] | 0.4493 [0.1558, 0.7826] | 78.5 [30.91, 126.8] | 0.6842 [0.3884, 1.053] | 240.7 [215.2, 266.1] | 0.001196 [0.0006204, 0.001909] | 0.1437 [0.09125, 0.1996] | 90.1 [63.77, 116.7] | 0.001182 [0.0005922, 0.001822] |
| slow | 600 | 472 [424.1, 519.7] | 0.003413 [0.001914, 0.004941] | 4.293 [3.885, 4.687] | 611.5 [555.9, 670.8] | 7.416 [6.911, 7.881] | 717.4 [673, 763.7] | 0.04013 [0.03688, 0.04321] | 2.322 [2.065, 2.581] | 806.5 [526.7, 1273] | 0.07682 [0.0719, 0.08183] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3954 [3841, 4065] | 3687 [3567, 3806] | 3609 [3483, 3733] | 3475 [3349, 3595] | 3506 [3223, 3717] | 266.8 [231.4, 299.6] | 345 [307.5, 384.3] | 479.1 [450.6, 509.2] | 448.3 [304, 677.8] |
| rebuffer_ratio (lower better) | 0.004584 [0.003236, 0.006114] | 0.006363 [0.004937, 0.008053] | 0.004861 [0.003558, 0.006416] | 0.02525 [0.02303, 0.02796] | 0.04358 [0.0395, 0.04815] | 0.001779 [0.001008, 0.00256] | 0.0002773 [-0.0004729, 0.0009552] | 0.02067 [0.01886, 0.02258] | 0.039 [0.03575, 0.04257] |
| vmaf_mean | 92.83 [92.31, 93.31] | 90.46 [89.83, 91.07] | 88.78 [88.12, 89.44] | 91.6 [91.02, 92.15] | 93.44 [92.99, 93.85] | 2.371 [2.115, 2.64] | 4.05 [3.709, 4.398] | 1.233 [1.092, 1.381] | -0.6119 [-0.749, -0.4924] |
| p1203_o46 | 4.046 [4.005, 4.084] | 3.758 [3.708, 3.806] | 3.681 [3.629, 3.732] | 3.6 [3.546, 3.655] | 3.516 [3.457, 3.574] | 0.2882 [0.2622, 0.3133] | 0.3645 [0.3348, 0.3966] | 0.4458 [0.4157, 0.4778] | 0.53 [0.4933, 0.5687] |
| stall_count (lower better) | 0.3575 [0.2449, 0.5043] | 0.8367 [0.705, 0.9992] | 0.6633 [0.5416, 0.8217] | 1.992 [1.833, 2.183] | 3.982 [3.705, 4.292] | 0.4792 [0.4191, 0.5392] | 0.3058 [0.2558, 0.36] | 1.634 [1.505, 1.761] | 3.625 [3.385, 3.873] |
| stall_duration_s (lower better) | 0.5391 [0.3646, 0.745] | 0.7395 [0.5362, 0.9937] | 0.5702 [0.3832, 0.8083] | 2.825 [2.544, 3.178] | 7.193 [4.709, 11.09] | 0.2004 [0.0989, 0.3126] | 0.03112 [-0.06991, 0.1328] | 2.286 [2.066, 2.517] | 6.653 [4.279, 10.47] |
| startup_time_s (lower better) | 0.5852 [0.5129, 0.6774] | 0.5464 [0.4928, 0.6125] | 0.5464 [0.4928, 0.6125] | 0.5852 [0.5129, 0.6774] | 0.5852 [0.5129, 0.6774] | -0.03876 [-0.07449, -0.01003] | -0.03876 [-0.07449, -0.01003] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4133 [4023, 4238] | 3949 [3834, 4061] | 3884 [3767, 4002] | 4025 [3917, 4130] | 4347 [4244, 4445] | 183.9 [153.1, 212.1] | 248.5 [215.9, 281.9] | 107.5 [85.81, 131.4] | -214 [-244.6, -187.3] |
| switch_count (lower better) | 3.796 [3.566, 4.032] | 6.056 [5.724, 6.381] | 7.677 [7.232, 8.109] | 12.97 [12.52, 13.44] | 13.33 [12.81, 13.87] | 2.26 [2.002, 2.531] | 3.881 [3.543, 4.238] | 9.178 [8.825, 9.572] | 9.531 [9.116, 9.985] |
| switch_magnitude_rungs (lower better) | 7.288 [6.947, 7.603] | 11.66 [11.14, 12.14] | 15.43 [14.67, 16.18] | 17.99 [17.48, 18.55] | 18.32 [17.72, 18.97] | 4.369 [3.895, 4.853] | 8.143 [7.455, 8.852] | 10.71 [10.23, 11.22] | 11.03 [10.44, 11.7] |
| switch_magnitude_kbps (lower better) | 6708 [6384, 7008] | 1.028e+04 [9808, 1.072e+04] | 1.15e+04 [1.096e+04, 1.204e+04] | 1.817e+04 [1.763e+04, 1.875e+04] | 1.962e+04 [1.896e+04, 2.038e+04] | 3569 [3134, 3992] | 4795 [4315, 5282] | 1.146e+04 [1.093e+04, 1.201e+04] | 1.291e+04 [1.226e+04, 1.371e+04] |
| yin_qoe_vmaf | 88.22 [87.2, 89.14] | 84.68 [83.53, 85.74] | 82.03 [80.89, 83.13] | 81.76 [80.44, 82.96] | 75.29 [67.25, 80.69] | 3.542 [3.141, 3.941] | 6.186 [5.674, 6.715] | 6.458 [5.956, 6.968] | 12.93 [8.204, 20.58] |
| worst_stall_s (lower better) | 0.2754 [0.2122, 0.3478] | 0.3823 [0.3197, 0.4451] | 0.301 [0.2532, 0.3537] | 1.509 [1.356, 1.669] | 2.046 [1.72, 2.465] | 0.1069 [0.04707, 0.1653] | 0.02564 [-0.02798, 0.07529] | 1.234 [1.098, 1.382] | 1.77 [1.463, 2.17] |
| worst_segment_vmaf | 62.16 [61.43, 62.81] | 56.56 [55.55, 57.52] | 44.13 [42.91, 45.41] | 58.3 [57.44, 59.14] | 63.49 [62.9, 64.08] | 5.601 [4.837, 6.389] | 18.03 [16.81, 19.16] | 3.858 [3.271, 4.495] | -1.331 [-1.676, -1.002] |
| vmaf_p5 | 85.25 [84.35, 86.17] | 78.75 [77.5, 80] | 68.74 [67.16, 70.34] | 80.8 [79.66, 81.94] | 86.89 [86.04, 87.7] | 6.502 [5.735, 7.305] | 16.51 [15.34, 17.63] | 4.45 [3.861, 5.059] | -1.64 [-1.937, -1.35] |
| worst_segment_bitrate_kbps | 537.4 [528.6, 545.5] | 466.6 [455.2, 477.1] | 361.4 [348.4, 374] | 475 [463.6, 486.2] | 551.2 [543.7, 558.1] | 70.75 [61.23, 80.58] | 176 [163.3, 188.1] | 62.35 [53.24, 72.1] | -13.86 [-18.92, -8.65] |
| worst_switch_step_rungs (lower better) | 3.549 [3.452, 3.638] | 4.134 [4.058, 4.205] | 4.662 [4.587, 4.739] | 3.853 [3.767, 3.931] | 4.082 [4.011, 4.152] | 0.585 [0.5175, 0.6467] | 1.113 [1.014, 1.204] | 0.3033 [0.2425, 0.3675] | 0.5333 [0.4725, 0.5933] |
| redownload_bytes (lower better) | 1.606e+06 [1.505e+06, 1.72e+06] | 3.248e+06 [3.018e+06, 3.496e+06] | 3.398e+06 [3.164e+06, 3.646e+06] | 4.702e+06 [4.442e+06, 4.995e+06] | 2.594e+06 [2.423e+06, 2.784e+06] | 1.642e+06 [1.436e+06, 1.876e+06] | 1.792e+06 [1.573e+06, 2.026e+06] | 3.096e+06 [2.847e+06, 3.374e+06] | 9.882e+05 [8.056e+05, 1.183e+06] |
| total_bytes (lower better) | 5.346e+07 [5.209e+07, 5.476e+07] | 5.399e+07 [5.269e+07, 5.527e+07] | 5.302e+07 [5.172e+07, 5.426e+07] | 5.663e+07 [5.543e+07, 5.782e+07] | 5.826e+07 [5.712e+07, 5.935e+07] | 5.328e+05 [1.272e+05, 9.468e+05] | -4.356e+05 [-8.311e+05, -2.623e+04] | 3.17e+06 [2.766e+06, 3.645e+06] | 4.802e+06 [4.31e+06, 5.334e+06] |
| ssim_db_mean | 18.89 [18.78, 18.99] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.7 [18.59, 18.8] | 19.06 [18.96, 19.15] | 0.3275 [0.2897, 0.3664] | 0.5069 [0.4599, 0.5559] | 0.1946 [0.1714, 0.218] | -0.1696 [-0.1959, -0.1461] |
| ssim_db_abs_change (lower better) | 0.7419 [0.7345, 0.7494] | 0.8423 [0.8312, 0.8533] | 0.9491 [0.9324, 0.9656] | 0.7287 [0.7194, 0.7382] | 0.6748 [0.6658, 0.6845] | 0.1004 [0.0898, 0.1111] | 0.2073 [0.1906, 0.2251] | -0.01314 [-0.02138, -0.004968] | -0.06709 [-0.07519, -0.05787] |
| puffer_objective | 17.95 [17.78, 18.1] | 17.44 [17.25, 17.61] | 17.22 [17.04, 17.4] | 16.85 [16.63, 17.05] | 15.52 [13.95, 16.57] | 0.5061 [0.4421, 0.5694] | 0.7224 [0.6565, 0.7959] | 1.096 [1.002, 1.195] | 2.426 [1.479, 3.96] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.311 [0.1311, 0.6793] | 1.473 [1.155, 1.694] | 1.01 [0.8405, 1.149] | 8.056 [7.379, 8.953] | 12.91 [12.1, 14.03] | 1.162 (ub 1.353) | 0.6986 (ub 0.84) | 7.745 (ub 8.519) | 12.6 (ub 13.48) |
| stall_duration_s_p99 | 12.56 [6.314, 24.52] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 19.6 [15.5, 33.61] | 40.58 [27.35, 60.84] | -2.494 (ub 2.279) | -5.978 (ub -0.9446) | 7.04 (ub 13.62) | 28.02 (ub 43.96) |
| stall_duration_s_max | 55.05 [34.33, 55.05] | 76.68 [39.47, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 1857 [133.5, 1857] | 21.62 (ub 40.99) | 19.39 (ub 38.76) | 30.38 (ub 49.75) | 1802 (ub 1813) |
| startup_time_s_p90 | 1.102 [1.016, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.016, 1.226] | 1.102 [1.016, 1.226] | 0 (ub 0.004155) | 0 (ub 0.004155) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.513, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.513, 10.51] | 6.082 [4.513, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 6)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 92 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 0 cells of EXCLUDED_CELLS are outside the family, descriptive only; audit R3 A1).
- pooled / delivered_bitrate_kbps / fugu: ML advantage -214, p 1.1e-55, Holm 1e-53
- pooled / worst_segment_vmaf / fugu: ML advantage -1.331, p 6.1e-15, Holm 5.3e-13
- pooled / vmaf_p5 / fugu: ML advantage -1.64, p 3.6e-28, Holm 3.2e-26
- pooled / worst_segment_bitrate_kbps / fugu: ML advantage -13.86, p 1.9e-07, Holm 1.6e-05
- pooled / ssim_db_mean / fugu: ML advantage -0.1696, p 4.1e-44, Holm 3.7e-42
- pooled / ssim_db_abs_change / fugu: ML advantage -0.06709, p 1.5e-49, Holm 1.3e-47
(uncorrected one-sided 0.05 cells, descriptive: 11 of 92)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 266.8 [231.4, 299.6], p 0.000999 | 345 [307.5, 384.3], p 0.000999 | 479.1 [450.6, 509.2], p 0.000999 | 448.3 [304, 677.8], p 0.000999 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 409.6 [362, 453.4], p 0.000999 | 536.8 [486.7, 590], p 0.000999 | 937.4 [894.9, 982.8], p 0.000999 | 964.8 [811, 1211], p 0.000999 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 276.5 [239.7, 312.7], p 0.000999 | 344.6 [305.6, 385.7], p 0.000999 | 616.2 [579, 656.4], p 0.000999 | 847.5 [562, 1307], p 0.000999 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 218.9 [188.9, 246.6], p 0.000999 | 281.2 [249.2, 314.5], p 0.000999 | 395.3 [370.3, 422.6], p 0.000999 | 392.8 [248.6, 621.8], p 0.000999 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
