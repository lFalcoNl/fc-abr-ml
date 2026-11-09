# R19 simulator CONF (r15, none_j0, 6000 windows): FAIL

Candidate R19_CONF_none_r15. 6000 windows, 5139 recordings, B=10000, seed 19050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 11.00. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 273.4 | 32.17 | True |
| dashjs_throughput:rebuffer_ratio | 0.002114 | 11.00 | True |
| dashjs_throughput:vmaf_mean | 2.633 | 37.63 | True |
| dashjs_bola:yin_qoe_bitrate | 341.3 | 35.44 | True |
| dashjs_bola:vmaf_mean | 3.986 | 47.73 | True |
| robustmpc:yin_qoe_bitrate | 540.8 | 64.58 | True |
| robustmpc:rebuffer_ratio | 0.01805 | 36.05 | True |
| robustmpc:vmaf_mean | 2.129 | 40.00 | True |
| fugu:yin_qoe_bitrate | 493.5 | 14.01 | True |
| fugu:rebuffer_ratio | 0.03404 | 42.07 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0008363 | 4.63 | - |
| (fugu:vmaf_mean, descriptive) | 0.2957 | 9.54 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -84.14, 95% CI [-95.35, -72.9]
- vmaf_p5 vs fugu: ML advantage -0.6157, 95% CI [-0.7777, -0.4487]
- ssim_db_mean vs fugu: ML advantage -0.02853, 95% CI [-0.0392, -0.01785]
- ssim_db_abs_change vs fugu: ML advantage -0.01566, 95% CI [-0.01984, -0.01145]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.00 | 0.01 | 0.01 | 0.01 | 0.16 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

