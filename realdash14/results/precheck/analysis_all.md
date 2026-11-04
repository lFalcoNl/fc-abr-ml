# R14 analysis: FAIL (7 of 12 primary tests)

235 windows, 221 recordings (dropped incomplete: 1); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 12, alpha 0.05; analysis14 sha256 479cecc287728e1b.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3946 | 3896 | 50.52 | [5.698, 95.81] | 0.01380 | 0.06899 | no |
| dashjs_throughput | rebuffer_ratio | superiority | 0.01353 | 0.005293 | -0.008241 | [-0.01069, -0.005868] | 1.00000 | 1.00000 | no |
| dashjs_throughput | vmaf_mean | superiority | 91.87 | 92.08 | -0.2092 | [-0.6677, 0.2328] | 0.80982 | 1.00000 | no |
| dashjs_bola | yin_qoe_bitrate | superiority | 3946 | 3865 | 81.72 | [22.48, 142.8] | 0.00400 | 0.02400 | yes |
| dashjs_bola | rebuffer_ratio | superiority | 0.01353 | 0.004509 | -0.009025 | [-0.01135, -0.006731] | 1.00000 | 1.00000 | no |
| dashjs_bola | vmaf_mean | superiority | 91.87 | 91.21 | 0.6667 | [0.2144, 1.124] | 0.00280 | 0.01960 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3946 | 3526 | 420.3 | [341.4, 505.2] | 0.00010 | 0.00120 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.01353 | 0.01937 | 0.005838 | [0.002455, 0.009491] | 0.00010 | 0.00120 | yes |
| robustmpc | vmaf_mean | superiority | 91.87 | 90.28 | 1.588 | [1.046, 2.141] | 0.00010 | 0.00120 | yes |
| fugu | yin_qoe_bitrate | superiority | 3946 | 3817 | 129.3 | [65.4, 188.9] | 0.00010 | 0.00120 | yes |
| fugu | rebuffer_ratio | superiority | 0.01353 | 0.0324 | 0.01887 | [0.01427, 0.02375] | 0.00010 | 0.00120 | yes |
| fugu | vmaf_mean | superiority | 91.87 | 92.67 | -0.8017 | [-1.314, -0.3107] | 0.99960 | 1.00000 | no |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | natural mix | SESOI label |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 50.52 [5.698, 95.81] | n/a | 1.297 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | -0.008241 [-0.01069, -0.005868] | n/a | -29.67 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | -0.2092 [-0.6677, 0.2328] | n/a | -0.2092 VMAF points (SESOI 2: below) |
| dashjs_bola:yin_qoe_bitrate | 81.72 [22.48, 142.8] | n/a | 2.114 % of the comparator's mean Yin QoE |
| dashjs_bola:rebuffer_ratio | -0.009025 [-0.01135, -0.006731] | n/a | -32.49 stall s per hour of session (ratio x 3600) |
| dashjs_bola:vmaf_mean | 0.6667 [0.2144, 1.124] | n/a | 0.6667 VMAF points (SESOI 2: below) |
| robustmpc:yin_qoe_bitrate | 420.3 [341.4, 505.2] | n/a | 11.92 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.005838 [0.002455, 0.009491] | n/a | 21.02 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.588 [1.046, 2.141] | n/a | 1.588 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 129.3 [65.4, 188.9] | n/a | 3.387 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.01887 [0.01427, 0.02375] | n/a | 67.93 stall s per hour of session (ratio x 3600) |
| fugu:vmaf_mean | -0.8017 [-1.314, -0.3107] | n/a | -0.8017 VMAF points (SESOI 2: below) |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3946 [3657, 4235] | 3896 [3605, 4187] | 3865 [3576, 4157] | 3526 [3254, 3801] | 3817 [3522, 4110] | 50.52 [5.698, 95.81] | 81.72 [22.48, 142.8] | 420.3 [341.4, 505.2] | 129.3 [65.4, 188.9] |
| rebuffer_ratio (lower better) | 0.01353 [0.01056, 0.01666] | 0.005293 [0.003292, 0.007588] | 0.004509 [0.002765, 0.006586] | 0.01937 [0.01484, 0.0241] | 0.0324 [0.02592, 0.03932] | -0.008241 [-0.01069, -0.005868] | -0.009025 [-0.01135, -0.006731] | 0.005838 [0.002455, 0.009491] | 0.01887 [0.01427, 0.02375] |
| vmaf_mean | 91.87 [90.65, 93.02] | 92.08 [90.82, 93.24] | 91.21 [89.87, 92.45] | 90.28 [89.09, 91.37] | 92.67 [91.69, 93.54] | -0.2092 [-0.6677, 0.2328] | 0.6667 [0.2144, 1.124] | 1.588 [1.046, 2.141] | -0.8017 [-1.314, -0.3107] |
| p1203_o46 | 3.743 [3.621, 3.864] | 3.827 [3.713, 3.94] | 3.814 [3.699, 3.928] | 3.595 [3.482, 3.709] | 3.559 [3.424, 3.698] | -0.08422 [-0.1446, -0.02324] | -0.07095 [-0.1286, -0.01293] | 0.1481 [0.09347, 0.203] | 0.1834 [0.1271, 0.2389] |
| stall_count (lower better) | 1.277 [1.009, 1.565] | 0.7915 [0.5721, 1.039] | 0.5149 [0.387, 0.6624] | 1.511 [1.235, 1.799] | 3.366 [2.768, 3.987] | -0.4851 [-0.781, -0.1907] | -0.7617 [-1.008, -0.5431] | 0.234 [-0.008975, 0.4689] | 2.089 [1.603, 2.587] |
| stall_duration_s (lower better) | 1.437 [1.111, 1.785] | 0.5638 [0.3433, 0.8194] | 0.4787 [0.2866, 0.7134] | 2.127 [1.598, 2.691] | 3.69 [2.89, 4.58] | -0.8731 [-1.139, -0.6169] | -0.9582 [-1.21, -0.7128] | 0.6899 [0.2914, 1.134] | 2.253 [1.657, 2.905] |
| startup_time_s (lower better) | 1.22 [1.065, 1.395] | 1.166 [1.029, 1.319] | 1.195 [1.044, 1.365] | 1.011 [0.945, 1.081] | 1.058 [0.9931, 1.127] | -0.05433 [-0.1047, -0.02079] | -0.02471 [-0.04584, -0.004859] | -0.2087 [-0.3354, -0.1041] | -0.1622 [-0.2889, -0.05691] |
| delivered_bitrate_kbps | 4313 [4050, 4575] | 4223 [3953, 4492] | 4174 [3901, 4446] | 4016 [3770, 4266] | 4437 [4191, 4678] | 90.16 [53.23, 127.4] | 139.5 [90.42, 189.6] | 297.6 [226, 377.9] | -123.5 [-171.9, -77.67] |
| switch_count (lower better) | 8.715 [7.5, 9.913] | 9.2 [7.851, 10.6] | 9.702 [8.256, 11.2] | 13.63 [12.5, 14.73] | 13.05 [11.77, 14.33] | 0.4851 [-0.2845, 1.254] | 0.9872 [0.09828, 1.906] | 4.915 [4.33, 5.507] | 4.336 [3.814, 4.875] |
| switch_magnitude_rungs (lower better) | 15.15 [13.4, 16.88] | 15.71 [13.7, 17.83] | 15.52 [13.6, 17.54] | 18.69 [17.43, 19.94] | 19.12 [17.7, 20.52] | 0.5574 [-0.8194, 1.988] | 0.3702 [-0.9483, 1.762] | 3.536 [2.323, 4.75] | 3.97 [2.899, 5.026] |
| switch_magnitude_kbps (lower better) | 1.379e+04 [1.212e+04, 1.543e+04] | 1.442e+04 [1.253e+04, 1.646e+04] | 1.323e+04 [1.163e+04, 1.491e+04] | 1.718e+04 [1.587e+04, 1.855e+04] | 1.856e+04 [1.707e+04, 2.006e+04] | 629.4 [-692, 1991] | -562.4 [-1781, 614.2] | 3394 [2232, 4544] | 4768 [3859, 5618] |
| yin_qoe_vmaf | 83.67 [81.49, 85.73] | 85.82 [83.78, 87.66] | 84.67 [82.57, 86.64] | 80.4 [78.12, 82.57] | 79.98 [77.05, 82.62] | -2.149 [-2.962, -1.364] | -1.008 [-1.724, -0.2755] | 3.267 [2.203, 4.381] | 3.683 [2.525, 4.905] |
| worst_stall_s (lower better) | 0.9166 [0.7147, 1.135] | 0.3284 [0.2106, 0.4654] | 0.3448 [0.2185, 0.4886] | 1.336 [0.9512, 1.774] | 1.436 [1.098, 1.827] | -0.5881 [-0.7614, -0.4234] | -0.5718 [-0.7441, -0.4079] | 0.4192 [0.1092, 0.7692] | 0.5191 [0.2635, 0.8242] |
| worst_segment_vmaf | 56.05 [53.81, 58.3] | 59.43 [57.32, 61.37] | 53.7 [51.11, 56.21] | 16.07 [15.96, 16.17] | 16.15 [16.07, 16.21] | -3.379 [-5.274, -1.498] | 2.351 [0.46, 4.295] | 39.98 [37.76, 42.2] | 39.9 [37.67, 42.14] |
| vmaf_p5 | 78.78 [75.63, 81.89] | 81.6 [78.96, 84.14] | 76.74 [73.49, 79.89] | 73.6 [70.68, 76.49] | 85.81 [83.59, 87.86] | -2.821 [-4.988, -0.6789] | 2.048 [-0.08017, 4.18] | 5.186 [2.537, 7.86] | -7.026 [-9.329, -4.738] |
| worst_segment_bitrate_kbps | 469.3 [442.4, 496.3] | 495.6 [470.4, 519.5] | 439.8 [410.6, 468.6] | 113.3 [111.8, 114.6] | 115.2 [114.2, 116] | -26.26 [-48.25, -4.083] | 29.48 [7.162, 52.24] | 356 [329.4, 382.5] | 354.1 [327.3, 381] |
| worst_switch_step_rungs (lower better) | 4.336 [4.143, 4.527] | 3.911 [3.739, 4.081] | 3.945 [3.763, 4.126] | 3.379 [3.174, 3.59] | 4.809 [4.547, 5.083] | -0.4255 [-0.5851, -0.272] | -0.3915 [-0.5603, -0.2247] | -0.9574 [-1.187, -0.7231] | 0.4723 [0.2275, 0.7174] |
| redownload_bytes (lower better) | 3.301e+06 [2.802e+06, 3.796e+06] | 3.554e+06 [3.027e+06, 4.08e+06] | 3.606e+06 [3.065e+06, 4.157e+06] | 7.179e+06 [6.604e+06, 7.753e+06] | 2.848e+06 [2.409e+06, 3.291e+06] | 2.529e+05 [-4.986e+04, 5.63e+05] | 3.051e+05 [-5.5e+04, 6.574e+05] | 3.878e+06 [3.322e+06, 4.461e+06] | -4.526e+05 [-6.699e+05, -2.501e+05] |
| total_bytes (lower better) | 7.119e+07 [6.688e+07, 7.547e+07] | 7.028e+07 [6.584e+07, 7.474e+07] | 6.955e+07 [6.511e+07, 7.405e+07] | 6.973e+07 [6.542e+07, 7.408e+07] | 7.242e+07 [6.83e+07, 7.65e+07] | -9.108e+05 [-1.468e+06, -3.701e+05] | -1.634e+06 [-2.367e+06, -9.436e+05] | -1.454e+06 [-2.694e+06, -3.546e+05] | 1.235e+06 [6.91e+05, 1.811e+06] |
| ssim_db_mean | 18.91 [18.65, 19.16] | 18.87 [18.59, 19.13] | 18.77 [18.49, 19.04] | 18.58 [18.33, 18.82] | 19.05 [18.82, 19.27] | 0.0411 [-0.0142, 0.0939] | 0.1411 [0.07977, 0.2027] | 0.3289 [0.2434, 0.4225] | -0.1487 [-0.2205, -0.07999] |
| ssim_db_abs_change (lower better) | 0.8362 [0.8103, 0.8624] | 0.8203 [0.7978, 0.8437] | 0.8432 [0.8166, 0.871] | 0.7962 [0.7785, 0.8147] | 0.7793 [0.7627, 0.7966] | -0.01588 [-0.03697, 0.004177] | 0.007052 [-0.01368, 0.0276] | -0.04001 [-0.06579, -0.01496] | -0.05684 [-0.07829, -0.03616] |
| puffer_objective | 17.52 [17.14, 17.9] | 17.84 [17.5, 18.16] | 17.75 [17.41, 18.08] | 16.96 [16.54, 17.38] | 16.84 [16.29, 17.37] | -0.3169 [-0.4419, -0.1961] | -0.2277 [-0.3444, -0.1073] | 0.5602 [0.3729, 0.7633] | 0.679 [0.4468, 0.9291] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 4.58 [3.64, 5.635] | 1.413 [0.7866, 2.076] | 1.017 [0.6159, 2.028] | 6.339 [5.381, 7.159] | 10.29 [7.796, 12.74] | -3.167 (ub -2.356) | -3.563 (ub -2.653) | 1.76 (ub 2.744) | 5.714 (ub 7.623) |
| stall_duration_s_p99 | 13.03 [7.26, 19.06] | 8.729 [5.361, 18.02] | 7.144 [4.232, 17.73] | 22.15 [11.43, 31.29] | 30.57 [18.39, 53.3] | -4.302 (ub 0.1731) | -5.887 (ub -1.337) | 9.115 (ub 18.74) | 17.54 (ub 34.23) |
| stall_duration_s_max | 19.06 [12.23, 19.06] | 18.02 [7.589, 18.02] | 17.73 [6.58, 17.73] | 31.29 [15.85, 31.29] | 53.3 [29.54, 53.3] | -1.049 (ub -1.049) | -1.337 (ub -1.337) | 12.22 (ub 18.25) | 34.23 (ub 34.23) |
| startup_time_s_p90 | 2.17 [1.74, 2.511] | 2.168 [1.725, 2.515] | 2.182 [1.721, 2.507] | 1.62 [1.447, 1.811] | 1.67 [1.497, 1.909] | -0.0018 (ub 0.0157) | 0.0122 (ub 0.0122) | -0.55 (ub -0.2671) | -0.4993 (ub -0.2491) |
| startup_time_s_p99 | 6.566 [4.643, 11.63] | 5.705 [3.812, 10.79] | 7.911 [4.018, 10.9] | 2.932 [2.151, 4.451] | 3.013 [2.132, 4.488] | -0.861 (ub 0.0698) | 1.344 (ub 1.344) | -3.634 (ub -1.997) | -3.553 (ub -1.842) |
| startup_time_s_max | 11.63 [5.536, 11.63] | 10.79 [5.565, 10.79] | 10.9 [5.942, 10.9] | 4.451 [2.597, 4.451] | 4.488 [2.684, 4.488] | -0.8344 (ub 0.0698) | -0.723 (ub 1.344) | -7.176 (ub -2.116) | -7.139 (ub -2.078) |

