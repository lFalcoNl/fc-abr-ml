# R14 analysis: FAIL (1 of 12 primary tests)

103 windows, 103 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 12, alpha 0.05; analysis14 sha256 2145e356a3c49896.

## Primary (ML advantage: positive = ML better)

| comparator | metric | ML mean | comparator mean | ML advantage | 95% CI | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 4727 | 4955 | -227.7 | [-310.1, -159.5] | 1.00000 | 1.00000 | no |
| dashjs_throughput | rebuffer_ratio | 9.993e-05 | 0.0001902 | 9.029e-05 | [0, 0.00027] | 0.13179 | 1.00000 | no |
| dashjs_throughput | vmaf_mean | 95.08 | 97.32 | -2.232 | [-2.774, -1.777] | 1.00000 | 1.00000 | no |
| dashjs_bola | yin_qoe_bitrate | 4727 | 4936 | -208.4 | [-291.4, -144.1] | 1.00000 | 1.00000 | no |
| dashjs_bola | rebuffer_ratio | 9.993e-05 | 5.29e-05 | -4.703e-05 | [-0.0001411, 0] | 1.00000 | 1.00000 | no |
| dashjs_bola | vmaf_mean | 95.08 | 97.16 | -2.081 | [-2.6, -1.666] | 1.00000 | 1.00000 | no |
| robustmpc | yin_qoe_bitrate | 4727 | 4561 | 166.9 | [67.46, 262.4] | 0.00080 | 0.00960 | yes |
| robustmpc | rebuffer_ratio | 9.993e-05 | 0.0001092 | 9.294e-06 | [-0.0002998, 0.0003277] | 0.48035 | 1.00000 | no |
| robustmpc | vmaf_mean | 95.08 | 95.12 | -0.03546 | [-0.5038, 0.3654] | 0.55074 | 1.00000 | no |
| fugu | yin_qoe_bitrate | 4727 | 4851 | -124 | [-226.3, -41.15] | 0.99970 | 1.00000 | no |
| fugu | rebuffer_ratio | 9.993e-05 | 0.001146 | 0.001046 | [0, 0.002744] | 0.04400 | 0.48395 | no |
| fugu | vmaf_mean | 95.08 | 96.45 | -1.37 | [-1.962, -0.882] | 1.00000 | 1.00000 | no |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4727 [4587, 4845] | 4955 [4855, 5026] | 4936 [4829, 5012] | 4561 [4443, 4657] | 4851 [4764, 4903] | -227.7 [-310.1, -159.5] | -208.4 [-291.4, -144.1] | 166.9 [67.46, 262.4] | -124 [-226.3, -41.15] |
| rebuffer_ratio (lower better) | 9.993e-05 [0, 0.0002998] | 0.0001902 [0, 0.0005698] | 5.29e-05 [0, 0.0001587] | 0.0001092 [0, 0.0003277] | 0.001146 [0, 0.003063] | 9.029e-05 [0, 0.00027] | -4.703e-05 [-0.0001411, 0] | 9.294e-06 [-0.0002998, 0.0003277] | 0.001046 [0, 0.002744] |
| vmaf_mean | 95.08 [94.42, 95.63] | 97.32 [97.1, 97.45] | 97.16 [96.82, 97.41] | 95.12 [94.58, 95.52] | 96.45 [96.33, 96.53] | -2.232 [-2.774, -1.777] | -2.081 [-2.6, -1.666] | -0.03546 [-0.5038, 0.3654] | -1.37 [-1.962, -0.882] |
| p1203_o46 | 4.341 [4.285, 4.387] | 4.477 [4.434, 4.503] | 4.47 [4.426, 4.5] | 4.31 [4.261, 4.351] | 4.406 [4.345, 4.448] | -0.1356 [-0.1732, -0.1046] | -0.1289 [-0.1654, -0.1001] | 0.03144 [-0.00911, 0.07241] | -0.06506 [-0.1107, -0.01946] |
| stall_count (lower better) | 0.009709 [0, 0.02913] | 0.01942 [0, 0.04854] | 0.009709 [0, 0.02913] | 0.02913 [0, 0.08738] | 0.2233 [0, 0.5728] | 0.009709 [0, 0.02913] | 0 [0, 0] | 0.01942 [-0.02913, 0.08738] | 0.2136 [0, 0.5437] |
| stall_duration_s (lower better) | 0.008132 [0, 0.0244] | 0.02051 [0, 0.06142] | 0.005269 [0, 0.01581] | 0.01045 [0, 0.03135] | 0.1502 [0, 0.4021] | 0.01238 [0, 0.03702] | -0.002863 [-0.008589, 0] | 0.002317 [-0.0244, 0.03135] | 0.1421 [0, 0.3753] |
| startup_time_s (lower better) | 0.516 [0.4701, 0.5646] | 0.6503 [0.5855, 0.7182] | 0.6521 [0.5871, 0.7211] | 0.7299 [0.682, 0.7798] | 0.7549 [0.7083, 0.8037] | 0.1343 [0.1153, 0.154] | 0.1361 [0.1166, 0.1567] | 0.2139 [0.1974, 0.2332] | 0.2389 [0.2267, 0.2533] |
| delivered_bitrate_kbps | 5619 [5473, 5740] | 5907 [5807, 5977] | 5886 [5777, 5961] | 5544 [5416, 5646] | 5883 [5808, 5927] | -288.3 [-376, -216.2] | -266.9 [-355.5, -197.6] | 74.89 [-19.62, 169.1] | -264.5 [-373.7, -175.7] |
| switch_count (lower better) | 2.961 [2.515, 3.466] | 1.689 [1.194, 2.32] | 1.854 [1.35, 2.505] | 7.485 [7.049, 8.01] | 5.825 [5.301, 6.583] | -1.272 [-1.66, -0.835] | -1.107 [-1.447, -0.7282] | 4.524 [3.903, 5.165] | 2.864 [2.379, 3.476] |
| switch_magnitude_rungs (lower better) | 7.854 [7.272, 8.553] | 5.796 [5.165, 6.592] | 6.078 [5.369, 6.951] | 12.24 [11.51, 13.08] | 11.54 [11, 12.34] | -2.058 [-2.689, -1.417] | -1.777 [-2.359, -1.175] | 4.388 [3.33, 5.456] | 3.689 [2.903, 4.573] |
| switch_magnitude_kbps (lower better) | 6546 [6082, 7100] | 6151 [5477, 7040] | 6399 [5686, 7256] | 1.312e+04 [1.226e+04, 1.409e+04] | 1.253e+04 [1.186e+04, 1.361e+04] | -394.8 [-1061, 387.3] | -147.2 [-716.5, 508.8] | 6570 [5469, 7722] | 5980 [5146, 7137] |
| yin_qoe_vmaf | 91.3 [90.33, 92.13] | 94.66 [94.21, 94.97] | 94.44 [93.85, 94.89] | 90.91 [90.15, 91.52] | 92.68 [92.06, 93.06] | -3.356 [-4.056, -2.781] | -3.14 [-3.82, -2.597] | 0.3942 [-0.2874, 0.998] | -1.376 [-2.139, -0.7675] |
| worst_stall_s (lower better) | 0.008132 [0, 0.0244] | 0.02051 [0, 0.06142] | 0.005269 [0, 0.01581] | 0.004713 [0, 0.01414] | 0.04149 [0, 0.1038] | 0.01238 [0, 0.03702] | -0.002863 [-0.008589, 0] | -0.003419 [-0.0244, 0.01414] | 0.03336 [0, 0.08078] |
| worst_segment_vmaf | 16.21 [16.21, 16.21] | 66.52 [66.4, 66.57] | 65.36 [63.76, 66.57] | 16.16 [16.08, 16.21] | 16.21 [16.21, 16.21] | -50.31 [-50.37, -50.19] | -49.15 [-50.37, -47.55] | 0.04397 [0, 0.1319] | 0 [0, 0] |
| vmaf_p5 | 87.96 [84.49, 90.96] | 95.05 [94.32, 95.56] | 93.88 [91.99, 95.39] | 88.85 [86.47, 90.88] | 95.16 [94.77, 95.42] | -7.087 [-10.24, -4.423] | -5.92 [-8.955, -3.23] | -0.8912 [-3.189, 1.173] | -7.203 [-10.52, -4.389] |
| worst_segment_bitrate_kbps | 116.3 [116.2, 116.4] | 600 [594.9, 602.6] | 588.6 [570.2, 602.6] | 116 [115.2, 116.4] | 116.4 [116.4, 116.4] | -483.7 [-486.5, -478.4] | -472.2 [-486.3, -453.9] | 0.3219 [-0.2331, 1.221] | -0.08513 [-0.248, 0] |
| worst_switch_step_rungs (lower better) | 4.65 [4.34, 4.971] | 4.777 [4.641, 4.883] | 4.825 [4.689, 4.942] | 4.01 [3.67, 4.369] | 6.243 [5.981, 6.485] | 0.1262 [-0.1845, 0.4272] | 0.1748 [-0.1359, 0.4757] | -0.6408 [-0.9126, -0.3978] | 1.592 [1.252, 1.893] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) |
| stall_duration_s_p99 | 0 [0, 0.8376] | 0.0107 [0, 2.102] | 0 [0, 0.5427] | 0 [0, 1.076] | 4.75 [0, 10.47] | 0.0107 (ub 1.264) | 0 (ub 0) | 0 (ub 1.076) | 4.75 (ub 9.634) |
| stall_duration_s_max | 0.8376 [0, 0.8376] | 2.102 [0, 2.102] | 0.5427 [0, 0.5427] | 1.076 [0, 1.076] | 10.47 [0, 10.47] | 1.264 (ub 1.264) | -0.2949 (ub 0) | 0.2387 (ub 1.076) | 9.634 (ub 9.634) |
| startup_time_s_p90 | 0.8224 [0.6568, 0.9956] | 1.062 [0.8408, 1.306] | 1.066 [0.8335, 1.29] | 1.05 [0.9391, 1.26] | 1.092 [0.9434, 1.23] | 0.2392 (ub 0.2978) | 0.2433 (ub 0.3199) | 0.2278 (ub 0.3393) | 0.2697 (ub 0.3848) |
| startup_time_s_p99 | 1.144 [0.9956, 1.67] | 1.517 [1.306, 2.263] | 1.539 [1.29, 2.311] | 1.356 [1.26, 1.875] | 1.391 [1.23, 1.855] | 0.3729 (ub 0.5927) | 0.3951 (ub 0.6411) | 0.2123 (ub 0.2123) | 0.2464 (ub 0.2464) |
| startup_time_s_max | 1.67 [1.087, 1.67] | 2.263 [1.466, 2.263] | 2.311 [1.468, 2.311] | 1.875 [1.28, 1.875] | 1.855 [1.309, 1.855] | 0.5927 (ub 0.5927) | 0.6411 (ub 0.6411) | 0.2057 (ub 0.2123) | 0.1853 (ub 0.2464) |

