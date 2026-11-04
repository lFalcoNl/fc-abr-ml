# R14 analysis: FAIL (1 of 12 primary tests)

110 windows, 110 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 12, alpha 0.05; analysis14 sha256 2145e356a3c49896.

## Primary (ML advantage: positive = ML better)

| comparator | metric | ML mean | comparator mean | ML advantage | 95% CI | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 4740 | 4961 | -220.6 | [-296.6, -154.7] | 1.00000 | 1.00000 | no |
| dashjs_throughput | rebuffer_ratio | 9.357e-05 | 0.0001781 | 8.454e-05 | [0, 0.0002528] | 0.13619 | 1.00000 | no |
| dashjs_throughput | vmaf_mean | 95.14 | 97.33 | -2.182 | [-2.688, -1.755] | 1.00000 | 1.00000 | no |
| dashjs_bola | yin_qoe_bitrate | 4740 | 4942 | -202.5 | [-279, -141.2] | 1.00000 | 1.00000 | no |
| dashjs_bola | rebuffer_ratio | 9.357e-05 | 4.953e-05 | -4.404e-05 | [-0.0001321, 0] | 1.00000 | 1.00000 | no |
| dashjs_bola | vmaf_mean | 95.14 | 97.18 | -2.041 | [-2.518, -1.655] | 1.00000 | 1.00000 | no |
| robustmpc | yin_qoe_bitrate | 4740 | 4573 | 167.4 | [76.45, 259.9] | 0.00030 | 0.00360 | yes |
| robustmpc | rebuffer_ratio | 9.357e-05 | 0.0001023 | 8.703e-06 | [-0.0002807, 0.0003068] | 0.47665 | 1.00000 | no |
| robustmpc | vmaf_mean | 95.14 | 95.16 | -0.01272 | [-0.4302, 0.3695] | 0.50945 | 1.00000 | no |
| fugu | yin_qoe_bitrate | 4740 | 4855 | -115.1 | [-208.5, -35.93] | 0.99950 | 1.00000 | no |
| fugu | rebuffer_ratio | 9.357e-05 | 0.001073 | 0.0009795 | [0, 0.002569] | 0.04670 | 0.51365 | no |
| fugu | vmaf_mean | 95.14 | 96.46 | -1.317 | [-1.862, -0.8579] | 1.00000 | 1.00000 | no |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4740 [4609, 4850] | 4961 [4866, 5027] | 4942 [4844, 5014] | 4573 [4462, 4662] | 4855 [4775, 4903] | -220.6 [-296.6, -154.7] | -202.5 [-279, -141.2] | 167.4 [76.45, 259.9] | -115.1 [-208.5, -35.93] |
| rebuffer_ratio (lower better) | 9.357e-05 [0, 0.0002807] | 0.0001781 [0, 0.0005335] | 4.953e-05 [0, 0.0001486] | 0.0001023 [0, 0.0003068] | 0.001073 [0, 0.002868] | 8.454e-05 [0, 0.0002528] | -4.404e-05 [-0.0001321, 0] | 8.703e-06 [-0.0002807, 0.0003068] | 0.0009795 [0, 0.002569] |
| vmaf_mean | 95.14 [94.52, 95.66] | 97.33 [97.13, 97.45] | 97.18 [96.86, 97.41] | 95.16 [94.65, 95.54] | 96.46 [96.35, 96.53] | -2.182 [-2.688, -1.755] | -2.041 [-2.518, -1.655] | -0.01272 [-0.4302, 0.3695] | -1.317 [-1.862, -0.8579] |
| p1203_o46 | 4.346 [4.292, 4.39] | 4.479 [4.439, 4.503] | 4.472 [4.43, 4.501] | 4.315 [4.268, 4.353] | 4.409 [4.352, 4.448] | -0.1327 [-0.1672, -0.1031] | -0.1265 [-0.1602, -0.09877] | 0.03137 [-0.006531, 0.07078] | -0.06307 [-0.1054, -0.0199] |
| stall_count (lower better) | 0.009091 [0, 0.02727] | 0.01818 [0, 0.04545] | 0.009091 [0, 0.02727] | 0.02727 [0, 0.08182] | 0.2091 [0, 0.5364] | 0.009091 [0, 0.02727] | 0 [0, 0] | 0.01818 [-0.02727, 0.08182] | 0.2 [0, 0.5091] |
| stall_duration_s (lower better) | 0.007615 [0, 0.02284] | 0.0192 [0, 0.05751] | 0.004934 [0, 0.0148] | 0.009785 [0, 0.02935] | 0.1407 [0, 0.3765] | 0.01159 [0, 0.03467] | -0.002681 [-0.008043, 0] | 0.00217 [-0.02284, 0.02935] | 0.133 [0, 0.3514] |
| startup_time_s (lower better) | 0.5124 [0.4687, 0.5587] | 0.6456 [0.5849, 0.7099] | 0.647 [0.5861, 0.712] | 0.7295 [0.6839, 0.7774] | 0.7543 [0.7098, 0.8012] | 0.1332 [0.1157, 0.1521] | 0.1347 [0.1167, 0.154] | 0.2172 [0.2006, 0.2367] | 0.242 [0.2293, 0.2572] |
| delivered_bitrate_kbps | 5632 [5493, 5746] | 5912 [5817, 5977] | 5892 [5791, 5963] | 5555 [5434, 5651] | 5887 [5817, 5928] | -280.4 [-361, -211.2] | -260.4 [-343.3, -194.2] | 76.73 [-10.39, 167.6] | -254.9 [-354.2, -170.2] |
| switch_count (lower better) | 2.918 [2.5, 3.4] | 1.645 [1.182, 2.255] | 1.8 [1.327, 2.4] | 7.436 [7.018, 7.936] | 5.782 [5.291, 6.482] | -1.273 [-1.636, -0.8545] | -1.118 [-1.436, -0.7636] | 4.518 [3.945, 5.127] | 2.864 [2.4, 3.436] |
| switch_magnitude_rungs (lower better) | 7.8 [7.255, 8.445] | 5.745 [5.164, 6.527] | 6.009 [5.364, 6.845] | 12.15 [11.47, 12.92] | 11.51 [11, 12.27] | -2.055 [-2.664, -1.445] | -1.791 [-2.327, -1.245] | 4.345 [3.355, 5.355] | 3.709 [2.973, 4.536] |
| switch_magnitude_kbps (lower better) | 6502 [6063, 7015] | 6095 [5463, 6940] | 6327 [5680, 7126] | 1.301e+04 [1.221e+04, 1.392e+04] | 1.248e+04 [1.186e+04, 1.349e+04] | -406.9 [-1041, 333.2] | -175 [-725.6, 403.6] | 6507 [5468, 7595] | 5982 [5176, 7064] |
| yin_qoe_vmaf | 91.39 [90.48, 92.17] | 94.69 [94.26, 94.97] | 94.48 [93.91, 94.89] | 90.95 [90.25, 91.53] | 92.71 [92.14, 93.06] | -3.291 [-3.944, -2.743] | -3.089 [-3.707, -2.582] | 0.4393 [-0.1792, 1.023] | -1.311 [-2.02, -0.7328] |
| worst_stall_s (lower better) | 0.007615 [0, 0.02284] | 0.0192 [0, 0.05751] | 0.004934 [0, 0.0148] | 0.004413 [0, 0.01324] | 0.03885 [0, 0.0972] | 0.01159 [0, 0.03467] | -0.002681 [-0.008043, 0] | -0.003202 [-0.02284, 0.01324] | 0.03123 [0, 0.07565] |
| worst_segment_vmaf | 16.21 [16.21, 16.21] | 66.52 [66.41, 66.57] | 65.44 [63.94, 66.57] | 16.17 [16.08, 16.21] | 16.21 [16.21, 16.21] | -50.31 [-50.37, -50.2] | -49.23 [-50.37, -47.73] | 0.04117 [0, 0.1235] | 0 [0, 0] |
| vmaf_p5 | 88.26 [85.08, 91.11] | 95.09 [94.41, 95.56] | 93.99 [92.19, 95.39] | 89.13 [86.92, 91.06] | 95.18 [94.82, 95.43] | -6.827 [-9.694, -4.258] | -5.734 [-8.493, -3.215] | -0.8735 [-2.989, 1.117] | -6.924 [-9.968, -4.222] |
| worst_segment_bitrate_kbps | 116.3 [116.2, 116.4] | 600.2 [595.4, 602.6] | 589.5 [572.3, 602.6] | 116 [115.3, 116.4] | 116.4 [116.4, 116.4] | -483.9 [-486.4, -478.9] | -473.1 [-486.3, -456] | 0.3014 [-0.2183, 1.143] | -0.07971 [-0.2322, 0] |
| worst_switch_step_rungs (lower better) | 4.618 [4.318, 4.918] | 4.791 [4.664, 4.9] | 4.836 [4.709, 4.945] | 3.991 [3.655, 4.327] | 6.273 [6.027, 6.509] | 0.1727 [-0.1182, 0.4636] | 0.2182 [-0.08182, 0.5091] | -0.6273 [-0.8909, -0.3818] | 1.655 [1.345, 1.955] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) |
| stall_duration_s_p99 | 0 [0, 0.8376] | 0.0107 [0, 2.102] | 0 [0, 0.5427] | 0 [0, 1.076] | 4.75 [0, 10.47] | 0.0107 (ub 1.264) | 0 (ub 0) | 0 (ub 1.076) | 4.75 (ub 9.634) |
| stall_duration_s_max | 0.8376 [0, 0.8376] | 2.102 [0, 2.102] | 0.5427 [0, 0.5427] | 1.076 [0, 1.076] | 10.47 [0, 10.47] | 1.264 (ub 1.264) | -0.2949 (ub 0) | 0.2387 (ub 1.076) | 9.634 (ub 9.634) |
| startup_time_s_p90 | 0.8114 [0.656, 0.9617] | 1.055 [0.8296, 1.259] | 1.065 [0.8264, 1.282] | 1.046 [0.9042, 1.197] | 1.083 [0.9356, 1.216] | 0.2438 (ub 0.2973) | 0.2536 (ub 0.2896) | 0.2342 (ub 0.3302) | 0.2718 (ub 0.3723) |
| startup_time_s_p99 | 1.144 [0.9956, 1.67] | 1.517 [1.306, 2.263] | 1.539 [1.29, 2.311] | 1.356 [1.26, 1.875] | 1.391 [1.23, 1.855] | 0.3729 (ub 0.5927) | 0.3951 (ub 0.6411) | 0.2123 (ub 0.2123) | 0.2464 (ub 0.2464) |
| startup_time_s_max | 1.67 [1.087, 1.67] | 2.263 [1.466, 2.263] | 2.311 [1.468, 2.311] | 1.875 [1.28, 1.875] | 1.855 [1.309, 1.855] | 0.5927 (ub 0.5927) | 0.6411 (ub 0.6411) | 0.2057 (ub 0.2123) | 0.1853 (ub 0.2464) |

