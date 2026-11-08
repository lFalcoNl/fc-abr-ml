# R19 simulator development check (r19l, none_j0, 4000 windows): PASS

Candidate R19_r19l_none_j0. 4000 windows, 3625 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 6.83. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 321.8 | 29.87 | True |
| dashjs_throughput:rebuffer_ratio | 0.001578 | 6.83 | True |
| dashjs_throughput:vmaf_mean | 2.718 | 33.98 | True |
| dashjs_bola:yin_qoe_bitrate | 386.3 | 31.72 | True |
| dashjs_bola:vmaf_mean | 4.102 | 41.34 | True |
| robustmpc:yin_qoe_bitrate | 589.7 | 57.86 | True |
| robustmpc:rebuffer_ratio | 0.01902 | 32.83 | True |
| robustmpc:vmaf_mean | 2.201 | 34.43 | True |
| fugu:yin_qoe_bitrate | 563.3 | 13.13 | True |
| fugu:rebuffer_ratio | 0.03538 | 38.63 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0004498 | 2.13 | - |
| (fugu:vmaf_mean, descriptive) | 0.3276 | 8.27 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -38.7, 95% CI [-52.28, -24.54]
- vmaf_p5 vs fugu: ML advantage -0.7982, 95% CI [-1.035, -0.5593]
- total_bytes vs dashjs_bola: ML advantage -2.879e+05, 95% CI [-4.919e+05, -9.144e+04]
- ssim_db_abs_change vs fugu: ML advantage -0.01587, 95% CI [-0.02086, -0.01074]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4002 | 3681 | 321.8 | [301, 343.1] | 10.78 | 29.87 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004029 | 0.005607 | 0.001578 | [0.001122, 0.002018] | 0.0002309 | 6.834 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.72 | 90.01 | 2.718 | [2.56, 2.875] | 0.07999 | 33.98 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4002 | 3616 | 386.3 | [362.8, 410.9] | 12.18 | 31.72 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.72 | 88.62 | 4.102 | [3.911, 4.298] | 0.09923 | 41.34 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4002 | 3413 | 589.7 | [569.6, 610] | 10.19 | 57.86 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004029 | 0.02305 | 0.01902 | [0.01787, 0.02017] | 0.0005794 | 32.83 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.72 | 90.52 | 2.201 | [2.078, 2.328] | 0.06392 | 34.43 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4002 | 3439 | 563.3 | [485.6, 653.5] | 42.91 | 13.13 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004029 | 0.03941 | 0.03538 | [0.03364, 0.03725] | 0.0009157 | 38.63 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004029 | 0.004479 | 0.0004498 | [2.452e-05, 0.0008565] | 0.0002114 | 2.127 | 0.01850 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.72 | 92.4 | 0.3276 | [0.2501, 0.4067] | 0.0396 | 8.273 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 321.8 [301, 343.1] | 38.36 [20.68, 57.82] | 605.2 [574.7, 636.7] | n/a | 8.743 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001578 [0.001122, 0.002018] | 0.0001752 [0.0001023, 0.0002615] | 0.002981 [0.002069, 0.003848] | n/a | 5.68 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.718 [2.56, 2.875] | 0.1399 [0.07784, 0.209] | 5.296 [5.056, 5.552] | n/a | 2.718 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 386.3 [362.8, 410.9] | 65.24 [44.3, 87.78] | 707.4 [673.3, 741.4] | n/a | 10.68 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.102 [3.911, 4.298] | 0.3968 [0.3043, 0.4958] | 7.807 [7.536, 8.086] | n/a | 4.102 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 589.7 [569.6, 610] | 240.6 [227.7, 253.5] | 938.9 [911.4, 967.5] | n/a | 17.28 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01902 [0.01787, 0.02017] | 0.0005317 [0.0003613, 0.000723] | 0.03751 [0.03566, 0.03935] | n/a | 68.47 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.201 [2.078, 2.328] | 0.09993 [0.06569, 0.1352] | 4.301 [4.097, 4.516] | n/a | 2.201 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 563.3 [485.6, 653.5] | 116.2 [106.2, 126] | 1010 [862.5, 1190] | n/a | 16.38 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03538 [0.03364, 0.03725] | 0.0007906 [0.0005259, 0.001081] | 0.06996 [0.06737, 0.07268] | n/a | 127.4 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 2000 | 38.36 [20.68, 57.82] | 0.0001752 [0.0001023, 0.0002615] | 0.1399 [0.07784, 0.209] | 65.24 [44.3, 87.78] | 0.3968 [0.3043, 0.4958] | 240.6 [227.7, 253.5] | 0.0005317 [0.0003613, 0.000723] | 0.09993 [0.06569, 0.1352] | 116.2 [106.2, 126] | 0.0007906 [0.0005259, 0.001081] |
| slow | 2000 | 605.2 [574.7, 636.7] | 0.002981 [0.002069, 0.003848] | 5.296 [5.056, 5.552] | 707.4 [673.3, 741.4] | 7.807 [7.536, 8.086] | 938.9 [911.4, 967.5] | 0.03751 [0.03566, 0.03935] | 4.301 [4.097, 4.516] | 1010 [862.5, 1190] | 0.06996 [0.06737, 0.07268] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4002 [3934, 4071] | 3681 [3601, 3759] | 3616 [3536, 3695] | 3413 [3333, 3491] | 3439 [3308, 3559] | 321.8 [301, 343.1] | 386.3 [362.8, 410.9] | 589.7 [569.6, 610] | 563.3 [485.6, 653.5] |
| rebuffer_ratio (lower better) | 0.004029 [0.003234, 0.004903] | 0.005607 [0.00481, 0.006486] | 0.004479 [0.00374, 0.005269] | 0.02305 [0.02164, 0.02451] | 0.03941 [0.03718, 0.04175] | 0.001578 [0.001122, 0.002018] | 0.0004498 [2.452e-05, 0.0008565] | 0.01902 [0.01787, 0.02017] | 0.03538 [0.03364, 0.03725] |
| vmaf_mean | 92.72 [92.44, 93] | 90.01 [89.6, 90.4] | 88.62 [88.21, 89.03] | 90.52 [90.15, 90.89] | 92.4 [92.09, 92.7] | 2.718 [2.56, 2.875] | 4.102 [3.911, 4.298] | 2.201 [2.078, 2.328] | 0.3276 [0.2501, 0.4067] |
| p1203_o46 | 4.047 [4.023, 4.071] | 3.761 [3.731, 3.791] | 3.701 [3.669, 3.732] | 3.581 [3.547, 3.614] | 3.504 [3.465, 3.541] | 0.2863 [0.2717, 0.3011] | 0.3464 [0.3289, 0.3643] | 0.4665 [0.4474, 0.4861] | 0.5433 [0.5194, 0.5678] |
| stall_count (lower better) | 0.4268 [0.3474, 0.5125] | 0.7275 [0.6529, 0.8091] | 0.5833 [0.5128, 0.6604] | 1.847 [1.744, 1.953] | 3.735 [3.571, 3.903] | 0.3008 [0.249, 0.3498] | 0.1565 [0.1088, 0.202] | 1.421 [1.342, 1.499] | 3.308 [3.17, 3.449] |
| stall_duration_s (lower better) | 0.5204 [0.3938, 0.6629] | 0.6769 [0.5505, 0.8176] | 0.5487 [0.4307, 0.6826] | 2.635 [2.439, 2.847] | 6.545 [5.19, 8.136] | 0.1565 [0.102, 0.2093] | 0.02831 [-0.02163, 0.07646] | 2.114 [1.964, 2.275] | 6.025 [4.775, 7.496] |
| startup_time_s (lower better) | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.646 [0.601, 0.6934] | 0.646 [0.601, 0.6934] | 0 [0, 0] | 0 [0, 0] | 0.04003 [0.02494, 0.05788] | 0.04003 [0.02494, 0.05788] |
| delivered_bitrate_kbps | 4175 [4111, 4240] | 3916 [3842, 3990] | 3865 [3789, 3938] | 3917 [3846, 3986] | 4214 [4146, 4281] | 259.2 [240.7, 278.3] | 310.7 [290.4, 331.8] | 258.5 [244.7, 272.5] | -38.7 [-52.28, -24.54] |
| switch_count (lower better) | 4.043 [3.919, 4.173] | 5.434 [5.248, 5.624] | 6.779 [6.531, 7.034] | 12.29 [12.03, 12.55] | 13.02 [12.71, 13.34] | 1.39 [1.246, 1.534] | 2.736 [2.531, 2.946] | 8.248 [8.04, 8.459] | 8.976 [8.733, 9.221] |
| switch_magnitude_rungs (lower better) | 6.79 [6.674, 6.909] | 10.16 [9.887, 10.43] | 13.22 [12.81, 13.65] | 16.66 [16.38, 16.94] | 17.75 [17.38, 18.13] | 3.369 [3.129, 3.608] | 6.434 [6.052, 6.826] | 9.874 [9.626, 10.12] | 10.96 [10.62, 11.3] |
| switch_magnitude_kbps (lower better) | 6219 [6111, 6331] | 8910 [8661, 9163] | 9993 [9693, 1.03e+04] | 1.601e+04 [1.573e+04, 1.631e+04] | 1.792e+04 [1.751e+04, 1.834e+04] | 2691 [2480, 2905] | 3773 [3512, 4036] | 9793 [9535, 1.006e+04] | 1.17e+04 [1.132e+04, 1.208e+04] |
| yin_qoe_vmaf | 88.26 [87.68, 88.81] | 84.34 [83.66, 84.98] | 82.17 [81.48, 82.83] | 80.79 [79.96, 81.59] | 75.14 [71.76, 78.05] | 3.923 [3.699, 4.149] | 6.094 [5.805, 6.389] | 7.477 [7.094, 7.886] | 13.13 [10.61, 16.09] |
| worst_stall_s (lower better) | 0.2079 [0.1721, 0.2472] | 0.3158 [0.2845, 0.349] | 0.2682 [0.2421, 0.2954] | 1.414 [1.299, 1.548] | 1.915 [1.711, 2.142] | 0.1079 [0.07048, 0.1428] | 0.06031 [0.02379, 0.09374] | 1.206 [1.1, 1.329] | 1.707 [1.517, 1.919] |
| worst_segment_vmaf | 62.83 [62.45, 63.2] | 57.02 [56.43, 57.59] | 44.89 [44.11, 45.67] | 57.67 [57.13, 58.2] | 62.06 [61.64, 62.48] | 5.812 [5.409, 6.221] | 17.94 [17.23, 18.66] | 5.163 [4.78, 5.551] | 0.7703 [0.5682, 0.9768] |
| vmaf_p5 | 84.27 [83.7, 84.83] | 79.05 [78.29, 79.79] | 69.67 [68.72, 70.6] | 79.38 [78.65, 80.08] | 85.07 [84.49, 85.65] | 5.22 [4.85, 5.601] | 14.6 [13.98, 15.24] | 4.896 [4.515, 5.293] | -0.7982 [-1.035, -0.5593] |
| worst_segment_bitrate_kbps | 545.5 [540.9, 550] | 472.5 [465.9, 479.1] | 369.5 [361.3, 377.5] | 468.6 [461.7, 475.4] | 531.1 [525.7, 536.3] | 73.02 [68.46, 77.62] | 176.1 [168.7, 183.4] | 76.91 [71.96, 81.9] | 14.47 [12.29, 16.71] |
| worst_switch_step_rungs (lower better) | 3.382 [3.329, 3.434] | 3.986 [3.936, 4.035] | 4.474 [4.427, 4.523] | 3.76 [3.709, 3.809] | 3.992 [3.948, 4.036] | 0.6045 [0.5711, 0.6383] | 1.093 [1.044, 1.143] | 0.378 [0.3457, 0.4095] | 0.6102 [0.5788, 0.6424] |
| redownload_bytes (lower better) | 1.151e+05 [1.068e+05, 1.235e+05] | 2.753e+06 [2.622e+06, 2.887e+06] | 2.892e+06 [2.752e+06, 3.032e+06] | 3.788e+06 [3.649e+06, 3.93e+06] | 2.153e+06 [2.054e+06, 2.254e+06] | 2.638e+06 [2.508e+06, 2.77e+06] | 2.777e+06 [2.64e+06, 2.916e+06] | 3.673e+06 [3.536e+06, 3.813e+06] | 2.038e+06 [1.938e+06, 2.139e+06] |
| total_bytes (lower better) | 5.234e+07 [5.153e+07, 5.314e+07] | 5.285e+07 [5.199e+07, 5.37e+07] | 5.205e+07 [5.118e+07, 5.29e+07] | 5.398e+07 [5.317e+07, 5.479e+07] | 5.595e+07 [5.518e+07, 5.671e+07] | 5.147e+05 [3.146e+05, 7.103e+05] | -2.879e+05 [-4.919e+05, -9.144e+04] | 1.648e+06 [1.461e+06, 1.834e+06] | 3.609e+06 [3.38e+06, 3.837e+06] |
| ssim_db_mean | 18.89 [18.83, 18.95] | 18.5 [18.42, 18.57] | 18.35 [18.27, 18.43] | 18.53 [18.46, 18.6] | 18.88 [18.81, 18.94] | 0.3946 [0.3731, 0.417] | 0.5381 [0.5116, 0.5658] | 0.3574 [0.3412, 0.3744] | 0.01124 [-0.001738, 0.02469] |
| ssim_db_abs_change (lower better) | 0.6885 [0.6848, 0.6921] | 0.8215 [0.8156, 0.8276] | 0.9034 [0.895, 0.9121] | 0.7067 [0.7014, 0.7121] | 0.6726 [0.6673, 0.6781] | 0.133 [0.1269, 0.1393] | 0.2149 [0.2053, 0.2248] | 0.01821 [0.01332, 0.02319] | -0.01587 [-0.02086, -0.01074] |
| puffer_objective | 18.01 [17.91, 18.1] | 17.42 [17.31, 17.53] | 17.25 [17.13, 17.35] | 16.79 [16.64, 16.92] | 15.6 [14.95, 16.16] | 0.5876 [0.5523, 0.6225] | 0.7601 [0.7196, 0.8011] | 1.221 [1.153, 1.293] | 2.405 [1.907, 2.995] |
| ssim_db_switch_part (lower better) | 0.1588 [0.1568, 0.1609] | 0.2784 [0.2721, 0.2849] | 0.3808 [0.3698, 0.3919] | 0.3219 [0.3167, 0.3271] | 0.3221 [0.3153, 0.3291] | 0.1196 [0.1132, 0.1261] | 0.2219 [0.2109, 0.2333] | 0.1631 [0.1577, 0.1683] | 0.1633 [0.1563, 0.1705] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1131 [0.03166, 0.2217] | 1.146 [0.9453, 1.295] | 0.8816 [0.7398, 1.027] | 7.304 [6.953, 7.785] | 11.61 [11.12, 12.11] | 1.033 (ub 1.164) | 0.7686 (ub 0.8875) | 7.191 (ub 7.543) | 11.49 (ub 11.89) |
| stall_duration_s_p99 | 10.02 [7.912, 14.12] | 9.734 [8.126, 12.9] | 6.759 [5.533, 9.066] | 22.97 [18.63, 27.72] | 36.35 [29.76, 46.3] | -0.2862 (ub 1.227) | -3.261 (ub -1.665) | 12.95 (ub 14.82) | 26.33 (ub 32.75) |
| stall_duration_s_max | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 172.1 [84.34, 172.1] | 1456 [866.1, 1456] | 0 (ub 8.618) | 0 (ub 0) | 54.4 (ub 79.6) | 1338 (ub 1363) |
| startup_time_s_p90 | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.318, 1.576] | 1.448 [1.318, 1.576] | 0 (ub 0) | 0 (ub 0) | -0.000427 (ub 0) | -0.000427 (ub 0) |
| startup_time_s_p99 | 5.412 [4.238, 7.075] | 5.412 [4.238, 7.075] | 5.412 [4.238, 7.075] | 7.062 [5.222, 7.526] | 7.062 [5.222, 7.526] | 0 (ub 0) | 0 (ub 0) | 1.65 (ub 2.179) | 1.65 (ub 2.179) |
| startup_time_s_max | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 30.42 [20.51, 30.42] | 30.42 [20.51, 30.42] | 0 (ub 0) | 0 (ub 0) | 10.3 (ub 10.3) | 10.3 (ub 10.3) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 1 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 321.8 [301, 343.1], p 0.0001 | 386.3 [362.8, 410.9], p 0.0001 | 589.7 [569.6, 610], p 0.0001 | 563.3 [485.6, 653.5], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 429.4 [403.1, 456.3], p 0.0001 | 537.3 [505.8, 569.9], p 0.0001 | 981.4 [954.1, 1009], p 0.0001 | 1031 [947.6, 1128], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 331.2 [309.4, 353.5], p 0.0001 | 388 [363.8, 413.1], p 0.0001 | 719 [692.5, 746.2], p 0.0001 | 927.2 [775.1, 1107], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 263.9 [245.9, 282.3], p 0.0001 | 314.1 [294.1, 335], p 0.0001 | 486.3 [468.4, 504.4], p 0.0001 | 488.7 [411.3, 579.1], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
