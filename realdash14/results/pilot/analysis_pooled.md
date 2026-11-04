# R14 analysis: FAIL (1 of 12 primary tests)

205 windows, 203 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 12, alpha 0.05; analysis14 sha256 2145e356a3c49896.

## Primary (ML advantage: positive = ML better)

| comparator | metric | ML mean | comparator mean | ML advantage | 95% CI | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 4636 | 4858 | -221.8 | [-283.4, -167.4] | 1.00000 | 1.00000 | no |
| dashjs_throughput | rebuffer_ratio | 0.0003995 | 0.0001771 | -0.0002224 | [-0.0007648, 0.0001054] | 0.75862 | 1.00000 | no |
| dashjs_throughput | vmaf_mean | 94.68 | 96.98 | -2.304 | [-2.728, -1.925] | 1.00000 | 1.00000 | no |
| dashjs_bola | yin_qoe_bitrate | 4636 | 4827 | -190.8 | [-254.7, -127.6] | 1.00000 | 1.00000 | no |
| dashjs_bola | rebuffer_ratio | 0.0003995 | 4.918e-05 | -0.0003503 | [-0.001027, 2.116e-05] | 0.92301 | 1.00000 | no |
| dashjs_bola | vmaf_mean | 94.68 | 96.77 | -2.09 | [-2.483, -1.727] | 1.00000 | 1.00000 | no |
| robustmpc | yin_qoe_bitrate | 4636 | 4492 | 144.7 | [79.45, 208.1] | 0.00010 | 0.00120 | yes |
| robustmpc | rebuffer_ratio | 0.0003995 | 0.001466 | 0.001066 | [-0.0002817, 0.002583] | 0.05669 | 0.56694 | no |
| robustmpc | vmaf_mean | 94.68 | 94.95 | -0.2689 | [-0.6074, 0.05005] | 0.94771 | 1.00000 | no |
| fugu | yin_qoe_bitrate | 4636 | 4752 | -115.4 | [-186.6, -52.89] | 1.00000 | 1.00000 | no |
| fugu | rebuffer_ratio | 0.0003995 | 0.002834 | 0.002435 | [0.0004756, 0.004797] | 0.00530 | 0.05829 | no |
| fugu | vmaf_mean | 94.68 | 96.2 | -1.524 | [-1.987, -1.11] | 1.00000 | 1.00000 | no |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4636 [4498, 4760] | 4858 [4742, 4957] | 4827 [4701, 4934] | 4492 [4372, 4595] | 4752 [4637, 4847] | -221.8 [-283.4, -167.4] | -190.8 [-254.7, -127.6] | 144.7 [79.45, 208.1] | -115.4 [-186.6, -52.89] |
| rebuffer_ratio (lower better) | 0.0003995 [3.232e-07, 0.001093] | 0.0001771 [4.553e-06, 0.0004505] | 4.918e-05 [5.331e-06, 0.0001171] | 0.001466 [0.0003537, 0.00288] | 0.002834 [0.0009356, 0.005201] | -0.0002224 [-0.0007648, 0.0001054] | -0.0003503 [-0.001027, 2.116e-05] | 0.001066 [-0.0002817, 0.002583] | 0.002435 [0.0004756, 0.004797] |
| vmaf_mean | 94.68 [94, 95.27] | 96.98 [96.57, 97.3] | 96.77 [96.29, 97.15] | 94.95 [94.45, 95.36] | 96.2 [95.87, 96.44] | -2.304 [-2.728, -1.925] | -2.09 [-2.483, -1.727] | -0.2689 [-0.6074, 0.05005] | -1.524 [-1.987, -1.11] |
| p1203_o46 | 4.31 [4.257, 4.356] | 4.442 [4.401, 4.477] | 4.435 [4.391, 4.473] | 4.271 [4.214, 4.32] | 4.344 [4.274, 4.404] | -0.1329 [-0.1598, -0.1088] | -0.1252 [-0.1538, -0.09813] | 0.03868 [0.005319, 0.07378] | -0.03407 [-0.07443, 0.01074] |
| stall_count (lower better) | 0.02439 [0.004854, 0.0534] | 0.0439 [0.01471, 0.07805] | 0.02439 [0.004902, 0.04831] | 0.161 [0.04926, 0.2961] | 0.4439 [0.1675, 0.7783] | 0.01951 [-0.004902, 0.04854] | 0 [-0.02956, 0.02927] | 0.1366 [0.02451, 0.2718] | 0.4195 [0.152, 0.7463] |
| stall_duration_s (lower better) | 0.02928 [3.707e-05, 0.07933] | 0.02017 [0.0005451, 0.05012] | 0.005009 [0.0005099, 0.01173] | 0.1583 [0.03631, 0.3142] | 0.3734 [0.1204, 0.689] | -0.009105 [-0.04313, 0.01555] | -0.02427 [-0.07292, 0.002451] | 0.129 [-0.003043, 0.2891] | 0.3442 [0.09214, 0.6609] |
| startup_time_s (lower better) | 0.5126 [0.4758, 0.5504] | 0.6521 [0.5982, 0.7097] | 0.6548 [0.6006, 0.7127] | 0.7373 [0.6991, 0.7776] | 0.7781 [0.7368, 0.8222] | 0.1395 [0.1213, 0.1608] | 0.1423 [0.1237, 0.164] | 0.2247 [0.2112, 0.2391] | 0.2655 [0.2508, 0.2816] |
| delivered_bitrate_kbps | 5518 [5370, 5649] | 5798 [5673, 5905] | 5761 [5626, 5876] | 5477 [5352, 5584] | 5789 [5684, 5878] | -280.7 [-344, -224.7] | -243.3 [-311, -175.1] | 40.21 [-23.94, 103.5] | -271.4 [-346.3, -203.3] |
| switch_count (lower better) | 3.112 [2.716, 3.551] | 2.068 [1.562, 2.652] | 2.254 [1.696, 2.908] | 7.824 [7.299, 8.438] | 6.493 [5.768, 7.374] | -1.044 [-1.4, -0.6603] | -0.8585 [-1.236, -0.4314] | 4.712 [4.245, 5.191] | 3.38 [2.832, 4.019] |
| switch_magnitude_rungs (lower better) | 8.102 [7.616, 8.659] | 6.21 [5.598, 6.927] | 6.537 [5.799, 7.401] | 12.64 [12.01, 13.35] | 12.26 [11.51, 13.16] | -1.893 [-2.459, -1.302] | -1.566 [-2.165, -0.9126] | 4.537 [3.773, 5.327] | 4.161 [3.448, 4.947] |
| switch_magnitude_kbps (lower better) | 6683 [6294, 7123] | 6498 [5850, 7266] | 6778 [6063, 7628] | 1.336e+04 [1.266e+04, 1.418e+04] | 1.315e+04 [1.23e+04, 1.422e+04] | -185.6 [-797.1, 491] | 94.66 [-525.1, 780.3] | 6674 [5828, 7577] | 6462 [5615, 7490] |
| yin_qoe_vmaf | 90.76 [89.77, 91.63] | 94.25 [93.65, 94.72] | 93.97 [93.3, 94.54] | 90.41 [89.49, 91.15] | 91.95 [90.98, 92.7] | -3.485 [-4.102, -2.952] | -3.207 [-3.789, -2.694] | 0.356 [-0.2008, 0.8706] | -1.187 [-1.878, -0.5626] |
| worst_stall_s (lower better) | 0.02274 [3.707e-05, 0.05991] | 0.01853 [0.0005451, 0.04717] | 0.005009 [0.0005099, 0.01173] | 0.08466 [0.0161, 0.18] | 0.1185 [0.04383, 0.2087] | -0.004212 [-0.02818, 0.01632] | -0.01773 [-0.05333, 0.002451] | 0.06192 [-0.01691, 0.1614] | 0.09579 [0.01614, 0.1858] |
| worst_segment_vmaf | 16.21 [16.21, 16.21] | 65.88 [65.08, 66.49] | 64.72 [63.42, 65.83] | 16.16 [16.1, 16.21] | 16.21 [16.21, 16.21] | -49.67 [-50.28, -48.87] | -48.52 [-49.62, -47.21] | 0.04419 [0, 0.111] | 0 [0, 0] |
| vmaf_p5 | 86.77 [84.03, 89.31] | 94.2 [93.18, 95.05] | 93.15 [91.63, 94.45] | 88.19 [86.27, 89.95] | 94.62 [93.91, 95.15] | -7.431 [-9.838, -5.214] | -6.376 [-8.543, -4.403] | -1.418 [-3.236, 0.3934] | -7.844 [-10.34, -5.63] |
| worst_segment_bitrate_kbps | 116.1 [115.6, 116.4] | 591.4 [581.1, 599.9] | 580.6 [566.5, 592.9] | 116 [115.4, 116.4] | 116.4 [116.4, 116.4] | -475.3 [-483.8, -465.1] | -464.5 [-476.8, -450.4] | 0.07893 [-0.5801, 0.7667] | -0.33 [-0.8104, -0.04375] |
| worst_switch_step_rungs (lower better) | 4.712 [4.485, 4.946] | 4.741 [4.636, 4.843] | 4.761 [4.649, 4.868] | 4.107 [3.865, 4.355] | 6.239 [6.039, 6.426] | 0.02927 [-0.1805, 0.2341] | 0.04878 [-0.1561, 0.25] | -0.6049 [-0.7864, -0.4335] | 1.527 [1.314, 1.728] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0 [0, 0.0664] | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) |
| stall_duration_s_p99 | 0.5228 [0, 4.634] | 0.1123 [0.0002, 2.102] | 0.1035 [0, 0.5427] | 4.77 [1.076, 10.54] | 9.354 [4.652, 19.53] | -0.4105 (ub 1.264) | -0.4193 (ub 0.1768) | 4.247 (ub 10.01) | 8.831 (ub 19) |
| stall_duration_s_max | 4.634 [0.0076, 4.634] | 2.102 [0.0894, 2.102] | 0.5427 [0.1008, 0.5427] | 10.54 [4.179, 10.54] | 19.53 [7.716, 19.53] | -2.532 (ub 1.264) | -4.091 (ub -0.2949) | 5.902 (ub 10.01) | 14.89 (ub 19) |
| startup_time_s_p90 | 0.8519 [0.7154, 0.9956] | 1.146 [0.9174, 1.306] | 1.143 [0.9166, 1.29] | 1.073 [1.005, 1.266] | 1.178 [1.083, 1.262] | 0.2945 (ub 0.3305) | 0.2908 (ub 0.3595) | 0.2208 (ub 0.3248) | 0.3264 (ub 0.4099) |
| startup_time_s_p99 | 1.34 [1.131, 1.84] | 1.974 [1.517, 3.321] | 1.99 [1.539, 3.326] | 1.577 [1.381, 2.054] | 1.855 [1.44, 2.496] | 0.6344 (ub 1.481) | 0.6504 (ub 1.486) | 0.2376 (ub 0.3563) | 0.5153 (ub 0.6557) |
| startup_time_s_max | 1.84 [1.289, 1.84] | 3.321 [1.71, 3.321] | 3.326 [1.707, 3.326] | 2.054 [1.504, 2.054] | 2.496 [1.737, 2.496] | 1.481 (ub 1.481) | 1.486 (ub 1.486) | 0.214 (ub 0.2376) | 0.6557 (ub 0.6557) |

