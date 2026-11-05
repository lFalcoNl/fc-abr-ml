# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate x2g_sc3. 1200 windows, 1200 recordings, B=1000, seed 14050. analysis14 90f7ccbe478ddf0f from git origin/main (matches HASHES14.json). Primary: 5 of 10 Holm-rejected (NOT all); min z -20.29. analysis14 gate: primary_all_rejected False, secondary_ok False (19 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | -452.9 | -20.29 | False |
| dashjs_throughput:rebuffer_ratio | -0.001718 | -3.08 | False |
| dashjs_throughput:vmaf_mean | 1.639 | 11.85 | True |
| dashjs_bola:yin_qoe_bitrate | -374.7 | -15.43 | False |
| dashjs_bola:vmaf_mean | 3.318 | 18.94 | True |
| robustmpc:yin_qoe_bitrate | -235.3 | -12.46 | False |
| robustmpc:rebuffer_ratio | 0.01296 | 14.12 | True |
| robustmpc:vmaf_mean | 0.709 | 8.47 | True |
| fugu:yin_qoe_bitrate | -232.5 | -1.64 | False |
| fugu:rebuffer_ratio | 0.03129 | 18.65 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | -0.00322 | -5.52 | - |
| (fugu:vmaf_mean, descriptive) | -1.317 | -19.46 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- stall_duration_s vs dashjs_throughput: ML advantage -0.207, 95% CI [-0.3367, -0.09048]
- stall_duration_s vs dashjs_bola: ML advantage -0.3763, 95% CI [-0.5234, -0.2505]
- delivered_bitrate_kbps vs dashjs_throughput: ML advantage -305.8, 95% CI [-342.7, -268.6]
- delivered_bitrate_kbps vs dashjs_bola: ML advantage -241.2, 95% CI [-280, -201.5]
- delivered_bitrate_kbps vs robustmpc: ML advantage -332.9, 95% CI [-360.3, -305.3]
- delivered_bitrate_kbps vs fugu: ML advantage -693.2, 95% CI [-727.2, -662.1]
- switch_count vs dashjs_throughput: ML advantage -5.782, 95% CI [-6.067, -5.477]
- switch_count vs dashjs_bola: ML advantage -4.162, 95% CI [-4.561, -3.774]
- switch_magnitude_rungs vs dashjs_throughput: ML advantage -3.061, 95% CI [-3.548, -2.57]
- switch_magnitude_kbps vs dashjs_throughput: ML advantage -5390, 95% CI [-5942, -4843]
- switch_magnitude_kbps vs dashjs_bola: ML advantage -4164, 95% CI [-4799, -3551]
- worst_stall_s vs dashjs_throughput: ML advantage -0.1364, 95% CI [-0.2241, -0.06004]
- worst_stall_s vs dashjs_bola: ML advantage -0.2176, 95% CI [-0.3066, -0.1433]
- vmaf_p5 vs fugu: ML advantage -2.175, 95% CI [-2.437, -1.91]
- redownload_bytes vs dashjs_throughput: ML advantage -7.95e+06, 95% CI [-8.536e+06, -7.364e+06]
- redownload_bytes vs dashjs_bola: ML advantage -7.8e+06, 95% CI [-8.383e+06, -7.227e+06]
- redownload_bytes vs robustmpc: ML advantage -6.776e+06, 95% CI [-7.353e+06, -6.177e+06]
- redownload_bytes vs fugu: ML advantage -8.78e+06, 95% CI [-9.3e+06, -8.22e+06]
- total_bytes vs dashjs_throughput: ML advantage -3.078e+06, 95% CI [-3.715e+06, -2.468e+06]
- total_bytes vs dashjs_bola: ML advantage -4.046e+06, 95% CI [-4.668e+06, -3.448e+06]
- total_bytes vs robustmpc: ML advantage -1.589e+06, 95% CI [-2.226e+06, -9.366e+05]
- ssim_db_mean vs dashjs_throughput: ML advantage -0.1205, 95% CI [-0.1662, -0.07633]
- ssim_db_mean vs robustmpc: ML advantage -0.2071, 95% CI [-0.2356, -0.1771]
- ssim_db_mean vs fugu: ML advantage -0.6081, 95% CI [-0.6355, -0.5822]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.70 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: FAIL (5 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=1000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 90f7ccbe478ddf0f.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3234 | 3687 | -452.9 | [-495.7, -409.4] | 22.32 | -20.29 | 1.00000 | 1.00000 | no |
| dashjs_throughput | rebuffer_ratio | superiority | 0.008081 | 0.006363 | -0.001718 | [-0.002859, -0.0007016] | 0.0005586 | -3.077 | 1.00000 | 1.00000 | no |
| dashjs_throughput | vmaf_mean | superiority | 92.1 | 90.46 | 1.639 | [1.378, 1.905] | 0.1383 | 11.85 | 0.00100 | 0.00999 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3234 | 3609 | -374.7 | [-422.9, -326.6] | 24.27 | -15.43 | 1.00000 | 1.00000 | no |
| dashjs_bola | vmaf_mean | superiority | 92.1 | 88.78 | 3.318 | [2.986, 3.667] | 0.1752 | 18.94 | 0.00100 | 0.00999 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3234 | 3469 | -235.3 | [-272.8, -196.2] | 18.88 | -12.46 | 1.00000 | 1.00000 | no |
| robustmpc | rebuffer_ratio | superiority | 0.008081 | 0.02104 | 0.01296 | [0.01117, 0.01484] | 0.0009177 | 14.12 | 0.00100 | 0.00999 | yes |
| robustmpc | vmaf_mean | superiority | 92.1 | 91.39 | 0.709 | [0.5478, 0.8779] | 0.08372 | 8.468 | 0.00100 | 0.00999 | yes |
| fugu | yin_qoe_bitrate | superiority | 3234 | 3467 | -232.5 | [-445.7, 116.2] | 141.7 | -1.641 | 0.93207 | 1.00000 | no |
| fugu | rebuffer_ratio | superiority | 0.008081 | 0.03937 | 0.03129 | [0.02819, 0.03485] | 0.001678 | 18.65 | 0.00100 | 0.00999 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.008081 | 0.004861 | -0.00322 | [-0.004409, -0.002194] | 0.0005833 | -5.521 | 1.00000 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.1 | 93.42 | -1.317 | [-1.462, -1.197] | 0.0677 | -19.46 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | -452.9 [-495.7, -409.4] | -846.3 [-895, -796.9] | -59.47 [-115.9, -5.276] | n/a | -12.28 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | -0.001718 [-0.002859, -0.0007016] | -9.657e-05 [-0.0003011, 7.891e-05] | -0.00334 [-0.005551, -0.001252] | n/a | -6.186 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 1.639 [1.378, 1.905] | -0.1973 [-0.4863, 0.139] | 3.476 [3.038, 3.917] | n/a | 1.639 VMAF points (SESOI 2: below) |
| dashjs_bola:yin_qoe_bitrate | -374.7 [-422.9, -326.6] | -829.4 [-882.8, -776.8] | 80.07 [18.11, 141.9] | n/a | -10.38 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.318 [2.986, 3.667] | 0.03761 [-0.2585, 0.4002] | 6.599 [6.101, 7.083] | n/a | 3.318 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | -235.3 [-272.8, -196.2] | -646.8 [-683.2, -611.3] | 176.3 [126.8, 222.6] | n/a | -6.781 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01296 [0.01117, 0.01484] | 0.0009165 [0.0004027, 0.001485] | 0.025 [0.02164, 0.02816] | n/a | 46.65 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 0.709 [0.5478, 0.8779] | -0.4781 [-0.5374, -0.4149] | 1.896 [1.604, 2.2] | n/a | 0.709 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | -232.5 [-445.7, 116.2] | -821.5 [-859.6, -783.9] | 356.4 [-54.64, 978.5] | n/a | -6.708 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03129 [0.02819, 0.03485] | 0.0008198 [0.0002864, 0.001408] | 0.06176 [0.05645, 0.06702] | n/a | 112.6 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | -846.3 [-895, -796.9] | -9.657e-05 [-0.0003011, 7.891e-05] | -0.1973 [-0.4863, 0.139] | -829.4 [-882.8, -776.8] | 0.03761 [-0.2585, 0.4002] | -646.8 [-683.2, -611.3] | 0.0009165 [0.0004027, 0.001485] | -0.4781 [-0.5374, -0.4149] | -821.5 [-859.6, -783.9] | 0.0008198 [0.0002864, 0.001408] |
| slow | 600 | -59.47 [-115.9, -5.276] | -0.00334 [-0.005551, -0.001252] | 3.476 [3.038, 3.917] | 80.07 [18.11, 141.9] | 6.599 [6.101, 7.083] | 176.3 [126.8, 222.6] | 0.025 [0.02164, 0.02816] | 1.896 [1.604, 2.2] | 356.4 [-54.64, 978.5] | 0.06176 [0.05645, 0.06702] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3234 [3130, 3330] | 3687 [3567, 3806] | 3609 [3483, 3733] | 3469 [3343, 3590] | 3467 [3089, 3735] | -452.9 [-495.7, -409.4] | -374.7 [-422.9, -326.6] | -235.3 [-272.8, -196.2] | -232.5 [-445.7, 116.2] |
| rebuffer_ratio (lower better) | 0.008081 [0.006531, 0.009997] | 0.006363 [0.004937, 0.008053] | 0.004861 [0.003558, 0.006416] | 0.02104 [0.01898, 0.02351] | 0.03937 [0.03549, 0.04396] | -0.001718 [-0.002859, -0.0007016] | -0.00322 [-0.004409, -0.002194] | 0.01296 [0.01117, 0.01484] | 0.03129 [0.02819, 0.03485] |
| vmaf_mean | 92.1 [91.57, 92.57] | 90.46 [89.83, 91.07] | 88.78 [88.12, 89.44] | 91.39 [90.8, 91.96] | 93.42 [92.99, 93.83] | 1.639 [1.378, 1.905] | 3.318 [2.986, 3.667] | 0.709 [0.5478, 0.8779] | -1.317 [-1.462, -1.197] |
| p1203_o46 | 3.847 [3.807, 3.886] | 3.758 [3.708, 3.806] | 3.681 [3.629, 3.732] | 3.624 [3.571, 3.677] | 3.548 [3.49, 3.605] | 0.08952 [0.06759, 0.1099] | 0.1659 [0.139, 0.1937] | 0.2236 [0.1999, 0.2483] | 0.2995 [0.2685, 0.3317] |
| stall_count (lower better) | 0.6775 [0.5483, 0.8475] | 0.8367 [0.705, 0.9992] | 0.6633 [0.5416, 0.8217] | 1.667 [1.519, 1.844] | 3.705 [3.427, 3.998] | 0.1592 [0.08248, 0.2292] | -0.01417 [-0.08667, 0.0525] | 0.99 [0.8708, 1.112] | 3.027 [2.796, 3.258] |
| stall_duration_s (lower better) | 0.9465 [0.7297, 1.219] | 0.7395 [0.5362, 0.9937] | 0.5702 [0.3832, 0.8083] | 2.346 [2.082, 2.666] | 7.758 [4.255, 13.73] | -0.207 [-0.3367, -0.09048] | -0.3763 [-0.5234, -0.2505] | 1.399 [1.2, 1.613] | 6.811 [3.407, 12.56] |
| startup_time_s (lower better) | 0.5852 [0.5129, 0.6774] | 0.5464 [0.4928, 0.6125] | 0.5464 [0.4928, 0.6125] | 0.5852 [0.5129, 0.6774] | 0.5852 [0.5129, 0.6774] | -0.03876 [-0.07449, -0.01003] | -0.03876 [-0.07449, -0.01003] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 3643 [3545, 3736] | 3949 [3834, 4061] | 3884 [3767, 4002] | 3976 [3865, 4084] | 4336 [4233, 4434] | -305.8 [-342.7, -268.6] | -241.2 [-280, -201.5] | -332.9 [-360.3, -305.3] | -693.2 [-727.2, -662.1] |
| switch_count (lower better) | 11.84 [11.64, 12.02] | 6.056 [5.724, 6.381] | 7.677 [7.232, 8.109] | 12.46 [12.02, 12.9] | 13.13 [12.64, 13.64] | -5.782 [-6.067, -5.477] | -4.162 [-4.561, -3.774] | 0.6183 [0.2583, 1.005] | 1.296 [0.8116, 1.804] |
| switch_magnitude_rungs (lower better) | 14.72 [14.5, 14.92] | 11.66 [11.14, 12.14] | 15.43 [14.67, 16.18] | 17.27 [16.8, 17.75] | 18.15 [17.55, 18.76] | -3.061 [-3.548, -2.57] | 0.7125 [-0.0509, 1.429] | 2.552 [2.077, 3.063] | 3.428 [2.77, 4.113] |
| switch_magnitude_kbps (lower better) | 1.567e+04 [1.532e+04, 1.601e+04] | 1.028e+04 [9808, 1.072e+04] | 1.15e+04 [1.096e+04, 1.204e+04] | 1.721e+04 [1.673e+04, 1.774e+04] | 1.928e+04 [1.866e+04, 2.001e+04] | -5390 [-5942, -4843] | -4164 [-4799, -3551] | 1543 [992.2, 2129] | 3610 [2804, 4449] |
| yin_qoe_vmaf | 86.66 [85.57, 87.63] | 84.68 [83.53, 85.74] | 82.03 [80.89, 83.13] | 82.51 [81.23, 83.68] | 74.12 [61.84, 81.52] | 1.977 [1.571, 2.338] | 4.621 [4.067, 5.137] | 4.149 [3.688, 4.603] | 12.53 [5.79, 24.02] |
| worst_stall_s (lower better) | 0.5187 [0.4325, 0.6198] | 0.3823 [0.3197, 0.4451] | 0.301 [0.2532, 0.3537] | 1.326 [1.184, 1.49] | 1.868 [1.539, 2.309] | -0.1364 [-0.2241, -0.06004] | -0.2176 [-0.3066, -0.1433] | 0.8076 [0.6728, 0.9552] | 1.35 [1.025, 1.792] |
| worst_segment_vmaf | 63.55 [62.95, 64.11] | 56.56 [55.55, 57.52] | 44.13 [42.91, 45.41] | 58.04 [57.17, 58.86] | 63.33 [62.71, 63.92] | 6.989 [6.223, 7.781] | 19.42 [18.17, 20.62] | 5.511 [4.883, 6.167] | 0.2149 [-0.01573, 0.4578] |
| vmaf_p5 | 84.55 [83.7, 85.32] | 78.75 [77.5, 80] | 68.74 [67.16, 70.34] | 80.27 [79.09, 81.41] | 86.72 [85.84, 87.52] | 5.796 [5.019, 6.65] | 15.8 [14.63, 16.92] | 4.273 [3.635, 4.901] | -2.175 [-2.437, -1.91] |
| worst_segment_bitrate_kbps | 549.9 [542.6, 556.6] | 466.6 [455.2, 477.1] | 361.4 [348.4, 374] | 468.7 [457.1, 479.9] | 549.7 [542.2, 556.9] | 83.28 [74.43, 92.36] | 188.5 [176.4, 200.6] | 81.2 [71.51, 90.17] | 0.1533 [-3.345, 3.761] |
| worst_switch_step_rungs (lower better) | 2.466 [2.422, 2.508] | 4.134 [4.058, 4.205] | 4.662 [4.587, 4.739] | 3.843 [3.757, 3.923] | 4.1 [4.027, 4.166] | 1.668 [1.614, 1.72] | 2.197 [2.134, 2.261] | 1.377 [1.317, 1.44] | 1.634 [1.588, 1.677] |
| redownload_bytes (lower better) | 1.12e+07 [1.076e+07, 1.162e+07] | 3.248e+06 [3.018e+06, 3.496e+06] | 3.398e+06 [3.164e+06, 3.646e+06] | 4.422e+06 [4.184e+06, 4.708e+06] | 2.418e+06 [2.257e+06, 2.598e+06] | -7.95e+06 [-8.536e+06, -7.364e+06] | -7.8e+06 [-8.383e+06, -7.227e+06] | -6.776e+06 [-7.353e+06, -6.177e+06] | -8.78e+06 [-9.3e+06, -8.22e+06] |
| total_bytes (lower better) | 5.707e+07 [5.548e+07, 5.864e+07] | 5.399e+07 [5.269e+07, 5.527e+07] | 5.302e+07 [5.172e+07, 5.426e+07] | 5.548e+07 [5.425e+07, 5.668e+07] | 5.787e+07 [5.671e+07, 5.901e+07] | -3.078e+06 [-3.715e+06, -2.468e+06] | -4.046e+06 [-4.668e+06, -3.448e+06] | -1.589e+06 [-2.226e+06, -9.366e+05] | 8.024e+05 [9.394e+04, 1.545e+06] |
| ssim_db_mean | 18.44 [18.34, 18.53] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.14] | -0.1205 [-0.1662, -0.07633] | 0.05879 [0.008067, 0.1127] | -0.2071 [-0.2356, -0.1771] | -0.6081 [-0.6355, -0.5822] |
| ssim_db_abs_change (lower better) | 0.5991 [0.5929, 0.6053] | 0.8423 [0.8312, 0.8533] | 0.9491 [0.9324, 0.9656] | 0.7177 [0.7084, 0.727] | 0.6752 [0.6662, 0.6848] | 0.2432 [0.2312, 0.2546] | 0.35 [0.3309, 0.3691] | 0.1186 [0.1101, 0.1278] | 0.07615 [0.06784, 0.08486] |
| puffer_objective | 17.48 [17.3, 17.63] | 17.44 [17.25, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.79, 17.2] | 15.28 [12.88, 16.73] | 0.03497 [-0.03449, 0.1026] | 0.2513 [0.1685, 0.3297] | 0.4689 [0.3766, 0.5616] | 2.191 [0.8227, 4.495] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 2.003 [1.471, 2.602] | 1.473 [1.155, 1.694] | 1.01 [0.8405, 1.149] | 6.643 [5.963, 7.534] | 11.73 [10.72, 12.49] | -0.5299 (ub -0.1748) | -0.9933 (ub -0.6429) | 4.64 (ub 5.404) | 9.724 (ub 10.37) |
| stall_duration_s_p99 | 17.63 [10.63, 32.19] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -7.568 (ub -2.468) | -11.05 (ub -5.573) | 0.6527 (ub 7.639) | 17.16 (ub 34.33) |
| stall_duration_s_max | 80.4 [41.56, 80.4] | 76.68 [39.47, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | -3.717 (ub -0.1298) | -5.952 (ub -0.1298) | 5.037 (ub 5.037) | 2101 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.016, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.016, 1.226] | 1.102 [1.016, 1.226] | 0 (ub 0.004155) | 0 (ub 0.004155) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.513, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.513, 10.51] | 6.082 [4.513, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: False; secondary_ok: False; violations: 19)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 12 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z).
- pooled / stall_duration_s / dashjs_throughput: ML advantage -0.207, p 0.00075, Holm 0.047
- pooled / delivered_bitrate_kbps / dashjs_throughput: ML advantage -305.8, p 1.9e-59, Holm 1.4e-57
- pooled / delivered_bitrate_kbps / dashjs_bola: ML advantage -241.2, p 1.5e-33, Holm 9.9e-32
- pooled / delivered_bitrate_kbps / robustmpc: ML advantage -332.9, p 4.7e-140, Holm 3.6e-138
- pooled / switch_count / dashjs_throughput: ML advantage -5.782, p 4e-317, Holm 3.2e-315
- pooled / switch_count / dashjs_bola: ML advantage -4.162, p 9.1e-95, Holm 6.8e-93
- pooled / switch_magnitude_rungs / dashjs_throughput: ML advantage -3.061, p 2.8e-33, Holm 1.9e-31
- pooled / switch_magnitude_kbps / dashjs_throughput: ML advantage -5390, p 1.5e-79, Holm 1.1e-77
- pooled / switch_magnitude_kbps / dashjs_bola: ML advantage -4164, p 3.3e-38, Holm 2.3e-36
- pooled / worst_stall_s / dashjs_throughput: ML advantage -0.1364, p 0.00075, Holm 0.047
- pooled / redownload_bytes / dashjs_throughput: ML advantage -7.95e+06, p 2.4e-152, Holm 1.9e-150
- pooled / redownload_bytes / dashjs_bola: ML advantage -7.8e+06, p 1.6e-146, Holm 1.3e-144
- pooled / redownload_bytes / robustmpc: ML advantage -6.776e+06, p 6.3e-108, Holm 4.7e-106
- pooled / redownload_bytes / fugu: ML advantage -8.78e+06, p 1.2e-204, Holm 9.4e-203
- pooled / total_bytes / dashjs_throughput: ML advantage -3.078e+06, p 5.2e-23, Holm 3.4e-21
- pooled / total_bytes / dashjs_bola: ML advantage -4.046e+06, p 1.2e-42, Holm 8.1e-41
- pooled / total_bytes / robustmpc: ML advantage -1.589e+06, p 3.2e-07, Holm 2e-05
- pooled / ssim_db_mean / dashjs_throughput: ML advantage -0.1205, p 8.1e-08, Holm 5.3e-06
- pooled / ssim_db_mean / robustmpc: ML advantage -0.2071, p 1.3e-44, Holm 9.4e-43
(uncorrected one-sided 0.05 cells, descriptive: 23 of 80)
(excluded cells, outside the gate family, descriptive: 12 cells, 7 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | -452.9 [-495.7, -409.4], p 1 | -374.7 [-422.9, -326.6], p 1 | -235.3 [-272.8, -196.2], p 1 | -232.5 [-445.7, 116.2], p 0.932 |
| avoid instability (lambda 3, mu = mu_s = 3000) | -668.5 [-727.3, -609.5], p 1 | -541.2 [-609.4, -473.6], p 1 | -173.5 [-229.2, -117.1], p 1 | -88.15 [-317, 272.1], p 0.709 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | -467.6 [-511.6, -422.4], p 1 | -399.6 [-449.6, -350.6], p 1 | -151.3 [-196.9, -103.5], p 1 | 176.1 [-242.1, 886.7], p 0.263 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | -385.8 [-422.4, -348.9], p 1 | -323.5 [-365, -283.2], p 1 | -206.9 [-240, -173], p 1 | -170.3 [-383.5, 183.9], p 0.867 |

## Worst-case sensitivity (descriptive): 5 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
