# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate f100_l40_rwb6. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 90f7ccbe478ddf0f from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.61. analysis14 gate: primary_all_rejected True, secondary_ok False (1 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 268.3 | 15.18 | True |
| dashjs_throughput:rebuffer_ratio | 0.001601 | 3.61 | True |
| dashjs_throughput:vmaf_mean | 2.515 | 17.50 | True |
| dashjs_bola:yin_qoe_bitrate | 346.5 | 17.27 | True |
| dashjs_bola:vmaf_mean | 4.194 | 23.23 | True |
| robustmpc:yin_qoe_bitrate | 485.9 | 33.65 | True |
| robustmpc:rebuffer_ratio | 0.01628 | 18.41 | True |
| robustmpc:vmaf_mean | 1.584 | 18.45 | True |
| fugu:yin_qoe_bitrate | 488.7 | 3.66 | True |
| fugu:rebuffer_ratio | 0.03461 | 20.63 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 9.928e-05 | 0.22 | - |
| (fugu:vmaf_mean, descriptive) | -0.4419 | -6.39 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -207.2, 95% CI [-234.8, -180.2]
- ssim_db_mean vs fugu: ML advantage -0.1532, 95% CI [-0.1787, -0.1292]
- ssim_db_abs_change vs robustmpc: ML advantage -0.009487, 95% CI [-0.01712, -0.001609]
- ssim_db_abs_change vs fugu: ML advantage -0.05197, 95% CI [-0.06013, -0.04344]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.44 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 90f7ccbe478ddf0f.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3955 | 3687 | 268.3 | [234.3, 303.9] | 17.67 | 15.18 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004762 | 0.006363 | 0.001601 | [0.0007153, 0.002438] | 0.000444 | 3.607 | 0.00090 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.97 | 90.46 | 2.515 | [2.24, 2.803] | 0.1437 | 17.5 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3955 | 3609 | 346.5 | [307.8, 387] | 20.07 | 17.27 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.97 | 88.78 | 4.194 | [3.847, 4.553] | 0.1805 | 23.23 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3955 | 3469 | 485.9 | [458.2, 515.3] | 14.44 | 33.65 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004762 | 0.02104 | 0.01628 | [0.01458, 0.01805] | 0.000884 | 18.41 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.97 | 91.39 | 1.584 | [1.416, 1.753] | 0.08586 | 18.45 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3955 | 3467 | 488.7 | [285, 795.3] | 133.3 | 3.665 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004762 | 0.03937 | 0.03461 | [0.03141, 0.03799] | 0.001677 | 20.63 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004762 | 0.004861 | 9.928e-05 | [-0.0007947, 0.0009373] | 0.0004416 | 0.2248 | 0.39906 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.97 | 93.42 | -0.4419 | [-0.5873, -0.3158] | 0.06912 | -6.393 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 268.3 [234.3, 303.9] | 77.89 [37.68, 125.8] | 458.8 [409.6, 508.8] | n/a | 7.278 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001601 [0.0007153, 0.002438] | 0.0001926 [9.792e-05, 0.0003113] | 0.00301 [0.001168, 0.004672] | n/a | 5.764 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.515 [2.24, 2.803] | 0.485 [0.2083, 0.842] | 4.544 [4.134, 4.952] | n/a | 2.515 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 346.5 [307.8, 387] | 94.73 [50.41, 146.6] | 598.3 [542.4, 655.3] | n/a | 9.602 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.194 [3.847, 4.553] | 0.7199 [0.4183, 1.097] | 7.667 [7.203, 8.145] | n/a | 4.194 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 485.9 [458.2, 515.3] | 277.3 [251, 305.2] | 694.6 [651.1, 738.4] | n/a | 14.01 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01628 [0.01458, 0.01805] | 0.001206 [0.0006243, 0.001901] | 0.03135 [0.02836, 0.0343] | n/a | 58.6 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.584 [1.416, 1.753] | 0.2041 [0.1516, 0.2653] | 2.965 [2.674, 3.257] | n/a | 1.584 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 488.7 [285, 795.3] | 102.7 [74.76, 127.5] | 874.6 [468.8, 1464] | n/a | 14.1 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03461 [0.03141, 0.03799] | 0.001109 [0.0005711, 0.001752] | 0.06811 [0.06313, 0.07356] | n/a | 124.6 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 77.89 [37.68, 125.8] | 0.0001926 [9.792e-05, 0.0003113] | 0.485 [0.2083, 0.842] | 94.73 [50.41, 146.6] | 0.7199 [0.4183, 1.097] | 277.3 [251, 305.2] | 0.001206 [0.0006243, 0.001901] | 0.2041 [0.1516, 0.2653] | 102.7 [74.76, 127.5] | 0.001109 [0.0005711, 0.001752] |
| slow | 600 | 458.8 [409.6, 508.8] | 0.00301 [0.001168, 0.004672] | 4.544 [4.134, 4.952] | 598.3 [542.4, 655.3] | 7.667 [7.203, 8.145] | 694.6 [651.1, 738.4] | 0.03135 [0.02836, 0.0343] | 2.965 [2.674, 3.257] | 874.6 [468.8, 1464] | 0.06811 [0.06313, 0.07356] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3955 [3842, 4072] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 268.3 [234.3, 303.9] | 346.5 [307.8, 387] | 485.9 [458.2, 515.3] | 488.7 [285, 795.3] |
| rebuffer_ratio (lower better) | 0.004762 [0.003334, 0.006405] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.001601 [0.0007153, 0.002438] | 9.928e-05 [-0.0007947, 0.0009373] | 0.01628 [0.01458, 0.01805] | 0.03461 [0.03141, 0.03799] |
| vmaf_mean | 92.97 [92.47, 93.45] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.515 [2.24, 2.803] | 4.194 [3.847, 4.553] | 1.584 [1.416, 1.753] | -0.4419 [-0.5873, -0.3158] |
| p1203_o46 | 4.054 [4.016, 4.093] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.2967 [0.2708, 0.3227] | 0.3731 [0.3417, 0.4052] | 0.4308 [0.4018, 0.46] | 0.5067 [0.4701, 0.5437] |
| stall_count (lower better) | 0.4083 [0.285, 0.5584] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4283 [0.3583, 0.4958] | 0.255 [0.1958, 0.3108] | 1.259 [1.147, 1.373] | 3.297 [3.06, 3.533] |
| stall_duration_s (lower better) | 0.5852 [0.3826, 0.8297] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.1543 [0.04491, 0.2537] | -0.01493 [-0.1284, 0.08788] | 1.761 [1.563, 1.965] | 7.172 [3.787, 12.27] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4129 [4022, 4239] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 180.2 [149.9, 212] | 244.8 [211.6, 280.2] | 153.1 [129.9, 177.5] | -207.2 [-234.8, -180.2] |
| switch_count (lower better) | 3.631 [3.415, 3.844] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 2.425 [2.172, 2.683] | 4.046 [3.688, 4.404] | 8.826 [8.472, 9.184] | 9.503 [9.057, 9.958] |
| switch_magnitude_rungs (lower better) | 6.66 [6.4, 6.918] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.997 [4.546, 5.471] | 8.771 [8.058, 9.492] | 10.61 [10.16, 11.06] | 11.49 [10.87, 12.13] |
| switch_magnitude_kbps (lower better) | 6292 [6010, 6579] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3984 [3569, 4404] | 5210 [4723, 5705] | 1.092e+04 [1.044e+04, 1.141e+04] | 1.298e+04 [1.23e+04, 1.37e+04] |
| yin_qoe_vmaf | 88.37 [87.34, 89.31] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 3.688 [3.27, 4.114] | 6.333 [5.793, 6.886] | 5.86 [5.362, 6.364] | 14.24 [7.499, 24.37] |
| worst_stall_s (lower better) | 0.2697 [0.209, 0.3357] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.1126 [0.05298, 0.171] | 0.03131 [-0.02965, 0.08989] | 1.057 [0.9251, 1.197] | 1.599 [1.293, 1.991] |
| worst_segment_vmaf | 63.44 [62.82, 64.03] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 6.881 [6.105, 7.662] | 19.31 [18.08, 20.53] | 5.403 [4.736, 6.07] | 0.1072 [-0.1527, 0.3624] |
| vmaf_p5 | 86.48 [85.63, 87.31] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 7.732 [6.959, 8.544] | 17.74 [16.57, 18.91] | 6.209 [5.595, 6.841] | -0.2396 [-0.4831, 0.009974] |
| worst_segment_bitrate_kbps | 559.7 [552.7, 566.5] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 93.13 [83.78, 102.5] | 198.4 [185.9, 211.1] | 91.04 [81.45, 100.7] | 9.998 [6.344, 13.68] |
| worst_switch_step_rungs (lower better) | 3.518 [3.431, 3.605] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.6167 [0.5575, 0.6758] | 1.145 [1.06, 1.229] | 0.3258 [0.2667, 0.385] | 0.5825 [0.535, 0.6317] |
| redownload_bytes (lower better) | 1.068e+06 [9.489e+05, 1.191e+06] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.18e+06 [1.96e+06, 2.398e+06] | 2.33e+06 [2.107e+06, 2.546e+06] | 3.353e+06 [3.123e+06, 3.586e+06] | 1.349e+06 [1.168e+06, 1.53e+06] |
| total_bytes (lower better) | 5.279e+07 [5.147e+07, 5.414e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 1.203e+06 [7.614e+05, 1.643e+06] | 2.35e+05 [-2.084e+05, 6.561e+05] | 2.692e+06 [2.286e+06, 3.107e+06] | 5.084e+06 [4.61e+06, 5.558e+06] |
| ssim_db_mean | 18.9 [18.79, 19] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.3343 [0.2954, 0.3748] | 0.5136 [0.4654, 0.5636] | 0.2477 [0.2225, 0.274] | -0.1532 [-0.1787, -0.1292] |
| ssim_db_abs_change (lower better) | 0.7272 [0.7209, 0.7339] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1151 [0.1044, 0.1259] | 0.2219 [0.2045, 0.2395] | -0.009487 [-0.01712, -0.001609] | -0.05197 [-0.06013, -0.04344] |
| puffer_objective | 17.95 [17.79, 18.11] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.5088 [0.4435, 0.5748] | 0.7251 [0.6499, 0.803] | 0.9427 [0.8549, 1.034] | 2.665 [1.316, 4.703] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.3221 [0.1466, 0.6186] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.151 (ub 1.327) | 0.6875 (ub 0.8137) | 6.321 (ub 7.017) | 11.41 (ub 12.05) |
| stall_duration_s_p99 | 11.42 [8.398, 29.91] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -1.357 (ub 2.152) | -4.841 (ub -2.328) | 6.864 (ub 15.08) | 23.37 (ub 40.25) |
| stall_duration_s_max | 80.4 [41.44, 80.4] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | -3.717 (ub -0.1298) | -5.952 (ub -0.1298) | 5.037 (ub 5.037) | 2101 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 1)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 12 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z).
- pooled / ssim_db_abs_change / fugu: ML advantage -0.05197, p 6.6e-35, Holm 5.3e-33
(uncorrected one-sided 0.05 cells, descriptive: 4 of 80)
(excluded cells, outside the gate family, descriptive: 12 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 268.3 [234.3, 303.9], p 0.0001 | 346.5 [307.8, 387], p 0.0001 | 485.9 [458.2, 515.3], p 0.0001 | 488.7 [285, 795.3], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 427.7 [384.3, 472.7], p 0.0001 | 554.9 [503, 607.9], p 0.0001 | 922.6 [882.9, 963.7], p 0.0001 | 1008 [794, 1322], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 275.3 [238.9, 313.2], p 0.0001 | 343.3 [302.3, 386.3], p 0.0001 | 591.6 [556.4, 628.8], p 0.0001 | 919 [513.2, 1532], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 219.4 [189.6, 250.2], p 0.0001 | 281.8 [248.7, 316.7], p 0.0001 | 398.3 [373.5, 424.7], p 0.0001 | 435 [231.1, 742.5], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
