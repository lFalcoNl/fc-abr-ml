# R14 analysis: FAIL (6 of 12 primary tests)

116 windows, 105 recordings (dropped incomplete: 1); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 12, alpha 0.05; analysis14 sha256 2145e356a3c49896.

## Primary (ML advantage: positive = ML better)

| comparator | metric | ML mean | comparator mean | ML advantage | 95% CI | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | 1816 | 1746 | 70.05 | [-6.329, 147.1] | 0.03680 | 0.22078 | no |
| dashjs_throughput | rebuffer_ratio | 0.02656 | 0.01002 | -0.01654 | [-0.02079, -0.01242] | 1.00000 | 1.00000 | no |
| dashjs_throughput | vmaf_mean | 86.46 | 86.81 | -0.3511 | [-1.254, 0.522] | 0.77282 | 1.00000 | no |
| dashjs_bola | yin_qoe_bitrate | 1816 | 1673 | 143.5 | [49.84, 238.9] | 0.00140 | 0.01120 | yes |
| dashjs_bola | rebuffer_ratio | 0.02656 | 0.009099 | -0.01746 | [-0.02142, -0.01359] | 1.00000 | 1.00000 | no |
| dashjs_bola | vmaf_mean | 86.46 | 85 | 1.465 | [0.609, 2.291] | 0.00050 | 0.00450 | yes |
| robustmpc | yin_qoe_bitrate | 1816 | 1465 | 351 | [227, 487] | 0.00010 | 0.00120 | yes |
| robustmpc | rebuffer_ratio | 0.02656 | 0.03903 | 0.01247 | [0.006005, 0.01932] | 0.00020 | 0.00200 | yes |
| robustmpc | vmaf_mean | 86.46 | 85.08 | 1.38 | [0.3434, 2.442] | 0.00450 | 0.03150 | yes |
| fugu | yin_qoe_bitrate | 1816 | 1728 | 88.47 | [-20.29, 189.7] | 0.05229 | 0.26147 | no |
| fugu | rebuffer_ratio | 0.02656 | 0.06457 | 0.038 | [0.0305, 0.04613] | 0.00010 | 0.00120 | yes |
| fugu | vmaf_mean | 86.46 | 88.99 | -2.527 | [-3.429, -1.69] | 1.00000 | 1.00000 | no |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 1816 [1544, 2106] | 1746 [1486, 2025] | 1673 [1419, 1945] | 1465 [1239, 1702] | 1728 [1420, 2043] | 70.05 [-6.329, 147.1] | 143.5 [49.84, 238.9] | 351 [227, 487] | 88.47 [-20.29, 189.7] |
| rebuffer_ratio (lower better) | 0.02656 [0.02178, 0.03189] | 0.01002 [0.006226, 0.01441] | 0.009099 [0.005664, 0.01314] | 0.03903 [0.0318, 0.04682] | 0.06457 [0.05486, 0.07531] | -0.01654 [-0.02079, -0.01242] | -0.01746 [-0.02142, -0.01359] | 0.01247 [0.006005, 0.01932] | 0.038 [0.0305, 0.04613] |
| vmaf_mean | 86.46 [84.59, 88.2] | 86.81 [84.74, 88.66] | 85 [82.92, 86.87] | 85.08 [83.18, 86.76] | 88.99 [87.34, 90.43] | -0.3511 [-1.254, 0.522] | 1.465 [0.609, 2.291] | 1.38 [0.3434, 2.442] | -2.527 [-3.429, -1.69] |
| p1203_o46 | 3.048 [2.907, 3.195] | 3.239 [3.084, 3.395] | 3.151 [2.998, 3.307] | 2.878 [2.766, 2.993] | 2.763 [2.609, 2.926] | -0.1906 [-0.2845, -0.09942] | -0.1026 [-0.2003, -0.005507] | 0.17 [0.0782, 0.2604] | 0.2854 [0.198, 0.366] |
| stall_count (lower better) | 2.233 [1.922, 2.584] | 1.224 [0.9035, 1.576] | 0.9741 [0.7478, 1.243] | 2.914 [2.518, 3.306] | 6.371 [5.551, 7.246] | -1.009 [-1.359, -0.6552] | -1.259 [-1.535, -0.9835] | 0.681 [0.2982, 1.051] | 4.138 [3.454, 4.848] |
| stall_duration_s (lower better) | 2.822 [2.287, 3.427] | 1.069 [0.6516, 1.568] | 0.9663 [0.5899, 1.425] | 4.286 [3.42, 5.248] | 7.362 [6.097, 8.836] | -1.753 [-2.217, -1.306] | -1.856 [-2.288, -1.435] | 1.464 [0.699, 2.313] | 4.54 [3.541, 5.666] |
| startup_time_s (lower better) | 1.773 [1.502, 2.093] | 1.684 [1.448, 1.956] | 1.747 [1.483, 2.051] | 1.289 [1.183, 1.402] | 1.323 [1.218, 1.439] | -0.0891 [-0.1927, -0.02254] | -0.0265 [-0.06844, 0.01415] | -0.4843 [-0.7289, -0.2897] | -0.4499 [-0.6939, -0.256] |
| delivered_bitrate_kbps | 2737 [2435, 3049] | 2563 [2272, 2873] | 2451 [2165, 2754] | 2432 [2183, 2687] | 3026 [2727, 3330] | 173.5 [105, 239.3] | 285.5 [204.7, 368] | 305 [180.9, 451] | -288.9 [-371.6, -213.5] |
| switch_count (lower better) | 16.28 [14.88, 17.58] | 17.02 [15.25, 18.74] | 18.09 [16.14, 20.02] | 20.19 [18.86, 21.43] | 20.91 [19.44, 22.3] | 0.7414 [-0.8126, 2.261] | 1.81 [0.04274, 3.653] | 3.914 [2.783, 5.034] | 4.638 [3.588, 5.693] |
| switch_magnitude_rungs (lower better) | 25.04 [22.82, 27.24] | 25.83 [22.76, 28.94] | 25.67 [22.76, 28.65] | 25.52 [23.85, 27.14] | 27.4 [25.62, 29.08] | 0.7845 [-1.948, 3.566] | 0.6293 [-2.034, 3.305] | 0.4741 [-1.703, 2.6] | 2.353 [0.2631, 4.328] |
| switch_magnitude_kbps (lower better) | 2.207e+04 [1.971e+04, 2.449e+04] | 2.278e+04 [1.958e+04, 2.598e+04] | 2.065e+04 [1.804e+04, 2.334e+04] | 2.185e+04 [1.954e+04, 2.417e+04] | 2.536e+04 [2.296e+04, 2.773e+04] | 705 [-1929, 3387] | -1420 [-3797, 905.7] | -223.8 [-2233, 1771] | 3283 [1518, 4916] |
| yin_qoe_vmaf | 73.07 [69.77, 76.05] | 77.25 [73.99, 80.14] | 74.75 [71.52, 77.69] | 69.34 [65.97, 72.43] | 67.64 [62.95, 71.74] | -4.182 [-5.673, -2.755] | -1.685 [-3.09, -0.3167] | 3.724 [1.623, 5.822] | 5.421 [3.214, 7.757] |
| worst_stall_s (lower better) | 1.822 [1.49, 2.183] | 0.6433 [0.4149, 0.8994] | 0.6952 [0.45, 0.9711] | 2.695 [2, 3.479] | 2.861 [2.303, 3.546] | -1.179 [-1.485, -0.8894] | -1.127 [-1.435, -0.8381] | 0.8734 [0.2621, 1.557] | 1.039 [0.549, 1.608] |
| worst_segment_vmaf | 46.48 [42.94, 50.01] | 52.51 [48.85, 55.95] | 41.15 [37.22, 45.01] | 15.93 [15.73, 16.13] | 16.09 [15.94, 16.21] | -6.029 [-9.608, -2.563] | 5.325 [1.888, 8.768] | 30.54 [27.06, 34.02] | 30.39 [26.89, 33.88] |
| vmaf_p5 | 63.09 [58.63, 67.62] | 68.51 [64.69, 72.17] | 58.59 [54.28, 62.82] | 57.8 [54.1, 61.28] | 76.16 [72.69, 79.42] | -5.425 [-9.629, -1.391] | 4.495 [0.6415, 8.344] | 5.287 [0.6726, 9.971] | -13.07 [-17.23, -9.004] |
| worst_segment_bitrate_kbps | 345.6 [303.7, 388.1] | 390.5 [350.5, 429.8] | 280.6 [240.9, 321.1] | 110.3 [107.5, 112.9] | 113.9 [111.9, 115.4] | -44.86 [-88.58, -4.292] | 65.05 [23.26, 105.6] | 235.3 [194.1, 276.9] | 231.8 [190.1, 273.9] |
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
- pooled / p1203_o46 / dashjs_throughput: ML advantage -0.1906, p 3e-05, Holm 0.0018
- pooled / stall_count / dashjs_throughput: ML advantage -1.009, p 1.2e-08, Holm 7.5e-07
- pooled / stall_count / dashjs_bola: ML advantage -1.259, p 8.1e-20, Holm 5.8e-18
- pooled / stall_duration_s / dashjs_throughput: ML advantage -1.753, p 2.7e-14, Holm 1.9e-12
- pooled / stall_duration_s / dashjs_bola: ML advantage -1.856, p 4.9e-18, Holm 3.5e-16
- pooled / startup_time_s / robustmpc: ML advantage -0.4843, p 1.1e-05, Holm 0.00065
- pooled / startup_time_s / fugu: ML advantage -0.4499, p 3.6e-05, Holm 0.0021
- pooled / delivered_bitrate_kbps / fugu: ML advantage -288.9, p 3e-13, Holm 2e-11
- pooled / yin_qoe_vmaf / dashjs_throughput: ML advantage -4.182, p 1.3e-08, Holm 7.9e-07
- pooled / worst_stall_s / dashjs_throughput: ML advantage -1.179, p 3.8e-15, Holm 2.7e-13
- pooled / worst_stall_s / dashjs_bola: ML advantage -1.127, p 5.4e-14, Holm 3.7e-12
- pooled / worst_segment_vmaf / dashjs_throughput: ML advantage -6.029, p 0.00043, Holm 0.024
- pooled / vmaf_p5 / fugu: ML advantage -13.07, p 2.2e-10, Holm 1.4e-08
- pooled / worst_switch_step_rungs / dashjs_throughput: ML advantage -0.7759, p 1.6e-08, Holm 9.8e-07
- pooled / worst_switch_step_rungs / dashjs_bola: ML advantage -0.6983, p 6.4e-07, Holm 3.9e-05
- pooled / worst_switch_step_rungs / robustmpc: ML advantage -1.06, p 2.9e-09, Holm 1.9e-07
- pooled / worst_switch_step_rungs / fugu: ML advantage -0.5862, p 0.00023, Holm 0.013
(uncorrected one-sided 0.05 cells, descriptive: 30 of 72)

## Worst-case sensitivity (descriptive): 6 of 12 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)

## Dropped windows: 1

```
{"fugu": {"missing_arm": 1}}
```