6000 windows, 5139 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 19050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4068 | 3794 | 273.4 | [256.9, 290.1] | 8.499 | 32.17 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003328 | 0.005443 | 0.002114 | [0.001737, 0.002488] | 0.0001923 | 11 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.13 | 90.5 | 2.633 | [2.495, 2.771] | 0.06999 | 37.63 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4068 | 3726 | 341.3 | [322.5, 360.1] | 9.63 | 35.44 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.13 | 89.14 | 3.986 | [3.822, 4.149] | 0.0835 | 47.73 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4068 | 3527 | 540.8 | [524.5, 557.4] | 8.375 | 64.58 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003328 | 0.02138 | 0.01805 | [0.01706, 0.01903] | 0.0005008 | 36.05 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.13 | 91 | 2.129 | [2.027, 2.235] | 0.05322 | 40 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4068 | 3574 | 493.5 | [430.4, 568.1] | 35.22 | 14.01 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003328 | 0.03737 | 0.03404 | [0.03249, 0.03566] | 0.0008092 | 42.07 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003328 | 0.004165 | 0.0008363 | [0.0004753, 0.001185] | 0.0001806 | 4.63 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.13 | 92.83 | 0.2957 | [0.235, 0.3558] | 0.03099 | 9.543 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 273.4 [256.9, 290.1] | -15.4 [-27.74, -2.077] | 562.2 [537.9, 587.2] | n/a | 7.206 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002114 [0.001737, 0.002488] | 0.000141 [9.31e-05, 0.0001974] | 0.004088 [0.003335, 0.004836] | n/a | 7.612 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.633 [2.495, 2.771] | 0.03863 [-0.01607, 0.1008] | 5.228 [5.015, 5.451] | n/a | 2.633 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 341.3 [322.5, 360.1] | 3.574 [-11.16, 19.45] | 679 [651.6, 707] | n/a | 9.159 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.986 [3.822, 4.149] | 0.2212 [0.1501, 0.2977] | 7.75 [7.523, 7.983] | n/a | 3.986 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 540.8 [524.5, 557.4] | 197.4 [187.2, 208.5] | 884.3 [862, 907.4] | n/a | 15.34 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01805 [0.01706, 0.01903] | 0.0005214 [0.000364, 0.0007017] | 0.03558 [0.03401, 0.03719] | n/a | 64.99 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.129 [2.027, 2.235] | 0.04672 [0.01854, 0.07887] | 4.211 [4.045, 4.382] | n/a | 2.129 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 493.5 [430.4, 568.1] | 89.55 [82.77, 96.08] | 897.4 [772.8, 1044] | n/a | 13.81 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03404 [0.03249, 0.03566] | 0.0006118 [0.0004371, 0.0008116] | 0.06748 [0.06508, 0.06994] | n/a | 122.6 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 3000 | -15.4 [-27.74, -2.077] | 0.000141 [9.31e-05, 0.0001974] | 0.03863 [-0.01607, 0.1008] | 3.574 [-11.16, 19.45] | 0.2212 [0.1501, 0.2977] | 197.4 [187.2, 208.5] | 0.0005214 [0.000364, 0.0007017] | 0.04672 [0.01854, 0.07887] | 89.55 [82.77, 96.08] | 0.0006118 [0.0004371, 0.0008116] |
| slow | 3000 | 562.2 [537.9, 587.2] | 0.004088 [0.003335, 0.004836] | 5.228 [5.015, 5.451] | 679 [651.6, 707] | 7.75 [7.523, 7.983] | 884.3 [862, 907.4] | 0.03558 [0.03401, 0.03719] | 4.211 [4.045, 4.382] | 897.4 [772.8, 1044] | 0.06748 [0.06508, 0.06994] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4068 [4008, 4126] | 3794 [3726, 3862] | 3726 [3657, 3795] | 3527 [3457, 3595] | 3574 [3466, 3673] | 273.4 [256.9, 290.1] | 341.3 [322.5, 360.1] | 540.8 [524.5, 557.4] | 493.5 [430.4, 568.1] |
| rebuffer_ratio (lower better) | 0.003328 [0.002756, 0.003956] | 0.005443 [0.004869, 0.006068] | 0.004165 [0.003653, 0.004733] | 0.02138 [0.02028, 0.02251] | 0.03737 [0.03556, 0.03931] | 0.002114 [0.001737, 0.002488] | 0.0008363 [0.0004753, 0.001185] | 0.01805 [0.01706, 0.01903] | 0.03404 [0.03249, 0.03566] |
| vmaf_mean | 93.13 [92.89, 93.35] | 90.5 [90.15, 90.83] | 89.14 [88.79, 89.49] | 91 [90.68, 91.3] | 92.83 [92.57, 93.09] | 2.633 [2.495, 2.771] | 3.986 [3.822, 4.149] | 2.129 [2.027, 2.235] | 0.2957 [0.235, 0.3558] |
| p1203_o46 | 4.076 [4.055, 4.096] | 3.793 [3.767, 3.819] | 3.736 [3.71, 3.764] | 3.634 [3.604, 3.663] | 3.571 [3.538, 3.604] | 0.2833 [0.2707, 0.2962] | 0.3397 [0.3246, 0.3547] | 0.4423 [0.4262, 0.4589] | 0.5052 [0.4852, 0.5255] |
| stall_count (lower better) | 0.3743 [0.312, 0.4416] | 0.709 [0.6524, 0.7713] | 0.5412 [0.4903, 0.5975] | 1.616 [1.537, 1.701] | 3.397 [3.262, 3.535] | 0.3347 [0.2858, 0.3822] | 0.1668 [0.1219, 0.2096] | 1.242 [1.174, 1.31] | 3.023 [2.905, 3.141] |
| stall_duration_s (lower better) | 0.4231 [0.3317, 0.5269] | 0.632 [0.5447, 0.7305] | 0.4909 [0.409, 0.5849] | 2.396 [2.254, 2.545] | 6.144 [5.051, 7.439] | 0.2089 [0.1593, 0.256] | 0.06776 [0.01594, 0.1132] | 1.973 [1.853, 2.093] | 5.72 [4.693, 6.937] |
| startup_time_s (lower better) | 0.6096 [0.5762, 0.6452] | 0.5832 [0.5532, 0.6146] | 0.5832 [0.5532, 0.6146] | 0.6096 [0.5762, 0.6452] | 0.6096 [0.5762, 0.6452] | -0.0264 [-0.03671, -0.01662] | -0.0264 [-0.03671, -0.01662] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4236 [4178, 4292] | 4029 [3964, 4093] | 3971 [3906, 4036] | 4012 [3949, 4073] | 4320 [4261, 4378] | 207.1 [192.7, 221.8] | 264.4 [248.7, 280.2] | 224.2 [213.1, 235.6] | -84.14 [-95.35, -72.9] |
| switch_count (lower better) | 4.195 [4.081, 4.307] | 5.477 [5.314, 5.637] | 6.758 [6.546, 6.967] | 11.97 [11.75, 12.19] | 12.6 [12.34, 12.87] | 1.282 [1.152, 1.415] | 2.562 [2.385, 2.743] | 7.771 [7.593, 7.955] | 8.409 [8.203, 8.618] |
| switch_magnitude_rungs (lower better) | 6.854 [6.742, 6.965] | 10.41 [10.18, 10.65] | 13.36 [13, 13.7] | 16.5 [16.26, 16.75] | 17.43 [17.11, 17.74] | 3.56 [3.351, 3.773] | 6.502 [6.177, 6.83] | 9.649 [9.434, 9.873] | 10.57 [10.3, 10.86] |
| switch_magnitude_kbps (lower better) | 6261 [6164, 6358] | 9114 [8902, 9327] | 1.009e+04 [9845, 1.034e+04] | 1.59e+04 [1.567e+04, 1.615e+04] | 1.78e+04 [1.747e+04, 1.814e+04] | 2853 [2675, 3032] | 3829 [3616, 4045] | 9642 [9423, 9869] | 1.154e+04 [1.123e+04, 1.186e+04] |
| yin_qoe_vmaf | 88.87 [88.41, 89.3] | 84.99 [84.46, 85.5] | 82.9 [82.36, 83.43] | 81.88 [81.21, 82.52] | 76.54 [73.82, 78.89] | 3.872 [3.676, 4.072] | 5.962 [5.705, 6.215] | 6.986 [6.664, 7.308] | 12.33 [10.26, 14.76] |
| worst_stall_s (lower better) | 0.1852 [0.1531, 0.2244] | 0.3277 [0.301, 0.3568] | 0.2761 [0.2518, 0.3012] | 1.338 [1.261, 1.416] | 1.838 [1.686, 2.003] | 0.1425 [0.1062, 0.1756] | 0.09085 [0.05292, 0.1237] | 1.153 [1.076, 1.23] | 1.652 [1.512, 1.808] |
| worst_segment_vmaf | 63.39 [63.09, 63.67] | 56.95 [56.42, 57.46] | 45.77 [45.09, 46.44] | 57.82 [57.36, 58.29] | 62.35 [61.97, 62.72] | 6.439 [6.083, 6.807] | 17.61 [16.99, 18.24] | 5.563 [5.25, 5.884] | 1.037 [0.8811, 1.194] |
| vmaf_p5 | 85.14 [84.68, 85.58] | 79.4 [78.73, 80.06] | 70.26 [69.45, 71.1] | 79.91 [79.3, 80.51] | 85.76 [85.24, 86.25] | 5.738 [5.392, 6.092] | 14.88 [14.31, 15.43] | 5.227 [4.924, 5.535] | -0.6157 [-0.7777, -0.4487] |
| worst_segment_bitrate_kbps | 552.2 [548.4, 555.9] | 473.8 [468, 479.6] | 379.2 [372.3, 386.1] | 468.8 [462.8, 474.8] | 536.1 [531.6, 540.7] | 78.39 [74.38, 82.46] | 173 [166.8, 179.4] | 83.41 [79.14, 87.7] | 16.11 [14.34, 17.92] |
| worst_switch_step_rungs (lower better) | 3.298 [3.256, 3.339] | 4.082 [4.04, 4.124] | 4.524 [4.483, 4.563] | 3.863 [3.82, 3.906] | 4.051 [4.011, 4.089] | 0.7847 [0.7575, 0.8123] | 1.226 [1.187, 1.266] | 0.5657 [0.538, 0.5945] | 0.7532 [0.7295, 0.7771] |
| redownload_bytes (lower better) | 3.497e+05 [3.403e+05, 3.594e+05] | 2.747e+06 [2.637e+06, 2.856e+06] | 2.918e+06 [2.802e+06, 3.033e+06] | 3.809e+06 [3.686e+06, 3.93e+06] | 2.083e+06 [2e+06, 2.167e+06] | 2.397e+06 [2.284e+06, 2.51e+06] | 2.569e+06 [2.45e+06, 2.687e+06] | 3.459e+06 [3.333e+06, 3.583e+06] | 1.733e+06 [1.646e+06, 1.822e+06] |
| total_bytes (lower better) | 5.334e+07 [5.262e+07, 5.405e+07] | 5.426e+07 [5.35e+07, 5.5e+07] | 5.342e+07 [5.266e+07, 5.417e+07] | 5.514e+07 [5.443e+07, 5.584e+07] | 5.716e+07 [5.649e+07, 5.782e+07] | 9.135e+05 [7.543e+05, 1.069e+06] | 8.046e+04 [-7.477e+04, 2.344e+05] | 1.794e+06 [1.633e+06, 1.95e+06] | 3.814e+06 [3.618e+06, 4.009e+06] |
| ssim_db_mean | 18.96 [18.9, 19.01] | 18.61 [18.54, 18.68] | 18.46 [18.39, 18.53] | 18.63 [18.57, 18.69] | 18.99 [18.93, 19.04] | 0.3468 [0.3282, 0.3657] | 0.4931 [0.4706, 0.5155] | 0.3232 [0.3098, 0.3372] | -0.02853 [-0.0392, -0.01785] |
| ssim_db_abs_change (lower better) | 0.691 [0.6879, 0.6941] | 0.8244 [0.8192, 0.8297] | 0.9037 [0.8964, 0.911] | 0.7097 [0.7049, 0.7144] | 0.6753 [0.6709, 0.6798] | 0.1335 [0.1279, 0.1391] | 0.2128 [0.2044, 0.2211] | 0.01871 [0.01417, 0.02326] | -0.01566 [-0.01984, -0.01145] |
| puffer_objective | 18.11 [18.03, 18.18] | 17.55 [17.46, 17.63] | 17.38 [17.29, 17.47] | 16.98 [16.87, 17.09] | 15.87 [15.34, 16.32] | 0.5612 [0.5302, 0.5927] | 0.7287 [0.6926, 0.7652] | 1.131 [1.074, 1.187] | 2.244 [1.833, 2.73] |
| ssim_db_switch_part (lower better) | 0.162 [0.1601, 0.164] | 0.2857 [0.28, 0.2914] | 0.3842 [0.3749, 0.3936] | 0.3226 [0.3179, 0.3274] | 0.3204 [0.3146, 0.3262] | 0.1236 [0.1179, 0.1294] | 0.2222 [0.2126, 0.2318] | 0.1606 [0.1558, 0.1655] | 0.1584 [0.1527, 0.1641] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.09017 [0.005417, 0.1847] | 1.306 [1.131, 1.432] | 0.8792 [0.7968, 0.9661] | 7.225 [6.763, 7.63] | 11.65 [11.18, 12.2] | 1.216 (ub 1.313) | 0.7891 (ub 0.8761) | 7.135 (ub 7.455) | 11.56 (ub 12) |
| stall_duration_s_p99 | 8.017 [6.496, 10.46] | 9.906 [8.521, 11.47] | 7.688 [6.579, 9.001] | 19.65 [18.1, 21.54] | 33.85 [28.72, 38.54] | 1.889 (ub 3.166) | -0.3284 (ub 0.9634) | 11.64 (ub 13.26) | 25.83 (ub 28.52) |
| stall_duration_s_max | 153.2 [79.65, 153.2] | 152.3 [75.34, 152.3] | 152.3 [75.34, 152.3] | 153.2 [73.42, 153.2] | 1789 [881.2, 1789] | -0.8692 (ub 1.196) | -0.8692 (ub 1.196) | 0 (ub 0) | 1636 (ub 1636) |
| startup_time_s_p90 | 1.368 [1.227, 1.518] | 1.37 [1.244, 1.531] | 1.37 [1.244, 1.531] | 1.368 [1.227, 1.518] | 1.368 [1.227, 1.518] | 0.002094 (ub 0.0197) | 0.002094 (ub 0.0197) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.093 [5.374, 7.091] | 5.554 [4.522, 6.314] | 5.554 [4.522, 6.314] | 6.093 [5.374, 7.091] | 6.093 [5.374, 7.091] | -0.5389 (ub -0.1627) | -0.5389 (ub -0.1627) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.99 [18.74, 22.99] | 19.7 [16.04, 19.7] | 19.7 [16.04, 19.7] | 22.99 [18.74, 22.99] | 22.99 [18.74, 22.99] | -3.295 (ub -0.1614) | -3.295 (ub -0.1614) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / startup_time_s / dashjs_throughput: ML advantage -0.0264, p 1.2e-07, Holm 9.7e-06
- pooled / startup_time_s / dashjs_bola: ML advantage -0.0264, p 1.2e-07, Holm 9.7e-06
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 273.4 [256.9, 290.1], p 0.0001 | 341.3 [322.5, 360.1], p 0.0001 | 540.8 [524.5, 557.4], p 0.0001 | 493.5 [430.4, 568.1], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 387.5 [366.3, 408.8], p 0.0001 | 494.4 [469.1, 519.4], p 0.0001 | 926.5 [904.2, 949.7], p 0.0001 | 955.1 [886.9, 1034], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 284.4 [266.8, 302.3], p 0.0001 | 343.8 [324, 363.5], p 0.0001 | 659.2 [637.5, 680.8], p 0.0001 | 836.7 [712.8, 984], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 222.4 [208.3, 236.8], p 0.0001 | 276.7 [260.7, 292.7], p 0.0001 | 444.8 [430.3, 459.4], p 0.0001 | 428 [365.1, 502.7], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
