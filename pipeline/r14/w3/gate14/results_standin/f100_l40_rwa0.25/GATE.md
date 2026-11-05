# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate f100_l40_rwa0.25. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 90f7ccbe478ddf0f from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.65. analysis14 gate: primary_all_rejected True, secondary_ok False (1 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 266.8 | 15.07 | True |
| dashjs_throughput:rebuffer_ratio | 0.002093 | 5.15 | True |
| dashjs_throughput:vmaf_mean | 2.453 | 17.27 | True |
| dashjs_bola:yin_qoe_bitrate | 345 | 17.07 | True |
| dashjs_bola:vmaf_mean | 4.132 | 23.06 | True |
| robustmpc:yin_qoe_bitrate | 484.4 | 33.38 | True |
| robustmpc:rebuffer_ratio | 0.01677 | 19.11 | True |
| robustmpc:vmaf_mean | 1.522 | 17.87 | True |
| fugu:yin_qoe_bitrate | 487.2 | 3.65 | True |
| fugu:rebuffer_ratio | 0.0351 | 20.65 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0005914 | 1.49 | - |
| (fugu:vmaf_mean, descriptive) | -0.504 | -6.90 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -214.2, 95% CI [-242.3, -186.9]
- vmaf_p5 vs fugu: ML advantage -0.2722, 95% CI [-0.5247, -0.01552]
- ssim_db_mean vs fugu: ML advantage -0.1629, 95% CI [-0.1889, -0.1383]
- ssim_db_abs_change vs robustmpc: ML advantage -0.009653, 95% CI [-0.01718, -0.001833]
- ssim_db_abs_change vs fugu: ML advantage -0.05214, 95% CI [-0.06033, -0.0436]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3954 | 3687 | 266.8 | [233, 302.2] | 17.7 | 15.07 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004269 | 0.006363 | 0.002093 | [0.001305, 0.002887] | 0.0004066 | 5.148 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.91 | 90.46 | 2.453 | [2.183, 2.736] | 0.142 | 17.27 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3954 | 3609 | 345 | [306.2, 385.9] | 20.21 | 17.07 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.91 | 88.78 | 4.132 | [3.783, 4.486] | 0.1791 | 23.06 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3954 | 3469 | 484.4 | [456.9, 513.6] | 14.51 | 33.38 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004269 | 0.02104 | 0.01677 | [0.01508, 0.01852] | 0.0008774 | 19.11 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.91 | 91.39 | 1.522 | [1.355, 1.688] | 0.08519 | 17.87 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3954 | 3467 | 487.2 | [283.4, 793.4] | 133.5 | 3.649 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004269 | 0.03937 | 0.0351 | [0.03185, 0.03854] | 0.0017 | 20.65 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004269 | 0.004861 | 0.0005914 | [-0.0002031, 0.001354] | 0.0003967 | 1.491 | 0.06799 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.91 | 93.42 | -0.504 | [-0.6578, -0.3682] | 0.07305 | -6.899 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 266.8 [233, 302.2] | 76.15 [36.06, 123.6] | 457.5 [408.5, 507.7] | n/a | 7.237 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002093 [0.001305, 0.002887] | 0.0001804 [8.522e-05, 0.000299] | 0.004006 [0.002426, 0.005561] | n/a | 7.536 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.453 [2.183, 2.736] | 0.4815 [0.2061, 0.8353] | 4.424 [4.017, 4.832] | n/a | 2.453 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 345 [306.2, 385.9] | 93 [49.18, 144.8] | 597.1 [541, 655.1] | n/a | 9.561 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.132 [3.783, 4.486] | 0.7164 [0.4167, 1.089] | 7.547 [7.084, 8.016] | n/a | 4.132 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 484.4 [456.9, 513.6] | 275.6 [249.7, 302.8] | 693.3 [648.8, 738.1] | n/a | 13.96 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01677 [0.01508, 0.01852] | 0.001193 [0.0006098, 0.001888] | 0.03235 [0.02941, 0.03528] | n/a | 60.37 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.522 [1.355, 1.688] | 0.2006 [0.1487, 0.2614] | 2.844 [2.556, 3.139] | n/a | 1.522 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 487.2 [283.4, 793.4] | 100.9 [72.55, 125.8] | 873.4 [466.2, 1465] | n/a | 14.05 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.0351 [0.03185, 0.03854] | 0.001097 [0.0005606, 0.001743] | 0.0691 [0.06398, 0.07458] | n/a | 126.4 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 76.15 [36.06, 123.6] | 0.0001804 [8.522e-05, 0.000299] | 0.4815 [0.2061, 0.8353] | 93 [49.18, 144.8] | 0.7164 [0.4167, 1.089] | 275.6 [249.7, 302.8] | 0.001193 [0.0006098, 0.001888] | 0.2006 [0.1487, 0.2614] | 100.9 [72.55, 125.8] | 0.001097 [0.0005606, 0.001743] |
| slow | 600 | 457.5 [408.5, 507.7] | 0.004006 [0.002426, 0.005561] | 4.424 [4.017, 4.832] | 597.1 [541, 655.1] | 7.547 [7.084, 8.016] | 693.3 [648.8, 738.1] | 0.03235 [0.02941, 0.03528] | 2.844 [2.556, 3.139] | 873.4 [466.2, 1465] | 0.0691 [0.06398, 0.07458] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3954 [3840, 4070] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 266.8 [233, 302.2] | 345 [306.2, 385.9] | 484.4 [456.9, 513.6] | 487.2 [283.4, 793.4] |
| rebuffer_ratio (lower better) | 0.004269 [0.003013, 0.005709] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002093 [0.001305, 0.002887] | 0.0005914 [-0.0002031, 0.001354] | 0.01677 [0.01508, 0.01852] | 0.0351 [0.03185, 0.03854] |
| vmaf_mean | 92.91 [92.4, 93.4] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.453 [2.183, 2.736] | 4.132 [3.783, 4.486] | 1.522 [1.355, 1.688] | -0.504 [-0.6578, -0.3682] |
| p1203_o46 | 4.051 [4.012, 4.09] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.2932 [0.2676, 0.3191] | 0.3696 [0.3379, 0.4016] | 0.4273 [0.3984, 0.4565] | 0.5033 [0.4665, 0.5403] |
| stall_count (lower better) | 0.3908 [0.2758, 0.5333] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4458 [0.3775, 0.5117] | 0.2725 [0.2158, 0.3275] | 1.277 [1.167, 1.388] | 3.314 [3.077, 3.551] |
| stall_duration_s (lower better) | 0.5031 [0.3395, 0.6987] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2363 [0.1319, 0.3483] | 0.06709 [-0.03764, 0.1771] | 1.843 [1.638, 2.059] | 7.254 [3.865, 12.36] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4122 [4014, 4232] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 173.2 [142.7, 204.7] | 237.8 [204.7, 272.9] | 146.1 [123.6, 169.9] | -214.2 [-242.3, -186.9] |
| switch_count (lower better) | 3.699 [3.482, 3.915] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 2.357 [2.098, 2.618] | 3.978 [3.621, 4.339] | 8.758 [8.407, 9.116] | 9.435 [8.99, 9.882] |
| switch_magnitude_rungs (lower better) | 6.652 [6.408, 6.9] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 5.005 [4.554, 5.468] | 8.778 [8.063, 9.501] | 10.62 [10.17, 11.07] | 11.49 [10.88, 12.13] |
| switch_magnitude_kbps (lower better) | 6269 [6003, 6536] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 4008 [3596, 4428] | 5234 [4745, 5723] | 1.094e+04 [1.047e+04, 1.143e+04] | 1.301e+04 [1.233e+04, 1.371e+04] |
| yin_qoe_vmaf | 88.46 [87.51, 89.35] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 3.783 [3.365, 4.213] | 6.428 [5.884, 6.972] | 5.955 [5.445, 6.474] | 14.34 [7.594, 24.49] |
| worst_stall_s (lower better) | 0.2512 [0.1919, 0.3128] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.1311 [0.07512, 0.1864] | 0.04978 [-0.005809, 0.1031] | 1.075 [0.9437, 1.218] | 1.617 [1.309, 2.014] |
| worst_segment_vmaf | 63.52 [62.91, 64.1] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 6.962 [6.179, 7.748] | 19.39 [18.17, 20.62] | 5.485 [4.828, 6.145] | 0.1883 [-0.04195, 0.422] |
| vmaf_p5 | 86.45 [85.6, 87.28] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 7.7 [6.926, 8.496] | 17.71 [16.54, 18.85] | 6.176 [5.57, 6.806] | -0.2722 [-0.5247, -0.01552] |
| worst_segment_bitrate_kbps | 559.2 [552.2, 566] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 92.57 [83.33, 102] | 197.8 [185.3, 210.5] | 90.48 [80.95, 99.92] | 9.435 [6.111, 12.86] |
| worst_switch_step_rungs (lower better) | 3.507 [3.42, 3.595] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.6267 [0.5675, 0.6858] | 1.155 [1.07, 1.24] | 0.3358 [0.2758, 0.395] | 0.5925 [0.5442, 0.6425] |
| redownload_bytes (lower better) | 1.123e+06 [9.885e+05, 1.262e+06] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.125e+06 [1.896e+06, 2.354e+06] | 2.275e+06 [2.043e+06, 2.503e+06] | 3.299e+06 [3.068e+06, 3.53e+06] | 1.295e+06 [1.102e+06, 1.482e+06] |
| total_bytes (lower better) | 5.276e+07 [5.143e+07, 5.412e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 1.234e+06 [7.898e+05, 1.67e+06] | 2.661e+05 [-1.783e+05, 6.88e+05] | 2.723e+06 [2.311e+06, 3.133e+06] | 5.115e+06 [4.636e+06, 5.595e+06] |
| ssim_db_mean | 18.89 [18.78, 18.99] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.3246 [0.2857, 0.3653] | 0.5039 [0.4559, 0.5532] | 0.238 [0.2131, 0.2638] | -0.1629 [-0.1889, -0.1383] |
| ssim_db_abs_change (lower better) | 0.7274 [0.721, 0.734] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1149 [0.1041, 0.1258] | 0.2218 [0.2042, 0.2394] | -0.009653 [-0.01718, -0.001833] | -0.05214 [-0.06033, -0.0436] |
| puffer_objective | 17.97 [17.82, 18.12] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.5318 [0.4655, 0.5994] | 0.7481 [0.6735, 0.8263] | 0.9657 [0.8759, 1.061] | 2.688 [1.338, 4.722] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.3514 [0.1886, 0.6683] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.122 (ub 1.308) | 0.6582 (ub 0.7849) | 6.291 (ub 6.997) | 11.38 (ub 12.03) |
| stall_duration_s_p99 | 11.38 [7.188, 25.77] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -1.315 (ub 2.427) | -4.799 (ub -1.131) | 6.907 (ub 15.14) | 23.41 (ub 40.78) |
| stall_duration_s_max | 55.05 [33.61, 55.05] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 21.62 (ub 40.99) | 19.39 (ub 38.76) | 30.38 (ub 49.75) | 2126 (ub 2146) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 1)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 12 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z).
- pooled / ssim_db_abs_change / fugu: ML advantage -0.05214, p 9.2e-35, Holm 7.3e-33
(uncorrected one-sided 0.05 cells, descriptive: 4 of 80)
(excluded cells, outside the gate family, descriptive: 12 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 266.8 [233, 302.2], p 0.0001 | 345 [306.2, 385.9], p 0.0001 | 484.4 [456.9, 513.6], p 0.0001 | 487.2 [283.4, 793.4], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 427.2 [384.1, 471.9], p 0.0001 | 554.4 [501.6, 607.7], p 0.0001 | 922.1 [882.2, 963.5], p 0.0001 | 1007 [793.3, 1322], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 278.7 [242.6, 315.7], p 0.0001 | 346.7 [305.7, 389], p 0.0001 | 595 [559.1, 632.8], p 0.0001 | 922.4 [516.3, 1537], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 218.5 [189.3, 249.3], p 0.0001 | 280.9 [247.7, 315.9], p 0.0001 | 397.4 [372.5, 423.5], p 0.0001 | 434.1 [229.9, 741.2], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
