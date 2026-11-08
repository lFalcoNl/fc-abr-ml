# R19 simulator development check (r19h, none_j0, 2000 windows): PASS

Candidate R19_r19h_none_j0_halfB. 2000 windows, 1883 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.14. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 321.6 | 20.96 | True |
| dashjs_throughput:rebuffer_ratio | 0.001275 | 4.14 | True |
| dashjs_throughput:vmaf_mean | 2.728 | 25.40 | True |
| dashjs_bola:yin_qoe_bitrate | 376 | 22.39 | True |
| dashjs_bola:vmaf_mean | 3.993 | 30.16 | True |
| robustmpc:yin_qoe_bitrate | 587.8 | 42.72 | True |
| robustmpc:rebuffer_ratio | 0.0197 | 25.11 | True |
| robustmpc:vmaf_mean | 2.147 | 24.05 | True |
| fugu:yin_qoe_bitrate | 548 | 9.74 | True |
| fugu:rebuffer_ratio | 0.03474 | 28.44 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0004079 | 1.45 | - |
| (fugu:vmaf_mean, descriptive) | 0.3231 | 5.84 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -43.41, 95% CI [-62.89, -24.22]
- vmaf_p5 vs fugu: ML advantage -0.923, 95% CI [-1.277, -0.5704]
- ssim_db_abs_change vs fugu: ML advantage -0.01406, 95% CI [-0.02072, -0.007271]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3994 | 3673 | 321.6 | [291.8, 352.4] | 15.34 | 20.96 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004034 | 0.005309 | 0.001275 | [0.0006502, 0.00185] | 0.000308 | 4.14 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.75 | 90.02 | 2.728 | [2.524, 2.943] | 0.1074 | 25.4 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3994 | 3618 | 376 | [343.6, 409.3] | 16.79 | 22.39 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.75 | 88.76 | 3.993 | [3.738, 4.256] | 0.1324 | 30.16 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3994 | 3406 | 587.8 | [561.3, 614.7] | 13.76 | 42.72 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004034 | 0.02373 | 0.0197 | [0.01819, 0.02128] | 0.0007845 | 25.11 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.75 | 90.6 | 2.147 | [1.977, 2.329] | 0.08929 | 24.05 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3994 | 3446 | 548 | [450.5, 667.2] | 56.27 | 9.738 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004034 | 0.03878 | 0.03474 | [0.03239, 0.03718] | 0.001222 | 28.44 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004034 | 0.004442 | 0.0004079 | [-0.000162, 0.000946] | 0.0002812 | 1.451 | 0.07719 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.75 | 92.43 | 0.3231 | [0.2129, 0.4297] | 0.0553 | 5.842 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 321.6 [291.8, 352.4] | 24.95 [-0.1334, 52.01] | 613.5 [569.2, 660.8] | n/a | 8.756 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001275 [0.0006502, 0.00185] | 0.0001252 [5.173e-05, 0.0002232] | 0.002407 [0.001201, 0.003562] | n/a | 4.59 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.728 [2.524, 2.943] | 0.1131 [0.0222, 0.2194] | 5.302 [4.978, 5.638] | n/a | 2.728 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 376 [343.6, 409.3] | 46.16 [17.63, 76.9] | 700.5 [652.4, 750.9] | n/a | 10.39 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.993 [3.738, 4.256] | 0.3184 [0.1944, 0.4546] | 7.61 [7.233, 7.984] | n/a | 3.993 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 587.8 [561.3, 614.7] | 223.3 [205, 242.3] | 946.4 [909.2, 983.5] | n/a | 17.25 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0197 [0.01819, 0.02128] | 0.0004785 [0.0002769, 0.0007062] | 0.03862 [0.03618, 0.04114] | n/a | 70.92 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.147 [1.977, 2.329] | 0.0473 [-0.008398, 0.1022] | 4.214 [3.926, 4.504] | n/a | 2.147 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 548 [450.5, 667.2] | 103.9 [90.4, 117.3] | 984.9 [794.8, 1225] | n/a | 15.9 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03474 [0.03239, 0.03718] | 0.0006679 [0.0003317, 0.001064] | 0.06828 [0.06477, 0.07202] | n/a | 125.1 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 992 | 24.95 [-0.1334, 52.01] | 0.0001252 [5.173e-05, 0.0002232] | 0.1131 [0.0222, 0.2194] | 46.16 [17.63, 76.9] | 0.3184 [0.1944, 0.4546] | 223.3 [205, 242.3] | 0.0004785 [0.0002769, 0.0007062] | 0.0473 [-0.008398, 0.1022] | 103.9 [90.4, 117.3] | 0.0006679 [0.0003317, 0.001064] |
| slow | 1008 | 613.5 [569.2, 660.8] | 0.002407 [0.001201, 0.003562] | 5.302 [4.978, 5.638] | 700.5 [652.4, 750.9] | 7.61 [7.233, 7.984] | 946.4 [909.2, 983.5] | 0.03862 [0.03618, 0.04114] | 4.214 [3.926, 4.504] | 984.9 [794.8, 1225] | 0.06828 [0.06477, 0.07202] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3994 [3901, 4087] | 3673 [3568, 3778] | 3618 [3513, 3724] | 3406 [3299, 3512] | 3446 [3273, 3606] | 321.6 [291.8, 352.4] | 376 [343.6, 409.3] | 587.8 [561.3, 614.7] | 548 [450.5, 667.2] |
| rebuffer_ratio (lower better) | 0.004034 [0.002889, 0.005336] | 0.005309 [0.004161, 0.006594] | 0.004442 [0.00337, 0.005637] | 0.02373 [0.02183, 0.02572] | 0.03878 [0.03575, 0.04203] | 0.001275 [0.0006502, 0.00185] | 0.0004079 [-0.000162, 0.000946] | 0.0197 [0.01819, 0.02128] | 0.03474 [0.03239, 0.03718] |
| vmaf_mean | 92.75 [92.36, 93.12] | 90.02 [89.48, 90.53] | 88.76 [88.2, 89.29] | 90.6 [90.1, 91.09] | 92.43 [92.01, 92.82] | 2.728 [2.524, 2.943] | 3.993 [3.738, 4.256] | 2.147 [1.977, 2.329] | 0.3231 [0.2129, 0.4297] |
| p1203_o46 | 4.042 [4.009, 4.074] | 3.759 [3.718, 3.799] | 3.706 [3.664, 3.748] | 3.575 [3.528, 3.619] | 3.502 [3.45, 3.553] | 0.2834 [0.2631, 0.3043] | 0.3361 [0.3126, 0.36] | 0.4675 [0.4418, 0.4939] | 0.5405 [0.5083, 0.5735] |
| stall_count (lower better) | 0.425 [0.3179, 0.5436] | 0.7085 [0.6039, 0.8241] | 0.576 [0.4788, 0.6853] | 1.873 [1.737, 2.016] | 3.686 [3.468, 3.91] | 0.2835 [0.2169, 0.3469] | 0.151 [0.09054, 0.2068] | 1.448 [1.343, 1.553] | 3.26 [3.076, 3.447] |
| stall_duration_s (lower better) | 0.5355 [0.3431, 0.7596] | 0.6636 [0.4722, 0.8891] | 0.561 [0.3783, 0.7717] | 2.696 [2.433, 2.974] | 6.381 [4.667, 8.495] | 0.128 [0.05115, 0.1978] | 0.02551 [-0.04458, 0.08906] | 2.16 [1.979, 2.352] | 5.846 [4.29, 7.772] |
| startup_time_s (lower better) | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.6335 [0.5718, 0.7023] | 0.6335 [0.5718, 0.7023] | 0 [0, 0] | 0 [0, 0] | 0.04416 [0.01907, 0.07503] | 0.04416 [0.01907, 0.07503] |
| delivered_bitrate_kbps | 4169 [4080, 4257] | 3909 [3809, 4007] | 3867 [3769, 3965] | 3917 [3823, 4011] | 4212 [4119, 4302] | 260.1 [234.2, 286.9] | 301.5 [273.4, 330.2] | 251.6 [232.1, 270.9] | -43.41 [-62.89, -24.22] |
| switch_count (lower better) | 4.126 [3.953, 4.303] | 5.519 [5.264, 5.772] | 6.757 [6.419, 7.094] | 12.45 [12.1, 12.81] | 13.04 [12.62, 13.47] | 1.393 [1.179, 1.604] | 2.631 [2.339, 2.917] | 8.326 [8.038, 8.614] | 8.917 [8.593, 9.254] |
| switch_magnitude_rungs (lower better) | 6.835 [6.669, 7.003] | 10.3 [9.921, 10.69] | 13.11 [12.56, 13.67] | 16.82 [16.45, 17.2] | 17.79 [17.3, 18.29] | 3.465 [3.119, 3.806] | 6.274 [5.757, 6.79] | 9.988 [9.647, 10.32] | 10.96 [10.51, 11.41] |
| switch_magnitude_kbps (lower better) | 6264 [6115, 6417] | 9008 [8664, 9365] | 1.002e+04 [9606, 1.043e+04] | 1.619e+04 [1.579e+04, 1.659e+04] | 1.798e+04 [1.743e+04, 1.854e+04] | 2744 [2438, 3056] | 3754 [3392, 4122] | 9924 [9552, 1.029e+04] | 1.171e+04 [1.12e+04, 1.224e+04] |
| yin_qoe_vmaf | 88.29 [87.47, 89.06] | 84.38 [83.45, 85.28] | 82.37 [81.42, 83.28] | 80.77 [79.63, 81.84] | 75.52 [71.01, 79.26] | 3.911 [3.606, 4.221] | 5.924 [5.539, 6.31] | 7.527 [7.039, 8.039] | 12.77 [9.633, 16.62] |
| worst_stall_s (lower better) | 0.2093 [0.1607, 0.2648] | 0.2918 [0.2513, 0.3346] | 0.2645 [0.2284, 0.3018] | 1.424 [1.294, 1.563] | 1.876 [1.592, 2.194] | 0.0825 [0.03027, 0.1273] | 0.05521 [0.003335, 0.09913] | 1.214 [1.092, 1.345] | 1.666 [1.4, 1.967] |
| worst_segment_vmaf | 62.84 [62.32, 63.35] | 56.75 [55.92, 57.56] | 44.78 [43.71, 45.81] | 57.73 [56.98, 58.47] | 62.08 [61.49, 62.64] | 6.094 [5.529, 6.669] | 18.06 [17.08, 19.06] | 5.114 [4.567, 5.682] | 0.7614 [0.4583, 1.074] |
| vmaf_p5 | 84.17 [83.4, 84.92] | 78.87 [77.8, 79.9] | 69.82 [68.52, 71.07] | 79.47 [78.47, 80.44] | 85.09 [84.28, 85.87] | 5.303 [4.778, 5.839] | 14.35 [13.52, 15.19] | 4.7 [4.152, 5.257] | -0.923 [-1.277, -0.5704] |
| worst_segment_bitrate_kbps | 545.6 [539.1, 551.7] | 470.5 [461.1, 479.4] | 367.8 [356.8, 378.5] | 468.9 [459.5, 478.1] | 531 [523.6, 538.2] | 75.08 [68.76, 81.53] | 177.8 [167.7, 187.8] | 76.65 [69.9, 83.68] | 14.53 [11.27, 17.78] |
| worst_switch_step_rungs (lower better) | 3.33 [3.26, 3.399] | 3.994 [3.926, 4.06] | 4.468 [4.403, 4.533] | 3.75 [3.682, 3.818] | 3.985 [3.924, 4.045] | 0.664 [0.618, 0.7096] | 1.139 [1.073, 1.205] | 0.42 [0.3761, 0.4645] | 0.6545 [0.6106, 0.6981] |
| redownload_bytes (lower better) | 1.495e+05 [1.368e+05, 1.626e+05] | 2.787e+06 [2.604e+06, 2.974e+06] | 2.947e+06 [2.756e+06, 3.142e+06] | 3.829e+06 [3.636e+06, 4.026e+06] | 2.15e+06 [2.017e+06, 2.285e+06] | 2.638e+06 [2.456e+06, 2.823e+06] | 2.797e+06 [2.608e+06, 2.99e+06] | 3.68e+06 [3.488e+06, 3.875e+06] | 2e+06 [1.868e+06, 2.136e+06] |
| total_bytes (lower better) | 5.229e+07 [5.118e+07, 5.339e+07] | 5.279e+07 [5.165e+07, 5.393e+07] | 5.213e+07 [5.096e+07, 5.327e+07] | 5.407e+07 [5.296e+07, 5.515e+07] | 5.593e+07 [5.488e+07, 5.697e+07] | 5.032e+05 [2.329e+05, 7.687e+05] | -1.607e+05 [-4.42e+05, 1.121e+05] | 1.779e+06 [1.521e+06, 2.04e+06] | 3.64e+06 [3.335e+06, 3.946e+06] |
| ssim_db_mean | 18.88 [18.8, 18.97] | 18.49 [18.39, 18.59] | 18.36 [18.26, 18.47] | 18.54 [18.44, 18.63] | 18.88 [18.79, 18.97] | 0.3948 [0.365, 0.4254] | 0.5207 [0.4847, 0.5571] | 0.3466 [0.3241, 0.3699] | 0.006199 [-0.0125, 0.02467] |
| ssim_db_abs_change (lower better) | 0.688 [0.6831, 0.6928] | 0.8231 [0.8149, 0.8315] | 0.8975 [0.8861, 0.909] | 0.7055 [0.6981, 0.713] | 0.6739 [0.6668, 0.6812] | 0.1351 [0.1265, 0.1438] | 0.2095 [0.1966, 0.2224] | 0.01751 [0.01076, 0.02444] | -0.01406 [-0.02072, -0.007271] |
| puffer_objective | 18 [17.86, 18.13] | 17.42 [17.26, 17.57] | 17.26 [17.11, 17.41] | 16.77 [16.58, 16.95] | 15.67 [14.8, 16.38] | 0.5784 [0.5296, 0.6266] | 0.7361 [0.6824, 0.7905] | 1.228 [1.145, 1.316] | 2.331 [1.71, 3.095] |
| ssim_db_switch_part (lower better) | 0.1584 [0.1556, 0.1614] | 0.2824 [0.2733, 0.2913] | 0.3763 [0.3619, 0.3911] | 0.3241 [0.317, 0.3313] | 0.3235 [0.3144, 0.3328] | 0.1239 [0.1147, 0.1329] | 0.2179 [0.2032, 0.2328] | 0.1657 [0.1584, 0.1729] | 0.1651 [0.1558, 0.1745] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1717 [0.03597, 0.312] | 0.9809 [0.7758, 1.25] | 0.8366 [0.6505, 1.038] | 7.659 [7.007, 8.18] | 11.68 [10.93, 12.26] | 0.8091 (ub 1.017) | 0.6648 (ub 0.8302) | 7.487 (ub 7.883) | 11.51 (ub 11.96) |
| stall_duration_s_p99 | 8.672 [5.201, 14.76] | 9.075 [6.426, 12.28] | 6.33 [5.104, 9.081] | 23.3 [18.43, 30.69] | 28.94 [25.01, 47.95] | 0.4032 (ub 2.55) | -2.342 (ub 0.2842) | 14.63 (ub 17.17) | 20.27 (ub 27.66) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 321.6 [291.8, 352.4], p 0.0001 | 376 [343.6, 409.3], p 0.0001 | 587.8 [561.3, 614.7], p 0.0001 | 548 [450.5, 667.2], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 431.4 [393.1, 470.3], p 0.0001 | 526.1 [482.1, 571.4], p 0.0001 | 984.7 [947.9, 1022], p 0.0001 | 1017 [908.4, 1144], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 329.3 [298.1, 361.3], p 0.0001 | 377.5 [344.1, 411.4], p 0.0001 | 720 [686.9, 754.5], p 0.0001 | 901.4 [711, 1136], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 263.5 [237.8, 289.9], p 0.0001 | 305.2 [277.6, 333.6], p 0.0001 | 484.9 [461.6, 508.5], p 0.0001 | 473.7 [376.6, 592.9], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
