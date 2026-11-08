# R19 simulator development check (r19a, none_j0, 2000 windows): PASS

Candidate R19_r19a_none_j0_halfB. 2000 windows, 1883 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.21. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 304.3 | 19.51 | True |
| dashjs_throughput:rebuffer_ratio | 0.001298 | 4.21 | True |
| dashjs_throughput:vmaf_mean | 2.686 | 24.95 | True |
| dashjs_bola:yin_qoe_bitrate | 358.7 | 21.04 | True |
| dashjs_bola:vmaf_mean | 3.95 | 29.76 | True |
| robustmpc:yin_qoe_bitrate | 570.5 | 40.69 | True |
| robustmpc:rebuffer_ratio | 0.01972 | 25.10 | True |
| robustmpc:vmaf_mean | 2.105 | 23.50 | True |
| fugu:yin_qoe_bitrate | 530.7 | 9.42 | True |
| fugu:rebuffer_ratio | 0.03477 | 28.53 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0004312 | 1.52 | - |
| (fugu:vmaf_mean, descriptive) | 0.2803 | 5.05 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -60.15, 95% CI [-79.56, -40.9]
- vmaf_p5 vs fugu: ML advantage -1.008, 95% CI [-1.363, -0.6571]
- ssim_db_abs_change vs fugu: ML advantage -0.01627, 95% CI [-0.02304, -0.009379]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3977 | 3673 | 304.3 | [274, 335.6] | 15.6 | 19.51 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.00401 | 0.005309 | 0.001298 | [0.0006712, 0.00187] | 0.0003086 | 4.207 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.71 | 90.02 | 2.686 | [2.48, 2.901] | 0.1076 | 24.95 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3977 | 3618 | 358.7 | [325.8, 392.5] | 17.05 | 21.04 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.71 | 88.76 | 3.95 | [3.693, 4.213] | 0.1327 | 29.76 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3977 | 3406 | 570.5 | [543.5, 598] | 14.02 | 40.69 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.00401 | 0.02373 | 0.01972 | [0.01821, 0.0213] | 0.0007857 | 25.1 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.71 | 90.6 | 2.105 | [1.932, 2.287] | 0.08955 | 23.5 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3977 | 3446 | 530.7 | [432.5, 650.4] | 56.34 | 9.419 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.00401 | 0.03878 | 0.03477 | [0.03242, 0.03719] | 0.001218 | 28.53 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.00401 | 0.004442 | 0.0004312 | [-0.0001437, 0.0009763] | 0.0002838 | 1.519 | 0.06809 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.71 | 92.43 | 0.2803 | [0.1706, 0.3879] | 0.05549 | 5.052 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 304.3 [274, 335.6] | -7.876 [-32.9, 19.6] | 611.5 [567.1, 658.9] | n/a | 8.286 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001298 [0.0006712, 0.00187] | 0.0001252 [5.173e-05, 0.0002232] | 0.002453 [0.001245, 0.003598] | n/a | 4.674 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.686 [2.48, 2.901] | 0.04554 [-0.04636, 0.1528] | 5.284 [4.963, 5.618] | n/a | 2.686 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 358.7 [325.8, 392.5] | 13.33 [-15.4, 44.77] | 698.5 [650.2, 748.9] | n/a | 9.913 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.95 [3.693, 4.213] | 0.2509 [0.126, 0.3871] | 7.591 [7.215, 7.964] | n/a | 3.95 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 570.5 [543.5, 598] | 190.5 [171.9, 209.9] | 944.5 [907.2, 981.4] | n/a | 16.75 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01972 [0.01821, 0.0213] | 0.0004785 [0.0002769, 0.0007062] | 0.03866 [0.03621, 0.04119] | n/a | 71.01 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.105 [1.932, 2.287] | -0.02027 [-0.07546, 0.03487] | 4.196 [3.91, 4.487] | n/a | 2.105 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 530.7 [432.5, 650.4] | 71.09 [57.7, 84.36] | 983 [793.3, 1223] | n/a | 15.4 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03477 [0.03242, 0.03719] | 0.0006679 [0.0003317, 0.001064] | 0.06832 [0.06482, 0.07205] | n/a | 125.2 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 992 | -7.876 [-32.9, 19.6] | 0.0001252 [5.173e-05, 0.0002232] | 0.04554 [-0.04636, 0.1528] | 13.33 [-15.4, 44.77] | 0.2509 [0.126, 0.3871] | 190.5 [171.9, 209.9] | 0.0004785 [0.0002769, 0.0007062] | -0.02027 [-0.07546, 0.03487] | 71.09 [57.7, 84.36] | 0.0006679 [0.0003317, 0.001064] |
| slow | 1008 | 611.5 [567.1, 658.9] | 0.002453 [0.001245, 0.003598] | 5.284 [4.963, 5.618] | 698.5 [650.2, 748.9] | 7.591 [7.215, 7.964] | 944.5 [907.2, 981.4] | 0.03866 [0.03621, 0.04119] | 4.196 [3.91, 4.487] | 983 [793.3, 1223] | 0.06832 [0.06482, 0.07205] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3977 [3885, 4069] | 3673 [3568, 3778] | 3618 [3513, 3724] | 3406 [3299, 3512] | 3446 [3273, 3606] | 304.3 [274, 335.6] | 358.7 [325.8, 392.5] | 570.5 [543.5, 598] | 530.7 [432.5, 650.4] |
| rebuffer_ratio (lower better) | 0.00401 [0.002856, 0.005316] | 0.005309 [0.004161, 0.006594] | 0.004442 [0.00337, 0.005637] | 0.02373 [0.02183, 0.02572] | 0.03878 [0.03575, 0.04203] | 0.001298 [0.0006712, 0.00187] | 0.0004312 [-0.0001437, 0.0009763] | 0.01972 [0.01821, 0.0213] | 0.03477 [0.03242, 0.03719] |
| vmaf_mean | 92.71 [92.31, 93.07] | 90.02 [89.48, 90.53] | 88.76 [88.2, 89.29] | 90.6 [90.1, 91.09] | 92.43 [92.01, 92.82] | 2.686 [2.48, 2.901] | 3.95 [3.693, 4.213] | 2.105 [1.932, 2.287] | 0.2803 [0.1706, 0.3879] |
| p1203_o46 | 4.039 [4.005, 4.071] | 3.759 [3.718, 3.799] | 3.706 [3.664, 3.748] | 3.575 [3.528, 3.619] | 3.502 [3.45, 3.553] | 0.28 [0.2597, 0.3009] | 0.3327 [0.3092, 0.3569] | 0.4641 [0.4384, 0.4906] | 0.537 [0.5049, 0.5702] |
| stall_count (lower better) | 0.4255 [0.3176, 0.5426] | 0.7085 [0.6039, 0.8241] | 0.576 [0.4788, 0.6853] | 1.873 [1.737, 2.016] | 3.686 [3.468, 3.91] | 0.283 [0.2151, 0.3477] | 0.1505 [0.08862, 0.208] | 1.448 [1.345, 1.553] | 3.26 [3.075, 3.446] |
| stall_duration_s (lower better) | 0.5332 [0.3417, 0.7572] | 0.6636 [0.4722, 0.8891] | 0.561 [0.3783, 0.7717] | 2.696 [2.433, 2.974] | 6.381 [4.667, 8.495] | 0.1304 [0.05327, 0.2004] | 0.02783 [-0.04278, 0.09225] | 2.163 [1.981, 2.355] | 5.848 [4.291, 7.774] |
| startup_time_s (lower better) | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.6335 [0.5718, 0.7023] | 0.6335 [0.5718, 0.7023] | 0 [0, 0] | 0 [0, 0] | 0.04416 [0.01907, 0.07503] | 0.04416 [0.01907, 0.07503] |
| delivered_bitrate_kbps | 4152 [4064, 4239] | 3909 [3809, 4007] | 3867 [3769, 3965] | 3917 [3823, 4011] | 4212 [4119, 4302] | 243.3 [217, 270.6] | 284.7 [256.1, 314.1] | 234.9 [215.2, 254.6] | -60.15 [-79.56, -40.9] |
| switch_count (lower better) | 4.245 [4.076, 4.417] | 5.519 [5.264, 5.772] | 6.757 [6.419, 7.094] | 12.45 [12.1, 12.81] | 13.04 [12.62, 13.47] | 1.274 [1.059, 1.486] | 2.513 [2.217, 2.799] | 8.207 [7.914, 8.5] | 8.799 [8.469, 9.137] |
| switch_magnitude_rungs (lower better) | 6.822 [6.657, 6.992] | 10.3 [9.921, 10.69] | 13.11 [12.56, 13.67] | 16.82 [16.45, 17.2] | 17.79 [17.3, 18.29] | 3.477 [3.132, 3.817] | 6.286 [5.77, 6.803] | 10 [9.658, 10.33] | 10.97 [10.52, 11.43] |
| switch_magnitude_kbps (lower better) | 6262 [6111, 6417] | 9008 [8664, 9365] | 1.002e+04 [9606, 1.043e+04] | 1.619e+04 [1.579e+04, 1.659e+04] | 1.798e+04 [1.743e+04, 1.854e+04] | 2746 [2440, 3057] | 3756 [3394, 4123] | 9926 [9556, 1.029e+04] | 1.172e+04 [1.121e+04, 1.224e+04] |
| yin_qoe_vmaf | 88.25 [87.42, 89.01] | 84.38 [83.45, 85.28] | 82.37 [81.42, 83.28] | 80.77 [79.63, 81.84] | 75.52 [71.01, 79.26] | 3.862 [3.555, 4.171] | 5.875 [5.489, 6.263] | 7.477 [6.989, 7.992] | 12.72 [9.585, 16.58] |
| worst_stall_s (lower better) | 0.2053 [0.1568, 0.2604] | 0.2918 [0.2513, 0.3346] | 0.2645 [0.2284, 0.3018] | 1.424 [1.294, 1.563] | 1.876 [1.592, 2.194] | 0.08642 [0.03438, 0.1308] | 0.05913 [0.007722, 0.1029] | 1.218 [1.094, 1.349] | 1.67 [1.404, 1.97] |
| worst_segment_vmaf | 62.85 [62.32, 63.35] | 56.75 [55.92, 57.56] | 44.78 [43.71, 45.81] | 57.73 [56.98, 58.47] | 62.08 [61.49, 62.64] | 6.099 [5.533, 6.674] | 18.07 [17.09, 19.06] | 5.118 [4.57, 5.686] | 0.7659 [0.4622, 1.079] |
| vmaf_p5 | 84.09 [83.32, 84.83] | 78.87 [77.8, 79.9] | 69.82 [68.52, 71.07] | 79.47 [78.47, 80.44] | 85.09 [84.28, 85.87] | 5.218 [4.695, 5.757] | 14.27 [13.43, 15.11] | 4.615 [4.062, 5.173] | -1.008 [-1.363, -0.6571] |
| worst_segment_bitrate_kbps | 545.6 [539.2, 551.8] | 470.5 [461.1, 479.4] | 367.8 [356.8, 378.5] | 468.9 [459.5, 478.1] | 531 [523.6, 538.2] | 75.13 [68.84, 81.56] | 177.8 [167.7, 187.9] | 76.7 [69.94, 83.73] | 14.57 [11.31, 17.83] |
| worst_switch_step_rungs (lower better) | 3.199 [3.134, 3.262] | 3.994 [3.926, 4.06] | 4.468 [4.403, 4.533] | 3.75 [3.682, 3.818] | 3.985 [3.924, 4.045] | 0.7955 [0.7509, 0.8403] | 1.27 [1.208, 1.334] | 0.5515 [0.5074, 0.5961] | 0.786 [0.7433, 0.8281] |
| redownload_bytes (lower better) | 3.453e+05 [3.287e+05, 3.624e+05] | 2.787e+06 [2.604e+06, 2.974e+06] | 2.947e+06 [2.756e+06, 3.142e+06] | 3.829e+06 [3.636e+06, 4.026e+06] | 2.15e+06 [2.017e+06, 2.285e+06] | 2.442e+06 [2.255e+06, 2.635e+06] | 2.601e+06 [2.406e+06, 2.801e+06] | 3.484e+06 [3.286e+06, 3.687e+06] | 1.805e+06 [1.665e+06, 1.946e+06] |
| total_bytes (lower better) | 5.229e+07 [5.118e+07, 5.339e+07] | 5.279e+07 [5.165e+07, 5.393e+07] | 5.213e+07 [5.096e+07, 5.327e+07] | 5.407e+07 [5.296e+07, 5.515e+07] | 5.593e+07 [5.488e+07, 5.697e+07] | 5.069e+05 [2.386e+05, 7.736e+05] | -1.57e+05 [-4.374e+05, 1.163e+05] | 1.782e+06 [1.525e+06, 2.041e+06] | 3.643e+06 [3.342e+06, 3.951e+06] |
| ssim_db_mean | 18.86 [18.78, 18.95] | 18.49 [18.39, 18.59] | 18.36 [18.26, 18.47] | 18.54 [18.44, 18.63] | 18.88 [18.79, 18.97] | 0.3739 [0.3434, 0.4051] | 0.4998 [0.4633, 0.5369] | 0.3258 [0.3024, 0.3496] | -0.01466 [-0.03337, 0.004028] |
| ssim_db_abs_change (lower better) | 0.6902 [0.6852, 0.6951] | 0.8231 [0.8149, 0.8315] | 0.8975 [0.8861, 0.909] | 0.7055 [0.6981, 0.713] | 0.6739 [0.6668, 0.6812] | 0.1329 [0.1242, 0.1416] | 0.2073 [0.1944, 0.2203] | 0.0153 [0.008475, 0.02232] | -0.01627 [-0.02304, -0.009379] |
| puffer_objective | 17.97 [17.83, 18.1] | 17.42 [17.26, 17.57] | 17.26 [17.11, 17.41] | 16.77 [16.58, 16.95] | 15.67 [14.8, 16.38] | 0.5563 [0.5073, 0.6051] | 0.714 [0.6594, 0.7693] | 1.206 [1.122, 1.295] | 2.309 [1.688, 3.074] |
| ssim_db_switch_part (lower better) | 0.1581 [0.1552, 0.1611] | 0.2824 [0.2733, 0.2913] | 0.3763 [0.3619, 0.3911] | 0.3241 [0.317, 0.3313] | 0.3235 [0.3144, 0.3328] | 0.1243 [0.1151, 0.1333] | 0.2182 [0.2036, 0.2332] | 0.166 [0.1588, 0.1733] | 0.1654 [0.1562, 0.1749] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1687 [0.03544, 0.3059] | 0.9809 [0.7758, 1.25] | 0.8366 [0.6505, 1.038] | 7.659 [7.007, 8.18] | 11.68 [10.93, 12.26] | 0.8121 (ub 1.022) | 0.6678 (ub 0.8343) | 7.49 (ub 7.899) | 11.52 (ub 11.97) |
| stall_duration_s_p99 | 8.672 [5.524, 14.76] | 9.075 [6.426, 12.28] | 6.33 [5.104, 9.081] | 23.3 [18.43, 30.69] | 28.94 [25.01, 47.95] | 0.4032 (ub 2.526) | -2.342 (ub 0.1673) | 14.63 (ub 17.17) | 20.27 (ub 27.66) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 304.3 [274, 335.6], p 0.0001 | 358.7 [325.8, 392.5], p 0.0001 | 570.5 [543.5, 598], p 0.0001 | 530.7 [432.5, 650.4], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 414.2 [375.6, 453.8], p 0.0001 | 508.9 [464.9, 554.6], p 0.0001 | 967.5 [930, 1005], p 0.0001 | 999.3 [891.5, 1126], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 312.1 [280.5, 344.7], p 0.0001 | 360.4 [326.4, 394.8], p 0.0001 | 702.9 [669.2, 737.6], p 0.0001 | 884.2 [693.8, 1120], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 249.8 [223.8, 276.8], p 0.0001 | 291.5 [263.5, 320.4], p 0.0001 | 471.1 [447.6, 495.2], p 0.0001 | 460 [362.6, 579.1], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
