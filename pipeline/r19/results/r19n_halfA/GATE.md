# R19 simulator development check (r19n, none_j0, 2000 windows): FAIL

Candidate R19_r19n_none_j0_halfA. 2000 windows, 1894 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 6.44. analysis14 gate: primary_all_rejected True, secondary_ok False (3 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 319 | 22.94 | True |
| dashjs_throughput:rebuffer_ratio | 0.002015 | 6.44 | True |
| dashjs_throughput:vmaf_mean | 2.783 | 24.65 | True |
| dashjs_bola:yin_qoe_bitrate | 393.7 | 24.16 | True |
| dashjs_bola:vmaf_mean | 4.286 | 30.78 | True |
| robustmpc:yin_qoe_bitrate | 588.7 | 41.91 | True |
| robustmpc:rebuffer_ratio | 0.01847 | 22.29 | True |
| robustmpc:vmaf_mean | 2.329 | 25.58 | True |
| fugu:yin_qoe_bitrate | 575.6 | 8.91 | True |
| fugu:rebuffer_ratio | 0.03614 | 27.56 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0006255 | 2.17 | - |
| (fugu:vmaf_mean, descriptive) | 0.4076 | 7.37 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -36.02, 95% CI [-55.37, -17.78]
- vmaf_p5 vs fugu: ML advantage -0.2742, 95% CI [-0.5439, -0.007086]
- total_bytes vs dashjs_bola: ML advantage -5.061e+05, 95% CI [-7.867e+05, -2.35e+05]
- ssim_db_abs_change vs fugu: ML advantage -0.0181, 95% CI [-0.02494, -0.0107]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4008 | 3689 | 319 | [292.3, 346.3] | 13.9 | 22.94 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003891 | 0.005905 | 0.002015 | [0.001386, 0.002621] | 0.0003127 | 6.442 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.77 | 89.99 | 2.783 | [2.565, 3.008] | 0.1129 | 24.65 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4008 | 3614 | 393.7 | [362.2, 425.4] | 16.29 | 24.16 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.77 | 88.49 | 4.286 | [4.019, 4.561] | 0.1392 | 30.78 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4008 | 3419 | 588.7 | [561.1, 616.5] | 14.05 | 41.91 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003891 | 0.02236 | 0.01847 | [0.01688, 0.02011] | 0.0008287 | 22.29 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.77 | 90.44 | 2.329 | [2.149, 2.506] | 0.09104 | 25.58 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4008 | 3432 | 575.6 | [468, 717.5] | 64.63 | 8.906 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003891 | 0.04004 | 0.03614 | [0.03356, 0.03878] | 0.001312 | 27.56 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003891 | 0.004516 | 0.0006255 | [4.143e-05, 0.00117] | 0.0002888 | 2.166 | 0.01850 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.77 | 92.37 | 0.4076 | [0.2993, 0.5143] | 0.05531 | 7.369 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 319 [292.3, 346.3] | 43.23 [17.68, 71.41] | 599.2 [559.5, 637.8] | n/a | 8.648 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002015 [0.001386, 0.002621] | 0.0002287 [0.0001108, 0.0003821] | 0.003829 [0.002596, 0.005031] | n/a | 7.252 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.783 [2.565, 3.008] | 0.1487 [0.06188, 0.2547] | 5.46 [5.094, 5.828] | n/a | 2.783 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 393.7 [362.2, 425.4] | 75.69 [44.85, 109.6] | 716.8 [671.7, 761.5] | n/a | 10.89 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.286 [4.019, 4.561] | 0.4564 [0.3126, 0.616] | 8.177 [7.778, 8.569] | n/a | 4.286 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 588.7 [561.1, 616.5] | 249.2 [231.4, 267.7] | 933.6 [893.1, 975] | n/a | 17.22 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01847 [0.01688, 0.02011] | 0.0005884 [0.0003128, 0.0009154] | 0.03665 [0.03388, 0.0395] | n/a | 66.51 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.329 [2.149, 2.506] | 0.1343 [0.09693, 0.1772] | 4.559 [4.267, 4.86] | n/a | 2.329 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 575.6 [468, 717.5] | 119.9 [105.2, 133.9] | 1039 [818.7, 1319] | n/a | 16.77 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03614 [0.03356, 0.03878] | 0.0009158 [0.0005277, 0.001381] | 0.07194 [0.06805, 0.07589] | n/a | 130.1 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 1008 | 43.23 [17.68, 71.41] | 0.0002287 [0.0001108, 0.0003821] | 0.1487 [0.06188, 0.2547] | 75.69 [44.85, 109.6] | 0.4564 [0.3126, 0.616] | 249.2 [231.4, 267.7] | 0.0005884 [0.0003128, 0.0009154] | 0.1343 [0.09693, 0.1772] | 119.9 [105.2, 133.9] | 0.0009158 [0.0005277, 0.001381] |
| slow | 992 | 599.2 [559.5, 637.8] | 0.003829 [0.002596, 0.005031] | 5.46 [5.094, 5.828] | 716.8 [671.7, 761.5] | 8.177 [7.778, 8.569] | 933.6 [893.1, 975] | 0.03665 [0.03388, 0.0395] | 4.559 [4.267, 4.86] | 1039 [818.7, 1319] | 0.07194 [0.06805, 0.07589] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4008 [3913, 4101] | 3689 [3581, 3793] | 3614 [3505, 3721] | 3419 [3311, 3526] | 3432 [3242, 3600] | 319 [292.3, 346.3] | 393.7 [362.2, 425.4] | 588.7 [561.1, 616.5] | 575.6 [468, 717.5] |
| rebuffer_ratio (lower better) | 0.003891 [0.002841, 0.005087] | 0.005905 [0.00485, 0.007101] | 0.004516 [0.00357, 0.00561] | 0.02236 [0.02046, 0.0244] | 0.04004 [0.03685, 0.04337] | 0.002015 [0.001386, 0.002621] | 0.0006255 [4.143e-05, 0.00117] | 0.01847 [0.01688, 0.02011] | 0.03614 [0.03356, 0.03878] |
| vmaf_mean | 92.77 [92.38, 93.16] | 89.99 [89.43, 90.55] | 88.49 [87.91, 89.06] | 90.44 [89.92, 90.97] | 92.37 [91.94, 92.79] | 2.783 [2.565, 3.008] | 4.286 [4.019, 4.561] | 2.329 [2.149, 2.506] | 0.4076 [0.2993, 0.5143] |
| p1203_o46 | 4.054 [4.021, 4.087] | 3.763 [3.722, 3.804] | 3.696 [3.652, 3.738] | 3.587 [3.541, 3.633] | 3.506 [3.454, 3.557] | 0.2908 [0.2706, 0.3112] | 0.3583 [0.3335, 0.3833] | 0.467 [0.4409, 0.4932] | 0.5478 [0.516, 0.5805] |
| stall_count (lower better) | 0.45 [0.3323, 0.5823] | 0.7465 [0.6422, 0.8663] | 0.5905 [0.4926, 0.7023] | 1.821 [1.683, 1.97] | 3.784 [3.558, 4.019] | 0.2965 [0.2049, 0.3785] | 0.1405 [0.05419, 0.2144] | 1.371 [1.259, 1.483] | 3.334 [3.144, 3.53] |
| stall_duration_s (lower better) | 0.4848 [0.3321, 0.664] | 0.6903 [0.5385, 0.868] | 0.5364 [0.3955, 0.7049] | 2.574 [2.294, 2.888] | 6.708 [4.823, 9.162] | 0.2055 [0.1336, 0.2736] | 0.05154 [-0.01526, 0.1133] | 2.089 [1.859, 2.349] | 6.224 [4.461, 8.506] |
| startup_time_s (lower better) | 0.6586 [0.5979, 0.7241] | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6586 [0.5979, 0.7241] | 0.6586 [0.5979, 0.7241] | -0.03591 [-0.05422, -0.01957] | -0.03591 [-0.05422, -0.01957] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4180 [4090, 4268] | 3924 [3823, 4023] | 3862 [3760, 3963] | 3917 [3821, 4011] | 4216 [4124, 4307] | 256.3 [232.7, 280.4] | 317.9 [290.9, 345] | 263.3 [244.9, 281.9] | -36.02 [-55.37, -17.78] |
| switch_count (lower better) | 4.021 [3.845, 4.2] | 5.348 [5.104, 5.592] | 6.801 [6.466, 7.14] | 12.13 [11.78, 12.48] | 13 [12.57, 13.42] | 1.327 [1.128, 1.524] | 2.78 [2.498, 3.067] | 8.109 [7.83, 8.393] | 8.976 [8.649, 9.303] |
| switch_magnitude_rungs (lower better) | 6.79 [6.633, 6.95] | 10.02 [9.665, 10.37] | 13.34 [12.78, 13.9] | 16.5 [16.13, 16.88] | 17.7 [17.21, 18.21] | 3.229 [2.916, 3.551] | 6.55 [6.027, 7.076] | 9.715 [9.375, 10.06] | 10.91 [10.46, 11.37] |
| switch_magnitude_kbps (lower better) | 6178 [6033, 6325] | 8811 [8490, 9138] | 9967 [9577, 1.036e+04] | 1.584e+04 [1.547e+04, 1.621e+04] | 1.786e+04 [1.734e+04, 1.838e+04] | 2634 [2362, 2915] | 3789 [3453, 4138] | 9658 [9323, 9999] | 1.168e+04 [1.12e+04, 1.217e+04] |
| yin_qoe_vmaf | 88.25 [87.46, 89] | 84.3 [83.39, 85.17] | 81.97 [81.04, 82.86] | 80.8 [79.64, 81.93] | 74.75 [69.58, 78.81] | 3.956 [3.652, 4.275] | 6.285 [5.882, 6.698] | 7.449 [6.883, 8.064] | 13.5 [9.984, 18.08] |
| worst_stall_s (lower better) | 0.1875 [0.1464, 0.2341] | 0.3398 [0.2925, 0.39] | 0.2719 [0.2358, 0.3113] | 1.403 [1.219, 1.628] | 1.953 [1.679, 2.277] | 0.1523 [0.1111, 0.192] | 0.08445 [0.04272, 0.1232] | 1.216 [1.039, 1.438] | 1.766 [1.507, 2.07] |
| worst_segment_vmaf | 63.12 [62.63, 63.6] | 57.29 [56.51, 58.06] | 45.01 [43.95, 46.05] | 57.61 [56.87, 58.34] | 62.04 [61.44, 62.62] | 5.832 [5.308, 6.359] | 18.11 [17.16, 19.06] | 5.514 [5.012, 6.017] | 1.081 [0.8344, 1.331] |
| vmaf_p5 | 84.77 [84.03, 85.52] | 79.24 [78.23, 80.25] | 69.53 [68.24, 70.79] | 79.28 [78.29, 80.28] | 85.05 [84.23, 85.86] | 5.536 [5.033, 6.05] | 15.24 [14.39, 16.1] | 5.491 [4.995, 5.984] | -0.2742 [-0.5439, -0.007086] |
| worst_segment_bitrate_kbps | 547 [540.7, 553.2] | 474.6 [465.5, 483.3] | 371.1 [360.2, 381.8] | 468.3 [459, 477.7] | 531.1 [524, 538.4] | 72.49 [66.42, 78.83] | 176 [166.2, 185.7] | 78.7 [72.14, 85.53] | 15.93 [13.03, 18.82] |
| worst_switch_step_rungs (lower better) | 3.419 [3.348, 3.491] | 3.978 [3.91, 4.045] | 4.481 [4.415, 4.547] | 3.769 [3.701, 3.839] | 3.999 [3.937, 4.06] | 0.5595 [0.5122, 0.6073] | 1.062 [0.9914, 1.131] | 0.3505 [0.3049, 0.3969] | 0.5805 [0.5391, 0.6228] |
| redownload_bytes (lower better) | 1.848e+05 [1.754e+05, 1.944e+05] | 2.719e+06 [2.547e+06, 2.892e+06] | 2.837e+06 [2.658e+06, 3.018e+06] | 3.748e+06 [3.564e+06, 3.934e+06] | 2.156e+06 [2.022e+06, 2.29e+06] | 2.534e+06 [2.361e+06, 2.709e+06] | 2.652e+06 [2.474e+06, 2.834e+06] | 3.563e+06 [3.379e+06, 3.75e+06] | 1.972e+06 [1.836e+06, 2.106e+06] |
| total_bytes (lower better) | 5.247e+07 [5.134e+07, 5.358e+07] | 5.291e+07 [5.174e+07, 5.407e+07] | 5.197e+07 [5.079e+07, 5.312e+07] | 5.39e+07 [5.277e+07, 5.5e+07] | 5.596e+07 [5.492e+07, 5.699e+07] | 4.353e+05 [1.643e+05, 6.982e+05] | -5.061e+05 [-7.867e+05, -2.35e+05] | 1.426e+06 [1.181e+06, 1.675e+06] | 3.488e+06 [3.188e+06, 3.801e+06] |
| ssim_db_mean | 18.9 [18.81, 18.98] | 18.5 [18.39, 18.61] | 18.34 [18.23, 18.45] | 18.53 [18.43, 18.63] | 18.88 [18.79, 18.97] | 0.3967 [0.3681, 0.4261] | 0.5578 [0.5222, 0.595] | 0.3704 [0.348, 0.3924] | 0.01855 [8.394e-05, 0.03631] |
| ssim_db_abs_change (lower better) | 0.6894 [0.6843, 0.6946] | 0.8199 [0.812, 0.828] | 0.9094 [0.8977, 0.9213] | 0.7079 [0.7003, 0.7153] | 0.6713 [0.6638, 0.6795] | 0.1305 [0.1223, 0.1389] | 0.22 [0.2066, 0.2332] | 0.01849 [0.01165, 0.02533] | -0.0181 [-0.02494, -0.0107] |
| puffer_objective | 18.03 [17.9, 18.15] | 17.42 [17.27, 17.56] | 17.23 [17.08, 17.38] | 16.8 [16.61, 16.99] | 15.54 [14.52, 16.32] | 0.6068 [0.561, 0.6541] | 0.794 [0.7383, 0.8502] | 1.224 [1.123, 1.335] | 2.49 [1.785, 3.404] |
| ssim_db_switch_part (lower better) | 0.16 [0.1571, 0.163] | 0.2745 [0.2663, 0.2829] | 0.3852 [0.3702, 0.4002] | 0.3197 [0.3126, 0.3268] | 0.3207 [0.3114, 0.3305] | 0.1145 [0.1061, 0.1232] | 0.2252 [0.21, 0.2406] | 0.1597 [0.1524, 0.1671] | 0.1607 [0.1512, 0.1708] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.07832 [0, 0.3113] | 1.277 [1.04, 1.514] | 0.9388 [0.7398, 1.133] | 7.074 [6.567, 7.527] | 11.6 [10.83, 12.26] | 1.198 (ub 1.385) | 0.8605 (ub 0.9993) | 6.996 (ub 7.327) | 11.52 (ub 12.02) |
| stall_duration_s_p99 | 11.16 [8.112, 14.12] | 10.96 [8.126, 17.27] | 7.118 [5.264, 11.89] | 21.98 [17.62, 33.09] | 41.4 [32.77, 63.24] | -0.1974 (ub 2.193) | -4.044 (ub -1.435) | 10.81 (ub 17.39) | 30.24 (ub 40.24) |
| stall_duration_s_max | 84.34 [53.85, 84.34] | 85.29 [54.33, 85.29] | 85.29 [54.33, 85.29] | 172.1 [68.65, 172.1] | 1456 [448.8, 1456] | 0.9472 (ub 1.013) | 0.9472 (ub 1.013) | 87.79 (ub 110.5) | 1371 (ub 1371) |
| startup_time_s_p90 | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 7.208 [5.67, 9.487] | 6.086 [4.311, 7.461] | 6.086 [4.311, 7.461] | 7.208 [5.67, 9.487] | 7.208 [5.67, 9.487] | -1.122 (ub -0.01187) | -1.122 (ub -0.01187) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 21.07 [15.61, 21.07] | 18.18 [14.42, 18.18] | 18.18 [14.42, 18.18] | 21.07 [15.61, 21.07] | 21.07 [15.61, 21.07] | -2.888 (ub 0) | -2.888 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 3)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / startup_time_s / dashjs_throughput: ML advantage -0.03591, p 2.4e-05, Holm 0.0019
- pooled / startup_time_s / dashjs_bola: ML advantage -0.03591, p 2.4e-05, Holm 0.0019
- pooled / total_bytes / dashjs_bola: ML advantage -5.061e+05, p 0.00016, Holm 0.013
(uncorrected one-sided 0.05 cells, descriptive: 5 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 319 [292.3, 346.3], p 0.0001 | 393.7 [362.2, 425.4], p 0.0001 | 588.7 [561.1, 616.5], p 0.0001 | 575.6 [468, 717.5], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 424.3 [390.9, 458.5], p 0.0001 | 545.2 [503.6, 587.9], p 0.0001 | 975 [939, 1012], p 0.0001 | 1043 [926.2, 1195], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 329.2 [301, 357.9], p 0.0001 | 394.6 [361.7, 427.7], p 0.0001 | 714 [676.2, 753.8], p 0.0001 | 949 [737.3, 1227], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 261.2 [238.2, 284.7], p 0.0001 | 319.9 [293.1, 347], p 0.0001 | 484.6 [459.9, 510], p 0.0001 | 500.5 [393.5, 641.9], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
