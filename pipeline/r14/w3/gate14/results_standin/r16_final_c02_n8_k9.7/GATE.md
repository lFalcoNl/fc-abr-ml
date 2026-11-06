# R16 SEL descriptive (r16_final_c02_n8_k9.7): FAIL

Candidate r16_final_c02_n8_k9.7. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 5.48. analysis14 gate: primary_all_rejected True, secondary_ok False (1 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 446.1 | 21.82 | True |
| dashjs_throughput:rebuffer_ratio | 0.003287 | 9.22 | True |
| dashjs_throughput:vmaf_mean | 3.144 | 19.69 | True |
| dashjs_bola:yin_qoe_bitrate | 531.5 | 22.70 | True |
| dashjs_bola:vmaf_mean | 4.979 | 25.05 | True |
| robustmpc:yin_qoe_bitrate | 653.2 | 37.70 | True |
| robustmpc:rebuffer_ratio | 0.01788 | 22.48 | True |
| robustmpc:vmaf_mean | 2.172 | 22.45 | True |
| fugu:yin_qoe_bitrate | 685.2 | 5.48 | True |
| fugu:rebuffer_ratio | 0.03715 | 21.32 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001966 | 5.74 | - |
| (fugu:vmaf_mean, descriptive) | 0.09533 | 1.48 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -34.88, 95% CI [-54.68, -15.17]
- vmaf_p5 vs fugu: ML advantage -1.183, 95% CI [-1.521, -0.8503]
- total_bytes vs dashjs_bola: ML advantage -1.23e+06, 95% CI [-1.616e+06, -8.619e+05]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4107 | 3661 | 446.1 | [406.7, 486.4] | 20.44 | 21.82 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003989 | 0.007276 | 0.003287 | [0.002586, 0.003962] | 0.0003566 | 9.218 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.51 | 90.37 | 3.144 | [2.842, 3.468] | 0.1597 | 19.69 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4107 | 3576 | 531.5 | [485.9, 578.1] | 23.41 | 22.7 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.51 | 88.53 | 4.979 | [4.596, 5.374] | 0.1987 | 25.05 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4107 | 3454 | 653.2 | [618.9, 687.6] | 17.33 | 37.7 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003989 | 0.02187 | 0.01788 | [0.01635, 0.01945] | 0.0007954 | 22.48 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.51 | 91.34 | 2.172 | [1.984, 2.363] | 0.09674 | 22.45 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4107 | 3422 | 685.2 | [477.6, 960.2] | 125.1 | 5.477 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003989 | 0.04114 | 0.03715 | [0.03381, 0.04068] | 0.001743 | 21.32 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003989 | 0.005955 | 0.001966 | [0.001282, 0.002617] | 0.0003427 | 5.737 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.51 | 93.42 | 0.09533 | [-0.03455, 0.2145] | 0.06448 | 1.479 | 0.07469 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 446.1 [406.7, 486.4] | 95.5 [53.51, 143.6] | 796.6 [744.3, 851.4] | n/a | 12.18 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.003287 [0.002586, 0.003962] | 0.0003337 [0.0001813, 0.0005129] | 0.006241 [0.004879, 0.007564] | n/a | 11.83 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.144 [2.842, 3.468] | 0.4357 [0.1692, 0.7836] | 5.853 [5.402, 6.319] | n/a | 3.144 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 531.5 [485.9, 578.1] | 134.6 [86.67, 188.5] | 928.4 [868.7, 990] | n/a | 14.86 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.979 [4.596, 5.374] | 0.8059 [0.4886, 1.19] | 9.151 [8.651, 9.668] | n/a | 4.979 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 653.2 [618.9, 687.6] | 294.6 [266, 325.1] | 1012 [966.2, 1057] | n/a | 18.91 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01788 [0.01635, 0.01945] | 0.001031 [0.0006335, 0.001479] | 0.03473 [0.03233, 0.03717] | n/a | 64.36 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.172 [1.984, 2.363] | 0.2068 [0.1395, 0.281] | 4.137 [3.849, 4.433] | n/a | 2.172 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 685.2 [477.6, 960.2] | 120.6 [106.3, 134.8] | 1250 [836.2, 1780] | n/a | 20.03 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03715 [0.03381, 0.04068] | 0.001474 [0.0009298, 0.002106] | 0.07283 [0.06773, 0.07845] | n/a | 133.7 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 95.5 [53.51, 143.6] | 0.0003337 [0.0001813, 0.0005129] | 0.4357 [0.1692, 0.7836] | 134.6 [86.67, 188.5] | 0.8059 [0.4886, 1.19] | 294.6 [266, 325.1] | 0.001031 [0.0006335, 0.001479] | 0.2068 [0.1395, 0.281] | 120.6 [106.3, 134.8] | 0.001474 [0.0009298, 0.002106] |
| slow | 600 | 796.6 [744.3, 851.4] | 0.006241 [0.004879, 0.007564] | 5.853 [5.402, 6.319] | 928.4 [868.7, 990] | 9.151 [8.651, 9.668] | 1012 [966.2, 1057] | 0.03473 [0.03233, 0.03717] | 4.137 [3.849, 4.433] | 1250 [836.2, 1780] | 0.07283 [0.06773, 0.07845] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4107 [4000, 4216] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 446.1 [406.7, 486.4] | 531.5 [485.9, 578.1] | 653.2 [618.9, 687.6] | 685.2 [477.6, 960.2] |
| rebuffer_ratio (lower better) | 0.003989 [0.00265, 0.005543] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.003287 [0.002586, 0.003962] | 0.001966 [0.001282, 0.002617] | 0.01788 [0.01635, 0.01945] | 0.03715 [0.03381, 0.04068] |
| vmaf_mean | 93.51 [93.07, 93.93] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 3.144 [2.842, 3.468] | 4.979 [4.596, 5.374] | 2.172 [1.984, 2.363] | 0.09533 [-0.03455, 0.2145] |
| p1203_o46 | 4.106 [4.069, 4.142] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.3794 [0.3511, 0.4078] | 0.45 [0.4168, 0.4829] | 0.5025 [0.4711, 0.5341] | 0.592 [0.553, 0.6309] |
| stall_count (lower better) | 0.3933 [0.27, 0.5429] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.5858 [0.5067, 0.6646] | 0.395 [0.3325, 0.4558] | 1.438 [1.324, 1.554] | 3.557 [3.317, 3.797] |
| stall_duration_s (lower better) | 0.4934 [0.3082, 0.716] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.3396 [0.2538, 0.4199] | 0.192 [0.1056, 0.2718] | 1.934 [1.758, 2.113] | 7.822 [4.349, 12.48] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4295 [4195, 4395] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 361.9 [326.8, 397.7] | 432.2 [393.8, 471.5] | 327.3 [303.1, 351.5] | -34.88 [-54.68, -15.17] |
| switch_count (lower better) | 4.554 [4.32, 4.79] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 1.61 [1.367, 1.847] | 3.27 [2.923, 3.608] | 8.051 [7.735, 8.367] | 8.535 [8.168, 8.898] |
| switch_magnitude_rungs (lower better) | 7.328 [7.108, 7.553] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 4.423 [4.002, 4.841] | 8.133 [7.446, 8.807] | 10.08 [9.681, 10.49] | 10.85 [10.3, 11.41] |
| switch_magnitude_kbps (lower better) | 6939 [6743, 7139] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 3386 [3017, 3753] | 4632 [4187, 5079] | 1.023e+04 [9813, 1.065e+04] | 1.24e+04 [1.179e+04, 1.302e+04] |
| yin_qoe_vmaf | 89.11 [88.13, 89.99] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 4.848 [4.414, 5.3] | 7.643 [7.075, 8.231] | 6.951 [6.434, 7.472] | 16.2 [9.296, 25.42] |
| worst_stall_s (lower better) | 0.188 [0.1405, 0.2404] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.2402 [0.1979, 0.2838] | 0.1987 [0.1515, 0.2461] | 1.176 [1.064, 1.29] | 1.813 [1.483, 2.216] |
| worst_segment_vmaf | 63.92 [63.35, 64.46] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 7.752 [6.957, 8.548] | 20.15 [18.91, 21.39] | 6.206 [5.557, 6.87] | 0.7639 [0.5127, 1.021] |
| vmaf_p5 | 85.42 [84.56, 86.25] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 6.94 [6.148, 7.749] | 17.48 [16.31, 18.62] | 5.262 [4.652, 5.9] | -1.183 [-1.521, -0.8503] |
| worst_segment_bitrate_kbps | 560.2 [553.4, 566.9] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 99.77 [90.53, 108.9] | 204.7 [192.1, 217.2] | 93.75 [84.86, 102.8] | 11.97 [8.894, 15.14] |
| worst_switch_step_rungs (lower better) | 3.361 [3.278, 3.442] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 0.7733 [0.7104, 0.8354] | 1.293 [1.204, 1.381] | 0.4908 [0.4333, 0.5487] | 0.7308 [0.675, 0.7883] |
| redownload_bytes (lower better) | 2.892e+05 [2.752e+05, 3.036e+05] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | 2.993e+06 [2.758e+06, 3.229e+06] | 3.195e+06 [2.947e+06, 3.442e+06] | 3.99e+06 [3.747e+06, 4.239e+06] | 2.065e+06 [1.898e+06, 2.232e+06] |
| total_bytes (lower better) | 5.404e+07 [5.278e+07, 5.53e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | -1.909e+05 [-5.536e+05, 1.562e+05] | -1.23e+06 [-1.616e+06, -8.619e+05] | 1.176e+06 [9.007e+05, 1.449e+06] | 3.642e+06 [3.297e+06, 4e+06] |
| ssim_db_mean | 19.03 [18.94, 19.12] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.4854 [0.4421, 0.5309] | 0.6812 [0.6277, 0.7368] | 0.3908 [0.3641, 0.4175] | -0.01431 [-0.0358, 0.006222] |
| ssim_db_abs_change (lower better) | 0.6803 [0.6742, 0.6867] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1638 [0.1517, 0.1758] | 0.2648 [0.2464, 0.2832] | 0.03089 [0.02235, 0.03956] | -0.005326 [-0.01429, 0.004193] |
| puffer_objective | 18.17 [18.01, 18.31] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.7817 [0.7143, 0.85] | 1.018 [0.9369, 1.1] | 1.195 [1.103, 1.287] | 3.109 [1.725, 4.962] |
| ssim_db_switch_part (lower better) | 0.1657 [0.162, 0.1696] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.1521 [0.1401, 0.164] | 0.2733 [0.2528, 0.2935] | 0.1665 [0.1576, 0.1753] | 0.1637 [0.152, 0.1756] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.2822 [0.1057, 0.4138] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.549 (ub 1.845) | 1.073 (ub 1.236) | 6.197 (ub 6.603) | 11.35 (ub 12.32) |
| stall_duration_s_p99 | 11.06 [5.164, 33.68] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | -0.03698 (ub 3.92) | -4.389 (ub 0.8149) | 4.951 (ub 14.63) | 25.54 (ub 41.97) |
| stall_duration_s_max | 65.21 [34.51, 65.21] | 77.32 [39.91, 77.32] | 75.79 [39.9, 75.79] | 62.2 [36.46, 62.2] | 1729 [287.5, 1729] | 12.11 (ub 12.11) | 10.58 (ub 10.58) | -3.008 (ub -0.2914) | 1663 (ub 1684) |
| startup_time_s_p90 | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 0 (ub 0.0147) | 0 (ub 0.0147) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.138 [4.553, 10.53] | 5.69 [4.405, 7.137] | 5.69 [4.405, 7.137] | 6.138 [4.553, 10.53] | 6.138 [4.553, 10.53] | -0.4478 (ub 0.5756) | -0.4478 (ub 0.5756) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.89 [12.93, 22.89] | 14.91 [8.692, 14.91] | 14.91 [8.692, 14.91] | 22.89 [12.93, 22.89] | 22.89 [12.93, 22.89] | -7.978 (ub 0) | -7.978 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 1)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / total_bytes / dashjs_bola: ML advantage -1.23e+06, p 9e-11, Holm 7.2e-09
(uncorrected one-sided 0.05 cells, descriptive: 3 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 2 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 446.1 [406.7, 486.4], p 0.0001 | 531.5 [485.9, 578.1], p 0.0001 | 653.2 [618.9, 687.6], p 0.0001 | 685.2 [477.6, 960.2], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 581.5 [532, 631.2], p 0.0001 | 716.8 [657.3, 776.2], p 0.0001 | 1062 [1016, 1109], p 0.0001 | 1181 [966.4, 1466], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 464.1 [422, 506.5], p 0.0001 | 540.7 [493.1, 589.1], p 0.0001 | 769.2 [727.4, 811.2], p 0.0001 | 1155 [737.9, 1707], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 372.9 [338.8, 407.9], p 0.0001 | 440.7 [401.4, 480.4], p 0.0001 | 544.3 [513.8, 574.6], p 0.0001 | 607 [398.7, 881.4], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
