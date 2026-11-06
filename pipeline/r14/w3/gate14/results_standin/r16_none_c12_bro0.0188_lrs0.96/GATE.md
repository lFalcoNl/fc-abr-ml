# R16 SEL descriptive (r16_none_c12_bro0.0188_lrs0.96): PASS

Candidate r16_none_c12_bro0.0188_lrs0.96. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.05. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 320.9 | 16.32 | True |
| dashjs_throughput:rebuffer_ratio | 0.003121 | 8.03 | True |
| dashjs_throughput:vmaf_mean | 2.885 | 18.11 | True |
| dashjs_bola:yin_qoe_bitrate | 399.1 | 17.91 | True |
| dashjs_bola:vmaf_mean | 4.564 | 23.57 | True |
| robustmpc:yin_qoe_bitrate | 538.5 | 33.29 | True |
| robustmpc:rebuffer_ratio | 0.0178 | 20.36 | True |
| robustmpc:vmaf_mean | 1.955 | 19.54 | True |
| fugu:yin_qoe_bitrate | 541.2 | 4.05 | True |
| fugu:rebuffer_ratio | 0.03613 | 21.32 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001619 | 4.17 | - |
| (fugu:vmaf_mean, descriptive) | -0.07113 | -1.11 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -158.4, 95% CI [-183.2, -134]
- vmaf_p5 vs fugu: ML advantage -1.816, 95% CI [-2.159, -1.481]
- ssim_db_mean vs fugu: ML advantage -0.105, 95% CI [-0.1284, -0.08169]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4008 | 3687 | 320.9 | [283.5, 360.2] | 19.66 | 16.32 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003242 | 0.006363 | 0.003121 | [0.00234, 0.00388] | 0.0003886 | 8.032 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.34 | 90.46 | 2.885 | [2.58, 3.205] | 0.1593 | 18.11 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4008 | 3609 | 399.1 | [355.7, 443.4] | 22.29 | 17.91 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.34 | 88.78 | 4.564 | [4.192, 4.947] | 0.1936 | 23.57 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4008 | 3469 | 538.5 | [506.9, 570.1] | 16.17 | 33.29 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003242 | 0.02104 | 0.0178 | [0.01609, 0.01955] | 0.0008742 | 20.36 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.34 | 91.39 | 1.955 | [1.76, 2.153] | 0.1001 | 19.54 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4008 | 3467 | 541.2 | [336, 846.3] | 133.6 | 4.051 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003242 | 0.03937 | 0.03613 | [0.03285, 0.03953] | 0.001695 | 21.32 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003242 | 0.004861 | 0.001619 | [0.0008236, 0.002355] | 0.000388 | 4.172 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.34 | 93.42 | -0.07113 | [-0.2034, 0.04724] | 0.06411 | -1.109 | 0.86751 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 320.9 [283.5, 360.2] | 10.66 [-31.17, 59] | 631.1 [579.7, 684.1] | n/a | 8.703 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.003121 [0.00234, 0.00388] | 0.0002514 [0.0001309, 0.000397] | 0.00599 [0.004476, 0.00743] | n/a | 11.23 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.885 [2.58, 3.205] | 0.2965 [0.01784, 0.6574] | 5.474 [5.016, 5.924] | n/a | 2.885 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 399.1 [355.7, 443.4] | 27.5 [-18.33, 80.28] | 770.6 [712.7, 830.1] | n/a | 11.06 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.564 [4.192, 4.947] | 0.5315 [0.2279, 0.9101] | 8.597 [8.11, 9.089] | n/a | 4.564 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 538.5 [506.9, 570.1] | 210.1 [182.3, 239.5] | 866.9 [824, 910] | n/a | 15.52 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0178 [0.01609, 0.01955] | 0.001264 [0.0006849, 0.00196] | 0.03433 [0.03155, 0.03716] | n/a | 64.07 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.955 [1.76, 2.153] | 0.01569 [-0.04122, 0.07895] | 3.894 [3.573, 4.22] | n/a | 1.955 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 541.2 [336, 846.3] | 35.45 [12.03, 57.51] | 1047 [639.1, 1632] | n/a | 15.61 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03613 [0.03285, 0.03953] | 0.001168 [0.0006235, 0.001822] | 0.07109 [0.06612, 0.07653] | n/a | 130.1 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 10.66 [-31.17, 59] | 0.0002514 [0.0001309, 0.000397] | 0.2965 [0.01784, 0.6574] | 27.5 [-18.33, 80.28] | 0.5315 [0.2279, 0.9101] | 210.1 [182.3, 239.5] | 0.001264 [0.0006849, 0.00196] | 0.01569 [-0.04122, 0.07895] | 35.45 [12.03, 57.51] | 0.001168 [0.0006235, 0.001822] |
| slow | 600 | 631.1 [579.7, 684.1] | 0.00599 [0.004476, 0.00743] | 5.474 [5.016, 5.924] | 770.6 [712.7, 830.1] | 8.597 [8.11, 9.089] | 866.9 [824, 910] | 0.03433 [0.03155, 0.03716] | 3.894 [3.573, 4.22] | 1047 [639.1, 1632] | 0.07109 [0.06612, 0.07653] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4008 [3902, 4116] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 320.9 [283.5, 360.2] | 399.1 [355.7, 443.4] | 538.5 [506.9, 570.1] | 541.2 [336, 846.3] |
| rebuffer_ratio (lower better) | 0.003242 [0.001965, 0.004737] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.003121 [0.00234, 0.00388] | 0.001619 [0.0008236, 0.002355] | 0.0178 [0.01609, 0.01955] | 0.03613 [0.03285, 0.03953] |
| vmaf_mean | 93.34 [92.91, 93.76] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.885 [2.58, 3.205] | 4.564 [4.192, 4.947] | 1.955 [1.76, 2.153] | -0.07113 [-0.2034, 0.04724] |
| p1203_o46 | 4.107 [4.071, 4.141] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3489 [0.3209, 0.3772] | 0.4253 [0.3913, 0.4601] | 0.483 [0.4517, 0.5143] | 0.5589 [0.5202, 0.5977] |
| stall_count (lower better) | 0.3125 [0.1942, 0.4583] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.5242 [0.4525, 0.595] | 0.3508 [0.29, 0.4083] | 1.355 [1.243, 1.469] | 3.393 [3.152, 3.632] |
| stall_duration_s (lower better) | 0.41 [0.2327, 0.6234] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.3295 [0.2325, 0.4218] | 0.1603 [0.05684, 0.2535] | 1.936 [1.736, 2.14] | 7.348 [3.955, 12.45] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4178 [4079, 4278] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 229 [195.1, 264.3] | 293.5 [256.5, 331.5] | 201.8 [178.1, 225] | -158.4 [-183.2, -134] |
| switch_count (lower better) | 4.385 [4.172, 4.601] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.671 [1.407, 1.933] | 3.292 [2.927, 3.653] | 8.072 [7.723, 8.422] | 8.749 [8.334, 9.153] |
| switch_magnitude_rungs (lower better) | 6.948 [6.741, 7.163] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.709 [4.247, 5.181] | 8.482 [7.758, 9.212] | 10.32 [9.885, 10.76] | 11.2 [10.62, 11.78] |
| switch_magnitude_kbps (lower better) | 6433 [6247, 6617] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3844 [3425, 4266] | 5069 [4574, 5559] | 1.078e+04 [1.031e+04, 1.125e+04] | 1.284e+04 [1.22e+04, 1.35e+04] |
| yin_qoe_vmaf | 89.19 [88.24, 90.05] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.515 [4.073, 4.974] | 7.159 [6.588, 7.745] | 6.687 [6.155, 7.231] | 15.07 [8.319, 25.19] |
| worst_stall_s (lower better) | 0.1404 [0.09721, 0.189] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.2419 [0.1923, 0.2944] | 0.1606 [0.1115, 0.2084] | 1.186 [1.055, 1.326] | 1.728 [1.42, 2.122] |
| worst_segment_vmaf | 63.86 [63.26, 64.41] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.298 [6.496, 8.103] | 19.73 [18.49, 20.97] | 5.82 [5.149, 6.492] | 0.524 [0.2738, 0.7699] |
| vmaf_p5 | 84.9 [84.05, 85.74] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 6.155 [5.355, 6.974] | 16.16 [15, 17.29] | 4.632 [3.979, 5.293] | -1.816 [-2.159, -1.481] |
| worst_segment_bitrate_kbps | 560.8 [554, 567.5] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 94.2 [84.93, 103.7] | 199.4 [186.8, 212.1] | 92.11 [82.6, 101.5] | 11.07 [7.455, 14.74] |
| worst_switch_step_rungs (lower better) | 3.166 [3.09, 3.242] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.9683 [0.9033, 1.032] | 1.497 [1.411, 1.583] | 0.6775 [0.6158, 0.7392] | 0.9342 [0.8783, 0.99] |
| redownload_bytes (lower better) | 3.5e+05 [3.304e+05, 3.695e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.898e+06 [2.651e+06, 3.146e+06] | 3.048e+06 [2.792e+06, 3.299e+06] | 4.072e+06 [3.808e+06, 4.336e+06] | 2.068e+06 [1.891e+06, 2.244e+06] |
| total_bytes (lower better) | 5.262e+07 [5.136e+07, 5.389e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 1.376e+06 [9.537e+05, 1.79e+06] | 4.075e+05 [-6846, 8.059e+05] | 2.865e+06 [2.497e+06, 3.232e+06] | 5.256e+06 [4.814e+06, 5.697e+06] |
| ssim_db_mean | 18.94 [18.85, 19.04] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.3825 [0.3387, 0.4281] | 0.5619 [0.5088, 0.6156] | 0.296 [0.2681, 0.3239] | -0.105 [-0.1284, -0.08169] |
| ssim_db_abs_change (lower better) | 0.6799 [0.6739, 0.6863] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1624 [0.1497, 0.1751] | 0.2693 [0.2497, 0.2887] | 0.03787 [0.02852, 0.04728] | -0.004617 [-0.01378, 0.004668] |
| puffer_objective | 18.11 [17.97, 18.25] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.6735 [0.6048, 0.7427] | 0.8899 [0.8086, 0.9728] | 1.107 [1.011, 1.206] | 2.83 [1.478, 4.863] |
| ssim_db_switch_part (lower better) | 0.1587 [0.1551, 0.1626] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1565 [0.1439, 0.1694] | 0.2832 [0.2618, 0.3047] | 0.1759 [0.1662, 0.1854] | 0.1702 [0.1585, 0.1824] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0 [0, 0.002208] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.473 (ub 1.69) | 1.01 (ub 1.1) | 6.643 (ub 7.339) | 11.73 (ub 12.41) |
| stall_duration_s_p99 | 7.433 [3.936, 32.19] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 2.633 (ub 5.336) | -0.851 (ub 2.054) | 10.85 (ub 15.27) | 27.36 (ub 41.04) |
| stall_duration_s_max | 59.4 [35.12, 59.4] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 17.28 (ub 17.28) | 15.05 (ub 15.05) | 26.04 (ub 26.04) | 2122 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 320.9 [283.5, 360.2], p 0.0001 | 399.1 [355.7, 443.4], p 0.0001 | 538.5 [506.9, 570.1], p 0.0001 | 541.2 [336, 846.3], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 474.6 [426.5, 523.8], p 0.0001 | 601.8 [544, 659.8], p 0.0001 | 969.5 [925.2, 1014], p 0.0001 | 1055 [839.1, 1369], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 338.3 [299.1, 379.7], p 0.0001 | 406.4 [360.8, 452.5], p 0.0001 | 654.6 [614.9, 695], p 0.0001 | 982 [574.3, 1593], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 260.8 [228.5, 294.7], p 0.0001 | 323.1 [286.1, 361.1], p 0.0001 | 439.7 [411.7, 468], p 0.0001 | 476.3 [271.3, 782.2], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
