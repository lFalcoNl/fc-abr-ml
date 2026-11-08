# R19 simulator development check (r19l, none_j0, 2000 windows): PASS

Candidate R19_r19l_none_j0_halfA. 2000 windows, 1894 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 6.24. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 316.1 | 22.69 | True |
| dashjs_throughput:rebuffer_ratio | 0.001996 | 6.24 | True |
| dashjs_throughput:vmaf_mean | 2.69 | 24.38 | True |
| dashjs_bola:yin_qoe_bitrate | 390.8 | 23.96 | True |
| dashjs_bola:vmaf_mean | 4.192 | 30.53 | True |
| robustmpc:yin_qoe_bitrate | 585.8 | 41.66 | True |
| robustmpc:rebuffer_ratio | 0.01845 | 22.51 | True |
| robustmpc:vmaf_mean | 2.235 | 25.23 | True |
| fugu:yin_qoe_bitrate | 572.7 | 8.82 | True |
| fugu:rebuffer_ratio | 0.03613 | 27.61 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0006068 | 2.06 | - |
| (fugu:vmaf_mean, descriptive) | 0.3139 | 5.60 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -40.92, 95% CI [-60.32, -22.48]
- vmaf_p5 vs fugu: ML advantage -0.7284, 95% CI [-1.04, -0.424]
- total_bytes vs dashjs_bola: ML advantage -3.675e+05, 95% CI [-6.491e+05, -9.638e+04]
- ssim_db_abs_change vs fugu: ML advantage -0.01789, 95% CI [-0.02472, -0.01049]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4005 | 3689 | 316.1 | [289.4, 343.5] | 13.93 | 22.69 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.00391 | 0.005905 | 0.001996 | [0.001351, 0.002604] | 0.0003197 | 6.243 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.68 | 89.99 | 2.69 | [2.477, 2.909] | 0.1103 | 24.38 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4005 | 3614 | 390.8 | [359.2, 422.4] | 16.31 | 23.96 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.68 | 88.49 | 4.192 | [3.93, 4.465] | 0.1373 | 30.53 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4005 | 3419 | 585.8 | [558.2, 613.7] | 14.06 | 41.66 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.00391 | 0.02236 | 0.01845 | [0.01687, 0.02008] | 0.0008198 | 22.51 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.68 | 90.44 | 2.235 | [2.062, 2.407] | 0.08861 | 25.23 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4005 | 3432 | 572.7 | [464.5, 715.5] | 64.91 | 8.824 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.00391 | 0.04004 | 0.03613 | [0.03357, 0.03876] | 0.001308 | 27.61 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.00391 | 0.004516 | 0.0006068 | [1.477e-05, 0.001164] | 0.0002939 | 2.065 | 0.02310 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.68 | 92.37 | 0.3139 | [0.2029, 0.4211] | 0.05605 | 5.601 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 316.1 [289.4, 343.5] | 38.97 [13.8, 66.78] | 597.7 [557.9, 636.8] | n/a | 8.57 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001996 [0.001351, 0.002604] | 0.0002244 [0.0001049, 0.00038] | 0.003796 [0.00252, 0.005031] | n/a | 7.185 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.69 [2.477, 2.909] | 0.1359 [0.05689, 0.228] | 5.285 [4.925, 5.643] | n/a | 2.69 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 390.8 [359.2, 422.4] | 71.42 [40.61, 104.6] | 715.3 [669.7, 760.6] | n/a | 10.81 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.192 [3.93, 4.465] | 0.4435 [0.3055, 0.5962] | 8.002 [7.61, 8.393] | n/a | 4.192 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 585.8 [558.2, 613.7] | 245 [226.8, 263.9] | 932.1 [891.7, 973.1] | n/a | 17.13 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01845 [0.01687, 0.02008] | 0.0005841 [0.0003162, 0.0008997] | 0.03661 [0.0339, 0.03938] | n/a | 66.44 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.235 [2.062, 2.407] | 0.1214 [0.0792, 0.166] | 4.383 [4.1, 4.676] | n/a | 2.235 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 572.7 [464.5, 715.5] | 115.7 [100.6, 129.7] | 1037 [816.4, 1319] | n/a | 16.69 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03613 [0.03357, 0.03876] | 0.0009114 [0.000528, 0.001369] | 0.07191 [0.06804, 0.07581] | n/a | 130.1 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 1008 | 38.97 [13.8, 66.78] | 0.0002244 [0.0001049, 0.00038] | 0.1359 [0.05689, 0.228] | 71.42 [40.61, 104.6] | 0.4435 [0.3055, 0.5962] | 245 [226.8, 263.9] | 0.0005841 [0.0003162, 0.0008997] | 0.1214 [0.0792, 0.166] | 115.7 [100.6, 129.7] | 0.0009114 [0.000528, 0.001369] |
| slow | 992 | 597.7 [557.9, 636.8] | 0.003796 [0.00252, 0.005031] | 5.285 [4.925, 5.643] | 715.3 [669.7, 760.6] | 8.002 [7.61, 8.393] | 932.1 [891.7, 973.1] | 0.03661 [0.0339, 0.03938] | 4.383 [4.1, 4.676] | 1037 [816.4, 1319] | 0.07191 [0.06804, 0.07581] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4005 [3910, 4098] | 3689 [3581, 3793] | 3614 [3505, 3721] | 3419 [3311, 3526] | 3432 [3242, 3600] | 316.1 [289.4, 343.5] | 390.8 [359.2, 422.4] | 585.8 [558.2, 613.7] | 572.7 [464.5, 715.5] |
| rebuffer_ratio (lower better) | 0.00391 [0.002842, 0.005126] | 0.005905 [0.00485, 0.007101] | 0.004516 [0.00357, 0.00561] | 0.02236 [0.02046, 0.0244] | 0.04004 [0.03685, 0.04337] | 0.001996 [0.001351, 0.002604] | 0.0006068 [1.477e-05, 0.001164] | 0.01845 [0.01687, 0.02008] | 0.03613 [0.03357, 0.03876] |
| vmaf_mean | 92.68 [92.27, 93.08] | 89.99 [89.43, 90.55] | 88.49 [87.91, 89.06] | 90.44 [89.92, 90.97] | 92.37 [91.94, 92.79] | 2.69 [2.477, 2.909] | 4.192 [3.93, 4.465] | 2.235 [2.062, 2.407] | 0.3139 [0.2029, 0.4211] |
| p1203_o46 | 4.052 [4.019, 4.086] | 3.763 [3.722, 3.804] | 3.696 [3.652, 3.738] | 3.587 [3.541, 3.633] | 3.506 [3.454, 3.557] | 0.2889 [0.2689, 0.3092] | 0.3564 [0.3317, 0.3813] | 0.4652 [0.4394, 0.4914] | 0.546 [0.5142, 0.5786] |
| stall_count (lower better) | 0.42 [0.3087, 0.5418] | 0.7465 [0.6422, 0.8663] | 0.5905 [0.4926, 0.7023] | 1.821 [1.683, 1.97] | 3.784 [3.558, 4.019] | 0.3265 [0.2525, 0.3968] | 0.1705 [0.1022, 0.2327] | 1.401 [1.297, 1.507] | 3.364 [3.174, 3.56] |
| stall_duration_s (lower better) | 0.4908 [0.3344, 0.6746] | 0.6903 [0.5385, 0.868] | 0.5364 [0.3955, 0.7049] | 2.574 [2.294, 2.888] | 6.708 [4.823, 9.162] | 0.1994 [0.1249, 0.2693] | 0.04552 [-0.02496, 0.1099] | 2.083 [1.856, 2.337] | 6.218 [4.458, 8.504] |
| startup_time_s (lower better) | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6586 [0.5979, 0.7241] | 0.6586 [0.5979, 0.7241] | 0 [0, 0] | 0 [0, 0] | 0.03591 [0.01957, 0.05422] | 0.03591 [0.01957, 0.05422] |
| delivered_bitrate_kbps | 4175 [4085, 4263] | 3924 [3823, 4023] | 3862 [3760, 3963] | 3917 [3821, 4011] | 4216 [4124, 4307] | 251.4 [227.6, 276] | 313 [286.1, 340] | 258.4 [240.1, 277.3] | -40.92 [-60.32, -22.48] |
| switch_count (lower better) | 4.005 [3.831, 4.179] | 5.348 [5.104, 5.592] | 6.801 [6.466, 7.14] | 12.13 [11.78, 12.48] | 13 [12.57, 13.42] | 1.344 [1.15, 1.538] | 2.797 [2.517, 3.081] | 8.126 [7.852, 8.413] | 8.992 [8.667, 9.324] |
| switch_magnitude_rungs (lower better) | 6.728 [6.572, 6.887] | 10.02 [9.665, 10.37] | 13.34 [12.78, 13.9] | 16.5 [16.13, 16.88] | 17.7 [17.21, 18.21] | 3.291 [2.984, 3.611] | 6.612 [6.093, 7.136] | 9.777 [9.439, 10.13] | 10.98 [10.52, 11.44] |
| switch_magnitude_kbps (lower better) | 6154 [6007, 6302] | 8811 [8490, 9138] | 9967 [9577, 1.036e+04] | 1.584e+04 [1.547e+04, 1.621e+04] | 1.786e+04 [1.734e+04, 1.838e+04] | 2657 [2385, 2938] | 3812 [3477, 4163] | 9682 [9347, 1.002e+04] | 1.171e+04 [1.122e+04, 1.219e+04] |
| yin_qoe_vmaf | 88.24 [87.45, 88.98] | 84.3 [83.39, 85.17] | 81.97 [81.04, 82.86] | 80.8 [79.64, 81.93] | 74.75 [69.58, 78.81] | 3.945 [3.641, 4.261] | 6.273 [5.874, 6.683] | 7.438 [6.869, 8.048] | 13.49 [9.96, 18.09] |
| worst_stall_s (lower better) | 0.1965 [0.1491, 0.2514] | 0.3398 [0.2925, 0.39] | 0.2719 [0.2358, 0.3113] | 1.403 [1.219, 1.628] | 1.953 [1.679, 2.277] | 0.1433 [0.0896, 0.1901] | 0.07547 [0.02375, 0.1203] | 1.207 [1.038, 1.42] | 1.757 [1.502, 2.059] |
| worst_segment_vmaf | 62.82 [62.28, 63.34] | 57.29 [56.51, 58.06] | 45.01 [43.95, 46.05] | 57.61 [56.87, 58.34] | 62.04 [61.44, 62.62] | 5.53 [5.01, 6.055] | 17.81 [16.86, 18.78] | 5.212 [4.7, 5.729] | 0.7792 [0.5167, 1.037] |
| vmaf_p5 | 84.32 [83.54, 85.11] | 79.24 [78.23, 80.25] | 69.53 [68.24, 70.79] | 79.28 [78.29, 80.28] | 85.05 [84.23, 85.86] | 5.082 [4.58, 5.588] | 14.79 [13.93, 15.65] | 5.037 [4.522, 5.554] | -0.7284 [-1.04, -0.424] |
| worst_segment_bitrate_kbps | 545.5 [538.9, 551.8] | 474.6 [465.5, 483.3] | 371.1 [360.2, 381.8] | 468.3 [459, 477.7] | 531.1 [524, 538.4] | 70.94 [64.82, 77.26] | 174.4 [164.6, 184.2] | 77.14 [70.47, 83.96] | 14.38 [11.42, 17.35] |
| worst_switch_step_rungs (lower better) | 3.377 [3.304, 3.449] | 3.978 [3.91, 4.045] | 4.481 [4.415, 4.547] | 3.769 [3.701, 3.839] | 3.999 [3.937, 4.06] | 0.602 [0.5555, 0.6482] | 1.104 [1.036, 1.172] | 0.393 [0.3484, 0.4393] | 0.623 [0.5793, 0.6678] |
| redownload_bytes (lower better) | 1.131e+05 [1.016e+05, 1.253e+05] | 2.719e+06 [2.547e+06, 2.892e+06] | 2.837e+06 [2.658e+06, 3.018e+06] | 3.748e+06 [3.564e+06, 3.934e+06] | 2.156e+06 [2.022e+06, 2.29e+06] | 2.606e+06 [2.435e+06, 2.778e+06] | 2.724e+06 [2.547e+06, 2.903e+06] | 3.634e+06 [3.453e+06, 3.819e+06] | 2.043e+06 [1.911e+06, 2.176e+06] |
| total_bytes (lower better) | 5.234e+07 [5.121e+07, 5.344e+07] | 5.291e+07 [5.174e+07, 5.407e+07] | 5.197e+07 [5.079e+07, 5.312e+07] | 5.39e+07 [5.277e+07, 5.5e+07] | 5.596e+07 [5.492e+07, 5.699e+07] | 5.739e+05 [3.052e+05, 8.391e+05] | -3.675e+05 [-6.491e+05, -9.638e+04] | 1.564e+06 [1.319e+06, 1.811e+06] | 3.627e+06 [3.327e+06, 3.942e+06] |
| ssim_db_mean | 18.89 [18.8, 18.97] | 18.5 [18.39, 18.61] | 18.34 [18.23, 18.45] | 18.53 [18.43, 18.63] | 18.88 [18.79, 18.97] | 0.3861 [0.3575, 0.4155] | 0.5472 [0.5117, 0.5841] | 0.3598 [0.3375, 0.382] | 0.00792 [-0.01071, 0.02607] |
| ssim_db_abs_change (lower better) | 0.6892 [0.6841, 0.6943] | 0.8199 [0.812, 0.828] | 0.9094 [0.8977, 0.9213] | 0.7079 [0.7003, 0.7153] | 0.6713 [0.6638, 0.6795] | 0.1307 [0.1225, 0.1391] | 0.2202 [0.2068, 0.2335] | 0.01871 [0.01191, 0.02551] | -0.01789 [-0.02472, -0.01049] |
| puffer_objective | 18.02 [17.88, 18.14] | 17.42 [17.27, 17.56] | 17.23 [17.08, 17.38] | 16.8 [16.61, 16.99] | 15.54 [14.52, 16.32] | 0.5939 [0.5471, 0.6414] | 0.7812 [0.7251, 0.839] | 1.211 [1.111, 1.321] | 2.477 [1.775, 3.389] |
| ssim_db_switch_part (lower better) | 0.1585 [0.1557, 0.1614] | 0.2745 [0.2663, 0.2829] | 0.3852 [0.3702, 0.4002] | 0.3197 [0.3126, 0.3268] | 0.3207 [0.3114, 0.3305] | 0.116 [0.1076, 0.1246] | 0.2267 [0.2116, 0.2421] | 0.1612 [0.1538, 0.1686] | 0.1621 [0.1525, 0.1723] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.04925 [0, 0.1919] | 1.277 [1.04, 1.514] | 0.9388 [0.7398, 1.133] | 7.074 [6.567, 7.527] | 11.6 [10.83, 12.26] | 1.227 (ub 1.415) | 0.8896 (ub 1.024) | 7.025 (ub 7.368) | 11.55 (ub 12.07) |
| stall_duration_s_p99 | 11.03 [7.912, 20.26] | 10.96 [8.126, 17.27] | 7.118 [5.264, 11.89] | 21.98 [17.62, 33.09] | 41.4 [32.77, 63.24] | -0.0667 (ub 2.255) | -3.913 (ub -1.353) | 10.95 (ub 17.52) | 30.37 (ub 40.05) |
| stall_duration_s_max | 85.29 [54.33, 85.29] | 85.29 [54.33, 85.29] | 85.29 [54.33, 85.29] | 172.1 [68.65, 172.1] | 1456 [448.8, 1456] | 0 (ub 0) | 0 (ub 0) | 86.84 (ub 110.5) | 1370 (ub 1370) |
| startup_time_s_p90 | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.086 [4.311, 7.461] | 6.086 [4.311, 7.461] | 6.086 [4.311, 7.461] | 7.208 [5.67, 9.487] | 7.208 [5.67, 9.487] | 0 (ub 0) | 0 (ub 0) | 1.122 (ub 2.253) | 1.122 (ub 2.253) |
| startup_time_s_max | 18.18 [14.42, 18.18] | 18.18 [14.42, 18.18] | 18.18 [14.42, 18.18] | 21.07 [15.61, 21.07] | 21.07 [15.61, 21.07] | 0 (ub 0) | 0 (ub 0) | 2.888 (ub 5.807) | 2.888 (ub 5.807) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 1 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 316.1 [289.4, 343.5], p 0.0001 | 390.8 [359.2, 422.4], p 0.0001 | 585.8 [558.2, 613.7], p 0.0001 | 572.7 [464.5, 715.5], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 422.4 [389, 456.7], p 0.0001 | 543.3 [501.7, 585.5], p 0.0001 | 973 [936.8, 1010], p 0.0001 | 1041 [923.7, 1193], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 328.1 [299.8, 357.1], p 0.0001 | 393.5 [360.6, 426.3], p 0.0001 | 712.9 [674.9, 752.6], p 0.0001 | 948 [736, 1227], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 259 [236.1, 282.7], p 0.0001 | 317.8 [291, 344.8], p 0.0001 | 482.5 [457.8, 507.8], p 0.0001 | 498.4 [390.8, 639.9], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
