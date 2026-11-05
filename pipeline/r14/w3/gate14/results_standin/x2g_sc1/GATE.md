# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate x2g_sc1. 1200 windows, 1200 recordings, B=1000, seed 14050. analysis14 90f7ccbe478ddf0f from git origin/main (matches HASHES14.json). Primary: 6 of 10 Holm-rejected (NOT all); min z -1.79. analysis14 gate: primary_all_rejected False, secondary_ok False (8 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | -33.44 | -1.79 | False |
| dashjs_throughput:rebuffer_ratio | 0.001139 | 2.27 | False |
| dashjs_throughput:vmaf_mean | 2.221 | 16.05 | True |
| dashjs_bola:yin_qoe_bitrate | 44.75 | 2.12 | False |
| dashjs_bola:vmaf_mean | 3.9 | 21.96 | True |
| robustmpc:yin_qoe_bitrate | 184.2 | 11.94 | True |
| robustmpc:rebuffer_ratio | 0.01582 | 18.15 | True |
| robustmpc:vmaf_mean | 1.291 | 15.32 | True |
| fugu:yin_qoe_bitrate | 186.9 | 1.34 | False |
| fugu:rebuffer_ratio | 0.03415 | 20.11 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | -0.000363 | -0.76 | - |
| (fugu:vmaf_mean, descriptive) | -0.7353 | -10.42 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -379.4, 95% CI [-407.3, -354.6]
- switch_count vs dashjs_throughput: ML advantage -2.098, 95% CI [-2.408, -1.787]
- switch_count vs dashjs_bola: ML advantage -0.4767, 95% CI [-0.8975, -0.05575]
- switch_magnitude_kbps vs dashjs_throughput: ML advantage -1667, 95% CI [-2204, -1128]
- vmaf_p5 vs fugu: ML advantage -1.371, 95% CI [-1.627, -1.123]
- redownload_bytes vs dashjs_throughput: ML advantage -2.594e+06, 95% CI [-2.99e+06, -2.184e+06]
- redownload_bytes vs dashjs_bola: ML advantage -2.444e+06, 95% CI [-2.836e+06, -2.033e+06]
- redownload_bytes vs robustmpc: ML advantage -1.421e+06, 95% CI [-1.827e+06, -1.013e+06]
- redownload_bytes vs fugu: ML advantage -3.425e+06, 95% CI [-3.787e+06, -3.041e+06]
- total_bytes vs dashjs_throughput: ML advantage -1.493e+06, 95% CI [-1.999e+06, -9.936e+05]
- total_bytes vs dashjs_bola: ML advantage -2.462e+06, 95% CI [-2.956e+06, -1.991e+06]
- ssim_db_mean vs fugu: ML advantage -0.3245, 95% CI [-0.3499, -0.3011]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.85 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: FAIL (6 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=1000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 90f7ccbe478ddf0f.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3654 | 3687 | -33.44 | [-70.27, 3.592] | 18.64 | -1.794 | 0.96703 | 0.96703 | no |
| dashjs_throughput | rebuffer_ratio | superiority | 0.005224 | 0.006363 | 0.001139 | [0.0001922, 0.002093] | 0.0005025 | 2.266 | 0.01499 | 0.05594 | no |
| dashjs_throughput | vmaf_mean | superiority | 92.68 | 90.46 | 2.221 | [1.969, 2.488] | 0.1384 | 16.05 | 0.00100 | 0.00999 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3654 | 3609 | 44.75 | [5.452, 85.93] | 21.06 | 2.124 | 0.01399 | 0.05594 | no |
| dashjs_bola | vmaf_mean | superiority | 92.68 | 88.78 | 3.9 | [3.54, 4.247] | 0.1776 | 21.96 | 0.00100 | 0.00999 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3654 | 3469 | 184.2 | [153.3, 215.5] | 15.43 | 11.94 | 0.00100 | 0.00999 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.005224 | 0.02104 | 0.01582 | [0.01421, 0.01762] | 0.0008715 | 18.15 | 0.00100 | 0.00999 | yes |
| robustmpc | vmaf_mean | superiority | 92.68 | 91.39 | 1.291 | [1.127, 1.461] | 0.08428 | 15.32 | 0.00100 | 0.00999 | yes |
| fugu | yin_qoe_bitrate | superiority | 3654 | 3467 | 186.9 | [-21.51, 537.2] | 139.9 | 1.336 | 0.06194 | 0.12388 | no |
| fugu | rebuffer_ratio | superiority | 0.005224 | 0.03937 | 0.03415 | [0.03107, 0.03776] | 0.001698 | 20.11 | 0.00100 | 0.00999 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.005224 | 0.004861 | -0.000363 | [-0.001304, 0.0005401] | 0.0004751 | -0.7642 | 0.76523 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.68 | 93.42 | -0.7353 | [-0.8833, -0.6145] | 0.07054 | -10.42 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | -33.44 [-70.27, 3.592] | -357.1 [-399.4, -314.8] | 290.3 [241, 337.2] | n/a | -0.9071 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001139 [0.0001922, 0.002093] | -2.908e-05 [-0.0002741, 0.0001598] | 0.002307 [0.0001773, 0.003995] | n/a | 4.1 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.221 [1.969, 2.488] | 0.2418 [-0.04736, 0.5789] | 4.201 [3.78, 4.607] | n/a | 2.221 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 44.75 [5.452, 85.93] | -340.3 [-388.5, -291.8] | 429.8 [372.8, 483.9] | n/a | 1.24 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.9 [3.54, 4.247] | 0.4767 [0.1857, 0.842] | 7.324 [6.83, 7.803] | n/a | 3.9 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 184.2 [153.3, 215.5] | -157.7 [-181.8, -133.1] | 526 [483.4, 567.4] | n/a | 5.308 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01582 [0.01421, 0.01762] | 0.0009839 [0.0005025, 0.001541] | 0.03065 [0.02744, 0.0336] | n/a | 56.94 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.291 [1.127, 1.461] | -0.03906 [-0.09453, 0.02008] | 2.621 [2.305, 2.903] | n/a | 1.291 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 186.9 [-21.51, 537.2] | -332.4 [-361.7, -304.1] | 706.1 [299.5, 1320] | n/a | 5.391 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03415 [0.03107, 0.03776] | 0.0008873 [0.0002984, 0.001564] | 0.0674 [0.06215, 0.07274] | n/a | 122.9 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | -357.1 [-399.4, -314.8] | -2.908e-05 [-0.0002741, 0.0001598] | 0.2418 [-0.04736, 0.5789] | -340.3 [-388.5, -291.8] | 0.4767 [0.1857, 0.842] | -157.7 [-181.8, -133.1] | 0.0009839 [0.0005025, 0.001541] | -0.03906 [-0.09453, 0.02008] | -332.4 [-361.7, -304.1] | 0.0008873 [0.0002984, 0.001564] |
| slow | 600 | 290.3 [241, 337.2] | 0.002307 [0.0001773, 0.003995] | 4.201 [3.78, 4.607] | 429.8 [372.8, 483.9] | 7.324 [6.83, 7.803] | 526 [483.4, 567.4] | 0.03065 [0.02744, 0.0336] | 2.621 [2.305, 2.903] | 706.1 [299.5, 1320] | 0.0674 [0.06215, 0.07274] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3654 [3547, 3754] | 3687 [3567, 3806] | 3609 [3483, 3733] | 3469 [3343, 3590] | 3467 [3089, 3735] | -33.44 [-70.27, 3.592] | 44.75 [5.452, 85.93] | 184.2 [153.3, 215.5] | 186.9 [-21.51, 537.2] |
| rebuffer_ratio (lower better) | 0.005224 [0.003874, 0.006861] | 0.006363 [0.004937, 0.008053] | 0.004861 [0.003558, 0.006416] | 0.02104 [0.01898, 0.02351] | 0.03937 [0.03549, 0.04396] | 0.001139 [0.0001922, 0.002093] | -0.000363 [-0.001304, 0.0005401] | 0.01582 [0.01421, 0.01762] | 0.03415 [0.03107, 0.03776] |
| vmaf_mean | 92.68 [92.16, 93.17] | 90.46 [89.83, 91.07] | 88.78 [88.12, 89.44] | 91.39 [90.8, 91.96] | 93.42 [92.99, 93.83] | 2.221 [1.969, 2.488] | 3.9 [3.54, 4.247] | 1.291 [1.127, 1.461] | -0.7353 [-0.8833, -0.6145] |
| p1203_o46 | 4.004 [3.964, 4.041] | 3.758 [3.708, 3.806] | 3.681 [3.629, 3.732] | 3.624 [3.571, 3.677] | 3.548 [3.49, 3.605] | 0.2461 [0.2216, 0.2699] | 0.3225 [0.2925, 0.354] | 0.3802 [0.3518, 0.4088] | 0.4562 [0.4224, 0.4917] |
| stall_count (lower better) | 0.43 [0.305, 0.585] | 0.8367 [0.705, 0.9992] | 0.6633 [0.5416, 0.8217] | 1.667 [1.519, 1.844] | 3.705 [3.427, 3.998] | 0.4067 [0.34, 0.4725] | 0.2333 [0.175, 0.2892] | 1.238 [1.131, 1.352] | 3.275 [3.043, 3.504] |
| stall_duration_s (lower better) | 0.6183 [0.4321, 0.8446] | 0.7395 [0.5362, 0.9937] | 0.5702 [0.3832, 0.8083] | 2.346 [2.082, 2.666] | 7.758 [4.255, 13.73] | 0.1211 [-0.02041, 0.2667] | -0.04812 [-0.1848, 0.08967] | 1.728 [1.528, 1.946] | 7.139 [3.711, 12.91] |
| startup_time_s (lower better) | 0.5852 [0.5129, 0.6774] | 0.5464 [0.4928, 0.6125] | 0.5464 [0.4928, 0.6125] | 0.5852 [0.5129, 0.6774] | 0.5852 [0.5129, 0.6774] | -0.03876 [-0.07449, -0.01003] | -0.03876 [-0.07449, -0.01003] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 3957 [3854, 4056] | 3949 [3834, 4061] | 3884 [3767, 4002] | 3976 [3865, 4084] | 4336 [4233, 4434] | 8.023 [-21.72, 37.59] | 72.59 [41.13, 105.2] | -19.13 [-38.22, 0.6753] | -379.4 [-407.3, -354.6] |
| switch_count (lower better) | 8.153 [7.999, 8.318] | 6.056 [5.724, 6.381] | 7.677 [7.232, 8.109] | 12.46 [12.02, 12.9] | 13.13 [12.64, 13.64] | -2.098 [-2.408, -1.787] | -0.4767 [-0.8975, -0.05575] | 4.303 [3.912, 4.734] | 4.981 [4.465, 5.526] |
| switch_magnitude_rungs (lower better) | 10.98 [10.75, 11.2] | 11.66 [11.14, 12.14] | 15.43 [14.67, 16.18] | 17.27 [16.8, 17.75] | 18.15 [17.55, 18.76] | 0.6817 [0.1391, 1.18] | 4.455 [3.676, 5.238] | 6.294 [5.787, 6.799] | 7.171 [6.488, 7.918] |
| switch_magnitude_kbps (lower better) | 1.194e+04 [1.161e+04, 1.225e+04] | 1.028e+04 [9808, 1.072e+04] | 1.15e+04 [1.096e+04, 1.204e+04] | 1.721e+04 [1.673e+04, 1.774e+04] | 1.928e+04 [1.866e+04, 2.001e+04] | -1667 [-2204, -1128] | -442 [-1060, 161.3] | 5266 [4714, 5871] | 7332 [6536, 8229] |
| yin_qoe_vmaf | 88.03 [87, 88.96] | 84.68 [83.53, 85.74] | 82.03 [80.89, 83.13] | 82.51 [81.23, 83.68] | 74.12 [61.84, 81.52] | 3.353 [2.935, 3.769] | 5.998 [5.474, 6.536] | 5.525 [5.005, 6.054] | 13.91 [7.101, 25.45] |
| worst_stall_s (lower better) | 0.3219 [0.2511, 0.4105] | 0.3823 [0.3197, 0.4451] | 0.301 [0.2532, 0.3537] | 1.326 [1.184, 1.49] | 1.868 [1.539, 2.309] | 0.06041 [-0.01683, 0.1372] | -0.02087 [-0.09445, 0.04917] | 1.004 [0.864, 1.157] | 1.547 [1.236, 1.975] |
| worst_segment_vmaf | 63.59 [62.98, 64.12] | 56.56 [55.55, 57.52] | 44.13 [42.91, 45.41] | 58.04 [57.17, 58.86] | 63.33 [62.71, 63.92] | 7.028 [6.267, 7.829] | 19.46 [18.25, 20.62] | 5.551 [4.906, 6.206] | 0.2546 [0.04819, 0.4634] |
| vmaf_p5 | 85.35 [84.47, 86.14] | 78.75 [77.5, 80] | 68.74 [67.16, 70.34] | 80.27 [79.09, 81.41] | 86.72 [85.84, 87.52] | 6.6 [5.859, 7.38] | 16.61 [15.4, 17.69] | 5.077 [4.474, 5.704] | -1.371 [-1.627, -1.123] |
| worst_segment_bitrate_kbps | 557 [549.9, 563.4] | 466.6 [455.2, 477.1] | 361.4 [348.4, 374] | 468.7 [457.1, 479.9] | 549.7 [542.2, 556.9] | 90.36 [81.38, 99.31] | 195.6 [183.3, 207.4] | 88.28 [78.07, 97.34] | 7.23 [4.079, 10.47] |
| worst_switch_step_rungs (lower better) | 2.822 [2.757, 2.882] | 4.134 [4.058, 4.205] | 4.662 [4.587, 4.739] | 3.843 [3.757, 3.923] | 4.1 [4.027, 4.166] | 1.312 [1.259, 1.368] | 1.841 [1.765, 1.917] | 1.022 [0.9608, 1.08] | 1.278 [1.232, 1.323] |
| redownload_bytes (lower better) | 5.842e+06 [5.587e+06, 6.09e+06] | 3.248e+06 [3.018e+06, 3.496e+06] | 3.398e+06 [3.164e+06, 3.646e+06] | 4.422e+06 [4.184e+06, 4.708e+06] | 2.418e+06 [2.257e+06, 2.598e+06] | -2.594e+06 [-2.99e+06, -2.184e+06] | -2.444e+06 [-2.836e+06, -2.033e+06] | -1.421e+06 [-1.827e+06, -1.013e+06] | -3.425e+06 [-3.787e+06, -3.041e+06] |
| total_bytes (lower better) | 5.549e+07 [5.402e+07, 5.692e+07] | 5.399e+07 [5.269e+07, 5.527e+07] | 5.302e+07 [5.172e+07, 5.426e+07] | 5.548e+07 [5.425e+07, 5.668e+07] | 5.787e+07 [5.671e+07, 5.901e+07] | -1.493e+06 [-1.999e+06, -9.936e+05] | -2.462e+06 [-2.956e+06, -1.991e+06] | -4672 [-5.157e+05, 5.395e+05] | 2.387e+06 [1.76e+06, 3.019e+06] |
| ssim_db_mean | 18.73 [18.62, 18.82] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.14] | 0.163 [0.1233, 0.2019] | 0.3424 [0.2963, 0.3919] | 0.07646 [0.05134, 0.1004] | -0.3245 [-0.3499, -0.3011] |
| ssim_db_abs_change (lower better) | 0.6421 [0.6353, 0.6492] | 0.8423 [0.8312, 0.8533] | 0.9491 [0.9324, 0.9656] | 0.7177 [0.7084, 0.727] | 0.6752 [0.6662, 0.6848] | 0.2002 [0.1887, 0.2116] | 0.3071 [0.2883, 0.3256] | 0.07566 [0.0669, 0.08433] | 0.03317 [0.02462, 0.04254] |
| puffer_objective | 17.85 [17.68, 18] | 17.44 [17.25, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.79, 17.2] | 15.28 [12.88, 16.73] | 0.4077 [0.3374, 0.4793] | 0.624 [0.5488, 0.7098] | 0.8416 [0.7488, 0.9419] | 2.564 [1.195, 4.868] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.7347 [0.3749, 1.081] | 1.473 [1.155, 1.694] | 1.01 [0.8405, 1.149] | 6.643 [5.963, 7.534] | 11.73 [10.72, 12.49] | 0.7383 (ub 0.9737) | 0.2749 (ub 0.4762) | 5.908 (ub 6.646) | 10.99 (ub 11.65) |
| stall_duration_s_p99 | 10.13 [6.477, 24.27] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -0.0689 (ub 2.386) | -3.553 (ub -0.6917) | 8.152 (ub 11.09) | 24.66 (ub 38.48) |
| stall_duration_s_max | 59.31 [35.69, 59.31] | 76.68 [39.47, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 17.37 (ub 32.93) | 15.14 (ub 30.69) | 26.12 (ub 41.68) | 2122 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.016, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.016, 1.226] | 1.102 [1.016, 1.226] | 0 (ub 0.004155) | 0 (ub 0.004155) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.513, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.513, 10.51] | 6.082 [4.513, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: False; secondary_ok: False; violations: 8)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 12 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z).
- pooled / switch_count / dashjs_throughput: ML advantage -2.098, p 3.8e-38, Holm 3e-36
- pooled / switch_magnitude_kbps / dashjs_throughput: ML advantage -1667, p 1.7e-09, Holm 1.3e-07
- pooled / redownload_bytes / dashjs_throughput: ML advantage -2.594e+06, p 2.2e-34, Holm 1.7e-32
- pooled / redownload_bytes / dashjs_bola: ML advantage -2.444e+06, p 1.7e-30, Holm 1.3e-28
- pooled / redownload_bytes / robustmpc: ML advantage -1.421e+06, p 3.5e-11, Holm 2.6e-09
- pooled / redownload_bytes / fugu: ML advantage -3.425e+06, p 4.9e-70, Holm 3.9e-68
- pooled / total_bytes / dashjs_throughput: ML advantage -1.493e+06, p 1.1e-08, Holm 8.4e-07
- pooled / total_bytes / dashjs_bola: ML advantage -2.462e+06, p 2e-22, Holm 1.6e-20
(uncorrected one-sided 0.05 cells, descriptive: 12 of 80)
(excluded cells, outside the gate family, descriptive: 12 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | -33.44 [-70.27, 3.592], p 0.967 | 44.75 [5.452, 85.93], p 0.014 | 184.2 [153.3, 215.5], p 0.000999 | 186.9 [-21.51, 537.2], p 0.0619 |
| avoid instability (lambda 3, mu = mu_s = 3000) | -100.1 [-152.3, -48.3], p 0.999 | 27.07 [-32.54, 88.29], p 0.195 | 394.8 [346.2, 443.1], p 0.000999 | 480.2 [258.7, 835], p 0.000999 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | -28.5 [-66.9, 9.55], p 0.924 | 39.54 [-1.509, 83.87], p 0.031 | 287.8 [247.3, 329.7], p 0.000999 | 615.2 [204.5, 1315], p 0.000999 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | -12.44 [-43.59, 18.07], p 0.796 | 49.91 [16.73, 84.93], p 0.003 | 166.4 [139.3, 193.6], p 0.000999 | 203.1 [-4.585, 555.5], p 0.034 |

## Worst-case sensitivity (descriptive): 6 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
