# R15 SEL development gate (s2_r150; SEL rows, results_standin dir): FAIL  [title corrected; content unchanged]

Candidate s2_r150. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.66. analysis14 gate: primary_all_rejected True, secondary_ok False (4 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 455.6 | 18.51 | True |
| dashjs_throughput:rebuffer_ratio | 0.001789 | 3.66 | True |
| dashjs_throughput:vmaf_mean | 3.038 | 18.67 | True |
| dashjs_bola:yin_qoe_bitrate | 533.8 | 19.32 | True |
| dashjs_bola:vmaf_mean | 4.716 | 23.81 | True |
| robustmpc:yin_qoe_bitrate | 673.2 | 31.89 | True |
| robustmpc:rebuffer_ratio | 0.01647 | 18.55 | True |
| robustmpc:vmaf_mean | 2.107 | 20.44 | True |
| fugu:yin_qoe_bitrate | 676 | 5.07 | True |
| fugu:rebuffer_ratio | 0.0348 | 21.10 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0002867 | 0.59 | - |
| (fugu:vmaf_mean, descriptive) | 0.08093 | 1.25 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- vmaf_p5 vs fugu: ML advantage -2.58, 95% CI [-2.932, -2.241]
- redownload_bytes vs fugu: ML advantage -9.944e+05, 95% CI [-1.338e+06, -6.536e+05]
- total_bytes vs dashjs_throughput: ML advantage -3.759e+06, 95% CI [-4.16e+06, -3.377e+06]
- total_bytes vs dashjs_bola: ML advantage -4.727e+06, 95% CI [-5.136e+06, -4.347e+06]
- total_bytes vs robustmpc: ML advantage -2.27e+06, 95% CI [-2.587e+06, -1.944e+06]
- ssim_db_abs_change vs fugu: ML advantage -0.02121, 95% CI [-0.03005, -0.01214]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.27 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4143 | 3687 | 455.6 | [407.8, 504.6] | 24.62 | 18.51 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004574 | 0.006363 | 0.001789 | [0.0007734, 0.002683] | 0.0004885 | 3.661 | 0.00080 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.5 | 90.46 | 3.038 | [2.726, 3.361] | 0.1627 | 18.67 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4143 | 3609 | 533.8 | [479.3, 588.4] | 27.63 | 19.32 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.5 | 88.78 | 4.716 | [4.334, 5.11] | 0.1981 | 23.81 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4143 | 3469 | 673.2 | [632.2, 714.7] | 21.11 | 31.89 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004574 | 0.02104 | 0.01647 | [0.01471, 0.01824] | 0.0008876 | 18.55 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.5 | 91.39 | 2.107 | [1.906, 2.312] | 0.1031 | 20.44 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4143 | 3467 | 676 | [471.2, 979.9] | 133.3 | 5.071 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004574 | 0.03937 | 0.0348 | [0.03166, 0.03809] | 0.001649 | 21.1 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004574 | 0.004861 | 0.0002867 | [-0.000736, 0.00118] | 0.0004889 | 0.5864 | 0.26737 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.5 | 93.42 | 0.08093 | [-0.05088, 0.2009] | 0.06452 | 1.254 | 0.11169 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 455.6 [407.8, 504.6] | -5.934 [-52.97, 47.73] | 917.2 [852.5, 983.3] | n/a | 12.36 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001789 [0.0007734, 0.002683] | 0.0002266 [0.0001148, 0.0003621] | 0.003351 [0.001244, 0.005123] | n/a | 6.439 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.038 [2.726, 3.361] | 0.2121 [-0.07031, 0.5761] | 5.863 [5.405, 6.311] | n/a | 3.038 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 533.8 [479.3, 588.4] | 10.91 [-40.54, 68.81] | 1057 [984.8, 1130] | n/a | 14.79 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.716 [4.334, 5.11] | 0.447 [0.1392, 0.8283] | 8.986 [8.498, 9.478] | n/a | 4.716 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 673.2 [632.2, 714.7] | 193.5 [162.6, 226.2] | 1153 [1098, 1209] | n/a | 19.4 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01647 [0.01471, 0.01824] | 0.00124 [0.0006573, 0.001938] | 0.03169 [0.02866, 0.03469] | n/a | 59.27 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.107 [1.906, 2.312] | -0.06877 [-0.1269, -0.003822] | 4.283 [3.97, 4.606] | n/a | 2.107 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 676 [471.2, 979.9] | 18.86 [2.838, 35.99] | 1333 [928.8, 1915] | n/a | 19.5 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.0348 [0.03166, 0.03809] | 0.001143 [0.0005974, 0.001797] | 0.06845 [0.06361, 0.0738] | n/a | 125.3 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | -5.934 [-52.97, 47.73] | 0.0002266 [0.0001148, 0.0003621] | 0.2121 [-0.07031, 0.5761] | 10.91 [-40.54, 68.81] | 0.447 [0.1392, 0.8283] | 193.5 [162.6, 226.2] | 0.00124 [0.0006573, 0.001938] | -0.06877 [-0.1269, -0.003822] | 18.86 [2.838, 35.99] | 0.001143 [0.0005974, 0.001797] |
| slow | 600 | 917.2 [852.5, 983.3] | 0.003351 [0.001244, 0.005123] | 5.863 [5.405, 6.311] | 1057 [984.8, 1130] | 8.986 [8.498, 9.478] | 1153 [1098, 1209] | 0.03169 [0.02866, 0.03469] | 4.283 [3.97, 4.606] | 1333 [928.8, 1915] | 0.06845 [0.06361, 0.0738] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4143 [4040, 4247] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 455.6 [407.8, 504.6] | 533.8 [479.3, 588.4] | 673.2 [632.2, 714.7] | 676 [471.2, 979.9] |
| rebuffer_ratio (lower better) | 0.004574 [0.003131, 0.006237] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.001789 [0.0007734, 0.002683] | 0.0002867 [-0.000736, 0.00118] | 0.01647 [0.01471, 0.01824] | 0.0348 [0.03166, 0.03809] |
| vmaf_mean | 93.5 [93.06, 93.91] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 3.038 [2.726, 3.361] | 4.716 [4.334, 5.11] | 2.107 [1.906, 2.312] | 0.08093 [-0.05088, 0.2009] |
| p1203_o46 | 4.098 [4.06, 4.134] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3398 [0.311, 0.3687] | 0.4162 [0.381, 0.4511] | 0.4739 [0.4417, 0.5054] | 0.5498 [0.5105, 0.5888] |
| stall_count (lower better) | 0.4542 [0.3283, 0.6058] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.3825 [0.3033, 0.4617] | 0.2092 [0.1375, 0.2775] | 1.213 [1.099, 1.329] | 3.251 [3.019, 3.483] |
| stall_duration_s (lower better) | 0.5728 [0.3609, 0.8205] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.1666 [0.01276, 0.2875] | -0.002627 [-0.1613, 0.1201] | 1.773 [1.551, 1.992] | 7.185 [3.796, 12.26] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4337 [4243, 4432] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 387.7 [345.7, 430.9] | 452.3 [406.2, 499.2] | 360.5 [330.5, 390.8] | 0.2862 [-20.44, 20.56] |
| switch_count (lower better) | 5.207 [4.982, 5.442] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 0.8483 [0.5583, 1.137] | 2.469 [2.084, 2.859] | 7.249 [6.897, 7.6] | 7.927 [7.529, 8.317] |
| switch_magnitude_rungs (lower better) | 7.686 [7.436, 7.939] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 3.972 [3.501, 4.444] | 7.745 [7.013, 8.47] | 9.584 [9.166, 10.01] | 10.46 [9.931, 11.01] |
| switch_magnitude_kbps (lower better) | 7170 [6962, 7381] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3107 [2698, 3522] | 4333 [3847, 4812] | 1.004e+04 [9590, 1.05e+04] | 1.211e+04 [1.15e+04, 1.273e+04] |
| yin_qoe_vmaf | 88.97 [87.96, 89.88] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.293 [3.813, 4.77] | 6.938 [6.339, 7.545] | 6.465 [5.913, 7.017] | 14.85 [8.098, 24.94] |
| worst_stall_s (lower better) | 0.2396 [0.1747, 0.313] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.1427 [0.07096, 0.2113] | 0.06141 [-0.00742, 0.1261] | 1.087 [0.9505, 1.235] | 1.629 [1.325, 2.017] |
| worst_segment_vmaf | 63.65 [63.04, 64.21] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.09 [6.299, 7.878] | 19.52 [18.29, 20.75] | 5.612 [4.952, 6.277] | 0.3159 [0.06362, 0.5648] |
| vmaf_p5 | 84.14 [83.3, 84.98] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 5.392 [4.6, 6.202] | 15.4 [14.26, 16.53] | 3.869 [3.236, 4.525] | -2.58 [-2.932, -2.241] |
| worst_segment_bitrate_kbps | 556.6 [549.5, 563.4] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 89.95 [80.74, 99.25] | 195.2 [182.8, 207.7] | 87.87 [78.66, 97.04] | 6.821 [3.34, 10.41] |
| worst_switch_step_rungs (lower better) | 2.709 [2.66, 2.758] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 1.425 [1.362, 1.489] | 1.953 [1.882, 2.027] | 1.134 [1.067, 1.202] | 1.391 [1.334, 1.448] |
| redownload_bytes (lower better) | 3.412e+06 [3.199e+06, 3.621e+06] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | -1.635e+05 [-5.68e+05, 2.309e+05] | -1.381e+04 [-4.213e+05, 3.853e+05] | 1.01e+06 [6e+05, 1.422e+06] | -9.944e+05 [-1.338e+06, -6.536e+05] |
| total_bytes (lower better) | 5.775e+07 [5.642e+07, 5.908e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | -3.759e+06 [-4.16e+06, -3.377e+06] | -4.727e+06 [-5.136e+06, -4.347e+06] | -2.27e+06 [-2.587e+06, -1.944e+06] | 1.217e+05 [-2.646e+05, 5.009e+05] |
| ssim_db_mean | 19.04 [18.95, 19.13] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.4815 [0.4335, 0.5312] | 0.6608 [0.6033, 0.7199] | 0.3949 [0.364, 0.4262] | -0.006046 [-0.02749, 0.01441] |
| ssim_db_abs_change (lower better) | 0.6965 [0.6895, 0.7037] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1459 [0.1337, 0.1583] | 0.2527 [0.2337, 0.2715] | 0.02128 [0.01246, 0.0302] | -0.02121 [-0.03005, -0.01214] |
| puffer_objective | 18.13 [17.97, 18.28] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.6911 [0.6066, 0.7715] | 0.9074 [0.8115, 1.002] | 1.125 [1.019, 1.231] | 2.847 [1.496, 4.873] |
| ssim_db_switch_part (lower better) | 0.1871 [0.1816, 0.1928] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1282 [0.1147, 0.1417] | 0.2548 [0.2331, 0.2764] | 0.1475 [0.1377, 0.1571] | 0.1419 [0.1307, 0.1535] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.3954 [0.207, 0.7744] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.078 (ub 1.292) | 0.6141 (ub 0.7774) | 6.247 (ub 6.923) | 11.33 (ub 11.95) |
| stall_duration_s_p99 | 8.971 [5.573, 32.19] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 1.095 (ub 3.609) | -2.389 (ub 0.4869) | 9.316 (ub 13.16) | 25.82 (ub 40.95) |
| stall_duration_s_max | 72.85 [43.75, 72.85] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 3.825 (ub 10.78) | 1.59 (ub 8.55) | 12.58 (ub 19.54) | 2109 (ub 2126) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 4)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / redownload_bytes / fugu: ML advantage -9.944e+05, p 5.6e-09, Holm 4.3e-07
- pooled / total_bytes / dashjs_throughput: ML advantage -3.759e+06, p 6e-78, Holm 4.7e-76
- pooled / total_bytes / dashjs_bola: ML advantage -4.727e+06, p 3.3e-120, Holm 2.6e-118
- pooled / total_bytes / robustmpc: ML advantage -2.27e+06, p 8.9e-44, Holm 7e-42
(uncorrected one-sided 0.05 cells, descriptive: 6 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 2 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 455.6 [407.8, 504.6], p 0.0001 | 533.8 [479.3, 588.4], p 0.0001 | 673.2 [632.2, 714.7], p 0.0001 | 676 [471.2, 979.9], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 579.9 [521, 640.5], p 0.0001 | 707.1 [637.9, 775.8], p 0.0001 | 1075 [1020, 1130], p 0.0001 | 1160 [942.6, 1474], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 463.3 [412.2, 515.6], p 0.0001 | 531.4 [473.4, 589], p 0.0001 | 779.6 [729.5, 829.4], p 0.0001 | 1107 [699.9, 1713], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 379 [337.5, 421.7], p 0.0001 | 441.4 [394.2, 488.6], p 0.0001 | 557.9 [520.9, 594.9], p 0.0001 | 594.6 [390.2, 898.8], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
