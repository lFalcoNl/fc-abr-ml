# R19 simulator development check (r19a, none_j0, 4000 windows): PASS

Candidate R19_r19a_none_j0. 4000 windows, 3625 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 7.55. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 297 | 26.84 | True |
| dashjs_throughput:rebuffer_ratio | 0.00168 | 7.55 | True |
| dashjs_throughput:vmaf_mean | 2.65 | 33.03 | True |
| dashjs_bola:yin_qoe_bitrate | 361.5 | 28.98 | True |
| dashjs_bola:vmaf_mean | 4.034 | 40.49 | True |
| robustmpc:yin_qoe_bitrate | 564.9 | 54.19 | True |
| robustmpc:rebuffer_ratio | 0.01912 | 32.99 | True |
| robustmpc:vmaf_mean | 2.133 | 33.17 | True |
| fugu:yin_qoe_bitrate | 538.5 | 12.52 | True |
| fugu:rebuffer_ratio | 0.03548 | 38.57 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0005515 | 2.69 | - |
| (fugu:vmaf_mean, descriptive) | 0.2596 | 6.46 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -63.69, 95% CI [-77.36, -49.78]
- vmaf_p5 vs fugu: ML advantage -0.9246, 95% CI [-1.159, -0.69]
- total_bytes vs dashjs_bola: ML advantage -2.2e+05, 95% CI [-4.265e+05, -2.249e+04]
- ssim_db_mean vs fugu: ML advantage -0.01944, 95% CI [-0.03262, -0.005743]
- ssim_db_abs_change vs fugu: ML advantage -0.01837, 95% CI [-0.02348, -0.01322]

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

