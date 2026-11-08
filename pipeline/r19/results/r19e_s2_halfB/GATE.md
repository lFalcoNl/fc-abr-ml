# R19 simulator development check (r19e_s2, none_j0, 2000 windows): PASS

Candidate R19_r19e_s2_none_j0_halfB. 2000 windows, 1883 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.04. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 303.7 | 19.44 | True |
| dashjs_throughput:rebuffer_ratio | 0.001252 | 4.04 | True |
| dashjs_throughput:vmaf_mean | 2.689 | 24.95 | True |
| dashjs_bola:yin_qoe_bitrate | 358 | 20.97 | True |
| dashjs_bola:vmaf_mean | 3.954 | 29.76 | True |
| robustmpc:yin_qoe_bitrate | 569.8 | 40.55 | True |
| robustmpc:rebuffer_ratio | 0.01968 | 25.10 | True |
| robustmpc:vmaf_mean | 2.108 | 23.50 | True |
| fugu:yin_qoe_bitrate | 530 | 9.41 | True |
| fugu:rebuffer_ratio | 0.03472 | 28.57 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.000385 | 1.35 | - |
| (fugu:vmaf_mean, descriptive) | 0.2835 | 5.13 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -60.3, 95% CI [-79.74, -40.96]
- vmaf_p5 vs fugu: ML advantage -1.007, 95% CI [-1.361, -0.6558]
- ssim_db_abs_change vs fugu: ML advantage -0.01639, 95% CI [-0.02316, -0.009509]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3976 | 3673 | 303.7 | [273.5, 335] | 15.62 | 19.44 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004057 | 0.005309 | 0.001252 | [0.0006223, 0.001829] | 0.0003101 | 4.039 | 0.00020 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.71 | 90.02 | 2.689 | [2.483, 2.904] | 0.1078 | 24.95 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3976 | 3618 | 358 | [325.2, 392] | 17.07 | 20.97 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.71 | 88.76 | 3.954 | [3.697, 4.216] | 0.1329 | 29.76 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3976 | 3406 | 569.8 | [542.7, 597.4] | 14.05 | 40.55 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004057 | 0.02373 | 0.01968 | [0.01817, 0.02126] | 0.0007841 | 25.1 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.71 | 90.6 | 2.108 | [1.935, 2.29] | 0.08971 | 23.5 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3976 | 3446 | 530 | [431.8, 649.7] | 56.36 | 9.405 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004057 | 0.03878 | 0.03472 | [0.03238, 0.03714] | 0.001215 | 28.57 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004057 | 0.004442 | 0.000385 | [-0.0001937, 0.0009321] | 0.0002856 | 1.348 | 0.09039 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.71 | 92.43 | 0.2835 | [0.1738, 0.3905] | 0.05531 | 5.126 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 303.7 [273.5, 335] | -8.072 [-33.09, 19.34] | 610.5 [565.9, 657.8] | n/a | 8.268 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001252 [0.0006223, 0.001829] | 0.0001252 [5.173e-05, 0.0002232] | 0.002361 [0.00115, 0.003509] | n/a | 4.508 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.689 [2.483, 2.904] | 0.04542 [-0.04657, 0.1526] | 5.29 [4.968, 5.627] | n/a | 2.689 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 358 [325.2, 392] | 13.13 [-15.6, 44.55] | 697.5 [648.9, 747.8] | n/a | 9.895 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.954 [3.697, 4.216] | 0.2507 [0.1259, 0.3871] | 7.598 [7.219, 7.972] | n/a | 3.954 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 569.8 [542.7, 597.4] | 190.3 [171.6, 209.8] | 943.4 [906.1, 980.4] | n/a | 16.73 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01968 [0.01817, 0.02126] | 0.0004785 [0.0002769, 0.0007062] | 0.03857 [0.03614, 0.04109] | n/a | 70.84 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.108 [1.935, 2.29] | -0.0204 [-0.07571, 0.03483] | 4.202 [3.915, 4.494] | n/a | 2.108 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 530 [431.8, 649.7] | 70.89 [57.4, 84.22] | 981.9 [792.4, 1223] | n/a | 15.38 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03472 [0.03238, 0.03714] | 0.0006679 [0.0003317, 0.001064] | 0.06823 [0.06476, 0.07194] | n/a | 125 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 992 | -8.072 [-33.09, 19.34] | 0.0001252 [5.173e-05, 0.0002232] | 0.04542 [-0.04657, 0.1526] | 13.13 [-15.6, 44.55] | 0.2507 [0.1259, 0.3871] | 190.3 [171.6, 209.8] | 0.0004785 [0.0002769, 0.0007062] | -0.0204 [-0.07571, 0.03483] | 70.89 [57.4, 84.22] | 0.0006679 [0.0003317, 0.001064] |
| slow | 1008 | 610.5 [565.9, 657.8] | 0.002361 [0.00115, 0.003509] | 5.29 [4.968, 5.627] | 697.5 [648.9, 747.8] | 7.598 [7.219, 7.972] | 943.4 [906.1, 980.4] | 0.03857 [0.03614, 0.04109] | 4.202 [3.915, 4.494] | 981.9 [792.4, 1223] | 0.06823 [0.06476, 0.07194] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3976 [3884, 4069] | 3673 [3568, 3778] | 3618 [3513, 3724] | 3406 [3299, 3512] | 3446 [3273, 3606] | 303.7 [273.5, 335] | 358 [325.2, 392] | 569.8 [542.7, 597.4] | 530 [431.8, 649.7] |
| rebuffer_ratio (lower better) | 0.004057 [0.002906, 0.005356] | 0.005309 [0.004161, 0.006594] | 0.004442 [0.00337, 0.005637] | 0.02373 [0.02183, 0.02572] | 0.03878 [0.03575, 0.04203] | 0.001252 [0.0006223, 0.001829] | 0.000385 [-0.0001937, 0.0009321] | 0.01968 [0.01817, 0.02126] | 0.03472 [0.03238, 0.03714] |
| vmaf_mean | 92.71 [92.32, 93.08] | 90.02 [89.48, 90.53] | 88.76 [88.2, 89.29] | 90.6 [90.1, 91.09] | 92.43 [92.01, 92.82] | 2.689 [2.483, 2.904] | 3.954 [3.697, 4.216] | 2.108 [1.935, 2.29] | 0.2835 [0.1738, 0.3905] |
| p1203_o46 | 4.039 [4.005, 4.071] | 3.759 [3.718, 3.799] | 3.706 [3.664, 3.748] | 3.575 [3.528, 3.619] | 3.502 [3.45, 3.553] | 0.2799 [0.2595, 0.3008] | 0.3325 [0.309, 0.3567] | 0.464 [0.4382, 0.4904] | 0.5369 [0.5048, 0.5699] |
| stall_count (lower better) | 0.429 [0.3211, 0.5462] | 0.7085 [0.6039, 0.8241] | 0.576 [0.4788, 0.6853] | 1.873 [1.737, 2.016] | 3.686 [3.468, 3.91] | 0.2795 [0.211, 0.3449] | 0.147 [0.08454, 0.2047] | 1.444 [1.34, 1.549] | 3.256 [3.072, 3.442] |
| stall_duration_s (lower better) | 0.5381 [0.3459, 0.7619] | 0.6636 [0.4722, 0.8891] | 0.561 [0.3783, 0.7717] | 2.696 [2.433, 2.974] | 6.381 [4.667, 8.495] | 0.1255 [0.04773, 0.1956] | 0.02297 [-0.04815, 0.08768] | 2.158 [1.977, 2.349] | 5.843 [4.29, 7.769] |
| startup_time_s (lower better) | 0.5892 [0.5428, 0.6387] | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.6335 [0.5718, 0.7023] | 0.6335 [0.5718, 0.7023] | 0.0001438 [0, 0.0004353] | 0.0001438 [0, 0.0004353] | 0.0443 [0.01926, 0.07532] | 0.0443 [0.01926, 0.07532] |
| delivered_bitrate_kbps | 4152 [4064, 4239] | 3909 [3809, 4007] | 3867 [3769, 3965] | 3917 [3823, 4011] | 4212 [4119, 4302] | 243.2 [216.9, 270.6] | 284.6 [255.8, 313.9] | 234.8 [214.8, 254.5] | -60.3 [-79.74, -40.96] |
| switch_count (lower better) | 4.25 [4.08, 4.423] | 5.519 [5.264, 5.772] | 6.757 [6.419, 7.094] | 12.45 [12.1, 12.81] | 13.04 [12.62, 13.47] | 1.268 [1.052, 1.482] | 2.507 [2.212, 2.793] | 8.202 [7.907, 8.493] | 8.793 [8.462, 9.133] |
| switch_magnitude_rungs (lower better) | 6.832 [6.666, 7.003] | 10.3 [9.921, 10.69] | 13.11 [12.56, 13.67] | 16.82 [16.45, 17.2] | 17.79 [17.3, 18.29] | 3.466 [3.122, 3.809] | 6.276 [5.758, 6.79] | 9.99 [9.647, 10.32] | 10.96 [10.51, 11.42] |
| switch_magnitude_kbps (lower better) | 6271 [6120, 6425] | 9008 [8664, 9365] | 1.002e+04 [9606, 1.043e+04] | 1.619e+04 [1.579e+04, 1.659e+04] | 1.798e+04 [1.743e+04, 1.854e+04] | 2737 [2432, 3051] | 3747 [3386, 4113] | 9917 [9544, 1.028e+04] | 1.171e+04 [1.12e+04, 1.223e+04] |
| yin_qoe_vmaf | 88.24 [87.42, 89] | 84.38 [83.45, 85.28] | 82.37 [81.42, 83.28] | 80.77 [79.63, 81.84] | 75.52 [71.01, 79.26] | 3.855 [3.55, 4.165] | 5.869 [5.483, 6.257] | 7.471 [6.983, 7.985] | 12.72 [9.583, 16.57] |
| worst_stall_s (lower better) | 0.2076 [0.1592, 0.2625] | 0.2918 [0.2513, 0.3346] | 0.2645 [0.2284, 0.3018] | 1.424 [1.294, 1.563] | 1.876 [1.592, 2.194] | 0.08418 [0.03224, 0.1281] | 0.05688 [0.005153, 0.1005] | 1.216 [1.093, 1.346] | 1.668 [1.403, 1.968] |
| worst_segment_vmaf | 62.85 [62.33, 63.35] | 56.75 [55.92, 57.56] | 44.78 [43.71, 45.81] | 57.73 [56.98, 58.47] | 62.08 [61.49, 62.64] | 6.103 [5.537, 6.678] | 18.07 [17.09, 19.06] | 5.123 [4.575, 5.689] | 0.7702 [0.4676, 1.082] |
| vmaf_p5 | 84.09 [83.32, 84.83] | 78.87 [77.8, 79.9] | 69.82 [68.52, 71.07] | 79.47 [78.47, 80.44] | 85.09 [84.28, 85.87] | 5.219 [4.695, 5.758] | 14.27 [13.43, 15.11] | 4.616 [4.063, 5.174] | -1.007 [-1.361, -0.6558] |
| worst_segment_bitrate_kbps | 545.6 [539.2, 551.8] | 470.5 [461.1, 479.4] | 367.8 [356.8, 378.5] | 468.9 [459.5, 478.1] | 531 [523.6, 538.2] | 75.15 [68.86, 81.58] | 177.8 [167.7, 187.9] | 76.71 [69.95, 83.75] | 14.59 [11.33, 17.85] |
| worst_switch_step_rungs (lower better) | 3.203 [3.138, 3.266] | 3.994 [3.926, 4.06] | 4.468 [4.403, 4.533] | 3.75 [3.682, 3.818] | 3.985 [3.924, 4.045] | 0.7915 [0.7468, 0.8364] | 1.266 [1.204, 1.33] | 0.5475 [0.503, 0.5924] | 0.782 [0.739, 0.8244] |
| redownload_bytes (lower better) | 3.458e+05 [3.289e+05, 3.631e+05] | 2.787e+06 [2.604e+06, 2.974e+06] | 2.947e+06 [2.756e+06, 3.142e+06] | 3.829e+06 [3.636e+06, 4.026e+06] | 2.15e+06 [2.017e+06, 2.285e+06] | 2.441e+06 [2.254e+06, 2.634e+06] | 2.601e+06 [2.405e+06, 2.801e+06] | 3.483e+06 [3.286e+06, 3.686e+06] | 1.804e+06 [1.665e+06, 1.946e+06] |
| total_bytes (lower better) | 5.229e+07 [5.118e+07, 5.338e+07] | 5.279e+07 [5.165e+07, 5.393e+07] | 5.213e+07 [5.096e+07, 5.327e+07] | 5.407e+07 [5.296e+07, 5.515e+07] | 5.593e+07 [5.488e+07, 5.697e+07] | 5.077e+05 [2.403e+05, 7.749e+05] | -1.561e+05 [-4.382e+05, 1.172e+05] | 1.783e+06 [1.525e+06, 2.043e+06] | 3.644e+06 [3.342e+06, 3.952e+06] |
| ssim_db_mean | 18.86 [18.78, 18.95] | 18.49 [18.39, 18.59] | 18.36 [18.26, 18.47] | 18.54 [18.44, 18.63] | 18.88 [18.79, 18.97] | 0.3741 [0.3434, 0.4054] | 0.5 [0.4634, 0.5369] | 0.3259 [0.3027, 0.3497] | -0.01449 [-0.03325, 0.0042] |
| ssim_db_abs_change (lower better) | 0.6903 [0.6853, 0.6953] | 0.8231 [0.8149, 0.8315] | 0.8975 [0.8861, 0.909] | 0.7055 [0.6981, 0.713] | 0.6739 [0.6668, 0.6812] | 0.1328 [0.124, 0.1415] | 0.2071 [0.1942, 0.2202] | 0.01517 [0.008371, 0.02223] | -0.01639 [-0.02316, -0.009509] |
| puffer_objective | 17.97 [17.83, 18.1] | 17.42 [17.26, 17.57] | 17.26 [17.11, 17.41] | 16.77 [16.58, 16.95] | 15.67 [14.8, 16.38] | 0.5544 [0.505, 0.6032] | 0.7122 [0.6574, 0.7677] | 1.204 [1.12, 1.293] | 2.307 [1.686, 3.073] |
| ssim_db_switch_part (lower better) | 0.1582 [0.1554, 0.1613] | 0.2824 [0.2733, 0.2913] | 0.3763 [0.3619, 0.3911] | 0.3241 [0.317, 0.3313] | 0.3235 [0.3144, 0.3328] | 0.1241 [0.1149, 0.1331] | 0.2181 [0.2034, 0.233] | 0.1659 [0.1586, 0.1731] | 0.1653 [0.156, 0.1748] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1717 [0.03597, 0.3258] | 0.9809 [0.7758, 1.25] | 0.8366 [0.6505, 1.038] | 7.659 [7.007, 8.18] | 11.68 [10.93, 12.26] | 0.8091 (ub 1.019) | 0.6648 (ub 0.8301) | 7.487 (ub 7.889) | 11.51 (ub 11.97) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 303.7 [273.5, 335], p 0.0001 | 358 [325.2, 392], p 0.0001 | 569.8 [542.7, 597.4], p 0.0001 | 530 [431.8, 649.7], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 413.2 [374.4, 453], p 0.0001 | 507.9 [463.9, 553.5], p 0.0001 | 966.5 [929, 1004], p 0.0001 | 998.3 [890.2, 1125], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 311.2 [279.8, 343.9], p 0.0001 | 359.4 [325.6, 394], p 0.0001 | 702 [668.3, 736.8], p 0.0001 | 883.3 [692.7, 1119], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 249.2 [223.1, 276.2], p 0.0001 | 290.9 [262.9, 319.7], p 0.0001 | 470.5 [447, 494.6], p 0.0001 | 459.4 [362.2, 578.8], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
