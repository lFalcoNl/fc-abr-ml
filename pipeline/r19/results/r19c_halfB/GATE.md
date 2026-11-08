# R19 simulator development check (r19c, none_j0, 2000 windows): PASS

Candidate R19_r19c_none_j0_halfB. 2000 windows, 1883 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.14. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 304.2 | 19.53 | True |
| dashjs_throughput:rebuffer_ratio | 0.001275 | 4.14 | True |
| dashjs_throughput:vmaf_mean | 2.693 | 24.96 | True |
| dashjs_bola:yin_qoe_bitrate | 358.6 | 21.06 | True |
| dashjs_bola:vmaf_mean | 3.958 | 29.76 | True |
| robustmpc:yin_qoe_bitrate | 570.4 | 40.68 | True |
| robustmpc:rebuffer_ratio | 0.0197 | 25.11 | True |
| robustmpc:vmaf_mean | 2.113 | 23.54 | True |
| fugu:yin_qoe_bitrate | 530.6 | 9.42 | True |
| fugu:rebuffer_ratio | 0.03474 | 28.44 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0004079 | 1.45 | - |
| (fugu:vmaf_mean, descriptive) | 0.2882 | 5.20 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -59.94, 95% CI [-79.32, -40.73]
- vmaf_p5 vs fugu: ML advantage -1.009, 95% CI [-1.363, -0.6573]
- ssim_db_abs_change vs fugu: ML advantage -0.01561, 95% CI [-0.02232, -0.008738]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3977 | 3673 | 304.2 | [274.1, 335.4] | 15.58 | 19.53 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004034 | 0.005309 | 0.001275 | [0.0006502, 0.00185] | 0.000308 | 4.14 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.71 | 90.02 | 2.693 | [2.488, 2.908] | 0.1079 | 24.96 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3977 | 3618 | 358.6 | [325.8, 392.4] | 17.03 | 21.06 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.71 | 88.76 | 3.958 | [3.702, 4.221] | 0.133 | 29.76 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3977 | 3406 | 570.4 | [543.4, 598] | 14.02 | 40.68 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004034 | 0.02373 | 0.0197 | [0.01819, 0.02128] | 0.0007845 | 25.11 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.71 | 90.6 | 2.113 | [1.941, 2.295] | 0.08972 | 23.54 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3977 | 3446 | 530.6 | [432.4, 650.4] | 56.36 | 9.415 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004034 | 0.03878 | 0.03474 | [0.03239, 0.03718] | 0.001222 | 28.44 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004034 | 0.004442 | 0.0004079 | [-0.000162, 0.000946] | 0.0002812 | 1.451 | 0.07719 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.71 | 92.43 | 0.2882 | [0.178, 0.3952] | 0.05544 | 5.198 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 304.2 [274.1, 335.4] | -8.261 [-33.15, 19.17] | 611.8 [567.3, 659.1] | n/a | 8.284 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001275 [0.0006502, 0.00185] | 0.0001252 [5.173e-05, 0.0002232] | 0.002407 [0.001201, 0.003562] | n/a | 4.59 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.693 [2.488, 2.908] | 0.04524 [-0.04662, 0.1523] | 5.3 [4.976, 5.635] | n/a | 2.693 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 358.6 [325.8, 392.4] | 12.94 [-15.57, 44.16] | 698.8 [650.6, 749.2] | n/a | 9.911 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.958 [3.702, 4.221] | 0.2506 [0.1259, 0.3864] | 7.607 [7.231, 7.982] | n/a | 3.958 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 570.4 [543.4, 598] | 190.1 [171.5, 209.6] | 944.7 [907.6, 981.7] | n/a | 16.75 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0197 [0.01819, 0.02128] | 0.0004785 [0.0002769, 0.0007062] | 0.03862 [0.03618, 0.04114] | n/a | 70.92 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.113 [1.941, 2.295] | -0.02058 [-0.07587, 0.03448] | 4.212 [3.924, 4.501] | n/a | 2.113 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 530.6 [432.4, 650.4] | 70.7 [57.21, 84.08] | 983.2 [793.2, 1224] | n/a | 15.4 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03474 [0.03239, 0.03718] | 0.0006679 [0.0003317, 0.001064] | 0.06828 [0.06477, 0.07202] | n/a | 125.1 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 992 | -8.261 [-33.15, 19.17] | 0.0001252 [5.173e-05, 0.0002232] | 0.04524 [-0.04662, 0.1523] | 12.94 [-15.57, 44.16] | 0.2506 [0.1259, 0.3864] | 190.1 [171.5, 209.6] | 0.0004785 [0.0002769, 0.0007062] | -0.02058 [-0.07587, 0.03448] | 70.7 [57.21, 84.08] | 0.0006679 [0.0003317, 0.001064] |
| slow | 1008 | 611.8 [567.3, 659.1] | 0.002407 [0.001201, 0.003562] | 5.3 [4.976, 5.635] | 698.8 [650.6, 749.2] | 7.607 [7.231, 7.982] | 944.7 [907.6, 981.7] | 0.03862 [0.03618, 0.04114] | 4.212 [3.924, 4.501] | 983.2 [793.2, 1224] | 0.06828 [0.06477, 0.07202] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3977 [3885, 4069] | 3673 [3568, 3778] | 3618 [3513, 3724] | 3406 [3299, 3512] | 3446 [3273, 3606] | 304.2 [274.1, 335.4] | 358.6 [325.8, 392.4] | 570.4 [543.4, 598] | 530.6 [432.4, 650.4] |
| rebuffer_ratio (lower better) | 0.004034 [0.002889, 0.005336] | 0.005309 [0.004161, 0.006594] | 0.004442 [0.00337, 0.005637] | 0.02373 [0.02183, 0.02572] | 0.03878 [0.03575, 0.04203] | 0.001275 [0.0006502, 0.00185] | 0.0004079 [-0.000162, 0.000946] | 0.0197 [0.01819, 0.02128] | 0.03474 [0.03239, 0.03718] |
| vmaf_mean | 92.71 [92.32, 93.08] | 90.02 [89.48, 90.53] | 88.76 [88.2, 89.29] | 90.6 [90.1, 91.09] | 92.43 [92.01, 92.82] | 2.693 [2.488, 2.908] | 3.958 [3.702, 4.221] | 2.113 [1.941, 2.295] | 0.2882 [0.178, 0.3952] |
| p1203_o46 | 4.039 [4.006, 4.071] | 3.759 [3.718, 3.799] | 3.706 [3.664, 3.748] | 3.575 [3.528, 3.619] | 3.502 [3.45, 3.553] | 0.2802 [0.2598, 0.3011] | 0.3328 [0.3094, 0.357] | 0.4643 [0.4385, 0.4907] | 0.5372 [0.505, 0.5702] |
| stall_count (lower better) | 0.425 [0.3179, 0.5436] | 0.7085 [0.6039, 0.8241] | 0.576 [0.4788, 0.6853] | 1.873 [1.737, 2.016] | 3.686 [3.468, 3.91] | 0.2835 [0.2169, 0.3469] | 0.151 [0.09054, 0.2068] | 1.448 [1.343, 1.553] | 3.26 [3.076, 3.447] |
| stall_duration_s (lower better) | 0.5355 [0.3431, 0.7596] | 0.6636 [0.4722, 0.8891] | 0.561 [0.3783, 0.7717] | 2.696 [2.433, 2.974] | 6.381 [4.667, 8.495] | 0.128 [0.05115, 0.1978] | 0.02551 [-0.04458, 0.08906] | 2.16 [1.979, 2.352] | 5.846 [4.29, 7.772] |
| startup_time_s (lower better) | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.5894 [0.5428, 0.639] | 0.6335 [0.5718, 0.7023] | 0.6335 [0.5718, 0.7023] | 0 [0, 0] | 0 [0, 0] | 0.04416 [0.01907, 0.07503] | 0.04416 [0.01907, 0.07503] |
| delivered_bitrate_kbps | 4152 [4065, 4239] | 3909 [3809, 4007] | 3867 [3769, 3965] | 3917 [3823, 4011] | 4212 [4119, 4302] | 243.5 [217.4, 270.8] | 284.9 [256.4, 314.2] | 235.1 [215.3, 254.8] | -59.94 [-79.32, -40.73] |
| switch_count (lower better) | 4.255 [4.085, 4.429] | 5.519 [5.264, 5.772] | 6.757 [6.419, 7.094] | 12.45 [12.1, 12.81] | 13.04 [12.62, 13.47] | 1.263 [1.047, 1.477] | 2.502 [2.206, 2.788] | 8.197 [7.901, 8.488] | 8.787 [8.457, 9.128] |
| switch_magnitude_rungs (lower better) | 6.838 [6.671, 7.008] | 10.3 [9.921, 10.69] | 13.11 [12.56, 13.67] | 16.82 [16.45, 17.2] | 17.79 [17.3, 18.29] | 3.462 [3.114, 3.804] | 6.271 [5.753, 6.785] | 9.985 [9.642, 10.32] | 10.95 [10.5, 11.41] |
| switch_magnitude_kbps (lower better) | 6271 [6120, 6425] | 9008 [8664, 9365] | 1.002e+04 [9606, 1.043e+04] | 1.619e+04 [1.579e+04, 1.659e+04] | 1.798e+04 [1.743e+04, 1.854e+04] | 2738 [2431, 3050] | 3748 [3384, 4114] | 9917 [9547, 1.028e+04] | 1.171e+04 [1.12e+04, 1.223e+04] |
| yin_qoe_vmaf | 88.25 [87.43, 89.02] | 84.38 [83.45, 85.28] | 82.37 [81.42, 83.28] | 80.77 [79.63, 81.84] | 75.52 [71.01, 79.26] | 3.869 [3.563, 4.18] | 5.882 [5.497, 6.269] | 7.485 [6.995, 7.998] | 12.73 [9.591, 16.59] |
| worst_stall_s (lower better) | 0.2093 [0.1607, 0.2648] | 0.2918 [0.2513, 0.3346] | 0.2645 [0.2284, 0.3018] | 1.424 [1.294, 1.563] | 1.876 [1.592, 2.194] | 0.0825 [0.03027, 0.1273] | 0.05521 [0.003335, 0.09913] | 1.214 [1.092, 1.345] | 1.666 [1.4, 1.967] |
| worst_segment_vmaf | 62.84 [62.32, 63.35] | 56.75 [55.92, 57.56] | 44.78 [43.71, 45.81] | 57.73 [56.98, 58.47] | 62.08 [61.49, 62.64] | 6.094 [5.529, 6.669] | 18.06 [17.08, 19.06] | 5.114 [4.567, 5.682] | 0.7614 [0.4583, 1.074] |
| vmaf_p5 | 84.09 [83.32, 84.83] | 78.87 [77.8, 79.9] | 69.82 [68.52, 71.07] | 79.47 [78.47, 80.44] | 85.09 [84.28, 85.87] | 5.217 [4.695, 5.756] | 14.27 [13.43, 15.11] | 4.614 [4.06, 5.172] | -1.009 [-1.363, -0.6573] |
| worst_segment_bitrate_kbps | 545.7 [539.2, 551.8] | 470.5 [461.1, 479.4] | 367.8 [356.8, 378.5] | 468.9 [459.5, 478.1] | 531 [523.6, 538.2] | 75.17 [68.86, 81.61] | 177.8 [167.8, 187.9] | 76.74 [69.97, 83.78] | 14.61 [11.35, 17.86] |
| worst_switch_step_rungs (lower better) | 3.202 [3.137, 3.266] | 3.994 [3.926, 4.06] | 4.468 [4.403, 4.533] | 3.75 [3.682, 3.818] | 3.985 [3.924, 4.045] | 0.792 [0.7474, 0.8366] | 1.266 [1.204, 1.33] | 0.548 [0.5038, 0.5926] | 0.7825 [0.7397, 0.8247] |
| redownload_bytes (lower better) | 3.356e+05 [3.205e+05, 3.516e+05] | 2.787e+06 [2.604e+06, 2.974e+06] | 2.947e+06 [2.756e+06, 3.142e+06] | 3.829e+06 [3.636e+06, 4.026e+06] | 2.15e+06 [2.017e+06, 2.285e+06] | 2.452e+06 [2.265e+06, 2.645e+06] | 2.611e+06 [2.416e+06, 2.812e+06] | 3.494e+06 [3.296e+06, 3.697e+06] | 1.814e+06 [1.674e+06, 1.957e+06] |
| total_bytes (lower better) | 5.228e+07 [5.118e+07, 5.338e+07] | 5.279e+07 [5.165e+07, 5.393e+07] | 5.213e+07 [5.096e+07, 5.327e+07] | 5.407e+07 [5.296e+07, 5.515e+07] | 5.593e+07 [5.488e+07, 5.697e+07] | 5.139e+05 [2.47e+05, 7.795e+05] | -1.499e+05 [-4.305e+05, 1.224e+05] | 1.79e+06 [1.531e+06, 2.049e+06] | 3.65e+06 [3.347e+06, 3.958e+06] |
| ssim_db_mean | 18.86 [18.78, 18.95] | 18.49 [18.39, 18.59] | 18.36 [18.26, 18.47] | 18.54 [18.44, 18.63] | 18.88 [18.79, 18.97] | 0.3747 [0.3441, 0.4061] | 0.5006 [0.4642, 0.5376] | 0.3266 [0.3033, 0.3504] | -0.01384 [-0.03257, 0.004717] |
| ssim_db_abs_change (lower better) | 0.6895 [0.6846, 0.6944] | 0.8231 [0.8149, 0.8315] | 0.8975 [0.8861, 0.909] | 0.7055 [0.6981, 0.713] | 0.6739 [0.6668, 0.6812] | 0.1336 [0.1249, 0.1423] | 0.2079 [0.195, 0.2209] | 0.01596 [0.009144, 0.02292] | -0.01561 [-0.02232, -0.008738] |
| puffer_objective | 17.97 [17.83, 18.1] | 17.42 [17.26, 17.57] | 17.26 [17.11, 17.41] | 16.77 [16.58, 16.95] | 15.67 [14.8, 16.38] | 0.5568 [0.5079, 0.6052] | 0.7146 [0.6601, 0.77] | 1.206 [1.123, 1.295] | 2.309 [1.689, 3.073] |
| ssim_db_switch_part (lower better) | 0.1584 [0.1555, 0.1614] | 0.2824 [0.2733, 0.2913] | 0.3763 [0.3619, 0.3911] | 0.3241 [0.317, 0.3313] | 0.3235 [0.3144, 0.3328] | 0.124 [0.1148, 0.133] | 0.2179 [0.2033, 0.2329] | 0.1657 [0.1585, 0.173] | 0.1651 [0.1559, 0.1746] |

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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 304.2 [274.1, 335.4], p 0.0001 | 358.6 [325.8, 392.4], p 0.0001 | 570.4 [543.4, 598], p 0.0001 | 530.6 [432.4, 650.4], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 413.8 [375.1, 453.2], p 0.0001 | 508.5 [464.4, 554], p 0.0001 | 967.1 [929.5, 1005], p 0.0001 | 998.9 [891.1, 1126], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 311.9 [280.3, 344.5], p 0.0001 | 360.2 [326.3, 394.5], p 0.0001 | 702.7 [669, 737.5], p 0.0001 | 884 [693.2, 1120], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 249.8 [223.8, 276.8], p 0.0001 | 291.5 [263.6, 320.3], p 0.0001 | 471.1 [447.5, 495.1], p 0.0001 | 460 [362.6, 579.1], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
