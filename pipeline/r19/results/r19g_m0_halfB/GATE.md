# R19 simulator development check (r19g_m0, none_j0, 2000 windows): PASS

Candidate R19_r19g_m0_none_j0_halfB. 2000 windows, 1883 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.99. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 324.7 | 21.11 | True |
| dashjs_throughput:rebuffer_ratio | 0.001241 | 3.99 | True |
| dashjs_throughput:vmaf_mean | 2.851 | 25.65 | True |
| dashjs_bola:yin_qoe_bitrate | 379 | 22.45 | True |
| dashjs_bola:vmaf_mean | 4.116 | 30.40 | True |
| robustmpc:yin_qoe_bitrate | 590.8 | 43.10 | True |
| robustmpc:rebuffer_ratio | 0.01967 | 25.21 | True |
| robustmpc:vmaf_mean | 2.27 | 25.41 | True |
| fugu:yin_qoe_bitrate | 551 | 9.83 | True |
| fugu:rebuffer_ratio | 0.03471 | 28.54 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0003741 | 1.31 | - |
| (fugu:vmaf_mean, descriptive) | 0.4454 | 8.64 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -38.23, 95% CI [-57.05, -19.27]
- ssim_db_abs_change vs fugu: ML advantage -0.01341, 95% CI [-0.02012, -0.006545]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3997 | 3673 | 324.7 | [295.2, 355.3] | 15.38 | 21.11 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004068 | 0.005309 | 0.001241 | [0.0006065, 0.001828] | 0.0003111 | 3.99 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.87 | 90.02 | 2.851 | [2.636, 3.074] | 0.1111 | 25.65 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3997 | 3618 | 379 | [346.5, 412.6] | 16.88 | 22.45 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.87 | 88.76 | 4.116 | [3.856, 4.386] | 0.1354 | 30.4 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3997 | 3406 | 590.8 | [564.7, 617.5] | 13.71 | 43.1 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004068 | 0.02373 | 0.01967 | [0.01816, 0.02124] | 0.0007801 | 25.21 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.87 | 90.6 | 2.27 | [2.097, 2.451] | 0.08933 | 25.41 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3997 | 3446 | 551 | [453.5, 669.8] | 56.05 | 9.831 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004068 | 0.03878 | 0.03471 | [0.03236, 0.03714] | 0.001216 | 28.54 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004068 | 0.004442 | 0.0003741 | [-0.0002047, 0.0009117] | 0.0002851 | 1.312 | 0.09809 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.87 | 92.43 | 0.4454 | [0.3449, 0.5459] | 0.05155 | 8.64 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 324.7 [295.2, 355.3] | 29.13 [3.839, 56.6] | 615.5 [570.8, 662.7] | n/a | 8.84 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001241 [0.0006065, 0.001828] | 0.0001252 [5.173e-05, 0.0002232] | 0.00234 [0.00112, 0.003498] | n/a | 4.469 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.851 [2.636, 3.074] | 0.1566 [0.05047, 0.2852] | 5.502 [5.168, 5.852] | n/a | 2.851 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 379 [346.5, 412.6] | 50.33 [21.36, 81.9] | 702.5 [653.7, 752.8] | n/a | 10.48 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.116 [3.856, 4.386] | 0.3619 [0.2245, 0.5152] | 7.81 [7.429, 8.188] | n/a | 4.116 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 590.8 [564.7, 617.5] | 227.5 [209.5, 246.4] | 948.4 [911.1, 985.8] | n/a | 17.34 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01967 [0.01816, 0.02124] | 0.0004785 [0.0002769, 0.0007062] | 0.03855 [0.03612, 0.04104] | n/a | 70.8 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.27 [2.097, 2.451] | 0.09079 [0.05157, 0.135] | 4.414 [4.13, 4.702] | n/a | 2.27 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 551 [453.5, 669.8] | 108.1 [95.85, 120.5] | 986.9 [797.4, 1228] | n/a | 15.99 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03471 [0.03236, 0.03714] | 0.0006679 [0.0003317, 0.001064] | 0.06821 [0.06475, 0.07194] | n/a | 125 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 992 | 29.13 [3.839, 56.6] | 0.0001252 [5.173e-05, 0.0002232] | 0.1566 [0.05047, 0.2852] | 50.33 [21.36, 81.9] | 0.3619 [0.2245, 0.5152] | 227.5 [209.5, 246.4] | 0.0004785 [0.0002769, 0.0007062] | 0.09079 [0.05157, 0.135] | 108.1 [95.85, 120.5] | 0.0006679 [0.0003317, 0.001064] |
| slow | 1008 | 615.5 [570.8, 662.7] | 0.00234 [0.00112, 0.003498] | 5.502 [5.168, 5.852] | 702.5 [653.7, 752.8] | 7.81 [7.429, 8.188] | 948.4 [911.1, 985.8] | 0.03855 [0.03612, 0.04104] | 4.414 [4.13, 4.702] | 986.9 [797.4, 1228] | 0.06821 [0.06475, 0.07194] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3997 [3904, 4091] | 3673 [3568, 3778] | 3618 [3513, 3724] | 3406 [3299, 3512] | 3446 [3273, 3606] | 324.7 [295.2, 355.3] | 379 [346.5, 412.6] | 590.8 [564.7, 617.5] | 551 [453.5, 669.8] |
| rebuffer_ratio (lower better) | 0.004068 [0.002943, 0.00533] | 0.005309 [0.004161, 0.006594] | 0.004442 [0.00337, 0.005637] | 0.02373 [0.02183, 0.02572] | 0.03878 [0.03575, 0.04203] | 0.001241 [0.0006065, 0.001828] | 0.0003741 [-0.0002047, 0.0009117] | 0.01967 [0.01816, 0.02124] | 0.03471 [0.03236, 0.03714] |
| vmaf_mean | 92.87 [92.49, 93.23] | 90.02 [89.48, 90.53] | 88.76 [88.2, 89.29] | 90.6 [90.1, 91.09] | 92.43 [92.01, 92.82] | 2.851 [2.636, 3.074] | 4.116 [3.856, 4.386] | 2.27 [2.097, 2.451] | 0.4454 [0.3449, 0.5459] |
| p1203_o46 | 4.044 [4.01, 4.076] | 3.759 [3.718, 3.799] | 3.706 [3.664, 3.748] | 3.575 [3.528, 3.619] | 3.502 [3.45, 3.553] | 0.2855 [0.265, 0.3064] | 0.3382 [0.3145, 0.3622] | 0.4696 [0.4437, 0.496] | 0.5426 [0.5106, 0.5755] |
| stall_count (lower better) | 0.4585 [0.3468, 0.579] | 0.7085 [0.6039, 0.8241] | 0.576 [0.4788, 0.6853] | 1.873 [1.737, 2.016] | 3.686 [3.468, 3.91] | 0.25 [0.1762, 0.3203] | 0.1175 [0.04945, 0.1805] | 1.415 [1.308, 1.521] | 3.227 [3.042, 3.413] |
| stall_duration_s (lower better) | 0.5278 [0.3481, 0.7387] | 0.6636 [0.4722, 0.8891] | 0.561 [0.3783, 0.7717] | 2.696 [2.433, 2.974] | 6.381 [4.667, 8.495] | 0.1358 [0.05465, 0.2123] | 0.03324 [-0.0393, 0.09805] | 2.168 [1.987, 2.356] | 5.854 [4.293, 7.79] |
| startup_time_s (lower better) | 0.6335 [0.5718, 0.7023] | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.6335 [0.5718, 0.7023] | 0.6335 [0.5718, 0.7023] | -0.04416 [-0.07503, -0.01907] | -0.04416 [-0.07503, -0.01907] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4174 [4086, 4262] | 3909 [3809, 4007] | 3867 [3769, 3965] | 3917 [3823, 4011] | 4212 [4119, 4302] | 265.2 [239.5, 292.1] | 306.7 [278.4, 335.4] | 256.8 [237.9, 276.1] | -38.23 [-57.05, -19.27] |
| switch_count (lower better) | 4.158 [3.983, 4.336] | 5.519 [5.264, 5.772] | 6.757 [6.419, 7.094] | 12.45 [12.1, 12.81] | 13.04 [12.62, 13.47] | 1.361 [1.145, 1.574] | 2.599 [2.306, 2.889] | 8.294 [8.004, 8.583] | 8.885 [8.562, 9.219] |
| switch_magnitude_rungs (lower better) | 6.864 [6.699, 7.034] | 10.3 [9.921, 10.69] | 13.11 [12.56, 13.67] | 16.82 [16.45, 17.2] | 17.79 [17.3, 18.29] | 3.436 [3.086, 3.782] | 6.245 [5.724, 6.762] | 9.959 [9.617, 10.3] | 10.93 [10.48, 11.38] |
| switch_magnitude_kbps (lower better) | 6270 [6121, 6423] | 9008 [8664, 9365] | 1.002e+04 [9606, 1.043e+04] | 1.619e+04 [1.579e+04, 1.659e+04] | 1.798e+04 [1.743e+04, 1.854e+04] | 2739 [2430, 3052] | 3749 [3385, 4116] | 9918 [9546, 1.028e+04] | 1.171e+04 [1.12e+04, 1.223e+04] |
| yin_qoe_vmaf | 88.33 [87.5, 89.11] | 84.38 [83.45, 85.28] | 82.37 [81.42, 83.28] | 80.77 [79.63, 81.84] | 75.52 [71.01, 79.26] | 3.951 [3.641, 4.269] | 5.965 [5.579, 6.355] | 7.567 [7.085, 8.074] | 12.81 [9.693, 16.65] |
| worst_stall_s (lower better) | 0.2032 [0.158, 0.2559] | 0.2918 [0.2513, 0.3346] | 0.2645 [0.2284, 0.3018] | 1.424 [1.294, 1.563] | 1.876 [1.592, 2.194] | 0.08855 [0.03775, 0.131] | 0.06125 [0.01064, 0.103] | 1.22 [1.097, 1.35] | 1.672 [1.406, 1.972] |
| worst_segment_vmaf | 63.34 [62.87, 63.78] | 56.75 [55.92, 57.56] | 44.78 [43.71, 45.81] | 57.73 [56.98, 58.47] | 62.08 [61.49, 62.64] | 6.586 [6.011, 7.177] | 18.55 [17.59, 19.56] | 5.606 [5.08, 6.138] | 1.253 [1.002, 1.525] |
| vmaf_p5 | 84.83 [84.12, 85.51] | 78.87 [77.8, 79.9] | 69.82 [68.52, 71.07] | 79.47 [78.47, 80.44] | 85.09 [84.28, 85.87] | 5.962 [5.409, 6.54] | 15.01 [14.18, 15.86] | 5.36 [4.859, 5.892] | -0.2637 [-0.5297, 0.009364] |
| worst_segment_bitrate_kbps | 548.9 [542.8, 554.7] | 470.5 [461.1, 479.4] | 367.8 [356.8, 378.5] | 468.9 [459.5, 478.1] | 531 [523.6, 538.2] | 78.41 [72.13, 84.92] | 181.1 [171.1, 191.2] | 79.98 [73.41, 86.79] | 17.86 [14.95, 20.85] |
| worst_switch_step_rungs (lower better) | 3.333 [3.264, 3.4] | 3.994 [3.926, 4.06] | 4.468 [4.403, 4.533] | 3.75 [3.682, 3.818] | 3.985 [3.924, 4.045] | 0.6615 [0.6138, 0.7083] | 1.136 [1.07, 1.203] | 0.4175 [0.3741, 0.4608] | 0.652 [0.61, 0.6932] |
| redownload_bytes (lower better) | 1.481e+05 [1.355e+05, 1.606e+05] | 2.787e+06 [2.604e+06, 2.974e+06] | 2.947e+06 [2.756e+06, 3.142e+06] | 3.829e+06 [3.636e+06, 4.026e+06] | 2.15e+06 [2.017e+06, 2.285e+06] | 2.639e+06 [2.458e+06, 2.825e+06] | 2.798e+06 [2.609e+06, 2.992e+06] | 3.681e+06 [3.49e+06, 3.877e+06] | 2.002e+06 [1.869e+06, 2.137e+06] |
| total_bytes (lower better) | 5.235e+07 [5.125e+07, 5.345e+07] | 5.279e+07 [5.165e+07, 5.393e+07] | 5.213e+07 [5.096e+07, 5.327e+07] | 5.407e+07 [5.296e+07, 5.515e+07] | 5.593e+07 [5.488e+07, 5.697e+07] | 4.413e+05 [1.738e+05, 7.051e+05] | -2.225e+05 [-5.032e+05, 5.009e+04] | 1.717e+06 [1.465e+06, 1.972e+06] | 3.578e+06 [3.277e+06, 3.881e+06] |
| ssim_db_mean | 18.9 [18.81, 18.98] | 18.49 [18.39, 18.59] | 18.36 [18.26, 18.47] | 18.54 [18.44, 18.63] | 18.88 [18.79, 18.97] | 0.4062 [0.3762, 0.4372] | 0.5321 [0.4959, 0.569] | 0.358 [0.3359, 0.3812] | 0.01762 [-0.0003774, 0.03518] |
| ssim_db_abs_change (lower better) | 0.6873 [0.6824, 0.6922] | 0.8231 [0.8149, 0.8315] | 0.8975 [0.8861, 0.909] | 0.7055 [0.6981, 0.713] | 0.6739 [0.6668, 0.6812] | 0.1358 [0.1271, 0.1445] | 0.2101 [0.1973, 0.2231] | 0.01816 [0.01135, 0.02511] | -0.01341 [-0.02012, -0.006545] |
| puffer_objective | 18.01 [17.88, 18.14] | 17.42 [17.26, 17.57] | 17.26 [17.11, 17.41] | 16.77 [16.58, 16.95] | 15.67 [14.8, 16.38] | 0.5935 [0.5436, 0.6434] | 0.7513 [0.6964, 0.8063] | 1.243 [1.16, 1.33] | 2.346 [1.723, 3.118] |
| ssim_db_switch_part (lower better) | 0.1586 [0.1558, 0.1616] | 0.2824 [0.2733, 0.2913] | 0.3763 [0.3619, 0.3911] | 0.3241 [0.317, 0.3313] | 0.3235 [0.3144, 0.3328] | 0.1237 [0.1144, 0.1328] | 0.2177 [0.203, 0.2327] | 0.1655 [0.1581, 0.1728] | 0.1649 [0.1557, 0.1742] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.2215 [0.08964, 0.4866] | 0.9809 [0.7758, 1.25] | 0.8366 [0.6505, 1.038] | 7.659 [7.007, 8.18] | 11.68 [10.93, 12.26] | 0.7594 (ub 0.9607) | 0.6151 (ub 0.7743) | 7.438 (ub 7.806) | 11.46 (ub 11.91) |
| stall_duration_s_p99 | 8.689 [5.201, 13.87] | 9.075 [6.426, 12.28] | 6.33 [5.104, 9.081] | 23.3 [18.43, 30.69] | 28.94 [25.01, 47.95] | 0.3864 (ub 2.067) | -2.359 (ub -0.04086) | 14.61 (ub 17.07) | 20.25 (ub 27.73) |
| stall_duration_s_max | 109.8 [49.48, 109.8] | 117.7 [51.24, 117.7] | 117.7 [51.24, 117.7] | 109.8 [65.04, 109.8] | 1376 [677.6, 1376] | 7.892 (ub 23.26) | 7.892 (ub 9.436) | 0 (ub 0) | 1266 (ub 1266) |
| startup_time_s_p90 | 1.448 [1.267, 1.613] | 1.448 [1.278, 1.609] | 1.448 [1.278, 1.609] | 1.448 [1.267, 1.613] | 1.448 [1.267, 1.613] | 0.000427 (ub 0.03742) | 0.000427 (ub 0.03742) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 5.222 [3.929, 8.341] | 4.639 [3.403, 7.075] | 4.639 [3.403, 7.075] | 5.222 [3.929, 8.341] | 5.222 [3.929, 8.341] | -0.5832 (ub 0.0716) | -0.5832 (ub 0.0716) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 30.42 [13.04, 30.42] | 20.12 [9.214, 20.12] | 20.12 [9.214, 20.12] | 30.42 [13.04, 30.42] | 30.42 [13.04, 30.42] | -10.3 (ub -3.737) | -10.3 (ub -3.737) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 324.7 [295.2, 355.3], p 0.0001 | 379 [346.5, 412.6], p 0.0001 | 590.8 [564.7, 617.5], p 0.0001 | 551 [453.5, 669.8], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 434.2 [395.7, 473.6], p 0.0001 | 529 [485.3, 574.1], p 0.0001 | 987.6 [950.8, 1025], p 0.0001 | 1019 [911.9, 1146], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 330.1 [298.7, 362.2], p 0.0001 | 378.4 [345.1, 413], p 0.0001 | 720.9 [688.1, 755.1], p 0.0001 | 902.2 [712.7, 1136], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 265.6 [240, 291.9], p 0.0001 | 307.3 [279.6, 335.8], p 0.0001 | 486.9 [463.8, 510.3], p 0.0001 | 475.8 [379.2, 594.1], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
