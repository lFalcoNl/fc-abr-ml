# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate f100_l40_rwa0.5. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 90f7ccbe478ddf0f from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.67. analysis14 gate: primary_all_rejected True, secondary_ok False (1 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 269.9 | 15.26 | True |
| dashjs_throughput:rebuffer_ratio | 0.001814 | 4.33 | True |
| dashjs_throughput:vmaf_mean | 2.507 | 17.61 | True |
| dashjs_bola:yin_qoe_bitrate | 348.1 | 17.30 | True |
| dashjs_bola:vmaf_mean | 4.186 | 23.28 | True |
| robustmpc:yin_qoe_bitrate | 487.5 | 33.86 | True |
| robustmpc:rebuffer_ratio | 0.01649 | 18.95 | True |
| robustmpc:vmaf_mean | 1.577 | 18.34 | True |
| fugu:yin_qoe_bitrate | 490.2 | 3.67 | True |
| fugu:rebuffer_ratio | 0.03482 | 20.61 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0003123 | 0.73 | - |
| (fugu:vmaf_mean, descriptive) | -0.4492 | -6.30 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -207.4, 95% CI [-235.2, -180.1]
- ssim_db_mean vs fugu: ML advantage -0.1541, 95% CI [-0.18, -0.1294]
- ssim_db_abs_change vs robustmpc: ML advantage -0.01006, 95% CI [-0.01749, -0.002269]
- ssim_db_abs_change vs fugu: ML advantage -0.05255, 95% CI [-0.0607, -0.04408]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3957 | 3687 | 269.9 | [235.9, 305.4] | 17.69 | 15.26 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004549 | 0.006363 | 0.001814 | [0.0009765, 0.002614] | 0.0004189 | 4.331 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.97 | 90.46 | 2.507 | [2.236, 2.794] | 0.1424 | 17.61 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3957 | 3609 | 348.1 | [309, 388.5] | 20.12 | 17.3 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.97 | 88.78 | 4.186 | [3.837, 4.545] | 0.1799 | 23.28 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3957 | 3469 | 487.5 | [459.8, 516.6] | 14.4 | 33.86 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004549 | 0.02104 | 0.01649 | [0.0148, 0.01826] | 0.00087 | 18.95 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.97 | 91.39 | 1.577 | [1.407, 1.746] | 0.08599 | 18.34 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3957 | 3467 | 490.2 | [286.1, 796.8] | 133.4 | 3.674 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004549 | 0.03937 | 0.03482 | [0.0316, 0.03824] | 0.00169 | 20.61 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004549 | 0.004861 | 0.0003123 | [-0.0005461, 0.001134] | 0.0004274 | 0.7305 | 0.22778 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.97 | 93.42 | -0.4492 | [-0.5975, -0.3174] | 0.07129 | -6.301 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 269.9 [235.9, 305.4] | 75.64 [35.74, 122.7] | 464.2 [414.8, 514.2] | n/a | 7.321 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001814 [0.0009765, 0.002614] | 0.0001804 [8.522e-05, 0.000299] | 0.003448 [0.0018, 0.005055] | n/a | 6.531 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.507 [2.236, 2.794] | 0.4821 [0.208, 0.8347] | 4.533 [4.126, 4.94] | n/a | 2.507 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 348.1 [309, 388.5] | 92.48 [48.88, 144.1] | 603.8 [548.1, 660.8] | n/a | 9.646 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.186 [3.837, 4.545] | 0.717 [0.4179, 1.089] | 7.656 [7.191, 8.134] | n/a | 4.186 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 487.5 [459.8, 516.6] | 275.1 [249.2, 302] | 700 [655.8, 743.9] | n/a | 14.05 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01649 [0.0148, 0.01826] | 0.001193 [0.0006098, 0.001888] | 0.03179 [0.02886, 0.0347] | n/a | 59.37 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.577 [1.407, 1.746] | 0.2012 [0.1488, 0.2624] | 2.953 [2.665, 3.247] | n/a | 1.577 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 490.2 [286.1, 796.8] | 100.4 [71.7, 125.3] | 880.1 [473.1, 1468] | n/a | 14.14 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03482 [0.0316, 0.03824] | 0.001097 [0.0005606, 0.001743] | 0.06855 [0.06343, 0.07401] | n/a | 125.4 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 75.64 [35.74, 122.7] | 0.0001804 [8.522e-05, 0.000299] | 0.4821 [0.208, 0.8347] | 92.48 [48.88, 144.1] | 0.717 [0.4179, 1.089] | 275.1 [249.2, 302] | 0.001193 [0.0006098, 0.001888] | 0.2012 [0.1488, 0.2624] | 100.4 [71.7, 125.3] | 0.001097 [0.0005606, 0.001743] |
| slow | 600 | 464.2 [414.8, 514.2] | 0.003448 [0.0018, 0.005055] | 4.533 [4.126, 4.94] | 603.8 [548.1, 660.8] | 7.656 [7.191, 8.134] | 700 [655.8, 743.9] | 0.03179 [0.02886, 0.0347] | 2.953 [2.665, 3.247] | 880.1 [473.1, 1468] | 0.06855 [0.06343, 0.07401] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3957 [3843, 4074] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 269.9 [235.9, 305.4] | 348.1 [309, 388.5] | 487.5 [459.8, 516.6] | 490.2 [286.1, 796.8] |
| rebuffer_ratio (lower better) | 0.004549 [0.003237, 0.006022] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.001814 [0.0009765, 0.002614] | 0.0003123 [-0.0005461, 0.001134] | 0.01649 [0.0148, 0.01826] | 0.03482 [0.0316, 0.03824] |
| vmaf_mean | 92.97 [92.46, 93.45] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.507 [2.236, 2.794] | 4.186 [3.837, 4.545] | 1.577 [1.407, 1.746] | -0.4492 [-0.5975, -0.3174] |
| p1203_o46 | 4.051 [4.012, 4.09] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.2935 [0.2679, 0.3192] | 0.3699 [0.3385, 0.4018] | 0.4276 [0.3989, 0.4566] | 0.5035 [0.4673, 0.5402] |
| stall_count (lower better) | 0.4175 [0.2992, 0.5617] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4192 [0.35, 0.4859] | 0.2458 [0.1875, 0.3017] | 1.25 [1.14, 1.363] | 3.288 [3.053, 3.522] |
| stall_duration_s (lower better) | 0.5369 [0.3664, 0.7408] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2026 [0.09679, 0.3163] | 0.03335 [-0.08356, 0.1521] | 1.809 [1.606, 2.026] | 7.221 [3.823, 12.34] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4129 [4022, 4239] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 180 [149.6, 211.3] | 244.6 [211.5, 279.7] | 152.9 [130.2, 176.7] | -207.4 [-235.2, -180.1] |
| switch_count (lower better) | 3.763 [3.538, 3.985] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 2.292 [2.037, 2.55] | 3.913 [3.553, 4.272] | 8.693 [8.34, 9.053] | 9.371 [8.928, 9.818] |
| switch_magnitude_rungs (lower better) | 6.74 [6.487, 6.993] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.918 [4.47, 5.379] | 8.691 [7.987, 9.411] | 10.53 [10.09, 10.98] | 11.41 [10.8, 12.04] |
| switch_magnitude_kbps (lower better) | 6352 [6079, 6629] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3925 [3520, 4335] | 5150 [4671, 5637] | 1.086e+04 [1.039e+04, 1.133e+04] | 1.292e+04 [1.224e+04, 1.363e+04] |
| yin_qoe_vmaf | 88.45 [87.48, 89.35] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 3.77 [3.355, 4.2] | 6.414 [5.866, 6.968] | 5.942 [5.443, 6.462] | 14.33 [7.576, 24.45] |
| worst_stall_s (lower better) | 0.2686 [0.2094, 0.332] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.1137 [0.0568, 0.1704] | 0.03243 [-0.02681, 0.08868] | 1.058 [0.9256, 1.2] | 1.6 [1.293, 1.993] |
| worst_segment_vmaf | 63.58 [62.96, 64.15] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.018 [6.231, 7.811] | 19.45 [18.23, 20.68] | 5.54 [4.876, 6.205] | 0.244 [0.01763, 0.4767] |
| vmaf_p5 | 86.52 [85.67, 87.36] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 7.774 [6.997, 8.577] | 17.78 [16.61, 18.94] | 6.25 [5.638, 6.882] | -0.1979 [-0.4436, 0.04805] |
| worst_segment_bitrate_kbps | 560 [553.1, 566.8] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 93.42 [84.23, 102.7] | 198.7 [186.2, 211.4] | 91.34 [81.82, 100.9] | 10.29 [7.025, 13.52] |
| worst_switch_step_rungs (lower better) | 3.509 [3.422, 3.596] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.625 [0.5666, 0.6842] | 1.153 [1.069, 1.237] | 0.3342 [0.2758, 0.3925] | 0.5908 [0.5425, 0.64] |
| redownload_bytes (lower better) | 1.099e+06 [9.674e+05, 1.234e+06] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.15e+06 [1.922e+06, 2.38e+06] | 2.3e+06 [2.068e+06, 2.528e+06] | 3.323e+06 [3.091e+06, 3.561e+06] | 1.319e+06 [1.129e+06, 1.508e+06] |
| total_bytes (lower better) | 5.282e+07 [5.15e+07, 5.417e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 1.169e+06 [7.244e+05, 1.603e+06] | 2.008e+05 [-2.413e+05, 6.209e+05] | 2.658e+06 [2.25e+06, 3.07e+06] | 5.049e+06 [4.577e+06, 5.528e+06] |
| ssim_db_mean | 18.9 [18.79, 19] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.3335 [0.2946, 0.3741] | 0.5128 [0.4647, 0.5622] | 0.2469 [0.2219, 0.2726] | -0.1541 [-0.18, -0.1294] |
| ssim_db_abs_change (lower better) | 0.7278 [0.7214, 0.7344] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1145 [0.1037, 0.1254] | 0.2213 [0.2039, 0.2388] | -0.01006 [-0.01749, -0.002269] | -0.05255 [-0.0607, -0.04408] |
| puffer_objective | 17.97 [17.81, 18.12] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.5267 [0.4615, 0.5955] | 0.7431 [0.6652, 0.822] | 0.9606 [0.8708, 1.056] | 2.683 [1.33, 4.715] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.5058 [0.3014, 0.7514] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 0.9672 (ub 1.184) | 0.5038 (ub 0.6937) | 6.137 (ub 6.87) | 11.22 (ub 11.9) |
| stall_duration_s_p99 | 10.26 [7.541, 24.81] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -0.1893 (ub 2.658) | -3.673 (ub -1.352) | 8.032 (ub 15.14) | 24.54 (ub 40.69) |
| stall_duration_s_max | 55.05 [35.69, 55.05] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 21.62 (ub 34.83) | 19.39 (ub 32.6) | 30.38 (ub 43.58) | 2126 (ub 2140) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 1)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 12 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z).
- pooled / ssim_db_abs_change / fugu: ML advantage -0.05255, p 2.1e-35, Holm 1.7e-33
(uncorrected one-sided 0.05 cells, descriptive: 4 of 80)
(excluded cells, outside the gate family, descriptive: 12 cells, 2 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 269.9 [235.9, 305.4], p 0.0001 | 348.1 [309, 388.5], p 0.0001 | 487.5 [459.8, 516.6], p 0.0001 | 490.2 [286.1, 796.8], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 426.9 [383.5, 471.9], p 0.0001 | 554.1 [501.9, 607.2], p 0.0001 | 921.8 [882.1, 963.9], p 0.0001 | 1007 [793, 1322], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 279.8 [243.6, 317.6], p 0.0001 | 347.8 [306.5, 390.2], p 0.0001 | 596.1 [560.6, 633.8], p 0.0001 | 923.5 [516.7, 1535], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 220.6 [191, 251.2], p 0.0001 | 282.9 [249.5, 317.8], p 0.0001 | 399.4 [374.7, 425.6], p 0.0001 | 436.1 [231.8, 743.6], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
