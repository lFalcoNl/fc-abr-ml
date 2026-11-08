# R19 simulator development check (r19l, none_j0, 2000 windows): PASS

Candidate R19_r19l_none_j0_halfB. 2000 windows, 1883 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.61. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 327.5 | 21.52 | True |
| dashjs_throughput:rebuffer_ratio | 0.00116 | 3.61 | True |
| dashjs_throughput:vmaf_mean | 2.747 | 25.62 | True |
| dashjs_bola:yin_qoe_bitrate | 381.9 | 22.94 | True |
| dashjs_bola:vmaf_mean | 4.011 | 30.35 | True |
| robustmpc:yin_qoe_bitrate | 593.7 | 43.59 | True |
| robustmpc:rebuffer_ratio | 0.01959 | 25.17 | True |
| robustmpc:vmaf_mean | 2.166 | 24.29 | True |
| fugu:yin_qoe_bitrate | 553.9 | 9.85 | True |
| fugu:rebuffer_ratio | 0.03463 | 28.47 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0002928 | 0.99 | - |
| (fugu:vmaf_mean, descriptive) | 0.3413 | 6.19 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -36.48, 95% CI [-55.89, -17.27]
- vmaf_p5 vs fugu: ML advantage -0.868, 95% CI [-1.222, -0.5148]
- ssim_db_abs_change vs fugu: ML advantage -0.01386, 95% CI [-0.02052, -0.007083]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4000 | 3673 | 327.5 | [298.2, 357.9] | 15.22 | 21.52 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004149 | 0.005309 | 0.00116 | [0.0005186, 0.001757] | 0.000321 | 3.614 | 0.00090 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.77 | 90.02 | 2.747 | [2.542, 2.961] | 0.1072 | 25.62 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4000 | 3618 | 381.9 | [349.8, 415.1] | 16.65 | 22.94 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.77 | 88.76 | 4.011 | [3.756, 4.273] | 0.1322 | 30.35 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4000 | 3406 | 593.7 | [567.5, 620.1] | 13.62 | 43.59 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004149 | 0.02373 | 0.01959 | [0.01808, 0.02117] | 0.0007782 | 25.17 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.77 | 90.6 | 2.166 | [1.994, 2.348] | 0.08916 | 24.29 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4000 | 3446 | 553.9 | [456.5, 672.5] | 56.23 | 9.849 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004149 | 0.03878 | 0.03463 | [0.03229, 0.03706] | 0.001216 | 28.47 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004149 | 0.004442 | 0.0002928 | [-0.0003011, 0.0008568] | 0.0002961 | 0.9888 | 0.16438 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.77 | 92.43 | 0.3413 | [0.2316, 0.4477] | 0.05519 | 6.185 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 327.5 [298.2, 357.9] | 37.75 [13.14, 64.5] | 612.6 [568.7, 659.7] | n/a | 8.917 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.00116 [0.0005186, 0.001757] | 0.0001252 [5.173e-05, 0.0002232] | 0.002178 [0.0009174, 0.003371] | n/a | 4.176 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.747 [2.542, 2.961] | 0.1439 [0.053, 0.2501] | 5.308 [4.984, 5.643] | n/a | 2.747 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 381.9 [349.8, 415.1] | 58.96 [30.71, 89.54] | 699.7 [651.8, 749.9] | n/a | 10.55 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.011 [3.756, 4.273] | 0.3493 [0.2253, 0.4839] | 7.616 [7.238, 7.99] | n/a | 4.011 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 593.7 [567.5, 620.1] | 236.1 [218.1, 254.9] | 945.6 [908.6, 982.5] | n/a | 17.43 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01959 [0.01808, 0.02117] | 0.0004785 [0.0002769, 0.0007062] | 0.03839 [0.03598, 0.04087] | n/a | 70.51 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.166 [1.994, 2.348] | 0.0781 [0.02289, 0.1331] | 4.22 [3.932, 4.51] | n/a | 2.166 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 553.9 [456.5, 672.5] | 116.7 [103, 130.1] | 984.1 [793.8, 1226] | n/a | 16.07 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03463 [0.03229, 0.03706] | 0.0006679 [0.0003317, 0.001064] | 0.06805 [0.06457, 0.07179] | n/a | 124.7 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 992 | 37.75 [13.14, 64.5] | 0.0001252 [5.173e-05, 0.0002232] | 0.1439 [0.053, 0.2501] | 58.96 [30.71, 89.54] | 0.3493 [0.2253, 0.4839] | 236.1 [218.1, 254.9] | 0.0004785 [0.0002769, 0.0007062] | 0.0781 [0.02289, 0.1331] | 116.7 [103, 130.1] | 0.0006679 [0.0003317, 0.001064] |
| slow | 1008 | 612.6 [568.7, 659.7] | 0.002178 [0.0009174, 0.003371] | 5.308 [4.984, 5.643] | 699.7 [651.8, 749.9] | 7.616 [7.238, 7.99] | 945.6 [908.6, 982.5] | 0.03839 [0.03598, 0.04087] | 4.22 [3.932, 4.51] | 984.1 [793.8, 1226] | 0.06805 [0.06457, 0.07179] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4000 [3907, 4093] | 3673 [3568, 3778] | 3618 [3513, 3724] | 3406 [3299, 3512] | 3446 [3273, 3606] | 327.5 [298.2, 357.9] | 381.9 [349.8, 415.1] | 593.7 [567.5, 620.1] | 553.9 [456.5, 672.5] |
| rebuffer_ratio (lower better) | 0.004149 [0.002991, 0.005464] | 0.005309 [0.004161, 0.006594] | 0.004442 [0.00337, 0.005637] | 0.02373 [0.02183, 0.02572] | 0.03878 [0.03575, 0.04203] | 0.00116 [0.0005186, 0.001757] | 0.0002928 [-0.0003011, 0.0008568] | 0.01959 [0.01808, 0.02117] | 0.03463 [0.03229, 0.03706] |
| vmaf_mean | 92.77 [92.37, 93.13] | 90.02 [89.48, 90.53] | 88.76 [88.2, 89.29] | 90.6 [90.1, 91.09] | 92.43 [92.01, 92.82] | 2.747 [2.542, 2.961] | 4.011 [3.756, 4.273] | 2.166 [1.994, 2.348] | 0.3413 [0.2316, 0.4477] |
| p1203_o46 | 4.042 [4.009, 4.075] | 3.759 [3.718, 3.799] | 3.706 [3.664, 3.748] | 3.575 [3.528, 3.619] | 3.502 [3.45, 3.553] | 0.2837 [0.2633, 0.3044] | 0.3364 [0.3131, 0.3601] | 0.4678 [0.442, 0.494] | 0.5407 [0.5087, 0.5736] |
| stall_count (lower better) | 0.4335 [0.325, 0.5519] | 0.7085 [0.6039, 0.8241] | 0.576 [0.4788, 0.6853] | 1.873 [1.737, 2.016] | 3.686 [3.468, 3.91] | 0.275 [0.2081, 0.3389] | 0.1425 [0.0809, 0.1993] | 1.44 [1.334, 1.544] | 3.252 [3.068, 3.437] |
| stall_duration_s (lower better) | 0.55 [0.3565, 0.7769] | 0.6636 [0.4722, 0.8891] | 0.561 [0.3783, 0.7717] | 2.696 [2.433, 2.974] | 6.381 [4.667, 8.495] | 0.1136 [0.03371, 0.187] | 0.01109 [-0.0623, 0.07833] | 2.146 [1.966, 2.334] | 5.831 [4.277, 7.765] |
| startup_time_s (lower better) | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.6335 [0.5718, 0.7023] | 0.6335 [0.5718, 0.7023] | 0 [0, 0] | 0 [0, 0] | 0.04416 [0.01907, 0.07503] | 0.04416 [0.01907, 0.07503] |
| delivered_bitrate_kbps | 4176 [4087, 4264] | 3909 [3809, 4007] | 3867 [3769, 3965] | 3917 [3823, 4011] | 4212 [4119, 4302] | 267 [241.3, 293.6] | 308.4 [280.5, 337] | 258.6 [239.2, 277.6] | -36.48 [-55.89, -17.27] |
| switch_count (lower better) | 4.082 [3.907, 4.261] | 5.519 [5.264, 5.772] | 6.757 [6.419, 7.094] | 12.45 [12.1, 12.81] | 13.04 [12.62, 13.47] | 1.436 [1.224, 1.645] | 2.675 [2.383, 2.958] | 8.37 [8.082, 8.656] | 8.96 [8.637, 9.294] |
| switch_magnitude_rungs (lower better) | 6.851 [6.685, 7.023] | 10.3 [9.921, 10.69] | 13.11 [12.56, 13.67] | 16.82 [16.45, 17.2] | 17.79 [17.3, 18.29] | 3.447 [3.103, 3.792] | 6.257 [5.74, 6.772] | 9.971 [9.629, 10.3] | 10.94 [10.49, 11.4] |
| switch_magnitude_kbps (lower better) | 6284 [6133, 6440] | 9008 [8664, 9365] | 1.002e+04 [9606, 1.043e+04] | 1.619e+04 [1.579e+04, 1.659e+04] | 1.798e+04 [1.743e+04, 1.854e+04] | 2724 [2418, 3032] | 3734 [3372, 4099] | 9904 [9530, 1.027e+04] | 1.169e+04 [1.118e+04, 1.221e+04] |
| yin_qoe_vmaf | 88.28 [87.46, 89.05] | 84.38 [83.45, 85.28] | 82.37 [81.42, 83.28] | 80.77 [79.63, 81.84] | 75.52 [71.01, 79.26] | 3.901 [3.594, 4.212] | 5.914 [5.534, 6.298] | 7.516 [7.033, 8.017] | 12.76 [9.623, 16.62] |
| worst_stall_s (lower better) | 0.2193 [0.1671, 0.2781] | 0.2918 [0.2513, 0.3346] | 0.2645 [0.2284, 0.3018] | 1.424 [1.294, 1.563] | 1.876 [1.592, 2.194] | 0.07244 [0.01665, 0.1205] | 0.04515 [-0.01036, 0.09337] | 1.204 [1.086, 1.327] | 1.656 [1.39, 1.96] |
| worst_segment_vmaf | 62.84 [62.32, 63.35] | 56.75 [55.92, 57.56] | 44.78 [43.71, 45.81] | 57.73 [56.98, 58.47] | 62.08 [61.49, 62.64] | 6.094 [5.529, 6.669] | 18.06 [17.08, 19.06] | 5.114 [4.567, 5.682] | 0.7614 [0.4583, 1.074] |
| vmaf_p5 | 84.23 [83.45, 84.98] | 78.87 [77.8, 79.9] | 69.82 [68.52, 71.07] | 79.47 [78.47, 80.44] | 85.09 [84.28, 85.87] | 5.358 [4.834, 5.896] | 14.41 [13.58, 15.24] | 4.755 [4.207, 5.312] | -0.868 [-1.222, -0.5148] |
| worst_segment_bitrate_kbps | 545.6 [539.2, 551.7] | 470.5 [461.1, 479.4] | 367.8 [356.8, 378.5] | 468.9 [459.5, 478.1] | 531 [523.6, 538.2] | 75.11 [68.77, 81.54] | 177.8 [167.7, 187.9] | 76.68 [69.92, 83.72] | 14.55 [11.29, 17.8] |
| worst_switch_step_rungs (lower better) | 3.387 [3.316, 3.458] | 3.994 [3.926, 4.06] | 4.468 [4.403, 4.533] | 3.75 [3.682, 3.818] | 3.985 [3.924, 4.045] | 0.607 [0.5612, 0.6525] | 1.081 [1.015, 1.149] | 0.363 [0.3205, 0.4059] | 0.5975 [0.5528, 0.6405] |
| redownload_bytes (lower better) | 1.171e+05 [1.056e+05, 1.29e+05] | 2.787e+06 [2.604e+06, 2.974e+06] | 2.947e+06 [2.756e+06, 3.142e+06] | 3.829e+06 [3.636e+06, 4.026e+06] | 2.15e+06 [2.017e+06, 2.285e+06] | 2.67e+06 [2.49e+06, 2.855e+06] | 2.829e+06 [2.641e+06, 3.022e+06] | 3.712e+06 [3.523e+06, 3.907e+06] | 2.033e+06 [1.901e+06, 2.167e+06] |
| total_bytes (lower better) | 5.234e+07 [5.123e+07, 5.344e+07] | 5.279e+07 [5.165e+07, 5.393e+07] | 5.213e+07 [5.096e+07, 5.327e+07] | 5.407e+07 [5.296e+07, 5.515e+07] | 5.593e+07 [5.488e+07, 5.697e+07] | 4.554e+05 [1.888e+05, 7.191e+05] | -2.084e+05 [-4.887e+05, 6.586e+04] | 1.731e+06 [1.472e+06, 1.994e+06] | 3.592e+06 [3.287e+06, 3.901e+06] |
| ssim_db_mean | 18.89 [18.81, 18.98] | 18.49 [18.39, 18.59] | 18.36 [18.26, 18.47] | 18.54 [18.44, 18.63] | 18.88 [18.79, 18.97] | 0.4031 [0.3736, 0.4333] | 0.529 [0.4935, 0.5651] | 0.355 [0.3324, 0.3781] | 0.01455 [-0.004034, 0.03311] |
| ssim_db_abs_change (lower better) | 0.6878 [0.6829, 0.6926] | 0.8231 [0.8149, 0.8315] | 0.8975 [0.8861, 0.909] | 0.7055 [0.6981, 0.713] | 0.6739 [0.6668, 0.6812] | 0.1353 [0.1267, 0.144] | 0.2097 [0.1968, 0.2227] | 0.01771 [0.01101, 0.02459] | -0.01386 [-0.02052, -0.007083] |
| puffer_objective | 18 [17.86, 18.13] | 17.42 [17.26, 17.57] | 17.26 [17.11, 17.41] | 16.77 [16.58, 16.95] | 15.67 [14.8, 16.38] | 0.5812 [0.5321, 0.6299] | 0.7389 [0.6854, 0.7937] | 1.231 [1.149, 1.317] | 2.334 [1.713, 3.1] |
| ssim_db_switch_part (lower better) | 0.1591 [0.1562, 0.1622] | 0.2824 [0.2733, 0.2913] | 0.3763 [0.3619, 0.3911] | 0.3241 [0.317, 0.3313] | 0.3235 [0.3144, 0.3328] | 0.1232 [0.114, 0.1322] | 0.2172 [0.2025, 0.232] | 0.165 [0.1577, 0.1722] | 0.1644 [0.1551, 0.1738] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1789 [0.05022, 0.3746] | 0.9809 [0.7758, 1.25] | 0.8366 [0.6505, 1.038] | 7.659 [7.007, 8.18] | 11.68 [10.93, 12.26] | 0.802 (ub 1.007) | 0.6577 (ub 0.8158) | 7.48 (ub 7.866) | 11.51 (ub 11.96) |
| stall_duration_s_p99 | 8.689 [5.533, 17.47] | 9.075 [6.426, 12.28] | 6.33 [5.104, 9.081] | 23.3 [18.43, 30.69] | 28.94 [25.01, 47.95] | 0.3864 (ub 2.117) | -2.359 (ub -0.005323) | 14.61 (ub 16.51) | 20.25 (ub 26.6) |
| stall_duration_s_max | 117.7 [51.24, 117.7] | 117.7 [51.24, 117.7] | 117.7 [51.24, 117.7] | 109.8 [65.04, 109.8] | 1376 [677.6, 1376] | 0 (ub 8.618) | 0 (ub 0) | -7.892 (ub 0.3406) | 1258 (ub 1258) |
| startup_time_s_p90 | 1.448 [1.278, 1.609] | 1.448 [1.278, 1.609] | 1.448 [1.278, 1.609] | 1.448 [1.267, 1.613] | 1.448 [1.267, 1.613] | 0 (ub 0) | 0 (ub 0) | -0.000427 (ub 0.004155) | -0.000427 (ub 0.004155) |
| startup_time_s_p99 | 4.639 [3.403, 7.075] | 4.639 [3.403, 7.075] | 4.639 [3.403, 7.075] | 5.222 [3.929, 8.341] | 5.222 [3.929, 8.341] | 0 (ub 0) | 0 (ub 0) | 0.5832 (ub 2.507) | 0.5832 (ub 2.507) |
| startup_time_s_max | 20.12 [9.214, 20.12] | 20.12 [9.214, 20.12] | 20.12 [9.214, 20.12] | 30.42 [13.04, 30.42] | 30.42 [13.04, 30.42] | 0 (ub 0) | 0 (ub 0) | 10.3 (ub 15.49) | 10.3 (ub 15.49) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 0 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 327.5 [298.2, 357.9], p 0.0001 | 381.9 [349.8, 415.1], p 0.0001 | 593.7 [567.5, 620.1], p 0.0001 | 553.9 [456.5, 672.5], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 436.5 [398.6, 475.2], p 0.0001 | 531.2 [488, 576], p 0.0001 | 989.8 [953.1, 1027], p 0.0001 | 1022 [913.8, 1148], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 334.3 [303.4, 366.1], p 0.0001 | 382.5 [349.6, 416.5], p 0.0001 | 725.1 [692, 759.1], p 0.0001 | 906.4 [715.8, 1142], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 268.8 [243.5, 294.8], p 0.0001 | 310.5 [283, 338.8], p 0.0001 | 490.1 [467, 513.4], p 0.0001 | 479 [382.6, 598], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
