# R19 simulator development check (r19m_c3, none_j0, 2000 windows): PASS

Candidate R19_r19m_c3_none_j0_halfB. 2000 windows, 1883 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.48. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 330.6 | 21.67 | True |
| dashjs_throughput:rebuffer_ratio | 0.001126 | 3.48 | True |
| dashjs_throughput:vmaf_mean | 2.869 | 25.87 | True |
| dashjs_bola:yin_qoe_bitrate | 384.9 | 23.00 | True |
| dashjs_bola:vmaf_mean | 4.134 | 30.58 | True |
| robustmpc:yin_qoe_bitrate | 596.7 | 43.98 | True |
| robustmpc:rebuffer_ratio | 0.01955 | 25.27 | True |
| robustmpc:vmaf_mean | 2.288 | 25.65 | True |
| fugu:yin_qoe_bitrate | 556.9 | 9.94 | True |
| fugu:rebuffer_ratio | 0.03459 | 28.57 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.000259 | 0.86 | - |
| (fugu:vmaf_mean, descriptive) | 0.4637 | 9.02 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -31.3, 95% CI [-50.2, -12.41]
- ssim_db_abs_change vs fugu: ML advantage -0.01321, 95% CI [-0.01989, -0.006342]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.00 | 0.01 | 0.01 | 0.02 | 0.20 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

