# R19 simulator development check (r19d_f15, none_j0, 2000 windows): PASS

Candidate R19_r19d_f15_none_j0_halfB. 2000 windows, 1883 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.14. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 308.9 | 19.91 | True |
| dashjs_throughput:rebuffer_ratio | 0.001275 | 4.14 | True |
| dashjs_throughput:vmaf_mean | 2.703 | 25.09 | True |
| dashjs_bola:yin_qoe_bitrate | 363.3 | 21.42 | True |
| dashjs_bola:vmaf_mean | 3.968 | 29.88 | True |
| robustmpc:yin_qoe_bitrate | 575.1 | 41.24 | True |
| robustmpc:rebuffer_ratio | 0.0197 | 25.11 | True |
| robustmpc:vmaf_mean | 2.122 | 23.69 | True |
| fugu:yin_qoe_bitrate | 535.3 | 9.50 | True |
| fugu:rebuffer_ratio | 0.03474 | 28.44 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0004079 | 1.45 | - |
| (fugu:vmaf_mean, descriptive) | 0.2979 | 5.38 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -55.48, 95% CI [-75.01, -36.34]
- vmaf_p5 vs fugu: ML advantage -0.9804, 95% CI [-1.336, -0.6289]
- ssim_db_abs_change vs fugu: ML advantage -0.01518, 95% CI [-0.02184, -0.008336]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3982 | 3673 | 308.9 | [278.8, 340.1] | 15.51 | 19.91 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004034 | 0.005309 | 0.001275 | [0.0006502, 0.00185] | 0.000308 | 4.14 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.72 | 90.02 | 2.703 | [2.497, 2.918] | 0.1077 | 25.09 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3982 | 3618 | 363.3 | [330.6, 397] | 16.96 | 21.42 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.72 | 88.76 | 3.968 | [3.712, 4.231] | 0.1328 | 29.88 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3982 | 3406 | 575.1 | [548.1, 602.4] | 13.94 | 41.24 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004034 | 0.02373 | 0.0197 | [0.01819, 0.02128] | 0.0007845 | 25.11 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.72 | 90.6 | 2.122 | [1.951, 2.304] | 0.08959 | 23.69 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3982 | 3446 | 535.3 | [436.9, 655.1] | 56.33 | 9.502 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004034 | 0.03878 | 0.03474 | [0.03239, 0.03718] | 0.001222 | 28.44 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004034 | 0.004442 | 0.0004079 | [-0.000162, 0.000946] | 0.0002812 | 1.451 | 0.07719 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.72 | 92.43 | 0.2979 | [0.1878, 0.4047] | 0.05541 | 5.377 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 308.9 [278.8, 340.1] | 0.5868 [-24.26, 27.89] | 612.3 [567.9, 659.6] | n/a | 8.41 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001275 [0.0006502, 0.00185] | 0.0001252 [5.173e-05, 0.0002232] | 0.002407 [0.001201, 0.003562] | n/a | 4.59 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.703 [2.497, 2.918] | 0.06393 [-0.02729, 0.1708] | 5.301 [4.977, 5.636] | n/a | 2.703 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 363.3 [330.6, 397] | 21.79 [-6.961, 52.8] | 699.3 [651, 749.6] | n/a | 10.04 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.968 [3.712, 4.231] | 0.2693 [0.1446, 0.4054] | 7.608 [7.233, 7.983] | n/a | 3.968 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 575.1 [548.1, 602.4] | 198.9 [180.5, 218.3] | 945.2 [908, 982.1] | n/a | 16.88 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0197 [0.01819, 0.02128] | 0.0004785 [0.0002769, 0.0007062] | 0.03862 [0.03618, 0.04114] | n/a | 70.92 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.122 [1.951, 2.304] | -0.001882 [-0.05714, 0.05258] | 4.213 [3.925, 4.502] | n/a | 2.122 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 535.3 [436.9, 655.1] | 79.55 [66.08, 93.06] | 983.7 [793.7, 1224] | n/a | 15.53 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03474 [0.03239, 0.03718] | 0.0006679 [0.0003317, 0.001064] | 0.06828 [0.06477, 0.07202] | n/a | 125.1 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 992 | 0.5868 [-24.26, 27.89] | 0.0001252 [5.173e-05, 0.0002232] | 0.06393 [-0.02729, 0.1708] | 21.79 [-6.961, 52.8] | 0.2693 [0.1446, 0.4054] | 198.9 [180.5, 218.3] | 0.0004785 [0.0002769, 0.0007062] | -0.001882 [-0.05714, 0.05258] | 79.55 [66.08, 93.06] | 0.0006679 [0.0003317, 0.001064] |
| slow | 1008 | 612.3 [567.9, 659.6] | 0.002407 [0.001201, 0.003562] | 5.301 [4.977, 5.636] | 699.3 [651, 749.6] | 7.608 [7.233, 7.983] | 945.2 [908, 982.1] | 0.03862 [0.03618, 0.04114] | 4.213 [3.925, 4.502] | 983.7 [793.7, 1224] | 0.06828 [0.06477, 0.07202] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3982 [3889, 4074] | 3673 [3568, 3778] | 3618 [3513, 3724] | 3406 [3299, 3512] | 3446 [3273, 3606] | 308.9 [278.8, 340.1] | 363.3 [330.6, 397] | 575.1 [548.1, 602.4] | 535.3 [436.9, 655.1] |
| rebuffer_ratio (lower better) | 0.004034 [0.002889, 0.005336] | 0.005309 [0.004161, 0.006594] | 0.004442 [0.00337, 0.005637] | 0.02373 [0.02183, 0.02572] | 0.03878 [0.03575, 0.04203] | 0.001275 [0.0006502, 0.00185] | 0.0004079 [-0.000162, 0.000946] | 0.0197 [0.01819, 0.02128] | 0.03474 [0.03239, 0.03718] |
| vmaf_mean | 92.72 [92.33, 93.09] | 90.02 [89.48, 90.53] | 88.76 [88.2, 89.29] | 90.6 [90.1, 91.09] | 92.43 [92.01, 92.82] | 2.703 [2.497, 2.918] | 3.968 [3.712, 4.231] | 2.122 [1.951, 2.304] | 0.2979 [0.1878, 0.4047] |
| p1203_o46 | 4.04 [4.007, 4.072] | 3.759 [3.718, 3.799] | 3.706 [3.664, 3.748] | 3.575 [3.528, 3.619] | 3.502 [3.45, 3.553] | 0.2812 [0.2608, 0.3021] | 0.3339 [0.3104, 0.358] | 0.4653 [0.4395, 0.4918] | 0.5382 [0.5061, 0.5713] |
| stall_count (lower better) | 0.425 [0.3179, 0.5436] | 0.7085 [0.6039, 0.8241] | 0.576 [0.4788, 0.6853] | 1.873 [1.737, 2.016] | 3.686 [3.468, 3.91] | 0.2835 [0.2169, 0.3469] | 0.151 [0.09054, 0.2068] | 1.448 [1.343, 1.553] | 3.26 [3.076, 3.447] |
| stall_duration_s (lower better) | 0.5355 [0.3431, 0.7596] | 0.6636 [0.4722, 0.8891] | 0.561 [0.3783, 0.7717] | 2.696 [2.433, 2.974] | 6.381 [4.667, 8.495] | 0.128 [0.05115, 0.1978] | 0.02551 [-0.04458, 0.08906] | 2.16 [1.979, 2.352] | 5.846 [4.29, 7.772] |
| startup_time_s (lower better) | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.6335 [0.5718, 0.7023] | 0.6335 [0.5718, 0.7023] | 0 [0, 0] | 0 [0, 0] | 0.04416 [0.01907, 0.07503] | 0.04416 [0.01907, 0.07503] |
| delivered_bitrate_kbps | 4157 [4069, 4244] | 3909 [3809, 4007] | 3867 [3769, 3965] | 3917 [3823, 4011] | 4212 [4119, 4302] | 248 [221.8, 275.1] | 289.4 [261, 318.6] | 239.6 [219.9, 259.1] | -55.48 [-75.01, -36.34] |
| switch_count (lower better) | 4.227 [4.055, 4.403] | 5.519 [5.264, 5.772] | 6.757 [6.419, 7.094] | 12.45 [12.1, 12.81] | 13.04 [12.62, 13.47] | 1.292 [1.076, 1.505] | 2.53 [2.234, 2.816] | 8.225 [7.932, 8.516] | 8.816 [8.486, 9.156] |
| switch_magnitude_rungs (lower better) | 6.837 [6.67, 7.007] | 10.3 [9.921, 10.69] | 13.11 [12.56, 13.67] | 16.82 [16.45, 17.2] | 17.79 [17.3, 18.29] | 3.462 [3.115, 3.804] | 6.272 [5.754, 6.786] | 9.986 [9.643, 10.32] | 10.95 [10.51, 11.41] |
| switch_magnitude_kbps (lower better) | 6270 [6119, 6424] | 9008 [8664, 9365] | 1.002e+04 [9606, 1.043e+04] | 1.619e+04 [1.579e+04, 1.659e+04] | 1.798e+04 [1.743e+04, 1.854e+04] | 2739 [2432, 3051] | 3749 [3385, 4115] | 9918 [9548, 1.028e+04] | 1.171e+04 [1.12e+04, 1.223e+04] |
| yin_qoe_vmaf | 88.26 [87.44, 89.03] | 84.38 [83.45, 85.28] | 82.37 [81.42, 83.28] | 80.77 [79.63, 81.84] | 75.52 [71.01, 79.26] | 3.881 [3.576, 4.192] | 5.894 [5.508, 6.282] | 7.497 [7.008, 8.008] | 12.74 [9.603, 16.6] |
| worst_stall_s (lower better) | 0.2093 [0.1607, 0.2648] | 0.2918 [0.2513, 0.3346] | 0.2645 [0.2284, 0.3018] | 1.424 [1.294, 1.563] | 1.876 [1.592, 2.194] | 0.0825 [0.03027, 0.1273] | 0.05521 [0.003335, 0.09913] | 1.214 [1.092, 1.345] | 1.666 [1.4, 1.967] |
| worst_segment_vmaf | 62.84 [62.32, 63.35] | 56.75 [55.92, 57.56] | 44.78 [43.71, 45.81] | 57.73 [56.98, 58.47] | 62.08 [61.49, 62.64] | 6.094 [5.529, 6.669] | 18.06 [17.08, 19.06] | 5.114 [4.567, 5.682] | 0.7614 [0.4583, 1.074] |
| vmaf_p5 | 84.11 [83.34, 84.86] | 78.87 [77.8, 79.9] | 69.82 [68.52, 71.07] | 79.47 [78.47, 80.44] | 85.09 [84.28, 85.87] | 5.246 [4.722, 5.786] | 14.29 [13.46, 15.14] | 4.643 [4.092, 5.2] | -0.9804 [-1.336, -0.6289] |
| worst_segment_bitrate_kbps | 545.7 [539.2, 551.8] | 470.5 [461.1, 479.4] | 367.8 [356.8, 378.5] | 468.9 [459.5, 478.1] | 531 [523.6, 538.2] | 75.17 [68.86, 81.61] | 177.8 [167.8, 187.9] | 76.74 [69.97, 83.78] | 14.61 [11.35, 17.86] |
| worst_switch_step_rungs (lower better) | 3.231 [3.165, 3.296] | 3.994 [3.926, 4.06] | 4.468 [4.403, 4.533] | 3.75 [3.682, 3.818] | 3.985 [3.924, 4.045] | 0.763 [0.718, 0.8078] | 1.238 [1.174, 1.302] | 0.519 [0.4746, 0.5637] | 0.7535 [0.7103, 0.7957] |
| redownload_bytes (lower better) | 3.159e+05 [3.019e+05, 3.309e+05] | 2.787e+06 [2.604e+06, 2.974e+06] | 2.947e+06 [2.756e+06, 3.142e+06] | 3.829e+06 [3.636e+06, 4.026e+06] | 2.15e+06 [2.017e+06, 2.285e+06] | 2.471e+06 [2.286e+06, 2.664e+06] | 2.631e+06 [2.436e+06, 2.831e+06] | 3.513e+06 [3.317e+06, 3.715e+06] | 1.834e+06 [1.695e+06, 1.974e+06] |
| total_bytes (lower better) | 5.231e+07 [5.121e+07, 5.342e+07] | 5.279e+07 [5.165e+07, 5.393e+07] | 5.213e+07 [5.096e+07, 5.327e+07] | 5.407e+07 [5.296e+07, 5.515e+07] | 5.593e+07 [5.488e+07, 5.697e+07] | 4.804e+05 [2.129e+05, 7.454e+05] | -1.835e+05 [-4.652e+05, 8.932e+04] | 1.756e+06 [1.495e+06, 2.017e+06] | 3.617e+06 [3.313e+06, 3.924e+06] |
| ssim_db_mean | 18.87 [18.79, 18.95] | 18.49 [18.39, 18.59] | 18.36 [18.26, 18.47] | 18.54 [18.44, 18.63] | 18.88 [18.79, 18.97] | 0.3799 [0.3496, 0.411] | 0.5058 [0.4693, 0.5426] | 0.3317 [0.3087, 0.3555] | -0.008703 [-0.02732, 0.009887] |
| ssim_db_abs_change (lower better) | 0.6891 [0.6842, 0.694] | 0.8231 [0.8149, 0.8315] | 0.8975 [0.8861, 0.909] | 0.7055 [0.6981, 0.713] | 0.6739 [0.6668, 0.6812] | 0.134 [0.1253, 0.1428] | 0.2084 [0.1955, 0.2213] | 0.01639 [0.009612, 0.02332] | -0.01518 [-0.02184, -0.008336] |
| puffer_objective | 17.98 [17.84, 18.11] | 17.42 [17.26, 17.57] | 17.26 [17.11, 17.41] | 16.77 [16.58, 16.95] | 15.67 [14.8, 16.38] | 0.5624 [0.5135, 0.611] | 0.7201 [0.6659, 0.7753] | 1.212 [1.128, 1.301] | 2.315 [1.694, 3.079] |
| ssim_db_switch_part (lower better) | 0.1585 [0.1556, 0.1614] | 0.2824 [0.2733, 0.2913] | 0.3763 [0.3619, 0.3911] | 0.3241 [0.317, 0.3313] | 0.3235 [0.3144, 0.3328] | 0.1239 [0.1147, 0.1329] | 0.2179 [0.2032, 0.2328] | 0.1656 [0.1584, 0.173] | 0.165 [0.1558, 0.1745] |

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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 308.9 [278.8, 340.1], p 0.0001 | 363.3 [330.6, 397], p 0.0001 | 575.1 [548.1, 602.4], p 0.0001 | 535.3 [436.9, 655.1], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 418.4 [379.9, 457.7], p 0.0001 | 513.2 [469.1, 558.7], p 0.0001 | 971.8 [934.4, 1009], p 0.0001 | 1004 [895.9, 1131], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 316.6 [285, 349.1], p 0.0001 | 364.8 [331.2, 399.2], p 0.0001 | 707.3 [673.8, 742.1], p 0.0001 | 888.7 [698.1, 1124], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 253.6 [227.8, 280.4], p 0.0001 | 295.3 [267.5, 324.1], p 0.0001 | 475 [451.5, 498.8], p 0.0001 | 463.9 [366.7, 583.1], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
