# R15 CONF single look (600 windows): PASS  [title corrected; content unchanged]

Candidate R15_CONF. 600 windows, 600 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git 6f48192f (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 7.93. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 305.6 | 12.19 | True |
| dashjs_throughput:rebuffer_ratio | 0.003529 | 7.93 | True |
| dashjs_throughput:vmaf_mean | 2.491 | 14.02 | True |
| dashjs_bola:yin_qoe_bitrate | 375.3 | 12.80 | True |
| dashjs_bola:vmaf_mean | 3.932 | 16.83 | True |
| robustmpc:yin_qoe_bitrate | 554.4 | 22.79 | True |
| robustmpc:rebuffer_ratio | 0.01843 | 14.24 | True |
| robustmpc:vmaf_mean | 1.889 | 14.26 | True |
| fugu:yin_qoe_bitrate | 329.9 | 12.47 | True |
| fugu:rebuffer_ratio | 0.0331 | 16.04 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.002243 | 5.74 | - |
| (fugu:vmaf_mean, descriptive) | 0.0003304 | 0.00 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -154.9, 95% CI [-197.8, -114.7]
- vmaf_p5 vs fugu: ML advantage -1.54, 95% CI [-2.129, -1.027]
- ssim_db_mean vs fugu: ML advantage -0.09697, 95% CI [-0.138, -0.05949]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 3.32 | 0.02 | 0.02 | 0.04 | 0.25 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

600 windows, 600 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4125 | 3819 | 305.6 | [256.4, 355.2] | 25.07 | 12.19 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.001967 | 0.005496 | 0.003529 | [0.002677, 0.004435] | 0.0004452 | 7.927 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 94.06 | 91.57 | 2.491 | [2.153, 2.842] | 0.1776 | 14.02 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4125 | 3749 | 375.3 | [317.9, 433.6] | 29.31 | 12.8 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 94.06 | 90.13 | 3.932 | [3.485, 4.39] | 0.2336 | 16.83 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4125 | 3570 | 554.4 | [508, 602] | 24.33 | 22.79 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.001967 | 0.0204 | 0.01843 | [0.01598, 0.02104] | 0.001294 | 14.24 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 94.06 | 92.17 | 1.889 | [1.636, 2.158] | 0.1325 | 14.26 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4125 | 3795 | 329.9 | [278.9, 383] | 26.47 | 12.47 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.001967 | 0.03507 | 0.0331 | [0.02923, 0.03727] | 0.002063 | 16.04 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.001967 | 0.00421 | 0.002243 | [0.001512, 0.003043] | 0.0003909 | 5.739 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 94.06 | 94.06 | 0.0003304 | [-0.1837, 0.1649] | 0.08812 | 0.003749 | 0.48125 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 305.6 [256.4, 355.2] | -34.31 [-68.78, 10.82] | 645.6 [574.3, 717.5] | n/a | 8.003 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.003529 [0.002677, 0.004435] | 0.000234 [2.132e-05, 0.0005941] | 0.006824 [0.005262, 0.008492] | n/a | 12.7 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.491 [2.153, 2.842] | -0.01197 [-0.1525, 0.172] | 4.994 [4.461, 5.535] | n/a | 2.491 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 375.3 [317.9, 433.6] | -9.942 [-53.78, 43.39] | 760.6 [677.6, 844.1] | n/a | 10.01 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.932 [3.485, 4.39] | 0.1961 [0.01932, 0.4067] | 7.668 [7.04, 8.319] | n/a | 3.932 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 554.4 [508, 602] | 168.7 [140.7, 199] | 940.2 [874.2, 1006] | n/a | 15.53 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01843 [0.01598, 0.02104] | 0.0005538 [9.057e-05, 0.001184] | 0.03631 [0.03228, 0.04047] | n/a | 66.36 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.889 [1.636, 2.158] | 0.02034 [-0.06126, 0.1214] | 3.759 [3.368, 4.186] | n/a | 1.889 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 329.9 [278.9, 383] | 54.83 [32.59, 75.08] | 605 [511.9, 692.9] | n/a | 8.694 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.0331 [0.02923, 0.03727] | 0.0004737 [0.0001259, 0.0009328] | 0.06573 [0.05998, 0.0718] | n/a | 119.2 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 300 | -34.31 [-68.78, 10.82] | 0.000234 [2.132e-05, 0.0005941] | -0.01197 [-0.1525, 0.172] | -9.942 [-53.78, 43.39] | 0.1961 [0.01932, 0.4067] | 168.7 [140.7, 199] | 0.0005538 [9.057e-05, 0.001184] | 0.02034 [-0.06126, 0.1214] | 54.83 [32.59, 75.08] | 0.0004737 [0.0001259, 0.0009328] |
| slow | 300 | 645.6 [574.3, 717.5] | 0.006824 [0.005262, 0.008492] | 4.994 [4.461, 5.535] | 760.6 [677.6, 844.1] | 7.668 [7.04, 8.319] | 940.2 [874.2, 1006] | 0.03631 [0.03228, 0.04047] | 3.759 [3.368, 4.186] | 605 [511.9, 692.9] | 0.06573 [0.05998, 0.0718] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4125 [3980, 4266] | 3819 [3648, 3989] | 3749 [3574, 3922] | 3570 [3398, 3741] | 3795 [3616, 3965] | 305.6 [256.4, 355.2] | 375.3 [317.9, 433.6] | 554.4 [508, 602] | 329.9 [278.9, 383] |
| rebuffer_ratio (lower better) | 0.001967 [0.0008884, 0.003546] | 0.005496 [0.004064, 0.007285] | 0.00421 [0.002887, 0.005914] | 0.0204 [0.01764, 0.02341] | 0.03507 [0.03078, 0.03972] | 0.003529 [0.002677, 0.004435] | 0.002243 [0.001512, 0.003043] | 0.01843 [0.01598, 0.02104] | 0.0331 [0.02923, 0.03727] |
| vmaf_mean | 94.06 [93.6, 94.49] | 91.57 [90.83, 92.26] | 90.13 [89.32, 90.9] | 92.17 [91.5, 92.79] | 94.06 [93.56, 94.53] | 2.491 [2.153, 2.842] | 3.932 [3.485, 4.39] | 1.889 [1.636, 2.158] | 0.0003304 [-0.1837, 0.1649] |
| p1203_o46 | 4.162 [4.118, 4.203] | 3.814 [3.746, 3.88] | 3.762 [3.691, 3.832] | 3.665 [3.591, 3.736] | 3.586 [3.502, 3.668] | 0.3484 [0.3086, 0.3882] | 0.4 [0.3548, 0.4448] | 0.4975 [0.4519, 0.5444] | 0.5757 [0.5187, 0.6339] |
| stall_count (lower better) | 0.1367 [0.07167, 0.2367] | 0.7083 [0.5867, 0.8467] | 0.5017 [0.4083, 0.62] | 1.548 [1.375, 1.728] | 3.443 [3.1, 3.793] | 0.5717 [0.4783, 0.6683] | 0.365 [0.3, 0.43] | 1.412 [1.253, 1.575] | 3.307 [2.978, 3.638] |
| stall_duration_s (lower better) | 0.2444 [0.09206, 0.4901] | 0.6107 [0.4229, 0.8726] | 0.4763 [0.2992, 0.733] | 2.246 [1.907, 2.627] | 4.103 [3.47, 4.838] | 0.3663 [0.2756, 0.4623] | 0.2319 [0.1541, 0.3175] | 2.001 [1.72, 2.307] | 3.859 [3.306, 4.501] |
| startup_time_s (lower better) | 0.5877 [0.4934, 0.6939] | 0.5778 [0.4846, 0.6892] | 0.5778 [0.4846, 0.6892] | 0.5877 [0.4934, 0.6939] | 0.5877 [0.4934, 0.6939] | -0.009888 [-0.04937, 0.0335] | -0.009888 [-0.04937, 0.0335] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4289 [4151, 4422] | 4074 [3915, 4231] | 4016 [3853, 4177] | 4074 [3922, 4223] | 4444 [4302, 4580] | 214.8 [171.1, 259.6] | 272.6 [224.5, 322.1] | 215.4 [182.1, 249] | -154.9 [-197.8, -114.7] |
| switch_count (lower better) | 4.332 [4.04, 4.635] | 5.947 [5.502, 6.383] | 7.428 [6.832, 8.03] | 12.45 [11.84, 13.07] | 12.72 [12.01, 13.45] | 1.615 [1.275, 1.945] | 3.097 [2.622, 3.56] | 8.118 [7.632, 8.615] | 8.39 [7.837, 8.938] |
| switch_magnitude_rungs (lower better) | 6.932 [6.658, 7.222] | 11.54 [10.84, 12.24] | 14.61 [13.61, 15.62] | 17.29 [16.58, 18] | 17.63 [16.8, 18.47] | 4.612 [4.008, 5.207] | 7.68 [6.773, 8.572] | 10.36 [9.742, 10.97] | 10.7 [9.968, 11.42] |
| switch_magnitude_kbps (lower better) | 6651 [6383, 6929] | 1.023e+04 [9606, 1.083e+04] | 1.129e+04 [1.056e+04, 1.202e+04] | 1.733e+04 [1.663e+04, 1.805e+04] | 1.914e+04 [1.821e+04, 2.009e+04] | 3580 [3037, 4113] | 4639 [4003, 5269] | 1.068e+04 [1.003e+04, 1.133e+04] | 1.249e+04 [1.162e+04, 1.337e+04] |
| yin_qoe_vmaf | 90.36 [89.33, 91.22] | 86.1 [84.85, 87.29] | 83.91 [82.56, 85.2] | 83.57 [82.04, 84.99] | 82.26 [80.24, 84.07] | 4.253 [3.718, 4.802] | 6.446 [5.733, 7.153] | 6.785 [5.986, 7.621] | 8.095 [6.99, 9.343] |
| worst_stall_s (lower better) | 0.1195 [0.07044, 0.1752] | 0.3558 [0.2812, 0.437] | 0.3243 [0.243, 0.413] | 1.376 [1.171, 1.601] | 1.53 [1.316, 1.766] | 0.2362 [0.1771, 0.2978] | 0.2047 [0.1373, 0.2816] | 1.256 [1.059, 1.473] | 1.41 [1.216, 1.629] |
| worst_segment_vmaf | 64.29 [63.53, 64.98] | 56.77 [55.29, 58.19] | 45.69 [43.85, 47.51] | 58.43 [57.18, 59.61] | 63.65 [62.79, 64.46] | 7.516 [6.353, 8.751] | 18.6 [16.88, 20.31] | 5.863 [4.962, 6.841] | 0.6395 [0.1104, 1.152] |
| vmaf_p5 | 86.04 [84.91, 87.12] | 79.85 [78.04, 81.61] | 71.01 [68.8, 73.23] | 81.09 [79.48, 82.64] | 87.58 [86.44, 88.67] | 6.197 [5.132, 7.34] | 15.03 [13.47, 16.59] | 4.951 [4.052, 5.874] | -1.54 [-2.129, -1.027] |
| worst_segment_bitrate_kbps | 563.5 [554.2, 572.2] | 472.1 [455.9, 488] | 374.6 [355.3, 393.7] | 473.4 [456.6, 489.6] | 553.8 [543.1, 563.7] | 91.4 [78.5, 104.5] | 189 [171.2, 206.6] | 90.15 [76.73, 103.9] | 9.734 [3.618, 15.67] |
| worst_switch_step_rungs (lower better) | 3.167 [3.062, 3.272] | 4.235 [4.133, 4.335] | 4.667 [4.57, 4.762] | 3.895 [3.78, 4.01] | 4.082 [3.985, 4.178] | 1.068 [0.9783, 1.158] | 1.5 [1.383, 1.618] | 0.7283 [0.6367, 0.8183] | 0.915 [0.8383, 0.9917] |
| redownload_bytes (lower better) | 3.574e+05 [3.293e+05, 3.862e+05] | 3.47e+06 [3.132e+06, 3.81e+06] | 3.525e+06 [3.183e+06, 3.865e+06] | 4.477e+06 [4.109e+06, 4.836e+06] | 2.443e+06 [2.206e+06, 2.682e+06] | 3.113e+06 [2.761e+06, 3.466e+06] | 3.168e+06 [2.814e+06, 3.516e+06] | 4.119e+06 [3.741e+06, 4.487e+06] | 2.086e+06 [1.832e+06, 2.339e+06] |
| total_bytes (lower better) | 5.401e+07 [5.228e+07, 5.569e+07] | 5.58e+07 [5.401e+07, 5.75e+07] | 5.474e+07 [5.291e+07, 5.651e+07] | 5.68e+07 [5.509e+07, 5.843e+07] | 5.924e+07 [5.767e+07, 6.074e+07] | 1.793e+06 [1.309e+06, 2.271e+06] | 7.306e+05 [2.263e+05, 1.22e+06] | 2.795e+06 [2.313e+06, 3.294e+06] | 5.229e+06 [4.586e+06, 5.897e+06] |
| ssim_db_mean | 19.08 [18.96, 19.19] | 18.73 [18.58, 18.89] | 18.58 [18.41, 18.74] | 18.78 [18.63, 18.92] | 19.17 [19.05, 19.3] | 0.3435 [0.2924, 0.3958] | 0.4989 [0.4337, 0.5645] | 0.2992 [0.2611, 0.339] | -0.09697 [-0.138, -0.05949] |
| ssim_db_abs_change (lower better) | 0.6712 [0.6639, 0.6786] | 0.8292 [0.814, 0.8448] | 0.9122 [0.8907, 0.9342] | 0.7099 [0.6976, 0.7225] | 0.663 [0.654, 0.6724] | 0.1581 [0.1409, 0.1753] | 0.241 [0.2162, 0.2656] | 0.03877 [0.02486, 0.0526] | -0.008218 [-0.01913, 0.002958] |
| puffer_objective | 18.32 [18.15, 18.47] | 17.68 [17.46, 17.88] | 17.49 [17.27, 17.71] | 17.18 [16.91, 17.44] | 16.88 [16.51, 17.22] | 0.6449 [0.5601, 0.7303] | 0.8279 [0.7274, 0.9295] | 1.138 [0.9961, 1.287] | 1.439 [1.221, 1.688] |
| ssim_db_switch_part (lower better) | 0.158 [0.1538, 0.1624] | 0.3125 [0.296, 0.329] | 0.4163 [0.3896, 0.4435] | 0.3356 [0.3221, 0.349] | 0.3153 [0.3018, 0.3294] | 0.1545 [0.1382, 0.1708] | 0.2583 [0.2318, 0.2851] | 0.1777 [0.1641, 0.191] | 0.1573 [0.1436, 0.1713] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0 [0, 0] | 1.678 [1.083, 1.964] | 0.8351 [0.6488, 1.273] | 6.818 [5.943, 7.426] | 10.88 [9.794, 11.75] | 1.678 (ub 1.935) | 0.8351 (ub 1.272) | 6.818 (ub 7.417) | 10.88 (ub 11.54) |
| stall_duration_s_p99 | 4.517 [2.226, 7.724] | 6.955 [6.182, 8.456] | 6.955 [4.695, 9.284] | 17.13 [14.64, 19.45] | 24.39 [18.71, 66.79] | 2.437 (ub 4.443) | 2.437 (ub 5.005) | 12.61 (ub 15.09) | 19.87 (ub 42.35) |
| stall_duration_s_max | 64.44 [6.599, 64.44] | 63.45 [8.347, 63.45] | 63.45 [8.883, 63.45] | 64.44 [19.11, 64.44] | 120.4 [47.81, 120.4] | -0.9926 (ub 3.631) | -0.9926 (ub 2.338) | 0 (ub 31.25) | 56 (ub 112.7) |
| startup_time_s_p90 | 1.054 [0.9446, 1.348] | 1.054 [0.9446, 1.348] | 1.054 [0.9446, 1.348] | 1.054 [0.9446, 1.348] | 1.054 [0.9446, 1.348] | 0 (ub 0.008582) | 0 (ub 0.008582) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 7.504 [3.835, 10.06] | 5.302 [4.143, 7.951] | 5.302 [4.143, 7.951] | 7.504 [3.835, 10.06] | 7.504 [3.835, 10.06] | -2.203 (ub 0.5202) | -2.203 (ub 0.5202) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 12.52 [9.112, 12.52] | 18.79 [7.086, 18.79] | 18.79 [7.086, 18.79] | 12.52 [9.112, 12.52] | 12.52 [9.112, 12.52] | 6.278 (ub 8.731) | 6.278 (ub 8.731) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 305.6 [256.4, 355.2], p 0.0001 | 375.3 [317.9, 433.6], p 0.0001 | 554.4 [508, 602], p 0.0001 | 329.9 [278.9, 383], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 448.8 [386.6, 511.4], p 0.0001 | 560.9 [483.1, 638.1], p 0.0001 | 981.8 [917, 1047], p 0.0001 | 829.6 [754.6, 907.6], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 327 [276, 378.7], p 0.0001 | 388.6 [330.2, 448.5], p 0.0001 | 674.5 [615.5, 734.8], p 0.0001 | 561.5 [487, 642.2], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 250.5 [208.2, 293.6], p 0.0001 | 304.5 [255.9, 354.4], p 0.0001 | 455.5 [414.6, 497.1], p 0.0001 | 263.9 [217.9, 312.2], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
