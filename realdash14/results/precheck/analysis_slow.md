# R14 analysis: FAIL (6 of 12 primary tests)

116 windows, 105 recordings (dropped incomplete: 1); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 12, alpha 0.05; analysis14 sha256 479cecc287728e1b.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 2150 | 2064 | 86.43 | [3.335, 169.4] | 0.02010 | 0.12059 | no |
| dashjs_throughput | rebuffer_ratio | superiority | 0.02656 | 0.01002 | -0.01654 | [-0.02079, -0.01242] | 1.00000 | 1.00000 | no |
| dashjs_throughput | vmaf_mean | superiority | 86.46 | 86.81 | -0.3511 | [-1.254, 0.522] | 0.77282 | 1.00000 | no |
| dashjs_bola | yin_qoe_bitrate | superiority | 2150 | 1980 | 170.2 | [65.67, 278.9] | 0.00090 | 0.00720 | yes |
| dashjs_bola | rebuffer_ratio | superiority | 0.02656 | 0.009099 | -0.01746 | [-0.02142, -0.01359] | 1.00000 | 1.00000 | no |
| dashjs_bola | vmaf_mean | superiority | 86.46 | 85 | 1.465 | [0.609, 2.291] | 0.00050 | 0.00450 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 2150 | 1755 | 395.7 | [257, 548.1] | 0.00010 | 0.00120 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.02656 | 0.03903 | 0.01247 | [0.006005, 0.01932] | 0.00020 | 0.00200 | yes |
| robustmpc | vmaf_mean | superiority | 86.46 | 85.08 | 1.38 | [0.3434, 2.442] | 0.00450 | 0.03150 | yes |
| fugu | yin_qoe_bitrate | superiority | 2150 | 2075 | 75.02 | [-44.85, 184.3] | 0.10479 | 0.52395 | no |
| fugu | rebuffer_ratio | superiority | 0.02656 | 0.06457 | 0.038 | [0.0305, 0.04613] | 0.00010 | 0.00120 | yes |
| fugu | vmaf_mean | superiority | 86.46 | 88.99 | -2.527 | [-3.429, -1.69] | 1.00000 | 1.00000 | no |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | natural mix | SESOI label |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 86.43 [3.335, 169.4] | n/a | 4.188 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | -0.01654 [-0.02079, -0.01242] | n/a | -59.56 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | -0.3511 [-1.254, 0.522] | n/a | -0.3511 VMAF points (SESOI 2: below) |
| dashjs_bola:yin_qoe_bitrate | 170.2 [65.67, 278.9] | n/a | 8.596 % of the comparator's mean Yin QoE |
| dashjs_bola:rebuffer_ratio | -0.01746 [-0.02142, -0.01359] | n/a | -62.86 stall s per hour of session (ratio x 3600) |
| dashjs_bola:vmaf_mean | 1.465 [0.609, 2.291] | n/a | 1.465 VMAF points (SESOI 2: below) |
| robustmpc:yin_qoe_bitrate | 395.7 [257, 548.1] | n/a | 22.55 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01247 [0.006005, 0.01932] | n/a | 44.88 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.38 [0.3434, 2.442] | n/a | 1.38 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 75.02 [-44.85, 184.3] | n/a | 3.614 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.038 [0.0305, 0.04613] | n/a | 136.8 stall s per hour of session (ratio x 3600) |
| fugu:vmaf_mean | -2.527 [-3.429, -1.69] | n/a | -2.527 VMAF points (SESOI 2: below) |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 2150 [1840, 2480] | 2064 [1767, 2383] | 1980 [1689, 2290] | 1755 [1499, 2022] | 2075 [1734, 2429] | 86.43 [3.335, 169.4] | 170.2 [65.67, 278.9] | 395.7 [257, 548.1] | 75.02 [-44.85, 184.3] |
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
| redownload_bytes (lower better) | 5.856e+06 [5.156e+06, 6.536e+06] | 6.106e+06 [5.384e+06, 6.829e+06] | 6.188e+06 [5.41e+06, 6.949e+06] | 7.875e+06 [7.077e+06, 8.661e+06] | 5.084e+06 [4.434e+06, 5.69e+06] | 2.494e+05 [-2.994e+05, 8.118e+05] | 3.315e+05 [-3.303e+05, 9.908e+05] | 2.019e+06 [1.374e+06, 2.749e+06] | -7.721e+05 [-1.176e+06, -4.078e+05] |
| total_bytes (lower better) | 4.504e+07 [4.02e+07, 5.005e+07] | 4.314e+07 [3.833e+07, 4.826e+07] | 4.137e+07 [3.675e+07, 4.627e+07] | 4.223e+07 [3.79e+07, 4.67e+07] | 4.813e+07 [4.329e+07, 5.305e+07] | -1.896e+06 [-2.893e+06, -8.735e+05] | -3.665e+06 [-4.901e+06, -2.447e+06] | -2.804e+06 [-5.007e+06, -1.012e+06] | 3.095e+06 [2.182e+06, 4.114e+06] |
| ssim_db_mean | 17.44 [17.1, 17.77] | 17.35 [17.02, 17.69] | 17.14 [16.8, 17.48] | 17.14 [16.84, 17.43] | 17.85 [17.54, 18.16] | 0.08456 [-0.02385, 0.1854] | 0.2963 [0.1886, 0.4008] | 0.2974 [0.1406, 0.469] | -0.417 [-0.54, -0.3025] |
| ssim_db_abs_change (lower better) | 0.9461 [0.9033, 0.9911] | 0.9125 [0.875, 0.9508] | 0.9635 [0.9182, 1.009] | 0.8613 [0.8331, 0.8913] | 0.8593 [0.8322, 0.8859] | -0.03357 [-0.075, 0.004699] | 0.01743 [-0.02211, 0.0554] | -0.08482 [-0.1325, -0.03917] | -0.0868 [-0.1284, -0.04811] |
| puffer_objective | 15.4 [14.9, 15.89] | 16.04 [15.58, 16.48] | 15.82 [15.36, 16.25] | 14.61 [14.06, 15.14] | 14.12 [13.3, 14.88] | -0.6359 [-0.8618, -0.4153] | -0.4145 [-0.6384, -0.1941] | 0.7883 [0.427, 1.159] | 1.278 [0.8546, 1.743] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 6.226 [5.081, 7.416] | 3.806 [1.594, 5.867] | 3.591 [1.478, 4.488] | 8.671 [6.696, 13.18] | 14.85 [11.55, 20.56] | -2.42 (ub -0.6404) | -2.635 (ub -1.734) | 2.445 (ub 5.158) | 8.628 (ub 12.17) |
| stall_duration_s_p99 | 13.09 [9.857, 19.06] | 10.69 [5.918, 18.02] | 9.257 [5.659, 17.73] | 28.88 [13.29, 31.29] | 32.11 [22.16, 53.3] | -2.397 (ub -1.049) | -3.833 (ub -1.337) | 15.79 (ub 19.05) | 19.02 (ub 34.23) |
| stall_duration_s_max | 19.06 [12.23, 19.06] | 18.02 [7.589, 18.02] | 17.73 [6.58, 17.73] | 31.29 [15.85, 31.29] | 53.3 [29.54, 53.3] | -1.049 (ub -1.049) | -1.337 (ub -1.337) | 12.22 (ub 18.25) | 34.23 (ub 34.23) |
| startup_time_s_p90 | 3.009 [2.304, 4.781] | 2.888 [2.276, 3.82] | 2.945 [2.283, 4.018] | 1.879 [1.702, 2.152] | 1.973 [1.727, 2.134] | -0.1217 (ub 0.0293) | -0.0646 (ub 0.0208) | -1.13 (ub -0.5384) | -1.036 (ub -0.4667) |
| startup_time_s_p99 | 10.43 [4.819, 11.63] | 6.636 [4.653, 10.79] | 9.918 [4.654, 10.9] | 3.539 [2.218, 4.451] | 3.693 [2.18, 4.488] | -3.797 (ub 0.0698) | -0.5147 (ub 1.344) | -6.894 (ub -1.997) | -6.739 (ub -1.842) |
| startup_time_s_max | 11.63 [5.536, 11.63] | 10.79 [5.565, 10.79] | 10.9 [5.942, 10.9] | 4.451 [2.597, 4.451] | 4.488 [2.684, 4.488] | -0.8344 (ub 0.0698) | -0.723 (ub 1.344) | -7.176 (ub -2.116) | -7.139 (ub -2.078) |

