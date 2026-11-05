# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate f100_l40_j2_hys5. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 90f7ccbe478ddf0f from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.25. analysis14 gate: primary_all_rejected True, secondary_ok False (1 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 265 | 13.97 | True |
| dashjs_throughput:rebuffer_ratio | 0.001416 | 3.25 | True |
| dashjs_throughput:vmaf_mean | 2.468 | 16.94 | True |
| dashjs_bola:yin_qoe_bitrate | 343.2 | 16.12 | True |
| dashjs_bola:vmaf_mean | 4.147 | 22.79 | True |
| robustmpc:yin_qoe_bitrate | 482.6 | 30.21 | True |
| robustmpc:rebuffer_ratio | 0.01609 | 17.85 | True |
| robustmpc:vmaf_mean | 1.538 | 17.55 | True |
| fugu:yin_qoe_bitrate | 485.3 | 3.63 | True |
| fugu:rebuffer_ratio | 0.03442 | 20.45 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | -8.625e-05 | -0.18 | - |
| (fugu:vmaf_mean, descriptive) | -0.4883 | -6.86 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -235.7, 95% CI [-267.5, -205.3]
- vmaf_p5 vs fugu: ML advantage -0.3768, 95% CI [-0.6162, -0.1398]
- ssim_db_mean vs fugu: ML advantage -0.1724, 95% CI [-0.2004, -0.1461]
- ssim_db_abs_change vs fugu: ML advantage -0.03987, 95% CI [-0.048, -0.0313]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3952 | 3687 | 265 | [228.2, 302.8] | 18.97 | 13.97 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004947 | 0.006363 | 0.001416 | [0.0005135, 0.002211] | 0.000436 | 3.247 | 0.00160 | 0.00160 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.93 | 90.46 | 2.468 | [2.193, 2.762] | 0.1457 | 16.94 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3952 | 3609 | 343.2 | [302.3, 385.7] | 21.28 | 16.12 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.93 | 88.78 | 4.147 | [3.796, 4.507] | 0.1819 | 22.79 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3952 | 3469 | 482.6 | [451.9, 514.6] | 15.98 | 30.21 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004947 | 0.02104 | 0.01609 | [0.01433, 0.01791] | 0.0009014 | 17.85 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.93 | 91.39 | 1.538 | [1.366, 1.711] | 0.08762 | 17.55 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3952 | 3467 | 485.3 | [280.6, 794.9] | 133.5 | 3.634 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004947 | 0.03937 | 0.03442 | [0.03122, 0.03784] | 0.001683 | 20.45 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004947 | 0.004861 | -8.625e-05 | [-0.001104, 0.0008126] | 0.0004914 | -0.1755 | 0.54385 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.93 | 93.42 | -0.4883 | [-0.6357, -0.3562] | 0.07116 | -6.862 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 265 [228.2, 302.8] | 59.81 [17.63, 109.7] | 470.2 [415.7, 523.8] | n/a | 7.187 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001416 [0.0005135, 0.002211] | 0.000192 [8.232e-05, 0.000326] | 0.002639 [0.0007649, 0.004265] | n/a | 5.096 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.468 [2.193, 2.762] | 0.4599 [0.1802, 0.8239] | 4.477 [4.056, 4.899] | n/a | 2.468 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 343.2 [302.3, 385.7] | 76.66 [31.81, 129.3] | 609.7 [548, 671.6] | n/a | 9.51 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.147 [3.796, 4.507] | 0.6948 [0.3938, 1.074] | 7.6 [7.126, 8.085] | n/a | 4.147 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 482.6 [451.9, 514.6] | 259.2 [230.8, 288.2] | 705.9 [656.3, 756.1] | n/a | 13.91 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01609 [0.01433, 0.01791] | 0.001205 [0.000621, 0.001905] | 0.03098 [0.02793, 0.03406] | n/a | 57.93 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.538 [1.366, 1.711] | 0.1791 [0.1251, 0.2418] | 2.897 [2.596, 3.205] | n/a | 1.538 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 485.3 [280.6, 794.9] | 84.6 [52.22, 114.1] | 886 [477.2, 1479] | n/a | 14 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03442 [0.03122, 0.03784] | 0.001108 [0.0005674, 0.001756] | 0.06774 [0.06268, 0.07329] | n/a | 123.9 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 59.81 [17.63, 109.7] | 0.000192 [8.232e-05, 0.000326] | 0.4599 [0.1802, 0.8239] | 76.66 [31.81, 129.3] | 0.6948 [0.3938, 1.074] | 259.2 [230.8, 288.2] | 0.001205 [0.000621, 0.001905] | 0.1791 [0.1251, 0.2418] | 84.6 [52.22, 114.1] | 0.001108 [0.0005674, 0.001756] |
| slow | 600 | 470.2 [415.7, 523.8] | 0.002639 [0.0007649, 0.004265] | 4.477 [4.056, 4.899] | 609.7 [548, 671.6] | 7.6 [7.126, 8.085] | 705.9 [656.3, 756.1] | 0.03098 [0.02793, 0.03406] | 2.897 [2.596, 3.205] | 886 [477.2, 1479] | 0.06774 [0.06268, 0.07329] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3952 [3839, 4069] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 265 [228.2, 302.8] | 343.2 [302.3, 385.7] | 482.6 [451.9, 514.6] | 485.3 [280.6, 794.9] |
| rebuffer_ratio (lower better) | 0.004947 [0.003428, 0.006716] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.001416 [0.0005135, 0.002211] | -8.625e-05 [-0.001104, 0.0008126] | 0.01609 [0.01433, 0.01791] | 0.03442 [0.03122, 0.03784] |
| vmaf_mean | 92.93 [92.43, 93.4] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.468 [2.193, 2.762] | 4.147 [3.796, 4.507] | 1.538 [1.366, 1.711] | -0.4883 [-0.6357, -0.3562] |
| p1203_o46 | 4.057 [4.018, 4.096] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.2993 [0.2728, 0.326] | 0.3757 [0.3437, 0.408] | 0.4334 [0.404, 0.4627] | 0.5094 [0.4726, 0.5464] |
| stall_count (lower better) | 0.3842 [0.2617, 0.5333] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4525 [0.3858, 0.5183] | 0.2792 [0.2233, 0.3325] | 1.283 [1.17, 1.398] | 3.321 [3.085, 3.558] |
| stall_duration_s (lower better) | 0.6191 [0.4001, 0.8796] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.1204 [-0.006533, 0.2223] | -0.04889 [-0.1924, 0.07105] | 1.727 [1.518, 1.942] | 7.138 [3.745, 12.24] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4101 [3993, 4212] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 151.7 [119.1, 184.9] | 216.3 [182, 252.3] | 124.6 [98.94, 150.8] | -235.7 [-267.5, -205.3] |
| switch_count (lower better) | 2.495 [2.358, 2.637] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 3.561 [3.27, 3.847] | 5.182 [4.775, 5.575] | 9.962 [9.583, 10.34] | 10.64 [10.17, 11.1] |
| switch_magnitude_rungs (lower better) | 5.392 [5.214, 5.577] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 6.266 [5.764, 6.777] | 10.04 [9.274, 10.82] | 11.88 [11.39, 12.36] | 12.76 [12.12, 13.4] |
| switch_magnitude_kbps (lower better) | 4896 [4731, 5065] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 5381 [4916, 5847] | 6606 [6063, 7144] | 1.231e+04 [1.181e+04, 1.283e+04] | 1.438e+04 [1.367e+04, 1.51e+04] |
| yin_qoe_vmaf | 88.31 [87.23, 89.25] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 3.626 [3.189, 4.072] | 6.27 [5.697, 6.85] | 5.797 [5.291, 6.319] | 14.18 [7.431, 24.31] |
| worst_stall_s (lower better) | 0.3088 [0.2295, 0.3985] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.07354 [0.004721, 0.138] | -0.007752 [-0.09007, 0.06543] | 1.018 [0.8824, 1.162] | 1.56 [1.251, 1.956] |
| worst_segment_vmaf | 63.53 [62.92, 64.11] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 6.972 [6.191, 7.761] | 19.4 [18.17, 20.64] | 5.494 [4.842, 6.162] | 0.1978 [-0.04099, 0.4334] |
| vmaf_p5 | 86.34 [85.5, 87.18] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 7.595 [6.803, 8.413] | 17.6 [16.43, 18.75] | 6.071 [5.451, 6.708] | -0.3768 [-0.6162, -0.1398] |
| worst_segment_bitrate_kbps | 559.7 [552.8, 566.4] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 93.04 [83.78, 102.5] | 198.3 [185.8, 210.9] | 90.96 [81.52, 100.4] | 9.911 [6.413, 13.55] |
| worst_switch_step_rungs (lower better) | 3.459 [3.37, 3.547] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.675 [0.6142, 0.7367] | 1.203 [1.116, 1.292] | 0.3842 [0.325, 0.4442] | 0.6408 [0.5892, 0.6942] |
| redownload_bytes (lower better) | 9.455e+05 [8.564e+05, 1.037e+06] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.303e+06 [2.07e+06, 2.536e+06] | 2.453e+06 [2.217e+06, 2.686e+06] | 3.476e+06 [3.231e+06, 3.722e+06] | 1.472e+06 [1.296e+06, 1.647e+06] |
| total_bytes (lower better) | 5.231e+07 [5.097e+07, 5.369e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 1.681e+06 [1.2e+06, 2.158e+06] | 7.129e+05 [2.466e+05, 1.164e+06] | 3.17e+06 [2.711e+06, 3.637e+06] | 5.562e+06 [5.033e+06, 6.098e+06] |
| ssim_db_mean | 18.88 [18.77, 18.98] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.3151 [0.2751, 0.3567] | 0.4944 [0.4463, 0.545] | 0.2285 [0.2017, 0.2555] | -0.1724 [-0.2004, -0.1461] |
| ssim_db_abs_change (lower better) | 0.7151 [0.709, 0.7216] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1272 [0.1161, 0.1385] | 0.234 [0.2161, 0.2522] | 0.002616 [-0.005389, 0.01089] | -0.03987 [-0.048, -0.0313] |
| puffer_objective | 17.93 [17.76, 18.09] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.4879 [0.4159, 0.5574] | 0.7042 [0.6208, 0.7879] | 0.9218 [0.83, 1.017] | 2.644 [1.291, 4.683] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.3093 [0.1259, 0.6793] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.164 (ub 1.363) | 0.7003 (ub 0.8564) | 6.333 (ub 7.05) | 11.42 (ub 12.08) |
| stall_duration_s_p99 | 11.47 [6.729, 32.19] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -1.4 (ub 1.525) | -4.883 (ub -1.289) | 6.822 (ub 10.76) | 23.33 (ub 37.57) |
| stall_duration_s_max | 80.4 [43.75, 80.4] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | -3.717 (ub -0.9762) | -5.952 (ub -0.9762) | 5.037 (ub 5.037) | 2101 (ub 2126) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 1)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 12 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z).
- pooled / ssim_db_abs_change / fugu: ML advantage -0.03987, p 3.5e-21, Holm 2.8e-19
(uncorrected one-sided 0.05 cells, descriptive: 3 of 80)
(excluded cells, outside the gate family, descriptive: 12 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 265 [228.2, 302.8], p 0.0001 | 343.2 [302.3, 385.7], p 0.0001 | 482.6 [451.9, 514.6], p 0.0001 | 485.3 [280.6, 794.9], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 480.2 [433.2, 529.6], p 0.0001 | 607.4 [550.8, 665.5], p 0.0001 | 975.1 [931.2, 1020], p 0.0001 | 1061 [845.2, 1375], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 269.9 [230.1, 310.5], p 0.0001 | 337.9 [293.5, 383.7], p 0.0001 | 586.2 [547.7, 626.1], p 0.0001 | 913.6 [507.5, 1528], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 206.7 [174.9, 239.2], p 0.0001 | 269 [234, 305.2], p 0.0001 | 385.5 [358.2, 413.9], p 0.0001 | 422.2 [217.8, 731.5], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
