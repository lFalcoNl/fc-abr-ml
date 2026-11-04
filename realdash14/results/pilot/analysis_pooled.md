# R14 analysis: FAIL (2 of 12 primary tests)

230 windows, 228 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 12, alpha 0.05; analysis14 sha256 2145e356a3c49896.

## Primary (ML advantage: positive = ML better)

| comparator | metric | ML mean | comparator mean | ML advantage | 95% CI | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 4616 | 4836 | -220.2 | [-277.6, -170.6] | 1.00000 | 1.00000 | no |
| dashjs_throughput | rebuffer_ratio | 0.0005073 | 0.0003013 | -0.000206 | [-0.0008501, 0.0003446] | 0.73603 | 1.00000 | no |
| dashjs_throughput | vmaf_mean | 94.62 | 96.89 | -2.269 | [-2.651, -1.932] | 1.00000 | 1.00000 | no |
| dashjs_bola | yin_qoe_bitrate | 4616 | 4806 | -190 | [-247.9, -130.6] | 1.00000 | 1.00000 | no |
| dashjs_bola | rebuffer_ratio | 0.0005073 | 9.438e-05 | -0.0004129 | [-0.001144, 7.955e-05] | 0.91251 | 1.00000 | no |
| dashjs_bola | vmaf_mean | 94.62 | 96.67 | -2.053 | [-2.402, -1.718] | 1.00000 | 1.00000 | no |
| robustmpc | yin_qoe_bitrate | 4616 | 4478 | 137.9 | [77.41, 197.1] | 0.00010 | 0.00120 | yes |
| robustmpc | rebuffer_ratio | 0.0005073 | 0.001508 | 0.001001 | [-0.00017, 0.002337] | 0.04970 | 0.49695 | no |
| robustmpc | vmaf_mean | 94.62 | 94.87 | -0.2523 | [-0.5678, 0.03916] | 0.95260 | 1.00000 | no |
| fugu | yin_qoe_bitrate | 4616 | 4728 | -112 | [-176.7, -54.73] | 1.00000 | 1.00000 | no |
| fugu | rebuffer_ratio | 0.0005073 | 0.003388 | 0.00288 | [0.0008774, 0.005188] | 0.00090 | 0.00990 | yes |
| fugu | vmaf_mean | 94.62 | 96.14 | -1.521 | [-1.932, -1.144] | 1.00000 | 1.00000 | no |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4616 [4483, 4736] | 4836 [4721, 4938] | 4806 [4687, 4913] | 4478 [4365, 4582] | 4728 [4615, 4827] | -220.2 [-277.6, -170.6] | -190 [-247.9, -130.6] | 137.9 [77.41, 197.1] | -112 [-176.7, -54.73] |
| rebuffer_ratio (lower better) | 0.0005073 [3.068e-05, 0.001238] | 0.0003013 [8.6e-06, 0.0006902] | 9.438e-05 [1.151e-05, 0.0002235] | 0.001508 [0.0004604, 0.002793] | 0.003388 [0.001352, 0.005742] | -0.000206 [-0.0008501, 0.0003446] | -0.0004129 [-0.001144, 7.955e-05] | 0.001001 [-0.00017, 0.002337] | 0.00288 [0.0008774, 0.005188] |
| vmaf_mean | 94.62 [93.99, 95.19] | 96.89 [96.46, 97.23] | 96.67 [96.19, 97.08] | 94.87 [94.39, 95.29] | 96.14 [95.81, 96.39] | -2.269 [-2.651, -1.932] | -2.053 [-2.402, -1.718] | -0.2523 [-0.5678, 0.03916] | -1.521 [-1.932, -1.144] |
| p1203_o46 | 4.299 [4.25, 4.346] | 4.431 [4.388, 4.469] | 4.425 [4.381, 4.465] | 4.264 [4.212, 4.313] | 4.33 [4.261, 4.39] | -0.132 [-0.1562, -0.109] | -0.126 [-0.1524, -0.09932] | 0.03518 [0.00536, 0.06695] | -0.03067 [-0.06769, 0.01144] |
| stall_count (lower better) | 0.03913 [0.01299, 0.07359] | 0.05652 [0.02183, 0.09649] | 0.03478 [0.008696, 0.06987] | 0.1696 [0.06494, 0.2957] | 0.5087 [0.2261, 0.8369] | 0.01739 [-0.02193, 0.06114] | -0.004348 [-0.04741, 0.0393] | 0.1304 [0.02193, 0.2565] | 0.4696 [0.193, 0.7904] |
| stall_duration_s (lower better) | 0.03833 [0.002454, 0.09185] | 0.03272 [0.001023, 0.07383] | 0.009319 [0.00124, 0.02185] | 0.162 [0.04765, 0.3032] | 0.4458 [0.1753, 0.7585] | -0.005607 [-0.05145, 0.04201] | -0.02901 [-0.08289, 0.008825] | 0.1237 [0.007208, 0.2662] | 0.4075 [0.1442, 0.7139] |
| startup_time_s (lower better) | 0.5171 [0.4824, 0.5526] | 0.6593 [0.6082, 0.7122] | 0.6614 [0.6101, 0.7144] | 0.7431 [0.7067, 0.7807] | 0.7797 [0.7402, 0.8201] | 0.1422 [0.1247, 0.1612] | 0.1443 [0.1266, 0.1635] | 0.226 [0.2134, 0.2402] | 0.2626 [0.2493, 0.2778] |
| delivered_bitrate_kbps | 5494 [5352, 5622] | 5775 [5652, 5883] | 5738 [5609, 5853] | 5458 [5340, 5568] | 5766 [5661, 5859] | -280.8 [-340.1, -229.4] | -243.9 [-305.6, -179.2] | 35.63 [-24.26, 94.32] | -272.3 [-341.7, -210.8] |
| switch_count (lower better) | 3.174 [2.792, 3.583] | 2.226 [1.689, 2.834] | 2.37 [1.82, 3.004] | 7.817 [7.32, 8.375] | 6.622 [5.891, 7.476] | -0.9478 [-1.303, -0.5628] | -0.8043 [-1.162, -0.3991] | 4.643 [4.231, 5.081] | 3.448 [2.917, 4.065] |
| switch_magnitude_rungs (lower better) | 8.1 [7.636, 8.594] | 6.387 [5.735, 7.118] | 6.63 [5.93, 7.446] | 12.53 [11.94, 13.17] | 12.39 [11.65, 13.28] | -1.713 [-2.266, -1.128] | -1.47 [-2.013, -0.8632] | 4.43 [3.763, 5.135] | 4.291 [3.618, 5.052] |
| switch_magnitude_kbps (lower better) | 6646 [6290, 7037] | 6556 [5932, 7269] | 6810 [6144, 7576] | 1.318e+04 [1.253e+04, 1.394e+04] | 1.314e+04 [1.237e+04, 1.413e+04] | -89.98 [-664.6, 543.2] | 163.7 [-407.3, 818.1] | 6537 [5782, 7372] | 6492 [5727, 7433] |
| yin_qoe_vmaf | 90.68 [89.76, 91.51] | 94.08 [93.44, 94.61] | 93.82 [93.13, 94.41] | 90.31 [89.48, 91.05] | 91.74 [90.8, 92.54] | -3.407 [-3.986, -2.902] | -3.138 [-3.671, -2.662] | 0.3677 [-0.1366, 0.8222] | -1.065 [-1.701, -0.4814] |
| worst_stall_s (lower better) | 0.0325 [0.002454, 0.07503] | 0.02403 [0.001023, 0.05311] | 0.00649 [0.00124, 0.01365] | 0.08523 [0.02164, 0.1703] | 0.1402 [0.05828, 0.2337] | -0.008466 [-0.04438, 0.02352] | -0.02601 [-0.06818, 0.003694] | 0.05273 [-0.01645, 0.1401] | 0.1077 [0.03235, 0.1919] |
| worst_segment_vmaf | 16.21 [16.21, 16.21] | 65.76 [64.96, 66.39] | 64.51 [63.2, 65.64] | 16.17 [16.11, 16.21] | 16.21 [16.21, 16.21] | -49.55 [-50.19, -48.75] | -48.3 [-49.44, -47] | 0.03938 [0, 0.09889] | 0 [0, 0] |
| vmaf_p5 | 86.7 [84.17, 89.07] | 93.99 [92.94, 94.88] | 92.9 [91.39, 94.21] | 88.11 [86.32, 89.83] | 94.45 [93.76, 95.02] | -7.291 [-9.402, -5.308] | -6.204 [-8.104, -4.389] | -1.414 [-3.115, 0.23] | -7.756 [-9.935, -5.719] |
| worst_segment_bitrate_kbps | 116.1 [115.7, 116.4] | 589.5 [579.1, 598] | 578.9 [565, 590.9] | 115.9 [115.1, 116.4] | 116.4 [116.4, 116.4] | -473.4 [-481.9, -463] | -462.7 [-474.8, -448.9] | 0.2526 [-0.4325, 0.9957] | -0.2942 [-0.7378, -0.03511] |
| worst_switch_step_rungs (lower better) | 4.63 [4.416, 4.843] | 4.722 [4.62, 4.817] | 4.739 [4.632, 4.839] | 4.043 [3.817, 4.275] | 6.217 [6.026, 6.395] | 0.0913 [-0.1039, 0.2838] | 0.1087 [-0.07861, 0.3013] | -0.587 [-0.7532, -0.4236] | 1.587 [1.392, 1.777] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0 [0, 0.0647] | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) | 0 (ub 0.0561) |
| stall_duration_s_p99 | 0.8376 [0, 4.634] | 1.809 [0.0107, 3.355] | 0.1844 [0, 1.116] | 4.815 [1.313, 10.54] | 11.31 [6.888, 19.53] | 0.9715 (ub 2.518) | -0.6532 (ub 0.5136) | 3.978 (ub 7.861) | 10.47 (ub 16.85) |
| stall_duration_s_max | 4.634 [0.5228, 4.634] | 3.355 [0.1123, 3.355] | 1.116 [0.1035, 1.116] | 10.54 [4.77, 10.54] | 19.53 [10.47, 19.53] | -1.279 (ub 2.518) | -3.518 (ub 0.2788) | 5.902 (ub 9.699) | 14.89 (ub 18.69) |
| startup_time_s_p90 | 0.8595 [0.7193, 1.05] | 1.175 [0.9388, 1.385] | 1.183 [0.9529, 1.384] | 1.101 [1.012, 1.266] | 1.187 [1.092, 1.292] | 0.3155 (ub 0.36) | 0.323 (ub 0.372) | 0.2412 (ub 0.3161) | 0.327 (ub 0.3979) |
| startup_time_s_p99 | 1.67 [1.144, 1.84] | 2.263 [1.56, 3.321] | 2.311 [1.588, 3.326] | 1.844 [1.381, 2.054] | 1.872 [1.54, 2.496] | 0.5927 (ub 1.481) | 0.6411 (ub 1.486) | 0.1739 (ub 0.2904) | 0.2021 (ub 0.6557) |
| startup_time_s_max | 1.84 [1.34, 1.84] | 3.321 [1.974, 3.321] | 3.326 [1.99, 3.326] | 2.054 [1.577, 2.054] | 2.496 [1.855, 2.496] | 1.481 (ub 1.481) | 1.486 (ub 1.486) | 0.214 (ub 0.214) | 0.6557 (ub 0.6557) |

