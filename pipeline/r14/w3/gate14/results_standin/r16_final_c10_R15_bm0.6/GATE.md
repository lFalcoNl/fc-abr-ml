# R16 SEL descriptive (r16_final_c10_R15_bm0.6): PASS

Candidate r16_final_c10_R15_bm0.6. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.70. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 350.2 | 18.37 | True |
| dashjs_throughput:rebuffer_ratio | 0.003184 | 9.31 | True |
| dashjs_throughput:vmaf_mean | 2.924 | 18.65 | True |
| dashjs_bola:yin_qoe_bitrate | 435.6 | 20.03 | True |
| dashjs_bola:vmaf_mean | 4.758 | 24.31 | True |
| robustmpc:yin_qoe_bitrate | 557.3 | 35.46 | True |
| robustmpc:rebuffer_ratio | 0.01778 | 22.65 | True |
| robustmpc:vmaf_mean | 1.951 | 20.79 | True |
| fugu:yin_qoe_bitrate | 589.4 | 4.70 | True |
| fugu:rebuffer_ratio | 0.03705 | 21.28 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001863 | 5.37 | - |
| (fugu:vmaf_mean, descriptive) | -0.1252 | -1.96 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -137.3, 95% CI [-160.6, -115]
- vmaf_p5 vs fugu: ML advantage -2.526, 95% CI [-2.906, -2.163]
- ssim_db_mean vs fugu: ML advantage -0.09616, 95% CI [-0.1191, -0.07412]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4011 | 3661 | 350.2 | [312.8, 388] | 19.07 | 18.37 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004092 | 0.007276 | 0.003184 | [0.002509, 0.003859] | 0.0003419 | 9.312 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.29 | 90.37 | 2.924 | [2.628, 3.242] | 0.1568 | 18.65 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4011 | 3576 | 435.6 | [393.3, 479] | 21.75 | 20.03 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.29 | 88.53 | 4.758 | [4.381, 5.145] | 0.1957 | 24.31 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4011 | 3454 | 557.3 | [526.3, 588.5] | 15.72 | 35.46 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004092 | 0.02187 | 0.01778 | [0.01625, 0.0193] | 0.0007849 | 22.65 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.29 | 91.34 | 1.951 | [1.769, 2.135] | 0.09386 | 20.79 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4011 | 3422 | 589.4 | [381.8, 861.3] | 125.3 | 4.704 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004092 | 0.04114 | 0.03705 | [0.03373, 0.04059] | 0.001741 | 21.28 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004092 | 0.005955 | 0.001863 | [0.001166, 0.002518] | 0.0003471 | 5.366 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.29 | 93.42 | -0.1252 | [-0.2562, -0.00789] | 0.06377 | -1.963 | 0.98350 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 350.2 [312.8, 388] | 42.5 [2.464, 88.29] | 657.9 [608.1, 709.8] | n/a | 9.566 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.003184 [0.002509, 0.003859] | 0.0003166 [0.0001574, 0.0005065] | 0.006051 [0.004745, 0.007363] | n/a | 11.46 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.924 [2.628, 3.242] | 0.3595 [0.09524, 0.7033] | 5.488 [5.042, 5.947] | n/a | 2.924 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 435.6 [393.3, 479] | 81.57 [35.68, 133.4] | 789.7 [734.3, 847.3] | n/a | 12.18 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.758 [4.381, 5.145] | 0.7297 [0.415, 1.117] | 8.786 [8.29, 9.297] | n/a | 4.758 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 557.3 [526.3, 588.5] | 241.6 [214.3, 270.9] | 873 [831.6, 914.1] | n/a | 16.14 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01778 [0.01625, 0.0193] | 0.001014 [0.0006067, 0.001462] | 0.03454 [0.03217, 0.03696] | n/a | 63.99 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.951 [1.769, 2.135] | 0.1307 [0.0639, 0.2062] | 3.772 [3.485, 4.064] | n/a | 1.951 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 589.4 [381.8, 861.3] | 67.58 [50.09, 84.45] | 1111 [694.8, 1645] | n/a | 17.22 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03705 [0.03373, 0.04059] | 0.001457 [0.0009166, 0.002081] | 0.07264 [0.06755, 0.0783] | n/a | 133.4 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 42.5 [2.464, 88.29] | 0.0003166 [0.0001574, 0.0005065] | 0.3595 [0.09524, 0.7033] | 81.57 [35.68, 133.4] | 0.7297 [0.415, 1.117] | 241.6 [214.3, 270.9] | 0.001014 [0.0006067, 0.001462] | 0.1307 [0.0639, 0.2062] | 67.58 [50.09, 84.45] | 0.001457 [0.0009166, 0.002081] |
| slow | 600 | 657.9 [608.1, 709.8] | 0.006051 [0.004745, 0.007363] | 5.488 [5.042, 5.947] | 789.7 [734.3, 847.3] | 8.786 [8.29, 9.297] | 873 [831.6, 914.1] | 0.03454 [0.03217, 0.03696] | 3.772 [3.485, 4.064] | 1111 [694.8, 1645] | 0.07264 [0.06755, 0.0783] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4011 [3903, 4120] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 350.2 [312.8, 388] | 435.6 [393.3, 479] | 557.3 [526.3, 588.5] | 589.4 [381.8, 861.3] |
| rebuffer_ratio (lower better) | 0.004092 [0.00277, 0.005634] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.003184 [0.002509, 0.003859] | 0.001863 [0.001166, 0.002518] | 0.01778 [0.01625, 0.0193] | 0.03705 [0.03373, 0.04059] |
| vmaf_mean | 93.29 [92.85, 93.72] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 2.924 [2.628, 3.242] | 4.758 [4.381, 5.145] | 1.951 [1.769, 2.135] | -0.1252 [-0.2562, -0.00789] |
| p1203_o46 | 4.09 [4.053, 4.125] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.3633 [0.3354, 0.3909] | 0.4339 [0.4009, 0.4669] | 0.4865 [0.4559, 0.5174] | 0.5759 [0.5375, 0.6137] |
| stall_count (lower better) | 0.3762 [0.2587, 0.5208] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.6029 [0.5296, 0.6783] | 0.4121 [0.3567, 0.4675] | 1.455 [1.343, 1.569] | 3.574 [3.33, 3.815] |
| stall_duration_s (lower better) | 0.503 [0.3177, 0.7253] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.33 [0.2523, 0.4073] | 0.1825 [0.09681, 0.2615] | 1.925 [1.753, 2.099] | 7.813 [4.342, 12.47] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4192 [4092, 4293] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 259.4 [226.1, 293.2] | 329.7 [293.7, 366.7] | 224.8 [202.7, 247.4] | -137.3 [-160.6, -115] |
| switch_count (lower better) | 4.446 [4.225, 4.673] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 1.718 [1.461, 1.976] | 3.378 [3.011, 3.734] | 8.159 [7.827, 8.495] | 8.643 [8.257, 9.029] |
| switch_magnitude_rungs (lower better) | 7.09 [6.88, 7.306] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 4.661 [4.231, 5.1] | 8.371 [7.66, 9.067] | 10.32 [9.905, 10.74] | 11.09 [10.52, 11.65] |
| switch_magnitude_kbps (lower better) | 6543 [6360, 6723] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 3782 [3389, 4178] | 5029 [4557, 5503] | 1.063e+04 [1.019e+04, 1.106e+04] | 1.28e+04 [1.215e+04, 1.346e+04] |
| yin_qoe_vmaf | 88.85 [87.87, 89.73] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 4.588 [4.169, 5.03] | 7.383 [6.823, 7.967] | 6.69 [6.185, 7.195] | 15.94 [9.051, 25.18] |
| worst_stall_s (lower better) | 0.2093 [0.1608, 0.2636] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.2189 [0.1712, 0.2683] | 0.1774 [0.1269, 0.2284] | 1.154 [1.045, 1.265] | 1.792 [1.465, 2.193] |
| worst_segment_vmaf | 63.72 [63.12, 64.27] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 7.546 [6.763, 8.334] | 19.94 [18.71, 21.18] | 6 [5.363, 6.654] | 0.5581 [0.3035, 0.8138] |
| vmaf_p5 | 84.07 [83.18, 84.93] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 5.597 [4.793, 6.398] | 16.13 [15, 17.25] | 3.918 [3.302, 4.565] | -2.526 [-2.906, -2.163] |
| worst_segment_bitrate_kbps | 558.5 [551.6, 565.2] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 97.98 [88.91, 107] | 202.9 [190.2, 215.5] | 91.96 [83.23, 100.9] | 10.18 [7.107, 13.37] |
| worst_switch_step_rungs (lower better) | 3.248 [3.173, 3.322] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 0.8862 [0.8237, 0.9483] | 1.406 [1.323, 1.49] | 0.6038 [0.545, 0.6642] | 0.8438 [0.7879, 0.9004] |
| redownload_bytes (lower better) | 3.025e+05 [2.878e+05, 3.174e+05] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | 2.98e+06 [2.743e+06, 3.214e+06] | 3.181e+06 [2.933e+06, 3.43e+06] | 3.976e+06 [3.736e+06, 4.223e+06] | 2.052e+06 [1.887e+06, 2.215e+06] |
| total_bytes (lower better) | 5.282e+07 [5.156e+07, 5.409e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | 1.022e+06 [6.351e+05, 1.395e+06] | -1.738e+04 [-4.202e+05, 3.657e+05] | 2.389e+06 [2.067e+06, 2.72e+06] | 4.855e+06 [4.452e+06, 5.273e+06] |
| ssim_db_mean | 18.95 [18.86, 19.04] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.4035 [0.3606, 0.4484] | 0.5994 [0.5476, 0.6541] | 0.3089 [0.283, 0.335] | -0.09616 [-0.1191, -0.07412] |
| ssim_db_abs_change (lower better) | 0.6776 [0.6715, 0.684] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1665 [0.1545, 0.1785] | 0.2675 [0.2488, 0.2862] | 0.0336 [0.02494, 0.04236] | -0.002623 [-0.01155, 0.006673] |
| puffer_objective | 18.08 [17.93, 18.23] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.6986 [0.6344, 0.7649] | 0.9345 [0.8565, 1.016] | 1.112 [1.023, 1.2] | 3.026 [1.643, 4.881] |
| ssim_db_switch_part (lower better) | 0.1583 [0.1546, 0.1621] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.1595 [0.1473, 0.1716] | 0.2807 [0.2598, 0.3013] | 0.1738 [0.1647, 0.183] | 0.1711 [0.1591, 0.1832] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.4099 [0.2387, 0.6295] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.421 (ub 1.712) | 0.9455 (ub 1.122) | 6.069 (ub 6.501) | 11.22 (ub 12.19) |
| stall_duration_s_p99 | 9.547 [4.589, 29.02] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | 1.475 (ub 5.127) | -2.877 (ub 1.606) | 6.463 (ub 13.41) | 27.05 (ub 41.91) |
| stall_duration_s_max | 65.21 [36.47, 65.21] | 77.32 [39.91, 77.32] | 75.79 [39.9, 75.79] | 62.2 [36.46, 62.2] | 1729 [287.5, 1729] | 12.11 (ub 12.11) | 10.58 (ub 10.58) | -3.008 (ub -0.2914) | 1663 (ub 1684) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 350.2 [312.8, 388], p 0.0001 | 435.6 [393.3, 479], p 0.0001 | 557.3 [526.3, 588.5], p 0.0001 | 589.4 [381.8, 861.3], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 501.5 [455, 549.1], p 0.0001 | 636.8 [580.7, 694.3], p 0.0001 | 982.4 [939.6, 1026], p 0.0001 | 1101 [886.5, 1386], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 367.7 [328.7, 407.1], p 0.0001 | 444.2 [400.2, 489.9], p 0.0001 | 672.8 [634.5, 711.5], p 0.0001 | 1058 [643.4, 1609], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 283.9 [252, 316.4], p 0.0001 | 351.8 [315.6, 389], p 0.0001 | 455.3 [428, 483.1], p 0.0001 | 518 [310, 790.8], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
