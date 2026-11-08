# R19 simulator development check (r19d_f15, none_j0, 2000 windows): PASS

Candidate R19_r19d_f15_none_j0_halfA. 2000 windows, 1894 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 6.72. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 294.7 | 20.76 | True |
| dashjs_throughput:rebuffer_ratio | 0.002032 | 6.72 | True |
| dashjs_throughput:vmaf_mean | 2.64 | 23.83 | True |
| dashjs_bola:yin_qoe_bitrate | 369.3 | 22.28 | True |
| dashjs_bola:vmaf_mean | 4.143 | 30.03 | True |
| robustmpc:yin_qoe_bitrate | 564.3 | 39.28 | True |
| robustmpc:rebuffer_ratio | 0.01849 | 22.22 | True |
| robustmpc:vmaf_mean | 2.186 | 24.44 | True |
| fugu:yin_qoe_bitrate | 551.3 | 8.48 | True |
| fugu:rebuffer_ratio | 0.03616 | 27.52 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0006428 | 2.32 | - |
| (fugu:vmaf_mean, descriptive) | 0.2647 | 4.68 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -62.1, 95% CI [-81.49, -43.55]
- vmaf_p5 vs fugu: ML advantage -0.8606, 95% CI [-1.173, -0.5559]
- total_bytes vs dashjs_bola: ML advantage -3.214e+05, 95% CI [-6.021e+05, -4.81e+04]
- ssim_db_abs_change vs fugu: ML advantage -0.01918, 95% CI [-0.02603, -0.01172]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3983 | 3689 | 294.7 | [267.4, 322.7] | 14.19 | 20.76 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003874 | 0.005905 | 0.002032 | [0.001422, 0.002616] | 0.0003024 | 6.719 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.63 | 89.99 | 2.64 | [2.428, 2.86] | 0.1108 | 23.83 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3983 | 3614 | 369.3 | [337.2, 401.3] | 16.57 | 22.28 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.63 | 88.49 | 4.143 | [3.877, 4.416] | 0.138 | 30.03 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3983 | 3419 | 564.3 | [536.1, 592.8] | 14.37 | 39.28 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003874 | 0.02236 | 0.01849 | [0.01688, 0.02014] | 0.0008323 | 22.22 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.63 | 90.44 | 2.186 | [2.011, 2.36] | 0.08946 | 24.44 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3983 | 3432 | 551.3 | [442.9, 693.4] | 65 | 8.482 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003874 | 0.04004 | 0.03616 | [0.03358, 0.03878] | 0.001314 | 27.52 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003874 | 0.004516 | 0.0006428 | [8.139e-05, 0.00117] | 0.0002768 | 2.322 | 0.01210 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.63 | 92.37 | 0.2647 | [0.1533, 0.3723] | 0.05656 | 4.68 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 294.7 [267.4, 322.7] | -0.6503 [-26.21, 27.87] | 594.7 [555.3, 633.8] | n/a | 7.988 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002032 [0.001422, 0.002616] | 0.0002095 [7.475e-05, 0.0003752] | 0.003883 [0.002688, 0.005065] | n/a | 7.314 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.64 [2.428, 2.86] | 0.04952 [-0.03028, 0.1421] | 5.273 [4.913, 5.631] | n/a | 2.64 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 369.3 [337.2, 401.3] | 31.81 [0.3366, 65.56] | 712.3 [666.7, 757.5] | n/a | 10.22 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.143 [3.877, 4.416] | 0.3572 [0.2186, 0.5101] | 7.99 [7.598, 8.381] | n/a | 4.143 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 564.3 [536.1, 592.8] | 205.3 [186.9, 224.5] | 929.1 [888.5, 970.5] | n/a | 16.51 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01849 [0.01688, 0.02014] | 0.0005692 [0.0003035, 0.0008797] | 0.0367 [0.03394, 0.03954] | n/a | 66.57 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.186 [2.011, 2.36] | 0.03506 [-0.008766, 0.08118] | 4.372 [4.087, 4.665] | n/a | 2.186 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 551.3 [442.9, 693.4] | 76.07 [61.32, 90.09] | 1034 [813.3, 1315] | n/a | 16.06 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03616 [0.03358, 0.03878] | 0.0008966 [0.0005228, 0.001343] | 0.072 [0.06807, 0.07594] | n/a | 130.2 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 1008 | -0.6503 [-26.21, 27.87] | 0.0002095 [7.475e-05, 0.0003752] | 0.04952 [-0.03028, 0.1421] | 31.81 [0.3366, 65.56] | 0.3572 [0.2186, 0.5101] | 205.3 [186.9, 224.5] | 0.0005692 [0.0003035, 0.0008797] | 0.03506 [-0.008766, 0.08118] | 76.07 [61.32, 90.09] | 0.0008966 [0.0005228, 0.001343] |
| slow | 992 | 594.7 [555.3, 633.8] | 0.003883 [0.002688, 0.005065] | 5.273 [4.913, 5.631] | 712.3 [666.7, 757.5] | 7.99 [7.598, 8.381] | 929.1 [888.5, 970.5] | 0.0367 [0.03394, 0.03954] | 4.372 [4.087, 4.665] | 1034 [813.3, 1315] | 0.072 [0.06807, 0.07594] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3983 [3889, 4075] | 3689 [3581, 3793] | 3614 [3505, 3721] | 3419 [3311, 3526] | 3432 [3242, 3600] | 294.7 [267.4, 322.7] | 369.3 [337.2, 401.3] | 564.3 [536.1, 592.8] | 551.3 [442.9, 693.4] |
| rebuffer_ratio (lower better) | 0.003874 [0.002827, 0.005074] | 0.005905 [0.00485, 0.007101] | 0.004516 [0.00357, 0.00561] | 0.02236 [0.02046, 0.0244] | 0.04004 [0.03685, 0.04337] | 0.002032 [0.001422, 0.002616] | 0.0006428 [8.139e-05, 0.00117] | 0.01849 [0.01688, 0.02014] | 0.03616 [0.03358, 0.03878] |
| vmaf_mean | 92.63 [92.22, 93.03] | 89.99 [89.43, 90.55] | 88.49 [87.91, 89.06] | 90.44 [89.92, 90.97] | 92.37 [91.94, 92.79] | 2.64 [2.428, 2.86] | 4.143 [3.877, 4.416] | 2.186 [2.011, 2.36] | 0.2647 [0.1533, 0.3723] |
| p1203_o46 | 4.049 [4.015, 4.082] | 3.763 [3.722, 3.804] | 3.696 [3.652, 3.738] | 3.587 [3.541, 3.633] | 3.506 [3.454, 3.557] | 0.2852 [0.2649, 0.3057] | 0.3527 [0.3279, 0.3779] | 0.4615 [0.4354, 0.4879] | 0.5423 [0.5101, 0.575] |
| stall_count (lower better) | 0.418 [0.3073, 0.5395] | 0.7465 [0.6422, 0.8663] | 0.5905 [0.4926, 0.7023] | 1.821 [1.683, 1.97] | 3.784 [3.558, 4.019] | 0.3285 [0.2549, 0.3987] | 0.1725 [0.1041, 0.2349] | 1.403 [1.299, 1.51] | 3.366 [3.176, 3.561] |
| stall_duration_s (lower better) | 0.4848 [0.3308, 0.6654] | 0.6903 [0.5385, 0.868] | 0.5364 [0.3955, 0.7049] | 2.574 [2.294, 2.888] | 6.708 [4.823, 9.162] | 0.2055 [0.1358, 0.2713] | 0.05158 [-0.01324, 0.1121] | 2.089 [1.858, 2.349] | 6.224 [4.465, 8.509] |
| startup_time_s (lower better) | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6586 [0.5979, 0.7241] | 0.6586 [0.5979, 0.7241] | 0 [0, 0] | 0 [0, 0] | 0.03591 [0.01957, 0.05422] | 0.03591 [0.01957, 0.05422] |
| delivered_bitrate_kbps | 4154 [4065, 4241] | 3924 [3823, 4023] | 3862 [3760, 3963] | 3917 [3821, 4011] | 4216 [4124, 4307] | 230.3 [205.9, 254.9] | 291.8 [264.4, 319.1] | 237.2 [218.4, 256.3] | -62.1 [-81.49, -43.55] |
| switch_count (lower better) | 4.156 [3.987, 4.326] | 5.348 [5.104, 5.592] | 6.801 [6.466, 7.14] | 12.13 [11.78, 12.48] | 13 [12.57, 13.42] | 1.192 [0.9965, 1.388] | 2.646 [2.362, 2.932] | 7.974 [7.696, 8.267] | 8.841 [8.511, 9.176] |
| switch_magnitude_rungs (lower better) | 6.721 [6.565, 6.879] | 10.02 [9.665, 10.37] | 13.34 [12.78, 13.9] | 16.5 [16.13, 16.88] | 17.7 [17.21, 18.21] | 3.298 [2.99, 3.617] | 6.619 [6.101, 7.143] | 9.784 [9.446, 10.13] | 10.98 [10.53, 11.45] |
| switch_magnitude_kbps (lower better) | 6146 [6001, 6292] | 8811 [8490, 9138] | 9967 [9577, 1.036e+04] | 1.584e+04 [1.547e+04, 1.621e+04] | 1.786e+04 [1.734e+04, 1.838e+04] | 2666 [2394, 2948] | 3821 [3483, 4170] | 9690 [9357, 1.003e+04] | 1.171e+04 [1.123e+04, 1.221e+04] |
| yin_qoe_vmaf | 88.2 [87.42, 88.93] | 84.3 [83.39, 85.17] | 81.97 [81.04, 82.86] | 80.8 [79.64, 81.93] | 74.75 [69.58, 78.81] | 3.902 [3.6, 4.216] | 6.231 [5.831, 6.64] | 7.395 [6.815, 8.006] | 13.45 [9.916, 18.03] |
| worst_stall_s (lower better) | 0.1916 [0.1489, 0.2395] | 0.3398 [0.2925, 0.39] | 0.2719 [0.2358, 0.3113] | 1.403 [1.219, 1.628] | 1.953 [1.679, 2.277] | 0.1482 [0.1053, 0.19] | 0.08031 [0.03852, 0.1199] | 1.212 [1.034, 1.432] | 1.762 [1.504, 2.065] |
| worst_segment_vmaf | 62.82 [62.28, 63.34] | 57.29 [56.51, 58.06] | 45.01 [43.95, 46.05] | 57.61 [56.87, 58.34] | 62.04 [61.44, 62.62] | 5.535 [5.016, 6.06] | 17.82 [16.86, 18.78] | 5.217 [4.705, 5.735] | 0.7843 [0.5231, 1.043] |
| vmaf_p5 | 84.19 [83.41, 84.97] | 79.24 [78.23, 80.25] | 69.53 [68.24, 70.79] | 79.28 [78.29, 80.28] | 85.05 [84.23, 85.86] | 4.95 [4.443, 5.459] | 14.66 [13.8, 15.52] | 4.905 [4.389, 5.423] | -0.8606 [-1.173, -0.5559] |
| worst_segment_bitrate_kbps | 545.5 [539, 551.8] | 474.6 [465.5, 483.3] | 371.1 [360.2, 381.8] | 468.3 [459, 477.7] | 531.1 [524, 538.4] | 70.95 [64.82, 77.24] | 174.4 [164.5, 184.3] | 77.16 [70.49, 83.94] | 14.39 [11.41, 17.36] |
| worst_switch_step_rungs (lower better) | 3.216 [3.15, 3.283] | 3.978 [3.91, 4.045] | 4.481 [4.415, 4.547] | 3.769 [3.701, 3.839] | 3.999 [3.937, 4.06] | 0.762 [0.7155, 0.8079] | 1.264 [1.199, 1.328] | 0.553 [0.5073, 0.6008] | 0.783 [0.7403, 0.8269] |
| redownload_bytes (lower better) | 3.198e+05 [3.052e+05, 3.346e+05] | 2.719e+06 [2.547e+06, 2.892e+06] | 2.837e+06 [2.658e+06, 3.018e+06] | 3.748e+06 [3.564e+06, 3.934e+06] | 2.156e+06 [2.022e+06, 2.29e+06] | 2.399e+06 [2.221e+06, 2.578e+06] | 2.517e+06 [2.334e+06, 2.702e+06] | 3.428e+06 [3.239e+06, 3.62e+06] | 1.837e+06 [1.697e+06, 1.976e+06] |
| total_bytes (lower better) | 5.229e+07 [5.116e+07, 5.339e+07] | 5.291e+07 [5.174e+07, 5.407e+07] | 5.197e+07 [5.079e+07, 5.312e+07] | 5.39e+07 [5.277e+07, 5.5e+07] | 5.596e+07 [5.492e+07, 5.699e+07] | 6.2e+05 [3.517e+05, 8.847e+05] | -3.214e+05 [-6.021e+05, -4.81e+04] | 1.61e+06 [1.363e+06, 1.857e+06] | 3.673e+06 [3.377e+06, 3.986e+06] |
| ssim_db_mean | 18.86 [18.78, 18.95] | 18.5 [18.39, 18.61] | 18.34 [18.23, 18.45] | 18.53 [18.43, 18.63] | 18.88 [18.79, 18.97] | 0.3609 [0.3315, 0.3909] | 0.522 [0.4858, 0.5597] | 0.3346 [0.3116, 0.3575] | -0.01726 [-0.03607, 0.001072] |
| ssim_db_abs_change (lower better) | 0.6905 [0.6854, 0.6956] | 0.8199 [0.812, 0.828] | 0.9094 [0.8977, 0.9213] | 0.7079 [0.7003, 0.7153] | 0.6713 [0.6638, 0.6795] | 0.1294 [0.1213, 0.1378] | 0.2189 [0.2054, 0.2323] | 0.01742 [0.01053, 0.02426] | -0.01918 [-0.02603, -0.01172] |
| puffer_objective | 17.99 [17.86, 18.11] | 17.42 [17.27, 17.56] | 17.23 [17.08, 17.38] | 16.8 [16.61, 16.99] | 15.54 [14.52, 16.32] | 0.5699 [0.5245, 0.6173] | 0.7572 [0.7015, 0.8141] | 1.187 [1.085, 1.298] | 2.453 [1.75, 3.366] |
| ssim_db_switch_part (lower better) | 0.1577 [0.1549, 0.1606] | 0.2745 [0.2663, 0.2829] | 0.3852 [0.3702, 0.4002] | 0.3197 [0.3126, 0.3268] | 0.3207 [0.3114, 0.3305] | 0.1168 [0.1084, 0.1254] | 0.2275 [0.2124, 0.2429] | 0.162 [0.1546, 0.1694] | 0.1629 [0.1533, 0.1731] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.04204 [0, 0.1919] | 1.277 [1.04, 1.514] | 0.9388 [0.7398, 1.133] | 7.074 [6.567, 7.527] | 11.6 [10.83, 12.26] | 1.235 (ub 1.424) | 0.8968 (ub 1.032) | 7.032 (ub 7.376) | 11.56 (ub 12.09) |
| stall_duration_s_p99 | 10.65 [7.912, 20.26] | 10.96 [8.126, 17.27] | 7.118 [5.264, 11.89] | 21.98 [17.62, 33.09] | 41.4 [32.77, 63.24] | 0.3187 (ub 2.299) | -3.528 (ub -1.193) | 11.33 (ub 17.92) | 30.76 (ub 40.41) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 294.7 [267.4, 322.7], p 0.0001 | 369.3 [337.2, 401.3], p 0.0001 | 564.3 [536.1, 592.8], p 0.0001 | 551.3 [442.9, 693.4], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 401.3 [367.3, 436.4], p 0.0001 | 522.2 [480.1, 564.9], p 0.0001 | 951.9 [915.3, 989.8], p 0.0001 | 1020 [902.4, 1172], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 307 [278.4, 336.3], p 0.0001 | 372.4 [339, 405.5], p 0.0001 | 691.8 [653.1, 732.1], p 0.0001 | 926.9 [713.9, 1206], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 240.9 [217.6, 264.8], p 0.0001 | 299.6 [272.3, 326.8], p 0.0001 | 464.3 [438.9, 489.9], p 0.0001 | 480.2 [372.8, 621.8], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
