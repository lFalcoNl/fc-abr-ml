# R19 simulator development check (r19f, none_j0, 2000 windows): PASS

Candidate R19_r19f_none_j0_halfB. 2000 windows, 1883 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.99. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 312 | 20.06 | True |
| dashjs_throughput:rebuffer_ratio | 0.001241 | 3.99 | True |
| dashjs_throughput:vmaf_mean | 2.826 | 25.35 | True |
| dashjs_bola:yin_qoe_bitrate | 366.3 | 21.49 | True |
| dashjs_bola:vmaf_mean | 4.09 | 30.12 | True |
| robustmpc:yin_qoe_bitrate | 578.1 | 41.61 | True |
| robustmpc:rebuffer_ratio | 0.01967 | 25.21 | True |
| robustmpc:vmaf_mean | 2.245 | 25.04 | True |
| fugu:yin_qoe_bitrate | 538.3 | 9.59 | True |
| fugu:rebuffer_ratio | 0.03471 | 28.54 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0003741 | 1.31 | - |
| (fugu:vmaf_mean, descriptive) | 0.4203 | 8.13 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -50.31, 95% CI [-69.19, -31.45]
- vmaf_p5 vs fugu: ML advantage -0.3211, 95% CI [-0.5874, -0.04772]
- ssim_db_abs_change vs fugu: ML advantage -0.01452, 95% CI [-0.02128, -0.007599]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3985 | 3673 | 312 | [282.2, 343] | 15.55 | 20.06 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004068 | 0.005309 | 0.001241 | [0.0006065, 0.001828] | 0.0003111 | 3.99 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.85 | 90.02 | 2.826 | [2.611, 3.049] | 0.1115 | 25.35 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3985 | 3618 | 366.3 | [333.7, 400.2] | 17.05 | 21.49 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.85 | 88.76 | 4.09 | [3.829, 4.362] | 0.1358 | 30.12 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3985 | 3406 | 578.1 | [551.5, 605.3] | 13.89 | 41.61 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004068 | 0.02373 | 0.01967 | [0.01816, 0.02124] | 0.0007801 | 25.21 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.85 | 90.6 | 2.245 | [2.072, 2.427] | 0.08964 | 25.04 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3985 | 3446 | 538.3 | [440.3, 657.7] | 56.11 | 9.594 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004068 | 0.03878 | 0.03471 | [0.03236, 0.03714] | 0.001216 | 28.54 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004068 | 0.004442 | 0.0003741 | [-0.0002047, 0.0009117] | 0.0002851 | 1.312 | 0.09809 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.85 | 92.43 | 0.4203 | [0.3192, 0.5205] | 0.05168 | 8.132 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 312 [282.2, 343] | 4.762 [-20.47, 32.5] | 614.3 [569.5, 661.7] | n/a | 8.494 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001241 [0.0006065, 0.001828] | 0.0001252 [5.173e-05, 0.0002232] | 0.00234 [0.00112, 0.003498] | n/a | 4.469 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.826 [2.611, 3.049] | 0.1074 [0.0003931, 0.2354] | 5.501 [5.166, 5.851] | n/a | 2.826 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 366.3 [333.7, 400.2] | 25.97 [-3.141, 57.72] | 701.3 [652.5, 751.6] | n/a | 10.12 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.09 [3.829, 4.362] | 0.3128 [0.1751, 0.4663] | 7.808 [7.428, 8.186] | n/a | 4.09 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 578.1 [551.5, 605.3] | 203.1 [185.2, 222.3] | 947.2 [909.9, 984.3] | n/a | 16.97 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01967 [0.01816, 0.02124] | 0.0004785 [0.0002769, 0.0007062] | 0.03855 [0.03612, 0.04104] | n/a | 70.8 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.245 [2.072, 2.427] | 0.04161 [0.00162, 0.08609] | 4.413 [4.129, 4.7] | n/a | 2.245 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 538.3 [440.3, 657.7] | 83.72 [71.44, 96.26] | 985.7 [796.3, 1227] | n/a | 15.62 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03471 [0.03236, 0.03714] | 0.0006679 [0.0003317, 0.001064] | 0.06821 [0.06475, 0.07194] | n/a | 125 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 992 | 4.762 [-20.47, 32.5] | 0.0001252 [5.173e-05, 0.0002232] | 0.1074 [0.0003931, 0.2354] | 25.97 [-3.141, 57.72] | 0.3128 [0.1751, 0.4663] | 203.1 [185.2, 222.3] | 0.0004785 [0.0002769, 0.0007062] | 0.04161 [0.00162, 0.08609] | 83.72 [71.44, 96.26] | 0.0006679 [0.0003317, 0.001064] |
| slow | 1008 | 614.3 [569.5, 661.7] | 0.00234 [0.00112, 0.003498] | 5.501 [5.166, 5.851] | 701.3 [652.5, 751.6] | 7.808 [7.428, 8.186] | 947.2 [909.9, 984.3] | 0.03855 [0.03612, 0.04104] | 4.413 [4.129, 4.7] | 985.7 [796.3, 1227] | 0.06821 [0.06475, 0.07194] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3985 [3892, 4078] | 3673 [3568, 3778] | 3618 [3513, 3724] | 3406 [3299, 3512] | 3446 [3273, 3606] | 312 [282.2, 343] | 366.3 [333.7, 400.2] | 578.1 [551.5, 605.3] | 538.3 [440.3, 657.7] |
| rebuffer_ratio (lower better) | 0.004068 [0.002943, 0.00533] | 0.005309 [0.004161, 0.006594] | 0.004442 [0.00337, 0.005637] | 0.02373 [0.02183, 0.02572] | 0.03878 [0.03575, 0.04203] | 0.001241 [0.0006065, 0.001828] | 0.0003741 [-0.0002047, 0.0009117] | 0.01967 [0.01816, 0.02124] | 0.03471 [0.03236, 0.03714] |
| vmaf_mean | 92.85 [92.47, 93.2] | 90.02 [89.48, 90.53] | 88.76 [88.2, 89.29] | 90.6 [90.1, 91.09] | 92.43 [92.01, 92.82] | 2.826 [2.611, 3.049] | 4.09 [3.829, 4.362] | 2.245 [2.072, 2.427] | 0.4203 [0.3192, 0.5205] |
| p1203_o46 | 4.042 [4.008, 4.074] | 3.759 [3.718, 3.799] | 3.706 [3.664, 3.748] | 3.575 [3.528, 3.619] | 3.502 [3.45, 3.553] | 0.2833 [0.2626, 0.3042] | 0.336 [0.3123, 0.3601] | 0.4674 [0.4415, 0.4938] | 0.5403 [0.5084, 0.5733] |
| stall_count (lower better) | 0.4585 [0.3468, 0.579] | 0.7085 [0.6039, 0.8241] | 0.576 [0.4788, 0.6853] | 1.873 [1.737, 2.016] | 3.686 [3.468, 3.91] | 0.25 [0.1762, 0.3203] | 0.1175 [0.04945, 0.1805] | 1.415 [1.308, 1.521] | 3.227 [3.042, 3.413] |
| stall_duration_s (lower better) | 0.5278 [0.3481, 0.7387] | 0.6636 [0.4722, 0.8891] | 0.561 [0.3783, 0.7717] | 2.696 [2.433, 2.974] | 6.381 [4.667, 8.495] | 0.1358 [0.05465, 0.2123] | 0.03324 [-0.0393, 0.09805] | 2.168 [1.987, 2.356] | 5.854 [4.293, 7.79] |
| startup_time_s (lower better) | 0.6335 [0.5718, 0.7023] | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.6335 [0.5718, 0.7023] | 0.6335 [0.5718, 0.7023] | -0.04416 [-0.07503, -0.01907] | -0.04416 [-0.07503, -0.01907] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4162 [4074, 4249] | 3909 [3809, 4007] | 3867 [3769, 3965] | 3917 [3823, 4011] | 4212 [4119, 4302] | 253.2 [227.2, 280.5] | 294.6 [266.1, 323.6] | 244.7 [225.3, 264.1] | -50.31 [-69.19, -31.45] |
| switch_count (lower better) | 4.259 [4.087, 4.435] | 5.519 [5.264, 5.772] | 6.757 [6.419, 7.094] | 12.45 [12.1, 12.81] | 13.04 [12.62, 13.47] | 1.26 [1.042, 1.475] | 2.498 [2.202, 2.79] | 8.193 [7.899, 8.484] | 8.784 [8.455, 9.123] |
| switch_magnitude_rungs (lower better) | 6.865 [6.699, 7.035] | 10.3 [9.921, 10.69] | 13.11 [12.56, 13.67] | 16.82 [16.45, 17.2] | 17.79 [17.3, 18.29] | 3.433 [3.085, 3.779] | 6.243 [5.721, 6.76] | 9.957 [9.613, 10.29] | 10.92 [10.48, 11.38] |
| switch_magnitude_kbps (lower better) | 6275 [6125, 6428] | 9008 [8664, 9365] | 1.002e+04 [9606, 1.043e+04] | 1.619e+04 [1.579e+04, 1.659e+04] | 1.798e+04 [1.743e+04, 1.854e+04] | 2733 [2425, 3046] | 3743 [3380, 4110] | 9913 [9541, 1.028e+04] | 1.17e+04 [1.119e+04, 1.222e+04] |
| yin_qoe_vmaf | 88.31 [87.48, 89.08] | 84.38 [83.45, 85.28] | 82.37 [81.42, 83.28] | 80.77 [79.63, 81.84] | 75.52 [71.01, 79.26] | 3.922 [3.61, 4.24] | 5.935 [5.549, 6.327] | 7.537 [7.054, 8.045] | 12.78 [9.661, 16.62] |
| worst_stall_s (lower better) | 0.2032 [0.158, 0.2559] | 0.2918 [0.2513, 0.3346] | 0.2645 [0.2284, 0.3018] | 1.424 [1.294, 1.563] | 1.876 [1.592, 2.194] | 0.08855 [0.03775, 0.131] | 0.06125 [0.01064, 0.103] | 1.22 [1.097, 1.35] | 1.672 [1.406, 1.972] |
| worst_segment_vmaf | 63.34 [62.87, 63.78] | 56.75 [55.92, 57.56] | 44.78 [43.71, 45.81] | 57.73 [56.98, 58.47] | 62.08 [61.49, 62.64] | 6.586 [6.011, 7.177] | 18.55 [17.59, 19.56] | 5.606 [5.08, 6.138] | 1.253 [1.002, 1.525] |
| vmaf_p5 | 84.77 [84.06, 85.46] | 78.87 [77.8, 79.9] | 69.82 [68.52, 71.07] | 79.47 [78.47, 80.44] | 85.09 [84.28, 85.87] | 5.905 [5.35, 6.482] | 14.95 [14.12, 15.81] | 5.302 [4.798, 5.834] | -0.3211 [-0.5874, -0.04772] |
| worst_segment_bitrate_kbps | 549 [542.8, 554.8] | 470.5 [461.1, 479.4] | 367.8 [356.8, 378.5] | 468.9 [459.5, 478.1] | 531 [523.6, 538.2] | 78.5 [72.24, 85.03] | 181.2 [171.2, 191.3] | 80.07 [73.49, 86.9] | 17.94 [15.05, 20.94] |
| worst_switch_step_rungs (lower better) | 3.233 [3.168, 3.298] | 3.994 [3.926, 4.06] | 4.468 [4.403, 4.533] | 3.75 [3.682, 3.818] | 3.985 [3.924, 4.045] | 0.7605 [0.7146, 0.806] | 1.235 [1.171, 1.3] | 0.5165 [0.4731, 0.5603] | 0.751 [0.7107, 0.7914] |
| redownload_bytes (lower better) | 3.145e+05 [3.006e+05, 3.289e+05] | 2.787e+06 [2.604e+06, 2.974e+06] | 2.947e+06 [2.756e+06, 3.142e+06] | 3.829e+06 [3.636e+06, 4.026e+06] | 2.15e+06 [2.017e+06, 2.285e+06] | 2.473e+06 [2.287e+06, 2.665e+06] | 2.632e+06 [2.437e+06, 2.832e+06] | 3.515e+06 [3.318e+06, 3.716e+06] | 1.835e+06 [1.696e+06, 1.977e+06] |
| total_bytes (lower better) | 5.237e+07 [5.127e+07, 5.348e+07] | 5.279e+07 [5.165e+07, 5.393e+07] | 5.213e+07 [5.096e+07, 5.327e+07] | 5.407e+07 [5.296e+07, 5.515e+07] | 5.593e+07 [5.488e+07, 5.697e+07] | 4.186e+05 [1.518e+05, 6.829e+05] | -2.453e+05 [-5.245e+05, 2.695e+04] | 1.694e+06 [1.442e+06, 1.948e+06] | 3.555e+06 [3.255e+06, 3.859e+06] |
| ssim_db_mean | 18.88 [18.8, 18.96] | 18.49 [18.39, 18.59] | 18.36 [18.26, 18.47] | 18.54 [18.44, 18.63] | 18.88 [18.79, 18.97] | 0.3913 [0.3606, 0.4228] | 0.5172 [0.4808, 0.5544] | 0.3431 [0.3206, 0.3667] | 0.002714 [-0.0151, 0.02056] |
| ssim_db_abs_change (lower better) | 0.6884 [0.6835, 0.6933] | 0.8231 [0.8149, 0.8315] | 0.8975 [0.8861, 0.909] | 0.7055 [0.6981, 0.713] | 0.6739 [0.6668, 0.6812] | 0.1346 [0.1259, 0.1434] | 0.209 [0.1961, 0.222] | 0.01704 [0.01023, 0.02406] | -0.01452 [-0.02128, -0.007599] |
| puffer_objective | 18 [17.86, 18.12] | 17.42 [17.26, 17.57] | 17.26 [17.11, 17.41] | 16.77 [16.58, 16.95] | 15.67 [14.8, 16.38] | 0.5775 [0.5273, 0.6275] | 0.7353 [0.6799, 0.7905] | 1.227 [1.144, 1.314] | 2.33 [1.707, 3.101] |
| ssim_db_switch_part (lower better) | 0.1586 [0.1558, 0.1616] | 0.2824 [0.2733, 0.2913] | 0.3763 [0.3619, 0.3911] | 0.3241 [0.317, 0.3313] | 0.3235 [0.3144, 0.3328] | 0.1237 [0.1144, 0.1328] | 0.2177 [0.2029, 0.2326] | 0.1655 [0.1581, 0.1728] | 0.1649 [0.1557, 0.1742] |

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
(uncorrected one-sided 0.05 cells, descriptive: 3 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 312 [282.2, 343], p 0.0001 | 366.3 [333.7, 400.2], p 0.0001 | 578.1 [551.5, 605.3], p 0.0001 | 538.3 [440.3, 657.7], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 421.3 [382.6, 461], p 0.0001 | 516 [471.9, 561.4], p 0.0001 | 974.6 [937.3, 1012], p 0.0001 | 1006 [898.7, 1133], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 317.5 [286, 349.8], p 0.0001 | 365.7 [332, 400.5], p 0.0001 | 708.2 [674.9, 742.7], p 0.0001 | 889.5 [699.5, 1123], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 255.7 [230, 282.3], p 0.0001 | 297.4 [269.6, 326.3], p 0.0001 | 477 [453.7, 500.7], p 0.0001 | 465.9 [368.8, 584.4], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
