# R16 SEL descriptive (r16_final_c09_R15_bm0.3): PASS

Candidate r16_final_c09_R15_bm0.3. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.78. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 360.1 | 18.44 | True |
| dashjs_throughput:rebuffer_ratio | 0.003359 | 9.81 | True |
| dashjs_throughput:vmaf_mean | 2.972 | 18.70 | True |
| dashjs_bola:yin_qoe_bitrate | 445.6 | 20.07 | True |
| dashjs_bola:vmaf_mean | 4.806 | 24.33 | True |
| robustmpc:yin_qoe_bitrate | 567.2 | 35.43 | True |
| robustmpc:rebuffer_ratio | 0.01795 | 22.89 | True |
| robustmpc:vmaf_mean | 1.999 | 20.86 | True |
| fugu:yin_qoe_bitrate | 599.3 | 4.78 | True |
| fugu:rebuffer_ratio | 0.03722 | 21.33 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.002038 | 6.20 | - |
| (fugu:vmaf_mean, descriptive) | -0.07725 | -1.20 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -129.9, 95% CI [-153.2, -107.5]
- vmaf_p5 vs fugu: ML advantage -2.113, 95% CI [-2.489, -1.745]
- ssim_db_mean vs fugu: ML advantage -0.08806, 95% CI [-0.1109, -0.0659]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4021 | 3661 | 360.1 | [322.4, 398.5] | 19.54 | 18.44 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003917 | 0.007276 | 0.003359 | [0.002676, 0.004023] | 0.0003425 | 9.808 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.34 | 90.37 | 2.972 | [2.671, 3.295] | 0.1589 | 18.7 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4021 | 3576 | 445.6 | [402.8, 489.3] | 22.2 | 20.07 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.34 | 88.53 | 4.806 | [4.423, 5.197] | 0.1976 | 24.33 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4021 | 3454 | 567.2 | [535.6, 598.7] | 16.01 | 35.43 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003917 | 0.02187 | 0.01795 | [0.01643, 0.0195] | 0.0007841 | 22.89 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.34 | 91.34 | 1.999 | [1.813, 2.188] | 0.09586 | 20.86 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4021 | 3422 | 599.3 | [390.7, 874.3] | 125.4 | 4.779 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003917 | 0.04114 | 0.03722 | [0.03388, 0.04075] | 0.001745 | 21.33 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003917 | 0.005955 | 0.002038 | [0.001393, 0.002662] | 0.0003289 | 6.196 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.34 | 93.42 | -0.07725 | [-0.2091, 0.04268] | 0.06442 | -1.199 | 0.88851 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 360.1 [322.4, 398.5] | 38.72 [-1.91, 85.42] | 681.6 [630.3, 734.5] | n/a | 9.837 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.003359 [0.002676, 0.004023] | 0.0003419 [0.0001728, 0.0005447] | 0.006376 [0.005096, 0.007643] | n/a | 12.09 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.972 [2.671, 3.295] | 0.3456 [0.07875, 0.6902] | 5.598 [5.144, 6.065] | n/a | 2.972 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 445.6 [402.8, 489.3] | 77.79 [32.12, 129.6] | 813.3 [756.2, 872.4] | n/a | 12.46 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.806 [4.423, 5.197] | 0.7158 [0.4021, 1.1] | 8.896 [8.396, 9.414] | n/a | 4.806 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 567.2 [535.6, 598.7] | 237.8 [211.5, 265.7] | 896.6 [853.9, 939] | n/a | 16.42 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01795 [0.01643, 0.0195] | 0.001039 [0.0006402, 0.001489] | 0.03486 [0.03253, 0.03724] | n/a | 64.62 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.999 [1.813, 2.188] | 0.1168 [0.05208, 0.1891] | 3.882 [3.591, 4.18] | n/a | 1.999 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 599.3 [390.7, 874.3] | 63.8 [45.33, 81.71] | 1135 [717.9, 1669] | n/a | 17.51 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03722 [0.03388, 0.04075] | 0.001483 [0.0009375, 0.002113] | 0.07296 [0.06786, 0.07858] | n/a | 134 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 38.72 [-1.91, 85.42] | 0.0003419 [0.0001728, 0.0005447] | 0.3456 [0.07875, 0.6902] | 77.79 [32.12, 129.6] | 0.7158 [0.4021, 1.1] | 237.8 [211.5, 265.7] | 0.001039 [0.0006402, 0.001489] | 0.1168 [0.05208, 0.1891] | 63.8 [45.33, 81.71] | 0.001483 [0.0009375, 0.002113] |
| slow | 600 | 681.6 [630.3, 734.5] | 0.006376 [0.005096, 0.007643] | 5.598 [5.144, 6.065] | 813.3 [756.2, 872.4] | 8.896 [8.396, 9.414] | 896.6 [853.9, 939] | 0.03486 [0.03253, 0.03724] | 3.882 [3.591, 4.18] | 1135 [717.9, 1669] | 0.07296 [0.06786, 0.07858] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4021 [3914, 4130] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 360.1 [322.4, 398.5] | 445.6 [402.8, 489.3] | 567.2 [535.6, 598.7] | 599.3 [390.7, 874.3] |
| rebuffer_ratio (lower better) | 0.003917 [0.002623, 0.005424] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.003359 [0.002676, 0.004023] | 0.002038 [0.001393, 0.002662] | 0.01795 [0.01643, 0.0195] | 0.03722 [0.03388, 0.04075] |
| vmaf_mean | 93.34 [92.9, 93.76] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 2.972 [2.671, 3.295] | 4.806 [4.423, 5.197] | 1.999 [1.813, 2.188] | -0.07725 [-0.2091, 0.04268] |
| p1203_o46 | 4.098 [4.062, 4.133] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.3719 [0.3437, 0.4003] | 0.4425 [0.4091, 0.4757] | 0.4951 [0.4639, 0.5268] | 0.5845 [0.5458, 0.6231] |
| stall_count (lower better) | 0.3725 [0.2521, 0.5221] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.6067 [0.5292, 0.6842] | 0.4158 [0.3558, 0.4746] | 1.459 [1.345, 1.573] | 3.578 [3.335, 3.818] |
| stall_duration_s (lower better) | 0.4813 [0.3013, 0.6974] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.3517 [0.2746, 0.4278] | 0.2042 [0.1264, 0.2782] | 1.947 [1.775, 2.124] | 7.835 [4.367, 12.49] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4199 [4099, 4300] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 266.8 [232.9, 301.5] | 337.1 [300.6, 374.8] | 232.2 [209.6, 255.1] | -129.9 [-153.2, -107.5] |
| switch_count (lower better) | 4.416 [4.2, 4.637] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 1.748 [1.494, 2.003] | 3.408 [3.038, 3.764] | 8.189 [7.857, 8.519] | 8.673 [8.279, 9.06] |
| switch_magnitude_rungs (lower better) | 7.017 [6.813, 7.224] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 4.735 [4.298, 5.175] | 8.445 [7.729, 9.139] | 10.39 [9.975, 10.82] | 11.16 [10.59, 11.73] |
| switch_magnitude_kbps (lower better) | 6497 [6323, 6676] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 3827 [3436, 4223] | 5074 [4602, 5548] | 1.067e+04 [1.024e+04, 1.111e+04] | 1.284e+04 [1.22e+04, 1.349e+04] |
| yin_qoe_vmaf | 88.95 [87.98, 89.83] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 4.691 [4.263, 5.142] | 7.487 [6.921, 8.081] | 6.794 [6.284, 7.308] | 16.05 [9.144, 25.29] |
| worst_stall_s (lower better) | 0.1913 [0.1457, 0.2423] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.2369 [0.19, 0.2846] | 0.1954 [0.1478, 0.2443] | 1.172 [1.063, 1.287] | 1.81 [1.482, 2.213] |
| worst_segment_vmaf | 63.84 [63.24, 64.38] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 7.664 [6.867, 8.455] | 20.06 [18.81, 21.3] | 6.117 [5.476, 6.781] | 0.6754 [0.4222, 0.933] |
| vmaf_p5 | 84.49 [83.61, 85.34] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 6.01 [5.188, 6.834] | 16.54 [15.39, 17.69] | 4.332 [3.7, 4.983] | -2.113 [-2.489, -1.745] |
| worst_segment_bitrate_kbps | 559.9 [553, 566.6] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 99.45 [90.22, 108.6] | 204.4 [191.7, 217] | 93.44 [84.45, 102.5] | 11.65 [8.397, 15.01] |
| worst_switch_step_rungs (lower better) | 3.212 [3.137, 3.287] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 0.9225 [0.86, 0.9846] | 1.442 [1.357, 1.528] | 0.64 [0.5829, 0.6996] | 0.88 [0.8225, 0.9387] |
| redownload_bytes (lower better) | 3.485e+05 [3.282e+05, 3.703e+05] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | 2.934e+06 [2.692e+06, 3.173e+06] | 3.136e+06 [2.884e+06, 3.386e+06] | 3.93e+06 [3.688e+06, 4.183e+06] | 2.006e+06 [1.836e+06, 2.175e+06] |
| total_bytes (lower better) | 5.294e+07 [5.169e+07, 5.421e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | 9.022e+05 [5.107e+05, 1.279e+06] | -1.37e+05 [-5.38e+05, 2.445e+05] | 2.27e+06 [1.952e+06, 2.597e+06] | 4.735e+06 [4.336e+06, 5.142e+06] |
| ssim_db_mean | 18.96 [18.86, 19.05] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.4116 [0.3676, 0.4577] | 0.6075 [0.5547, 0.663] | 0.317 [0.2903, 0.3434] | -0.08806 [-0.1109, -0.0659] |
| ssim_db_abs_change (lower better) | 0.6783 [0.6721, 0.6848] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1657 [0.1536, 0.1777] | 0.2668 [0.2479, 0.2854] | 0.03283 [0.02409, 0.04159] | -0.003391 [-0.01242, 0.006012] |
| puffer_objective | 18.1 [17.95, 18.24] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.7147 [0.6499, 0.7824] | 0.9506 [0.8724, 1.032] | 1.128 [1.038, 1.219] | 3.042 [1.659, 4.898] |
| ssim_db_switch_part (lower better) | 0.1585 [0.1548, 0.1623] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.1593 [0.147, 0.1714] | 0.2806 [0.2597, 0.3012] | 0.1737 [0.1646, 0.1826] | 0.1709 [0.1591, 0.183] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1891 [0.0397, 0.5608] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.642 (ub 1.895) | 1.166 (ub 1.296) | 6.29 (ub 6.658) | 11.44 (ub 12.32) |
| stall_duration_s_p99 | 9.291 [5.097, 27.54] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | 1.732 (ub 4.726) | -2.62 (ub 0.9993) | 6.72 (ub 16.59) | 27.3 (ub 42.63) |
| stall_duration_s_max | 65.21 [34.51, 65.21] | 77.32 [39.91, 77.32] | 75.79 [39.9, 75.79] | 62.2 [36.46, 62.2] | 1729 [287.5, 1729] | 12.11 (ub 12.11) | 10.58 (ub 10.58) | -3.008 (ub -0.2914) | 1663 (ub 1684) |
| startup_time_s_p90 | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 0 (ub 0.0147) | 0 (ub 0.0147) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.138 [4.553, 10.53] | 5.69 [4.405, 7.137] | 5.69 [4.405, 7.137] | 6.138 [4.553, 10.53] | 6.138 [4.553, 10.53] | -0.4478 (ub 0.5756) | -0.4478 (ub 0.5756) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.89 [12.93, 22.89] | 14.91 [8.692, 14.91] | 14.91 [8.692, 14.91] | 22.89 [12.93, 22.89] | 22.89 [12.93, 22.89] | -7.978 (ub 0) | -7.978 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 360.1 [322.4, 398.5], p 0.0001 | 445.6 [402.8, 489.3], p 0.0001 | 567.2 [535.6, 598.7], p 0.0001 | 599.3 [390.7, 874.3], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 513.2 [466, 561.6], p 0.0001 | 648.5 [591.7, 706.2], p 0.0001 | 994.1 [950.8, 1038], p 0.0001 | 1113 [897.3, 1398], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 378.9 [339.4, 419.3], p 0.0001 | 455.5 [410.8, 501.1], p 0.0001 | 684 [645, 723], p 0.0001 | 1069 [654.3, 1621], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 295.3 [263, 328.2], p 0.0001 | 363.2 [326.9, 400.7], p 0.0001 | 466.7 [438.8, 494.7], p 0.0001 | 529.4 [321.1, 804.3], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
