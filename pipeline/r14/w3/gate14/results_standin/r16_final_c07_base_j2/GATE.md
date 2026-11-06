# R16 SEL descriptive (r16_final_c07_base_j2): PASS

Candidate r16_final_c07_base_j2. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.17. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 282.8 | 16.28 | True |
| dashjs_throughput:rebuffer_ratio | 0.002119 | 5.13 | True |
| dashjs_throughput:vmaf_mean | 2.585 | 17.91 | True |
| dashjs_bola:yin_qoe_bitrate | 368.2 | 18.53 | True |
| dashjs_bola:vmaf_mean | 4.419 | 23.89 | True |
| robustmpc:yin_qoe_bitrate | 489.9 | 33.12 | True |
| robustmpc:rebuffer_ratio | 0.01671 | 20.46 | True |
| robustmpc:vmaf_mean | 1.612 | 20.16 | True |
| fugu:yin_qoe_bitrate | 522 | 4.17 | True |
| fugu:rebuffer_ratio | 0.03598 | 20.39 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0007976 | 1.98 | - |
| (fugu:vmaf_mean, descriptive) | -0.4644 | -6.41 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -201.3, 95% CI [-229.7, -173.6]
- vmaf_p5 vs fugu: ML advantage -0.3852, 95% CI [-0.6396, -0.1299]
- ssim_db_mean vs fugu: ML advantage -0.148, 95% CI [-0.1735, -0.1236]
- ssim_db_abs_change vs robustmpc: ML advantage -0.02562, 95% CI [-0.0324, -0.01861]
- ssim_db_abs_change vs fugu: ML advantage -0.06184, 95% CI [-0.06976, -0.05326]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3944 | 3661 | 282.8 | [249.6, 317.8] | 17.37 | 16.28 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.005157 | 0.007276 | 0.002119 | [0.001307, 0.002905] | 0.0004131 | 5.129 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.95 | 90.37 | 2.585 | [2.311, 2.879] | 0.1443 | 17.91 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3944 | 3576 | 368.2 | [330, 408] | 19.87 | 18.53 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.95 | 88.53 | 4.419 | [4.058, 4.791] | 0.1849 | 23.89 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3944 | 3454 | 489.9 | [461.7, 519.4] | 14.79 | 33.12 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.005157 | 0.02187 | 0.01671 | [0.01512, 0.01832] | 0.0008168 | 20.46 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.95 | 91.34 | 1.612 | [1.458, 1.77] | 0.07997 | 20.16 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3944 | 3422 | 522 | [314.5, 798.8] | 125.3 | 4.166 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.005157 | 0.04114 | 0.03598 | [0.03263, 0.03958] | 0.001765 | 20.39 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.005157 | 0.005955 | 0.0007976 | [-1.647e-05, 0.001563] | 0.0004023 | 1.983 | 0.02690 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.95 | 93.42 | -0.4644 | [-0.6117, -0.3308] | 0.07249 | -6.406 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 282.8 [249.6, 317.8] | 85.56 [48.38, 130.2] | 480.1 [429.6, 530] | n/a | 7.725 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002119 [0.001307, 0.002905] | 0.0002683 [0.0001241, 0.0004382] | 0.003969 [0.002327, 0.005532] | n/a | 7.627 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.585 [2.311, 2.879] | 0.5092 [0.2413, 0.8563] | 4.66 [4.245, 5.087] | n/a | 2.585 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 368.2 [330, 408] | 124.6 [81.78, 174] | 611.8 [556.5, 668.1] | n/a | 10.3 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.419 [4.058, 4.791] | 0.8794 [0.5623, 1.264] | 7.958 [7.486, 8.451] | n/a | 4.419 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 489.9 [461.7, 519.4] | 284.7 [258.5, 312.5] | 695.1 [649.2, 740.1] | n/a | 14.18 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01671 [0.01512, 0.01832] | 0.0009653 [0.0005809, 0.001397] | 0.03245 [0.02974, 0.03513] | n/a | 60.16 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.612 [1.458, 1.77] | 0.2803 [0.2145, 0.3553] | 2.944 [2.686, 3.207] | n/a | 1.612 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 522 [314.5, 798.8] | 110.6 [85.43, 133] | 933.3 [516.4, 1464] | n/a | 15.25 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03598 [0.03263, 0.03958] | 0.001409 [0.0008808, 0.00201] | 0.07056 [0.06515, 0.07638] | n/a | 129.5 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 85.56 [48.38, 130.2] | 0.0002683 [0.0001241, 0.0004382] | 0.5092 [0.2413, 0.8563] | 124.6 [81.78, 174] | 0.8794 [0.5623, 1.264] | 284.7 [258.5, 312.5] | 0.0009653 [0.0005809, 0.001397] | 0.2803 [0.2145, 0.3553] | 110.6 [85.43, 133] | 0.001409 [0.0008808, 0.00201] |
| slow | 600 | 480.1 [429.6, 530] | 0.003969 [0.002327, 0.005532] | 4.66 [4.245, 5.087] | 611.8 [556.5, 668.1] | 7.958 [7.486, 8.451] | 695.1 [649.2, 740.1] | 0.03245 [0.02974, 0.03513] | 2.944 [2.686, 3.207] | 933.3 [516.4, 1464] | 0.07056 [0.06515, 0.07638] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3944 [3830, 4061] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 282.8 [249.6, 317.8] | 368.2 [330, 408] | 489.9 [461.7, 519.4] | 522 [314.5, 798.8] |
| rebuffer_ratio (lower better) | 0.005157 [0.003757, 0.006766] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.002119 [0.001307, 0.002905] | 0.0007976 [-1.647e-05, 0.001563] | 0.01671 [0.01512, 0.01832] | 0.03598 [0.03263, 0.03958] |
| vmaf_mean | 92.95 [92.44, 93.43] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 2.585 [2.311, 2.879] | 4.419 [4.058, 4.791] | 1.612 [1.458, 1.77] | -0.4644 [-0.6117, -0.3308] |
| p1203_o46 | 4.045 [4.006, 4.084] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.319 [0.2938, 0.3447] | 0.3896 [0.3596, 0.4196] | 0.4422 [0.4137, 0.4711] | 0.5316 [0.4953, 0.5676] |
| stall_count (lower better) | 0.4542 [0.3358, 0.6004] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.525 [0.4542, 0.5975] | 0.3342 [0.2792, 0.3912] | 1.377 [1.263, 1.497] | 3.496 [3.251, 3.74] |
| stall_duration_s (lower better) | 0.6172 [0.4289, 0.8377] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.2159 [0.1032, 0.3304] | 0.06831 [-0.04484, 0.1839] | 1.811 [1.619, 2.003] | 7.699 [4.218, 12.34] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4128 [4021, 4238] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 195.5 [165, 227.4] | 265.8 [231.9, 301.2] | 160.9 [137.6, 185.7] | -201.3 [-229.7, -173.6] |
| switch_count (lower better) | 3.771 [3.555, 3.99] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 2.392 [2.145, 2.641] | 4.053 [3.711, 4.391] | 8.833 [8.498, 9.178] | 9.318 [8.901, 9.735] |
| switch_magnitude_rungs (lower better) | 7.105 [6.83, 7.384] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 4.647 [4.216, 5.076] | 8.357 [7.681, 9.02] | 10.31 [9.871, 10.75] | 11.07 [10.47, 11.69] |
| switch_magnitude_kbps (lower better) | 6589 [6310, 6873] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 3736 [3348, 4131] | 4982 [4518, 5450] | 1.058e+04 [1.012e+04, 1.104e+04] | 1.275e+04 [1.208e+04, 1.344e+04] |
| yin_qoe_vmaf | 88.13 [87.12, 89.06] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 3.874 [3.457, 4.311] | 6.669 [6.132, 7.218] | 5.977 [5.492, 6.464] | 15.23 [8.306, 24.48] |
| worst_stall_s (lower better) | 0.3067 [0.2404, 0.3767] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.1215 [0.06898, 0.1734] | 0.07995 [0.02335, 0.1344] | 1.057 [0.9453, 1.175] | 1.695 [1.366, 2.098] |
| worst_segment_vmaf | 63.19 [62.55, 63.8] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 7.016 [6.23, 7.795] | 19.41 [18.17, 20.64] | 5.469 [4.845, 6.104] | 0.02741 [-0.2401, 0.2908] |
| vmaf_p5 | 86.22 [85.35, 87.06] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 7.738 [6.938, 8.536] | 18.27 [17.08, 19.45] | 6.059 [5.489, 6.652] | -0.3852 [-0.6396, -0.1299] |
| worst_segment_bitrate_kbps | 553.5 [546.1, 560.6] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 93.06 [83.95, 102] | 198 [185.3, 210.4] | 87.05 [78.31, 95.91] | 5.267 [1.852, 8.532] |
| worst_switch_step_rungs (lower better) | 3.549 [3.464, 3.634] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 0.5854 [0.5267, 0.6433] | 1.105 [1.02, 1.191] | 0.3029 [0.2462, 0.3592] | 0.5429 [0.4904, 0.5958] |
| redownload_bytes (lower better) | 8.21e+05 [7.281e+05, 9.167e+05] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | 2.461e+06 [2.24e+06, 2.685e+06] | 2.663e+06 [2.44e+06, 2.886e+06] | 3.458e+06 [3.238e+06, 3.68e+06] | 1.533e+06 [1.373e+06, 1.695e+06] |
| total_bytes (lower better) | 5.255e+07 [5.123e+07, 5.39e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | 1.298e+06 [8.65e+05, 1.719e+06] | 2.585e+05 [-1.783e+05, 6.822e+05] | 2.665e+06 [2.277e+06, 3.054e+06] | 5.131e+06 [4.659e+06, 5.617e+06] |
| ssim_db_mean | 18.9 [18.79, 19] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.3516 [0.3123, 0.3934] | 0.5475 [0.4987, 0.5979] | 0.2571 [0.2333, 0.2822] | -0.148 [-0.1735, -0.1236] |
| ssim_db_abs_change (lower better) | 0.7368 [0.7301, 0.7437] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1072 [0.09733, 0.1174] | 0.2083 [0.1919, 0.2245] | -0.02562 [-0.0324, -0.01861] | -0.06184 [-0.06976, -0.05326] |
| puffer_objective | 17.93 [17.77, 18.08] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.5431 [0.4769, 0.6116] | 0.779 [0.7032, 0.8576] | 0.9562 [0.8712, 1.043] | 2.871 [1.486, 4.727] |
| ssim_db_switch_part (lower better) | 0.2142 [0.2075, 0.2211] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.1035 [0.09286, 0.1141] | 0.2248 [0.2064, 0.2431] | 0.1179 [0.1097, 0.1264] | 0.1151 [0.1035, 0.1272] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.7342 [0.5691, 0.9616] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.097 (ub 1.377) | 0.6211 (ub 0.7601) | 5.745 (ub 6.132) | 10.9 (ub 11.85) |
| stall_duration_s_p99 | 12.48 [7.194, 33.88] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | -1.456 (ub 2.973) | -5.808 (ub -1.511) | 3.532 (ub 11.39) | 24.12 (ub 39.97) |
| stall_duration_s_max | 56.72 [39.45, 56.72] | 77.32 [39.91, 77.32] | 75.79 [39.9, 75.79] | 62.2 [36.46, 62.2] | 1729 [287.5, 1729] | 20.61 (ub 33.06) | 19.07 (ub 31.52) | 5.489 (ub 17.94) | 1672 (ub 1684) |
| startup_time_s_p90 | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 0 (ub 0.0147) | 0 (ub 0.0147) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.138 [4.553, 10.53] | 5.69 [4.405, 7.137] | 5.69 [4.405, 7.137] | 6.138 [4.553, 10.53] | 6.138 [4.553, 10.53] | -0.4478 (ub 0.5756) | -0.4478 (ub 0.5756) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.89 [12.93, 22.89] | 14.91 [8.692, 14.91] | 14.91 [8.692, 14.91] | 22.89 [12.93, 22.89] | 22.89 [12.93, 22.89] | -7.978 (ub 0) | -7.978 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 5 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 282.8 [249.6, 317.8], p 0.0001 | 368.2 [330, 408], p 0.0001 | 489.9 [461.7, 519.4], p 0.0001 | 522 [314.5, 798.8], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 432.2 [390.6, 475.9], p 0.0001 | 567.5 [516.9, 618.8], p 0.0001 | 913.1 [873, 954.2], p 0.0001 | 1032 [816.4, 1316], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 293.4 [257.8, 331.2], p 0.0001 | 370 [329.5, 411.8], p 0.0001 | 598.5 [562.5, 635.3], p 0.0001 | 983.9 [566.3, 1539], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 233.1 [204.3, 263.6], p 0.0001 | 301 [268, 335.2], p 0.0001 | 404.5 [379.1, 431.2], p 0.0001 | 467.2 [259, 743.8], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