## Gate: FAIL (primary all rejected: False; violations: 25)

12 Holm-rejected primaries; no comparator significantly better after Holm (one-sided, family-wise 0.05) across 92 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails.
- pooled / p1203_o46 / dashjs_throughput: ML advantage -0.1906, p 3e-05, Holm 0.0023
- pooled / stall_count / dashjs_throughput: ML advantage -1.009, p 1.2e-08, Holm 9.5e-07
- pooled / stall_count / dashjs_bola: ML advantage -1.259, p 8.1e-20, Holm 7.5e-18
- pooled / stall_duration_s / dashjs_throughput: ML advantage -1.753, p 2.7e-14, Holm 2.4e-12
- pooled / stall_duration_s / dashjs_bola: ML advantage -1.856, p 4.9e-18, Holm 4.4e-16
- pooled / startup_time_s / robustmpc: ML advantage -0.4843, p 1.1e-05, Holm 0.00083
- pooled / startup_time_s / fugu: ML advantage -0.4499, p 3.6e-05, Holm 0.0026
- pooled / delivered_bitrate_kbps / fugu: ML advantage -288.9, p 3e-13, Holm 2.6e-11
- pooled / yin_qoe_vmaf / dashjs_throughput: ML advantage -4.182, p 1.3e-08, Holm 1e-06
- pooled / worst_stall_s / dashjs_throughput: ML advantage -1.179, p 3.8e-15, Holm 3.4e-13
- pooled / worst_stall_s / dashjs_bola: ML advantage -1.127, p 5.4e-14, Holm 4.8e-12
- pooled / worst_segment_vmaf / dashjs_throughput: ML advantage -6.029, p 0.00043, Holm 0.029
- pooled / vmaf_p5 / fugu: ML advantage -13.07, p 2.2e-10, Holm 1.8e-08
- pooled / worst_switch_step_rungs / dashjs_throughput: ML advantage -0.7759, p 1.6e-08, Holm 1.2e-06
- pooled / worst_switch_step_rungs / dashjs_bola: ML advantage -0.6983, p 6.4e-07, Holm 5e-05
- pooled / worst_switch_step_rungs / robustmpc: ML advantage -1.06, p 2.9e-09, Holm 2.4e-07
- pooled / worst_switch_step_rungs / fugu: ML advantage -0.5862, p 0.00023, Holm 0.016
- pooled / redownload_bytes / fugu: ML advantage -7.721e+05, p 3.9e-05, Holm 0.0028
- pooled / total_bytes / dashjs_throughput: ML advantage -1.896e+06, p 0.00013, Holm 0.0094
- pooled / total_bytes / dashjs_bola: ML advantage -3.665e+06, p 2.8e-09, Holm 2.4e-07
- pooled / ssim_db_mean / fugu: ML advantage -0.417, p 2.7e-12, Holm 2.3e-10
- pooled / ssim_db_abs_change / robustmpc: ML advantage -0.08482, p 0.00017, Holm 0.012
- pooled / ssim_db_abs_change / fugu: ML advantage -0.0868, p 1.2e-05, Holm 0.00089
- pooled / puffer_objective / dashjs_throughput: ML advantage -0.6359, p 1.1e-08, Holm 9.4e-07
- pooled / puffer_objective / dashjs_bola: ML advantage -0.4145, p 0.00011, Holm 0.008
(uncorrected one-sided 0.05 cells, descriptive: 40 of 92)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 86.43 [3.335, 169.4], p 0.0201 | 170.2 [65.67, 278.9], p 0.0009 | 395.7 [257, 548.1], p 0.0001 | 75.02 [-44.85, 184.3], p 0.105 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 93.26 [-29.63, 217.4], p 0.0686 | 146.5 [-5.513, 301.5], p 0.0284 | 442.3 [272.8, 620.5], p 0.0001 | 318.6 [154.4, 465.3], p 0.0002 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | -21.94 [-115.8, 74.2], p 0.682 | 59.48 [-55.8, 179.5], p 0.16 | 453.3 [292.2, 621.7], p 0.0001 | 315.6 [156.1, 474.6], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 70.05 [-6.329, 147.1], p 0.0368 | 143.5 [49.84, 238.9], p 0.0014 | 351 [227, 487], p 0.0001 | 88.47 [-20.29, 189.7], p 0.0523 |

## Worst-case sensitivity (descriptive): 6 of 12 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)

## Dropped windows: 1

```
{"fugu": {"missing_arm": 1}}
```