## Gate: FAIL (primary all rejected: False; violations: 20)

12 Holm-rejected primaries; no comparator significantly better after Holm (one-sided, family-wise 0.05) across 72 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails.
- pooled / p1203_o46 / dashjs_throughput: ML advantage -0.1329, p 2.9e-25, Holm 1.9e-23
- pooled / p1203_o46 / dashjs_bola: ML advantage -0.1252, p 1.2e-18, Holm 7.6e-17
- pooled / delivered_bitrate_kbps / dashjs_throughput: ML advantage -280.7, p 2.1e-20, Holm 1.4e-18
- pooled / delivered_bitrate_kbps / dashjs_bola: ML advantage -243.3, p 1.4e-12, Holm 8.5e-11
- pooled / delivered_bitrate_kbps / fugu: ML advantage -271.4, p 5e-14, Holm 3.2e-12
- pooled / switch_count / dashjs_throughput: ML advantage -1.044, p 1.5e-08, Holm 8.5e-07
- pooled / switch_count / dashjs_bola: ML advantage -0.8585, p 1.5e-05, Holm 0.00082
- pooled / switch_magnitude_rungs / dashjs_throughput: ML advantage -1.893, p 7.1e-11, Holm 4.2e-09
- pooled / switch_magnitude_rungs / dashjs_bola: ML advantage -1.566, p 4.2e-07, Holm 2.3e-05
- pooled / yin_qoe_vmaf / dashjs_throughput: ML advantage -3.485, p 9.4e-32, Holm 6.4e-30
- pooled / yin_qoe_vmaf / dashjs_bola: ML advantage -3.207, p 4.8e-30, Holm 3.2e-28
- pooled / yin_qoe_vmaf / fugu: ML advantage -1.187, p 0.00023, Holm 0.012
- pooled / worst_segment_vmaf / dashjs_throughput: ML advantage -49.67, p 0, Holm 0
- pooled / worst_segment_vmaf / dashjs_bola: ML advantage -48.52, p 0, Holm 0
- pooled / vmaf_p5 / dashjs_throughput: ML advantage -7.431, p 8.6e-11, Holm 5e-09
- pooled / vmaf_p5 / dashjs_bola: ML advantage -6.376, p 5.3e-10, Holm 3e-08
- pooled / vmaf_p5 / fugu: ML advantage -7.844, p 2.1e-11, Holm 1.2e-09
- pooled / worst_segment_bitrate_kbps / dashjs_throughput: ML advantage -475.3, p 0, Holm 0
- pooled / worst_segment_bitrate_kbps / dashjs_bola: ML advantage -464.5, p 0, Holm 0
- pooled / worst_switch_step_rungs / robustmpc: ML advantage -0.6049, p 1.2e-11, Holm 7.3e-10
(uncorrected one-sided 0.05 cells, descriptive: 20 of 72)

## Worst-case sensitivity (descriptive): 1 of 12 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
