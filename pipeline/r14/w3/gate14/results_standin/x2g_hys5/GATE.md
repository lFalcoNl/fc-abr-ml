# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate x2g_hys5. 1200 windows, 1200 recordings, B=1000, seed 14050. analysis14 90f7ccbe478ddf0f from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.50. analysis14 gate: primary_all_rejected True, secondary_ok False (1 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 270 | 15.19 | True |
| dashjs_throughput:rebuffer_ratio | 0.002049 | 4.31 | True |
| dashjs_throughput:vmaf_mean | 2.464 | 17.89 | True |
| dashjs_bola:yin_qoe_bitrate | 348.2 | 16.93 | True |
| dashjs_bola:vmaf_mean | 4.143 | 23.39 | True |
| robustmpc:yin_qoe_bitrate | 487.6 | 31.91 | True |
| robustmpc:rebuffer_ratio | 0.01673 | 18.58 | True |
| robustmpc:vmaf_mean | 1.533 | 18.13 | True |
| fugu:yin_qoe_bitrate | 490.3 | 3.50 | True |
| fugu:rebuffer_ratio | 0.03506 | 20.42 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.000547 | 1.09 | - |
| (fugu:vmaf_mean, descriptive) | -0.4929 | -7.02 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -234.4, 95% CI [-265, -204.2]
- vmaf_p5 vs fugu: ML advantage -0.715, 95% CI [-0.9469, -0.4626]
- ssim_db_mean vs fugu: ML advantage -0.1715, 95% CI [-0.1981, -0.1457]
- ssim_db_abs_change vs fugu: ML advantage -0.04109, 95% CI [-0.04877, -0.03208]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.80 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=1000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 90f7ccbe478ddf0f.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3957 | 3687 | 270 | [237.2, 305.3] | 17.78 | 15.19 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004314 | 0.006363 | 0.002049 | [0.001159, 0.002943] | 0.0004754 | 4.31 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.92 | 90.46 | 2.464 | [2.204, 2.732] | 0.1377 | 17.89 | 0.00100 | 0.00999 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3957 | 3609 | 348.2 | [310.9, 389.1] | 20.57 | 16.93 | 0.00100 | 0.00999 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.92 | 88.78 | 4.143 | [3.774, 4.492] | 0.1771 | 23.39 | 0.00100 | 0.00999 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3957 | 3469 | 487.6 | [460.3, 518.5] | 15.28 | 31.91 | 0.00100 | 0.00999 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004314 | 0.02104 | 0.01673 | [0.01505, 0.01857] | 0.0009001 | 18.58 | 0.00100 | 0.00999 | yes |
| robustmpc | vmaf_mean | superiority | 92.92 | 91.39 | 1.533 | [1.362, 1.696] | 0.08458 | 18.13 | 0.00100 | 0.00999 | yes |
| fugu | yin_qoe_bitrate | superiority | 3957 | 3467 | 490.3 | [285.5, 844.3] | 139.9 | 3.504 | 0.00100 | 0.00999 | yes |
| fugu | rebuffer_ratio | superiority | 0.004314 | 0.03937 | 0.03506 | [0.03186, 0.0388] | 0.001717 | 20.42 | 0.00100 | 0.00999 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004314 | 0.004861 | 0.000547 | [-0.0004106, 0.001491] | 0.0004996 | 1.095 | 0.13187 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.92 | 93.42 | -0.4929 | [-0.6409, -0.3694] | 0.07026 | -7.016 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 270 [237.2, 305.3] | 57.95 [16.5, 100.3] | 482 [432.1, 531.6] | n/a | 7.322 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002049 [0.001159, 0.002943] | 0.0002056 [0.0001021, 0.0003324] | 0.003892 [0.001968, 0.005495] | n/a | 7.376 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.464 [2.204, 2.732] | 0.4548 [0.1679, 0.7934] | 4.473 [4.049, 4.9] | n/a | 2.464 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 348.2 [310.9, 389.1] | 74.79 [27.82, 122.6] | 621.5 [562.3, 679.3] | n/a | 9.647 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.143 [3.774, 4.492] | 0.6897 [0.3972, 1.053] | 7.596 [7.102, 8.077] | n/a | 4.143 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 487.6 [460.3, 518.5] | 257.4 [230.8, 284.7] | 717.8 [671.3, 764.7] | n/a | 14.05 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01673 [0.01505, 0.01857] | 0.001219 [0.0006748, 0.001909] | 0.03223 [0.02931, 0.0352] | n/a | 60.21 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.533 [1.362, 1.696] | 0.1739 [0.1186, 0.2366] | 2.893 [2.591, 3.185] | n/a | 1.533 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 490.3 [285.5, 844.3] | 82.74 [49.09, 113.7] | 897.8 [490.1, 1519] | n/a | 14.14 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03506 [0.03186, 0.0388] | 0.001122 [0.0005838, 0.001783] | 0.06899 [0.06371, 0.07427] | n/a | 126.2 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 57.95 [16.5, 100.3] | 0.0002056 [0.0001021, 0.0003324] | 0.4548 [0.1679, 0.7934] | 74.79 [27.82, 122.6] | 0.6897 [0.3972, 1.053] | 257.4 [230.8, 284.7] | 0.001219 [0.0006748, 0.001909] | 0.1739 [0.1186, 0.2366] | 82.74 [49.09, 113.7] | 0.001122 [0.0005838, 0.001783] |
| slow | 600 | 482 [432.1, 531.6] | 0.003892 [0.001968, 0.005495] | 4.473 [4.049, 4.9] | 621.5 [562.3, 679.3] | 7.596 [7.102, 8.077] | 717.8 [671.3, 764.7] | 0.03223 [0.02931, 0.0352] | 2.893 [2.591, 3.185] | 897.8 [490.1, 1519] | 0.06899 [0.06371, 0.07427] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3957 [3844, 4069] | 3687 [3567, 3806] | 3609 [3483, 3733] | 3469 [3343, 3590] | 3467 [3089, 3735] | 270 [237.2, 305.3] | 348.2 [310.9, 389.1] | 487.6 [460.3, 518.5] | 490.3 [285.5, 844.3] |
| rebuffer_ratio (lower better) | 0.004314 [0.002917, 0.005927] | 0.006363 [0.004937, 0.008053] | 0.004861 [0.003558, 0.006416] | 0.02104 [0.01898, 0.02351] | 0.03937 [0.03549, 0.04396] | 0.002049 [0.001159, 0.002943] | 0.000547 [-0.0004106, 0.001491] | 0.01673 [0.01505, 0.01857] | 0.03506 [0.03186, 0.0388] |
| vmaf_mean | 92.92 [92.4, 93.41] | 90.46 [89.83, 91.07] | 88.78 [88.12, 89.44] | 91.39 [90.8, 91.96] | 93.42 [92.99, 93.83] | 2.464 [2.204, 2.732] | 4.143 [3.774, 4.492] | 1.533 [1.362, 1.696] | -0.4929 [-0.6409, -0.3694] |
| p1203_o46 | 4.059 [4.018, 4.097] | 3.758 [3.708, 3.806] | 3.681 [3.629, 3.732] | 3.624 [3.571, 3.677] | 3.548 [3.49, 3.605] | 0.3009 [0.2744, 0.3268] | 0.3773 [0.3472, 0.4097] | 0.435 [0.4058, 0.4658] | 0.511 [0.4752, 0.5488] |
| stall_count (lower better) | 0.375 [0.2591, 0.5275] | 0.8367 [0.705, 0.9992] | 0.6633 [0.5416, 0.8217] | 1.667 [1.519, 1.844] | 3.705 [3.427, 3.998] | 0.4617 [0.3933, 0.5317] | 0.2883 [0.2267, 0.3525] | 1.292 [1.179, 1.413] | 3.33 [3.089, 3.56] |
| stall_duration_s (lower better) | 0.5257 [0.3329, 0.7559] | 0.7395 [0.5362, 0.9937] | 0.5702 [0.3832, 0.8083] | 2.346 [2.082, 2.666] | 7.758 [4.255, 13.73] | 0.2138 [0.07754, 0.3481] | 0.04455 [-0.0963, 0.1876] | 1.82 [1.607, 2.051] | 7.232 [3.812, 13.01] |
| startup_time_s (lower better) | 0.5852 [0.5129, 0.6774] | 0.5464 [0.4928, 0.6125] | 0.5464 [0.4928, 0.6125] | 0.5852 [0.5129, 0.6774] | 0.5852 [0.5129, 0.6774] | -0.03876 [-0.07449, -0.01003] | -0.03876 [-0.07449, -0.01003] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4102 [3996, 4206] | 3949 [3834, 4061] | 3884 [3767, 4002] | 3976 [3865, 4084] | 4336 [4233, 4434] | 153 [123.4, 183.3] | 217.5 [185.3, 251.8] | 125.8 [101.2, 152] | -234.4 [-265, -204.2] |
| switch_count (lower better) | 2.522 [2.385, 2.658] | 6.056 [5.724, 6.381] | 7.677 [7.232, 8.109] | 12.46 [12.02, 12.9] | 13.13 [12.64, 13.64] | 3.533 [3.257, 3.826] | 5.154 [4.762, 5.546] | 9.934 [9.556, 10.33] | 10.61 [10.17, 11.08] |
| switch_magnitude_rungs (lower better) | 5.471 [5.276, 5.665] | 11.66 [11.14, 12.14] | 15.43 [14.67, 16.18] | 17.27 [16.8, 17.75] | 18.15 [17.55, 18.76] | 6.187 [5.684, 6.68] | 9.96 [9.22, 10.7] | 11.8 [11.3, 12.29] | 12.68 [12.07, 13.32] |
| switch_magnitude_kbps (lower better) | 4981 [4794, 5161] | 1.028e+04 [9808, 1.072e+04] | 1.15e+04 [1.096e+04, 1.204e+04] | 1.721e+04 [1.673e+04, 1.774e+04] | 1.928e+04 [1.866e+04, 2.001e+04] | 5296 [4855, 5749] | 6521 [5985, 7051] | 1.223e+04 [1.173e+04, 1.276e+04] | 1.43e+04 [1.365e+04, 1.505e+04] |
| yin_qoe_vmaf | 88.48 [87.44, 89.41] | 84.68 [83.53, 85.74] | 82.03 [80.89, 83.13] | 82.51 [81.23, 83.68] | 74.12 [61.84, 81.52] | 3.797 [3.361, 4.235] | 6.442 [5.886, 7.009] | 5.969 [5.441, 6.497] | 14.35 [7.556, 25.81] |
| worst_stall_s (lower better) | 0.2469 [0.1785, 0.3229] | 0.3823 [0.3197, 0.4451] | 0.301 [0.2532, 0.3537] | 1.326 [1.184, 1.49] | 1.868 [1.539, 2.309] | 0.1354 [0.06874, 0.202] | 0.05413 [-0.01136, 0.1222] | 1.079 [0.9422, 1.224] | 1.622 [1.302, 2.049] |
| worst_segment_vmaf | 63.42 [62.79, 63.99] | 56.56 [55.55, 57.52] | 44.13 [42.91, 45.41] | 58.04 [57.17, 58.86] | 63.33 [62.71, 63.92] | 6.858 [6.091, 7.638] | 19.29 [18.07, 20.47] | 5.381 [4.733, 6.033] | 0.08453 [-0.1717, 0.3246] |
| vmaf_p5 | 86.01 [85.12, 86.84] | 78.75 [77.5, 80] | 68.74 [67.16, 70.34] | 80.27 [79.09, 81.41] | 86.72 [85.84, 87.52] | 7.257 [6.486, 8.055] | 17.26 [16.05, 18.36] | 5.733 [5.097, 6.354] | -0.715 [-0.9469, -0.4626] |
| worst_segment_bitrate_kbps | 558.2 [551.1, 564.9] | 466.6 [455.2, 477.1] | 361.4 [348.4, 374] | 468.7 [457.1, 479.9] | 549.7 [542.2, 556.9] | 91.56 [82.36, 101] | 196.8 [184.2, 208.5] | 89.47 [79.86, 98.98] | 8.427 [4.862, 11.99] |
| worst_switch_step_rungs (lower better) | 3.422 [3.333, 3.505] | 4.134 [4.058, 4.205] | 4.662 [4.587, 4.739] | 3.843 [3.757, 3.923] | 4.1 [4.027, 4.166] | 0.7117 [0.6483, 0.7733] | 1.24 [1.145, 1.326] | 0.4208 [0.36, 0.4833] | 0.6775 [0.6225, 0.7342] |
| redownload_bytes (lower better) | 9.839e+05 [8.933e+05, 1.076e+06] | 3.248e+06 [3.018e+06, 3.496e+06] | 3.398e+06 [3.164e+06, 3.646e+06] | 4.422e+06 [4.184e+06, 4.708e+06] | 2.418e+06 [2.257e+06, 2.598e+06] | 2.264e+06 [2.045e+06, 2.5e+06] | 2.414e+06 [2.187e+06, 2.653e+06] | 3.438e+06 [3.205e+06, 3.692e+06] | 1.434e+06 [1.254e+06, 1.61e+06] |
| total_bytes (lower better) | 5.236e+07 [5.104e+07, 5.367e+07] | 5.399e+07 [5.269e+07, 5.527e+07] | 5.302e+07 [5.172e+07, 5.426e+07] | 5.548e+07 [5.425e+07, 5.668e+07] | 5.787e+07 [5.671e+07, 5.901e+07] | 1.633e+06 [1.192e+06, 2.081e+06] | 6.644e+05 [2.188e+05, 1.111e+06] | 3.121e+06 [2.709e+06, 3.599e+06] | 5.513e+06 [4.998e+06, 6.062e+06] |
| ssim_db_mean | 18.88 [18.77, 18.98] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.14] | 0.316 [0.2783, 0.354] | 0.4954 [0.45, 0.5443] | 0.2295 [0.2036, 0.2548] | -0.1715 [-0.1981, -0.1457] |
| ssim_db_abs_change (lower better) | 0.7163 [0.7102, 0.723] | 0.8423 [0.8312, 0.8533] | 0.9491 [0.9324, 0.9656] | 0.7177 [0.7084, 0.727] | 0.6752 [0.6662, 0.6848] | 0.126 [0.1148, 0.1369] | 0.2328 [0.2152, 0.2507] | 0.001394 [-0.006327, 0.009546] | -0.04109 [-0.04877, -0.03208] |
| puffer_objective | 17.97 [17.8, 18.12] | 17.44 [17.25, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.79, 17.2] | 15.28 [12.88, 16.73] | 0.525 [0.4552, 0.599] | 0.7414 [0.6632, 0.8335] | 0.9589 [0.8625, 1.057] | 2.681 [1.318, 4.97] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.2272 [0.08325, 0.3836] | 1.473 [1.155, 1.694] | 1.01 [0.8405, 1.149] | 6.643 [5.963, 7.534] | 11.73 [10.72, 12.49] | 1.246 (ub 1.442) | 0.7824 (ub 0.9133) | 6.415 (ub 7.159) | 11.5 (ub 12.17) |
| stall_duration_s_p99 | 10.96 [7.531, 28.35] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -0.8918 (ub 2.657) | -4.376 (ub -1.447) | 7.329 (ub 13.62) | 23.83 (ub 41.61) |
| stall_duration_s_max | 59.31 [38.54, 59.31] | 76.68 [39.47, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 17.37 (ub 32.93) | 15.14 (ub 30.69) | 26.12 (ub 41.68) | 2122 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.016, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.016, 1.226] | 1.102 [1.016, 1.226] | 0 (ub 0.004155) | 0 (ub 0.004155) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.513, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.513, 10.51] | 6.082 [4.513, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 1)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 12 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z).
- pooled / ssim_db_abs_change / fugu: ML advantage -0.04109, p 1.7e-21, Holm 1.3e-19
(uncorrected one-sided 0.05 cells, descriptive: 3 of 80)
(excluded cells, outside the gate family, descriptive: 12 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 270 [237.2, 305.3], p 0.000999 | 348.2 [310.9, 389.1], p 0.000999 | 487.6 [460.3, 518.5], p 0.000999 | 490.3 [285.5, 844.3], p 0.000999 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 481.8 [438.7, 526.9], p 0.000999 | 609 [558.2, 665.5], p 0.000999 | 976.7 [936.8, 1022], p 0.000999 | 1062 [847.8, 1414], p 0.000999 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 280.5 [244.8, 320.8], p 0.000999 | 348.5 [308.1, 394.9], p 0.000999 | 596.8 [560.6, 636.7], p 0.000999 | 924.2 [516.9, 1626], p 0.000999 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 211.6 [183.2, 242.6], p 0.000999 | 274 [241.5, 310.1], p 0.000999 | 390.5 [365.3, 417.4], p 0.000999 | 427.2 [222, 779.3], p 0.000999 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
