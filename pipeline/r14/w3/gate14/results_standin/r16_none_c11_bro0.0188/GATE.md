# R16 SEL descriptive (r16_none_c11_bro0.0188): PASS

Candidate r16_none_c11_bro0.0188. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.31. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 355 | 17.39 | True |
| dashjs_throughput:rebuffer_ratio | 0.002911 | 7.79 | True |
| dashjs_throughput:vmaf_mean | 2.973 | 18.47 | True |
| dashjs_bola:yin_qoe_bitrate | 433.1 | 18.65 | True |
| dashjs_bola:vmaf_mean | 4.652 | 23.78 | True |
| robustmpc:yin_qoe_bitrate | 572.6 | 33.91 | True |
| robustmpc:rebuffer_ratio | 0.01759 | 20.29 | True |
| robustmpc:vmaf_mean | 2.043 | 19.98 | True |
| fugu:yin_qoe_bitrate | 575.3 | 4.31 | True |
| fugu:rebuffer_ratio | 0.03592 | 21.32 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001409 | 3.82 | - |
| (fugu:vmaf_mean, descriptive) | 0.01668 | 0.25 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -122.2, 95% CI [-145.8, -99.13]
- vmaf_p5 vs fugu: ML advantage -1.508, 95% CI [-1.846, -1.177]
- ssim_db_mean vs fugu: ML advantage -0.07607, 95% CI [-0.09905, -0.0537]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4042 | 3687 | 355 | [315.9, 395.3] | 20.41 | 17.39 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003452 | 0.006363 | 0.002911 | [0.00218, 0.00364] | 0.0003735 | 7.794 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.43 | 90.46 | 2.973 | [2.662, 3.297] | 0.161 | 18.47 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4042 | 3609 | 433.1 | [388.3, 479.2] | 23.23 | 18.65 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.43 | 88.78 | 4.652 | [4.277, 5.038] | 0.1956 | 23.78 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4042 | 3469 | 572.6 | [539.5, 606] | 16.88 | 33.91 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003452 | 0.02104 | 0.01759 | [0.01589, 0.01931] | 0.000867 | 20.29 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.43 | 91.39 | 2.043 | [1.844, 2.245] | 0.1022 | 19.98 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4042 | 3467 | 575.3 | [370.2, 880.4] | 133.6 | 4.307 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003452 | 0.03937 | 0.03592 | [0.03269, 0.03932] | 0.001685 | 21.32 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003452 | 0.004861 | 0.001409 | [0.0006629, 0.002113] | 0.000369 | 3.817 | 0.00030 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.43 | 93.42 | 0.01668 | [-0.1203, 0.1388] | 0.06576 | 0.2536 | 0.38796 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 355 [315.9, 395.3] | 26.04 [-16.46, 75.61] | 683.9 [630.5, 737.7] | n/a | 9.627 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002911 [0.00218, 0.00364] | 0.0002265 [0.0001152, 0.000361] | 0.005595 [0.004161, 0.007012] | n/a | 10.48 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.973 [2.662, 3.297] | 0.3211 [0.04251, 0.6813] | 5.625 [5.167, 6.083] | n/a | 2.973 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 433.1 [388.3, 479.2] | 42.88 [-3.791, 97.44] | 823.4 [762.4, 884.9] | n/a | 12 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.652 [4.277, 5.038] | 0.5561 [0.2531, 0.9359] | 8.748 [8.254, 9.246] | n/a | 4.652 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 572.6 [539.5, 606] | 225.5 [197.6, 255.4] | 919.6 [874.3, 964.9] | n/a | 16.5 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01759 [0.01589, 0.01931] | 0.00124 [0.000659, 0.001939] | 0.03393 [0.03116, 0.03677] | n/a | 63.31 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.043 [1.844, 2.245] | 0.04029 [-0.01579, 0.1042] | 4.046 [3.719, 4.376] | n/a | 2.043 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 575.3 [370.2, 880.4] | 50.83 [29.75, 70.45] | 1100 [693.1, 1683] | n/a | 16.59 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03592 [0.03269, 0.03932] | 0.001143 [0.0006067, 0.001785] | 0.07069 [0.06575, 0.07607] | n/a | 129.3 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 26.04 [-16.46, 75.61] | 0.0002265 [0.0001152, 0.000361] | 0.3211 [0.04251, 0.6813] | 42.88 [-3.791, 97.44] | 0.5561 [0.2531, 0.9359] | 225.5 [197.6, 255.4] | 0.00124 [0.000659, 0.001939] | 0.04029 [-0.01579, 0.1042] | 50.83 [29.75, 70.45] | 0.001143 [0.0006067, 0.001785] |
| slow | 600 | 683.9 [630.5, 737.7] | 0.005595 [0.004161, 0.007012] | 5.625 [5.167, 6.083] | 823.4 [762.4, 884.9] | 8.748 [8.254, 9.246] | 919.6 [874.3, 964.9] | 0.03393 [0.03116, 0.03677] | 4.046 [3.719, 4.376] | 1100 [693.1, 1683] | 0.07069 [0.06575, 0.07607] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4042 [3936, 4149] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 355 [315.9, 395.3] | 433.1 [388.3, 479.2] | 572.6 [539.5, 606] | 575.3 [370.2, 880.4] |
| rebuffer_ratio (lower better) | 0.003452 [0.002195, 0.004921] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002911 [0.00218, 0.00364] | 0.001409 [0.0006629, 0.002113] | 0.01759 [0.01589, 0.01931] | 0.03592 [0.03269, 0.03932] |
| vmaf_mean | 93.43 [93, 93.85] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.973 [2.662, 3.297] | 4.652 [4.277, 5.038] | 2.043 [1.844, 2.245] | 0.01668 [-0.1203, 0.1388] |
| p1203_o46 | 4.109 [4.074, 4.145] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3517 [0.3231, 0.3804] | 0.4281 [0.3935, 0.4634] | 0.4858 [0.454, 0.5174] | 0.5617 [0.5223, 0.6013] |
| stall_count (lower better) | 0.3525 [0.2325, 0.5] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4842 [0.4108, 0.5558] | 0.3108 [0.2475, 0.3717] | 1.315 [1.202, 1.429] | 3.353 [3.116, 3.589] |
| stall_duration_s (lower better) | 0.4283 [0.2556, 0.6375] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.3111 [0.2223, 0.3988] | 0.1419 [0.04638, 0.2302] | 1.918 [1.72, 2.121] | 7.329 [3.938, 12.44] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4214 [4115, 4314] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 265.2 [230.3, 301.7] | 329.7 [291.3, 369.2] | 238 [214, 262.3] | -122.2 [-145.8, -99.13] |
| switch_count (lower better) | 4.412 [4.195, 4.638] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.643 [1.377, 1.911] | 3.264 [2.893, 3.634] | 8.044 [7.697, 8.387] | 8.722 [8.317, 9.115] |
| switch_magnitude_rungs (lower better) | 6.996 [6.787, 7.212] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.662 [4.195, 5.135] | 8.435 [7.707, 9.175] | 10.27 [9.843, 10.7] | 11.15 [10.58, 11.72] |
| switch_magnitude_kbps (lower better) | 6490 [6305, 6680] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3787 [3370, 4214] | 5013 [4518, 5500] | 1.072e+04 [1.026e+04, 1.119e+04] | 1.279e+04 [1.214e+04, 1.343e+04] |
| yin_qoe_vmaf | 89.25 [88.3, 90.1] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.571 [4.138, 5.024] | 7.216 [6.653, 7.802] | 6.743 [6.209, 7.286] | 15.13 [8.38, 25.26] |
| worst_stall_s (lower better) | 0.1438 [0.106, 0.1855] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.2385 [0.1898, 0.2899] | 0.1572 [0.1122, 0.202] | 1.182 [1.049, 1.327] | 1.725 [1.414, 2.118] |
| worst_segment_vmaf | 63.93 [63.35, 64.48] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.374 [6.571, 8.185] | 19.8 [18.56, 21.03] | 5.896 [5.217, 6.574] | 0.6002 [0.3465, 0.8527] |
| vmaf_p5 | 85.21 [84.37, 86.04] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 6.463 [5.665, 7.29] | 16.47 [15.32, 17.6] | 4.94 [4.29, 5.603] | -1.508 [-1.846, -1.177] |
| worst_segment_bitrate_kbps | 561.3 [554.4, 568] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 94.71 [85.4, 104.2] | 199.9 [187.4, 212.5] | 92.62 [83.09, 102] | 11.58 [8.061, 15.2] |
| worst_switch_step_rungs (lower better) | 3.19 [3.114, 3.264] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.9442 [0.8817, 1.008] | 1.472 [1.387, 1.558] | 0.6533 [0.5933, 0.715] | 0.91 [0.8558, 0.965] |
| redownload_bytes (lower better) | 3.493e+05 [3.293e+05, 3.691e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.899e+06 [2.651e+06, 3.146e+06] | 3.049e+06 [2.792e+06, 3.3e+06] | 4.073e+06 [3.809e+06, 4.337e+06] | 2.068e+06 [1.892e+06, 2.244e+06] |
| total_bytes (lower better) | 5.307e+07 [5.182e+07, 5.433e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 9.223e+05 [5.106e+05, 1.323e+06] | -4.613e+04 [-4.601e+05, 3.445e+05] | 2.411e+06 [2.063e+06, 2.761e+06] | 4.803e+06 [4.391e+06, 5.215e+06] |
| ssim_db_mean | 18.97 [18.88, 19.07] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.4114 [0.3674, 0.4576] | 0.5908 [0.5365, 0.6461] | 0.3249 [0.2964, 0.3534] | -0.07607 [-0.09905, -0.0537] |
| ssim_db_abs_change (lower better) | 0.6792 [0.6732, 0.6857] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1631 [0.1504, 0.1757] | 0.2699 [0.2505, 0.2892] | 0.03851 [0.02905, 0.0481] | -0.003979 [-0.01305, 0.005488] |
| puffer_objective | 18.14 [17.99, 18.28] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.6957 [0.6285, 0.7649] | 0.9121 [0.8299, 0.9957] | 1.13 [1.034, 1.229] | 2.852 [1.499, 4.889] |
| ssim_db_switch_part (lower better) | 0.1598 [0.1561, 0.1637] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1555 [0.1428, 0.1683] | 0.2821 [0.2607, 0.3036] | 0.1748 [0.1652, 0.1844] | 0.1692 [0.1575, 0.1813] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.007574 [0, 0.228] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.465 (ub 1.607) | 1.002 (ub 1.074) | 6.635 (ub 7.308) | 11.72 (ub 12.31) |
| stall_duration_s_p99 | 7.97 [4.522, 27.42] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 2.096 (ub 5.351) | -1.388 (ub 1.553) | 10.32 (ub 16.12) | 26.82 (ub 41.11) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 355 [315.9, 395.3], p 0.0001 | 433.1 [388.3, 479.2], p 0.0001 | 572.6 [539.5, 606], p 0.0001 | 575.3 [370.2, 880.4], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 506.4 [457, 557.4], p 0.0001 | 633.7 [573.1, 693.5], p 0.0001 | 1001 [955.4, 1048], p 0.0001 | 1087 [870.5, 1402], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 371.3 [330.6, 413.6], p 0.0001 | 439.3 [392.3, 487.9], p 0.0001 | 687.6 [646.6, 729.3], p 0.0001 | 1015 [608.1, 1627], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 291.2 [257.7, 326.2], p 0.0001 | 353.6 [315.2, 393.2], p 0.0001 | 470.1 [440.5, 499.7], p 0.0001 | 506.7 [302.2, 812.7], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
