# R19 simulator development check (r19b, none_j0, 2000 windows): PASS

Candidate R19_r19b_none_j0_halfB. 2000 windows, 1883 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.09. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 303.7 | 19.44 | True |
| dashjs_throughput:rebuffer_ratio | 0.001268 | 4.09 | True |
| dashjs_throughput:vmaf_mean | 2.687 | 24.94 | True |
| dashjs_bola:yin_qoe_bitrate | 358.1 | 20.98 | True |
| dashjs_bola:vmaf_mean | 3.952 | 29.75 | True |
| robustmpc:yin_qoe_bitrate | 569.9 | 40.55 | True |
| robustmpc:rebuffer_ratio | 0.01969 | 25.08 | True |
| robustmpc:vmaf_mean | 2.106 | 23.50 | True |
| fugu:yin_qoe_bitrate | 530.1 | 9.41 | True |
| fugu:rebuffer_ratio | 0.03474 | 28.53 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0004008 | 1.40 | - |
| (fugu:vmaf_mean, descriptive) | 0.2814 | 5.07 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -60.32, 95% CI [-79.74, -40.96]
- vmaf_p5 vs fugu: ML advantage -1.008, 95% CI [-1.363, -0.6571]
- ssim_db_abs_change vs fugu: ML advantage -0.01645, 95% CI [-0.02322, -0.009589]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3976 | 3673 | 303.7 | [273.5, 335.1] | 15.62 | 19.44 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004041 | 0.005309 | 0.001268 | [0.0006378, 0.001847] | 0.0003099 | 4.092 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.71 | 90.02 | 2.687 | [2.481, 2.902] | 0.1077 | 24.94 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3976 | 3618 | 358.1 | [325.3, 392.1] | 17.07 | 20.98 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.71 | 88.76 | 3.952 | [3.695, 4.215] | 0.1328 | 29.75 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3976 | 3406 | 569.9 | [542.8, 597.5] | 14.06 | 40.55 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004041 | 0.02373 | 0.01969 | [0.01818, 0.02128] | 0.0007853 | 25.08 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.71 | 90.6 | 2.106 | [1.933, 2.288] | 0.08959 | 23.5 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3976 | 3446 | 530.1 | [431.9, 649.9] | 56.36 | 9.406 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004041 | 0.03878 | 0.03474 | [0.03239, 0.03716] | 0.001218 | 28.53 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004041 | 0.004442 | 0.0004008 | [-0.0001766, 0.0009466] | 0.0002856 | 1.403 | 0.08269 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.71 | 92.43 | 0.2814 | [0.1712, 0.3892] | 0.05552 | 5.069 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 303.7 [273.5, 335.1] | -8.072 [-33.09, 19.34] | 610.6 [566.1, 657.8] | n/a | 8.27 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001268 [0.0006378, 0.001847] | 0.0001252 [5.173e-05, 0.0002232] | 0.002393 [0.001189, 0.003552] | n/a | 4.565 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.687 [2.481, 2.902] | 0.04542 [-0.04657, 0.1526] | 5.286 [4.964, 5.62] | n/a | 2.687 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 358.1 [325.3, 392.1] | 13.13 [-15.6, 44.55] | 697.6 [649.1, 748] | n/a | 9.897 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.952 [3.695, 4.215] | 0.2507 [0.1259, 0.3871] | 7.594 [7.216, 7.966] | n/a | 3.952 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 569.9 [542.8, 597.5] | 190.3 [171.6, 209.8] | 943.6 [906.2, 980.7] | n/a | 16.73 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01969 [0.01818, 0.02128] | 0.0004785 [0.0002769, 0.0007062] | 0.0386 [0.03615, 0.04112] | n/a | 70.9 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.106 [1.933, 2.288] | -0.0204 [-0.07571, 0.03483] | 4.198 [3.913, 4.489] | n/a | 2.106 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 530.1 [431.9, 649.9] | 70.89 [57.4, 84.22] | 982.1 [792.6, 1223] | n/a | 15.38 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03474 [0.03239, 0.03716] | 0.0006679 [0.0003317, 0.001064] | 0.06826 [0.06477, 0.07198] | n/a | 125 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 992 | -8.072 [-33.09, 19.34] | 0.0001252 [5.173e-05, 0.0002232] | 0.04542 [-0.04657, 0.1526] | 13.13 [-15.6, 44.55] | 0.2507 [0.1259, 0.3871] | 190.3 [171.6, 209.8] | 0.0004785 [0.0002769, 0.0007062] | -0.0204 [-0.07571, 0.03483] | 70.89 [57.4, 84.22] | 0.0006679 [0.0003317, 0.001064] |
| slow | 1008 | 610.6 [566.1, 657.8] | 0.002393 [0.001189, 0.003552] | 5.286 [4.964, 5.62] | 697.6 [649.1, 748] | 7.594 [7.216, 7.966] | 943.6 [906.2, 980.7] | 0.0386 [0.03615, 0.04112] | 4.198 [3.913, 4.489] | 982.1 [792.6, 1223] | 0.06826 [0.06477, 0.07198] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3976 [3884, 4069] | 3673 [3568, 3778] | 3618 [3513, 3724] | 3406 [3299, 3512] | 3446 [3273, 3606] | 303.7 [273.5, 335.1] | 358.1 [325.3, 392.1] | 569.9 [542.8, 597.5] | 530.1 [431.9, 649.9] |
| rebuffer_ratio (lower better) | 0.004041 [0.002894, 0.005348] | 0.005309 [0.004161, 0.006594] | 0.004442 [0.00337, 0.005637] | 0.02373 [0.02183, 0.02572] | 0.03878 [0.03575, 0.04203] | 0.001268 [0.0006378, 0.001847] | 0.0004008 [-0.0001766, 0.0009466] | 0.01969 [0.01818, 0.02128] | 0.03474 [0.03239, 0.03716] |
| vmaf_mean | 92.71 [92.31, 93.07] | 90.02 [89.48, 90.53] | 88.76 [88.2, 89.29] | 90.6 [90.1, 91.09] | 92.43 [92.01, 92.82] | 2.687 [2.481, 2.902] | 3.952 [3.695, 4.215] | 2.106 [1.933, 2.288] | 0.2814 [0.1712, 0.3892] |
| p1203_o46 | 4.039 [4.006, 4.071] | 3.759 [3.718, 3.799] | 3.706 [3.664, 3.748] | 3.575 [3.528, 3.619] | 3.502 [3.45, 3.553] | 0.28 [0.2596, 0.301] | 0.3327 [0.3091, 0.3568] | 0.4641 [0.4384, 0.4905] | 0.537 [0.5049, 0.5701] |
| stall_count (lower better) | 0.4275 [0.3196, 0.5443] | 0.7085 [0.6039, 0.8241] | 0.576 [0.4788, 0.6853] | 1.873 [1.737, 2.016] | 3.686 [3.468, 3.91] | 0.281 [0.2123, 0.3462] | 0.1485 [0.08599, 0.206] | 1.446 [1.342, 1.55] | 3.258 [3.073, 3.444] |
| stall_duration_s (lower better) | 0.5365 [0.3442, 0.7601] | 0.6636 [0.4722, 0.8891] | 0.561 [0.3783, 0.7717] | 2.696 [2.433, 2.974] | 6.381 [4.667, 8.495] | 0.1271 [0.04945, 0.198] | 0.02459 [-0.04594, 0.08931] | 2.159 [1.977, 2.351] | 5.845 [4.29, 7.772] |
| startup_time_s (lower better) | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.6335 [0.5718, 0.7023] | 0.6335 [0.5718, 0.7023] | 0 [0, 0] | 0 [0, 0] | 0.04416 [0.01907, 0.07503] | 0.04416 [0.01907, 0.07503] |
| delivered_bitrate_kbps | 4152 [4064, 4239] | 3909 [3809, 4007] | 3867 [3769, 3965] | 3917 [3823, 4011] | 4212 [4119, 4302] | 243.2 [216.9, 270.6] | 284.6 [255.8, 313.9] | 234.7 [214.8, 254.5] | -60.32 [-79.74, -40.96] |
| switch_count (lower better) | 4.249 [4.078, 4.422] | 5.519 [5.264, 5.772] | 6.757 [6.419, 7.094] | 12.45 [12.1, 12.81] | 13.04 [12.62, 13.47] | 1.27 [1.053, 1.483] | 2.508 [2.214, 2.795] | 8.203 [7.908, 8.494] | 8.794 [8.464, 9.134] |
| switch_magnitude_rungs (lower better) | 6.831 [6.665, 7.001] | 10.3 [9.921, 10.69] | 13.11 [12.56, 13.67] | 16.82 [16.45, 17.2] | 17.79 [17.3, 18.29] | 3.468 [3.123, 3.81] | 6.277 [5.76, 6.793] | 9.992 [9.65, 10.32] | 10.96 [10.51, 11.42] |
| switch_magnitude_kbps (lower better) | 6271 [6119, 6424] | 9008 [8664, 9365] | 1.002e+04 [9606, 1.043e+04] | 1.619e+04 [1.579e+04, 1.659e+04] | 1.798e+04 [1.743e+04, 1.854e+04] | 2738 [2432, 3052] | 3748 [3386, 4114] | 9917 [9544, 1.028e+04] | 1.171e+04 [1.12e+04, 1.223e+04] |
| yin_qoe_vmaf | 88.24 [87.42, 89.01] | 84.38 [83.45, 85.28] | 82.37 [81.42, 83.28] | 80.77 [79.63, 81.84] | 75.52 [71.01, 79.26] | 3.856 [3.55, 4.166] | 5.87 [5.483, 6.257] | 7.472 [6.985, 7.985] | 12.72 [9.583, 16.57] |
| worst_stall_s (lower better) | 0.2066 [0.1581, 0.2619] | 0.2918 [0.2513, 0.3346] | 0.2645 [0.2284, 0.3018] | 1.424 [1.294, 1.563] | 1.876 [1.592, 2.194] | 0.08514 [0.03322, 0.1292] | 0.05785 [0.006044, 0.1013] | 1.217 [1.093, 1.348] | 1.669 [1.403, 1.969] |
| worst_segment_vmaf | 62.85 [62.32, 63.35] | 56.75 [55.92, 57.56] | 44.78 [43.71, 45.81] | 57.73 [56.98, 58.47] | 62.08 [61.49, 62.64] | 6.099 [5.533, 6.674] | 18.07 [17.09, 19.06] | 5.118 [4.57, 5.686] | 0.7659 [0.4622, 1.079] |
| vmaf_p5 | 84.09 [83.32, 84.83] | 78.87 [77.8, 79.9] | 69.82 [68.52, 71.07] | 79.47 [78.47, 80.44] | 85.09 [84.28, 85.87] | 5.218 [4.695, 5.757] | 14.27 [13.43, 15.11] | 4.615 [4.062, 5.173] | -1.008 [-1.363, -0.6571] |
| worst_segment_bitrate_kbps | 545.6 [539.2, 551.8] | 470.5 [461.1, 479.4] | 367.8 [356.8, 378.5] | 468.9 [459.5, 478.1] | 531 [523.6, 538.2] | 75.12 [68.83, 81.55] | 177.8 [167.7, 187.9] | 76.69 [69.93, 83.72] | 14.57 [11.3, 17.82] |
| worst_switch_step_rungs (lower better) | 3.202 [3.137, 3.266] | 3.994 [3.926, 4.06] | 4.468 [4.403, 4.533] | 3.75 [3.682, 3.818] | 3.985 [3.924, 4.045] | 0.792 [0.7473, 0.837] | 1.266 [1.204, 1.331] | 0.548 [0.5035, 0.5929] | 0.7825 [0.7395, 0.8249] |
| redownload_bytes (lower better) | 3.458e+05 [3.289e+05, 3.631e+05] | 2.787e+06 [2.604e+06, 2.974e+06] | 2.947e+06 [2.756e+06, 3.142e+06] | 3.829e+06 [3.636e+06, 4.026e+06] | 2.15e+06 [2.017e+06, 2.285e+06] | 2.441e+06 [2.254e+06, 2.634e+06] | 2.601e+06 [2.405e+06, 2.801e+06] | 3.483e+06 [3.286e+06, 3.686e+06] | 1.804e+06 [1.665e+06, 1.946e+06] |
| total_bytes (lower better) | 5.229e+07 [5.118e+07, 5.338e+07] | 5.279e+07 [5.165e+07, 5.393e+07] | 5.213e+07 [5.096e+07, 5.327e+07] | 5.407e+07 [5.296e+07, 5.515e+07] | 5.593e+07 [5.488e+07, 5.697e+07] | 5.079e+05 [2.405e+05, 7.749e+05] | -1.559e+05 [-4.378e+05, 1.177e+05] | 1.784e+06 [1.525e+06, 2.044e+06] | 3.644e+06 [3.342e+06, 3.953e+06] |
| ssim_db_mean | 18.86 [18.78, 18.95] | 18.49 [18.39, 18.59] | 18.36 [18.26, 18.47] | 18.54 [18.44, 18.63] | 18.88 [18.79, 18.97] | 0.3739 [0.3434, 0.4052] | 0.4998 [0.4632, 0.5368] | 0.3258 [0.3025, 0.3496] | -0.01464 [-0.03343, 0.00406] |
| ssim_db_abs_change (lower better) | 0.6904 [0.6854, 0.6953] | 0.8231 [0.8149, 0.8315] | 0.8975 [0.8861, 0.909] | 0.7055 [0.6981, 0.713] | 0.6739 [0.6668, 0.6812] | 0.1327 [0.124, 0.1414] | 0.2071 [0.1942, 0.2202] | 0.01512 [0.008313, 0.02214] | -0.01645 [-0.02322, -0.009589] |
| puffer_objective | 17.97 [17.83, 18.1] | 17.42 [17.26, 17.57] | 17.26 [17.11, 17.41] | 16.77 [16.58, 16.95] | 15.67 [14.8, 16.38] | 0.5548 [0.5057, 0.6037] | 0.7126 [0.6581, 0.768] | 1.204 [1.121, 1.293] | 2.307 [1.686, 3.073] |
| ssim_db_switch_part (lower better) | 0.1582 [0.1554, 0.1613] | 0.2824 [0.2733, 0.2913] | 0.3763 [0.3619, 0.3911] | 0.3241 [0.317, 0.3313] | 0.3235 [0.3144, 0.3328] | 0.1241 [0.1149, 0.1331] | 0.2181 [0.2034, 0.233] | 0.1659 [0.1586, 0.1731] | 0.1653 [0.156, 0.1747] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1687 [0.03544, 0.3116] | 0.9809 [0.7758, 1.25] | 0.8366 [0.6505, 1.038] | 7.659 [7.007, 8.18] | 11.68 [10.93, 12.26] | 0.8121 (ub 1.023) | 0.6678 (ub 0.8356) | 7.49 (ub 7.893) | 11.52 (ub 11.97) |
| stall_duration_s_p99 | 8.689 [5.524, 14.76] | 9.075 [6.426, 12.28] | 6.33 [5.104, 9.081] | 23.3 [18.43, 30.69] | 28.94 [25.01, 47.95] | 0.3864 (ub 2.516) | -2.359 (ub 0.0673) | 14.61 (ub 17.04) | 20.25 (ub 27.6) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 303.7 [273.5, 335.1], p 0.0001 | 358.1 [325.3, 392.1], p 0.0001 | 569.9 [542.8, 597.5], p 0.0001 | 530.1 [431.9, 649.9], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 413.2 [374.5, 453.1], p 0.0001 | 508 [464, 553.5], p 0.0001 | 966.6 [929.1, 1004], p 0.0001 | 998.4 [890.4, 1126], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 311.4 [279.9, 344.1], p 0.0001 | 359.6 [325.6, 394.2], p 0.0001 | 702.1 [668.4, 737], p 0.0001 | 883.5 [693, 1119], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 249.2 [223.2, 276.3], p 0.0001 | 290.9 [262.9, 319.8], p 0.0001 | 470.6 [447, 494.7], p 0.0001 | 459.5 [362.2, 578.8], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
