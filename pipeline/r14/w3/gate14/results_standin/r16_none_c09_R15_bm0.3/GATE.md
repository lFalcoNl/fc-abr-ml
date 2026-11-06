# R16 SEL descriptive (r16_none_c09_R15_bm0.3): PASS

Candidate r16_none_c09_R15_bm0.3. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.29. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 352.7 | 17.59 | True |
| dashjs_throughput:rebuffer_ratio | 0.002849 | 7.81 | True |
| dashjs_throughput:vmaf_mean | 2.919 | 18.34 | True |
| dashjs_bola:yin_qoe_bitrate | 430.9 | 18.79 | True |
| dashjs_bola:vmaf_mean | 4.598 | 23.73 | True |
| robustmpc:yin_qoe_bitrate | 570.3 | 34.57 | True |
| robustmpc:rebuffer_ratio | 0.01753 | 20.53 | True |
| robustmpc:vmaf_mean | 1.989 | 19.90 | True |
| fugu:yin_qoe_bitrate | 573 | 4.29 | True |
| fugu:rebuffer_ratio | 0.03586 | 21.27 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001347 | 3.72 | - |
| (fugu:vmaf_mean, descriptive) | -0.03763 | -0.59 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -124.5, 95% CI [-147.4, -101.5]
- vmaf_p5 vs fugu: ML advantage -2.208, 95% CI [-2.577, -1.855]
- ssim_db_mean vs fugu: ML advantage -0.08227, 95% CI [-0.1049, -0.06009]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.58 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4040 | 3687 | 352.7 | [314.3, 392.4] | 20.05 | 17.59 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003514 | 0.006363 | 0.002849 | [0.002127, 0.003571] | 0.0003649 | 7.808 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.38 | 90.46 | 2.919 | [2.609, 3.238] | 0.1592 | 18.34 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4040 | 3609 | 430.9 | [386.4, 476.5] | 22.93 | 18.79 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.38 | 88.78 | 4.598 | [4.226, 4.984] | 0.1938 | 23.73 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4040 | 3469 | 570.3 | [537.6, 603] | 16.5 | 34.57 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003514 | 0.02104 | 0.01753 | [0.01586, 0.01925] | 0.0008538 | 20.53 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.38 | 91.39 | 1.989 | [1.793, 2.185] | 0.09995 | 19.9 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4040 | 3467 | 573 | [368.6, 877.6] | 133.5 | 4.292 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003514 | 0.03937 | 0.03586 | [0.03263, 0.03926] | 0.001686 | 21.27 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003514 | 0.004861 | 0.001347 | [0.0006233, 0.002041] | 0.0003618 | 3.722 | 0.00040 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.38 | 93.42 | -0.03763 | [-0.1702, 0.08026] | 0.06411 | -0.5869 | 0.71813 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 352.7 [314.3, 392.4] | 31.02 [-11.71, 80.37] | 674.4 [622.2, 727.7] | n/a | 9.566 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002849 [0.002127, 0.003571] | 0.0002306 [0.0001039, 0.0003794] | 0.005467 [0.004092, 0.006877] | n/a | 10.26 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.919 [2.609, 3.238] | 0.335 [0.05544, 0.6957] | 5.503 [5.045, 5.954] | n/a | 2.919 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 430.9 [386.4, 476.5] | 47.86 [2.043, 101.7] | 813.9 [753.5, 875.3] | n/a | 11.94 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.598 [4.226, 4.984] | 0.5699 [0.2664, 0.9491] | 8.626 [8.132, 9.122] | n/a | 4.598 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 570.3 [537.6, 603] | 230.4 [202.6, 260.2] | 910.1 [866.2, 954.2] | n/a | 16.44 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01753 [0.01586, 0.01925] | 0.001244 [0.0006599, 0.001943] | 0.03381 [0.03106, 0.03658] | n/a | 63.09 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.989 [1.793, 2.185] | 0.05419 [-0.001279, 0.1173] | 3.923 [3.603, 4.248] | n/a | 1.989 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 573 [368.6, 877.6] | 55.81 [34.8, 75.66] | 1090 [683.7, 1674] | n/a | 16.53 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03586 [0.03263, 0.03926] | 0.001147 [0.0006118, 0.001791] | 0.07056 [0.06563, 0.07595] | n/a | 129.1 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 31.02 [-11.71, 80.37] | 0.0002306 [0.0001039, 0.0003794] | 0.335 [0.05544, 0.6957] | 47.86 [2.043, 101.7] | 0.5699 [0.2664, 0.9491] | 230.4 [202.6, 260.2] | 0.001244 [0.0006599, 0.001943] | 0.05419 [-0.001279, 0.1173] | 55.81 [34.8, 75.66] | 0.001147 [0.0006118, 0.001791] |
| slow | 600 | 674.4 [622.2, 727.7] | 0.005467 [0.004092, 0.006877] | 5.503 [5.045, 5.954] | 813.9 [753.5, 875.3] | 8.626 [8.132, 9.122] | 910.1 [866.2, 954.2] | 0.03381 [0.03106, 0.03658] | 3.923 [3.603, 4.248] | 1090 [683.7, 1674] | 0.07056 [0.06563, 0.07595] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4040 [3934, 4147] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 352.7 [314.3, 392.4] | 430.9 [386.4, 476.5] | 570.3 [537.6, 603] | 573 [368.6, 877.6] |
| rebuffer_ratio (lower better) | 0.003514 [0.002266, 0.00498] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002849 [0.002127, 0.003571] | 0.001347 [0.0006233, 0.002041] | 0.01753 [0.01586, 0.01925] | 0.03586 [0.03263, 0.03926] |
| vmaf_mean | 93.38 [92.94, 93.8] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.919 [2.609, 3.238] | 4.598 [4.226, 4.984] | 1.989 [1.793, 2.185] | -0.03763 [-0.1702, 0.08026] |
| p1203_o46 | 4.106 [4.07, 4.141] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3485 [0.3202, 0.377] | 0.4248 [0.3908, 0.4599] | 0.4825 [0.4512, 0.5137] | 0.5585 [0.5196, 0.5973] |
| stall_count (lower better) | 0.3433 [0.225, 0.4884] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4933 [0.4242, 0.5633] | 0.32 [0.2608, 0.3775] | 1.324 [1.212, 1.438] | 3.362 [3.123, 3.598] |
| stall_duration_s (lower better) | 0.4328 [0.2611, 0.6408] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.3067 [0.2217, 0.3926] | 0.1374 [0.04749, 0.2239] | 1.913 [1.719, 2.114] | 7.325 [3.935, 12.43] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4212 [4112, 4312] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 262.9 [228.9, 298.9] | 327.5 [289.6, 366.7] | 235.8 [212.1, 259.5] | -124.5 [-147.4, -101.5] |
| switch_count (lower better) | 4.397 [4.183, 4.615] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.659 [1.39, 1.923] | 3.28 [2.908, 3.647] | 8.06 [7.716, 8.403] | 8.738 [8.332, 9.137] |
| switch_magnitude_rungs (lower better) | 6.99 [6.783, 7.202] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.668 [4.198, 5.143] | 8.441 [7.71, 9.173] | 10.28 [9.847, 10.71] | 11.16 [10.59, 11.73] |
| switch_magnitude_kbps (lower better) | 6482 [6302, 6664] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3795 [3382, 4211] | 5020 [4534, 5497] | 1.073e+04 [1.027e+04, 1.119e+04] | 1.279e+04 [1.215e+04, 1.344e+04] |
| yin_qoe_vmaf | 89.18 [88.23, 90.04] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.501 [4.074, 4.947] | 7.146 [6.585, 7.722] | 6.673 [6.148, 7.208] | 15.06 [8.316, 25.2] |
| worst_stall_s (lower better) | 0.1586 [0.1178, 0.2035] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.2237 [0.1718, 0.2781] | 0.1424 [0.09393, 0.1905] | 1.168 [1.038, 1.308] | 1.71 [1.402, 2.104] |
| worst_segment_vmaf | 63.84 [63.25, 64.39] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.285 [6.486, 8.084] | 19.71 [18.48, 20.95] | 5.808 [5.141, 6.479] | 0.5114 [0.2591, 0.7617] |
| vmaf_p5 | 84.51 [83.64, 85.36] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 5.764 [4.939, 6.6] | 15.77 [14.62, 16.89] | 4.24 [3.563, 4.932] | -2.208 [-2.577, -1.855] |
| worst_segment_bitrate_kbps | 559.4 [552.4, 566.1] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 92.73 [83.51, 102.2] | 198 [185.6, 210.6] | 90.65 [81.25, 99.97] | 9.605 [6.16, 13.17] |
| worst_switch_step_rungs (lower better) | 3.203 [3.126, 3.278] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.9308 [0.8642, 0.9967] | 1.459 [1.372, 1.547] | 0.64 [0.5783, 0.7025] | 0.8967 [0.8392, 0.9558] |
| redownload_bytes (lower better) | 3.528e+05 [3.341e+05, 3.717e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.896e+06 [2.65e+06, 3.14e+06] | 3.045e+06 [2.793e+06, 3.296e+06] | 4.069e+06 [3.808e+06, 4.33e+06] | 2.065e+06 [1.889e+06, 2.239e+06] |
| total_bytes (lower better) | 5.31e+07 [5.185e+07, 5.436e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 8.878e+05 [4.787e+05, 1.289e+06] | -8.057e+04 [-4.962e+05, 3.105e+05] | 2.377e+06 [2.03e+06, 2.725e+06] | 4.768e+06 [4.361e+06, 5.179e+06] |
| ssim_db_mean | 18.97 [18.87, 19.06] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.4052 [0.3609, 0.4513] | 0.5846 [0.5309, 0.6397] | 0.3187 [0.2903, 0.3462] | -0.08227 [-0.1049, -0.06009] |
| ssim_db_abs_change (lower better) | 0.6784 [0.6722, 0.6851] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1639 [0.1513, 0.1767] | 0.2707 [0.2512, 0.2901] | 0.03929 [0.02987, 0.04867] | -0.003194 [-0.01228, 0.006211] |
| puffer_objective | 18.13 [17.98, 18.27] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.6885 [0.6229, 0.7565] | 0.9048 [0.8238, 0.988] | 1.122 [1.027, 1.22] | 2.845 [1.493, 4.883] |
| ssim_db_switch_part (lower better) | 0.1581 [0.1542, 0.162] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1572 [0.1445, 0.1702] | 0.2838 [0.2623, 0.3056] | 0.1765 [0.1668, 0.1863] | 0.1709 [0.1592, 0.1831] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.04237 [0, 0.2193] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.431 (ub 1.599) | 0.9672 (ub 1.07) | 6.6 (ub 7.307) | 11.68 (ub 12.33) |
| stall_duration_s_p99 | 7.279 [4.382, 23.5] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 2.787 (ub 5.181) | -0.6971 (ub 1.435) | 11.01 (ub 15.43) | 27.51 (ub 41.93) |
| stall_duration_s_max | 59.4 [33.61, 59.4] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 17.28 (ub 17.28) | 15.05 (ub 15.05) | 26.04 (ub 26.04) | 2122 (ub 2138) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 352.7 [314.3, 392.4], p 0.0001 | 430.9 [386.4, 476.5], p 0.0001 | 570.3 [537.6, 603], p 0.0001 | 573 [368.6, 877.6], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 504.5 [456.1, 555.1], p 0.0001 | 631.7 [572.8, 691.2], p 0.0001 | 999.4 [953.8, 1045], p 0.0001 | 1085 [869.7, 1398], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 368.8 [329.4, 410.3], p 0.0001 | 436.8 [390.1, 484.2], p 0.0001 | 685.1 [644.5, 725.9], p 0.0001 | 1012 [605.1, 1624], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 289.4 [256.7, 324], p 0.0001 | 351.7 [313.6, 390.7], p 0.0001 | 468.3 [439.1, 497.4], p 0.0001 | 504.9 [300.8, 810.1], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