2000 windows, 1883 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4003 | 3673 | 330.6 | [301.3, 361.1] | 15.26 | 21.67 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004183 | 0.005309 | 0.001126 | [0.0004672, 0.001735] | 0.0003239 | 3.476 | 0.00060 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.89 | 90.02 | 2.869 | [2.656, 3.092] | 0.1109 | 25.87 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4003 | 3618 | 384.9 | [352.8, 418] | 16.74 | 23 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.89 | 88.76 | 4.134 | [3.873, 4.405] | 0.1352 | 30.58 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4003 | 3406 | 596.7 | [570.8, 623.2] | 13.57 | 43.98 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004183 | 0.02373 | 0.01955 | [0.01806, 0.02112] | 0.0007737 | 25.27 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.89 | 90.6 | 2.288 | [2.116, 2.469] | 0.08919 | 25.65 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4003 | 3446 | 556.9 | [459.8, 675.5] | 56.01 | 9.943 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004183 | 0.03878 | 0.03459 | [0.03226, 0.03702] | 0.001211 | 28.57 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004183 | 0.004442 | 0.000259 | [-0.0003495, 0.0008264] | 0.0002998 | 0.8639 | 0.19398 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.89 | 92.43 | 0.4637 | [0.3631, 0.5641] | 0.05142 | 9.018 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 330.6 [301.3, 361.1] | 41.93 [17.07, 69.23] | 614.6 [570.1, 661.9] | n/a | 9.001 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001126 [0.0004672, 0.001735] | 0.0001252 [5.173e-05, 0.0002232] | 0.002111 [0.0008483, 0.003314] | n/a | 4.054 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.869 [2.656, 3.092] | 0.1874 [0.081, 0.315] | 5.508 [5.173, 5.858] | n/a | 2.869 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 384.9 [352.8, 418] | 63.13 [34.35, 94.32] | 701.6 [653.6, 751.6] | n/a | 10.64 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.134 [3.873, 4.405] | 0.3927 [0.2564, 0.5461] | 7.816 [7.435, 8.192] | n/a | 4.134 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 596.7 [570.8, 623.2] | 240.3 [222.8, 258.8] | 947.6 [910.3, 985.1] | n/a | 17.52 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01955 [0.01806, 0.02112] | 0.0004785 [0.0002769, 0.0007062] | 0.03832 [0.03592, 0.0408] | n/a | 70.39 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.288 [2.116, 2.469] | 0.1216 [0.08264, 0.166] | 4.42 [4.136, 4.708] | n/a | 2.288 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 556.9 [459.8, 675.5] | 120.9 [108.4, 133.4] | 986.1 [796.8, 1227] | n/a | 16.16 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03459 [0.03226, 0.03702] | 0.0006679 [0.0003317, 0.001064] | 0.06798 [0.06454, 0.0717] | n/a | 124.5 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 992 | 41.93 [17.07, 69.23] | 0.0001252 [5.173e-05, 0.0002232] | 0.1874 [0.081, 0.315] | 63.13 [34.35, 94.32] | 0.3927 [0.2564, 0.5461] | 240.3 [222.8, 258.8] | 0.0004785 [0.0002769, 0.0007062] | 0.1216 [0.08264, 0.166] | 120.9 [108.4, 133.4] | 0.0006679 [0.0003317, 0.001064] |
| slow | 1008 | 614.6 [570.1, 661.9] | 0.002111 [0.0008483, 0.003314] | 5.508 [5.173, 5.858] | 701.6 [653.6, 751.6] | 7.816 [7.435, 8.192] | 947.6 [910.3, 985.1] | 0.03832 [0.03592, 0.0408] | 4.42 [4.136, 4.708] | 986.1 [796.8, 1227] | 0.06798 [0.06454, 0.0717] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4003 [3910, 4097] | 3673 [3568, 3778] | 3618 [3513, 3724] | 3406 [3299, 3512] | 3446 [3273, 3606] | 330.6 [301.3, 361.1] | 384.9 [352.8, 418] | 596.7 [570.8, 623.2] | 556.9 [459.8, 675.5] |
| rebuffer_ratio (lower better) | 0.004183 [0.003054, 0.005448] | 0.005309 [0.004161, 0.006594] | 0.004442 [0.00337, 0.005637] | 0.02373 [0.02183, 0.02572] | 0.03878 [0.03575, 0.04203] | 0.001126 [0.0004672, 0.001735] | 0.000259 [-0.0003495, 0.0008264] | 0.01955 [0.01806, 0.02112] | 0.03459 [0.03226, 0.03702] |
| vmaf_mean | 92.89 [92.51, 93.24] | 90.02 [89.48, 90.53] | 88.76 [88.2, 89.29] | 90.6 [90.1, 91.09] | 92.43 [92.01, 92.82] | 2.869 [2.656, 3.092] | 4.134 [3.873, 4.405] | 2.288 [2.116, 2.469] | 0.4637 [0.3631, 0.5641] |
| p1203_o46 | 4.045 [4.01, 4.077] | 3.759 [3.718, 3.799] | 3.706 [3.664, 3.748] | 3.575 [3.528, 3.619] | 3.502 [3.45, 3.553] | 0.2858 [0.2652, 0.3067] | 0.3385 [0.3151, 0.3623] | 0.4699 [0.444, 0.496] | 0.5428 [0.511, 0.5756] |
| stall_count (lower better) | 0.467 [0.3543, 0.5881] | 0.7085 [0.6039, 0.8241] | 0.576 [0.4788, 0.6853] | 1.873 [1.737, 2.016] | 3.686 [3.468, 3.91] | 0.2415 [0.1666, 0.3118] | 0.109 [0.04018, 0.1729] | 1.407 [1.299, 1.512] | 3.219 [3.034, 3.405] |
| stall_duration_s (lower better) | 0.5422 [0.3607, 0.7558] | 0.6636 [0.4722, 0.8891] | 0.561 [0.3783, 0.7717] | 2.696 [2.433, 2.974] | 6.381 [4.667, 8.495] | 0.1214 [0.0372, 0.1993] | 0.01882 [-0.05815, 0.08788] | 2.154 [1.976, 2.34] | 5.839 [4.275, 7.774] |
| startup_time_s (lower better) | 0.6335 [0.5718, 0.7023] | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.6335 [0.5718, 0.7023] | 0.6335 [0.5718, 0.7023] | -0.04416 [-0.07503, -0.01907] | -0.04416 [-0.07503, -0.01907] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4181 [4093, 4269] | 3909 [3809, 4007] | 3867 [3769, 3965] | 3917 [3823, 4011] | 4212 [4119, 4302] | 272.2 [246.6, 298.8] | 313.6 [285.5, 342] | 263.8 [244.7, 282.7] | -31.3 [-50.2, -12.41] |
| switch_count (lower better) | 4.114 [3.939, 4.293] | 5.519 [5.264, 5.772] | 6.757 [6.419, 7.094] | 12.45 [12.1, 12.81] | 13.04 [12.62, 13.47] | 1.404 [1.191, 1.616] | 2.643 [2.35, 2.93] | 8.338 [8.049, 8.624] | 8.928 [8.608, 9.262] |
| switch_magnitude_rungs (lower better) | 6.88 [6.713, 7.05] | 10.3 [9.921, 10.69] | 13.11 [12.56, 13.67] | 16.82 [16.45, 17.2] | 17.79 [17.3, 18.29] | 3.418 [3.07, 3.764] | 6.228 [5.707, 6.743] | 9.942 [9.599, 10.28] | 10.91 [10.46, 11.37] |
| switch_magnitude_kbps (lower better) | 6290 [6140, 6445] | 9008 [8664, 9365] | 1.002e+04 [9606, 1.043e+04] | 1.619e+04 [1.579e+04, 1.659e+04] | 1.798e+04 [1.743e+04, 1.854e+04] | 2718 [2411, 3029] | 3728 [3366, 4094] | 9898 [9523, 1.026e+04] | 1.169e+04 [1.118e+04, 1.221e+04] |
| yin_qoe_vmaf | 88.32 [87.49, 89.1] | 84.38 [83.45, 85.28] | 82.37 [81.42, 83.28] | 80.77 [79.63, 81.84] | 75.52 [71.01, 79.26] | 3.941 [3.628, 4.26] | 5.954 [5.566, 6.343] | 7.557 [7.079, 8.055] | 12.8 [9.688, 16.65] |
| worst_stall_s (lower better) | 0.2133 [0.1642, 0.2694] | 0.2918 [0.2513, 0.3346] | 0.2645 [0.2284, 0.3018] | 1.424 [1.294, 1.563] | 1.876 [1.592, 2.194] | 0.07849 [0.02429, 0.1246] | 0.05119 [-0.002806, 0.09707] | 1.21 [1.092, 1.334] | 1.662 [1.396, 1.963] |
| worst_segment_vmaf | 63.34 [62.87, 63.78] | 56.75 [55.92, 57.56] | 44.78 [43.71, 45.81] | 57.73 [56.98, 58.47] | 62.08 [61.49, 62.64] | 6.586 [6.011, 7.177] | 18.55 [17.59, 19.56] | 5.606 [5.08, 6.138] | 1.253 [1.002, 1.525] |
| vmaf_p5 | 84.89 [84.17, 85.57] | 78.87 [77.8, 79.9] | 69.82 [68.52, 71.07] | 79.47 [78.47, 80.44] | 85.09 [84.28, 85.87] | 6.017 [5.469, 6.592] | 15.07 [14.23, 15.92] | 5.414 [4.912, 5.945] | -0.2087 [-0.4748, 0.0668] |
| worst_segment_bitrate_kbps | 548.9 [542.8, 554.8] | 470.5 [461.1, 479.4] | 367.8 [356.8, 378.5] | 468.9 [459.5, 478.1] | 531 [523.6, 538.2] | 78.44 [72.16, 84.95] | 181.1 [171.1, 191.2] | 80 [73.42, 86.81] | 17.88 [14.96, 20.88] |
| worst_switch_step_rungs (lower better) | 3.389 [3.319, 3.459] | 3.994 [3.926, 4.06] | 4.468 [4.403, 4.533] | 3.75 [3.682, 3.818] | 3.985 [3.924, 4.045] | 0.6045 [0.558, 0.6512] | 1.079 [1.012, 1.147] | 0.3605 [0.3186, 0.402] | 0.595 [0.5531, 0.6358] |
| redownload_bytes (lower better) | 1.157e+05 [1.044e+05, 1.271e+05] | 2.787e+06 [2.604e+06, 2.974e+06] | 2.947e+06 [2.756e+06, 3.142e+06] | 3.829e+06 [3.636e+06, 4.026e+06] | 2.15e+06 [2.017e+06, 2.285e+06] | 2.671e+06 [2.491e+06, 2.857e+06] | 2.831e+06 [2.644e+06, 3.023e+06] | 3.714e+06 [3.524e+06, 3.908e+06] | 2.034e+06 [1.902e+06, 2.168e+06] |
| total_bytes (lower better) | 5.24e+07 [5.13e+07, 5.35e+07] | 5.279e+07 [5.165e+07, 5.393e+07] | 5.213e+07 [5.096e+07, 5.327e+07] | 5.407e+07 [5.296e+07, 5.515e+07] | 5.593e+07 [5.488e+07, 5.697e+07] | 3.936e+05 [1.261e+05, 6.555e+05] | -2.703e+05 [-5.514e+05, 4018] | 1.669e+06 [1.417e+06, 1.925e+06] | 3.53e+06 [3.229e+06, 3.834e+06] |
| ssim_db_mean | 18.9 [18.82, 18.99] | 18.49 [18.39, 18.59] | 18.36 [18.26, 18.47] | 18.54 [18.44, 18.63] | 18.88 [18.79, 18.97] | 0.4145 [0.3847, 0.4452] | 0.5404 [0.5045, 0.577] | 0.3664 [0.3444, 0.3894] | 0.02597 [0.008196, 0.04354] |
| ssim_db_abs_change (lower better) | 0.6871 [0.6822, 0.692] | 0.8231 [0.8149, 0.8315] | 0.8975 [0.8861, 0.909] | 0.7055 [0.6981, 0.713] | 0.6739 [0.6668, 0.6812] | 0.136 [0.1273, 0.1447] | 0.2103 [0.1975, 0.2232] | 0.01836 [0.0116, 0.02528] | -0.01321 [-0.01989, -0.006342] |
| puffer_objective | 18.01 [17.88, 18.14] | 17.42 [17.26, 17.57] | 17.26 [17.11, 17.41] | 16.77 [16.58, 16.95] | 15.67 [14.8, 16.38] | 0.5963 [0.546, 0.6465] | 0.7541 [0.6993, 0.8091] | 1.246 [1.164, 1.331] | 2.349 [1.725, 3.121] |
| ssim_db_switch_part (lower better) | 0.1593 [0.1565, 0.1624] | 0.2824 [0.2733, 0.2913] | 0.3763 [0.3619, 0.3911] | 0.3241 [0.317, 0.3313] | 0.3235 [0.3144, 0.3328] | 0.123 [0.1137, 0.1321] | 0.217 [0.2022, 0.2319] | 0.1648 [0.1575, 0.172] | 0.1642 [0.155, 0.1735] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.2319 [0.1018, 0.5132] | 0.9809 [0.7758, 1.25] | 0.8366 [0.6505, 1.038] | 7.659 [7.007, 8.18] | 11.68 [10.93, 12.26] | 0.749 (ub 0.9433) | 0.6047 (ub 0.7631) | 7.427 (ub 7.794) | 11.45 (ub 11.89) |
| stall_duration_s_p99 | 8.709 [5.706, 17.47] | 9.075 [6.426, 12.28] | 6.33 [5.104, 9.081] | 23.3 [18.43, 30.69] | 28.94 [25.01, 47.95] | 0.366 (ub 1.925) | -2.379 (ub -0.3732) | 14.59 (ub 16.36) | 20.23 (ub 26.59) |
| stall_duration_s_max | 109.8 [49.48, 109.8] | 117.7 [51.24, 117.7] | 117.7 [51.24, 117.7] | 109.8 [65.04, 109.8] | 1376 [677.6, 1376] | 7.892 (ub 23.26) | 7.892 (ub 9.436) | 0 (ub 0) | 1266 (ub 1266) |
| startup_time_s_p90 | 1.448 [1.267, 1.613] | 1.448 [1.278, 1.609] | 1.448 [1.278, 1.609] | 1.448 [1.267, 1.613] | 1.448 [1.267, 1.613] | 0.000427 (ub 0.03742) | 0.000427 (ub 0.03742) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 5.222 [3.929, 8.341] | 4.639 [3.403, 7.075] | 4.639 [3.403, 7.075] | 5.222 [3.929, 8.341] | 5.222 [3.929, 8.341] | -0.5832 (ub 0.0716) | -0.5832 (ub 0.0716) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 30.42 [13.04, 30.42] | 20.12 [9.214, 20.12] | 20.12 [9.214, 20.12] | 30.42 [13.04, 30.42] | 30.42 [13.04, 30.42] | -10.3 (ub -3.737) | -10.3 (ub -3.737) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 3 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 2 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 330.6 [301.3, 361.1], p 0.0001 | 384.9 [352.8, 418], p 0.0001 | 596.7 [570.8, 623.2], p 0.0001 | 556.9 [459.8, 675.5], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 439.3 [401.3, 478.3], p 0.0001 | 534.1 [490.7, 578.9], p 0.0001 | 992.7 [955.9, 1029], p 0.0001 | 1024 [917.2, 1151], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 335.2 [304.2, 366.9], p 0.0001 | 383.4 [350.4, 417.7], p 0.0001 | 726 [693.2, 760], p 0.0001 | 907.3 [717.4, 1141], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 270.8 [245.5, 296.9], p 0.0001 | 312.5 [285, 340.8], p 0.0001 | 492.2 [469.4, 515.3], p 0.0001 | 481.1 [384.6, 599.3], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
