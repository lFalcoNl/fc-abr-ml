# R15 SEL development gate (s2c_r150; SEL rows, results_standin dir): FAIL  [title corrected; content unchanged]

Candidate s2c_r150. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.94. analysis14 gate: primary_all_rejected True, secondary_ok False (1 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 437.6 | 20.96 | True |
| dashjs_throughput:rebuffer_ratio | 0.002745 | 7.23 | True |
| dashjs_throughput:vmaf_mean | 3.108 | 19.35 | True |
| dashjs_bola:yin_qoe_bitrate | 515.8 | 21.50 | True |
| dashjs_bola:vmaf_mean | 4.787 | 24.45 | True |
| robustmpc:yin_qoe_bitrate | 655.2 | 37.38 | True |
| robustmpc:rebuffer_ratio | 0.01742 | 20.26 | True |
| robustmpc:vmaf_mean | 2.178 | 21.44 | True |
| fugu:yin_qoe_bitrate | 657.9 | 4.94 | True |
| fugu:rebuffer_ratio | 0.03575 | 21.25 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001243 | 3.32 | - |
| (fugu:vmaf_mean, descriptive) | 0.1514 | 2.35 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -29.82, 95% CI [-50.22, -9.981]
- vmaf_p5 vs fugu: ML advantage -1.255, 95% CI [-1.6, -0.9208]
- total_bytes vs dashjs_bola: ML advantage -1.147e+06, 95% CI [-1.545e+06, -7.693e+05]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.55 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4125 | 3687 | 437.6 | [397.2, 479] | 20.87 | 20.96 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003618 | 0.006363 | 0.002745 | [0.001994, 0.003483] | 0.0003795 | 7.233 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.57 | 90.46 | 3.108 | [2.8, 3.429] | 0.1606 | 19.35 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4125 | 3609 | 515.8 | [468.6, 562.8] | 23.99 | 21.5 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.57 | 88.78 | 4.787 | [4.413, 5.177] | 0.1958 | 24.45 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4125 | 3469 | 655.2 | [620.4, 689.7] | 17.53 | 37.38 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003618 | 0.02104 | 0.01742 | [0.01574, 0.01913] | 0.0008601 | 20.26 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.57 | 91.39 | 2.178 | [1.98, 2.378] | 0.1015 | 21.44 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4125 | 3467 | 657.9 | [453.5, 962.6] | 133.2 | 4.938 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003618 | 0.03937 | 0.03575 | [0.03251, 0.03914] | 0.001683 | 21.25 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003618 | 0.004861 | 0.001243 | [0.0004802, 0.001957] | 0.0003745 | 3.319 | 0.00090 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.57 | 93.42 | 0.1514 | [0.01773, 0.2704] | 0.06451 | 2.347 | 0.01420 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 437.6 [397.2, 479] | 90.2 [46.69, 140.5] | 785 [730.7, 840.8] | n/a | 11.87 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002745 [0.001994, 0.003483] | 0.0002308 [0.0001213, 0.0003641] | 0.005259 [0.003804, 0.00672] | n/a | 9.881 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.108 [2.8, 3.429] | 0.4267 [0.1471, 0.7882] | 5.789 [5.331, 6.242] | n/a | 3.108 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 515.8 [468.6, 562.8] | 107 [59.16, 162.9] | 924.5 [861.5, 988.9] | n/a | 14.29 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.787 [4.413, 5.177] | 0.6616 [0.3558, 1.04] | 8.912 [8.424, 9.406] | n/a | 4.787 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 655.2 [620.4, 689.7] | 289.6 [262.1, 319.7] | 1021 [973.9, 1068] | n/a | 18.88 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01742 [0.01574, 0.01913] | 0.001244 [0.0006642, 0.001942] | 0.0336 [0.03084, 0.0364] | n/a | 62.72 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.178 [1.98, 2.378] | 0.1458 [0.09153, 0.208] | 4.209 [3.891, 4.537] | n/a | 2.178 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 657.9 [453.5, 962.6] | 115 [98.21, 130.8] | 1201 [795.2, 1784] | n/a | 18.98 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03575 [0.03251, 0.03914] | 0.001147 [0.0006061, 0.001797] | 0.07036 [0.06547, 0.07574] | n/a | 128.7 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 90.2 [46.69, 140.5] | 0.0002308 [0.0001213, 0.0003641] | 0.4267 [0.1471, 0.7882] | 107 [59.16, 162.9] | 0.6616 [0.3558, 1.04] | 289.6 [262.1, 319.7] | 0.001244 [0.0006642, 0.001942] | 0.1458 [0.09153, 0.208] | 115 [98.21, 130.8] | 0.001147 [0.0006061, 0.001797] |
| slow | 600 | 785 [730.7, 840.8] | 0.005259 [0.003804, 0.00672] | 5.789 [5.331, 6.242] | 924.5 [861.5, 988.9] | 8.912 [8.424, 9.406] | 1021 [973.9, 1068] | 0.0336 [0.03084, 0.0364] | 4.209 [3.891, 4.537] | 1201 [795.2, 1784] | 0.07036 [0.06547, 0.07574] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4125 [4018, 4233] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 437.6 [397.2, 479] | 515.8 [468.6, 562.8] | 655.2 [620.4, 689.7] | 657.9 [453.5, 962.6] |
| rebuffer_ratio (lower better) | 0.003618 [0.002351, 0.005096] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002745 [0.001994, 0.003483] | 0.001243 [0.0004802, 0.001957] | 0.01742 [0.01574, 0.01913] | 0.03575 [0.03251, 0.03914] |
| vmaf_mean | 93.57 [93.13, 93.99] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 3.108 [2.8, 3.429] | 4.787 [4.413, 5.177] | 2.178 [1.98, 2.378] | 0.1514 [0.01773, 0.2704] |
| p1203_o46 | 4.119 [4.083, 4.154] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3609 [0.3326, 0.3895] | 0.4372 [0.4029, 0.4722] | 0.495 [0.4629, 0.5262] | 0.5709 [0.5319, 0.6099] |
| stall_count (lower better) | 0.3617 [0.2417, 0.5075] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.475 [0.4025, 0.5467] | 0.3017 [0.24, 0.36] | 1.306 [1.194, 1.42] | 3.343 [3.107, 3.578] |
| stall_duration_s (lower better) | 0.4458 [0.2715, 0.6558] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2937 [0.204, 0.3827] | 0.1244 [0.02782, 0.2133] | 1.9 [1.706, 2.099] | 7.312 [3.922, 12.41] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4307 [4207, 4407] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 357.6 [322.2, 394.1] | 422.2 [382.2, 463.3] | 330.4 [305.7, 355.1] | -29.82 [-50.22, -9.981] |
| switch_count (lower better) | 4.518 [4.285, 4.759] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.538 [1.284, 1.786] | 3.158 [2.805, 3.511] | 7.938 [7.611, 8.263] | 8.616 [8.235, 8.997] |
| switch_magnitude_rungs (lower better) | 7.3 [7.08, 7.526] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.357 [3.908, 4.81] | 8.131 [7.424, 8.844] | 9.97 [9.553, 10.39] | 10.85 [10.31, 11.4] |
| switch_magnitude_kbps (lower better) | 6948 [6744, 7160] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3329 [2935, 3727] | 4554 [4091, 5015] | 1.026e+04 [9819, 1.071e+04] | 1.233e+04 [1.173e+04, 1.295e+04] |
| yin_qoe_vmaf | 89.37 [88.42, 90.22] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.69 [4.26, 5.145] | 7.334 [6.764, 7.916] | 6.862 [6.33, 7.403] | 15.25 [8.497, 25.38] |
| worst_stall_s (lower better) | 0.1665 [0.1213, 0.2177] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.2158 [0.1647, 0.2692] | 0.1345 [0.08402, 0.1835] | 1.16 [1.03, 1.3] | 1.702 [1.392, 2.096] |
| worst_segment_vmaf | 63.95 [63.37, 64.49] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.391 [6.598, 8.197] | 19.82 [18.58, 21.05] | 5.914 [5.238, 6.59] | 0.6173 [0.3597, 0.8655] |
| vmaf_p5 | 85.47 [84.62, 86.3] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 6.717 [5.909, 7.552] | 16.72 [15.58, 17.86] | 5.193 [4.538, 5.848] | -1.255 [-1.6, -0.9208] |
| worst_segment_bitrate_kbps | 561.2 [554.3, 567.9] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 94.54 [85.26, 104] | 199.8 [187.2, 212.4] | 92.46 [82.97, 101.9] | 11.41 [7.994, 14.93] |
| worst_switch_step_rungs (lower better) | 3.364 [3.283, 3.446] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.77 [0.705, 0.835] | 1.298 [1.209, 1.387] | 0.4792 [0.4192, 0.54] | 0.7358 [0.68, 0.7925] |
| redownload_bytes (lower better) | 2.884e+05 [2.739e+05, 3.036e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.96e+06 [2.718e+06, 3.204e+06] | 3.11e+06 [2.858e+06, 3.357e+06] | 4.133e+06 [3.874e+06, 4.395e+06] | 2.129e+06 [1.956e+06, 2.3e+06] |
| total_bytes (lower better) | 5.417e+07 [5.292e+07, 5.543e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | -1.789e+05 [-5.726e+05, 1.951e+05] | -1.147e+06 [-1.545e+06, -7.693e+05] | 1.31e+06 [1.007e+06, 1.612e+06] | 3.701e+06 [3.35e+06, 4.065e+06] |
| ssim_db_mean | 19.04 [18.95, 19.14] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.4806 [0.4371, 0.5266] | 0.6599 [0.606, 0.7156] | 0.394 [0.3663, 0.422] | -0.006951 [-0.0284, 0.01357] |
| ssim_db_abs_change (lower better) | 0.6793 [0.6733, 0.6858] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.163 [0.1504, 0.1756] | 0.2698 [0.2505, 0.2891] | 0.03839 [0.0292, 0.04779] | -0.004098 [-0.01308, 0.005161] |
| puffer_objective | 18.2 [18.05, 18.34] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.7577 [0.69, 0.827] | 0.9741 [0.8919, 1.057] | 1.192 [1.095, 1.289] | 2.914 [1.562, 4.951] |
| ssim_db_switch_part (lower better) | 0.1648 [0.161, 0.1688] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1504 [0.138, 0.1631] | 0.2771 [0.2561, 0.2983] | 0.1698 [0.1603, 0.1792] | 0.1641 [0.1526, 0.176] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.03823 [0, 0.3093] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.435 (ub 1.587) | 0.9713 (ub 1.058) | 6.604 (ub 7.288) | 11.69 (ub 12.29) |
| stall_duration_s_p99 | 8.004 [4.522, 28.6] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 2.062 (ub 5.161) | -1.422 (ub 1.474) | 10.28 (ub 14.7) | 26.79 (ub 41.67) |
| stall_duration_s_max | 59.4 [33.61, 59.4] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 17.28 (ub 17.28) | 15.05 (ub 15.05) | 26.04 (ub 26.04) | 2122 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 1)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / total_bytes / dashjs_bola: ML advantage -1.147e+06, p 3.7e-09, Holm 2.9e-07
(uncorrected one-sided 0.05 cells, descriptive: 3 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 2 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 437.6 [397.2, 479], p 0.0001 | 515.8 [468.6, 562.8], p 0.0001 | 655.2 [620.4, 689.7], p 0.0001 | 657.9 [453.5, 962.6], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 570.7 [519.6, 622.4], p 0.0001 | 697.9 [636.8, 758.5], p 0.0001 | 1066 [1018, 1113], p 0.0001 | 1151 [935.5, 1464], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 452.9 [410.4, 496.3], p 0.0001 | 520.9 [471.7, 570], p 0.0001 | 769.2 [726.5, 811.7], p 0.0001 | 1097 [690.3, 1706], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 364.2 [329.5, 400.1], p 0.0001 | 426.5 [386, 467.1], p 0.0001 | 543.1 [512.1, 573.6], p 0.0001 | 579.7 [375.3, 885.9], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