## Gate: FAIL (primary all rejected: False; violations: 20)

12 Holm-rejected primaries; no comparator significantly better after Holm (one-sided, family-wise 0.05) across 72 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails.
- pooled / p1203_o46 / dashjs_throughput: ML advantage -0.132, p 2.4e-27, Holm 1.6e-25
- pooled / p1203_o46 / dashjs_bola: ML advantage -0.126, p 5.5e-21, Holm 3.5e-19
- pooled / delivered_bitrate_kbps / dashjs_throughput: ML advantage -280.8, p 5.7e-24, Holm 3.7e-22
- pooled / delivered_bitrate_kbps / dashjs_bola: ML advantage -243.9, p 9.2e-15, Holm 5.7e-13
- pooled / delivered_bitrate_kbps / fugu: ML advantage -272.3, p 1.6e-16, Holm 1e-14
- pooled / switch_count / dashjs_throughput: ML advantage -0.9478, p 2.3e-07, Holm 1.3e-05
- pooled / switch_count / dashjs_bola: ML advantage -0.8043, p 1.8e-05, Holm 0.00097
- pooled / switch_magnitude_rungs / dashjs_throughput: ML advantage -1.713, p 1.7e-09, Holm 9.8e-08
- pooled / switch_magnitude_rungs / dashjs_bola: ML advantage -1.47, p 3.8e-07, Holm 2.1e-05
- pooled / yin_qoe_vmaf / dashjs_throughput: ML advantage -3.407, p 8.5e-36, Holm 5.8e-34
- pooled / yin_qoe_vmaf / dashjs_bola: ML advantage -3.138, p 1.4e-34, Holm 9.1e-33
- pooled / yin_qoe_vmaf / fugu: ML advantage -1.065, p 0.00029, Holm 0.015
- pooled / worst_segment_vmaf / dashjs_throughput: ML advantage -49.55, p 0, Holm 0
- pooled / worst_segment_vmaf / dashjs_bola: ML advantage -48.3, p 0, Holm 0
- pooled / vmaf_p5 / dashjs_throughput: ML advantage -7.291, p 2.4e-12, Holm 1.4e-10
- pooled / vmaf_p5 / dashjs_bola: ML advantage -6.204, p 3.3e-11, Holm 1.9e-09
- pooled / vmaf_p5 / fugu: ML advantage -7.756, p 4.5e-13, Holm 2.8e-11
- pooled / worst_segment_bitrate_kbps / dashjs_throughput: ML advantage -473.4, p 0, Holm 0
- pooled / worst_segment_bitrate_kbps / dashjs_bola: ML advantage -462.7, p 0, Holm 0
- pooled / worst_switch_step_rungs / robustmpc: ML advantage -0.587, p 1.5e-12, Holm 8.7e-11
(uncorrected one-sided 0.05 cells, descriptive: 21 of 72)

## Worst-case sensitivity (descriptive): 2 of 12 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
