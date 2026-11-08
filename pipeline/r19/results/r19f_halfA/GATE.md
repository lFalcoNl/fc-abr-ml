# R19 simulator development check (r19f, none_j0, 2000 windows): FAIL

Candidate R19_r19f_none_j0_halfA. 2000 windows, 1894 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 6.31. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 294.8 | 20.68 | True |
| dashjs_throughput:rebuffer_ratio | 0.001967 | 6.31 | True |
| dashjs_throughput:vmaf_mean | 2.734 | 24.07 | True |
| dashjs_bola:yin_qoe_bitrate | 369.5 | 22.21 | True |
| dashjs_bola:vmaf_mean | 4.237 | 30.24 | True |
| robustmpc:yin_qoe_bitrate | 564.5 | 39.30 | True |
| robustmpc:rebuffer_ratio | 0.01843 | 22.08 | True |
| robustmpc:vmaf_mean | 2.28 | 24.91 | True |
| fugu:yin_qoe_bitrate | 551.5 | 8.52 | True |
| fugu:rebuffer_ratio | 0.0361 | 27.48 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0005781 | 1.98 | - |
| (fugu:vmaf_mean, descriptive) | 0.3585 | 6.47 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -59.31, 95% CI [-78.72, -41.17]
- vmaf_p5 vs fugu: ML advantage -0.421, 95% CI [-0.6917, -0.1528]
- total_bytes vs dashjs_bola: ML advantage -3.506e+05, 95% CI [-6.309e+05, -7.831e+04]
- ssim_db_abs_change vs fugu: ML advantage -0.0191, 95% CI [-0.02598, -0.01168]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3983 | 3689 | 294.8 | [267.3, 323] | 14.26 | 20.68 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003938 | 0.005905 | 0.001967 | [0.001333, 0.002577] | 0.000312 | 6.306 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.72 | 89.99 | 2.734 | [2.514, 2.959] | 0.1136 | 24.07 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3983 | 3614 | 369.5 | [337.4, 401.5] | 16.64 | 22.21 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.72 | 88.49 | 4.237 | [3.969, 4.513] | 0.1401 | 30.24 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3983 | 3419 | 564.5 | [536.2, 593.1] | 14.37 | 39.3 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003938 | 0.02236 | 0.01843 | [0.01682, 0.02008] | 0.0008346 | 22.08 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.72 | 90.44 | 2.28 | [2.1, 2.458] | 0.09153 | 24.91 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3983 | 3432 | 551.5 | [443.9, 693.1] | 64.73 | 8.519 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003938 | 0.04004 | 0.0361 | [0.03352, 0.03873] | 0.001314 | 27.48 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003938 | 0.004516 | 0.0005781 | [-1.149e-05, 0.001134] | 0.0002919 | 1.98 | 0.02750 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.72 | 92.37 | 0.3585 | [0.2496, 0.4638] | 0.05539 | 6.472 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 294.8 [267.3, 323] | 0.311 [-25.78, 29.58] | 594.1 [554.3, 633.2] | n/a | 7.993 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001967 [0.001333, 0.002577] | 0.0002095 [7.475e-05, 0.0003752] | 0.003753 [0.002523, 0.00496] | n/a | 7.082 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.734 [2.514, 2.959] | 0.05857 [-0.02954, 0.1647] | 5.453 [5.087, 5.821] | n/a | 2.734 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 369.5 [337.4, 401.5] | 32.77 [0.8721, 67.17] | 711.7 [666.6, 756.7] | n/a | 10.23 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.237 [3.969, 4.513] | 0.3662 [0.2216, 0.5251] | 8.17 [7.768, 8.562] | n/a | 4.237 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 564.5 [536.2, 593.1] | 206.3 [188, 225.5] | 928.5 [888, 969.9] | n/a | 16.51 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01843 [0.01682, 0.02008] | 0.0005692 [0.0003035, 0.0008797] | 0.03657 [0.03377, 0.03946] | n/a | 66.33 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.28 [2.1, 2.458] | 0.04411 [0.004399, 0.08796] | 4.552 [4.259, 4.851] | n/a | 2.28 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 551.5 [443.9, 693.1] | 77.03 [62.37, 90.81] | 1034 [813.5, 1314] | n/a | 16.07 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.0361 [0.03352, 0.03873] | 0.0008966 [0.0005228, 0.001343] | 0.07187 [0.06794, 0.07582] | n/a | 130 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 1008 | 0.311 [-25.78, 29.58] | 0.0002095 [7.475e-05, 0.0003752] | 0.05857 [-0.02954, 0.1647] | 32.77 [0.8721, 67.17] | 0.3662 [0.2216, 0.5251] | 206.3 [188, 225.5] | 0.0005692 [0.0003035, 0.0008797] | 0.04411 [0.004399, 0.08796] | 77.03 [62.37, 90.81] | 0.0008966 [0.0005228, 0.001343] |
| slow | 992 | 594.1 [554.3, 633.2] | 0.003753 [0.002523, 0.00496] | 5.453 [5.087, 5.821] | 711.7 [666.6, 756.7] | 8.17 [7.768, 8.562] | 928.5 [888, 969.9] | 0.03657 [0.03377, 0.03946] | 4.552 [4.259, 4.851] | 1034 [813.5, 1314] | 0.07187 [0.06794, 0.07582] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3983 [3889, 4076] | 3689 [3581, 3793] | 3614 [3505, 3721] | 3419 [3311, 3526] | 3432 [3242, 3600] | 294.8 [267.3, 323] | 369.5 [337.4, 401.5] | 564.5 [536.2, 593.1] | 551.5 [443.9, 693.1] |
| rebuffer_ratio (lower better) | 0.003938 [0.002885, 0.005138] | 0.005905 [0.00485, 0.007101] | 0.004516 [0.00357, 0.00561] | 0.02236 [0.02046, 0.0244] | 0.04004 [0.03685, 0.04337] | 0.001967 [0.001333, 0.002577] | 0.0005781 [-1.149e-05, 0.001134] | 0.01843 [0.01682, 0.02008] | 0.0361 [0.03352, 0.03873] |
| vmaf_mean | 92.72 [92.33, 93.11] | 89.99 [89.43, 90.55] | 88.49 [87.91, 89.06] | 90.44 [89.92, 90.97] | 92.37 [91.94, 92.79] | 2.734 [2.514, 2.959] | 4.237 [3.969, 4.513] | 2.28 [2.1, 2.458] | 0.3585 [0.2496, 0.4638] |
| p1203_o46 | 4.05 [4.016, 4.083] | 3.763 [3.722, 3.804] | 3.696 [3.652, 3.738] | 3.587 [3.541, 3.633] | 3.506 [3.454, 3.557] | 0.2862 [0.2659, 0.3068] | 0.3537 [0.3288, 0.379] | 0.4625 [0.4365, 0.489] | 0.5433 [0.5113, 0.5761] |
| stall_count (lower better) | 0.45 [0.3327, 0.5818] | 0.7465 [0.6422, 0.8663] | 0.5905 [0.4926, 0.7023] | 1.821 [1.683, 1.97] | 3.784 [3.558, 4.019] | 0.2965 [0.2046, 0.3783] | 0.1405 [0.05334, 0.2143] | 1.371 [1.259, 1.483] | 3.334 [3.143, 3.531] |
| stall_duration_s (lower better) | 0.4906 [0.3376, 0.6704] | 0.6903 [0.5385, 0.868] | 0.5364 [0.3955, 0.7049] | 2.574 [2.294, 2.888] | 6.708 [4.823, 9.162] | 0.1997 [0.1279, 0.2679] | 0.04575 [-0.02232, 0.1084] | 2.083 [1.852, 2.346] | 6.218 [4.456, 8.498] |
| startup_time_s (lower better) | 0.6586 [0.5979, 0.7241] | 0.6227 [0.5695, 0.6807] | 0.6227 [0.5695, 0.6807] | 0.6586 [0.5979, 0.7241] | 0.6586 [0.5979, 0.7241] | -0.03591 [-0.05422, -0.01957] | -0.03591 [-0.05422, -0.01957] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4157 [4067, 4244] | 3924 [3823, 4023] | 3862 [3760, 3963] | 3917 [3821, 4011] | 4216 [4124, 4307] | 233 [208.7, 257.7] | 294.6 [267.1, 322.3] | 240 [221.1, 259] | -59.31 [-78.72, -41.17] |
| switch_count (lower better) | 4.197 [4.025, 4.368] | 5.348 [5.104, 5.592] | 6.801 [6.466, 7.14] | 12.13 [11.78, 12.48] | 13 [12.57, 13.42] | 1.151 [0.9501, 1.35] | 2.604 [2.318, 2.894] | 7.934 [7.651, 8.222] | 8.8 [8.471, 9.133] |
| switch_magnitude_rungs (lower better) | 6.773 [6.615, 6.933] | 10.02 [9.665, 10.37] | 13.34 [12.78, 13.9] | 16.5 [16.13, 16.88] | 17.7 [17.21, 18.21] | 3.245 [2.932, 3.569] | 6.566 [6.042, 7.092] | 9.732 [9.391, 10.08] | 10.93 [10.48, 11.39] |
| switch_magnitude_kbps (lower better) | 6159 [6015, 6304] | 8811 [8490, 9138] | 9967 [9577, 1.036e+04] | 1.584e+04 [1.547e+04, 1.621e+04] | 1.786e+04 [1.734e+04, 1.838e+04] | 2652 [2378, 2936] | 3808 [3469, 4159] | 9677 [9343, 1.002e+04] | 1.17e+04 [1.122e+04, 1.219e+04] |
| yin_qoe_vmaf | 88.19 [87.39, 88.94] | 84.3 [83.39, 85.17] | 81.97 [81.04, 82.86] | 80.8 [79.64, 81.93] | 74.75 [69.58, 78.81] | 3.892 [3.584, 4.209] | 6.22 [5.814, 6.634] | 7.384 [6.813, 8.003] | 13.44 [9.92, 18.01] |
| worst_stall_s (lower better) | 0.1948 [0.1512, 0.2432] | 0.3398 [0.2925, 0.39] | 0.2719 [0.2358, 0.3113] | 1.403 [1.219, 1.628] | 1.953 [1.679, 2.277] | 0.145 [0.1032, 0.1857] | 0.07718 [0.03397, 0.1175] | 1.209 [1.031, 1.431] | 1.759 [1.499, 2.063] |
| worst_segment_vmaf | 63.12 [62.64, 63.61] | 57.29 [56.51, 58.06] | 45.01 [43.95, 46.05] | 57.61 [56.87, 58.34] | 62.04 [61.44, 62.62] | 5.836 [5.312, 6.365] | 18.12 [17.16, 19.07] | 5.518 [5.018, 6.021] | 1.085 [0.8391, 1.336] |
| vmaf_p5 | 84.63 [83.89, 85.36] | 79.24 [78.23, 80.25] | 69.53 [68.24, 70.79] | 79.28 [78.29, 80.28] | 85.05 [84.23, 85.86] | 5.39 [4.88, 5.91] | 15.1 [14.24, 15.96] | 5.344 [4.848, 5.839] | -0.421 [-0.6917, -0.1528] |
| worst_segment_bitrate_kbps | 547.3 [541, 553.5] | 474.6 [465.5, 483.3] | 371.1 [360.2, 381.8] | 468.3 [459, 477.7] | 531.1 [524, 538.4] | 72.77 [66.67, 79.08] | 176.2 [166.5, 186.1] | 78.98 [72.4, 85.82] | 16.22 [13.31, 19.07] |
| worst_switch_step_rungs (lower better) | 3.228 [3.163, 3.293] | 3.978 [3.91, 4.045] | 4.481 [4.415, 4.547] | 3.769 [3.701, 3.839] | 3.999 [3.937, 4.06] | 0.75 [0.7017, 0.7975] | 1.252 [1.186, 1.317] | 0.541 [0.4947, 0.5891] | 0.771 [0.7306, 0.8126] |
| redownload_bytes (lower better) | 3.144e+05 [3.005e+05, 3.281e+05] | 2.719e+06 [2.547e+06, 2.892e+06] | 2.837e+06 [2.658e+06, 3.018e+06] | 3.748e+06 [3.564e+06, 3.934e+06] | 2.156e+06 [2.022e+06, 2.29e+06] | 2.404e+06 [2.227e+06, 2.584e+06] | 2.523e+06 [2.34e+06, 2.707e+06] | 3.433e+06 [3.244e+06, 3.625e+06] | 1.842e+06 [1.702e+06, 1.981e+06] |
| total_bytes (lower better) | 5.232e+07 [5.119e+07, 5.342e+07] | 5.291e+07 [5.174e+07, 5.407e+07] | 5.197e+07 [5.079e+07, 5.312e+07] | 5.39e+07 [5.277e+07, 5.5e+07] | 5.596e+07 [5.492e+07, 5.699e+07] | 5.908e+05 [3.224e+05, 8.54e+05] | -3.506e+05 [-6.309e+05, -7.831e+04] | 1.581e+06 [1.338e+06, 1.826e+06] | 3.643e+06 [3.35e+06, 3.953e+06] |
| ssim_db_mean | 18.87 [18.78, 18.95] | 18.5 [18.39, 18.61] | 18.34 [18.23, 18.45] | 18.53 [18.43, 18.63] | 18.88 [18.79, 18.97] | 0.3693 [0.3396, 0.3993] | 0.5304 [0.494, 0.5683] | 0.343 [0.3199, 0.3657] | -0.008876 [-0.02737, 0.008993] |
| ssim_db_abs_change (lower better) | 0.6904 [0.6853, 0.6956] | 0.8199 [0.812, 0.828] | 0.9094 [0.8977, 0.9213] | 0.7079 [0.7003, 0.7153] | 0.6713 [0.6638, 0.6795] | 0.1295 [0.1213, 0.1379] | 0.219 [0.2056, 0.2324] | 0.01749 [0.01064, 0.02434] | -0.0191 [-0.02598, -0.01168] |
| puffer_objective | 18 [17.87, 18.12] | 17.42 [17.27, 17.56] | 17.23 [17.08, 17.38] | 16.8 [16.61, 16.99] | 15.54 [14.52, 16.32] | 0.576 [0.5291, 0.6242] | 0.7633 [0.7066, 0.8204] | 1.193 [1.09, 1.305] | 2.46 [1.755, 3.373] |
| ssim_db_switch_part (lower better) | 0.1586 [0.1558, 0.1615] | 0.2745 [0.2663, 0.2829] | 0.3852 [0.3702, 0.4002] | 0.3197 [0.3126, 0.3268] | 0.3207 [0.3114, 0.3305] | 0.1159 [0.1075, 0.1246] | 0.2266 [0.2114, 0.242] | 0.1611 [0.1538, 0.1686] | 0.1621 [0.1526, 0.1722] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.07832 [0, 0.3113] | 1.277 [1.04, 1.514] | 0.9388 [0.7398, 1.133] | 7.074 [6.567, 7.527] | 11.6 [10.83, 12.26] | 1.198 (ub 1.387) | 0.8605 (ub 0.999) | 6.996 (ub 7.322) | 11.52 (ub 12.02) |
| stall_duration_s_p99 | 11.03 [8.112, 20.12] | 10.96 [8.126, 17.27] | 7.118 [5.264, 11.89] | 21.98 [17.62, 33.09] | 41.4 [32.77, 63.24] | -0.0667 (ub 2.255) | -3.913 (ub -1.432) | 10.95 (ub 17.58) | 30.37 (ub 40.24) |
| stall_duration_s_max | 84.34 [53.85, 84.34] | 85.29 [54.33, 85.29] | 85.29 [54.33, 85.29] | 172.1 [68.65, 172.1] | 1456 [448.8, 1456] | 0.9472 (ub 1.013) | 0.9472 (ub 1.013) | 87.79 (ub 110.5) | 1371 (ub 1371) |
| startup_time_s_p90 | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 1.436 [1.277, 1.686] | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 7.208 [5.67, 9.487] | 6.086 [4.311, 7.461] | 6.086 [4.311, 7.461] | 7.208 [5.67, 9.487] | 7.208 [5.67, 9.487] | -1.122 (ub -0.01187) | -1.122 (ub -0.01187) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 21.07 [15.61, 21.07] | 18.18 [14.42, 18.18] | 18.18 [14.42, 18.18] | 21.07 [15.61, 21.07] | 21.07 [15.61, 21.07] | -2.888 (ub 0) | -2.888 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / startup_time_s / dashjs_throughput: ML advantage -0.03591, p 2.4e-05, Holm 0.0019
- pooled / startup_time_s / dashjs_bola: ML advantage -0.03591, p 2.4e-05, Holm 0.0019
(uncorrected one-sided 0.05 cells, descriptive: 5 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 294.8 [267.3, 323], p 0.0001 | 369.5 [337.4, 401.5], p 0.0001 | 564.5 [536.2, 593.1], p 0.0001 | 551.5 [443.9, 693.1], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 400.9 [366.8, 435.9], p 0.0001 | 521.8 [479.5, 565.1], p 0.0001 | 951.6 [915, 989.1], p 0.0001 | 1020 [902.5, 1171], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 304.7 [275.6, 334.4], p 0.0001 | 370.1 [336.5, 403.4], p 0.0001 | 689.5 [651, 729.7], p 0.0001 | 924.5 [712.6, 1203], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 240.5 [216.9, 264.7], p 0.0001 | 299.2 [272, 326.6], p 0.0001 | 463.9 [438.5, 489.7], p 0.0001 | 479.9 [372.5, 621], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
