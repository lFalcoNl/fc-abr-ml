# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate f100_l80_j2. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 90f7ccbe478ddf0f from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.64. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 265.3 | 14.40 | True |
| dashjs_throughput:rebuffer_ratio | 0.00222 | 4.70 | True |
| dashjs_throughput:vmaf_mean | 2.352 | 16.63 | True |
| dashjs_bola:yin_qoe_bitrate | 343.5 | 16.77 | True |
| dashjs_bola:vmaf_mean | 4.031 | 22.52 | True |
| robustmpc:yin_qoe_bitrate | 482.9 | 31.43 | True |
| robustmpc:rebuffer_ratio | 0.0169 | 18.88 | True |
| robustmpc:vmaf_mean | 1.422 | 16.87 | True |
| fugu:yin_qoe_bitrate | 485.7 | 3.64 | True |
| fugu:rebuffer_ratio | 0.03523 | 20.59 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0007181 | 1.57 | - |
| (fugu:vmaf_mean, descriptive) | -0.6047 | -7.76 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -215.9, 95% CI [-245.9, -187]
- worst_segment_vmaf vs fugu: ML advantage -0.5524, 95% CI [-0.8425, -0.2871]
- vmaf_p5 vs fugu: ML advantage -0.9853, 95% CI [-1.228, -0.7486]
- ssim_db_mean vs fugu: ML advantage -0.1684, 95% CI [-0.1956, -0.1426]
- ssim_db_abs_change vs robustmpc: ML advantage -0.01825, 95% CI [-0.02587, -0.01054]
- ssim_db_abs_change vs fugu: ML advantage -0.06073, 95% CI [-0.06908, -0.05216]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3952 | 3687 | 265.3 | [229.4, 301.6] | 18.43 | 14.4 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004143 | 0.006363 | 0.00222 | [0.001254, 0.003112] | 0.0004722 | 4.701 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.81 | 90.46 | 2.352 | [2.083, 2.635] | 0.1414 | 16.63 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3952 | 3609 | 343.5 | [303.4, 384.2] | 20.49 | 16.77 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.81 | 88.78 | 4.031 | [3.679, 4.387] | 0.179 | 22.52 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3952 | 3469 | 482.9 | [453.4, 513.4] | 15.36 | 31.43 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004143 | 0.02104 | 0.0169 | [0.01515, 0.01872] | 0.0008948 | 18.88 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.81 | 91.39 | 1.422 | [1.257, 1.586] | 0.08426 | 16.87 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3952 | 3467 | 485.7 | [280, 792.7] | 133.6 | 3.635 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004143 | 0.03937 | 0.03523 | [0.03195, 0.03869] | 0.001711 | 20.59 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004143 | 0.004861 | 0.0007181 | [-0.0002089, 0.001569] | 0.0004573 | 1.57 | 0.06299 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.81 | 93.42 | -0.6047 | [-0.7668, -0.4603] | 0.07796 | -7.756 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 265.3 [229.4, 301.6] | 75.76 [34.41, 124.1] | 454.9 [402.6, 507.3] | n/a | 7.197 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.00222 [0.001254, 0.003112] | 0.0001458 [3.664e-05, 0.0002718] | 0.004294 [0.00237, 0.006043] | n/a | 7.992 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.352 [2.083, 2.635] | 0.4856 [0.2053, 0.8488] | 4.218 [3.815, 4.628] | n/a | 2.352 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 343.5 [303.4, 384.2] | 92.6 [48.16, 144.8] | 594.5 [536.7, 652.9] | n/a | 9.519 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.031 [3.679, 4.387] | 0.7205 [0.4165, 1.1] | 7.341 [6.877, 7.824] | n/a | 4.031 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 482.9 [453.4, 513.4] | 275.2 [247.3, 304.8] | 690.7 [642.6, 738.2] | n/a | 13.92 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0169 [0.01515, 0.01872] | 0.001159 [0.0005946, 0.001827] | 0.03263 [0.02963, 0.03564] | n/a | 60.83 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.422 [1.257, 1.586] | 0.2047 [0.1505, 0.2677] | 2.638 [2.35, 2.932] | n/a | 1.422 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 485.7 [280, 792.7] | 100.5 [69.66, 128.3] | 870.8 [463.1, 1459] | n/a | 14.01 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03523 [0.03195, 0.03869] | 0.001062 [0.0005355, 0.001695] | 0.06939 [0.06424, 0.07499] | n/a | 126.8 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 75.76 [34.41, 124.1] | 0.0001458 [3.664e-05, 0.0002718] | 0.4856 [0.2053, 0.8488] | 92.6 [48.16, 144.8] | 0.7205 [0.4165, 1.1] | 275.2 [247.3, 304.8] | 0.001159 [0.0005946, 0.001827] | 0.2047 [0.1505, 0.2677] | 100.5 [69.66, 128.3] | 0.001062 [0.0005355, 0.001695] |
| slow | 600 | 454.9 [402.6, 507.3] | 0.004294 [0.00237, 0.006043] | 4.218 [3.815, 4.628] | 594.5 [536.7, 652.9] | 7.341 [6.877, 7.824] | 690.7 [642.6, 738.2] | 0.03263 [0.02963, 0.03564] | 2.638 [2.35, 2.932] | 870.8 [463.1, 1459] | 0.06939 [0.06424, 0.07499] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3952 [3839, 4069] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 265.3 [229.4, 301.6] | 343.5 [303.4, 384.2] | 482.9 [453.4, 513.4] | 485.7 [280, 792.7] |
| rebuffer_ratio (lower better) | 0.004143 [0.002832, 0.005639] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.00222 [0.001254, 0.003112] | 0.0007181 [-0.0002089, 0.001569] | 0.0169 [0.01515, 0.01872] | 0.03523 [0.03195, 0.03869] |
| vmaf_mean | 92.81 [92.28, 93.31] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.352 [2.083, 2.635] | 4.031 [3.679, 4.387] | 1.422 [1.257, 1.586] | -0.6047 [-0.7668, -0.4603] |
| p1203_o46 | 4.055 [4.015, 4.093] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.297 [0.2709, 0.3233] | 0.3733 [0.3417, 0.4055] | 0.431 [0.4017, 0.4603] | 0.507 [0.4705, 0.5437] |
| stall_count (lower better) | 0.3608 [0.2483, 0.5008] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4758 [0.4083, 0.5433] | 0.3025 [0.245, 0.3583] | 1.307 [1.195, 1.421] | 3.344 [3.102, 3.585] |
| stall_duration_s (lower better) | 0.4986 [0.3234, 0.7044] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2409 [0.1072, 0.3699] | 0.07165 [-0.06105, 0.1974] | 1.847 [1.633, 2.073] | 7.259 [3.867, 12.36] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4121 [4012, 4231] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 171.5 [139.1, 204.1] | 236.1 [201.8, 271.4] | 144.4 [119.5, 169.6] | -215.9 [-245.9, -187] |
| switch_count (lower better) | 3.627 [3.415, 3.848] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 2.428 [2.167, 2.688] | 4.049 [3.692, 4.402] | 8.829 [8.48, 9.182] | 9.507 [9.064, 9.946] |
| switch_magnitude_rungs (lower better) | 6.83 [6.558, 7.113] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.827 [4.362, 5.299] | 8.601 [7.892, 9.319] | 10.44 [9.995, 10.89] | 11.32 [10.7, 11.95] |
| switch_magnitude_kbps (lower better) | 6276 [6015, 6547] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 4001 [3581, 4421] | 5226 [4732, 5725] | 1.093e+04 [1.046e+04, 1.142e+04] | 1.3e+04 [1.231e+04, 1.37e+04] |
| yin_qoe_vmaf | 88.32 [87.33, 89.24] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 3.644 [3.191, 4.094] | 6.289 [5.727, 6.846] | 5.816 [5.305, 6.337] | 14.2 [7.463, 24.31] |
| worst_stall_s (lower better) | 0.2316 [0.1737, 0.2959] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.1507 [0.08544, 0.2143] | 0.06944 [0.01001, 0.1268] | 1.095 [0.9624, 1.239] | 1.637 [1.327, 2.027] |
| worst_segment_vmaf | 62.78 [62.08, 63.44] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 6.221 [5.459, 7.001] | 18.65 [17.42, 19.88] | 4.744 [4.084, 5.407] | -0.5524 [-0.8425, -0.2871] |
| vmaf_p5 | 85.74 [84.82, 86.62] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 6.986 [6.22, 7.782] | 16.99 [15.84, 18.13] | 5.463 [4.87, 6.066] | -0.9853 [-1.228, -0.7486] |
| worst_segment_bitrate_kbps | 551.4 [543.6, 558.8] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 84.74 [75.47, 94.09] | 190 [177.3, 202.5] | 82.65 [73.44, 91.85] | 1.609 [-2.074, 5.17] |
| worst_switch_step_rungs (lower better) | 3.505 [3.418, 3.592] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.6292 [0.5675, 0.6909] | 1.157 [1.067, 1.248] | 0.3383 [0.2792, 0.3958] | 0.595 [0.54, 0.65] |
| redownload_bytes (lower better) | 7.968e+05 [7.062e+05, 8.887e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.452e+06 [2.234e+06, 2.672e+06] | 2.601e+06 [2.376e+06, 2.823e+06] | 3.625e+06 [3.391e+06, 3.865e+06] | 1.621e+06 [1.454e+06, 1.785e+06] |
| total_bytes (lower better) | 5.242e+07 [5.108e+07, 5.377e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 1.577e+06 [1.122e+06, 2.03e+06] | 6.086e+05 [1.571e+05, 1.036e+06] | 3.066e+06 [2.644e+06, 3.498e+06] | 5.457e+06 [4.963e+06, 5.961e+06] |
| ssim_db_mean | 18.88 [18.78, 18.99] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.3191 [0.2792, 0.3608] | 0.4984 [0.4502, 0.5484] | 0.2325 [0.206, 0.2592] | -0.1684 [-0.1956, -0.1426] |
| ssim_db_abs_change (lower better) | 0.736 [0.7289, 0.7433] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1063 [0.09572, 0.1172] | 0.2132 [0.1959, 0.2307] | -0.01825 [-0.02587, -0.01054] | -0.06073 [-0.06908, -0.05216] |
| puffer_objective | 17.96 [17.8, 18.11] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.5196 [0.4451, 0.5925] | 0.736 [0.6545, 0.8177] | 0.9536 [0.8603, 1.05] | 2.676 [1.325, 4.71] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.2779 [0.1239, 0.4676] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.195 (ub 1.397) | 0.7317 (ub 0.8809) | 6.365 (ub 7.112) | 11.45 (ub 12.14) |
| stall_duration_s_p99 | 10.11 [6.149, 28.35] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -0.04652 (ub 3.7) | -3.53 (ub 0.1602) | 8.175 (ub 13.73) | 24.68 (ub 42.27) |
| stall_duration_s_max | 55.05 [35.69, 55.05] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 21.62 (ub 32.93) | 19.39 (ub 30.69) | 30.38 (ub 41.68) | 2126 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 12 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z).
- pooled / ssim_db_abs_change / robustmpc: ML advantage -0.01825, p 1.9e-06, Holm 0.00015
- pooled / ssim_db_abs_change / fugu: ML advantage -0.06073, p 4.5e-46, Holm 3.6e-44
(uncorrected one-sided 0.05 cells, descriptive: 4 of 80)
(excluded cells, outside the gate family, descriptive: 12 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 265.3 [229.4, 301.6], p 0.0001 | 343.5 [303.4, 384.2], p 0.0001 | 482.9 [453.4, 513.4], p 0.0001 | 485.7 [280, 792.7], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 425.4 [379.9, 471.1], p 0.0001 | 552.6 [498.9, 606.1], p 0.0001 | 920.3 [878.6, 963], p 0.0001 | 1006 [789.7, 1319], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 277.5 [238.1, 316.6], p 0.0001 | 345.5 [303.1, 388.7], p 0.0001 | 593.8 [556.3, 633], p 0.0001 | 921.2 [514, 1535], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 216.5 [185.3, 248.2], p 0.0001 | 278.9 [244.3, 313.8], p 0.0001 | 395.4 [369.1, 422.7], p 0.0001 | 432.1 [226.8, 739.6], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
