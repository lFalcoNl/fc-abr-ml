# R14 analysis: FAIL (7 of 12 primary tests)

116 windows, 105 recordings (dropped incomplete: 1); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 12, alpha 0.05; analysis14 sha256 2145e356a3c49896.

## Primary (ML advantage: positive = ML better)

| comparator | metric | ML mean | comparator mean | ML advantage | 95% CI | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 1870 | 1764 | 105.2 | [27.85, 181.4] | 0.00350 | 0.02100 | yes |
| dashjs_throughput | rebuffer_ratio | 0.02656 | 0.01002 | -0.01654 | [-0.02079, -0.01242] | 1.00000 | 1.00000 | no |
| dashjs_throughput | vmaf_mean | 86.89 | 86.98 | -0.08623 | [-0.9668, 0.745] | 0.56844 | 1.00000 | no |
| dashjs_bola | yin_qoe_bitrate | 1870 | 1685 | 184.2 | [90.06, 279.8] | 0.00020 | 0.00180 | yes |
| dashjs_bola | rebuffer_ratio | 0.02656 | 0.009099 | -0.01746 | [-0.02142, -0.01359] | 1.00000 | 1.00000 | no |
| dashjs_bola | vmaf_mean | 86.89 | 85.19 | 1.703 | [0.8892, 2.487] | 0.00010 | 0.00120 | yes |
| robustmpc | yin_qoe_bitrate | 1870 | 1535 | 334.7 | [214, 471.1] | 0.00010 | 0.00120 | yes |
| robustmpc | rebuffer_ratio | 0.02656 | 0.03903 | 0.01247 | [0.006005, 0.01932] | 0.00020 | 0.00180 | yes |
| robustmpc | vmaf_mean | 86.89 | 85.46 | 1.431 | [0.4373, 2.435] | 0.00190 | 0.01330 | yes |
| fugu | yin_qoe_bitrate | 1870 | 1785 | 84.36 | [-21.63, 184.1] | 0.05839 | 0.29197 | no |
| fugu | rebuffer_ratio | 0.02656 | 0.06457 | 0.038 | [0.0305, 0.04613] | 0.00010 | 0.00120 | yes |
| fugu | vmaf_mean | 86.89 | 89.3 | -2.41 | [-3.267, -1.618] | 1.00000 | 1.00000 | no |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 1870 [1596, 2157] | 1764 [1505, 2040] | 1685 [1433, 1957] | 1535 [1307, 1769] | 1785 [1479, 2100] | 105.2 [27.85, 181.4] | 184.2 [90.06, 279.8] | 334.7 [214, 471.1] | 84.36 [-21.63, 184.1] |
| rebuffer_ratio (lower better) | 0.02656 [0.02178, 0.03189] | 0.01002 [0.006226, 0.01441] | 0.009099 [0.005664, 0.01314] | 0.03903 [0.0318, 0.04682] | 0.06457 [0.05486, 0.07531] | -0.01654 [-0.02079, -0.01242] | -0.01746 [-0.02142, -0.01359] | 0.01247 [0.006005, 0.01932] | 0.038 [0.0305, 0.04613] |
| vmaf_mean | 86.89 [85.06, 88.58] | 86.98 [84.95, 88.79] | 85.19 [83.16, 87.02] | 85.46 [83.64, 87.06] | 89.3 [87.72, 90.69] | -0.08623 [-0.9668, 0.745] | 1.703 [0.8892, 2.487] | 1.431 [0.4373, 2.435] | -2.41 [-3.267, -1.618] |
| p1203_o46 | 3.05 [2.91, 3.196] | 3.231 [3.075, 3.389] | 3.146 [2.994, 3.303] | 2.871 [2.757, 2.987] | 2.758 [2.601, 2.922] | -0.1813 [-0.2766, -0.08882] | -0.09692 [-0.1976, 0.004344] | 0.1787 [0.08711, 0.2683] | 0.2916 [0.2032, 0.3738] |
| stall_count (lower better) | 2.233 [1.922, 2.584] | 1.224 [0.9035, 1.576] | 0.9741 [0.7478, 1.243] | 2.914 [2.518, 3.306] | 6.371 [5.551, 7.246] | -1.009 [-1.359, -0.6552] | -1.259 [-1.535, -0.9835] | 0.681 [0.2982, 1.051] | 4.138 [3.454, 4.848] |
| stall_duration_s (lower better) | 2.822 [2.287, 3.427] | 1.069 [0.6516, 1.568] | 0.9663 [0.5899, 1.425] | 4.286 [3.42, 5.248] | 7.362 [6.097, 8.836] | -1.753 [-2.217, -1.306] | -1.856 [-2.288, -1.435] | 1.464 [0.699, 2.313] | 4.54 [3.541, 5.666] |
| startup_time_s (lower better) | 1.773 [1.502, 2.093] | 1.684 [1.448, 1.956] | 1.747 [1.483, 2.051] | 1.289 [1.183, 1.402] | 1.323 [1.218, 1.439] | -0.0891 [-0.1927, -0.02254] | -0.0265 [-0.06844, 0.01415] | -0.4843 [-0.7289, -0.2897] | -0.4499 [-0.6939, -0.256] |
| delivered_bitrate_kbps | 2788 [2487, 3100] | 2585 [2298, 2891] | 2478 [2194, 2778] | 2486 [2236, 2742] | 3079 [2782, 3380] | 202.8 [134.4, 269.3] | 310.1 [228.7, 392.3] | 302.6 [178.5, 449.3] | -290.8 [-371.6, -217] |
| switch_count (lower better) | 16.28 [14.88, 17.58] | 17.02 [15.25, 18.74] | 18.09 [16.14, 20.02] | 20.19 [18.86, 21.43] | 20.91 [19.44, 22.3] | 0.7414 [-0.8126, 2.261] | 1.81 [0.04274, 3.653] | 3.914 [2.783, 5.034] | 4.638 [3.588, 5.693] |
| switch_magnitude_rungs (lower better) | 25.04 [22.82, 27.24] | 25.83 [22.76, 28.94] | 25.67 [22.76, 28.65] | 25.52 [23.85, 27.14] | 27.4 [25.62, 29.08] | 0.7845 [-1.948, 3.566] | 0.6293 [-2.034, 3.305] | 0.4741 [-1.703, 2.6] | 2.353 [0.2631, 4.328] |
| switch_magnitude_kbps (lower better) | 2.207e+04 [1.971e+04, 2.449e+04] | 2.278e+04 [1.958e+04, 2.598e+04] | 2.065e+04 [1.804e+04, 2.334e+04] | 2.185e+04 [1.954e+04, 2.417e+04] | 2.536e+04 [2.296e+04, 2.773e+04] | 705 [-1929, 3387] | -1420 [-3797, 905.7] | -223.8 [-2233, 1771] | 3283 [1518, 4916] |
| yin_qoe_vmaf | 73.56 [70.3, 76.48] | 77.34 [74.1, 80.21] | 74.88 [71.66, 77.79] | 69.81 [66.53, 72.8] | 67.98 [63.36, 72] | -3.788 [-5.252, -2.4] | -1.326 [-2.697, 0.01407] | 3.75 [1.693, 5.775] | 5.572 [3.39, 7.856] |
| worst_stall_s (lower better) | 1.822 [1.49, 2.183] | 0.6433 [0.4149, 0.8994] | 0.6952 [0.45, 0.9711] | 2.695 [2, 3.479] | 2.861 [2.303, 3.546] | -1.179 [-1.485, -0.8894] | -1.127 [-1.435, -0.8381] | 0.8734 [0.2621, 1.557] | 1.039 [0.549, 1.608] |
| worst_segment_vmaf | 47.15 [43.6, 50.62] | 52.85 [49.31, 56.24] | 41.39 [37.49, 45.18] | 16.01 [15.83, 16.17] | 16.09 [15.94, 16.21] | -5.702 [-9.292, -2.297] | 5.765 [2.272, 9.338] | 31.14 [27.61, 34.56] | 31.06 [27.54, 34.49] |
| vmaf_p5 | 63.16 [58.72, 67.66] | 68.56 [64.71, 72.23] | 58.57 [54.25, 62.78] | 57.85 [54.14, 61.34] | 76.3 [72.84, 79.57] | -5.403 [-9.572, -1.357] | 4.585 [0.7203, 8.427] | 5.303 [0.7157, 9.96] | -13.15 [-17.3, -9.118] |
| worst_segment_bitrate_kbps | 345.7 [303.7, 388.1] | 389.9 [350.1, 429.2] | 280.4 [240.7, 320.9] | 110.8 [108.2, 113.1] | 113.9 [111.9, 115.4] | -44.29 [-88.21, -3.767] | 65.28 [23.42, 105.8] | 234.9 [193.5, 276.6] | 231.8 [190.1, 273.8] |
| worst_switch_step_rungs (lower better) | 3.802 [3.473, 4.144] | 3.026 [2.822, 3.237] | 3.103 [2.86, 3.354] | 2.741 [2.487, 3.016] | 3.216 [2.975, 3.47] | -0.7759 [-1.059, -0.5086] | -0.6983 [-0.9912, -0.4182] | -1.06 [-1.425, -0.7094] | -0.5862 [-0.9167, -0.2613] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 6.226 [5.081, 7.416] | 3.806 [1.594, 5.867] | 3.591 [1.478, 4.488] | 8.671 [6.696, 13.18] | 14.85 [11.55, 20.56] | -2.42 (ub -0.6404) | -2.635 (ub -1.734) | 2.445 (ub 5.158) | 8.628 (ub 12.17) |
| stall_duration_s_p99 | 13.09 [9.857, 19.06] | 10.69 [5.918, 18.02] | 9.257 [5.659, 17.73] | 28.88 [13.29, 31.29] | 32.11 [22.16, 53.3] | -2.397 (ub -1.049) | -3.833 (ub -1.337) | 15.79 (ub 19.05) | 19.02 (ub 34.23) |
| stall_duration_s_max | 19.06 [12.23, 19.06] | 18.02 [7.589, 18.02] | 17.73 [6.58, 17.73] | 31.29 [15.85, 31.29] | 53.3 [29.54, 53.3] | -1.049 (ub -1.049) | -1.337 (ub -1.337) | 12.22 (ub 18.25) | 34.23 (ub 34.23) |
| startup_time_s_p90 | 3.009 [2.304, 4.781] | 2.888 [2.276, 3.82] | 2.945 [2.283, 4.018] | 1.879 [1.702, 2.152] | 1.973 [1.727, 2.134] | -0.1217 (ub 0.0293) | -0.0646 (ub 0.0208) | -1.13 (ub -0.5384) | -1.036 (ub -0.4667) |
| startup_time_s_p99 | 10.43 [4.819, 11.63] | 6.636 [4.653, 10.79] | 9.918 [4.654, 10.9] | 3.539 [2.218, 4.451] | 3.693 [2.18, 4.488] | -3.797 (ub 0.0698) | -0.5147 (ub 1.344) | -6.894 (ub -1.997) | -6.739 (ub -1.842) |
| startup_time_s_max | 11.63 [5.536, 11.63] | 10.79 [5.565, 10.79] | 10.9 [5.942, 10.9] | 4.451 [2.597, 4.451] | 4.488 [2.684, 4.488] | -0.8344 (ub 0.0698) | -0.723 (ub 1.344) | -7.176 (ub -2.116) | -7.139 (ub -2.078) |

