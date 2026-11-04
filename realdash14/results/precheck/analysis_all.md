# R14 analysis: FAIL (8 of 12 primary tests)

235 windows, 221 recordings (dropped incomplete: 1); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 12, alpha 0.05; analysis14 sha256 2145e356a3c49896.

## Primary (ML advantage: positive = ML better)

| comparator | metric | ML mean | comparator mean | ML advantage | 95% CI | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 3417 | 3359 | 58.83 | [16.36, 101] | 0.00210 | 0.01050 | yes |
| dashjs_throughput | rebuffer_ratio | 0.01353 | 0.005293 | -0.008241 | [-0.01069, -0.005868] | 1.00000 | 1.00000 | no |
| dashjs_throughput | vmaf_mean | 92.09 | 92.16 | -0.07816 | [-0.5161, 0.3471] | 0.62454 | 1.00000 | no |
| dashjs_bola | yin_qoe_bitrate | 3417 | 3329 | 88.31 | [34.93, 143.9] | 0.00090 | 0.00540 | yes |
| dashjs_bola | rebuffer_ratio | 0.01353 | 0.004509 | -0.009025 | [-0.01135, -0.006731] | 1.00000 | 1.00000 | no |
| dashjs_bola | vmaf_mean | 92.09 | 91.3 | 0.7849 | [0.3453, 1.23] | 0.00010 | 0.00120 | yes |
| robustmpc | yin_qoe_bitrate | 3417 | 3069 | 348.1 | [278.9, 422.9] | 0.00010 | 0.00120 | yes |
| robustmpc | rebuffer_ratio | 0.01353 | 0.01937 | 0.005838 | [0.002455, 0.009491] | 0.00010 | 0.00120 | yes |
| robustmpc | vmaf_mean | 92.09 | 90.47 | 1.615 | [1.096, 2.144] | 0.00010 | 0.00120 | yes |
| fugu | yin_qoe_bitrate | 3417 | 3309 | 108.8 | [52.06, 161.9] | 0.00010 | 0.00120 | yes |
| fugu | rebuffer_ratio | 0.01353 | 0.0324 | 0.01887 | [0.01427, 0.02375] | 0.00010 | 0.00120 | yes |
| fugu | vmaf_mean | 92.09 | 92.83 | -0.7432 | [-1.227, -0.278] | 0.99930 | 1.00000 | no |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3417 [3166, 3669] | 3359 [3105, 3611] | 3329 [3077, 3583] | 3069 [2834, 3307] | 3309 [3049, 3567] | 58.83 [16.36, 101] | 88.31 [34.93, 143.9] | 348.1 [278.9, 422.9] | 108.8 [52.06, 161.9] |
| rebuffer_ratio (lower better) | 0.01353 [0.01056, 0.01666] | 0.005293 [0.003292, 0.007588] | 0.004509 [0.002765, 0.006586] | 0.01937 [0.01484, 0.0241] | 0.0324 [0.02592, 0.03932] | -0.008241 [-0.01069, -0.005868] | -0.009025 [-0.01135, -0.006731] | 0.005838 [0.002455, 0.009491] | 0.01887 [0.01427, 0.02375] |
| vmaf_mean | 92.09 [90.9, 93.19] | 92.16 [90.92, 93.3] | 91.3 [90, 92.53] | 90.47 [89.33, 91.52] | 92.83 [91.88, 93.66] | -0.07816 [-0.5161, 0.3471] | 0.7849 [0.3453, 1.23] | 1.615 [1.096, 2.144] | -0.7432 [-1.227, -0.278] |
| p1203_o46 | 3.743 [3.622, 3.865] | 3.823 [3.708, 3.936] | 3.812 [3.696, 3.927] | 3.591 [3.478, 3.707] | 3.557 [3.42, 3.695] | -0.07962 [-0.1399, -0.01801] | -0.06814 [-0.1272, -0.008892] | 0.1522 [0.09813, 0.2058] | 0.1865 [0.1294, 0.242] |
| stall_count (lower better) | 1.277 [1.009, 1.565] | 0.7915 [0.5721, 1.039] | 0.5149 [0.387, 0.6624] | 1.511 [1.235, 1.799] | 3.366 [2.768, 3.987] | -0.4851 [-0.781, -0.1907] | -0.7617 [-1.008, -0.5431] | 0.234 [-0.008975, 0.4689] | 2.089 [1.603, 2.587] |
| stall_duration_s (lower better) | 1.437 [1.111, 1.785] | 0.5638 [0.3433, 0.8194] | 0.4787 [0.2866, 0.7134] | 2.127 [1.598, 2.691] | 3.69 [2.89, 4.58] | -0.8731 [-1.139, -0.6169] | -0.9582 [-1.21, -0.7128] | 0.6899 [0.2914, 1.134] | 2.253 [1.657, 2.905] |
| startup_time_s (lower better) | 1.22 [1.065, 1.395] | 1.166 [1.029, 1.319] | 1.195 [1.044, 1.365] | 1.011 [0.945, 1.081] | 1.058 [0.9931, 1.127] | -0.05433 [-0.1047, -0.02079] | -0.02471 [-0.04584, -0.004859] | -0.2087 [-0.3354, -0.1041] | -0.1622 [-0.2889, -0.05691] |
| delivered_bitrate_kbps | 4339 [4080, 4598] | 4234 [3965, 4502] | 4187 [3916, 4456] | 4042 [3799, 4289] | 4463 [4222, 4702] | 104.7 [66.96, 142.4] | 151.7 [101.7, 202.5] | 297 [225.1, 377.1] | -124.4 [-172.1, -79.23] |
| switch_count (lower better) | 8.715 [7.5, 9.913] | 9.2 [7.851, 10.6] | 9.702 [8.256, 11.2] | 13.63 [12.5, 14.73] | 13.05 [11.77, 14.33] | 0.4851 [-0.2845, 1.254] | 0.9872 [0.09828, 1.906] | 4.915 [4.33, 5.507] | 4.336 [3.814, 4.875] |
| switch_magnitude_rungs (lower better) | 15.15 [13.4, 16.88] | 15.71 [13.7, 17.83] | 15.52 [13.6, 17.54] | 18.69 [17.43, 19.94] | 19.12 [17.7, 20.52] | 0.5574 [-0.8194, 1.988] | 0.3702 [-0.9483, 1.762] | 3.536 [2.323, 4.75] | 3.97 [2.899, 5.026] |
| switch_magnitude_kbps (lower better) | 1.379e+04 [1.212e+04, 1.543e+04] | 1.442e+04 [1.253e+04, 1.646e+04] | 1.323e+04 [1.163e+04, 1.491e+04] | 1.718e+04 [1.587e+04, 1.855e+04] | 1.856e+04 [1.707e+04, 2.006e+04] | 629.4 [-692, 1991] | -562.4 [-1781, 614.2] | 3394 [2232, 4544] | 4768 [3859, 5618] |
| yin_qoe_vmaf | 83.91 [81.77, 85.92] | 85.86 [83.84, 87.69] | 84.74 [82.65, 86.68] | 80.63 [78.41, 82.73] | 80.15 [77.27, 82.75] | -1.954 [-2.736, -1.202] | -0.8308 [-1.533, -0.1127] | 3.281 [2.245, 4.354] | 3.757 [2.605, 4.947] |
| worst_stall_s (lower better) | 0.9166 [0.7147, 1.135] | 0.3284 [0.2106, 0.4654] | 0.3448 [0.2185, 0.4886] | 1.336 [0.9512, 1.774] | 1.436 [1.098, 1.827] | -0.5881 [-0.7614, -0.4234] | -0.5718 [-0.7441, -0.4079] | 0.4192 [0.1092, 0.7692] | 0.5191 [0.2635, 0.8242] |
| worst_segment_vmaf | 56.39 [54.16, 58.56] | 59.67 [57.65, 61.56] | 53.82 [51.27, 56.28] | 16.11 [16.02, 16.19] | 16.15 [16.07, 16.21] | -3.284 [-5.142, -1.441] | 2.568 [0.6612, 4.575] | 40.28 [38.05, 42.44] | 40.24 [38.03, 42.4] |
| vmaf_p5 | 78.82 [75.68, 81.92] | 81.63 [78.96, 84.18] | 76.72 [73.48, 79.88] | 73.63 [70.71, 76.52] | 85.88 [83.67, 87.92] | -2.81 [-4.967, -0.6659] | 2.092 [-0.01909, 4.22] | 5.186 [2.542, 7.856] | -7.064 [-9.361, -4.779] |
| worst_segment_bitrate_kbps | 469.3 [442.4, 496.3] | 495.3 [470.1, 519.2] | 439.7 [410.5, 468.5] | 113.5 [112.2, 114.7] | 115.2 [114.2, 116.1] | -25.98 [-48.07, -3.783] | 29.59 [7.274, 52.31] | 355.8 [329.2, 382.4] | 354.1 [327.4, 381] |
| worst_switch_step_rungs (lower better) | 4.336 [4.143, 4.527] | 3.911 [3.739, 4.081] | 3.945 [3.763, 4.126] | 3.379 [3.174, 3.59] | 4.809 [4.547, 5.083] | -0.4255 [-0.5851, -0.272] | -0.3915 [-0.5603, -0.2247] | -0.9574 [-1.187, -0.7231] | 0.4723 [0.2275, 0.7174] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 4.58 [3.64, 5.635] | 1.413 [0.7866, 2.076] | 1.017 [0.6159, 2.028] | 6.339 [5.381, 7.159] | 10.29 [7.796, 12.74] | -3.167 (ub -2.356) | -3.563 (ub -2.653) | 1.76 (ub 2.744) | 5.714 (ub 7.623) |
| stall_duration_s_p99 | 13.03 [7.26, 19.06] | 8.729 [5.361, 18.02] | 7.144 [4.232, 17.73] | 22.15 [11.43, 31.29] | 30.57 [18.39, 53.3] | -4.302 (ub 0.1731) | -5.887 (ub -1.337) | 9.115 (ub 18.74) | 17.54 (ub 34.23) |
| stall_duration_s_max | 19.06 [12.23, 19.06] | 18.02 [7.589, 18.02] | 17.73 [6.58, 17.73] | 31.29 [15.85, 31.29] | 53.3 [29.54, 53.3] | -1.049 (ub -1.049) | -1.337 (ub -1.337) | 12.22 (ub 18.25) | 34.23 (ub 34.23) |
| startup_time_s_p90 | 2.17 [1.74, 2.511] | 2.168 [1.725, 2.515] | 2.182 [1.721, 2.507] | 1.62 [1.447, 1.811] | 1.67 [1.497, 1.909] | -0.0018 (ub 0.0157) | 0.0122 (ub 0.0122) | -0.55 (ub -0.2671) | -0.4993 (ub -0.2491) |
| startup_time_s_p99 | 6.566 [4.643, 11.63] | 5.705 [3.812, 10.79] | 7.911 [4.018, 10.9] | 2.932 [2.151, 4.451] | 3.013 [2.132, 4.488] | -0.861 (ub 0.0698) | 1.344 (ub 1.344) | -3.634 (ub -1.997) | -3.553 (ub -1.842) |
| startup_time_s_max | 11.63 [5.536, 11.63] | 10.79 [5.565, 10.79] | 10.9 [5.942, 10.9] | 4.451 [2.597, 4.451] | 4.488 [2.684, 4.488] | -0.8344 (ub 0.0698) | -0.723 (ub 1.344) | -7.176 (ub -2.116) | -7.139 (ub -2.078) |

