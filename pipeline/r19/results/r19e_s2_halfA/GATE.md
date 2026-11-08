# R19 simulator development check (r19e_s2, none_j0, 2000 windows): PASS

Candidate R19_r19e_s2_none_j0_halfA. 2000 windows, 1894 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 6.45. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 289.6 | 20.26 | True |
| dashjs_throughput:rebuffer_ratio | 0.002008 | 6.45 | True |
| dashjs_throughput:vmaf_mean | 2.624 | 23.66 | True |
| dashjs_bola:yin_qoe_bitrate | 364.2 | 21.87 | True |
| dashjs_bola:vmaf_mean | 4.126 | 29.87 | True |
| robustmpc:yin_qoe_bitrate | 559.2 | 39.31 | True |
| robustmpc:rebuffer_ratio | 0.01847 | 22.85 | True |
| robustmpc:vmaf_mean | 2.169 | 24.17 | True |
| fugu:yin_qoe_bitrate | 546.2 | 8.40 | True |
| fugu:rebuffer_ratio | 0.03614 | 27.57 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0006193 | 2.13 | - |
| (fugu:vmaf_mean, descriptive) | 0.2479 | 4.34 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -67.05, 95% CI [-86.52, -48.55]
- vmaf_p5 vs fugu: ML advantage -0.8295, 95% CI [-1.133, -0.5318]
- total_bytes vs dashjs_bola: ML advantage -2.853e+05, 95% CI [-5.678e+05, -1.001e+04]
- ssim_db_mean vs fugu: ML advantage -0.02345, 95% CI [-0.04243, -0.005012]
- ssim_db_abs_change vs fugu: ML advantage -0.02034, 95% CI [-0.02721, -0.01288]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.00 | 0.01 | 0.01 | 0.02 | 0.20 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

