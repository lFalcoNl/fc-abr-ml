# R19 simulator development check (r19c, none_j0, 2000 windows): PASS

Candidate R19_r19c_none_j0_halfA. 2000 windows, 1894 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 6.80. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 290.1 | 20.35 | True |
| dashjs_throughput:rebuffer_ratio | 0.002049 | 6.80 | True |
| dashjs_throughput:vmaf_mean | 2.63 | 23.71 | True |
| dashjs_bola:yin_qoe_bitrate | 364.8 | 21.93 | True |
| dashjs_bola:vmaf_mean | 4.133 | 29.91 | True |
| robustmpc:yin_qoe_bitrate | 559.8 | 38.78 | True |
| robustmpc:rebuffer_ratio | 0.01851 | 22.26 | True |
| robustmpc:vmaf_mean | 2.176 | 24.29 | True |
| fugu:yin_qoe_bitrate | 546.8 | 8.41 | True |
| fugu:rebuffer_ratio | 0.03618 | 27.54 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0006602 | 2.40 | - |
| (fugu:vmaf_mean, descriptive) | 0.2544 | 4.49 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -66.63, 95% CI [-86.08, -48.12]
- vmaf_p5 vs fugu: ML advantage -0.8901, 95% CI [-1.201, -0.585]
- total_bytes vs dashjs_bola: ML advantage -2.91e+05, 95% CI [-5.722e+05, -1.649e+04]
- ssim_db_mean vs fugu: ML advantage -0.02265, 95% CI [-0.04154, -0.004278]
- ssim_db_abs_change vs fugu: ML advantage -0.01967, 95% CI [-0.02654, -0.01219]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3979 | 3689 | 290.1 | [262.7, 318.2] | 14.25 | 20.35 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003856 | 0.005905 | 0.002049 | [0.001446, 0.002634] | 0.0003014 | 6.798 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.62 | 89.99 | 2.63 | [2.417, 2.85] | 0.1109 | 23.71 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3979 | 3614 | 364.8 | [332.7, 397.1] | 16.63 | 21.93 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.62 | 88.49 | 4.133 | [3.867, 4.406] | 0.1382 | 29.91 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3979 | 3419 | 559.8 | [531.4, 588.4] | 14.44 | 38.78 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003856 | 0.02236 | 0.01851 | [0.0169, 0.02016] | 0.0008316 | 22.26 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.62 | 90.44 | 2.176 | [2.001, 2.35] | 0.0896 | 24.29 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3979 | 3432 | 546.8 | [438.5, 688.9] | 65.02 | 8.409 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003856 | 0.04004 | 0.03618 | [0.0336, 0.03881] | 0.001314 | 27.54 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003856 | 0.004516 | 0.0006602 | [0.0001022, 0.001186] | 0.0002749 | 2.401 | 0.01010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.62 | 92.37 | 0.2544 | [0.1427, 0.3624] | 0.05661 | 4.495 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 290.1 [262.7, 318.2] | -8.794 [-34.18, 19.83] | 593.9 [554.1, 632.7] | n/a | 7.865 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002049 [0.001446, 0.002634] | 0.0002286 [9.865e-05, 0.0003911] | 0.003899 [0.002709, 0.005076] | n/a | 7.377 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.63 [2.417, 2.85] | 0.03244 [-0.04761, 0.1242] | 5.27 [4.91, 5.628] | n/a | 2.63 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 364.8 [332.7, 397.1] | 23.66 [-7.82, 57.44] | 711.5 [665.5, 756.8] | n/a | 10.09 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.133 [3.867, 4.406] | 0.3401 [0.2016, 0.4929] | 7.987 [7.593, 8.379] | n/a | 4.133 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 559.8 [531.4, 588.4] | 197.2 [178.6, 216.5] | 928.2 [887.6, 969.5] | n/a | 16.37 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01851 [0.0169, 0.02016] | 0.0005883 [0.0003249, 0.0008984] | 0.03672 [0.03395, 0.03956] | n/a | 66.63 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.176 [2.001, 2.35] | 0.01798 [-0.02597, 0.06408] | 4.369 [4.083, 4.663] | n/a | 2.176 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 546.8 [438.5, 688.9] | 67.92 [53.31, 81.82] | 1033 [812.5, 1314] | n/a | 15.93 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03618 [0.0336, 0.03881] | 0.0009156 [0.0005325, 0.001369] | 0.07201 [0.06808, 0.07596] | n/a | 130.2 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 1008 | -8.794 [-34.18, 19.83] | 0.0002286 [9.865e-05, 0.0003911] | 0.03244 [-0.04761, 0.1242] | 23.66 [-7.82, 57.44] | 0.3401 [0.2016, 0.4929] | 197.2 [178.6, 216.5] | 0.0005883 [0.0003249, 0.0008984] | 0.01798 [-0.02597, 0.06408] | 67.92 [53.31, 81.82] | 0.0009156 [0.0005325, 0.001369] |
| slow | 992 | 593.9 [554.1, 632.7] | 0.003899 [0.002709, 0.005076] | 5.27 [4.91, 5.628] | 711.5 [665.5, 756.8] | 7.987 [7.593, 8.379] | 928.2 [887.6, 969.5] | 0.03672 [0.03395, 0.03956] | 4.369 [4.083, 4.663] | 1033 [812.5, 1314] | 0.07201 [0.06808, 0.07596] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3979 [3885, 4071] | 3689 [3581, 3793] | 3614 [3505, 3721] | 3419 [3311, 3526] | 3432 [3242, 3600] | 290.1 [262.7, 318.2] | 364.8 [332.7, 397.1] | 559.8 [531.4, 588.4] | 546.8 [438.5, 688.9] |
| rebuffer_ratio (lower better) | 0.003856 [0.002813, 0.005058] | 0.005905 [0.00485, 0.007101] | 0.004516 [0.00357, 0.00561] | 0.02236 [0.02046, 0.0244] | 0.04004 [0.03685, 0.04337] | 0.002049 [0.001446, 0.002634] | 0.0006602 [0.0001022, 0.001186] | 0.01851 [0.0169, 0.02016] | 0.03618 [0.0336, 0.03881] |
| vmaf_mean | 92.62 [92.21, 93.02] | 89.99 [89.43, 90.55] | 88.49 [87.91, 89.06] | 90.44 [89.92, 90.97] | 92.37 [91.94, 92.79] | 2.63 [2.417, 2.85] | 4.133 [3.867, 4.406] | 2.176 [2.001, 2.35] | 0.2544 [0.1427, 0.3624] |
| p1203_o46 | 4.048 [4.015, 4.081] | 3.763 [3.722, 3.804] | 3.696 [3.652, 3.738] | 3.587 [3.541, 3.633] | 3.506 [3.454, 3.557] | 0.2845 [0.2641, 0.305] | 0.352 [0.3272, 0.3772] | 0.4608 [0.4347, 0.4872] | 0.5416 [0.5094, 0.5743] |
| stall_count (lower better) | 0.417 [0.3064, 0.5389] | 0.7465 [0.6422, 0.8663] | 0.5905 [0.4926, 0.7023] | 1.821 [1.683, 1.97] | 3.784 [3.558, 4.019] | 0.3295 [0.2558, 0.3997] | 0.1735 [0.1053, 0.2359] | 1.404 [1.3, 1.511] | 3.367 [3.177, 3.563] |
| stall_duration_s (lower better) | 0.4827 [0.3284, 0.6632] | 0.6903 [0.5385, 0.868] | 0.5364 [0.3955, 0.7049] | 2.574 [2.294, 2.888] | 6.708 [4.823, 9.162] | 0.2076 [0.1389, 0.2732] | 0.0537 [-0.01057, 0.1134] | 2.091 [1.861, 2.351] | 6.226 [4.467, 8.512] |
| startup_time_s (lower better) | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6586 [0.5979, 0.7241] | 0.6586 [0.5979, 0.7241] | 0 [0, 0] | 0 [0, 0] | 0.03591 [0.01957, 0.05422] | 0.03591 [0.01957, 0.05422] |
| delivered_bitrate_kbps | 4150 [4060, 4237] | 3924 [3823, 4023] | 3862 [3760, 3963] | 3917 [3821, 4011] | 4216 [4124, 4307] | 225.7 [201.3, 250.5] | 287.3 [259.9, 314.8] | 232.7 [213.6, 252] | -66.63 [-86.08, -48.12] |
| switch_count (lower better) | 4.188 [4.019, 4.356] | 5.348 [5.104, 5.592] | 6.801 [6.466, 7.14] | 12.13 [11.78, 12.48] | 13 [12.57, 13.42] | 1.161 [0.9653, 1.357] | 2.614 [2.329, 2.901] | 7.943 [7.664, 8.237] | 8.809 [8.478, 9.146] |
| switch_magnitude_rungs (lower better) | 6.72 [6.565, 6.879] | 10.02 [9.665, 10.37] | 13.34 [12.78, 13.9] | 16.5 [16.13, 16.88] | 17.7 [17.21, 18.21] | 3.299 [2.991, 3.617] | 6.619 [6.101, 7.144] | 9.784 [9.446, 10.13] | 10.98 [10.53, 11.45] |
| switch_magnitude_kbps (lower better) | 6145 [6001, 6292] | 8811 [8490, 9138] | 9967 [9577, 1.036e+04] | 1.584e+04 [1.547e+04, 1.621e+04] | 1.786e+04 [1.734e+04, 1.838e+04] | 2666 [2394, 2948] | 3821 [3484, 4171] | 9691 [9357, 1.003e+04] | 1.172e+04 [1.123e+04, 1.221e+04] |
| yin_qoe_vmaf | 88.19 [87.41, 88.92] | 84.3 [83.39, 85.17] | 81.97 [81.04, 82.86] | 80.8 [79.64, 81.93] | 74.75 [69.58, 78.81] | 3.894 [3.592, 4.207] | 6.222 [5.822, 6.631] | 7.387 [6.808, 7.998] | 13.44 [9.906, 18.03] |
| worst_stall_s (lower better) | 0.1907 [0.1478, 0.2387] | 0.3398 [0.2925, 0.39] | 0.2719 [0.2358, 0.3113] | 1.403 [1.219, 1.628] | 1.953 [1.679, 2.277] | 0.1492 [0.1065, 0.1909] | 0.08129 [0.03959, 0.1207] | 1.213 [1.035, 1.433] | 1.763 [1.505, 2.065] |
| worst_segment_vmaf | 62.82 [62.28, 63.34] | 57.29 [56.51, 58.06] | 45.01 [43.95, 46.05] | 57.61 [56.87, 58.34] | 62.04 [61.44, 62.62] | 5.535 [5.016, 6.06] | 17.82 [16.86, 18.78] | 5.217 [4.705, 5.735] | 0.7843 [0.5231, 1.043] |
| vmaf_p5 | 84.16 [83.38, 84.94] | 79.24 [78.23, 80.25] | 69.53 [68.24, 70.79] | 79.28 [78.29, 80.28] | 85.05 [84.23, 85.86] | 4.92 [4.413, 5.429] | 14.63 [13.77, 15.49] | 4.875 [4.356, 5.394] | -0.8901 [-1.201, -0.585] |
| worst_segment_bitrate_kbps | 545.4 [538.9, 551.7] | 474.6 [465.5, 483.3] | 371.1 [360.2, 381.8] | 468.3 [459, 477.7] | 531.1 [524, 538.4] | 70.85 [64.73, 77.17] | 174.3 [164.5, 184.1] | 77.06 [70.4, 83.86] | 14.29 [11.33, 17.26] |
| worst_switch_step_rungs (lower better) | 3.184 [3.12, 3.25] | 3.978 [3.91, 4.045] | 4.481 [4.415, 4.547] | 3.769 [3.701, 3.839] | 3.999 [3.937, 4.06] | 0.794 [0.7475, 0.8399] | 1.296 [1.231, 1.36] | 0.585 [0.5392, 0.6331] | 0.815 [0.773, 0.8585] |
| redownload_bytes (lower better) | 3.429e+05 [3.267e+05, 3.591e+05] | 2.719e+06 [2.547e+06, 2.892e+06] | 2.837e+06 [2.658e+06, 3.018e+06] | 3.748e+06 [3.564e+06, 3.934e+06] | 2.156e+06 [2.022e+06, 2.29e+06] | 2.376e+06 [2.197e+06, 2.556e+06] | 2.494e+06 [2.309e+06, 2.68e+06] | 3.405e+06 [3.215e+06, 3.597e+06] | 1.813e+06 [1.673e+06, 1.953e+06] |
| total_bytes (lower better) | 5.226e+07 [5.113e+07, 5.336e+07] | 5.291e+07 [5.174e+07, 5.407e+07] | 5.197e+07 [5.079e+07, 5.312e+07] | 5.39e+07 [5.277e+07, 5.5e+07] | 5.596e+07 [5.492e+07, 5.699e+07] | 6.504e+05 [3.797e+05, 9.151e+05] | -2.91e+05 [-5.722e+05, -1.649e+04] | 1.641e+06 [1.394e+06, 1.887e+06] | 3.703e+06 [3.408e+06, 4.018e+06] |
| ssim_db_mean | 18.86 [18.77, 18.94] | 18.5 [18.39, 18.61] | 18.34 [18.23, 18.45] | 18.53 [18.43, 18.63] | 18.88 [18.79, 18.97] | 0.3555 [0.3259, 0.3856] | 0.5166 [0.4803, 0.5547] | 0.3292 [0.3059, 0.3523] | -0.02265 [-0.04154, -0.004278] |
| ssim_db_abs_change (lower better) | 0.691 [0.6859, 0.6961] | 0.8199 [0.812, 0.828] | 0.9094 [0.8977, 0.9213] | 0.7079 [0.7003, 0.7153] | 0.6713 [0.6638, 0.6795] | 0.1289 [0.1207, 0.1373] | 0.2184 [0.2049, 0.2319] | 0.01693 [0.01003, 0.02377] | -0.01967 [-0.02654, -0.01219] |
| puffer_objective | 17.99 [17.86, 18.11] | 17.42 [17.27, 17.56] | 17.23 [17.08, 17.38] | 16.8 [16.61, 16.99] | 15.54 [14.52, 16.32] | 0.5649 [0.5193, 0.6126] | 0.7522 [0.696, 0.8092] | 1.182 [1.08, 1.293] | 2.448 [1.745, 3.36] |
| ssim_db_switch_part (lower better) | 0.1577 [0.1549, 0.1606] | 0.2745 [0.2663, 0.2829] | 0.3852 [0.3702, 0.4002] | 0.3197 [0.3126, 0.3268] | 0.3207 [0.3114, 0.3305] | 0.1168 [0.1084, 0.1255] | 0.2275 [0.2124, 0.2429] | 0.162 [0.1547, 0.1695] | 0.163 [0.1533, 0.1731] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.03683 [0, 0.1854] | 1.277 [1.04, 1.514] | 0.9388 [0.7398, 1.133] | 7.074 [6.567, 7.527] | 11.6 [10.83, 12.26] | 1.24 (ub 1.426) | 0.902 (ub 1.035) | 7.037 (ub 7.379) | 11.56 (ub 12.09) |
| stall_duration_s_p99 | 10.65 [7.912, 19.62] | 10.96 [8.126, 17.27] | 7.118 [5.264, 11.89] | 21.98 [17.62, 33.09] | 41.4 [32.77, 63.24] | 0.3187 (ub 2.299) | -3.528 (ub -1.193) | 11.33 (ub 17.92) | 30.76 (ub 40.41) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 290.1 [262.7, 318.2], p 0.0001 | 364.8 [332.7, 397.1], p 0.0001 | 559.8 [531.4, 588.4], p 0.0001 | 546.8 [438.5, 688.9], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 396.8 [362.7, 431.9], p 0.0001 | 517.7 [475.7, 560.6], p 0.0001 | 947.4 [910.7, 985.3], p 0.0001 | 1015 [898.1, 1168], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 302.6 [273.9, 332.1], p 0.0001 | 368 [334.5, 401.2], p 0.0001 | 687.4 [648.7, 727.8], p 0.0001 | 922.5 [709.7, 1201], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 237.4 [214, 261.5], p 0.0001 | 296.1 [268.7, 323.5], p 0.0001 | 460.8 [435.4, 486.6], p 0.0001 | 476.8 [369.4, 618], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
