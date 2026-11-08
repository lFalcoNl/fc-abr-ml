# R19 simulator development check (r19h, none_j0, 2000 windows): PASS

Candidate R19_r19h_none_j0_halfA. 2000 windows, 1894 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 6.26. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 306.6 | 21.81 | True |
| dashjs_throughput:rebuffer_ratio | 0.002002 | 6.26 | True |
| dashjs_throughput:vmaf_mean | 2.666 | 24.11 | True |
| dashjs_bola:yin_qoe_bitrate | 381.2 | 23.20 | True |
| dashjs_bola:vmaf_mean | 4.169 | 30.29 | True |
| robustmpc:yin_qoe_bitrate | 576.2 | 40.66 | True |
| robustmpc:rebuffer_ratio | 0.01846 | 22.52 | True |
| robustmpc:vmaf_mean | 2.212 | 24.87 | True |
| fugu:yin_qoe_bitrate | 563.2 | 8.67 | True |
| fugu:rebuffer_ratio | 0.03613 | 27.62 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0006132 | 2.09 | - |
| (fugu:vmaf_mean, descriptive) | 0.2903 | 5.17 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -50.3, 95% CI [-69.79, -31.93]
- vmaf_p5 vs fugu: ML advantage -0.8054, 95% CI [-1.119, -0.5026]
- total_bytes vs dashjs_bola: ML advantage -2.94e+05, 95% CI [-5.738e+05, -1.995e+04]
- ssim_db_abs_change vs fugu: ML advantage -0.01833, 95% CI [-0.02518, -0.01088]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3995 | 3689 | 306.6 | [279.6, 334.2] | 14.05 | 21.81 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003903 | 0.005905 | 0.002002 | [0.001357, 0.002611] | 0.0003199 | 6.259 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.66 | 89.99 | 2.666 | [2.453, 2.885] | 0.1106 | 24.11 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3995 | 3614 | 381.2 | [349.5, 413.2] | 16.43 | 23.2 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.66 | 88.49 | 4.169 | [3.905, 4.441] | 0.1376 | 30.29 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3995 | 3419 | 576.2 | [548.4, 604.2] | 14.17 | 40.66 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003903 | 0.02236 | 0.01846 | [0.01687, 0.02009] | 0.0008198 | 22.52 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.66 | 90.44 | 2.212 | [2.039, 2.384] | 0.08892 | 24.87 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3995 | 3432 | 563.2 | [455, 705.7] | 64.94 | 8.672 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003903 | 0.04004 | 0.03613 | [0.03358, 0.03876] | 0.001308 | 27.62 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003903 | 0.004516 | 0.0006132 | [1.85e-05, 0.00117] | 0.0002941 | 2.085 | 0.02190 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.66 | 92.37 | 0.2903 | [0.179, 0.3979] | 0.05618 | 5.167 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 306.6 [279.6, 334.2] | 21.83 [-3.516, 50.19] | 595.9 [555.9, 634.7] | n/a | 8.311 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002002 [0.001357, 0.002611] | 0.0002372 [0.0001136, 0.000397] | 0.003796 [0.00252, 0.005031] | n/a | 7.208 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.666 [2.453, 2.885] | 0.09359 [0.01386, 0.1863] | 5.28 [4.921, 5.639] | n/a | 2.666 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 381.2 [349.5, 413.2] | 54.29 [23.29, 87.79] | 713.5 [667.9, 758.8] | n/a | 10.55 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.169 [3.905, 4.441] | 0.4012 [0.2627, 0.5529] | 7.997 [7.606, 8.388] | n/a | 4.169 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 576.2 [548.4, 604.2] | 227.8 [209.5, 247.2] | 930.2 [890, 971.4] | n/a | 16.85 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01846 [0.01687, 0.02009] | 0.0005969 [0.0003268, 0.0009162] | 0.03661 [0.0339, 0.03938] | n/a | 66.46 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.212 [2.039, 2.384] | 0.07913 [0.03559, 0.1251] | 4.379 [4.096, 4.672] | n/a | 2.212 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 563.2 [455, 705.7] | 98.55 [83.39, 112.9] | 1035 [814.3, 1317] | n/a | 16.41 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03613 [0.03358, 0.03876] | 0.0009242 [0.0005363, 0.001382] | 0.07191 [0.06804, 0.07581] | n/a | 130.1 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 1008 | 21.83 [-3.516, 50.19] | 0.0002372 [0.0001136, 0.000397] | 0.09359 [0.01386, 0.1863] | 54.29 [23.29, 87.79] | 0.4012 [0.2627, 0.5529] | 227.8 [209.5, 247.2] | 0.0005969 [0.0003268, 0.0009162] | 0.07913 [0.03559, 0.1251] | 98.55 [83.39, 112.9] | 0.0009242 [0.0005363, 0.001382] |
| slow | 992 | 595.9 [555.9, 634.7] | 0.003796 [0.00252, 0.005031] | 5.28 [4.921, 5.639] | 713.5 [667.9, 758.8] | 7.997 [7.606, 8.388] | 930.2 [890, 971.4] | 0.03661 [0.0339, 0.03938] | 4.379 [4.096, 4.672] | 1035 [814.3, 1317] | 0.07191 [0.06804, 0.07581] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3995 [3900, 4088] | 3689 [3581, 3793] | 3614 [3505, 3721] | 3419 [3311, 3526] | 3432 [3242, 3600] | 306.6 [279.6, 334.2] | 381.2 [349.5, 413.2] | 576.2 [548.4, 604.2] | 563.2 [455, 705.7] |
| rebuffer_ratio (lower better) | 0.003903 [0.002837, 0.00512] | 0.005905 [0.00485, 0.007101] | 0.004516 [0.00357, 0.00561] | 0.02236 [0.02046, 0.0244] | 0.04004 [0.03685, 0.04337] | 0.002002 [0.001357, 0.002611] | 0.0006132 [1.85e-05, 0.00117] | 0.01846 [0.01687, 0.02009] | 0.03613 [0.03358, 0.03876] |
| vmaf_mean | 92.66 [92.25, 93.05] | 89.99 [89.43, 90.55] | 88.49 [87.91, 89.06] | 90.44 [89.92, 90.97] | 92.37 [91.94, 92.79] | 2.666 [2.453, 2.885] | 4.169 [3.905, 4.441] | 2.212 [2.039, 2.384] | 0.2903 [0.179, 0.3979] |
| p1203_o46 | 4.051 [4.017, 4.084] | 3.763 [3.722, 3.804] | 3.696 [3.652, 3.738] | 3.587 [3.541, 3.633] | 3.506 [3.454, 3.557] | 0.2872 [0.267, 0.3075] | 0.3547 [0.33, 0.3796] | 0.4634 [0.4375, 0.4897] | 0.5442 [0.5123, 0.5769] |
| stall_count (lower better) | 0.4185 [0.3074, 0.5406] | 0.7465 [0.6422, 0.8663] | 0.5905 [0.4926, 0.7023] | 1.821 [1.683, 1.97] | 3.784 [3.558, 4.019] | 0.328 [0.254, 0.3983] | 0.172 [0.1038, 0.2341] | 1.403 [1.298, 1.508] | 3.365 [3.175, 3.562] |
| stall_duration_s (lower better) | 0.4902 [0.3338, 0.6739] | 0.6903 [0.5385, 0.868] | 0.5364 [0.3955, 0.7049] | 2.574 [2.294, 2.888] | 6.708 [4.823, 9.162] | 0.2001 [0.1253, 0.2699] | 0.04617 [-0.02445, 0.1104] | 2.083 [1.856, 2.338] | 6.218 [4.459, 8.505] |
| startup_time_s (lower better) | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6586 [0.5979, 0.7241] | 0.6586 [0.5979, 0.7241] | 0 [0, 0] | 0 [0, 0] | 0.03591 [0.01957, 0.05422] | 0.03591 [0.01957, 0.05422] |
| delivered_bitrate_kbps | 4166 [4076, 4253] | 3924 [3823, 4023] | 3862 [3760, 3963] | 3917 [3821, 4011] | 4216 [4124, 4307] | 242.1 [218, 266.5] | 303.6 [276.5, 330.9] | 249 [230.6, 267.9] | -50.3 [-69.79, -31.93] |
| switch_count (lower better) | 4.062 [3.89, 4.236] | 5.348 [5.104, 5.592] | 6.801 [6.466, 7.14] | 12.13 [11.78, 12.48] | 13 [12.57, 13.42] | 1.286 [1.092, 1.482] | 2.74 [2.458, 3.024] | 8.069 [7.794, 8.359] | 8.935 [8.608, 9.267] |
| switch_magnitude_rungs (lower better) | 6.724 [6.568, 6.883] | 10.02 [9.665, 10.37] | 13.34 [12.78, 13.9] | 16.5 [16.13, 16.88] | 17.7 [17.21, 18.21] | 3.295 [2.987, 3.613] | 6.615 [6.096, 7.141] | 9.78 [9.442, 10.13] | 10.98 [10.52, 11.44] |
| switch_magnitude_kbps (lower better) | 6149 [6004, 6296] | 8811 [8490, 9138] | 9967 [9577, 1.036e+04] | 1.584e+04 [1.547e+04, 1.621e+04] | 1.786e+04 [1.734e+04, 1.838e+04] | 2662 [2390, 2945] | 3818 [3480, 4170] | 9687 [9352, 1.003e+04] | 1.171e+04 [1.123e+04, 1.22e+04] |
| yin_qoe_vmaf | 88.22 [87.43, 88.95] | 84.3 [83.39, 85.17] | 81.97 [81.04, 82.86] | 80.8 [79.64, 81.93] | 74.75 [69.58, 78.81] | 3.921 [3.616, 4.237] | 6.249 [5.85, 6.66] | 7.414 [6.845, 8.022] | 13.47 [9.936, 18.07] |
| worst_stall_s (lower better) | 0.196 [0.1487, 0.2509] | 0.3398 [0.2925, 0.39] | 0.2719 [0.2358, 0.3113] | 1.403 [1.219, 1.628] | 1.953 [1.679, 2.277] | 0.1438 [0.08992, 0.1906] | 0.07596 [0.02424, 0.1208] | 1.207 [1.038, 1.421] | 1.757 [1.502, 2.059] |
| worst_segment_vmaf | 62.82 [62.28, 63.34] | 57.29 [56.51, 58.06] | 45.01 [43.95, 46.05] | 57.61 [56.87, 58.34] | 62.04 [61.44, 62.62] | 5.53 [5.01, 6.055] | 17.81 [16.86, 18.78] | 5.212 [4.7, 5.729] | 0.7792 [0.5167, 1.037] |
| vmaf_p5 | 84.24 [83.46, 85.03] | 79.24 [78.23, 80.25] | 69.53 [68.24, 70.79] | 79.28 [78.29, 80.28] | 85.05 [84.23, 85.86] | 5.005 [4.501, 5.513] | 14.71 [13.85, 15.58] | 4.96 [4.444, 5.478] | -0.8054 [-1.119, -0.5026] |
| worst_segment_bitrate_kbps | 545.5 [538.9, 551.8] | 474.6 [465.5, 483.3] | 371.1 [360.2, 381.8] | 468.3 [459, 477.7] | 531.1 [524, 538.4] | 70.94 [64.82, 77.26] | 174.4 [164.6, 184.2] | 77.14 [70.47, 83.96] | 14.38 [11.42, 17.35] |
| worst_switch_step_rungs (lower better) | 3.313 [3.244, 3.383] | 3.978 [3.91, 4.045] | 4.481 [4.415, 4.547] | 3.769 [3.701, 3.839] | 3.999 [3.937, 4.06] | 0.665 [0.6184, 0.7117] | 1.167 [1.1, 1.234] | 0.456 [0.4102, 0.5033] | 0.686 [0.6424, 0.7305] |
| redownload_bytes (lower better) | 1.509e+05 [1.377e+05, 1.646e+05] | 2.719e+06 [2.547e+06, 2.892e+06] | 2.837e+06 [2.658e+06, 3.018e+06] | 3.748e+06 [3.564e+06, 3.934e+06] | 2.156e+06 [2.022e+06, 2.29e+06] | 2.568e+06 [2.397e+06, 2.74e+06] | 2.686e+06 [2.508e+06, 2.866e+06] | 3.597e+06 [3.414e+06, 3.781e+06] | 2.006e+06 [1.872e+06, 2.139e+06] |
| total_bytes (lower better) | 5.226e+07 [5.113e+07, 5.336e+07] | 5.291e+07 [5.174e+07, 5.407e+07] | 5.197e+07 [5.079e+07, 5.312e+07] | 5.39e+07 [5.277e+07, 5.5e+07] | 5.596e+07 [5.492e+07, 5.699e+07] | 6.474e+05 [3.793e+05, 9.11e+05] | -2.94e+05 [-5.738e+05, -1.995e+04] | 1.638e+06 [1.391e+06, 1.884e+06] | 3.7e+06 [3.404e+06, 4.014e+06] |
| ssim_db_mean | 18.88 [18.79, 18.96] | 18.5 [18.39, 18.61] | 18.34 [18.23, 18.45] | 18.53 [18.43, 18.63] | 18.88 [18.79, 18.97] | 0.3754 [0.3466, 0.4051] | 0.5365 [0.5005, 0.5739] | 0.3491 [0.3264, 0.3717] | -0.002792 [-0.02154, 0.01559] |
| ssim_db_abs_change (lower better) | 0.6896 [0.6846, 0.6948] | 0.8199 [0.812, 0.828] | 0.9094 [0.8977, 0.9213] | 0.7079 [0.7003, 0.7153] | 0.6713 [0.6638, 0.6795] | 0.1303 [0.1221, 0.1387] | 0.2198 [0.2063, 0.2331] | 0.01826 [0.01143, 0.02505] | -0.01833 [-0.02518, -0.01088] |
| puffer_objective | 18 [17.87, 18.13] | 17.42 [17.27, 17.56] | 17.23 [17.08, 17.38] | 16.8 [16.61, 16.99] | 15.54 [14.52, 16.32] | 0.583 [0.5361, 0.6306] | 0.7703 [0.7142, 0.8285] | 1.2 [1.1, 1.31] | 2.467 [1.764, 3.379] |
| ssim_db_switch_part (lower better) | 0.1579 [0.1551, 0.1609] | 0.2745 [0.2663, 0.2829] | 0.3852 [0.3702, 0.4002] | 0.3197 [0.3126, 0.3268] | 0.3207 [0.3114, 0.3305] | 0.1166 [0.1082, 0.1252] | 0.2273 [0.2121, 0.2427] | 0.1618 [0.1544, 0.1692] | 0.1627 [0.1531, 0.1729] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.04204 [0, 0.1854] | 1.277 [1.04, 1.514] | 0.9388 [0.7398, 1.133] | 7.074 [6.567, 7.527] | 11.6 [10.83, 12.26] | 1.235 (ub 1.424) | 0.8968 (ub 1.032) | 7.032 (ub 7.378) | 11.56 (ub 12.09) |
| stall_duration_s_p99 | 11.03 [7.912, 20.26] | 10.96 [8.126, 17.27] | 7.118 [5.264, 11.89] | 21.98 [17.62, 33.09] | 41.4 [32.77, 63.24] | -0.0667 (ub 2.255) | -3.913 (ub -1.353) | 10.95 (ub 17.52) | 30.37 (ub 40.05) |
| stall_duration_s_max | 85.29 [54.33, 85.29] | 85.29 [54.33, 85.29] | 85.29 [54.33, 85.29] | 172.1 [68.65, 172.1] | 1456 [448.8, 1456] | 0 (ub 0) | 0 (ub 0) | 86.84 (ub 110.5) | 1370 (ub 1370) |
| startup_time_s_p90 | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.086 [4.311, 7.461] | 6.086 [4.311, 7.461] | 6.086 [4.311, 7.461] | 7.208 [5.67, 9.487] | 7.208 [5.67, 9.487] | 0 (ub 0) | 0 (ub 0) | 1.122 (ub 2.253) | 1.122 (ub 2.253) |
| startup_time_s_max | 18.18 [14.42, 18.18] | 18.18 [14.42, 18.18] | 18.18 [14.42, 18.18] | 21.07 [15.61, 21.07] | 21.07 [15.61, 21.07] | 0 (ub 0) | 0 (ub 0) | 2.888 (ub 5.807) | 2.888 (ub 5.807) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 1 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 306.6 [279.6, 334.2], p 0.0001 | 381.2 [349.5, 413.2], p 0.0001 | 576.2 [548.4, 604.2], p 0.0001 | 563.2 [455, 705.7], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 413 [379.5, 447.6], p 0.0001 | 533.9 [492.1, 576.5], p 0.0001 | 963.7 [927.3, 1001], p 0.0001 | 1032 [914.6, 1184], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 318.6 [290.1, 347.8], p 0.0001 | 384 [350.8, 417.1], p 0.0001 | 703.4 [665.1, 743.1], p 0.0001 | 938.4 [726.2, 1218], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 250.3 [227.3, 274.2], p 0.0001 | 309 [282, 336.1], p 0.0001 | 473.7 [448.9, 499.2], p 0.0001 | 489.7 [382.3, 630.9], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
