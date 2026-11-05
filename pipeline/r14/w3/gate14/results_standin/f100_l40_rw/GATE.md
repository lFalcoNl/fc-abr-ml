# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate f100_l40_rw. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 90f7ccbe478ddf0f from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.53. analysis14 gate: primary_all_rejected True, secondary_ok False (1 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 251.5 | 14.42 | True |
| dashjs_throughput:rebuffer_ratio | 0.002133 | 5.26 | True |
| dashjs_throughput:vmaf_mean | 2.3 | 16.40 | True |
| dashjs_bola:yin_qoe_bitrate | 329.6 | 16.57 | True |
| dashjs_bola:vmaf_mean | 3.979 | 22.54 | True |
| robustmpc:yin_qoe_bitrate | 469 | 32.91 | True |
| robustmpc:rebuffer_ratio | 0.01681 | 18.82 | True |
| robustmpc:vmaf_mean | 1.369 | 15.90 | True |
| fugu:yin_qoe_bitrate | 471.8 | 3.53 | True |
| fugu:rebuffer_ratio | 0.03514 | 20.35 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0006311 | 1.63 | - |
| (fugu:vmaf_mean, descriptive) | -0.657 | -8.09 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -233.4, 95% CI [-262.8, -205.4]
- vmaf_p5 vs fugu: ML advantage -0.5015, 95% CI [-0.7644, -0.2386]
- ssim_db_mean vs fugu: ML advantage -0.1882, 95% CI [-0.2158, -0.162]
- ssim_db_abs_change vs fugu: ML advantage -0.0503, 95% CI [-0.05846, -0.04178]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.45 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 90f7ccbe478ddf0f.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3938 | 3687 | 251.5 | [217.8, 286.3] | 17.44 | 14.42 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.00423 | 0.006363 | 0.002133 | [0.00135, 0.002935] | 0.0004056 | 5.26 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.76 | 90.46 | 2.3 | [2.032, 2.582] | 0.1403 | 16.4 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3938 | 3609 | 329.6 | [291.7, 369.5] | 19.9 | 16.57 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.76 | 88.78 | 3.979 | [3.635, 4.334] | 0.1765 | 22.54 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3938 | 3469 | 469 | [441.5, 497.5] | 14.25 | 32.91 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.00423 | 0.02104 | 0.01681 | [0.0151, 0.01862] | 0.0008933 | 18.82 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.76 | 91.39 | 1.369 | [1.202, 1.538] | 0.08614 | 15.9 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3938 | 3467 | 471.8 | [267.4, 780.4] | 133.5 | 3.533 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.00423 | 0.03937 | 0.03514 | [0.03185, 0.03865] | 0.001727 | 20.35 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.00423 | 0.004861 | 0.0006311 | [-0.0001344, 0.001393] | 0.0003875 | 1.629 | 0.05049 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.76 | 93.42 | -0.657 | [-0.825, -0.5058] | 0.08122 | -8.089 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 251.5 [217.8, 286.3] | 76.3 [36.32, 124] | 426.6 [377.7, 476.3] | n/a | 6.82 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002133 [0.00135, 0.002935] | 0.0001926 [9.792e-05, 0.0003113] | 0.004073 [0.002523, 0.005618] | n/a | 7.679 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.3 [2.032, 2.582] | 0.4746 [0.1993, 0.8274] | 4.125 [3.717, 4.534] | n/a | 2.3 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 329.6 [291.7, 369.5] | 93.14 [49.19, 145.1] | 566.1 [511.3, 623.3] | n/a | 9.134 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.979 [3.635, 4.334] | 0.7095 [0.4104, 1.081] | 7.248 [6.781, 7.729] | n/a | 3.979 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 469 [441.5, 497.5] | 275.7 [249.4, 302.9] | 662.4 [618.2, 706.2] | n/a | 13.52 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01681 [0.0151, 0.01862] | 0.001206 [0.0006243, 0.001901] | 0.03241 [0.02939, 0.03544] | n/a | 60.51 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.369 [1.202, 1.538] | 0.1938 [0.142, 0.2547] | 2.545 [2.241, 2.848] | n/a | 1.369 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 471.8 [267.4, 780.4] | 101.1 [72.84, 125.8] | 842.4 [435.5, 1432] | n/a | 13.61 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03514 [0.03185, 0.03865] | 0.001109 [0.0005711, 0.001752] | 0.06917 [0.06391, 0.07485] | n/a | 126.5 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 76.3 [36.32, 124] | 0.0001926 [9.792e-05, 0.0003113] | 0.4746 [0.1993, 0.8274] | 93.14 [49.19, 145.1] | 0.7095 [0.4104, 1.081] | 275.7 [249.4, 302.9] | 0.001206 [0.0006243, 0.001901] | 0.1938 [0.142, 0.2547] | 101.1 [72.84, 125.8] | 0.001109 [0.0005711, 0.001752] |
| slow | 600 | 426.6 [377.7, 476.3] | 0.004073 [0.002523, 0.005618] | 4.125 [3.717, 4.534] | 566.1 [511.3, 623.3] | 7.248 [6.781, 7.729] | 662.4 [618.2, 706.2] | 0.03241 [0.02939, 0.03544] | 2.545 [2.241, 2.848] | 842.4 [435.5, 1432] | 0.06917 [0.06391, 0.07485] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3938 [3826, 4055] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 251.5 [217.8, 286.3] | 329.6 [291.7, 369.5] | 469 [441.5, 497.5] | 471.8 [267.4, 780.4] |
| rebuffer_ratio (lower better) | 0.00423 [0.002961, 0.005668] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002133 [0.00135, 0.002935] | 0.0006311 [-0.0001344, 0.001393] | 0.01681 [0.0151, 0.01862] | 0.03514 [0.03185, 0.03865] |
| vmaf_mean | 92.76 [92.23, 93.26] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.3 [2.032, 2.582] | 3.979 [3.635, 4.334] | 1.369 [1.202, 1.538] | -0.657 [-0.825, -0.5058] |
| p1203_o46 | 4.043 [4.004, 4.082] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.2853 [0.26, 0.3111] | 0.3617 [0.3302, 0.3935] | 0.4194 [0.3905, 0.4487] | 0.4953 [0.459, 0.532] |
| stall_count (lower better) | 0.3667 [0.2533, 0.5058] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.47 [0.4058, 0.5342] | 0.2967 [0.245, 0.3483] | 1.301 [1.189, 1.415] | 3.338 [3.099, 3.574] |
| stall_duration_s (lower better) | 0.4998 [0.3342, 0.6933] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2396 [0.1378, 0.3545] | 0.07039 [-0.03048, 0.1802] | 1.846 [1.64, 2.067] | 7.258 [3.865, 12.36] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4103 [3995, 4214] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 154 [123.8, 185] | 218.5 [185.4, 253.2] | 126.8 [104.5, 150.4] | -233.4 [-262.8, -205.4] |
| switch_count (lower better) | 3.488 [3.284, 3.692] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 2.567 [2.314, 2.823] | 4.188 [3.828, 4.545] | 8.968 [8.617, 9.329] | 9.646 [9.196, 10.11] |
| switch_magnitude_rungs (lower better) | 6.414 [6.184, 6.649] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 5.243 [4.786, 5.703] | 9.017 [8.297, 9.736] | 10.86 [10.41, 11.3] | 11.73 [11.12, 12.37] |
| switch_magnitude_kbps (lower better) | 6070 [5814, 6328] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 4207 [3794, 4626] | 5432 [4935, 5922] | 1.114e+04 [1.067e+04, 1.162e+04] | 1.321e+04 [1.252e+04, 1.39e+04] |
| yin_qoe_vmaf | 88.33 [87.37, 89.23] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 3.653 [3.244, 4.08] | 6.298 [5.765, 6.835] | 5.825 [5.324, 6.351] | 14.21 [7.474, 24.35] |
| worst_stall_s (lower better) | 0.2569 [0.1962, 0.3224] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.1254 [0.0664, 0.1838] | 0.04408 [-0.01351, 0.09899] | 1.069 [0.9348, 1.215] | 1.612 [1.301, 2.011] |
| worst_segment_vmaf | 63.39 [62.77, 63.99] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 6.833 [6.059, 7.619] | 19.26 [18.05, 20.49] | 5.355 [4.695, 6.014] | 0.05888 [-0.1952, 0.3068] |
| vmaf_p5 | 86.22 [85.35, 87.07] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 7.47 [6.706, 8.253] | 17.48 [16.32, 18.63] | 5.947 [5.341, 6.572] | -0.5015 [-0.7644, -0.2386] |
| worst_segment_bitrate_kbps | 557 [549.8, 564] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 90.4 [81.23, 99.77] | 195.6 [183.1, 208.3] | 88.32 [78.89, 97.74] | 7.273 [3.632, 10.95] |
| worst_switch_step_rungs (lower better) | 3.509 [3.421, 3.597] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.625 [0.5658, 0.6842] | 1.153 [1.067, 1.238] | 0.3342 [0.275, 0.3933] | 0.5908 [0.5408, 0.6409] |
| redownload_bytes (lower better) | 1.139e+06 [1.003e+06, 1.279e+06] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.11e+06 [1.884e+06, 2.338e+06] | 2.259e+06 [2.026e+06, 2.487e+06] | 3.283e+06 [3.05e+06, 3.518e+06] | 1.279e+06 [1.085e+06, 1.468e+06] |
| total_bytes (lower better) | 5.253e+07 [5.119e+07, 5.39e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 1.462e+06 [1.013e+06, 1.894e+06] | 4.937e+05 [4.824e+04, 9.143e+05] | 2.951e+06 [2.535e+06, 3.371e+06] | 5.342e+06 [4.852e+06, 5.834e+06] |
| ssim_db_mean | 18.86 [18.76, 18.97] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.2994 [0.261, 0.3394] | 0.4787 [0.4312, 0.5277] | 0.2128 [0.188, 0.2385] | -0.1882 [-0.2158, -0.162] |
| ssim_db_abs_change (lower better) | 0.7255 [0.7193, 0.7319] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1168 [0.106, 0.1277] | 0.2236 [0.2061, 0.2412] | -0.007814 [-0.01536, 1.375e-05] | -0.0503 [-0.05846, -0.04178] |
| puffer_objective | 17.95 [17.8, 18.1] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.5096 [0.4453, 0.5779] | 0.726 [0.6523, 0.8017] | 0.9436 [0.854, 1.039] | 2.666 [1.315, 4.702] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.2711 [0.1289, 0.4076] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.202 (ub 1.389) | 0.7384 (ub 0.8642) | 6.371 (ub 7.103) | 11.46 (ub 12.13) |
| stall_duration_s_p99 | 11.81 [7.188, 25.77] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -1.742 (ub 2.237) | -5.226 (ub -1.624) | 6.479 (ub 14.57) | 22.98 (ub 41.62) |
| stall_duration_s_max | 55.05 [33.61, 55.05] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 21.62 (ub 40.99) | 19.39 (ub 38.76) | 30.38 (ub 49.75) | 2126 (ub 2146) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 1)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 12 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z).
- pooled / ssim_db_abs_change / fugu: ML advantage -0.0503, p 5.4e-33, Holm 4.3e-31
(uncorrected one-sided 0.05 cells, descriptive: 4 of 80)
(excluded cells, outside the gate family, descriptive: 12 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 251.5 [217.8, 286.3], p 0.0001 | 329.6 [291.7, 369.5], p 0.0001 | 469 [441.5, 497.5], p 0.0001 | 471.8 [267.4, 780.4], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 419.7 [376.5, 464], p 0.0001 | 546.9 [494.6, 599.5], p 0.0001 | 914.6 [875.1, 955.1], p 0.0001 | 1000 [785.5, 1314], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 263.5 [227.4, 300.6], p 0.0001 | 331.5 [291.1, 373.4], p 0.0001 | 579.8 [544.2, 616.9], p 0.0001 | 907.2 [501.5, 1521], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 203.8 [174.6, 234], p 0.0001 | 266.2 [233.5, 300.4], p 0.0001 | 382.7 [357.9, 408.4], p 0.0001 | 419.4 [215.4, 727.5], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
