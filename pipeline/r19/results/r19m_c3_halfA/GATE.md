# R19 simulator development check (r19m_c3, none_j0, 2000 windows): FAIL

Candidate R19_r19m_c3_none_j0_halfA. 2000 windows, 1894 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 5.88. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 316.3 | 22.58 | True |
| dashjs_throughput:rebuffer_ratio | 0.001931 | 5.88 | True |
| dashjs_throughput:vmaf_mean | 2.783 | 24.61 | True |
| dashjs_bola:yin_qoe_bitrate | 391 | 23.87 | True |
| dashjs_bola:vmaf_mean | 4.286 | 30.75 | True |
| robustmpc:yin_qoe_bitrate | 586 | 41.67 | True |
| robustmpc:rebuffer_ratio | 0.01839 | 22.37 | True |
| robustmpc:vmaf_mean | 2.329 | 25.69 | True |
| fugu:yin_qoe_bitrate | 572.9 | 8.86 | True |
| fugu:rebuffer_ratio | 0.03606 | 27.57 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0005422 | 1.76 | - |
| (fugu:vmaf_mean, descriptive) | 0.4077 | 7.44 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -38.13, 95% CI [-57.5, -19.93]
- vmaf_p5 vs fugu: ML advantage -0.2889, 95% CI [-0.5572, -0.0222]
- total_bytes vs dashjs_bola: ML advantage -3.967e+05, 95% CI [-6.79e+05, -1.233e+05]
- ssim_db_abs_change vs fugu: ML advantage -0.01781, 95% CI [-0.02462, -0.01042]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4005 | 3689 | 316.3 | [289.4, 343.9] | 14 | 22.58 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003974 | 0.005905 | 0.001931 | [0.001266, 0.002558] | 0.0003287 | 5.875 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.77 | 89.99 | 2.783 | [2.566, 3.008] | 0.1131 | 24.61 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4005 | 3614 | 391 | [359.1, 422.8] | 16.38 | 23.87 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.77 | 88.49 | 4.286 | [4.02, 4.56] | 0.1394 | 30.75 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4005 | 3419 | 586 | [558.4, 614] | 14.06 | 41.67 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003974 | 0.02236 | 0.01839 | [0.0168, 0.02002] | 0.0008222 | 22.37 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.77 | 90.44 | 2.329 | [2.152, 2.507] | 0.09068 | 25.69 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4005 | 3432 | 572.9 | [465.2, 714.8] | 64.64 | 8.863 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003974 | 0.04004 | 0.03606 | [0.03351, 0.03869] | 0.001308 | 27.57 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003974 | 0.004516 | 0.0005422 | [-7.86e-05, 0.00112] | 0.0003082 | 1.759 | 0.04370 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.77 | 92.37 | 0.4077 | [0.3005, 0.5133] | 0.05483 | 7.436 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 316.3 [289.4, 343.9] | 39.93 [14.28, 68.2] | 597.1 [557.1, 635.8] | n/a | 8.575 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001931 [0.001266, 0.002558] | 0.0002244 [0.0001049, 0.00038] | 0.003665 [0.002343, 0.004922] | n/a | 6.952 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.783 [2.566, 3.008] | 0.1449 [0.05851, 0.2516] | 5.465 [5.098, 5.834] | n/a | 2.783 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 391 [359.1, 422.8] | 72.38 [41.01, 106.3] | 714.7 [669.3, 759.8] | n/a | 10.82 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.286 [4.02, 4.56] | 0.4526 [0.3084, 0.6126] | 8.182 [7.782, 8.573] | n/a | 4.286 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 586 [558.4, 614] | 245.9 [227.9, 264.8] | 931.5 [891, 972.8] | n/a | 17.14 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01839 [0.0168, 0.02002] | 0.0005841 [0.0003162, 0.0008997] | 0.03648 [0.03373, 0.03933] | n/a | 66.21 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.329 [2.152, 2.507] | 0.1305 [0.09306, 0.1733] | 4.563 [4.273, 4.861] | n/a | 2.329 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 572.9 [465.2, 714.8] | 116.6 [101.7, 130.5] | 1037 [816.9, 1317] | n/a | 16.69 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03606 [0.03351, 0.03869] | 0.0009114 [0.000528, 0.001369] | 0.07178 [0.06791, 0.07569] | n/a | 129.8 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 1008 | 39.93 [14.28, 68.2] | 0.0002244 [0.0001049, 0.00038] | 0.1449 [0.05851, 0.2516] | 72.38 [41.01, 106.3] | 0.4526 [0.3084, 0.6126] | 245.9 [227.9, 264.8] | 0.0005841 [0.0003162, 0.0008997] | 0.1305 [0.09306, 0.1733] | 116.6 [101.7, 130.5] | 0.0009114 [0.000528, 0.001369] |
| slow | 992 | 597.1 [557.1, 635.8] | 0.003665 [0.002343, 0.004922] | 5.465 [5.098, 5.834] | 714.7 [669.3, 759.8] | 8.182 [7.782, 8.573] | 931.5 [891, 972.8] | 0.03648 [0.03373, 0.03933] | 4.563 [4.273, 4.861] | 1037 [816.9, 1317] | 0.07178 [0.06791, 0.07569] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4005 [3910, 4098] | 3689 [3581, 3793] | 3614 [3505, 3721] | 3419 [3311, 3526] | 3432 [3242, 3600] | 316.3 [289.4, 343.9] | 391 [359.1, 422.8] | 586 [558.4, 614] | 572.9 [465.2, 714.8] |
| rebuffer_ratio (lower better) | 0.003974 [0.002903, 0.005184] | 0.005905 [0.00485, 0.007101] | 0.004516 [0.00357, 0.00561] | 0.02236 [0.02046, 0.0244] | 0.04004 [0.03685, 0.04337] | 0.001931 [0.001266, 0.002558] | 0.0005422 [-7.86e-05, 0.00112] | 0.01839 [0.0168, 0.02002] | 0.03606 [0.03351, 0.03869] |
| vmaf_mean | 92.77 [92.38, 93.16] | 89.99 [89.43, 90.55] | 88.49 [87.91, 89.06] | 90.44 [89.92, 90.97] | 92.37 [91.94, 92.79] | 2.783 [2.566, 3.008] | 4.286 [4.02, 4.56] | 2.329 [2.152, 2.507] | 0.4077 [0.3005, 0.5133] |
| p1203_o46 | 4.053 [4.02, 4.087] | 3.763 [3.722, 3.804] | 3.696 [3.652, 3.738] | 3.587 [3.541, 3.633] | 3.506 [3.454, 3.557] | 0.2899 [0.2697, 0.3104] | 0.3574 [0.3326, 0.3824] | 0.4662 [0.4403, 0.4926] | 0.547 [0.5151, 0.5797] |
| stall_count (lower better) | 0.452 [0.3352, 0.5835] | 0.7465 [0.6422, 0.8663] | 0.5905 [0.4926, 0.7023] | 1.821 [1.683, 1.97] | 3.784 [3.558, 4.019] | 0.2945 [0.2025, 0.3761] | 0.1385 [0.05173, 0.2122] | 1.369 [1.257, 1.481] | 3.332 [3.141, 3.529] |
| stall_duration_s (lower better) | 0.4967 [0.3407, 0.6782] | 0.6903 [0.5385, 0.868] | 0.5364 [0.3955, 0.7049] | 2.574 [2.294, 2.888] | 6.708 [4.823, 9.162] | 0.1936 [0.1167, 0.2655] | 0.0397 [-0.03352, 0.1069] | 2.077 [1.85, 2.335] | 6.212 [4.448, 8.496] |
| startup_time_s (lower better) | 0.6586 [0.5979, 0.7241] | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6586 [0.5979, 0.7241] | 0.6586 [0.5979, 0.7241] | -0.03591 [-0.05422, -0.01957] | -0.03591 [-0.05422, -0.01957] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4178 [4088, 4266] | 3924 [3823, 4023] | 3862 [3760, 3963] | 3917 [3821, 4011] | 4216 [4124, 4307] | 254.2 [230.6, 278.5] | 315.8 [288.8, 343] | 261.2 [242.8, 279.7] | -38.13 [-57.5, -19.93] |
| switch_count (lower better) | 4.045 [3.868, 4.223] | 5.348 [5.104, 5.592] | 6.801 [6.466, 7.14] | 12.13 [11.78, 12.48] | 13 [12.57, 13.42] | 1.303 [1.104, 1.5] | 2.756 [2.473, 3.044] | 8.085 [7.808, 8.37] | 8.951 [8.625, 9.279] |
| switch_magnitude_rungs (lower better) | 6.78 [6.622, 6.941] | 10.02 [9.665, 10.37] | 13.34 [12.78, 13.9] | 16.5 [16.13, 16.88] | 17.7 [17.21, 18.21] | 3.239 [2.926, 3.563] | 6.559 [6.035, 7.085] | 9.725 [9.384, 10.07] | 10.92 [10.47, 11.38] |
| switch_magnitude_kbps (lower better) | 6168 [6023, 6314] | 8811 [8490, 9138] | 9967 [9577, 1.036e+04] | 1.584e+04 [1.547e+04, 1.621e+04] | 1.786e+04 [1.734e+04, 1.838e+04] | 2644 [2372, 2926] | 3799 [3461, 4150] | 9668 [9333, 1.001e+04] | 1.169e+04 [1.121e+04, 1.218e+04] |
| yin_qoe_vmaf | 88.23 [87.43, 88.98] | 84.3 [83.39, 85.17] | 81.97 [81.04, 82.86] | 80.8 [79.64, 81.93] | 74.75 [69.58, 78.81] | 3.934 [3.625, 4.256] | 6.263 [5.857, 6.678] | 7.427 [6.862, 8.039] | 13.48 [9.953, 18.06] |
| worst_stall_s (lower better) | 0.1996 [0.1521, 0.2549] | 0.3398 [0.2925, 0.39] | 0.2719 [0.2358, 0.3113] | 1.403 [1.219, 1.628] | 1.953 [1.679, 2.277] | 0.1402 [0.08708, 0.1865] | 0.07233 [0.01947, 0.1183] | 1.204 [1.034, 1.42] | 1.754 [1.496, 2.058] |
| worst_segment_vmaf | 63.12 [62.63, 63.6] | 57.29 [56.51, 58.06] | 45.01 [43.95, 46.05] | 57.61 [56.87, 58.34] | 62.04 [61.44, 62.62] | 5.831 [5.307, 6.358] | 18.11 [17.15, 19.06] | 5.513 [5.011, 6.016] | 1.08 [0.8333, 1.33] |
| vmaf_p5 | 84.76 [84.02, 85.5] | 79.24 [78.23, 80.25] | 69.53 [68.24, 70.79] | 79.28 [78.29, 80.28] | 85.05 [84.23, 85.86] | 5.522 [5.015, 6.04] | 15.23 [14.37, 16.09] | 5.476 [4.978, 5.968] | -0.2889 [-0.5572, -0.0222] |
| worst_segment_bitrate_kbps | 547.3 [541, 553.5] | 474.6 [465.5, 483.3] | 371.1 [360.2, 381.8] | 468.3 [459, 477.7] | 531.1 [524, 538.4] | 72.76 [66.67, 79.09] | 176.2 [166.5, 186] | 78.97 [72.39, 85.8] | 16.2 [13.32, 19.06] |
| worst_switch_step_rungs (lower better) | 3.389 [3.317, 3.459] | 3.978 [3.91, 4.045] | 4.481 [4.415, 4.547] | 3.769 [3.701, 3.839] | 3.999 [3.937, 4.06] | 0.59 [0.5421, 0.6373] | 1.092 [1.023, 1.161] | 0.381 [0.3363, 0.4274] | 0.611 [0.5693, 0.6537] |
| redownload_bytes (lower better) | 1.078e+05 [9.751e+04, 1.184e+05] | 2.719e+06 [2.547e+06, 2.892e+06] | 2.837e+06 [2.658e+06, 3.018e+06] | 3.748e+06 [3.564e+06, 3.934e+06] | 2.156e+06 [2.022e+06, 2.29e+06] | 2.611e+06 [2.44e+06, 2.783e+06] | 2.729e+06 [2.553e+06, 2.908e+06] | 3.64e+06 [3.458e+06, 3.824e+06] | 2.049e+06 [1.916e+06, 2.181e+06] |
| total_bytes (lower better) | 5.236e+07 [5.123e+07, 5.347e+07] | 5.291e+07 [5.174e+07, 5.407e+07] | 5.197e+07 [5.079e+07, 5.312e+07] | 5.39e+07 [5.277e+07, 5.5e+07] | 5.596e+07 [5.492e+07, 5.699e+07] | 5.447e+05 [2.769e+05, 8.097e+05] | -3.967e+05 [-6.79e+05, -1.233e+05] | 1.535e+06 [1.294e+06, 1.783e+06] | 3.597e+06 [3.301e+06, 3.908e+06] |
| ssim_db_mean | 18.9 [18.81, 18.98] | 18.5 [18.39, 18.61] | 18.34 [18.23, 18.45] | 18.53 [18.43, 18.63] | 18.88 [18.79, 18.97] | 0.3944 [0.3655, 0.424] | 0.5556 [0.5199, 0.5928] | 0.3682 [0.3458, 0.39] | 0.0163 [-0.002063, 0.034] |
| ssim_db_abs_change (lower better) | 0.6891 [0.684, 0.6942] | 0.8199 [0.812, 0.828] | 0.9094 [0.8977, 0.9213] | 0.7079 [0.7003, 0.7153] | 0.6713 [0.6638, 0.6795] | 0.1308 [0.1226, 0.1392] | 0.2203 [0.2069, 0.2336] | 0.01878 [0.01199, 0.02557] | -0.01781 [-0.02462, -0.01042] |
| puffer_objective | 18.02 [17.89, 18.15] | 17.42 [17.27, 17.56] | 17.23 [17.08, 17.38] | 16.8 [16.61, 16.99] | 15.54 [14.52, 16.32] | 0.6001 [0.5529, 0.6488] | 0.7873 [0.7302, 0.8451] | 1.217 [1.117, 1.327] | 2.484 [1.779, 3.397] |
| ssim_db_switch_part (lower better) | 0.1594 [0.1565, 0.1623] | 0.2745 [0.2663, 0.2829] | 0.3852 [0.3702, 0.4002] | 0.3197 [0.3126, 0.3268] | 0.3207 [0.3114, 0.3305] | 0.1151 [0.1067, 0.1238] | 0.2258 [0.2106, 0.2412] | 0.1603 [0.153, 0.1677] | 0.1613 [0.1518, 0.1713] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.09758 [0, 0.3113] | 1.277 [1.04, 1.514] | 0.9388 [0.7398, 1.133] | 7.074 [6.567, 7.527] | 11.6 [10.83, 12.26] | 1.179 (ub 1.377) | 0.8412 (ub 0.992) | 6.977 (ub 7.319) | 11.5 (ub 12.02) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 316.3 [289.4, 343.9], p 0.0001 | 391 [359.1, 422.8], p 0.0001 | 586 [558.4, 614], p 0.0001 | 572.9 [465.2, 714.8], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 422 [388.2, 456.6], p 0.0001 | 542.9 [501.3, 585.7], p 0.0001 | 972.7 [936.7, 1010], p 0.0001 | 1041 [924.3, 1192], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 325.8 [297.3, 354.9], p 0.0001 | 391.2 [358, 424.5], p 0.0001 | 710.6 [672.8, 750.2], p 0.0001 | 945.6 [733.7, 1224], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 258.7 [235.4, 282.4], p 0.0001 | 317.4 [290.4, 344.5], p 0.0001 | 482.1 [457.4, 507.5], p 0.0001 | 498.1 [390.9, 639.3], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