## Gate: FAIL (primary all rejected: False; violations: 20)

12 Holm-rejected primaries; no comparator significantly better after Holm (one-sided, family-wise 0.05) across 72 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails.
- pooled / p1203_o46 / dashjs_throughput: ML advantage -0.1356, p 6.2e-15, Holm 4.1e-13
- pooled / p1203_o46 / dashjs_bola: ML advantage -0.1289, p 1.8e-14, Holm 1.2e-12
- pooled / delivered_bitrate_kbps / dashjs_throughput: ML advantage -288.3, p 1.3e-12, Holm 8.1e-11
- pooled / delivered_bitrate_kbps / dashjs_bola: ML advantage -266.9, p 3e-11, Holm 1.9e-09
- pooled / delivered_bitrate_kbps / fugu: ML advantage -264.5, p 8.8e-08, Holm 5.1e-06
- pooled / switch_count / dashjs_throughput: ML advantage -1.272, p 7e-10, Holm 4.2e-08
- pooled / switch_count / dashjs_bola: ML advantage -1.107, p 9e-10, Holm 5.4e-08
- pooled / switch_magnitude_rungs / dashjs_throughput: ML advantage -2.058, p 1.2e-10, Holm 7.5e-09
- pooled / switch_magnitude_rungs / dashjs_bola: ML advantage -1.777, p 1.7e-09, Holm 9.9e-08
- pooled / yin_qoe_vmaf / dashjs_throughput: ML advantage -3.356, p 1.4e-24, Holm 9.3e-23
- pooled / yin_qoe_vmaf / dashjs_bola: ML advantage -3.14, p 9.3e-24, Holm 6.2e-22
- pooled / yin_qoe_vmaf / fugu: ML advantage -1.376, p 4.8e-05, Holm 0.0025
- pooled / worst_segment_vmaf / dashjs_throughput: ML advantage -50.31, p 0, Holm 0
- pooled / worst_segment_vmaf / dashjs_bola: ML advantage -49.15, p 0, Holm 0
- pooled / vmaf_p5 / dashjs_throughput: ML advantage -7.087, p 9.9e-07, Holm 5.5e-05
- pooled / vmaf_p5 / dashjs_bola: ML advantage -5.92, p 2.8e-05, Holm 0.0015
- pooled / vmaf_p5 / fugu: ML advantage -7.203, p 2.8e-06, Holm 0.00015
- pooled / worst_segment_bitrate_kbps / dashjs_throughput: ML advantage -483.7, p 0, Holm 0
- pooled / worst_segment_bitrate_kbps / dashjs_bola: ML advantage -472.2, p 0, Holm 0
- pooled / worst_switch_step_rungs / robustmpc: ML advantage -0.6408, p 8.5e-07, Holm 4.8e-05
(uncorrected one-sided 0.05 cells, descriptive: 21 of 72)

## Worst-case sensitivity (descriptive): 1 of 12 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
