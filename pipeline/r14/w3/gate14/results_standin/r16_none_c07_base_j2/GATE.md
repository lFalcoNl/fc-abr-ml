# R16 SEL descriptive (r16_none_c07_base_j2): PASS

Candidate r16_none_c07_base_j2. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.76. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 281.4 | 15.20 | True |
| dashjs_throughput:rebuffer_ratio | 0.001726 | 4.00 | True |
| dashjs_throughput:vmaf_mean | 2.537 | 17.54 | True |
| dashjs_bola:yin_qoe_bitrate | 359.6 | 17.43 | True |
| dashjs_bola:vmaf_mean | 4.216 | 23.25 | True |
| robustmpc:yin_qoe_bitrate | 499 | 32.49 | True |
| robustmpc:rebuffer_ratio | 0.0164 | 18.68 | True |
| robustmpc:vmaf_mean | 1.607 | 18.43 | True |
| fugu:yin_qoe_bitrate | 501.7 | 3.76 | True |
| fugu:rebuffer_ratio | 0.03473 | 20.51 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0002243 | 0.52 | - |
| (fugu:vmaf_mean, descriptive) | -0.4191 | -5.86 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -196.2, 95% CI [-225.6, -168.4]
- vmaf_p5 vs fugu: ML advantage -0.4119, 95% CI [-0.6624, -0.1645]
- ssim_db_mean vs fugu: ML advantage -0.1411, 95% CI [-0.1668, -0.1164]
- ssim_db_abs_change vs robustmpc: ML advantage -0.01389, 95% CI [-0.02167, -0.005871]
- ssim_db_abs_change vs fugu: ML advantage -0.05638, 95% CI [-0.06457, -0.04793]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.62 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3968 | 3687 | 281.4 | [245.4, 318.6] | 18.51 | 15.2 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004637 | 0.006363 | 0.001726 | [0.0008837, 0.002568] | 0.000432 | 3.996 | 0.00020 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93 | 90.46 | 2.537 | [2.264, 2.83] | 0.1447 | 17.54 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3968 | 3609 | 359.6 | [319.5, 400.9] | 20.63 | 17.43 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93 | 88.78 | 4.216 | [3.863, 4.581] | 0.1813 | 23.25 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3968 | 3469 | 499 | [469.6, 530.2] | 15.36 | 32.49 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004637 | 0.02104 | 0.0164 | [0.01468, 0.01817] | 0.0008779 | 18.68 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93 | 91.39 | 1.607 | [1.436, 1.78] | 0.08719 | 18.43 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3968 | 3467 | 501.7 | [297.1, 807.7] | 133.6 | 3.757 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004637 | 0.03937 | 0.03473 | [0.03146, 0.03817] | 0.001693 | 20.51 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004637 | 0.004861 | 0.0002243 | [-0.0006665, 0.001038] | 0.0004338 | 0.5171 | 0.29587 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93 | 93.42 | -0.4191 | [-0.5701, -0.2884] | 0.07149 | -5.862 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 281.4 [245.4, 318.6] | 74.77 [33.65, 123.2] | 488.1 [436.2, 540.2] | n/a | 7.633 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001726 [0.0008837, 0.002568] | 0.000188 [7.697e-05, 0.0003209] | 0.003265 [0.001586, 0.004929] | n/a | 6.215 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.537 [2.264, 2.83] | 0.4878 [0.2082, 0.8506] | 4.587 [4.17, 5.005] | n/a | 2.537 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 359.6 [319.5, 400.9] | 91.62 [47.25, 143.3] | 627.6 [570.2, 685.5] | n/a | 9.965 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.216 [3.863, 4.581] | 0.7227 [0.4191, 1.102] | 7.71 [7.243, 8.189] | n/a | 4.216 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 499 [469.6, 530.2] | 274.2 [247.3, 302.9] | 723.8 [676.5, 769.4] | n/a | 14.38 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0164 [0.01468, 0.01817] | 0.001201 [0.0006383, 0.001872] | 0.0316 [0.02862, 0.03457] | n/a | 59.05 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.607 [1.436, 1.78] | 0.207 [0.1534, 0.2697] | 3.007 [2.716, 3.307] | n/a | 1.607 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 501.7 [297.1, 807.7] | 99.56 [69.03, 126.9] | 903.9 [496.3, 1491] | n/a | 14.47 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03473 [0.03146, 0.03817] | 0.001104 [0.000573, 0.001743] | 0.06836 [0.06323, 0.07389] | n/a | 125 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 74.77 [33.65, 123.2] | 0.000188 [7.697e-05, 0.0003209] | 0.4878 [0.2082, 0.8506] | 91.62 [47.25, 143.3] | 0.7227 [0.4191, 1.102] | 274.2 [247.3, 302.9] | 0.001201 [0.0006383, 0.001872] | 0.207 [0.1534, 0.2697] | 99.56 [69.03, 126.9] | 0.001104 [0.000573, 0.001743] |
| slow | 600 | 488.1 [436.2, 540.2] | 0.003265 [0.001586, 0.004929] | 4.587 [4.17, 5.005] | 627.6 [570.2, 685.5] | 7.71 [7.243, 8.189] | 723.8 [676.5, 769.4] | 0.0316 [0.02862, 0.03457] | 3.007 [2.716, 3.307] | 903.9 [496.3, 1491] | 0.06836 [0.06323, 0.07389] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3968 [3856, 4085] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 281.4 [245.4, 318.6] | 359.6 [319.5, 400.9] | 499 [469.6, 530.2] | 501.7 [297.1, 807.7] |
| rebuffer_ratio (lower better) | 0.004637 [0.003289, 0.006168] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.001726 [0.0008837, 0.002568] | 0.0002243 [-0.0006665, 0.001038] | 0.0164 [0.01468, 0.01817] | 0.03473 [0.03146, 0.03817] |
| vmaf_mean | 93 [92.49, 93.48] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.537 [2.264, 2.83] | 4.216 [3.863, 4.581] | 1.607 [1.436, 1.78] | -0.4191 [-0.5701, -0.2884] |
| p1203_o46 | 4.061 [4.022, 4.1] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3033 [0.2769, 0.3296] | 0.3797 [0.3478, 0.4118] | 0.4374 [0.4077, 0.4666] | 0.5133 [0.4763, 0.5501] |
| stall_count (lower better) | 0.415 [0.2975, 0.56] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4217 [0.355, 0.4892] | 0.2483 [0.1925, 0.3025] | 1.252 [1.143, 1.365] | 3.29 [3.054, 3.525] |
| stall_duration_s (lower better) | 0.5499 [0.3746, 0.7556] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.1896 [0.08214, 0.3064] | 0.02033 [-0.0987, 0.1389] | 1.796 [1.59, 2.014] | 7.208 [3.815, 12.32] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4140 [4033, 4250] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 191.2 [158.9, 224.1] | 255.8 [221, 291.5] | 164 [139.4, 189.6] | -196.2 [-225.6, -168.4] |
| switch_count (lower better) | 3.57 [3.36, 3.784] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 2.486 [2.219, 2.742] | 4.107 [3.74, 4.461] | 8.887 [8.533, 9.24] | 9.564 [9.121, 10] |
| switch_magnitude_rungs (lower better) | 6.809 [6.536, 7.091] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.848 [4.373, 5.323] | 8.622 [7.905, 9.343] | 10.46 [10, 10.92] | 11.34 [10.72, 11.97] |
| switch_magnitude_kbps (lower better) | 6294 [6022, 6583] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3983 [3555, 4405] | 5208 [4700, 5708] | 1.092e+04 [1.043e+04, 1.141e+04] | 1.298e+04 [1.229e+04, 1.369e+04] |
| yin_qoe_vmaf | 88.43 [87.45, 89.34] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 3.752 [3.331, 4.184] | 6.396 [5.85, 6.942] | 5.924 [5.43, 6.439] | 14.31 [7.56, 24.47] |
| worst_stall_s (lower better) | 0.267 [0.2061, 0.3334] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.1153 [0.05633, 0.174] | 0.03398 [-0.02953, 0.09258] | 1.059 [0.9242, 1.204] | 1.601 [1.291, 1.995] |
| worst_segment_vmaf | 63.17 [62.52, 63.78] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 6.61 [5.828, 7.405] | 19.04 [17.8, 20.28] | 5.133 [4.48, 5.793] | -0.1635 [-0.4527, 0.1137] |
| vmaf_p5 | 86.31 [85.45, 87.15] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 7.56 [6.786, 8.36] | 17.57 [16.39, 18.72] | 6.036 [5.434, 6.646] | -0.4119 [-0.6624, -0.1645] |
| worst_segment_bitrate_kbps | 554.8 [547.5, 562] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 88.21 [78.99, 97.57] | 193.5 [181, 206] | 86.13 [76.78, 95.53] | 5.085 [1.258, 8.805] |
| worst_switch_step_rungs (lower better) | 3.531 [3.446, 3.617] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.6033 [0.5433, 0.6642] | 1.132 [1.044, 1.218] | 0.3125 [0.2542, 0.3708] | 0.5692 [0.5175, 0.6225] |
| redownload_bytes (lower better) | 8.069e+05 [7.165e+05, 9.024e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.442e+06 [2.221e+06, 2.663e+06] | 2.591e+06 [2.366e+06, 2.812e+06] | 3.615e+06 [3.38e+06, 3.854e+06] | 1.611e+06 [1.442e+06, 1.774e+06] |
| total_bytes (lower better) | 5.267e+07 [5.136e+07, 5.401e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 1.32e+06 [8.696e+05, 1.765e+06] | 3.514e+05 [-9.821e+04, 7.766e+05] | 2.808e+06 [2.39e+06, 3.234e+06] | 5.2e+06 [4.715e+06, 5.685e+06] |
| ssim_db_mean | 18.91 [18.8, 19.01] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.3464 [0.3061, 0.3883] | 0.5257 [0.4765, 0.5759] | 0.2598 [0.2337, 0.2868] | -0.1411 [-0.1668, -0.1164] |
| ssim_db_abs_change (lower better) | 0.7316 [0.7248, 0.7389] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1107 [0.09988, 0.1217] | 0.2175 [0.2, 0.2352] | -0.01389 [-0.02167, -0.005871] | -0.05638 [-0.06457, -0.04793] |
| puffer_objective | 17.97 [17.82, 18.12] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.5307 [0.465, 0.5999] | 0.747 [0.6701, 0.825] | 0.9646 [0.8752, 1.06] | 2.687 [1.336, 4.721] |
| ssim_db_switch_part (lower better) | 0.2061 [0.1996, 0.2129] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1092 [0.09752, 0.1208] | 0.2358 [0.216, 0.2557] | 0.1285 [0.1194, 0.1375] | 0.1229 [0.1113, 0.135] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.542 [0.2695, 0.7434] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 0.931 (ub 1.19) | 0.4676 (ub 0.7003) | 6.101 (ub 6.896) | 11.19 (ub 11.88) |
| stall_duration_s_p99 | 11.48 [7.171, 26.7] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -1.411 (ub 1.706) | -4.895 (ub -1.384) | 6.81 (ub 11.23) | 23.32 (ub 37.44) |
| stall_duration_s_max | 55.05 [35.69, 55.05] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 21.62 (ub 38.01) | 19.39 (ub 35.77) | 30.38 (ub 46.76) | 2126 (ub 2143) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 5 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 281.4 [245.4, 318.6], p 0.0001 | 359.6 [319.5, 400.9], p 0.0001 | 499 [469.6, 530.2], p 0.0001 | 501.7 [297.1, 807.7], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 440.7 [394.3, 487.7], p 0.0001 | 567.9 [513.9, 622.3], p 0.0001 | 935.7 [893.7, 978.6], p 0.0001 | 1021 [805.8, 1335], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 290.5 [252.1, 330], p 0.0001 | 358.5 [316.1, 401.6], p 0.0001 | 606.8 [569.6, 645.4], p 0.0001 | 934.2 [527.3, 1546], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 229.4 [197.9, 261.6], p 0.0001 | 291.8 [257.3, 327.3], p 0.0001 | 408.3 [382, 436], p 0.0001 | 445 [240.4, 751.4], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
