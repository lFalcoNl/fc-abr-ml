# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate f100_l160_j2. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 90f7ccbe478ddf0f from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.60. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 260.3 | 14.25 | True |
| dashjs_throughput:rebuffer_ratio | 0.002343 | 5.21 | True |
| dashjs_throughput:vmaf_mean | 2.279 | 16.37 | True |
| dashjs_bola:yin_qoe_bitrate | 338.5 | 16.63 | True |
| dashjs_bola:vmaf_mean | 3.958 | 22.38 | True |
| robustmpc:yin_qoe_bitrate | 477.9 | 31.62 | True |
| robustmpc:rebuffer_ratio | 0.01702 | 18.98 | True |
| robustmpc:vmaf_mean | 1.349 | 16.45 | True |
| fugu:yin_qoe_bitrate | 480.6 | 3.60 | True |
| fugu:rebuffer_ratio | 0.03535 | 20.64 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0008407 | 1.87 | - |
| (fugu:vmaf_mean, descriptive) | -0.6774 | -8.63 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -221.9, 95% CI [-252.3, -192.7]
- worst_segment_vmaf vs fugu: ML advantage -0.8716, 95% CI [-1.193, -0.5699]
- vmaf_p5 vs fugu: ML advantage -1.345, 95% CI [-1.589, -1.107]
- ssim_db_mean vs fugu: ML advantage -0.1792, 95% CI [-0.2067, -0.153]
- ssim_db_abs_change vs robustmpc: ML advantage -0.01756, 95% CI [-0.02516, -0.009835]
- ssim_db_abs_change vs fugu: ML advantage -0.06005, 95% CI [-0.06833, -0.05143]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.61 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 90f7ccbe478ddf0f.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3947 | 3687 | 260.3 | [224.8, 296.4] | 18.27 | 14.25 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.00402 | 0.006363 | 0.002343 | [0.001432, 0.003199] | 0.00045 | 5.206 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.74 | 90.46 | 2.279 | [2.017, 2.559] | 0.1393 | 16.37 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3947 | 3609 | 338.5 | [298.8, 378.8] | 20.36 | 16.63 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.74 | 88.78 | 3.958 | [3.613, 4.312] | 0.1768 | 22.38 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3947 | 3469 | 477.9 | [449, 508.2] | 15.11 | 31.62 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.00402 | 0.02104 | 0.01702 | [0.01528, 0.01882] | 0.0008968 | 18.98 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.74 | 91.39 | 1.349 | [1.191, 1.509] | 0.08201 | 16.45 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3947 | 3467 | 480.6 | [274.9, 786.7] | 133.6 | 3.598 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.00402 | 0.03937 | 0.03535 | [0.03207, 0.03879] | 0.001712 | 20.64 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.00402 | 0.004861 | 0.0008407 | [-7.394e-05, 0.001683] | 0.0004495 | 1.87 | 0.03470 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.74 | 93.42 | -0.6774 | [-0.8389, -0.5324] | 0.07851 | -8.628 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 260.3 [224.8, 296.4] | 73.37 [32.04, 121.9] | 447.3 [395.3, 498.7] | n/a | 7.061 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002343 [0.001432, 0.003199] | 0.000157 [4.477e-05, 0.0002882] | 0.004528 [0.002739, 0.006207] | n/a | 8.433 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.279 [2.017, 2.559] | 0.482 [0.2015, 0.8453] | 4.076 [3.681, 4.476] | n/a | 2.279 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 338.5 [298.8, 378.8] | 90.21 [45.82, 142.5] | 586.8 [529.8, 643.9] | n/a | 9.38 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.958 [3.613, 4.312] | 0.7169 [0.4138, 1.096] | 7.199 [6.74, 7.679] | n/a | 3.958 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 477.9 [449, 508.2] | 272.8 [245.3, 302] | 683.1 [636.2, 729.5] | n/a | 13.78 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01702 [0.01528, 0.01882] | 0.00117 [0.0005942, 0.001863] | 0.03287 [0.02989, 0.03585] | n/a | 61.27 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.349 [1.191, 1.509] | 0.2011 [0.1471, 0.264] | 2.497 [2.217, 2.784] | n/a | 1.349 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 480.6 [274.9, 786.7] | 98.16 [67.28, 125.6] | 863.1 [455.4, 1452] | n/a | 13.86 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03535 [0.03207, 0.03879] | 0.001073 [0.0005418, 0.001708] | 0.06963 [0.06448, 0.07521] | n/a | 127.3 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 73.37 [32.04, 121.9] | 0.000157 [4.477e-05, 0.0002882] | 0.482 [0.2015, 0.8453] | 90.21 [45.82, 142.5] | 0.7169 [0.4138, 1.096] | 272.8 [245.3, 302] | 0.00117 [0.0005942, 0.001863] | 0.2011 [0.1471, 0.264] | 98.16 [67.28, 125.6] | 0.001073 [0.0005418, 0.001708] |
| slow | 600 | 447.3 [395.3, 498.7] | 0.004528 [0.002739, 0.006207] | 4.076 [3.681, 4.476] | 586.8 [529.8, 643.9] | 7.199 [6.74, 7.679] | 683.1 [636.2, 729.5] | 0.03287 [0.02989, 0.03585] | 2.497 [2.217, 2.784] | 863.1 [455.4, 1452] | 0.06963 [0.06448, 0.07521] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3947 [3834, 4064] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 260.3 [224.8, 296.4] | 338.5 [298.8, 378.8] | 477.9 [449, 508.2] | 480.6 [274.9, 786.7] |
| rebuffer_ratio (lower better) | 0.00402 [0.002716, 0.005518] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002343 [0.001432, 0.003199] | 0.0008407 [-7.394e-05, 0.001683] | 0.01702 [0.01528, 0.01882] | 0.03535 [0.03207, 0.03879] |
| vmaf_mean | 92.74 [92.21, 93.25] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.279 [2.017, 2.559] | 3.958 [3.613, 4.312] | 1.349 [1.191, 1.509] | -0.6774 [-0.8389, -0.5324] |
| p1203_o46 | 4.058 [4.019, 4.096] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3003 [0.2742, 0.3263] | 0.3767 [0.345, 0.4087] | 0.4344 [0.4051, 0.4632] | 0.5103 [0.4734, 0.5472] |
| stall_count (lower better) | 0.3258 [0.215, 0.4658] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.5108 [0.4458, 0.5775] | 0.3375 [0.2833, 0.3908] | 1.342 [1.231, 1.455] | 3.379 [3.138, 3.618] |
| stall_duration_s (lower better) | 0.4854 [0.3111, 0.6904] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2541 [0.1335, 0.3773] | 0.08482 [-0.0444, 0.2095] | 1.861 [1.646, 2.084] | 7.272 [3.878, 12.38] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4114 [4006, 4224] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 165.5 [132.8, 197.5] | 230 [195.9, 265] | 138.3 [114.3, 163.4] | -221.9 [-252.3, -192.7] |
| switch_count (lower better) | 3.61 [3.4, 3.822] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 2.446 [2.193, 2.701] | 4.067 [3.711, 4.413] | 8.847 [8.502, 9.197] | 9.524 [9.081, 9.968] |
| switch_magnitude_rungs (lower better) | 6.812 [6.548, 7.086] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.846 [4.386, 5.309] | 8.619 [7.912, 9.334] | 10.46 [10.02, 10.91] | 11.34 [10.72, 11.97] |
| switch_magnitude_kbps (lower better) | 6255 [5995, 6521] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 4022 [3613, 4439] | 5248 [4751, 5736] | 1.096e+04 [1.048e+04, 1.144e+04] | 1.302e+04 [1.233e+04, 1.373e+04] |
| yin_qoe_vmaf | 88.27 [87.26, 89.18] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 3.586 [3.159, 4.024] | 6.231 [5.676, 6.783] | 5.758 [5.258, 6.272] | 14.14 [7.399, 24.27] |
| worst_stall_s (lower better) | 0.2326 [0.1736, 0.2958] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.1497 [0.08842, 0.2117] | 0.0684 [0.008505, 0.1258] | 1.094 [0.9583, 1.236] | 1.636 [1.324, 2.027] |
| worst_segment_vmaf | 62.46 [61.74, 63.15] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 5.902 [5.152, 6.687] | 18.33 [17.11, 19.55] | 4.425 [3.773, 5.071] | -0.8716 [-1.193, -0.5699] |
| vmaf_p5 | 85.38 [84.45, 86.29] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 6.627 [5.881, 7.412] | 16.63 [15.49, 17.76] | 5.103 [4.525, 5.697] | -1.345 [-1.589, -1.107] |
| worst_segment_bitrate_kbps | 549.5 [541.7, 557.1] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 82.93 [73.94, 92.14] | 188.2 [175.7, 200.8] | 80.85 [71.62, 90.08] | -0.1967 [-3.986, 3.52] |
| worst_switch_step_rungs (lower better) | 3.5 [3.412, 3.588] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.6342 [0.5708, 0.6992] | 1.163 [1.071, 1.255] | 0.3433 [0.285, 0.4008] | 0.6 [0.5442, 0.6575] |
| redownload_bytes (lower better) | 8.263e+05 [7.36e+05, 9.197e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.422e+06 [2.203e+06, 2.643e+06] | 2.572e+06 [2.345e+06, 2.793e+06] | 3.596e+06 [3.361e+06, 3.837e+06] | 1.591e+06 [1.425e+06, 1.753e+06] |
| total_bytes (lower better) | 5.237e+07 [5.104e+07, 5.372e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 1.625e+06 [1.171e+06, 2.07e+06] | 6.568e+05 [2.116e+05, 1.086e+06] | 3.114e+06 [2.697e+06, 3.538e+06] | 5.505e+06 [5.005e+06, 6.005e+06] |
| ssim_db_mean | 18.87 [18.76, 18.98] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.3083 [0.2687, 0.3494] | 0.4876 [0.4396, 0.5366] | 0.2217 [0.1957, 0.2481] | -0.1792 [-0.2067, -0.153] |
| ssim_db_abs_change (lower better) | 0.7353 [0.7283, 0.7426] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.107 [0.09634, 0.1178] | 0.2138 [0.1966, 0.2314] | -0.01756 [-0.02516, -0.009835] | -0.06005 [-0.06833, -0.05143] |
| puffer_objective | 17.96 [17.8, 18.11] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.5148 [0.4448, 0.5851] | 0.7311 [0.6509, 0.8123] | 0.9487 [0.8574, 1.044] | 2.671 [1.319, 4.702] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1935 [0.04855, 0.3716] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.279 (ub 1.47) | 0.816 (ub 0.9404) | 6.449 (ub 7.187) | 11.53 (ub 12.21) |
| stall_duration_s_p99 | 11.3 [5.818, 28.35] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -1.238 (ub 4.249) | -4.722 (ub -1.865e-05) | 6.983 (ub 15.8) | 23.49 (ub 41.68) |
| stall_duration_s_max | 55.05 [41.1, 55.05] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 21.62 (ub 32.93) | 19.39 (ub 30.69) | 30.38 (ub 41.68) | 2126 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 12 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z).
- pooled / ssim_db_abs_change / robustmpc: ML advantage -0.01756, p 3.7e-06, Holm 0.0003
- pooled / ssim_db_abs_change / fugu: ML advantage -0.06005, p 9.8e-45, Holm 7.9e-43
(uncorrected one-sided 0.05 cells, descriptive: 4 of 80)
(excluded cells, outside the gate family, descriptive: 12 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 260.3 [224.8, 296.4], p 0.0001 | 338.5 [298.8, 378.8], p 0.0001 | 477.9 [449, 508.2], p 0.0001 | 480.6 [274.9, 786.7], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 421.2 [376.6, 466.7], p 0.0001 | 548.4 [495.2, 601.8], p 0.0001 | 916.1 [874.3, 958.6], p 0.0001 | 1002 [785.5, 1314], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 273.2 [234.9, 311.7], p 0.0001 | 341.3 [298.8, 384.3], p 0.0001 | 589.6 [552.6, 628.3], p 0.0001 | 917 [509.4, 1528], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 212 [180.9, 243.1], p 0.0001 | 274.3 [240, 309.3], p 0.0001 | 390.9 [364.8, 417.9], p 0.0001 | 427.5 [222.3, 734.4], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