## Gate: FAIL (primary all rejected: False; violations: 26)

12 Holm-rejected primaries; no comparator significantly better after Holm (one-sided, family-wise 0.05) across 92 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails.
- pooled / stall_count / dashjs_throughput: ML advantage -0.4851, p 0.00057, Holm 0.039
- pooled / stall_count / dashjs_bola: ML advantage -0.7617, p 5.8e-11, Holm 4.9e-09
- pooled / stall_duration_s / dashjs_throughput: ML advantage -0.8731, p 3.2e-11, Holm 2.8e-09
- pooled / stall_duration_s / dashjs_bola: ML advantage -0.9582, p 1.4e-14, Holm 1.3e-12
- pooled / startup_time_s / robustmpc: ML advantage -0.2087, p 0.0002, Holm 0.015
- pooled / delivered_bitrate_kbps / fugu: ML advantage -123.5, p 1.8e-07, Holm 1.4e-05
- pooled / yin_qoe_vmaf / dashjs_throughput: ML advantage -2.149, p 5.9e-08, Holm 4.9e-06
- pooled / worst_stall_s / dashjs_throughput: ML advantage -0.5881, p 4.9e-12, Holm 4.3e-10
- pooled / worst_stall_s / dashjs_bola: ML advantage -0.5718, p 8.9e-12, Holm 7.8e-10
- pooled / worst_segment_vmaf / dashjs_throughput: ML advantage -3.379, p 0.00021, Holm 0.015
- pooled / vmaf_p5 / fugu: ML advantage -7.026, p 8.6e-10, Holm 7.2e-08
- pooled / worst_switch_step_rungs / dashjs_throughput: ML advantage -0.4255, p 3.8e-08, Holm 3.2e-06
- pooled / worst_switch_step_rungs / dashjs_bola: ML advantage -0.3915, p 2e-06, Holm 0.00016
- pooled / worst_switch_step_rungs / robustmpc: ML advantage -0.9574, p 3.3e-16, Holm 3.1e-14
- pooled / redownload_bytes / fugu: ML advantage -4.526e+05, p 1.5e-05, Holm 0.0011
- pooled / total_bytes / dashjs_throughput: ML advantage -9.108e+05, p 0.00059, Holm 0.04
- pooled / total_bytes / dashjs_bola: ML advantage -1.634e+06, p 3.3e-06, Holm 0.00025
- pooled / ssim_db_mean / fugu: ML advantage -0.1487, p 2e-05, Holm 0.0015
- pooled / ssim_db_abs_change / fugu: ML advantage -0.05684, p 8e-08, Holm 6.5e-06
- pooled / puffer_objective / dashjs_throughput: ML advantage -0.3169, p 1.9e-07, Holm 1.5e-05
- pooled / puffer_objective / dashjs_bola: ML advantage -0.2277, p 8e-05, Holm 0.0059
- tail / stall_duration_s_p90 / dashjs_throughput: ML advantage -3.167, p 5.1e-11, Holm 4.4e-09
- tail / stall_duration_s_p90 / dashjs_bola: ML advantage -3.563, p 1.4e-14, Holm 1.3e-12
- tail / stall_duration_s_p99 / dashjs_bola: ML advantage -5.887, p 0.00047, Holm 0.033
- tail / startup_time_s_p90 / robustmpc: ML advantage -0.55, p 9.7e-05, Holm 0.0071
- tail / startup_time_s_p90 / fugu: ML advantage -0.4993, p 0.00023, Holm 0.016
(uncorrected one-sided 0.05 cells, descriptive: 37 of 92)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 50.52 [5.698, 95.81], p 0.0138 | 81.72 [22.48, 142.8], p 0.004 | 420.3 [341.4, 505.2], p 0.0001 | 129.3 [65.4, 188.9], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 62.58 [-3.385, 129.2], p 0.0325 | 74.42 [-9.122, 162.3], p 0.0397 | 582.5 [483.5, 684.6], p 0.0001 | 372 [286.1, 452.7], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | -4.039 [-54.75, 46.79], p 0.561 | 23.9 [-39.26, 90.22], p 0.225 | 448.6 [360, 542.6], p 0.0001 | 252.2 [169.3, 337], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 41.62 [-0.3623, 83.76], p 0.0263 | 68.19 [16.59, 122.9], p 0.0065 | 356.3 [285.7, 432.2], p 0.0001 | 110.9 [53.82, 164.8], p 0.0002 |

## Worst-case sensitivity (descriptive): 7 of 12 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)

## Dropped windows: 1

```
{"fugu": {"missing_arm": 1}}
```
