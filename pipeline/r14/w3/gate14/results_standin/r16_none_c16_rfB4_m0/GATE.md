# R16 C4 kill check (r16_none_c16_rfB4_m0): PASS

Candidate r16_none_c16_rfB4_m0. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.31. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 355.8 | 17.64 | True |
| dashjs_throughput:rebuffer_ratio | 0.003356 | 9.25 | True |
| dashjs_throughput:vmaf_mean | 2.895 | 18.41 | True |
| dashjs_bola:yin_qoe_bitrate | 434 | 18.88 | True |
| dashjs_bola:vmaf_mean | 4.574 | 23.75 | True |
| robustmpc:yin_qoe_bitrate | 573.4 | 33.91 | True |
| robustmpc:rebuffer_ratio | 0.01803 | 20.60 | True |
| robustmpc:vmaf_mean | 1.964 | 20.12 | True |
| fugu:yin_qoe_bitrate | 576.2 | 4.31 | True |
| fugu:rebuffer_ratio | 0.03636 | 21.33 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001854 | 5.72 | - |
| (fugu:vmaf_mean, descriptive) | -0.06184 | -0.98 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -121, 95% CI [-144.4, -97.82]
- vmaf_p5 vs fugu: ML advantage -2.051, 95% CI [-2.372, -1.73]
- ssim_db_mean vs fugu: ML advantage -0.08118, 95% CI [-0.1036, -0.05905]
- ssim_db_abs_change vs fugu: ML advantage -0.01335, 95% CI [-0.0225, -0.004036]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4043 | 3687 | 355.8 | [317.3, 395.8] | 20.17 | 17.64 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003007 | 0.006363 | 0.003356 | [0.002641, 0.004074] | 0.0003627 | 9.253 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.35 | 90.46 | 2.895 | [2.593, 3.21] | 0.1573 | 18.41 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4043 | 3609 | 434 | [389.6, 479.8] | 22.99 | 18.88 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.35 | 88.78 | 4.574 | [4.206, 4.955] | 0.1926 | 23.75 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4043 | 3469 | 573.4 | [539.9, 606.8] | 16.91 | 33.91 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003007 | 0.02104 | 0.01803 | [0.01631, 0.01978] | 0.0008752 | 20.6 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.35 | 91.39 | 1.964 | [1.775, 2.157] | 0.09763 | 20.12 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4043 | 3467 | 576.2 | [371.8, 881.5] | 133.5 | 4.314 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003007 | 0.03937 | 0.03636 | [0.03307, 0.03977] | 0.001705 | 21.33 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003007 | 0.004861 | 0.001854 | [0.001202, 0.002487] | 0.0003243 | 5.717 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.35 | 93.42 | -0.06184 | [-0.1914, 0.05378] | 0.06305 | -0.9808 | 0.83822 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 355.8 [317.3, 395.8] | 29.67 [-12.87, 79.3] | 682 [629.1, 735.4] | n/a | 9.651 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.003356 [0.002641, 0.004074] | 0.0002261 [0.000115, 0.0003602] | 0.006486 [0.005127, 0.007867] | n/a | 12.08 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.895 [2.593, 3.21] | 0.3248 [0.0449, 0.6852] | 5.465 [5.021, 5.903] | n/a | 2.895 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 434 [389.6, 479.8] | 46.52 [0.05534, 100.7] | 821.6 [761.5, 882.1] | n/a | 12.03 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.574 [4.206, 4.955] | 0.5597 [0.2545, 0.9387] | 8.588 [8.109, 9.075] | n/a | 4.574 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 573.4 [539.9, 606.8] | 229.1 [201, 259.2] | 917.8 [871.9, 963.3] | n/a | 16.53 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01803 [0.01631, 0.01978] | 0.001239 [0.0006581, 0.001938] | 0.03483 [0.03205, 0.03767] | n/a | 64.92 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.964 [1.775, 2.157] | 0.04391 [-0.0122, 0.1074] | 3.885 [3.574, 4.199] | n/a | 1.964 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 576.2 [371.8, 881.5] | 54.46 [32.97, 74.75] | 1098 [692.1, 1682] | n/a | 16.62 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03636 [0.03307, 0.03977] | 0.001142 [0.0006063, 0.001784] | 0.07158 [0.06665, 0.07699] | n/a | 130.9 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 29.67 [-12.87, 79.3] | 0.0002261 [0.000115, 0.0003602] | 0.3248 [0.0449, 0.6852] | 46.52 [0.05534, 100.7] | 0.5597 [0.2545, 0.9387] | 229.1 [201, 259.2] | 0.001239 [0.0006581, 0.001938] | 0.04391 [-0.0122, 0.1074] | 54.46 [32.97, 74.75] | 0.001142 [0.0006063, 0.001784] |
| slow | 600 | 682 [629.1, 735.4] | 0.006486 [0.005127, 0.007867] | 5.465 [5.021, 5.903] | 821.6 [761.5, 882.1] | 8.588 [8.109, 9.075] | 917.8 [871.9, 963.3] | 0.03483 [0.03205, 0.03767] | 3.885 [3.574, 4.199] | 1098 [692.1, 1682] | 0.07158 [0.06665, 0.07699] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4043 [3936, 4152] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 355.8 [317.3, 395.8] | 434 [389.6, 479.8] | 573.4 [539.9, 606.8] | 576.2 [371.8, 881.5] |
| rebuffer_ratio (lower better) | 0.003007 [0.001817, 0.004412] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.003356 [0.002641, 0.004074] | 0.001854 [0.001202, 0.002487] | 0.01803 [0.01631, 0.01978] | 0.03636 [0.03307, 0.03977] |
| vmaf_mean | 93.35 [92.91, 93.78] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.895 [2.593, 3.21] | 4.574 [4.206, 4.955] | 1.964 [1.775, 2.157] | -0.06184 [-0.1914, 0.05378] |
| p1203_o46 | 4.115 [4.08, 4.149] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3569 [0.3286, 0.3854] | 0.4333 [0.3991, 0.468] | 0.491 [0.4592, 0.5227] | 0.5669 [0.5278, 0.6061] |
| stall_count (lower better) | 0.2908 [0.175, 0.4342] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.5458 [0.4791, 0.6142] | 0.3725 [0.3192, 0.425] | 1.377 [1.265, 1.49] | 3.414 [3.175, 3.653] |
| stall_duration_s (lower better) | 0.3765 [0.212, 0.5762] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.3629 [0.2783, 0.4501] | 0.1937 [0.1142, 0.2716] | 1.969 [1.77, 2.174] | 7.381 [3.989, 12.49] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4215 [4115, 4315] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 266.4 [232.1, 302.2] | 330.9 [292.6, 370.4] | 239.2 [214.7, 263.6] | -121 [-144.4, -97.82] |
| switch_count (lower better) | 4.589 [4.357, 4.831] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.467 [1.188, 1.746] | 3.087 [2.715, 3.461] | 7.867 [7.521, 8.21] | 8.545 [8.145, 8.937] |
| switch_magnitude_rungs (lower better) | 7.244 [7.017, 7.481] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.413 [3.941, 4.894] | 8.187 [7.457, 8.919] | 10.03 [9.582, 10.46] | 10.9 [10.34, 11.47] |
| switch_magnitude_kbps (lower better) | 6636 [6450, 6823] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3641 [3229, 4064] | 4866 [4378, 5349] | 1.057e+04 [1.011e+04, 1.104e+04] | 1.264e+04 [1.2e+04, 1.329e+04] |
| yin_qoe_vmaf | 89.18 [88.24, 90.04] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.501 [4.071, 4.946] | 7.146 [6.584, 7.726] | 6.673 [6.141, 7.213] | 15.06 [8.306, 25.2] |
| worst_stall_s (lower better) | 0.1317 [0.08993, 0.1787] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.2506 [0.1958, 0.3073] | 0.1693 [0.1198, 0.2169] | 1.195 [1.06, 1.34] | 1.737 [1.426, 2.13] |
| worst_segment_vmaf | 63.45 [62.82, 64.05] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 6.888 [6.118, 7.673] | 19.32 [18.1, 20.54] | 5.411 [4.753, 6.074] | 0.1146 [-0.1165, 0.3372] |
| vmaf_p5 | 84.67 [83.77, 85.54] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 5.921 [5.141, 6.734] | 15.93 [14.79, 17.06] | 4.397 [3.768, 5.047] | -2.051 [-2.372, -1.73] |
| worst_segment_bitrate_kbps | 557 [549.8, 564] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 90.36 [81.16, 99.72] | 195.6 [183.2, 208.2] | 88.28 [78.96, 97.55] | 7.235 [3.915, 10.58] |
| worst_switch_step_rungs (lower better) | 3.222 [3.147, 3.297] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.9125 [0.8492, 0.9758] | 1.441 [1.353, 1.528] | 0.6217 [0.5617, 0.6817] | 0.8783 [0.8233, 0.9342] |
| redownload_bytes (lower better) | 3.534e+05 [3.345e+05, 3.732e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.895e+06 [2.649e+06, 3.143e+06] | 3.045e+06 [2.789e+06, 3.297e+06] | 4.068e+06 [3.806e+06, 4.333e+06] | 2.064e+06 [1.887e+06, 2.239e+06] |
| total_bytes (lower better) | 5.309e+07 [5.183e+07, 5.436e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 8.994e+05 [4.903e+05, 1.302e+06] | -6.898e+04 [-4.819e+05, 3.272e+05] | 2.388e+06 [2.039e+06, 2.741e+06] | 4.78e+06 [4.371e+06, 5.195e+06] |
| ssim_db_mean | 18.97 [18.87, 19.06] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.4063 [0.3624, 0.4524] | 0.5857 [0.5318, 0.6402] | 0.3198 [0.2915, 0.3477] | -0.08118 [-0.1036, -0.05905] |
| ssim_db_abs_change (lower better) | 0.6886 [0.6819, 0.6957] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1537 [0.1413, 0.1664] | 0.2605 [0.2413, 0.2798] | 0.02914 [0.01991, 0.03834] | -0.01335 [-0.0225, -0.004036] |
| puffer_objective | 18.14 [18, 18.28] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.7022 [0.6345, 0.772] | 0.9185 [0.838, 0.9993] | 1.136 [1.04, 1.235] | 2.858 [1.506, 4.899] |
| ssim_db_switch_part (lower better) | 0.1715 [0.1667, 0.1767] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1438 [0.1308, 0.1571] | 0.2704 [0.2489, 0.2922] | 0.1631 [0.1533, 0.173] | 0.1575 [0.146, 0.1692] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0 [0, 0] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.473 (ub 1.69) | 1.01 (ub 1.104) | 6.643 (ub 7.339) | 11.73 (ub 12.41) |
| stall_duration_s_p99 | 6.666 [3.748, 22.11] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 3.4 (ub 5.785) | -0.08414 (ub 2.172) | 11.62 (ub 16.12) | 28.13 (ub 43.24) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 355.8 [317.3, 395.8], p 0.0001 | 434 [389.6, 479.8], p 0.0001 | 573.4 [539.9, 606.8], p 0.0001 | 576.2 [371.8, 881.5], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 501.5 [452.1, 551.8], p 0.0001 | 628.7 [569.3, 687.5], p 0.0001 | 996.4 [950.4, 1043], p 0.0001 | 1082 [865.9, 1396], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 375.3 [335.2, 417.1], p 0.0001 | 443.3 [396.9, 490.6], p 0.0001 | 691.6 [649.9, 733.4], p 0.0001 | 1019 [611.8, 1632], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 293.7 [260.6, 328.6], p 0.0001 | 356.1 [318.1, 395], p 0.0001 | 472.6 [442.7, 502.3], p 0.0001 | 509.2 [305.2, 815.4], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