## Gate: FAIL (primary all rejected: False; violations: 19)

12 Holm-rejected primaries; no comparator significantly better after Holm (one-sided, family-wise 0.05) across 72 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails.
- pooled / stall_count / dashjs_throughput: ML advantage -0.4851, p 0.00057, Holm 0.031
- pooled / stall_count / dashjs_bola: ML advantage -0.7617, p 5.8e-11, Holm 3.7e-09
- pooled / stall_duration_s / dashjs_throughput: ML advantage -0.8731, p 3.2e-11, Holm 2.1e-09
- pooled / stall_duration_s / dashjs_bola: ML advantage -0.9582, p 1.4e-14, Holm 1e-12
- pooled / startup_time_s / robustmpc: ML advantage -0.2087, p 0.0002, Holm 0.012
- pooled / delivered_bitrate_kbps / fugu: ML advantage -124.4, p 1e-07, Holm 6.5e-06
- pooled / yin_qoe_vmaf / dashjs_throughput: ML advantage -1.954, p 3.2e-07, Holm 1.9e-05
- pooled / worst_stall_s / dashjs_throughput: ML advantage -0.5881, p 4.9e-12, Holm 3.4e-10
- pooled / worst_stall_s / dashjs_bola: ML advantage -0.5718, p 8.9e-12, Holm 6.1e-10
- pooled / worst_segment_vmaf / dashjs_throughput: ML advantage -3.284, p 0.00026, Holm 0.015
- pooled / vmaf_p5 / fugu: ML advantage -7.064, p 6.3e-10, Holm 4e-08
- pooled / worst_switch_step_rungs / dashjs_throughput: ML advantage -0.4255, p 3.8e-08, Holm 2.4e-06
- pooled / worst_switch_step_rungs / dashjs_bola: ML advantage -0.3915, p 2e-06, Holm 0.00012
- pooled / worst_switch_step_rungs / robustmpc: ML advantage -0.9574, p 3.3e-16, Holm 2.4e-14
- tail / stall_duration_s_p90 / dashjs_throughput: ML advantage -3.167, p 5.1e-11, Holm 3.3e-09
- tail / stall_duration_s_p90 / dashjs_bola: ML advantage -3.563, p 1.4e-14, Holm 1e-12
- tail / stall_duration_s_p99 / dashjs_bola: ML advantage -5.887, p 0.00047, Holm 0.026
- tail / startup_time_s_p90 / robustmpc: ML advantage -0.55, p 9.7e-05, Holm 0.0057
- tail / startup_time_s_p90 / fugu: ML advantage -0.4993, p 0.00023, Holm 0.013
(uncorrected one-sided 0.05 cells, descriptive: 28 of 72)

## Worst-case sensitivity (descriptive): 8 of 12 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)

## Dropped windows: 1

```
{"fugu": {"missing_arm": 1}}
```
