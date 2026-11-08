# R19 simulator development check (r19g_m0, none_j0, 2000 windows): FAIL

Candidate R19_r19g_m0_none_j0_halfA. 2000 windows, 1894 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 5.89. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 306.7 | 21.72 | True |
| dashjs_throughput:rebuffer_ratio | 0.001938 | 5.89 | True |
| dashjs_throughput:vmaf_mean | 2.76 | 24.34 | True |
| dashjs_bola:yin_qoe_bitrate | 381.4 | 23.13 | True |
| dashjs_bola:vmaf_mean | 4.263 | 30.51 | True |
| robustmpc:yin_qoe_bitrate | 576.4 | 40.67 | True |
| robustmpc:rebuffer_ratio | 0.0184 | 22.38 | True |
| robustmpc:vmaf_mean | 2.306 | 25.34 | True |
| fugu:yin_qoe_bitrate | 563.4 | 8.71 | True |
| fugu:rebuffer_ratio | 0.03607 | 27.58 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0005486 | 1.78 | - |
| (fugu:vmaf_mean, descriptive) | 0.3841 | 6.99 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -47.51, 95% CI [-66.85, -29.21]
- vmaf_p5 vs fugu: ML advantage -0.3658, 95% CI [-0.6368, -0.09844]
- total_bytes vs dashjs_bola: ML advantage -3.232e+05, 95% CI [-6.044e+05, -5.023e+04]
- ssim_db_abs_change vs fugu: ML advantage -0.01825, 95% CI [-0.02508, -0.01085]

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

