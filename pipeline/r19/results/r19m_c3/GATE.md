# R19 simulator development check (r19m_c3, none_j0, 4000 windows): FAIL

Candidate R19_r19m_c3_none_j0. 4000 windows, 3625 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 6.46. analysis14 gate: primary_all_rejected True, secondary_ok False (3 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 323.4 | 29.92 | True |
| dashjs_throughput:rebuffer_ratio | 0.001529 | 6.46 | True |
| dashjs_throughput:vmaf_mean | 2.826 | 34.19 | True |
| dashjs_bola:yin_qoe_bitrate | 388 | 31.73 | True |
| dashjs_bola:vmaf_mean | 4.21 | 41.61 | True |
| robustmpc:yin_qoe_bitrate | 591.4 | 58.12 | True |
| robustmpc:rebuffer_ratio | 0.01897 | 32.73 | True |
| robustmpc:vmaf_mean | 2.309 | 35.60 | True |
| fugu:yin_qoe_bitrate | 564.9 | 13.22 | True |
| fugu:rebuffer_ratio | 0.03533 | 38.65 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0004006 | 1.83 | - |
| (fugu:vmaf_mean, descriptive) | 0.4357 | 11.45 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -34.72, 95% CI [-48.2, -20.99]
- vmaf_p5 vs fugu: ML advantage -0.2488, 95% CI [-0.4375, -0.05594]
- total_bytes vs dashjs_bola: ML advantage -3.335e+05, 95% CI [-5.401e+05, -1.351e+05]
- ssim_db_abs_change vs fugu: ML advantage -0.01551, 95% CI [-0.02051, -0.01036]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4004 | 3681 | 323.4 | [302.5, 345] | 10.81 | 29.92 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004078 | 0.005607 | 0.001529 | [0.001058, 0.00198] | 0.0002367 | 6.459 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.83 | 90.01 | 2.826 | [2.665, 2.99] | 0.08266 | 34.19 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4004 | 3616 | 388 | [364.2, 412.6] | 12.23 | 31.73 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.83 | 88.62 | 4.21 | [4.015, 4.412] | 0.1012 | 41.61 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4004 | 3413 | 591.4 | [571.6, 611.6] | 10.17 | 58.12 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004078 | 0.02305 | 0.01897 | [0.01783, 0.02012] | 0.0005797 | 32.73 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.83 | 90.52 | 2.309 | [2.184, 2.437] | 0.06485 | 35.6 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4004 | 3439 | 564.9 | [487.2, 654.9] | 42.74 | 13.22 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004078 | 0.03941 | 0.03533 | [0.0336, 0.03721] | 0.0009139 | 38.65 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004078 | 0.004479 | 0.0004006 | [-3.876e-05, 0.0008219] | 0.0002195 | 1.825 | 0.03530 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.83 | 92.4 | 0.4357 | [0.3606, 0.5111] | 0.03804 | 11.45 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 323.4 [302.5, 345] | 40.92 [22.94, 60.62] | 605.9 [575.2, 637.6] | n/a | 8.787 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001529 [0.001058, 0.00198] | 0.0001752 [0.0001023, 0.0002615] | 0.002882 [0.001949, 0.003771] | n/a | 5.503 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.826 [2.665, 2.99] | 0.166 [0.0954, 0.2477] | 5.486 [5.24, 5.751] | n/a | 2.826 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 388 [364.2, 412.6] | 67.8 [46.52, 90.79] | 708.1 [674.2, 742.5] | n/a | 10.73 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.21 [4.015, 4.412] | 0.4229 [0.3233, 0.5315] | 7.997 [7.723, 8.28] | n/a | 4.21 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 591.4 [571.6, 611.6] | 243.1 [230.6, 255.9] | 939.6 [911.8, 968.1] | n/a | 17.33 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01897 [0.01783, 0.02012] | 0.0005317 [0.0003613, 0.000723] | 0.03741 [0.03555, 0.03925] | n/a | 68.3 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.309 [2.184, 2.437] | 0.1261 [0.09935, 0.156] | 4.491 [4.283, 4.707] | n/a | 2.309 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 564.9 [487.2, 654.9] | 118.8 [109.1, 128.3] | 1011 [864.2, 1190] | n/a | 16.43 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03533 [0.0336, 0.03721] | 0.0007906 [0.0005259, 0.001081] | 0.06986 [0.06727, 0.0726] | n/a | 127.2 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 2000 | 40.92 [22.94, 60.62] | 0.0001752 [0.0001023, 0.0002615] | 0.166 [0.0954, 0.2477] | 67.8 [46.52, 90.79] | 0.4229 [0.3233, 0.5315] | 243.1 [230.6, 255.9] | 0.0005317 [0.0003613, 0.000723] | 0.1261 [0.09935, 0.156] | 118.8 [109.1, 128.3] | 0.0007906 [0.0005259, 0.001081] |
| slow | 2000 | 605.9 [575.2, 637.6] | 0.002882 [0.001949, 0.003771] | 5.486 [5.24, 5.751] | 708.1 [674.2, 742.5] | 7.997 [7.723, 8.28] | 939.6 [911.8, 968.1] | 0.03741 [0.03555, 0.03925] | 4.491 [4.283, 4.707] | 1011 [864.2, 1190] | 0.06986 [0.06727, 0.0726] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4004 [3935, 4073] | 3681 [3601, 3759] | 3616 [3536, 3695] | 3413 [3333, 3491] | 3439 [3308, 3559] | 323.4 [302.5, 345] | 388 [364.2, 412.6] | 591.4 [571.6, 611.6] | 564.9 [487.2, 654.9] |
| rebuffer_ratio (lower better) | 0.004078 [0.00329, 0.004937] | 0.005607 [0.00481, 0.006486] | 0.004479 [0.00374, 0.005269] | 0.02305 [0.02164, 0.02451] | 0.03941 [0.03718, 0.04175] | 0.001529 [0.001058, 0.00198] | 0.0004006 [-3.876e-05, 0.0008219] | 0.01897 [0.01783, 0.02012] | 0.03533 [0.0336, 0.03721] |
| vmaf_mean | 92.83 [92.56, 93.1] | 90.01 [89.6, 90.4] | 88.62 [88.21, 89.03] | 90.52 [90.15, 90.89] | 92.4 [92.09, 92.7] | 2.826 [2.665, 2.99] | 4.21 [4.015, 4.412] | 2.309 [2.184, 2.437] | 0.4357 [0.3606, 0.5111] |
| p1203_o46 | 4.049 [4.025, 4.073] | 3.761 [3.731, 3.791] | 3.701 [3.669, 3.732] | 3.581 [3.547, 3.614] | 3.504 [3.465, 3.541] | 0.2879 [0.273, 0.3027] | 0.3479 [0.3304, 0.3659] | 0.468 [0.4489, 0.4875] | 0.5449 [0.521, 0.5691] |
| stall_count (lower better) | 0.4595 [0.3748, 0.5504] | 0.7275 [0.6529, 0.8091] | 0.5833 [0.5128, 0.6604] | 1.847 [1.744, 1.953] | 3.735 [3.571, 3.903] | 0.268 [0.2058, 0.3257] | 0.1237 [0.06489, 0.1771] | 1.388 [1.306, 1.471] | 3.275 [3.136, 3.418] |
| stall_duration_s (lower better) | 0.5194 [0.3972, 0.6565] | 0.6769 [0.5505, 0.8176] | 0.5487 [0.4307, 0.6826] | 2.635 [2.439, 2.847] | 6.545 [5.19, 8.136] | 0.1575 [0.1008, 0.2131] | 0.02926 [-0.02315, 0.07926] | 2.115 [1.966, 2.278] | 6.025 [4.773, 7.502] |
| startup_time_s (lower better) | 0.646 [0.601, 0.6934] | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.646 [0.601, 0.6934] | 0.646 [0.601, 0.6934] | -0.04003 [-0.05788, -0.02494] | -0.04003 [-0.05788, -0.02494] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4179 [4115, 4244] | 3916 [3842, 3990] | 3865 [3789, 3938] | 3917 [3846, 3986] | 4214 [4146, 4281] | 263.2 [244.8, 282.3] | 314.7 [294.4, 336] | 262.5 [248.9, 276.3] | -34.72 [-48.2, -20.99] |
| switch_count (lower better) | 4.08 [3.955, 4.21] | 5.434 [5.248, 5.624] | 6.779 [6.531, 7.034] | 12.29 [12.03, 12.55] | 13.02 [12.71, 13.34] | 1.353 [1.207, 1.5] | 2.699 [2.494, 2.911] | 8.211 [8.005, 8.423] | 8.94 [8.697, 9.184] |
| switch_magnitude_rungs (lower better) | 6.83 [6.715, 6.95] | 10.16 [9.887, 10.43] | 13.22 [12.81, 13.65] | 16.66 [16.38, 16.94] | 17.75 [17.38, 18.13] | 3.329 [3.087, 3.571] | 6.394 [6.01, 6.786] | 9.833 [9.586, 10.08] | 10.92 [10.58, 11.26] |
| switch_magnitude_kbps (lower better) | 6229 [6121, 6339] | 8910 [8661, 9163] | 9993 [9693, 1.03e+04] | 1.601e+04 [1.573e+04, 1.631e+04] | 1.792e+04 [1.751e+04, 1.834e+04] | 2681 [2470, 2895] | 3764 [3503, 4026] | 9783 [9525, 1.005e+04] | 1.169e+04 [1.131e+04, 1.207e+04] |
| yin_qoe_vmaf | 88.28 [87.69, 88.84] | 84.34 [83.66, 84.98] | 82.17 [81.48, 82.83] | 80.79 [79.96, 81.59] | 75.14 [71.76, 78.05] | 3.938 [3.711, 4.165] | 6.109 [5.818, 6.407] | 7.492 [7.106, 7.898] | 13.14 [10.63, 16.09] |
| worst_stall_s (lower better) | 0.2064 [0.1716, 0.2448] | 0.3158 [0.2845, 0.349] | 0.2682 [0.2421, 0.2954] | 1.414 [1.299, 1.548] | 1.915 [1.711, 2.142] | 0.1093 [0.0727, 0.1433] | 0.06176 [0.0256, 0.09475] | 1.207 [1.1, 1.333] | 1.708 [1.517, 1.92] |
| worst_segment_vmaf | 63.23 [62.89, 63.56] | 57.02 [56.43, 57.59] | 44.89 [44.11, 45.67] | 57.67 [57.13, 58.2] | 62.06 [61.64, 62.48] | 6.209 [5.797, 6.621] | 18.33 [17.63, 19.06] | 5.56 [5.186, 5.936] | 1.167 [0.9831, 1.352] |
| vmaf_p5 | 84.82 [84.3, 85.34] | 79.05 [78.29, 79.79] | 69.67 [68.72, 70.6] | 79.38 [78.65, 80.08] | 85.07 [84.49, 85.65] | 5.77 [5.376, 6.164] | 15.15 [14.53, 15.79] | 5.445 [5.086, 5.819] | -0.2488 [-0.4375, -0.05594] |
| worst_segment_bitrate_kbps | 548.1 [543.7, 552.4] | 472.5 [465.9, 479.1] | 369.5 [361.3, 377.5] | 468.6 [461.7, 475.4] | 531.1 [525.7, 536.3] | 75.6 [70.91, 80.23] | 178.7 [171.3, 186] | 79.49 [74.64, 84.38] | 17.04 [14.99, 19.14] |
| worst_switch_step_rungs (lower better) | 3.389 [3.337, 3.441] | 3.986 [3.936, 4.035] | 4.474 [4.427, 4.523] | 3.76 [3.709, 3.809] | 3.992 [3.948, 4.036] | 0.5972 [0.5631, 0.6319] | 1.085 [1.036, 1.137] | 0.3708 [0.3388, 0.4019] | 0.603 [0.5725, 0.6337] |
| redownload_bytes (lower better) | 1.117e+05 [1.04e+05, 1.195e+05] | 2.753e+06 [2.622e+06, 2.887e+06] | 2.892e+06 [2.752e+06, 3.032e+06] | 3.788e+06 [3.649e+06, 3.93e+06] | 2.153e+06 [2.054e+06, 2.254e+06] | 2.641e+06 [2.511e+06, 2.774e+06] | 2.78e+06 [2.642e+06, 2.92e+06] | 3.677e+06 [3.54e+06, 3.817e+06] | 2.041e+06 [1.942e+06, 2.143e+06] |
| total_bytes (lower better) | 5.238e+07 [5.157e+07, 5.319e+07] | 5.285e+07 [5.199e+07, 5.37e+07] | 5.205e+07 [5.118e+07, 5.29e+07] | 5.398e+07 [5.317e+07, 5.479e+07] | 5.595e+07 [5.518e+07, 5.671e+07] | 4.692e+05 [2.694e+05, 6.637e+05] | -3.335e+05 [-5.401e+05, -1.351e+05] | 1.602e+06 [1.416e+06, 1.785e+06] | 3.564e+06 [3.337e+06, 3.787e+06] |
| ssim_db_mean | 18.9 [18.84, 18.96] | 18.5 [18.42, 18.57] | 18.35 [18.27, 18.43] | 18.53 [18.46, 18.6] | 18.88 [18.81, 18.94] | 0.4045 [0.3824, 0.427] | 0.548 [0.5213, 0.5757] | 0.3673 [0.3512, 0.384] | 0.02114 [0.008458, 0.03408] |
| ssim_db_abs_change (lower better) | 0.6881 [0.6845, 0.6918] | 0.8215 [0.8156, 0.8276] | 0.9034 [0.895, 0.9121] | 0.7067 [0.7014, 0.7121] | 0.6726 [0.6673, 0.6781] | 0.1334 [0.1273, 0.1397] | 0.2153 [0.2056, 0.2252] | 0.01857 [0.01367, 0.02356] | -0.01551 [-0.02051, -0.01036] |
| puffer_objective | 18.02 [17.92, 18.11] | 17.42 [17.31, 17.53] | 17.25 [17.13, 17.35] | 16.79 [16.64, 16.92] | 15.6 [14.95, 16.16] | 0.5982 [0.5623, 0.6344] | 0.7707 [0.7295, 0.8119] | 1.232 [1.164, 1.303] | 2.416 [1.916, 3.009] |
| ssim_db_switch_part (lower better) | 0.1594 [0.1573, 0.1615] | 0.2784 [0.2721, 0.2849] | 0.3808 [0.3698, 0.3919] | 0.3219 [0.3167, 0.3271] | 0.3221 [0.3153, 0.3291] | 0.1191 [0.1126, 0.1256] | 0.2214 [0.2104, 0.2328] | 0.1626 [0.1572, 0.1678] | 0.1627 [0.1558, 0.1699] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1717 [0.07044, 0.3178] | 1.146 [0.9453, 1.295] | 0.8816 [0.7398, 1.027] | 7.304 [6.953, 7.785] | 11.61 [11.12, 12.11] | 0.9743 (ub 1.113) | 0.7099 (ub 0.8342) | 7.133 (ub 7.479) | 11.43 (ub 11.83) |
| stall_duration_s_p99 | 10.65 [8.051, 13.91] | 9.734 [8.126, 12.9] | 6.759 [5.533, 9.066] | 22.97 [18.63, 27.72] | 36.35 [29.76, 46.3] | -0.9114 (ub 1.062) | -3.886 (ub -1.784) | 12.32 (ub 14.69) | 25.71 (ub 32.75) |
| stall_duration_s_max | 109.8 [77.88, 109.8] | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 172.1 [84.34, 172.1] | 1456 [866.1, 1456] | 7.892 (ub 16.81) | 7.892 (ub 7.892) | 62.29 (ub 87.79) | 1346 (ub 1371) |
| startup_time_s_p90 | 1.448 [1.318, 1.576] | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.318, 1.576] | 1.448 [1.318, 1.576] | 0.000427 (ub 0.01976) | 0.000427 (ub 0.01976) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 7.062 [5.222, 7.526] | 5.412 [4.238, 7.075] | 5.412 [4.238, 7.075] | 7.062 [5.222, 7.526] | 7.062 [5.222, 7.526] | -1.65 (ub -0.253) | -1.65 (ub -0.253) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 30.42 [20.51, 30.42] | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 30.42 [20.51, 30.42] | 30.42 [20.51, 30.42] | -10.3 (ub -2.888) | -10.3 (ub -2.888) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 3)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / startup_time_s / dashjs_throughput: ML advantage -0.04003, p 1.1e-06, Holm 8.8e-05
- pooled / startup_time_s / dashjs_bola: ML advantage -0.04003, p 1.1e-06, Holm 8.8e-05
- pooled / total_bytes / dashjs_bola: ML advantage -3.335e+05, p 0.0006, Holm 0.047
(uncorrected one-sided 0.05 cells, descriptive: 5 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 323.4 [302.5, 345], p 0.0001 | 388 [364.2, 412.6], p 0.0001 | 591.4 [571.6, 611.6], p 0.0001 | 564.9 [487.2, 654.9], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 430.7 [404.2, 457.7], p 0.0001 | 538.5 [506.6, 571.4], p 0.0001 | 982.7 [955.5, 1010], p 0.0001 | 1033 [948.5, 1129], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 330.5 [308.5, 353.1], p 0.0001 | 387.3 [362.9, 412.6], p 0.0001 | 718.3 [692, 745.3], p 0.0001 | 926.5 [774.7, 1105], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 264.8 [246.9, 283.3], p 0.0001 | 315 [294.9, 335.9], p 0.0001 | 487.1 [469.6, 505.2], p 0.0001 | 489.6 [412.3, 579.9], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
