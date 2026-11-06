# R15 SEL development gate (ho_k4; SEL rows, results_standin dir): PASS  [title corrected; content unchanged]

Candidate ho_k4. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git 6f48192f (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.35. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 360.2 | 17.66 | True |
| dashjs_throughput:rebuffer_ratio | 0.002796 | 7.09 | True |
| dashjs_throughput:vmaf_mean | 2.978 | 18.60 | True |
| dashjs_bola:yin_qoe_bitrate | 438.4 | 18.87 | True |
| dashjs_bola:vmaf_mean | 4.657 | 23.89 | True |
| robustmpc:yin_qoe_bitrate | 577.8 | 34.62 | True |
| robustmpc:rebuffer_ratio | 0.01747 | 20.07 | True |
| robustmpc:vmaf_mean | 2.048 | 20.28 | True |
| fugu:yin_qoe_bitrate | 580.5 | 4.35 | True |
| fugu:rebuffer_ratio | 0.0358 | 21.30 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001294 | 3.44 | - |
| (fugu:vmaf_mean, descriptive) | 0.02161 | 0.34 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -116.1, 95% CI [-139.1, -92.81]
- vmaf_p5 vs fugu: ML advantage -1.516, 95% CI [-1.859, -1.186]
- ssim_db_mean vs fugu: ML advantage -0.07052, 95% CI [-0.09298, -0.04795]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.93 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4047 | 3687 | 360.2 | [321.3, 400.8] | 20.4 | 17.66 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003567 | 0.006363 | 0.002796 | [0.002001, 0.003547] | 0.0003944 | 7.09 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.44 | 90.46 | 2.978 | [2.672, 3.298] | 0.1601 | 18.6 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4047 | 3609 | 438.4 | [393.3, 484.3] | 23.23 | 18.87 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.44 | 88.78 | 4.657 | [4.285, 5.045] | 0.1949 | 23.89 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4047 | 3469 | 577.8 | [544.6, 610.9] | 16.69 | 34.62 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003567 | 0.02104 | 0.01747 | [0.01575, 0.01923] | 0.0008706 | 20.07 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.44 | 91.39 | 2.048 | [1.851, 2.247] | 0.101 | 20.28 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4047 | 3467 | 580.5 | [375.7, 885.9] | 133.5 | 4.348 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003567 | 0.03937 | 0.0358 | [0.03259, 0.03918] | 0.001681 | 21.3 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003567 | 0.004861 | 0.001294 | [0.0005289, 0.002009] | 0.0003766 | 3.437 | 0.00110 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.44 | 93.42 | 0.02161 | [-0.1098, 0.1404] | 0.06392 | 0.3382 | 0.35296 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 360.2 [321.3, 400.8] | 35.5 [-8.053, 86.52] | 685 [631.5, 739.7] | n/a | 9.77 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002796 [0.002001, 0.003547] | 0.0002403 [0.0001283, 0.0003746] | 0.005352 [0.003792, 0.006856] | n/a | 10.07 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.978 [2.672, 3.298] | 0.326 [0.04678, 0.6859] | 5.63 [5.174, 6.083] | n/a | 2.978 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 438.4 [393.3, 484.3] | 52.34 [4.475, 107.2] | 824.5 [764.3, 886.7] | n/a | 12.15 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.657 [4.285, 5.045] | 0.5609 [0.2543, 0.9408] | 8.753 [8.267, 9.249] | n/a | 4.657 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 577.8 [544.6, 610.9] | 234.9 [207.8, 264.3] | 920.7 [875.6, 964.9] | n/a | 16.65 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01747 [0.01575, 0.01923] | 0.001253 [0.0006718, 0.001956] | 0.03369 [0.03088, 0.03656] | n/a | 62.9 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.048 [1.851, 2.247] | 0.04514 [-0.01004, 0.1077] | 4.051 [3.731, 4.374] | n/a | 2.048 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 580.5 [375.7, 885.9] | 60.29 [40.66, 78.98] | 1101 [694.1, 1683] | n/a | 16.75 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.0358 [0.03259, 0.03918] | 0.001157 [0.0006125, 0.001806] | 0.07045 [0.06556, 0.07583] | n/a | 128.9 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 35.5 [-8.053, 86.52] | 0.0002403 [0.0001283, 0.0003746] | 0.326 [0.04678, 0.6859] | 52.34 [4.475, 107.2] | 0.5609 [0.2543, 0.9408] | 234.9 [207.8, 264.3] | 0.001253 [0.0006718, 0.001956] | 0.04514 [-0.01004, 0.1077] | 60.29 [40.66, 78.98] | 0.001157 [0.0006125, 0.001806] |
| slow | 600 | 685 [631.5, 739.7] | 0.005352 [0.003792, 0.006856] | 5.63 [5.174, 6.083] | 824.5 [764.3, 886.7] | 8.753 [8.267, 9.249] | 920.7 [875.6, 964.9] | 0.03369 [0.03088, 0.03656] | 4.051 [3.731, 4.374] | 1101 [694.1, 1683] | 0.07045 [0.06556, 0.07583] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4047 [3942, 4155] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 360.2 [321.3, 400.8] | 438.4 [393.3, 484.3] | 577.8 [544.6, 610.9] | 580.5 [375.7, 885.9] |
| rebuffer_ratio (lower better) | 0.003567 [0.002295, 0.005047] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002796 [0.002001, 0.003547] | 0.001294 [0.0005289, 0.002009] | 0.01747 [0.01575, 0.01923] | 0.0358 [0.03259, 0.03918] |
| vmaf_mean | 93.44 [93, 93.85] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.978 [2.672, 3.298] | 4.657 [4.285, 5.045] | 2.048 [1.851, 2.247] | 0.02161 [-0.1098, 0.1404] |
| p1203_o46 | 4.111 [4.075, 4.146] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.353 [0.3245, 0.3818] | 0.4293 [0.3953, 0.4644] | 0.4871 [0.4554, 0.5184] | 0.563 [0.5237, 0.6026] |
| stall_count (lower better) | 0.35 [0.2308, 0.4992] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4867 [0.4133, 0.56] | 0.3133 [0.2517, 0.3717] | 1.317 [1.204, 1.432] | 3.355 [3.117, 3.592] |
| stall_duration_s (lower better) | 0.4405 [0.2659, 0.6498] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.299 [0.1998, 0.3917] | 0.1297 [0.03283, 0.2193] | 1.905 [1.707, 2.111] | 7.317 [3.928, 12.41] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4220 [4121, 4321] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 271.3 [236.9, 307.5] | 335.9 [297.5, 375.5] | 244.1 [220.4, 267.8] | -116.1 [-139.1, -92.81] |
| switch_count (lower better) | 4.357 [4.139, 4.578] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.699 [1.431, 1.967] | 3.32 [2.952, 3.686] | 8.1 [7.753, 8.447] | 8.777 [8.374, 9.179] |
| switch_magnitude_rungs (lower better) | 6.977 [6.772, 7.188] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.681 [4.215, 5.152] | 8.454 [7.728, 9.183] | 10.29 [9.861, 10.72] | 11.17 [10.6, 11.74] |
| switch_magnitude_kbps (lower better) | 6486 [6306, 6668] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3791 [3379, 4214] | 5016 [4522, 5498] | 1.072e+04 [1.027e+04, 1.118e+04] | 1.279e+04 [1.216e+04, 1.344e+04] |
| yin_qoe_vmaf | 89.22 [88.27, 90.08] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.544 [4.107, 4.999] | 7.189 [6.62, 7.768] | 6.716 [6.179, 7.261] | 15.1 [8.352, 25.22] |
| worst_stall_s (lower better) | 0.1596 [0.1171, 0.2069] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.2227 [0.1727, 0.2754] | 0.1414 [0.09539, 0.1877] | 1.167 [1.034, 1.309] | 1.709 [1.401, 2.103] |
| worst_segment_vmaf | 63.8 [63.21, 64.35] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.245 [6.448, 8.048] | 19.67 [18.44, 20.91] | 5.767 [5.104, 6.433] | 0.471 [0.2179, 0.7186] |
| vmaf_p5 | 85.21 [84.35, 86.03] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 6.456 [5.65, 7.293] | 16.46 [15.31, 17.61] | 4.932 [4.285, 5.596] | -1.516 [-1.859, -1.186] |
| worst_segment_bitrate_kbps | 560.7 [553.8, 567.5] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 94.07 [84.66, 103.5] | 199.3 [186.8, 212] | 91.99 [82.52, 101.4] | 10.94 [7.478, 14.59] |
| worst_switch_step_rungs (lower better) | 3.213 [3.137, 3.289] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.9208 [0.8583, 0.9833] | 1.449 [1.363, 1.535] | 0.63 [0.5683, 0.6917] | 0.8867 [0.8325, 0.9417] |
| redownload_bytes (lower better) | 3.498e+05 [3.303e+05, 3.691e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.899e+06 [2.651e+06, 3.147e+06] | 3.048e+06 [2.792e+06, 3.302e+06] | 4.072e+06 [3.808e+06, 4.337e+06] | 2.068e+06 [1.89e+06, 2.244e+06] |
| total_bytes (lower better) | 5.315e+07 [5.19e+07, 5.441e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 8.39e+05 [4.284e+05, 1.237e+06] | -1.295e+05 [-5.386e+05, 2.651e+05] | 2.328e+06 [1.99e+06, 2.666e+06] | 4.719e+06 [4.315e+06, 5.125e+06] |
| ssim_db_mean | 18.98 [18.89, 19.07] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.417 [0.373, 0.4638] | 0.5963 [0.5422, 0.6519] | 0.3304 [0.3021, 0.3585] | -0.07052 [-0.09298, -0.04795] |
| ssim_db_abs_change (lower better) | 0.6797 [0.6736, 0.6861] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1626 [0.1499, 0.1753] | 0.2695 [0.25, 0.2889] | 0.03806 [0.02861, 0.04751] | -0.004429 [-0.0138, 0.005013] |
| puffer_objective | 18.14 [17.99, 18.28] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.696 [0.6268, 0.7664] | 0.9123 [0.8304, 0.9949] | 1.13 [1.033, 1.229] | 2.852 [1.499, 4.886] |
| ssim_db_switch_part (lower better) | 0.1597 [0.1562, 0.1635] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1556 [0.1428, 0.1687] | 0.2822 [0.2609, 0.3037] | 0.1749 [0.1654, 0.1845] | 0.1693 [0.1575, 0.1815] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0 [0, 0.2042] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.473 (ub 1.63) | 1.01 (ub 1.079) | 6.643 (ub 7.325) | 11.73 (ub 12.35) |
| stall_duration_s_p99 | 10.13 [4.545, 25.39] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -0.06694 (ub 4.766) | -3.551 (ub 1.322) | 8.154 (ub 14.31) | 24.66 (ub 40.34) |
| stall_duration_s_max | 59.4 [33.61, 59.4] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 17.28 (ub 17.28) | 15.05 (ub 15.05) | 26.04 (ub 26.04) | 2122 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 360.2 [321.3, 400.8], p 0.0001 | 438.4 [393.3, 484.3], p 0.0001 | 577.8 [544.6, 610.9], p 0.0001 | 580.5 [375.7, 885.9], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 511.8 [461.7, 562.9], p 0.0001 | 639 [577.8, 698.8], p 0.0001 | 1007 [960.7, 1053], p 0.0001 | 1092 [875.9, 1406], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 375.8 [335, 418.3], p 0.0001 | 443.9 [396.4, 491.9], p 0.0001 | 692.1 [651, 733.6], p 0.0001 | 1020 [612.4, 1631], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 295.8 [262.4, 331.1], p 0.0001 | 358.2 [319.3, 397.6], p 0.0001 | 474.7 [445.3, 504.1], p 0.0001 | 511.4 [307, 817.5], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