2000 windows, 1894 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3995 | 3689 | 306.7 | [279.6, 334.6] | 14.12 | 21.72 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003968 | 0.005905 | 0.001938 | [0.001271, 0.002563] | 0.0003289 | 5.891 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.75 | 89.99 | 2.76 | [2.54, 2.985] | 0.1134 | 24.34 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3995 | 3614 | 381.4 | [349.6, 413.5] | 16.49 | 23.13 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.75 | 88.49 | 4.263 | [3.996, 4.538] | 0.1397 | 30.51 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3995 | 3419 | 576.4 | [548.6, 604.7] | 14.17 | 40.67 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003968 | 0.02236 | 0.0184 | [0.01681, 0.02003] | 0.0008221 | 22.38 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.75 | 90.44 | 2.306 | [2.128, 2.483] | 0.09099 | 25.34 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3995 | 3432 | 563.4 | [455.6, 705.2] | 64.68 | 8.71 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003968 | 0.04004 | 0.03607 | [0.03352, 0.03869] | 0.001308 | 27.58 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003968 | 0.004516 | 0.0005486 | [-7.61e-05, 0.001129] | 0.0003084 | 1.779 | 0.04170 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.75 | 92.37 | 0.3841 | [0.2759, 0.4899] | 0.05497 | 6.986 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 306.7 [279.6, 334.6] | 22.8 [-3.049, 52.02] | 595.3 [555.4, 634.2] | n/a | 8.316 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001938 [0.001271, 0.002563] | 0.0002372 [0.0001136, 0.000397] | 0.003665 [0.002343, 0.004922] | n/a | 6.975 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.76 [2.54, 2.985] | 0.1026 [0.01493, 0.209] | 5.46 [5.094, 5.829] | n/a | 2.76 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 381.4 [349.6, 413.5] | 55.25 [23.65, 89.29] | 712.9 [667.6, 758.1] | n/a | 10.55 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.263 [3.996, 4.538] | 0.4103 [0.2656, 0.5692] | 8.177 [7.778, 8.568] | n/a | 4.263 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 576.4 [548.6, 604.7] | 228.8 [210.6, 248.1] | 929.7 [889.2, 970.8] | n/a | 16.86 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0184 [0.01681, 0.02003] | 0.0005969 [0.0003268, 0.0009162] | 0.03648 [0.03373, 0.03933] | n/a | 66.23 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.306 [2.128, 2.483] | 0.08818 [0.049, 0.1315] | 4.559 [4.269, 4.858] | n/a | 2.306 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 563.4 [455.6, 705.2] | 99.51 [84.39, 113.8] | 1035 [815, 1316] | n/a | 16.42 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03607 [0.03352, 0.03869] | 0.0009242 [0.0005363, 0.001382] | 0.07178 [0.06791, 0.07569] | n/a | 129.8 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 1008 | 22.8 [-3.049, 52.02] | 0.0002372 [0.0001136, 0.000397] | 0.1026 [0.01493, 0.209] | 55.25 [23.65, 89.29] | 0.4103 [0.2656, 0.5692] | 228.8 [210.6, 248.1] | 0.0005969 [0.0003268, 0.0009162] | 0.08818 [0.049, 0.1315] | 99.51 [84.39, 113.8] | 0.0009242 [0.0005363, 0.001382] |
| slow | 992 | 595.3 [555.4, 634.2] | 0.003665 [0.002343, 0.004922] | 5.46 [5.094, 5.829] | 712.9 [667.6, 758.1] | 8.177 [7.778, 8.568] | 929.7 [889.2, 970.8] | 0.03648 [0.03373, 0.03933] | 4.559 [4.269, 4.858] | 1035 [815, 1316] | 0.07178 [0.06791, 0.07569] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3995 [3901, 4088] | 3689 [3581, 3793] | 3614 [3505, 3721] | 3419 [3311, 3526] | 3432 [3242, 3600] | 306.7 [279.6, 334.6] | 381.4 [349.6, 413.5] | 576.4 [548.6, 604.7] | 563.4 [455.6, 705.2] |
| rebuffer_ratio (lower better) | 0.003968 [0.0029, 0.005178] | 0.005905 [0.00485, 0.007101] | 0.004516 [0.00357, 0.00561] | 0.02236 [0.02046, 0.0244] | 0.04004 [0.03685, 0.04337] | 0.001938 [0.001271, 0.002563] | 0.0005486 [-7.61e-05, 0.001129] | 0.0184 [0.01681, 0.02003] | 0.03607 [0.03352, 0.03869] |
| vmaf_mean | 92.75 [92.36, 93.13] | 89.99 [89.43, 90.55] | 88.49 [87.91, 89.06] | 90.44 [89.92, 90.97] | 92.37 [91.94, 92.79] | 2.76 [2.54, 2.985] | 4.263 [3.996, 4.538] | 2.306 [2.128, 2.483] | 0.3841 [0.2759, 0.4899] |
| p1203_o46 | 4.052 [4.018, 4.085] | 3.763 [3.722, 3.804] | 3.696 [3.652, 3.738] | 3.587 [3.541, 3.633] | 3.506 [3.454, 3.557] | 0.2882 [0.2679, 0.3086] | 0.3557 [0.3309, 0.3807] | 0.4644 [0.4385, 0.4908] | 0.5453 [0.5132, 0.578] |
| stall_count (lower better) | 0.4505 [0.3333, 0.5821] | 0.7465 [0.6422, 0.8663] | 0.5905 [0.4926, 0.7023] | 1.821 [1.683, 1.97] | 3.784 [3.558, 4.019] | 0.296 [0.2041, 0.3778] | 0.14 [0.05321, 0.2135] | 1.371 [1.258, 1.482] | 3.333 [3.143, 3.53] |
| stall_duration_s (lower better) | 0.496 [0.3398, 0.6774] | 0.6903 [0.5385, 0.868] | 0.5364 [0.3955, 0.7049] | 2.574 [2.294, 2.888] | 6.708 [4.823, 9.162] | 0.1943 [0.1174, 0.2659] | 0.04034 [-0.03287, 0.1072] | 2.078 [1.851, 2.335] | 6.212 [4.449, 8.497] |
| startup_time_s (lower better) | 0.6586 [0.5979, 0.7241] | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6586 [0.5979, 0.7241] | 0.6586 [0.5979, 0.7241] | -0.03591 [-0.05422, -0.01957] | -0.03591 [-0.05422, -0.01957] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4169 [4079, 4257] | 3924 [3823, 4023] | 3862 [3760, 3963] | 3917 [3821, 4011] | 4216 [4124, 4307] | 244.9 [220.8, 269.4] | 306.4 [279.4, 334] | 251.8 [233.2, 270.5] | -47.51 [-66.85, -29.21] |
| switch_count (lower better) | 4.103 [3.929, 4.28] | 5.348 [5.104, 5.592] | 6.801 [6.466, 7.14] | 12.13 [11.78, 12.48] | 13 [12.57, 13.42] | 1.246 [1.046, 1.444] | 2.699 [2.413, 2.987] | 8.027 [7.747, 8.315] | 8.894 [8.567, 9.224] |
| switch_magnitude_rungs (lower better) | 6.777 [6.619, 6.937] | 10.02 [9.665, 10.37] | 13.34 [12.78, 13.9] | 16.5 [16.13, 16.88] | 17.7 [17.21, 18.21] | 3.242 [2.93, 3.565] | 6.562 [6.039, 7.088] | 9.728 [9.388, 10.08] | 10.93 [10.47, 11.38] |
| switch_magnitude_kbps (lower better) | 6162 [6018, 6309] | 8811 [8490, 9138] | 9967 [9577, 1.036e+04] | 1.584e+04 [1.547e+04, 1.621e+04] | 1.786e+04 [1.734e+04, 1.838e+04] | 2649 [2377, 2932] | 3804 [3467, 4156] | 9674 [9338, 1.002e+04] | 1.17e+04 [1.121e+04, 1.219e+04] |
| yin_qoe_vmaf | 88.21 [87.41, 88.95] | 84.3 [83.39, 85.17] | 81.97 [81.04, 82.86] | 80.8 [79.64, 81.93] | 74.75 [69.58, 78.81] | 3.91 [3.6, 4.232] | 6.238 [5.832, 6.654] | 7.403 [6.835, 8.015] | 13.46 [9.927, 18.03] |
| worst_stall_s (lower better) | 0.1991 [0.1517, 0.2544] | 0.3398 [0.2925, 0.39] | 0.2719 [0.2358, 0.3113] | 1.403 [1.219, 1.628] | 1.953 [1.679, 2.277] | 0.1407 [0.08743, 0.1869] | 0.07282 [0.0203, 0.1188] | 1.204 [1.035, 1.42] | 1.754 [1.497, 2.059] |
| worst_segment_vmaf | 63.12 [62.63, 63.6] | 57.29 [56.51, 58.06] | 45.01 [43.95, 46.05] | 57.61 [56.87, 58.34] | 62.04 [61.44, 62.62] | 5.831 [5.307, 6.358] | 18.11 [17.15, 19.06] | 5.513 [5.011, 6.016] | 1.08 [0.8333, 1.33] |
| vmaf_p5 | 84.68 [83.94, 85.42] | 79.24 [78.23, 80.25] | 69.53 [68.24, 70.79] | 79.28 [78.29, 80.28] | 85.05 [84.23, 85.86] | 5.445 [4.935, 5.964] | 15.15 [14.3, 16.01] | 5.399 [4.903, 5.893] | -0.3658 [-0.6368, -0.09844] |
| worst_segment_bitrate_kbps | 547.3 [541, 553.5] | 474.6 [465.5, 483.3] | 371.1 [360.2, 381.8] | 468.3 [459, 477.7] | 531.1 [524, 538.4] | 72.76 [66.67, 79.09] | 176.2 [166.5, 186] | 78.97 [72.39, 85.8] | 16.2 [13.32, 19.06] |
| worst_switch_step_rungs (lower better) | 3.325 [3.258, 3.394] | 3.978 [3.91, 4.045] | 4.481 [4.415, 4.547] | 3.769 [3.701, 3.839] | 3.999 [3.937, 4.06] | 0.653 [0.6044, 0.7005] | 1.155 [1.086, 1.223] | 0.444 [0.3982, 0.4912] | 0.674 [0.6327, 0.7166] |
| redownload_bytes (lower better) | 1.455e+05 [1.333e+05, 1.58e+05] | 2.719e+06 [2.547e+06, 2.892e+06] | 2.837e+06 [2.658e+06, 3.018e+06] | 3.748e+06 [3.564e+06, 3.934e+06] | 2.156e+06 [2.022e+06, 2.29e+06] | 2.573e+06 [2.402e+06, 2.746e+06] | 2.692e+06 [2.514e+06, 2.872e+06] | 3.602e+06 [3.419e+06, 3.787e+06] | 2.011e+06 [1.877e+06, 2.145e+06] |
| total_bytes (lower better) | 5.229e+07 [5.116e+07, 5.339e+07] | 5.291e+07 [5.174e+07, 5.407e+07] | 5.197e+07 [5.079e+07, 5.312e+07] | 5.39e+07 [5.277e+07, 5.5e+07] | 5.596e+07 [5.492e+07, 5.699e+07] | 6.182e+05 [3.49e+05, 8.831e+05] | -3.232e+05 [-6.044e+05, -5.023e+04] | 1.609e+06 [1.367e+06, 1.852e+06] | 3.671e+06 [3.375e+06, 3.981e+06] |
| ssim_db_mean | 18.88 [18.8, 18.97] | 18.5 [18.39, 18.61] | 18.34 [18.23, 18.45] | 18.53 [18.43, 18.63] | 18.88 [18.79, 18.97] | 0.3837 [0.3547, 0.4136] | 0.5449 [0.5087, 0.5823] | 0.3575 [0.3348, 0.3798] | 0.005592 [-0.0128, 0.02337] |
| ssim_db_abs_change (lower better) | 0.6895 [0.6845, 0.6947] | 0.8199 [0.812, 0.828] | 0.9094 [0.8977, 0.9213] | 0.7079 [0.7003, 0.7153] | 0.6713 [0.6638, 0.6795] | 0.1303 [0.1222, 0.1388] | 0.2198 [0.2065, 0.2331] | 0.01834 [0.01152, 0.02517] | -0.01825 [-0.02508, -0.01085] |
| puffer_objective | 18.01 [17.88, 18.13] | 17.42 [17.27, 17.56] | 17.23 [17.08, 17.38] | 16.8 [16.61, 16.99] | 15.54 [14.52, 16.32] | 0.5892 [0.5413, 0.6379] | 0.7765 [0.7191, 0.8347] | 1.206 [1.106, 1.316] | 2.473 [1.769, 3.385] |
| ssim_db_switch_part (lower better) | 0.1588 [0.156, 0.1617] | 0.2745 [0.2663, 0.2829] | 0.3852 [0.3702, 0.4002] | 0.3197 [0.3126, 0.3268] | 0.3207 [0.3114, 0.3305] | 0.1157 [0.1072, 0.1244] | 0.2264 [0.2111, 0.2418] | 0.1609 [0.1536, 0.1683] | 0.1618 [0.1524, 0.1719] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.07832 [0, 0.2935] | 1.277 [1.04, 1.514] | 0.9388 [0.7398, 1.133] | 7.074 [6.567, 7.527] | 11.6 [10.83, 12.26] | 1.198 (ub 1.387) | 0.8605 (ub 1.001) | 6.996 (ub 7.327) | 11.52 (ub 12.02) |
| stall_duration_s_p99 | 11.16 [8.112, 20.12] | 10.96 [8.126, 17.27] | 7.118 [5.264, 11.89] | 21.98 [17.62, 33.09] | 41.4 [32.77, 63.24] | -0.1974 (ub 1.895) | -4.044 (ub -1.527) | 10.81 (ub 17.08) | 30.24 (ub 40.03) |
| stall_duration_s_max | 84.34 [53.85, 84.34] | 85.29 [54.33, 85.29] | 85.29 [54.33, 85.29] | 172.1 [68.65, 172.1] | 1456 [448.8, 1456] | 0.9472 (ub 1.013) | 0.9472 (ub 1.013) | 87.79 (ub 110.5) | 1371 (ub 1371) |
| startup_time_s_p90 | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 7.208 [5.67, 9.487] | 6.086 [4.311, 7.461] | 6.086 [4.311, 7.461] | 7.208 [5.67, 9.487] | 7.208 [5.67, 9.487] | -1.122 (ub -0.01187) | -1.122 (ub -0.01187) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 21.07 [15.61, 21.07] | 18.18 [14.42, 18.18] | 18.18 [14.42, 18.18] | 21.07 [15.61, 21.07] | 21.07 [15.61, 21.07] | -2.888 (ub 0) | -2.888 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / startup_time_s / dashjs_throughput: ML advantage -0.03591, p 2.4e-05, Holm 0.0019
- pooled / startup_time_s / dashjs_bola: ML advantage -0.03591, p 2.4e-05, Holm 0.0019
(uncorrected one-sided 0.05 cells, descriptive: 5 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 306.7 [279.6, 334.6], p 0.0001 | 381.4 [349.6, 413.5], p 0.0001 | 576.4 [548.6, 604.7], p 0.0001 | 563.4 [455.6, 705.2], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 412.7 [378.8, 447.4], p 0.0001 | 533.6 [491.8, 576.5], p 0.0001 | 963.4 [926.9, 1001], p 0.0001 | 1031 [914.6, 1183], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 316.2 [287.7, 345.9], p 0.0001 | 381.7 [348.4, 415.2], p 0.0001 | 701.1 [663.1, 740.9], p 0.0001 | 936.1 [724.5, 1214], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 249.9 [226.5, 273.9], p 0.0001 | 308.7 [281.6, 335.9], p 0.0001 | 473.4 [448.4, 498.8], p 0.0001 | 489.3 [382.1, 630.4], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
