# R16 C4 kill check (r16_none_c15_rfB4_m0.2): PASS

Candidate r16_none_c15_rfB4_m0.2. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.28. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 351.4 | 17.46 | True |
| dashjs_throughput:rebuffer_ratio | 0.003356 | 8.91 | True |
| dashjs_throughput:vmaf_mean | 2.846 | 18.26 | True |
| dashjs_bola:yin_qoe_bitrate | 429.5 | 18.72 | True |
| dashjs_bola:vmaf_mean | 4.525 | 23.66 | True |
| robustmpc:yin_qoe_bitrate | 569 | 33.81 | True |
| robustmpc:rebuffer_ratio | 0.01803 | 20.69 | True |
| robustmpc:vmaf_mean | 1.916 | 19.92 | True |
| fugu:yin_qoe_bitrate | 571.7 | 4.28 | True |
| fugu:rebuffer_ratio | 0.03636 | 21.32 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001854 | 5.45 | - |
| (fugu:vmaf_mean, descriptive) | -0.1105 | -1.75 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -123.4, 95% CI [-146.6, -100.5]
- vmaf_p5 vs fugu: ML advantage -2.495, 95% CI [-2.807, -2.182]
- ssim_db_mean vs fugu: ML advantage -0.08606, 95% CI [-0.1085, -0.06394]
- ssim_db_abs_change vs fugu: ML advantage -0.0183, 95% CI [-0.02755, -0.009027]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.00 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4038 | 3687 | 351.4 | [312.8, 391.4] | 20.13 | 17.46 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003007 | 0.006363 | 0.003356 | [0.002623, 0.00409] | 0.0003764 | 8.915 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.31 | 90.46 | 2.846 | [2.547, 3.16] | 0.1559 | 18.26 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4038 | 3609 | 429.5 | [384.7, 475.1] | 22.95 | 18.72 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.31 | 88.78 | 4.525 | [4.159, 4.905] | 0.1913 | 23.66 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4038 | 3469 | 569 | [535.4, 602.6] | 16.83 | 33.81 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003007 | 0.02104 | 0.01803 | [0.01633, 0.01977] | 0.0008716 | 20.69 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.31 | 91.39 | 1.916 | [1.729, 2.106] | 0.09618 | 19.92 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4038 | 3467 | 571.7 | [367.8, 877.1] | 133.5 | 4.281 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003007 | 0.03937 | 0.03636 | [0.03308, 0.03977] | 0.001706 | 21.32 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003007 | 0.004861 | 0.001854 | [0.001172, 0.002508] | 0.0003401 | 5.45 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.31 | 93.42 | -0.1105 | [-0.24, 0.004259] | 0.06302 | -1.754 | 0.96980 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 351.4 [312.8, 391.4] | 31.48 [-11, 81.15] | 671.2 [618.9, 724.7] | n/a | 9.53 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.003356 [0.002623, 0.00409] | 0.0002261 [0.000115, 0.0003602] | 0.006485 [0.005058, 0.007941] | n/a | 12.08 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.846 [2.547, 3.16] | 0.3249 [0.04487, 0.6848] | 5.367 [4.925, 5.801] | n/a | 2.846 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 429.5 [384.7, 475.1] | 48.32 [1.667, 102.8] | 810.8 [750.6, 871.2] | n/a | 11.9 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.525 [4.159, 4.905] | 0.5598 [0.2551, 0.9388] | 8.49 [8.011, 8.975] | n/a | 4.525 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 569 [535.4, 602.6] | 230.9 [202.9, 260.9] | 907 [861.5, 952.7] | n/a | 16.4 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01803 [0.01633, 0.01977] | 0.001239 [0.0006581, 0.001938] | 0.03482 [0.03205, 0.03764] | n/a | 64.92 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.916 [1.729, 2.106] | 0.04404 [-0.01212, 0.1078] | 3.787 [3.484, 4.101] | n/a | 1.916 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 571.7 [367.8, 877.1] | 56.27 [35.17, 75.82] | 1087 [680.7, 1671] | n/a | 16.49 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03636 [0.03308, 0.03977] | 0.001142 [0.0006063, 0.001784] | 0.07158 [0.0666, 0.07699] | n/a | 130.9 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 31.48 [-11, 81.15] | 0.0002261 [0.000115, 0.0003602] | 0.3249 [0.04487, 0.6848] | 48.32 [1.667, 102.8] | 0.5598 [0.2551, 0.9388] | 230.9 [202.9, 260.9] | 0.001239 [0.0006581, 0.001938] | 0.04404 [-0.01212, 0.1078] | 56.27 [35.17, 75.82] | 0.001142 [0.0006063, 0.001784] |
| slow | 600 | 671.2 [618.9, 724.7] | 0.006485 [0.005058, 0.007941] | 5.367 [4.925, 5.801] | 810.8 [750.6, 871.2] | 8.49 [8.011, 8.975] | 907 [861.5, 952.7] | 0.03482 [0.03205, 0.03764] | 3.787 [3.484, 4.101] | 1087 [680.7, 1671] | 0.07158 [0.0666, 0.07699] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4038 [3932, 4148] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 351.4 [312.8, 391.4] | 429.5 [384.7, 475.1] | 569 [535.4, 602.6] | 571.7 [367.8, 877.1] |
| rebuffer_ratio (lower better) | 0.003007 [0.001814, 0.004426] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.003356 [0.002623, 0.00409] | 0.001854 [0.001172, 0.002508] | 0.01803 [0.01633, 0.01977] | 0.03636 [0.03308, 0.03977] |
| vmaf_mean | 93.31 [92.86, 93.74] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.846 [2.547, 3.16] | 4.525 [4.159, 4.905] | 1.916 [1.729, 2.106] | -0.1105 [-0.24, 0.004259] |
| p1203_o46 | 4.113 [4.078, 4.147] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3554 [0.3272, 0.3839] | 0.4318 [0.3975, 0.4664] | 0.4895 [0.4577, 0.5211] | 0.5654 [0.5264, 0.6042] |
| stall_count (lower better) | 0.28 [0.1658, 0.4233] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.5567 [0.4883, 0.6267] | 0.3833 [0.3292, 0.4375] | 1.387 [1.274, 1.502] | 3.425 [3.184, 3.665] |
| stall_duration_s (lower better) | 0.3767 [0.2113, 0.5766] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.3628 [0.2738, 0.4539] | 0.1935 [0.1094, 0.2742] | 1.969 [1.771, 2.173] | 7.381 [3.992, 12.49] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4213 [4113, 4314] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 264 [229.9, 300] | 328.6 [290.7, 368] | 236.9 [212.6, 261.4] | -123.4 [-146.6, -100.5] |
| switch_count (lower better) | 4.684 [4.441, 4.935] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.372 [1.089, 1.65] | 2.993 [2.618, 3.368] | 7.772 [7.425, 8.116] | 8.45 [8.054, 8.836] |
| switch_magnitude_rungs (lower better) | 7.401 [7.162, 7.648] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.257 [3.781, 4.737] | 8.03 [7.302, 8.762] | 9.869 [9.427, 10.3] | 10.75 [10.19, 11.31] |
| switch_magnitude_kbps (lower better) | 6730 [6540, 6924] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3547 [3131, 3972] | 4772 [4286, 5253] | 1.048e+04 [1.002e+04, 1.094e+04] | 1.255e+04 [1.191e+04, 1.319e+04] |
| yin_qoe_vmaf | 89.1 [88.16, 89.96] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.419 [3.988, 4.867] | 7.063 [6.502, 7.642] | 6.591 [6.068, 7.122] | 14.98 [8.229, 25.11] |
| worst_stall_s (lower better) | 0.1346 [0.09066, 0.185] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.2477 [0.1923, 0.3046] | 0.1664 [0.1135, 0.2169] | 1.192 [1.06, 1.337] | 1.734 [1.425, 2.128] |
| worst_segment_vmaf | 63.15 [62.5, 63.79] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 6.594 [5.831, 7.37] | 19.02 [17.79, 20.26] | 5.117 [4.468, 5.778] | -0.1795 [-0.4399, 0.07176] |
| vmaf_p5 | 84.23 [83.3, 85.14] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 5.477 [4.705, 6.279] | 15.48 [14.36, 16.6] | 3.954 [3.337, 4.587] | -2.495 [-2.807, -2.182] |
| worst_segment_bitrate_kbps | 554.2 [546.9, 561.5] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 87.62 [78.58, 96.93] | 192.9 [180.5, 205.4] | 85.54 [76.3, 94.74] | 4.49 [0.9725, 7.985] |
| worst_switch_step_rungs (lower better) | 3.237 [3.163, 3.31] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.8975 [0.8333, 0.9617] | 1.426 [1.338, 1.513] | 0.6067 [0.5475, 0.6683] | 0.8633 [0.8075, 0.92] |
| redownload_bytes (lower better) | 3.593e+05 [3.405e+05, 3.79e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.889e+06 [2.643e+06, 3.136e+06] | 3.039e+06 [2.782e+06, 3.291e+06] | 4.062e+06 [3.8e+06, 4.327e+06] | 2.058e+06 [1.881e+06, 2.233e+06] |
| total_bytes (lower better) | 5.307e+07 [5.181e+07, 5.434e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 9.221e+05 [5.105e+05, 1.324e+06] | -4.629e+04 [-4.624e+05, 3.485e+05] | 2.411e+06 [2.06e+06, 2.761e+06] | 4.802e+06 [4.392e+06, 5.218e+06] |
| ssim_db_mean | 18.96 [18.87, 19.06] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.4015 [0.3581, 0.4473] | 0.5808 [0.5272, 0.6351] | 0.3149 [0.2869, 0.343] | -0.08606 [-0.1085, -0.06394] |
| ssim_db_abs_change (lower better) | 0.6935 [0.6867, 0.7007] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1488 [0.1364, 0.1613] | 0.2556 [0.2363, 0.2749] | 0.02419 [0.01505, 0.03329] | -0.0183 [-0.02755, -0.009027] |
| puffer_objective | 18.13 [17.99, 18.27] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.6924 [0.6246, 0.7626] | 0.9087 [0.8279, 0.9898] | 1.126 [1.03, 1.226] | 2.848 [1.495, 4.891] |
| ssim_db_switch_part (lower better) | 0.1773 [0.1721, 0.1828] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.138 [0.1248, 0.1515] | 0.2646 [0.2429, 0.2865] | 0.1573 [0.1475, 0.1671] | 0.1517 [0.1403, 0.1634] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0 [0, 0] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.473 (ub 1.69) | 1.01 (ub 1.104) | 6.643 (ub 7.339) | 11.73 (ub 12.41) |
| stall_duration_s_p99 | 6.462 [3.749, 21.55] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 3.604 (ub 6.058) | 0.1204 (ub 2.551) | 11.83 (ub 15.78) | 28.33 (ub 43.24) |
| stall_duration_s_max | 59.4 [33.61, 59.4] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 17.28 (ub 17.28) | 15.05 (ub 15.05) | 26.04 (ub 26.04) | 2122 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 351.4 [312.8, 391.4], p 0.0001 | 429.5 [384.7, 475.1], p 0.0001 | 569 [535.4, 602.6], p 0.0001 | 571.7 [367.8, 877.1], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 493.2 [443.8, 543.2], p 0.0001 | 620.4 [561, 679.3], p 0.0001 | 988.2 [942.3, 1034], p 0.0001 | 1074 [857.7, 1387], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 370.8 [330.4, 412.6], p 0.0001 | 438.8 [392, 486], p 0.0001 | 687.1 [646.3, 728.4], p 0.0001 | 1015 [607.8, 1626], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 290.6 [257.4, 325.2], p 0.0001 | 353 [314.6, 392], p 0.0001 | 469.5 [439.9, 499.4], p 0.0001 | 506.2 [302.5, 812.2], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
