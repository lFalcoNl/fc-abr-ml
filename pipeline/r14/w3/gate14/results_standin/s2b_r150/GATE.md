# R15 SEL development gate (s2b_r150; SEL rows, results_standin dir): FAIL  [title corrected; content unchanged]

Candidate s2b_r150. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 5.25. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 479.5 | 19.36 | True |
| dashjs_throughput:rebuffer_ratio | 0.002177 | 5.36 | True |
| dashjs_throughput:vmaf_mean | 3.12 | 19.14 | True |
| dashjs_bola:yin_qoe_bitrate | 557.7 | 19.91 | True |
| dashjs_bola:vmaf_mean | 4.798 | 24.14 | True |
| robustmpc:yin_qoe_bitrate | 697.1 | 32.55 | True |
| robustmpc:rebuffer_ratio | 0.01685 | 20.10 | True |
| robustmpc:vmaf_mean | 2.189 | 21.17 | True |
| fugu:yin_qoe_bitrate | 699.8 | 5.25 | True |
| fugu:rebuffer_ratio | 0.03518 | 21.31 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0006753 | 1.71 | - |
| (fugu:vmaf_mean, descriptive) | 0.163 | 2.56 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- vmaf_p5 vs fugu: ML advantage -2.179, 95% CI [-2.506, -1.859]
- total_bytes vs dashjs_throughput: ML advantage -1.252e+06, 95% CI [-1.63e+06, -8.989e+05]
- total_bytes vs dashjs_bola: ML advantage -2.221e+06, 95% CI [-2.629e+06, -1.84e+06]
- ssim_db_abs_change vs fugu: ML advantage -0.02745, 95% CI [-0.03629, -0.01837]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.48 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4167 | 3687 | 479.5 | [431.5, 528.8] | 24.77 | 19.36 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004186 | 0.006363 | 0.002177 | [0.001381, 0.00297] | 0.000406 | 5.363 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.58 | 90.46 | 3.12 | [2.808, 3.447] | 0.163 | 19.14 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4167 | 3609 | 557.7 | [502.8, 612.8] | 28.01 | 19.91 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.58 | 88.78 | 4.798 | [4.415, 5.195] | 0.1988 | 24.14 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4167 | 3469 | 697.1 | [655.4, 739.1] | 21.42 | 32.55 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004186 | 0.02104 | 0.01685 | [0.01519, 0.01853] | 0.0008385 | 20.1 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.58 | 91.39 | 2.189 | [1.988, 2.394] | 0.1034 | 21.17 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4167 | 3467 | 699.8 | [494.8, 1003] | 133.3 | 5.252 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004186 | 0.03937 | 0.03518 | [0.03205, 0.03848] | 0.001651 | 21.31 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004186 | 0.004861 | 0.0006753 | [-0.0001249, 0.001422] | 0.0003959 | 1.706 | 0.04640 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.58 | 93.42 | 0.163 | [0.03216, 0.2793] | 0.0637 | 2.558 | 0.00870 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 479.5 [431.5, 528.8] | -5.395 [-53.65, 49.6] | 964.4 [902.4, 1028] | n/a | 13 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002177 [0.001381, 0.00297] | 0.0002128 [0.0001076, 0.0003419] | 0.004142 [0.002529, 0.005698] | n/a | 7.838 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.12 [2.808, 3.447] | 0.2392 [-0.04422, 0.6042] | 6 [5.548, 6.444] | n/a | 3.12 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 557.7 [502.8, 612.8] | 11.45 [-41.42, 70.14] | 1104 [1034, 1177] | n/a | 15.45 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.798 [4.415, 5.195] | 0.4741 [0.1655, 0.8563] | 9.123 [8.641, 9.613] | n/a | 4.798 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 697.1 [655.4, 739.1] | 194 [161.5, 228.5] | 1200 [1148, 1254] | n/a | 20.09 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01685 [0.01519, 0.01853] | 0.001226 [0.0006424, 0.001925] | 0.03248 [0.02975, 0.03527] | n/a | 60.67 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.189 [1.988, 2.394] | -0.04165 [-0.09946, 0.02439] | 4.42 [4.11, 4.741] | n/a | 2.189 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 699.8 [494.8, 1003] | 19.4 [3.456, 36.91] | 1380 [977.6, 1964] | n/a | 20.19 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03518 [0.03205, 0.03848] | 0.001129 [0.0005979, 0.001767] | 0.06924 [0.06444, 0.0745] | n/a | 126.7 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | -5.395 [-53.65, 49.6] | 0.0002128 [0.0001076, 0.0003419] | 0.2392 [-0.04422, 0.6042] | 11.45 [-41.42, 70.14] | 0.4741 [0.1655, 0.8563] | 194 [161.5, 228.5] | 0.001226 [0.0006424, 0.001925] | -0.04165 [-0.09946, 0.02439] | 19.4 [3.456, 36.91] | 0.001129 [0.0005979, 0.001767] |
| slow | 600 | 964.4 [902.4, 1028] | 0.004142 [0.002529, 0.005698] | 6 [5.548, 6.444] | 1104 [1034, 1177] | 9.123 [8.641, 9.613] | 1200 [1148, 1254] | 0.03248 [0.02975, 0.03527] | 4.42 [4.11, 4.741] | 1380 [977.6, 1964] | 0.06924 [0.06444, 0.0745] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4167 [4065, 4269] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 479.5 [431.5, 528.8] | 557.7 [502.8, 612.8] | 697.1 [655.4, 739.1] | 699.8 [494.8, 1003] |
| rebuffer_ratio (lower better) | 0.004186 [0.002881, 0.005718] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002177 [0.001381, 0.00297] | 0.0006753 [-0.0001249, 0.001422] | 0.01685 [0.01519, 0.01853] | 0.03518 [0.03205, 0.03848] |
| vmaf_mean | 93.58 [93.15, 93.99] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 3.12 [2.808, 3.447] | 4.798 [4.415, 5.195] | 2.189 [1.988, 2.394] | 0.163 [0.03216, 0.2793] |
| p1203_o46 | 4.104 [4.066, 4.141] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3461 [0.3173, 0.3752] | 0.4225 [0.3876, 0.4577] | 0.4802 [0.4478, 0.5119] | 0.5561 [0.5166, 0.5954] |
| stall_count (lower better) | 0.4692 [0.3425, 0.6217] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.3675 [0.2866, 0.4467] | 0.1942 [0.12, 0.2642] | 1.198 [1.083, 1.315] | 3.236 [3.007, 3.468] |
| stall_duration_s (lower better) | 0.5092 [0.3274, 0.7286] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2303 [0.1352, 0.3232] | 0.06106 [-0.03826, 0.1523] | 1.837 [1.644, 2.034] | 7.248 [3.863, 12.34] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4359 [4265, 4453] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 410.1 [367.7, 453.9] | 474.7 [427.8, 522.7] | 383 [351.6, 414.2] | 22.72 [2.832, 42.09] |
| switch_count (lower better) | 5.108 [4.864, 5.352] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 0.9475 [0.67, 1.227] | 2.568 [2.195, 2.951] | 7.348 [7.008, 7.689] | 8.026 [7.643, 8.411] |
| switch_magnitude_rungs (lower better) | 7.832 [7.565, 8.098] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 3.825 [3.353, 4.3] | 7.598 [6.885, 8.318] | 9.438 [9.012, 9.868] | 10.31 [9.782, 10.86] |
| switch_magnitude_kbps (lower better) | 7329 [7106, 7547] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 2948 [2544, 3354] | 4173 [3706, 4643] | 9881 [9426, 1.034e+04] | 1.195e+04 [1.135e+04, 1.256e+04] |
| yin_qoe_vmaf | 89.18 [88.2, 90.05] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.495 [4.059, 4.948] | 7.14 [6.57, 7.724] | 6.667 [6.142, 7.195] | 15.05 [8.317, 25.18] |
| worst_stall_s (lower better) | 0.2033 [0.1538, 0.2579] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.179 [0.1224, 0.2385] | 0.09773 [0.04449, 0.1485] | 1.123 [0.9946, 1.264] | 1.665 [1.358, 2.057] |
| worst_segment_vmaf | 63.51 [62.9, 64.08] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 6.95 [6.149, 7.747] | 19.38 [18.14, 20.61] | 5.473 [4.802, 6.152] | 0.1763 [-0.08817, 0.4391] |
| vmaf_p5 | 84.54 [83.7, 85.38] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 5.792 [5.002, 6.61] | 15.8 [14.65, 16.93] | 4.269 [3.625, 4.934] | -2.179 [-2.506, -1.859] |
| worst_segment_bitrate_kbps | 555.5 [548.3, 562.4] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 88.86 [79.3, 98.25] | 194.1 [181.5, 206.9] | 86.77 [77.36, 96.03] | 5.726 [1.992, 9.474] |
| worst_switch_step_rungs (lower better) | 2.723 [2.67, 2.777] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 1.411 [1.342, 1.477] | 1.939 [1.862, 2.016] | 1.12 [1.05, 1.189] | 1.377 [1.317, 1.436] |
| redownload_bytes (lower better) | 6.954e+05 [6.481e+05, 7.443e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.553e+06 [2.291e+06, 2.813e+06] | 2.703e+06 [2.434e+06, 2.968e+06] | 3.726e+06 [3.446e+06, 4.005e+06] | 1.722e+06 [1.529e+06, 1.913e+06] |
| total_bytes (lower better) | 5.524e+07 [5.404e+07, 5.645e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | -1.252e+06 [-1.63e+06, -8.989e+05] | -2.221e+06 [-2.629e+06, -1.84e+06] | 2.364e+05 [-2.082e+04, 4.911e+05] | 2.628e+06 [2.373e+06, 2.885e+06] |
| ssim_db_mean | 19.06 [18.97, 19.15] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.5015 [0.4538, 0.5515] | 0.6808 [0.6228, 0.7407] | 0.4149 [0.3833, 0.4465] | 0.01398 [-0.006857, 0.03394] |
| ssim_db_abs_change (lower better) | 0.7027 [0.6956, 0.71] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1396 [0.1275, 0.1522] | 0.2464 [0.2277, 0.2652] | 0.01504 [0.006128, 0.02404] | -0.02745 [-0.03629, -0.01837] |
| puffer_objective | 18.17 [18.02, 18.31] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.7304 [0.6584, 0.8043] | 0.9468 [0.8604, 1.034] | 1.164 [1.067, 1.263] | 2.886 [1.538, 4.918] |
| ssim_db_switch_part (lower better) | 0.1911 [0.1854, 0.197] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1242 [0.1111, 0.1374] | 0.2508 [0.2294, 0.2724] | 0.1435 [0.1339, 0.1533] | 0.1379 [0.1268, 0.1495] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.5347 [0.2222, 0.7919] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 0.9383 (ub 1.229) | 0.4749 (ub 0.7323) | 6.108 (ub 6.818) | 11.19 (ub 11.87) |
| stall_duration_s_p99 | 8.485 [4.672, 28.87] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 1.581 (ub 4.44) | -1.903 (ub 1.004) | 9.802 (ub 17.17) | 26.31 (ub 42.72) |
| stall_duration_s_max | 65.89 [37.31, 65.89] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 10.78 (ub 10.78) | 8.55 (ub 8.55) | 19.54 (ub 19.54) | 2115 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / total_bytes / dashjs_throughput: ML advantage -1.252e+06, p 1.4e-11, Holm 1.1e-09
- pooled / total_bytes / dashjs_bola: ML advantage -2.221e+06, p 3.9e-28, Holm 3.1e-26
(uncorrected one-sided 0.05 cells, descriptive: 4 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 2 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 479.5 [431.5, 528.8], p 0.0001 | 557.7 [502.8, 612.8], p 0.0001 | 697.1 [655.4, 739.1], p 0.0001 | 699.8 [494.8, 1003], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 597.4 [537.7, 657.5], p 0.0001 | 724.6 [654.1, 793.5], p 0.0001 | 1092 [1037, 1148], p 0.0001 | 1178 [959.7, 1491], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 491 [440.9, 542.1], p 0.0001 | 559 [501.9, 616.1], p 0.0001 | 807.3 [757.2, 856.4], p 0.0001 | 1135 [728.1, 1741], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 397.9 [356.3, 440.8], p 0.0001 | 460.3 [412.9, 507.7], p 0.0001 | 576.8 [539.4, 614.1], p 0.0001 | 613.5 [408.8, 916.9], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
