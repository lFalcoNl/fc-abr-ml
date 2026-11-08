# R19 simulator development check (r19a, none_j0, 2000 windows): PASS

Candidate R19_r19a_none_j0_halfA. 2000 windows, 1894 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 6.66. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 289.6 | 20.27 | True |
| dashjs_throughput:rebuffer_ratio | 0.002061 | 6.66 | True |
| dashjs_throughput:vmaf_mean | 2.615 | 23.69 | True |
| dashjs_bola:yin_qoe_bitrate | 364.3 | 21.88 | True |
| dashjs_bola:vmaf_mean | 4.117 | 29.92 | True |
| robustmpc:yin_qoe_bitrate | 559.3 | 39.30 | True |
| robustmpc:rebuffer_ratio | 0.01852 | 22.87 | True |
| robustmpc:vmaf_mean | 2.16 | 24.23 | True |
| fugu:yin_qoe_bitrate | 546.3 | 8.40 | True |
| fugu:rebuffer_ratio | 0.03619 | 27.54 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0006718 | 2.33 | - |
| (fugu:vmaf_mean, descriptive) | 0.2389 | 4.18 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -67.23, 95% CI [-86.71, -48.74]
- vmaf_p5 vs fugu: ML advantage -0.8412, 95% CI [-1.143, -0.5423]
- total_bytes vs dashjs_bola: ML advantage -2.83e+05, 95% CI [-5.651e+05, -7683]
- ssim_db_mean vs fugu: ML advantage -0.02422, 95% CI [-0.04324, -0.005906]
- ssim_db_abs_change vs fugu: ML advantage -0.02046, 95% CI [-0.02732, -0.01306]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3978 | 3689 | 289.6 | [262.1, 317.8] | 14.29 | 20.27 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003845 | 0.005905 | 0.002061 | [0.001439, 0.002662] | 0.0003094 | 6.66 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.6 | 89.99 | 2.615 | [2.401, 2.833] | 0.1104 | 23.69 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3978 | 3614 | 364.3 | [332.2, 396.4] | 16.65 | 21.88 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.6 | 88.49 | 4.117 | [3.853, 4.39] | 0.1376 | 29.92 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3978 | 3419 | 559.3 | [531.3, 587.3] | 14.23 | 39.3 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003845 | 0.02236 | 0.01852 | [0.01696, 0.02013] | 0.0008098 | 22.87 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.6 | 90.44 | 2.16 | [1.986, 2.333] | 0.08915 | 24.23 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3978 | 3432 | 546.3 | [437.9, 688.4] | 65.01 | 8.403 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003845 | 0.04004 | 0.03619 | [0.03361, 0.03883] | 0.001314 | 27.54 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003845 | 0.004516 | 0.0006718 | [8.916e-05, 0.001227] | 0.0002885 | 2.328 | 0.01180 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.6 | 92.37 | 0.2389 | [0.1255, 0.3478] | 0.0571 | 4.184 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 289.6 [262.1, 317.8] | -8.496 [-34.03, 20.28] | 592.6 [553, 631.7] | n/a | 7.852 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002061 [0.001439, 0.002662] | 0.0002286 [9.865e-05, 0.0003911] | 0.003923 [0.00269, 0.005119] | n/a | 7.419 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.615 [2.401, 2.833] | 0.03275 [-0.04754, 0.1249] | 5.238 [4.881, 5.595] | n/a | 2.615 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 364.3 [332.2, 396.4] | 23.96 [-7.655, 57.94] | 710.2 [664.6, 755.5] | n/a | 10.08 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.117 [3.853, 4.39] | 0.3404 [0.2018, 0.4934] | 7.955 [7.565, 8.345] | n/a | 4.117 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 559.3 [531.3, 587.3] | 197.5 [179, 216.7] | 927 [887.2, 966.8] | n/a | 16.36 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01852 [0.01696, 0.02013] | 0.0005883 [0.0003249, 0.0008984] | 0.03674 [0.03406, 0.03945] | n/a | 66.67 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.16 [1.986, 2.333] | 0.01828 [-0.02516, 0.06408] | 4.337 [4.052, 4.63] | n/a | 2.16 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 546.3 [437.9, 688.4] | 68.22 [53.64, 82.05] | 1032 [811.1, 1314] | n/a | 15.92 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03619 [0.03361, 0.03883] | 0.0009156 [0.0005325, 0.001369] | 0.07204 [0.06814, 0.076] | n/a | 130.3 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 1008 | -8.496 [-34.03, 20.28] | 0.0002286 [9.865e-05, 0.0003911] | 0.03275 [-0.04754, 0.1249] | 23.96 [-7.655, 57.94] | 0.3404 [0.2018, 0.4934] | 197.5 [179, 216.7] | 0.0005883 [0.0003249, 0.0008984] | 0.01828 [-0.02516, 0.06408] | 68.22 [53.64, 82.05] | 0.0009156 [0.0005325, 0.001369] |
| slow | 992 | 592.6 [553, 631.7] | 0.003923 [0.00269, 0.005119] | 5.238 [4.881, 5.595] | 710.2 [664.6, 755.5] | 7.955 [7.565, 8.345] | 927 [887.2, 966.8] | 0.03674 [0.03406, 0.03945] | 4.337 [4.052, 4.63] | 1032 [811.1, 1314] | 0.07204 [0.06814, 0.076] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3978 [3884, 4070] | 3689 [3581, 3793] | 3614 [3505, 3721] | 3419 [3311, 3526] | 3432 [3242, 3600] | 289.6 [262.1, 317.8] | 364.3 [332.2, 396.4] | 559.3 [531.3, 587.3] | 546.3 [437.9, 688.4] |
| rebuffer_ratio (lower better) | 0.003845 [0.002796, 0.005044] | 0.005905 [0.00485, 0.007101] | 0.004516 [0.00357, 0.00561] | 0.02236 [0.02046, 0.0244] | 0.04004 [0.03685, 0.04337] | 0.002061 [0.001439, 0.002662] | 0.0006718 [8.916e-05, 0.001227] | 0.01852 [0.01696, 0.02013] | 0.03619 [0.03361, 0.03883] |
| vmaf_mean | 92.6 [92.2, 93] | 89.99 [89.43, 90.55] | 88.49 [87.91, 89.06] | 90.44 [89.92, 90.97] | 92.37 [91.94, 92.79] | 2.615 [2.401, 2.833] | 4.117 [3.853, 4.39] | 2.16 [1.986, 2.333] | 0.2389 [0.1255, 0.3478] |
| p1203_o46 | 4.048 [4.015, 4.081] | 3.763 [3.722, 3.804] | 3.696 [3.652, 3.738] | 3.587 [3.541, 3.633] | 3.506 [3.454, 3.557] | 0.2844 [0.2641, 0.3049] | 0.3519 [0.3271, 0.3771] | 0.4606 [0.4346, 0.487] | 0.5415 [0.5094, 0.574] |
| stall_count (lower better) | 0.4115 [0.3022, 0.5321] | 0.7465 [0.6422, 0.8663] | 0.5905 [0.4926, 0.7023] | 1.821 [1.683, 1.97] | 3.784 [3.558, 4.019] | 0.335 [0.2632, 0.4035] | 0.179 [0.1128, 0.2396] | 1.409 [1.306, 1.516] | 3.373 [3.182, 3.568] |
| stall_duration_s (lower better) | 0.4827 [0.3279, 0.663] | 0.6903 [0.5385, 0.868] | 0.5364 [0.3955, 0.7049] | 2.574 [2.294, 2.888] | 6.708 [4.823, 9.162] | 0.2076 [0.1358, 0.2756] | 0.05362 [-0.01342, 0.1165] | 2.091 [1.867, 2.337] | 6.226 [4.466, 8.512] |
| startup_time_s (lower better) | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6586 [0.5979, 0.7241] | 0.6586 [0.5979, 0.7241] | 0 [0, 0] | 0 [0, 0] | 0.03591 [0.01957, 0.05422] | 0.03591 [0.01957, 0.05422] |
| delivered_bitrate_kbps | 4149 [4060, 4236] | 3924 [3823, 4023] | 3862 [3760, 3963] | 3917 [3821, 4011] | 4216 [4124, 4307] | 225.1 [200.6, 249.8] | 286.7 [259.2, 314.3] | 232.1 [213, 251.3] | -67.23 [-86.71, -48.74] |
| switch_count (lower better) | 4.173 [4.007, 4.34] | 5.348 [5.104, 5.592] | 6.801 [6.466, 7.14] | 12.13 [11.78, 12.48] | 13 [12.57, 13.42] | 1.175 [0.9791, 1.372] | 2.628 [2.342, 2.915] | 7.957 [7.677, 8.248] | 8.823 [8.491, 9.16] |
| switch_magnitude_rungs (lower better) | 6.699 [6.543, 6.857] | 10.02 [9.665, 10.37] | 13.34 [12.78, 13.9] | 16.5 [16.13, 16.88] | 17.7 [17.21, 18.21] | 3.32 [3.013, 3.639] | 6.64 [6.123, 7.166] | 9.806 [9.469, 10.15] | 11.01 [10.55, 11.47] |
| switch_magnitude_kbps (lower better) | 6137 [5991, 6282] | 8811 [8490, 9138] | 9967 [9577, 1.036e+04] | 1.584e+04 [1.547e+04, 1.621e+04] | 1.786e+04 [1.734e+04, 1.838e+04] | 2675 [2404, 2956] | 3830 [3491, 4180] | 9699 [9365, 1.004e+04] | 1.172e+04 [1.124e+04, 1.221e+04] |
| yin_qoe_vmaf | 88.17 [87.38, 88.91] | 84.3 [83.39, 85.17] | 81.97 [81.04, 82.86] | 80.8 [79.64, 81.93] | 74.75 [69.58, 78.81] | 3.876 [3.575, 4.188] | 6.205 [5.803, 6.613] | 7.369 [6.806, 7.963] | 13.42 [9.876, 18.01] |
| worst_stall_s (lower better) | 0.1942 [0.148, 0.2468] | 0.3398 [0.2925, 0.39] | 0.2719 [0.2358, 0.3113] | 1.403 [1.219, 1.628] | 1.953 [1.679, 2.277] | 0.1456 [0.0963, 0.19] | 0.07773 [0.02916, 0.1227] | 1.209 [1.042, 1.41] | 1.759 [1.499, 2.06] |
| worst_segment_vmaf | 62.83 [62.29, 63.35] | 57.29 [56.51, 58.06] | 45.01 [43.95, 46.05] | 57.61 [56.87, 58.34] | 62.04 [61.44, 62.62] | 5.54 [5.02, 6.065] | 17.82 [16.87, 18.78] | 5.222 [4.71, 5.74] | 0.7888 [0.5284, 1.048] |
| vmaf_p5 | 84.21 [83.42, 84.99] | 79.24 [78.23, 80.25] | 69.53 [68.24, 70.79] | 79.28 [78.29, 80.28] | 85.05 [84.23, 85.86] | 4.969 [4.473, 5.474] | 14.68 [13.82, 15.53] | 4.924 [4.416, 5.441] | -0.8412 [-1.143, -0.5423] |
| worst_segment_bitrate_kbps | 545.3 [538.7, 551.7] | 474.6 [465.5, 483.3] | 371.1 [360.2, 381.8] | 468.3 [459, 477.7] | 531.1 [524, 538.4] | 70.76 [64.62, 77.06] | 174.2 [164.3, 184] | 76.96 [70.31, 83.77] | 14.2 [11.24, 17.15] |
| worst_switch_step_rungs (lower better) | 3.181 [3.116, 3.246] | 3.978 [3.91, 4.045] | 4.481 [4.415, 4.547] | 3.769 [3.701, 3.839] | 3.999 [3.937, 4.06] | 0.7975 [0.7508, 0.8436] | 1.3 [1.235, 1.363] | 0.5885 [0.5426, 0.6363] | 0.8185 [0.7766, 0.8622] |
| redownload_bytes (lower better) | 3.432e+05 [3.27e+05, 3.594e+05] | 2.719e+06 [2.547e+06, 2.892e+06] | 2.837e+06 [2.658e+06, 3.018e+06] | 3.748e+06 [3.564e+06, 3.934e+06] | 2.156e+06 [2.022e+06, 2.29e+06] | 2.376e+06 [2.197e+06, 2.556e+06] | 2.494e+06 [2.309e+06, 2.68e+06] | 3.404e+06 [3.214e+06, 3.596e+06] | 1.813e+06 [1.673e+06, 1.954e+06] |
| total_bytes (lower better) | 5.225e+07 [5.113e+07, 5.335e+07] | 5.291e+07 [5.174e+07, 5.407e+07] | 5.197e+07 [5.079e+07, 5.312e+07] | 5.39e+07 [5.277e+07, 5.5e+07] | 5.596e+07 [5.492e+07, 5.699e+07] | 6.583e+05 [3.865e+05, 9.236e+05] | -2.83e+05 [-5.651e+05, -7683] | 1.649e+06 [1.403e+06, 1.894e+06] | 3.711e+06 [3.415e+06, 4.026e+06] |
| ssim_db_mean | 18.85 [18.77, 18.94] | 18.5 [18.39, 18.61] | 18.34 [18.23, 18.45] | 18.53 [18.43, 18.63] | 18.88 [18.79, 18.97] | 0.3539 [0.3246, 0.3841] | 0.5151 [0.4786, 0.553] | 0.3277 [0.3044, 0.3507] | -0.02422 [-0.04324, -0.005906] |
| ssim_db_abs_change (lower better) | 0.6917 [0.6866, 0.6971] | 0.8199 [0.812, 0.828] | 0.9094 [0.8977, 0.9213] | 0.7079 [0.7003, 0.7153] | 0.6713 [0.6638, 0.6795] | 0.1281 [0.1198, 0.1366] | 0.2176 [0.2042, 0.231] | 0.01613 [0.00924, 0.02298] | -0.02046 [-0.02732, -0.01306] |
| puffer_objective | 17.98 [17.85, 18.11] | 17.42 [17.27, 17.56] | 17.23 [17.08, 17.38] | 16.8 [16.61, 16.99] | 15.54 [14.52, 16.32] | 0.5625 [0.5157, 0.6104] | 0.7498 [0.6927, 0.8073] | 1.18 [1.08, 1.286] | 2.446 [1.741, 3.361] |
| ssim_db_switch_part (lower better) | 0.157 [0.1542, 0.1598] | 0.2745 [0.2663, 0.2829] | 0.3852 [0.3702, 0.4002] | 0.3197 [0.3126, 0.3268] | 0.3207 [0.3114, 0.3305] | 0.1175 [0.1091, 0.1261] | 0.2282 [0.2131, 0.2436] | 0.1627 [0.1553, 0.1701] | 0.1637 [0.154, 0.1739] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.03266 [0, 0.1854] | 1.277 [1.04, 1.514] | 0.9388 [0.7398, 1.133] | 7.074 [6.567, 7.527] | 11.6 [10.83, 12.26] | 1.244 (ub 1.428) | 0.9062 (ub 1.04) | 7.042 (ub 7.384) | 11.57 (ub 12.1) |
| stall_duration_s_p99 | 11.03 [7.43, 20.26] | 10.96 [8.126, 17.27] | 7.118 [5.264, 11.89] | 21.98 [17.62, 33.09] | 41.4 [32.77, 63.24] | -0.0667 (ub 2.283) | -3.913 (ub -1.191) | 10.95 (ub 17.53) | 30.37 (ub 40.24) |
| stall_duration_s_max | 85.29 [54.33, 85.29] | 85.29 [54.33, 85.29] | 85.29 [54.33, 85.29] | 172.1 [68.65, 172.1] | 1456 [448.8, 1456] | 0 (ub 0) | 0 (ub 0) | 86.84 (ub 110.5) | 1370 (ub 1370) |
| startup_time_s_p90 | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.086 [4.311, 7.461] | 6.086 [4.311, 7.461] | 6.086 [4.311, 7.461] | 7.208 [5.67, 9.487] | 7.208 [5.67, 9.487] | 0 (ub 0) | 0 (ub 0) | 1.122 (ub 2.253) | 1.122 (ub 2.253) |
| startup_time_s_max | 18.18 [14.42, 18.18] | 18.18 [14.42, 18.18] | 18.18 [14.42, 18.18] | 21.07 [15.61, 21.07] | 21.07 [15.61, 21.07] | 0 (ub 0) | 0 (ub 0) | 2.888 (ub 5.807) | 2.888 (ub 5.807) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 1 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 5 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 289.6 [262.1, 317.8], p 0.0001 | 364.3 [332.2, 396.4], p 0.0001 | 559.3 [531.3, 587.3], p 0.0001 | 546.3 [437.9, 688.4], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 396.6 [362.8, 431.9], p 0.0001 | 517.5 [475.5, 560.5], p 0.0001 | 947.3 [910.5, 984.7], p 0.0001 | 1015 [897.7, 1168], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 302.1 [273.2, 331.7], p 0.0001 | 367.5 [334, 400.9], p 0.0001 | 686.9 [648.7, 726], p 0.0001 | 922 [709.1, 1201], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 237 [213.5, 261.2], p 0.0001 | 295.8 [268.3, 323.2], p 0.0001 | 460.4 [435.3, 485.5], p 0.0001 | 476.4 [368.9, 617.6], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