2000 windows, 1894 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3978 | 3689 | 289.6 | [262.1, 317.6] | 14.29 | 20.26 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003897 | 0.005905 | 0.002008 | [0.001381, 0.002615] | 0.0003114 | 6.449 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.61 | 89.99 | 2.624 | [2.408, 2.845] | 0.1109 | 23.66 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3978 | 3614 | 364.2 | [332.2, 396.3] | 16.66 | 21.87 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.61 | 88.49 | 4.126 | [3.859, 4.402] | 0.1382 | 29.87 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3978 | 3419 | 559.2 | [531.2, 587.3] | 14.23 | 39.31 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003897 | 0.02236 | 0.01847 | [0.0169, 0.02006] | 0.0008082 | 22.85 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.61 | 90.44 | 2.169 | [1.995, 2.343] | 0.08976 | 24.17 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3978 | 3432 | 546.2 | [437.9, 688.4] | 65.01 | 8.402 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003897 | 0.04004 | 0.03614 | [0.03357, 0.03879] | 0.001311 | 27.57 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003897 | 0.004516 | 0.0006193 | [3.827e-05, 0.001174] | 0.0002909 | 2.129 | 0.01920 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.61 | 92.37 | 0.2479 | [0.1335, 0.3577] | 0.05716 | 4.337 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 289.6 [262.1, 317.6] | -8.496 [-34.03, 20.28] | 592.4 [552.8, 631.5] | n/a | 7.85 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002008 [0.001381, 0.002615] | 0.0002286 [9.865e-05, 0.0003911] | 0.003817 [0.002578, 0.005032] | n/a | 7.23 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.624 [2.408, 2.845] | 0.03275 [-0.04754, 0.1249] | 5.256 [4.898, 5.616] | n/a | 2.624 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 364.2 [332.2, 396.3] | 23.96 [-7.655, 57.94] | 710 [664.3, 755.4] | n/a | 10.08 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.126 [3.859, 4.402] | 0.3404 [0.2018, 0.4934] | 7.973 [7.58, 8.365] | n/a | 4.126 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 559.2 [531.2, 587.3] | 197.5 [179, 216.7] | 926.8 [887.1, 966.7] | n/a | 16.36 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01847 [0.0169, 0.02006] | 0.0005883 [0.0003249, 0.0008984] | 0.03664 [0.03397, 0.03935] | n/a | 66.48 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.169 [1.995, 2.343] | 0.01828 [-0.02516, 0.06408] | 4.355 [4.069, 4.65] | n/a | 2.169 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 546.2 [437.9, 688.4] | 68.22 [53.64, 82.05] | 1032 [810.5, 1314] | n/a | 15.92 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03614 [0.03357, 0.03879] | 0.0009156 [0.0005325, 0.001369] | 0.07193 [0.06804, 0.07591] | n/a | 130.1 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 1008 | -8.496 [-34.03, 20.28] | 0.0002286 [9.865e-05, 0.0003911] | 0.03275 [-0.04754, 0.1249] | 23.96 [-7.655, 57.94] | 0.3404 [0.2018, 0.4934] | 197.5 [179, 216.7] | 0.0005883 [0.0003249, 0.0008984] | 0.01828 [-0.02516, 0.06408] | 68.22 [53.64, 82.05] | 0.0009156 [0.0005325, 0.001369] |
| slow | 992 | 592.4 [552.8, 631.5] | 0.003817 [0.002578, 0.005032] | 5.256 [4.898, 5.616] | 710 [664.3, 755.4] | 7.973 [7.58, 8.365] | 926.8 [887.1, 966.7] | 0.03664 [0.03397, 0.03935] | 4.355 [4.069, 4.65] | 1032 [810.5, 1314] | 0.07193 [0.06804, 0.07591] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3978 [3884, 4070] | 3689 [3581, 3793] | 3614 [3505, 3721] | 3419 [3311, 3526] | 3432 [3242, 3600] | 289.6 [262.1, 317.6] | 364.2 [332.2, 396.3] | 559.2 [531.2, 587.3] | 546.2 [437.9, 688.4] |
| rebuffer_ratio (lower better) | 0.003897 [0.002842, 0.0051] | 0.005905 [0.00485, 0.007101] | 0.004516 [0.00357, 0.00561] | 0.02236 [0.02046, 0.0244] | 0.04004 [0.03685, 0.04337] | 0.002008 [0.001381, 0.002615] | 0.0006193 [3.827e-05, 0.001174] | 0.01847 [0.0169, 0.02006] | 0.03614 [0.03357, 0.03879] |
| vmaf_mean | 92.61 [92.21, 93.01] | 89.99 [89.43, 90.55] | 88.49 [87.91, 89.06] | 90.44 [89.92, 90.97] | 92.37 [91.94, 92.79] | 2.624 [2.408, 2.845] | 4.126 [3.859, 4.402] | 2.169 [1.995, 2.343] | 0.2479 [0.1335, 0.3577] |
| p1203_o46 | 4.048 [4.014, 4.08] | 3.763 [3.722, 3.804] | 3.696 [3.652, 3.738] | 3.587 [3.541, 3.633] | 3.506 [3.454, 3.557] | 0.2842 [0.2637, 0.3048] | 0.3517 [0.3268, 0.3768] | 0.4604 [0.4344, 0.4869] | 0.5413 [0.5092, 0.574] |
| stall_count (lower better) | 0.421 [0.3104, 0.5427] | 0.7465 [0.6422, 0.8663] | 0.5905 [0.4926, 0.7023] | 1.821 [1.683, 1.97] | 3.784 [3.558, 4.019] | 0.3255 [0.2496, 0.3968] | 0.1695 [0.09995, 0.2327] | 1.4 [1.296, 1.508] | 3.363 [3.172, 3.559] |
| stall_duration_s (lower better) | 0.4884 [0.3332, 0.6686] | 0.6903 [0.5385, 0.868] | 0.5364 [0.3955, 0.7049] | 2.574 [2.294, 2.888] | 6.708 [4.823, 9.162] | 0.2019 [0.1299, 0.2706] | 0.048 [-0.01957, 0.1114] | 2.085 [1.862, 2.33] | 6.22 [4.461, 8.506] |
| startup_time_s (lower better) | 0.6219 [0.5688, 0.6798] | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6586 [0.5979, 0.7241] | 0.6586 [0.5979, 0.7241] | 0.0007564 [-0.001511, 0.004281] | 0.0007564 [-0.001511, 0.004281] | 0.03666 [0.02055, 0.05466] | 0.03666 [0.02055, 0.05466] |
| delivered_bitrate_kbps | 4149 [4060, 4237] | 3924 [3823, 4023] | 3862 [3760, 3963] | 3917 [3821, 4011] | 4216 [4124, 4307] | 225.3 [200.8, 250] | 286.9 [259.3, 314.5] | 232.3 [213.2, 251.5] | -67.05 [-86.52, -48.55] |
| switch_count (lower better) | 4.176 [4.009, 4.343] | 5.348 [5.104, 5.592] | 6.801 [6.466, 7.14] | 12.13 [11.78, 12.48] | 13 [12.57, 13.42] | 1.173 [0.977, 1.369] | 2.626 [2.34, 2.912] | 7.955 [7.677, 8.245] | 8.822 [8.489, 9.158] |
| switch_magnitude_rungs (lower better) | 6.702 [6.546, 6.859] | 10.02 [9.665, 10.37] | 13.34 [12.78, 13.9] | 16.5 [16.13, 16.88] | 17.7 [17.21, 18.21] | 3.316 [3.009, 3.637] | 6.636 [6.119, 7.163] | 9.802 [9.463, 10.15] | 11 [10.54, 11.47] |
| switch_magnitude_kbps (lower better) | 6136 [5991, 6282] | 8811 [8490, 9138] | 9967 [9577, 1.036e+04] | 1.584e+04 [1.547e+04, 1.621e+04] | 1.786e+04 [1.734e+04, 1.838e+04] | 2675 [2403, 2958] | 3830 [3490, 4179] | 9700 [9365, 1.004e+04] | 1.172e+04 [1.124e+04, 1.221e+04] |
| yin_qoe_vmaf | 88.17 [87.38, 88.91] | 84.3 [83.39, 85.17] | 81.97 [81.04, 82.86] | 80.8 [79.64, 81.93] | 74.75 [69.58, 78.81] | 3.874 [3.57, 4.186] | 6.202 [5.802, 6.61] | 7.367 [6.806, 7.963] | 13.42 [9.875, 18.01] |
| worst_stall_s (lower better) | 0.1969 [0.1504, 0.2497] | 0.3398 [0.2925, 0.39] | 0.2719 [0.2358, 0.3113] | 1.403 [1.219, 1.628] | 1.953 [1.679, 2.277] | 0.1429 [0.09384, 0.1873] | 0.07504 [0.02646, 0.1198] | 1.206 [1.039, 1.408] | 1.757 [1.497, 2.057] |
| worst_segment_vmaf | 62.85 [62.31, 63.37] | 57.29 [56.51, 58.06] | 45.01 [43.95, 46.05] | 57.61 [56.87, 58.34] | 62.04 [61.44, 62.62] | 5.561 [5.041, 6.089] | 17.84 [16.89, 18.81] | 5.243 [4.73, 5.761] | 0.8101 [0.5512, 1.067] |
| vmaf_p5 | 84.22 [83.43, 85] | 79.24 [78.23, 80.25] | 69.53 [68.24, 70.79] | 79.28 [78.29, 80.28] | 85.05 [84.23, 85.86] | 4.981 [4.482, 5.485] | 14.69 [13.84, 15.55] | 4.936 [4.427, 5.456] | -0.8295 [-1.133, -0.5318] |
| worst_segment_bitrate_kbps | 545.4 [538.8, 551.7] | 474.6 [465.5, 483.3] | 371.1 [360.2, 381.8] | 468.3 [459, 477.7] | 531.1 [524, 538.4] | 70.85 [64.73, 77.15] | 174.3 [164.5, 184.1] | 77.06 [70.41, 83.86] | 14.29 [11.34, 17.27] |
| worst_switch_step_rungs (lower better) | 3.183 [3.119, 3.248] | 3.978 [3.91, 4.045] | 4.481 [4.415, 4.547] | 3.769 [3.701, 3.839] | 3.999 [3.937, 4.06] | 0.7955 [0.7486, 0.8422] | 1.298 [1.233, 1.362] | 0.5865 [0.5406, 0.6341] | 0.8165 [0.7747, 0.86] |
| redownload_bytes (lower better) | 3.431e+05 [3.268e+05, 3.594e+05] | 2.719e+06 [2.547e+06, 2.892e+06] | 2.837e+06 [2.658e+06, 3.018e+06] | 3.748e+06 [3.564e+06, 3.934e+06] | 2.156e+06 [2.022e+06, 2.29e+06] | 2.376e+06 [2.197e+06, 2.556e+06] | 2.494e+06 [2.309e+06, 2.68e+06] | 3.405e+06 [3.214e+06, 3.596e+06] | 1.813e+06 [1.673e+06, 1.954e+06] |
| total_bytes (lower better) | 5.225e+07 [5.113e+07, 5.335e+07] | 5.291e+07 [5.174e+07, 5.407e+07] | 5.197e+07 [5.079e+07, 5.312e+07] | 5.39e+07 [5.277e+07, 5.5e+07] | 5.596e+07 [5.492e+07, 5.699e+07] | 6.561e+05 [3.85e+05, 9.212e+05] | -2.853e+05 [-5.678e+05, -1.001e+04] | 1.647e+06 [1.401e+06, 1.892e+06] | 3.709e+06 [3.413e+06, 4.024e+06] |
| ssim_db_mean | 18.86 [18.77, 18.94] | 18.5 [18.39, 18.61] | 18.34 [18.23, 18.45] | 18.53 [18.43, 18.63] | 18.88 [18.79, 18.97] | 0.3547 [0.3255, 0.3848] | 0.5158 [0.4794, 0.5537] | 0.3284 [0.3051, 0.3515] | -0.02345 [-0.04243, -0.005012] |
| ssim_db_abs_change (lower better) | 0.6916 [0.6865, 0.697] | 0.8199 [0.812, 0.828] | 0.9094 [0.8977, 0.9213] | 0.7079 [0.7003, 0.7153] | 0.6713 [0.6638, 0.6795] | 0.1282 [0.12, 0.1367] | 0.2178 [0.2043, 0.2313] | 0.01625 [0.009358, 0.02311] | -0.02034 [-0.02721, -0.01288] |
| puffer_objective | 17.98 [17.85, 18.11] | 17.42 [17.27, 17.56] | 17.23 [17.08, 17.38] | 16.8 [16.61, 16.99] | 15.54 [14.52, 16.32] | 0.5611 [0.514, 0.6091] | 0.7484 [0.6917, 0.806] | 1.178 [1.079, 1.285] | 2.445 [1.741, 3.36] |
| ssim_db_switch_part (lower better) | 0.1572 [0.1544, 0.16] | 0.2745 [0.2663, 0.2829] | 0.3852 [0.3702, 0.4002] | 0.3197 [0.3126, 0.3268] | 0.3207 [0.3114, 0.3305] | 0.1173 [0.1089, 0.1259] | 0.228 [0.2129, 0.2434] | 0.1625 [0.1551, 0.1699] | 0.1635 [0.1538, 0.1737] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.04204 [0, 0.1919] | 1.277 [1.04, 1.514] | 0.9388 [0.7398, 1.133] | 7.074 [6.567, 7.527] | 11.6 [10.83, 12.26] | 1.235 (ub 1.422) | 0.8968 (ub 1.034) | 7.032 (ub 7.376) | 11.56 (ub 12.08) |
| stall_duration_s_p99 | 11.03 [7.912, 20.26] | 10.96 [8.126, 17.27] | 7.118 [5.264, 11.89] | 21.98 [17.62, 33.09] | 41.4 [32.77, 63.24] | -0.0667 (ub 2.212) | -3.913 (ub -1.374) | 10.95 (ub 17.53) | 30.37 (ub 40.24) |
| stall_duration_s_max | 85.29 [54.33, 85.29] | 85.29 [54.33, 85.29] | 85.29 [54.33, 85.29] | 172.1 [68.65, 172.1] | 1456 [448.8, 1456] | 0 (ub 0) | 0 (ub 0) | 86.84 (ub 110.5) | 1370 (ub 1370) |
| startup_time_s_p90 | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 5.977 [4.315, 7.461] | 6.086 [4.311, 7.461] | 6.086 [4.311, 7.461] | 7.208 [5.67, 9.487] | 7.208 [5.67, 9.487] | 0.1092 (ub 0.4904) | 0.1092 (ub 0.4904) | 1.231 (ub 2.274) | 1.231 (ub 2.274) |
| startup_time_s_max | 18.18 [14.42, 18.18] | 18.18 [14.42, 18.18] | 18.18 [14.42, 18.18] | 21.07 [15.61, 21.07] | 21.07 [15.61, 21.07] | 0 (ub 0) | 0 (ub 0) | 2.888 (ub 5.807) | 2.888 (ub 5.807) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 1 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 5 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 289.6 [262.1, 317.6], p 0.0001 | 364.2 [332.2, 396.3], p 0.0001 | 559.2 [531.2, 587.3], p 0.0001 | 546.2 [437.9, 688.4], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 396.6 [362.5, 431.7], p 0.0001 | 517.5 [475.3, 560.6], p 0.0001 | 947.2 [910.5, 984.6], p 0.0001 | 1015 [897.7, 1168], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 301.7 [272.8, 331.3], p 0.0001 | 367.2 [333.7, 400.5], p 0.0001 | 686.5 [648.4, 725.6], p 0.0001 | 921.6 [708.7, 1201], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 236.9 [213.4, 261], p 0.0001 | 295.6 [268.2, 323.1], p 0.0001 | 460.3 [435.1, 485.4], p 0.0001 | 476.3 [368.7, 617.5], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