## Gate: FAIL (primary all rejected: False; violations: 20)

12 Holm-rejected primaries; no comparator significantly better after Holm (one-sided, family-wise 0.05) across 72 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails.
- pooled / p1203_o46 / dashjs_throughput: ML advantage -0.1327, p 4e-16, Holm 2.6e-14
- pooled / p1203_o46 / dashjs_bola: ML advantage -0.1265, p 4.2e-16, Holm 2.8e-14
- pooled / delivered_bitrate_kbps / dashjs_throughput: ML advantage -280.4, p 1.4e-13, Holm 9.3e-12
- pooled / delivered_bitrate_kbps / dashjs_bola: ML advantage -260.4, p 2.7e-12, Holm 1.7e-10
- pooled / delivered_bitrate_kbps / fugu: ML advantage -254.9, p 3e-08, Holm 1.8e-06
- pooled / switch_count / dashjs_throughput: ML advantage -1.273, p 8.2e-11, Holm 4.8e-09
- pooled / switch_count / dashjs_bola: ML advantage -1.118, p 4.5e-11, Holm 2.7e-09
- pooled / switch_magnitude_rungs / dashjs_throughput: ML advantage -2.055, p 1.9e-11, Holm 1.2e-09
- pooled / switch_magnitude_rungs / dashjs_bola: ML advantage -1.791, p 7.9e-11, Holm 4.8e-09
- pooled / yin_qoe_vmaf / dashjs_throughput: ML advantage -3.291, p 6.9e-27, Holm 4.7e-25
- pooled / yin_qoe_vmaf / dashjs_bola: ML advantage -3.089, p 1.1e-26, Holm 7.4e-25
- pooled / yin_qoe_vmaf / fugu: ML advantage -1.311, p 3.3e-05, Holm 0.0017
- pooled / worst_segment_vmaf / dashjs_throughput: ML advantage -50.31, p 0, Holm 0
- pooled / worst_segment_vmaf / dashjs_bola: ML advantage -49.23, p 0, Holm 0
- pooled / vmaf_p5 / dashjs_throughput: ML advantage -6.827, p 5.6e-07, Holm 3.1e-05
- pooled / vmaf_p5 / dashjs_bola: ML advantage -5.734, p 1.2e-05, Holm 0.00066
- pooled / vmaf_p5 / fugu: ML advantage -6.924, p 1.6e-06, Holm 9.1e-05
- pooled / worst_segment_bitrate_kbps / dashjs_throughput: ML advantage -483.9, p 0, Holm 0
- pooled / worst_segment_bitrate_kbps / dashjs_bola: ML advantage -473.1, p 0, Holm 0
- pooled / worst_switch_step_rungs / robustmpc: ML advantage -0.6273, p 5.1e-07, Holm 2.9e-05
(uncorrected one-sided 0.05 cells, descriptive: 21 of 72)

## Worst-case sensitivity (descriptive): 1 of 12 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