## Gate: FAIL (primary all rejected: False; violations: 17)

12 Holm-rejected primaries; no comparator significantly better after Holm (one-sided, family-wise 0.05) across 72 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails.
- pooled / p1203_o46 / dashjs_throughput: ML advantage -0.1813, p 8.6e-05, Holm 0.005
- pooled / stall_count / dashjs_throughput: ML advantage -1.009, p 1.2e-08, Holm 7.5e-07
- pooled / stall_count / dashjs_bola: ML advantage -1.259, p 8.1e-20, Holm 5.8e-18
- pooled / stall_duration_s / dashjs_throughput: ML advantage -1.753, p 2.7e-14, Holm 1.9e-12
- pooled / stall_duration_s / dashjs_bola: ML advantage -1.856, p 4.9e-18, Holm 3.5e-16
- pooled / startup_time_s / robustmpc: ML advantage -0.4843, p 1.1e-05, Holm 0.00065
- pooled / startup_time_s / fugu: ML advantage -0.4499, p 3.6e-05, Holm 0.0021
- pooled / delivered_bitrate_kbps / fugu: ML advantage -290.8, p 8e-14, Holm 5.4e-12
- pooled / yin_qoe_vmaf / dashjs_throughput: ML advantage -3.788, p 1.1e-07, Holm 7e-06
- pooled / worst_stall_s / dashjs_throughput: ML advantage -1.179, p 3.8e-15, Holm 2.7e-13
- pooled / worst_stall_s / dashjs_bola: ML advantage -1.127, p 5.4e-14, Holm 3.7e-12
- pooled / worst_segment_vmaf / dashjs_throughput: ML advantage -5.702, p 0.00075, Holm 0.042
- pooled / vmaf_p5 / fugu: ML advantage -13.15, p 1.5e-10, Holm 9.6e-09
- pooled / worst_switch_step_rungs / dashjs_throughput: ML advantage -0.7759, p 1.6e-08, Holm 1e-06
- pooled / worst_switch_step_rungs / dashjs_bola: ML advantage -0.6983, p 6.4e-07, Holm 3.9e-05
- pooled / worst_switch_step_rungs / robustmpc: ML advantage -1.06, p 2.9e-09, Holm 1.9e-07
- pooled / worst_switch_step_rungs / fugu: ML advantage -0.5862, p 0.00023, Holm 0.013
(uncorrected one-sided 0.05 cells, descriptive: 30 of 72)

## Worst-case sensitivity (descriptive): 7 of 12 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)

## Dropped windows: 1

```
{"fugu": {"missing_arm": 1}}
```