4000 windows, 3625 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3978 | 3681 | 297 | [275.8, 319.1] | 11.06 | 26.84 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003928 | 0.005607 | 0.00168 | [0.001243, 0.002105] | 0.0002226 | 7.545 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.66 | 90.01 | 2.65 | [2.49, 2.809] | 0.08022 | 33.03 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3978 | 3616 | 361.5 | [337.5, 386.6] | 12.47 | 28.98 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.66 | 88.62 | 4.034 | [3.843, 4.23] | 0.09963 | 40.49 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3978 | 3413 | 564.9 | [544.3, 585.7] | 10.43 | 54.19 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003928 | 0.02305 | 0.01912 | [0.01798, 0.02028] | 0.0005796 | 32.99 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.66 | 90.52 | 2.133 | [2.009, 2.261] | 0.06429 | 33.17 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3978 | 3439 | 538.5 | [461, 629.2] | 43 | 12.52 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003928 | 0.03941 | 0.03548 | [0.03374, 0.03735] | 0.0009199 | 38.57 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003928 | 0.004479 | 0.0005515 | [0.0001379, 0.0009447] | 0.0002052 | 2.688 | 0.00430 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.66 | 92.4 | 0.2596 | [0.181, 0.3392] | 0.04017 | 6.462 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 297 [275.8, 319.1] | -8.189 [-26.36, 11.84] | 602.1 [571.7, 633.7] | n/a | 8.068 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.00168 [0.001243, 0.002105] | 0.0001773 [9.921e-05, 0.0002673] | 0.003182 [0.002305, 0.004028] | n/a | 6.046 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.65 [2.49, 2.809] | 0.03909 [-0.02421, 0.1095] | 5.261 [5.021, 5.514] | n/a | 2.65 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 361.5 [337.5, 386.6] | 18.69 [-2.977, 41.64] | 704.3 [670.2, 738.7] | n/a | 9.997 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.034 [3.843, 4.23] | 0.296 [0.2028, 0.3965] | 7.772 [7.503, 8.05] | n/a | 4.034 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 564.9 [544.3, 585.7] | 194 [180.9, 207.5] | 935.8 [908.6, 963.9] | n/a | 16.55 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01912 [0.01798, 0.02028] | 0.0005338 [0.0003641, 0.0007215] | 0.03771 [0.03586, 0.03955] | n/a | 68.84 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.133 [2.009, 2.261] | -0.0008411 [-0.03606, 0.03458] | 4.266 [4.06, 4.48] | n/a | 2.133 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 538.5 [461, 629.2] | 69.64 [59.71, 79.45] | 1007 [859.5, 1187] | n/a | 15.66 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03548 [0.03374, 0.03735] | 0.0007927 [0.000529, 0.00108] | 0.07016 [0.06757, 0.07292] | n/a | 127.7 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 2000 | -8.189 [-26.36, 11.84] | 0.0001773 [9.921e-05, 0.0002673] | 0.03909 [-0.02421, 0.1095] | 18.69 [-2.977, 41.64] | 0.296 [0.2028, 0.3965] | 194 [180.9, 207.5] | 0.0005338 [0.0003641, 0.0007215] | -0.0008411 [-0.03606, 0.03458] | 69.64 [59.71, 79.45] | 0.0007927 [0.000529, 0.00108] |
| slow | 2000 | 602.1 [571.7, 633.7] | 0.003182 [0.002305, 0.004028] | 5.261 [5.021, 5.514] | 704.3 [670.2, 738.7] | 7.772 [7.503, 8.05] | 935.8 [908.6, 963.9] | 0.03771 [0.03586, 0.03955] | 4.266 [4.06, 4.48] | 1007 [859.5, 1187] | 0.07016 [0.06757, 0.07292] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3978 [3909, 4045] | 3681 [3601, 3759] | 3616 [3536, 3695] | 3413 [3333, 3491] | 3439 [3308, 3559] | 297 [275.8, 319.1] | 361.5 [337.5, 386.6] | 564.9 [544.3, 585.7] | 538.5 [461, 629.2] |
| rebuffer_ratio (lower better) | 0.003928 [0.003142, 0.004787] | 0.005607 [0.00481, 0.006486] | 0.004479 [0.00374, 0.005269] | 0.02305 [0.02164, 0.02451] | 0.03941 [0.03718, 0.04175] | 0.00168 [0.001243, 0.002105] | 0.0005515 [0.0001379, 0.0009447] | 0.01912 [0.01798, 0.02028] | 0.03548 [0.03374, 0.03735] |
| vmaf_mean | 92.66 [92.37, 92.93] | 90.01 [89.6, 90.4] | 88.62 [88.21, 89.03] | 90.52 [90.15, 90.89] | 92.4 [92.09, 92.7] | 2.65 [2.49, 2.809] | 4.034 [3.843, 4.23] | 2.133 [2.009, 2.261] | 0.2596 [0.181, 0.3392] |
| p1203_o46 | 4.043 [4.019, 4.067] | 3.761 [3.731, 3.791] | 3.701 [3.669, 3.732] | 3.581 [3.547, 3.614] | 3.504 [3.465, 3.541] | 0.2822 [0.2675, 0.2973] | 0.3423 [0.3245, 0.3604] | 0.4624 [0.443, 0.4822] | 0.5392 [0.5153, 0.5639] |
| stall_count (lower better) | 0.4185 [0.3396, 0.5038] | 0.7275 [0.6529, 0.8091] | 0.5833 [0.5128, 0.6604] | 1.847 [1.744, 1.953] | 3.735 [3.571, 3.903] | 0.309 [0.2568, 0.3586] | 0.1648 [0.1175, 0.2098] | 1.429 [1.35, 1.508] | 3.316 [3.178, 3.458] |
| stall_duration_s (lower better) | 0.508 [0.3834, 0.6486] | 0.6769 [0.5505, 0.8176] | 0.5487 [0.4307, 0.6826] | 2.635 [2.439, 2.847] | 6.545 [5.19, 8.136] | 0.169 [0.1166, 0.2191] | 0.04073 [-0.008144, 0.08667] | 2.127 [1.977, 2.286] | 6.037 [4.788, 7.506] |
| startup_time_s (lower better) | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.646 [0.601, 0.6934] | 0.646 [0.601, 0.6934] | 0 [0, 0] | 0 [0, 0] | 0.04003 [0.02494, 0.05788] | 0.04003 [0.02494, 0.05788] |
| delivered_bitrate_kbps | 4150 [4086, 4214] | 3916 [3842, 3990] | 3865 [3789, 3938] | 3917 [3846, 3986] | 4214 [4146, 4281] | 234.2 [215.2, 253.8] | 285.7 [264.8, 307.5] | 233.5 [219.4, 248] | -63.69 [-77.36, -49.78] |
| switch_count (lower better) | 4.209 [4.089, 4.334] | 5.434 [5.248, 5.624] | 6.779 [6.531, 7.034] | 12.29 [12.03, 12.55] | 13.02 [12.71, 13.34] | 1.224 [1.078, 1.372] | 2.57 [2.361, 2.784] | 8.082 [7.87, 8.298] | 8.811 [8.563, 9.063] |
| switch_magnitude_rungs (lower better) | 6.761 [6.647, 6.879] | 10.16 [9.887, 10.43] | 13.22 [12.81, 13.65] | 16.66 [16.38, 16.94] | 17.75 [17.38, 18.13] | 3.398 [3.159, 3.638] | 6.463 [6.08, 6.854] | 9.903 [9.657, 10.15] | 10.99 [10.65, 11.33] |
| switch_magnitude_kbps (lower better) | 6199 [6093, 6310] | 8910 [8661, 9163] | 9993 [9693, 1.03e+04] | 1.601e+04 [1.573e+04, 1.631e+04] | 1.792e+04 [1.751e+04, 1.834e+04] | 2711 [2499, 2926] | 3793 [3532, 4058] | 9813 [9555, 1.008e+04] | 1.172e+04 [1.134e+04, 1.21e+04] |
| yin_qoe_vmaf | 88.21 [87.63, 88.76] | 84.34 [83.66, 84.98] | 82.17 [81.48, 82.83] | 80.79 [79.96, 81.59] | 75.14 [71.76, 78.05] | 3.869 [3.647, 4.093] | 6.04 [5.75, 6.336] | 7.423 [7.039, 7.828] | 13.07 [10.56, 16.04] |
| worst_stall_s (lower better) | 0.1998 [0.1657, 0.237] | 0.3158 [0.2845, 0.349] | 0.2682 [0.2421, 0.2954] | 1.414 [1.299, 1.548] | 1.915 [1.711, 2.142] | 0.116 [0.08096, 0.1485] | 0.06843 [0.03401, 0.1002] | 1.214 [1.107, 1.334] | 1.715 [1.524, 1.93] |
| worst_segment_vmaf | 62.84 [62.46, 63.21] | 57.02 [56.43, 57.59] | 44.89 [44.11, 45.67] | 57.67 [57.13, 58.2] | 62.06 [61.64, 62.48] | 5.819 [5.417, 6.227] | 17.94 [17.23, 18.66] | 5.17 [4.786, 5.556] | 0.7773 [0.5757, 0.9829] |
| vmaf_p5 | 84.15 [83.59, 84.69] | 79.05 [78.29, 79.79] | 69.67 [68.72, 70.6] | 79.38 [78.65, 80.08] | 85.07 [84.49, 85.65] | 5.094 [4.726, 5.477] | 14.47 [13.86, 15.11] | 4.77 [4.392, 5.163] | -0.9246 [-1.159, -0.69] |
| worst_segment_bitrate_kbps | 545.5 [540.8, 549.9] | 472.5 [465.9, 479.1] | 369.5 [361.3, 377.5] | 468.6 [461.7, 475.4] | 531.1 [525.7, 536.3] | 72.94 [68.38, 77.53] | 176 [168.7, 183.3] | 76.83 [71.89, 81.82] | 14.39 [12.2, 16.64] |
| worst_switch_step_rungs (lower better) | 3.19 [3.142, 3.237] | 3.986 [3.936, 4.035] | 4.474 [4.427, 4.523] | 3.76 [3.709, 3.809] | 3.992 [3.948, 4.036] | 0.7965 [0.7641, 0.8298] | 1.285 [1.239, 1.332] | 0.57 [0.5371, 0.6033] | 0.8023 [0.7717, 0.8335] |
| redownload_bytes (lower better) | 3.443e+05 [3.323e+05, 3.56e+05] | 2.753e+06 [2.622e+06, 2.887e+06] | 2.892e+06 [2.752e+06, 3.032e+06] | 3.788e+06 [3.649e+06, 3.93e+06] | 2.153e+06 [2.054e+06, 2.254e+06] | 2.409e+06 [2.273e+06, 2.547e+06] | 2.548e+06 [2.404e+06, 2.693e+06] | 3.444e+06 [3.301e+06, 3.59e+06] | 1.809e+06 [1.704e+06, 1.916e+06] |
| total_bytes (lower better) | 5.227e+07 [5.146e+07, 5.307e+07] | 5.285e+07 [5.199e+07, 5.37e+07] | 5.205e+07 [5.118e+07, 5.29e+07] | 5.398e+07 [5.317e+07, 5.479e+07] | 5.595e+07 [5.518e+07, 5.671e+07] | 5.826e+05 [3.819e+05, 7.76e+05] | -2.2e+05 [-4.265e+05, -2.249e+04] | 1.716e+06 [1.529e+06, 1.899e+06] | 3.677e+06 [3.449e+06, 3.902e+06] |
| ssim_db_mean | 18.86 [18.8, 18.92] | 18.5 [18.42, 18.57] | 18.35 [18.27, 18.43] | 18.53 [18.46, 18.6] | 18.88 [18.81, 18.94] | 0.3639 [0.3416, 0.3867] | 0.5074 [0.4804, 0.5357] | 0.3267 [0.3099, 0.3441] | -0.01944 [-0.03262, -0.005743] |
| ssim_db_abs_change (lower better) | 0.691 [0.6872, 0.6946] | 0.8215 [0.8156, 0.8276] | 0.9034 [0.895, 0.9121] | 0.7067 [0.7014, 0.7121] | 0.6726 [0.6673, 0.6781] | 0.1305 [0.1243, 0.1369] | 0.2124 [0.2028, 0.2224] | 0.01571 [0.01076, 0.02081] | -0.01837 [-0.02348, -0.01322] |
| puffer_objective | 17.98 [17.88, 18.07] | 17.42 [17.31, 17.53] | 17.25 [17.13, 17.35] | 16.79 [16.64, 16.92] | 15.6 [14.95, 16.16] | 0.5594 [0.5239, 0.5945] | 0.7319 [0.6906, 0.774] | 1.193 [1.125, 1.264] | 2.377 [1.879, 2.968] |
| ssim_db_switch_part (lower better) | 0.1575 [0.1555, 0.1596] | 0.2784 [0.2721, 0.2849] | 0.3808 [0.3698, 0.3919] | 0.3219 [0.3167, 0.3271] | 0.3221 [0.3153, 0.3291] | 0.1209 [0.1145, 0.1274] | 0.2232 [0.2121, 0.2346] | 0.1644 [0.159, 0.1696] | 0.1645 [0.1575, 0.1717] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.0976 [0.01688, 0.2023] | 1.146 [0.9453, 1.295] | 0.8816 [0.7398, 1.027] | 7.304 [6.953, 7.785] | 11.61 [11.12, 12.11] | 1.048 (ub 1.181) | 0.784 (ub 0.9034) | 7.207 (ub 7.56) | 11.51 (ub 11.91) |
| stall_duration_s_p99 | 9.808 [7.43, 13.87] | 9.734 [8.126, 12.9] | 6.759 [5.533, 9.066] | 22.97 [18.63, 27.72] | 36.35 [29.76, 46.3] | -0.07457 (ub 1.495) | -3.05 (ub -1.495) | 13.16 (ub 15.12) | 26.54 (ub 33.43) |
| stall_duration_s_max | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 172.1 [84.34, 172.1] | 1456 [866.1, 1456] | 0 (ub 8.618) | 0 (ub 0) | 54.4 (ub 79.6) | 1338 (ub 1363) |
| startup_time_s_p90 | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.318, 1.576] | 1.448 [1.318, 1.576] | 0 (ub 0) | 0 (ub 0) | -0.000427 (ub 0) | -0.000427 (ub 0) |
| startup_time_s_p99 | 5.412 [4.238, 7.075] | 5.412 [4.238, 7.075] | 5.412 [4.238, 7.075] | 7.062 [5.222, 7.526] | 7.062 [5.222, 7.526] | 0 (ub 0) | 0 (ub 0) | 1.65 (ub 2.179) | 1.65 (ub 2.179) |
| startup_time_s_max | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 30.42 [20.51, 30.42] | 30.42 [20.51, 30.42] | 0 (ub 0) | 0 (ub 0) | 10.3 (ub 10.3) | 10.3 (ub 10.3) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 1 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 5 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 297 [275.8, 319.1], p 0.0001 | 361.5 [337.5, 386.6], p 0.0001 | 564.9 [544.3, 585.7], p 0.0001 | 538.5 [461, 629.2], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 405.4 [378.2, 433], p 0.0001 | 513.2 [481.1, 546.4], p 0.0001 | 957.4 [929.5, 985.3], p 0.0001 | 1007 [923.1, 1104], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 307.1 [284.9, 330], p 0.0001 | 363.9 [339.2, 389.9], p 0.0001 | 694.9 [667.9, 722.4], p 0.0001 | 903.1 [751, 1083], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 243.4 [225.2, 262.3], p 0.0001 | 293.6 [273.2, 315], p 0.0001 | 465.8 [447.6, 484.2], p 0.0001 | 468.2 [390.8, 558.7], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
