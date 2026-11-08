# R19 simulator development check (r19f, none_j0, 4000 windows): FAIL

Candidate R19_r19f_none_j0. 4000 windows, 3625 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 7.09. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 303.4 | 27.51 | True |
| dashjs_throughput:rebuffer_ratio | 0.001604 | 7.09 | True |
| dashjs_throughput:vmaf_mean | 2.78 | 33.48 | True |
| dashjs_bola:yin_qoe_bitrate | 367.9 | 29.55 | True |
| dashjs_bola:vmaf_mean | 4.164 | 40.96 | True |
| robustmpc:yin_qoe_bitrate | 571.3 | 54.79 | True |
| robustmpc:rebuffer_ratio | 0.01905 | 32.44 | True |
| robustmpc:vmaf_mean | 2.262 | 34.65 | True |
| fugu:yin_qoe_bitrate | 544.9 | 12.73 | True |
| fugu:rebuffer_ratio | 0.0354 | 38.54 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0004761 | 2.28 | - |
| (fugu:vmaf_mean, descriptive) | 0.3894 | 10.15 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -54.81, 95% CI [-68.3, -41.04]
- vmaf_p5 vs fugu: ML advantage -0.3711, 95% CI [-0.5618, -0.1779]
- total_bytes vs dashjs_bola: ML advantage -2.979e+05, 95% CI [-5.051e+05, -9.969e+04]
- ssim_db_abs_change vs fugu: ML advantage -0.01681, 95% CI [-0.02188, -0.01163]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3984 | 3681 | 303.4 | [282.2, 325.4] | 11.03 | 27.51 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004003 | 0.005607 | 0.001604 | [0.001157, 0.002037] | 0.0002264 | 7.086 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.79 | 90.01 | 2.78 | [2.617, 2.944] | 0.08303 | 33.48 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3984 | 3616 | 367.9 | [343.9, 393.1] | 12.45 | 29.55 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.79 | 88.62 | 4.164 | [3.968, 4.366] | 0.1017 | 40.96 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3984 | 3413 | 571.3 | [550.9, 592] | 10.43 | 54.79 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004003 | 0.02305 | 0.01905 | [0.01789, 0.02023] | 0.0005871 | 32.44 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.79 | 90.52 | 2.262 | [2.137, 2.392] | 0.0653 | 34.65 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3984 | 3439 | 544.9 | [467.4, 635.4] | 42.82 | 12.73 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004003 | 0.03941 | 0.0354 | [0.03367, 0.03729] | 0.0009185 | 38.54 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004003 | 0.004479 | 0.0004761 | [6.143e-05, 0.0008808] | 0.0002088 | 2.28 | 0.01430 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.79 | 92.4 | 0.3894 | [0.3135, 0.4655] | 0.03836 | 10.15 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 303.4 [282.2, 325.4] | 2.519 [-15.78, 22.87] | 604.3 [573.6, 635.9] | n/a | 8.243 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001604 [0.001157, 0.002037] | 0.0001677 [8.784e-05, 0.0002602] | 0.003041 [0.002154, 0.003889] | n/a | 5.775 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.78 [2.617, 2.944] | 0.0828 [0.01147, 0.1651] | 5.477 [5.23, 5.742] | n/a | 2.78 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 367.9 [343.9, 393.1] | 29.4 [7.48, 52.6] | 706.5 [672.4, 740.9] | n/a | 10.17 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.164 [3.968, 4.366] | 0.3397 [0.2404, 0.4487] | 7.988 [7.713, 8.272] | n/a | 4.164 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 571.3 [550.9, 592] | 204.7 [191.8, 217.9] | 937.9 [909.9, 966.4] | n/a | 16.74 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01905 [0.01789, 0.02023] | 0.0005242 [0.0003527, 0.0007123] | 0.03757 [0.03568, 0.03944] | n/a | 68.57 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.262 [2.137, 2.392] | 0.04287 [0.01508, 0.07388] | 4.482 [4.274, 4.697] | n/a | 2.262 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 544.9 [467.4, 635.4] | 80.35 [70.82, 89.77] | 1009 [862.9, 1188] | n/a | 15.84 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.0354 [0.03367, 0.03729] | 0.0007831 [0.0005207, 0.001065] | 0.07002 [0.06742, 0.07277] | n/a | 127.5 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 2000 | 2.519 [-15.78, 22.87] | 0.0001677 [8.784e-05, 0.0002602] | 0.0828 [0.01147, 0.1651] | 29.4 [7.48, 52.6] | 0.3397 [0.2404, 0.4487] | 204.7 [191.8, 217.9] | 0.0005242 [0.0003527, 0.0007123] | 0.04287 [0.01508, 0.07388] | 80.35 [70.82, 89.77] | 0.0007831 [0.0005207, 0.001065] |
| slow | 2000 | 604.3 [573.6, 635.9] | 0.003041 [0.002154, 0.003889] | 5.477 [5.23, 5.742] | 706.5 [672.4, 740.9] | 7.988 [7.713, 8.272] | 937.9 [909.9, 966.4] | 0.03757 [0.03568, 0.03944] | 4.482 [4.274, 4.697] | 1009 [862.9, 1188] | 0.07002 [0.06742, 0.07277] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3984 [3916, 4052] | 3681 [3601, 3759] | 3616 [3536, 3695] | 3413 [3333, 3491] | 3439 [3308, 3559] | 303.4 [282.2, 325.4] | 367.9 [343.9, 393.1] | 571.3 [550.9, 592] | 544.9 [467.4, 635.4] |
| rebuffer_ratio (lower better) | 0.004003 [0.003231, 0.004848] | 0.005607 [0.00481, 0.006486] | 0.004479 [0.00374, 0.005269] | 0.02305 [0.02164, 0.02451] | 0.03941 [0.03718, 0.04175] | 0.001604 [0.001157, 0.002037] | 0.0004761 [6.143e-05, 0.0008808] | 0.01905 [0.01789, 0.02023] | 0.0354 [0.03367, 0.03729] |
| vmaf_mean | 92.79 [92.51, 93.06] | 90.01 [89.6, 90.4] | 88.62 [88.21, 89.03] | 90.52 [90.15, 90.89] | 92.4 [92.09, 92.7] | 2.78 [2.617, 2.944] | 4.164 [3.968, 4.366] | 2.262 [2.137, 2.392] | 0.3894 [0.3135, 0.4655] |
| p1203_o46 | 4.046 [4.022, 4.07] | 3.761 [3.731, 3.791] | 3.701 [3.669, 3.732] | 3.581 [3.547, 3.614] | 3.504 [3.465, 3.541] | 0.2848 [0.2698, 0.2999] | 0.3449 [0.3271, 0.3631] | 0.4649 [0.4457, 0.4846] | 0.5418 [0.5178, 0.5662] |
| stall_count (lower better) | 0.4542 [0.3699, 0.5453] | 0.7275 [0.6529, 0.8091] | 0.5833 [0.5128, 0.6604] | 1.847 [1.744, 1.953] | 3.735 [3.571, 3.903] | 0.2732 [0.2104, 0.3305] | 0.129 [0.06963, 0.1823] | 1.393 [1.311, 1.476] | 3.28 [3.141, 3.423] |
| stall_duration_s (lower better) | 0.5092 [0.3886, 0.6443] | 0.6769 [0.5505, 0.8176] | 0.5487 [0.4307, 0.6826] | 2.635 [2.439, 2.847] | 6.545 [5.19, 8.136] | 0.1677 [0.1136, 0.2203] | 0.0395 [-0.01038, 0.08709] | 2.126 [1.972, 2.291] | 6.036 [4.783, 7.512] |
| startup_time_s (lower better) | 0.646 [0.601, 0.6934] | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.646 [0.601, 0.6934] | 0.646 [0.601, 0.6934] | -0.04003 [-0.05788, -0.02494] | -0.04003 [-0.05788, -0.02494] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4159 [4095, 4223] | 3916 [3842, 3990] | 3865 [3789, 3938] | 3917 [3846, 3986] | 4214 [4146, 4281] | 243.1 [224.3, 262.7] | 294.6 [273.8, 316.2] | 242.4 [228.6, 256.6] | -54.81 [-68.3, -41.04] |
| switch_count (lower better) | 4.228 [4.106, 4.355] | 5.434 [5.248, 5.624] | 6.779 [6.531, 7.034] | 12.29 [12.03, 12.55] | 13.02 [12.71, 13.34] | 1.206 [1.057, 1.356] | 2.551 [2.343, 2.766] | 8.063 [7.853, 8.278] | 8.792 [8.545, 9.04] |
| switch_magnitude_rungs (lower better) | 6.819 [6.705, 6.937] | 10.16 [9.887, 10.43] | 13.22 [12.81, 13.65] | 16.66 [16.38, 16.94] | 17.75 [17.38, 18.13] | 3.34 [3.099, 3.58] | 6.404 [6.021, 6.798] | 9.844 [9.599, 10.09] | 10.93 [10.59, 11.27] |
| switch_magnitude_kbps (lower better) | 6217 [6111, 6326] | 8910 [8661, 9163] | 9993 [9693, 1.03e+04] | 1.601e+04 [1.573e+04, 1.631e+04] | 1.792e+04 [1.751e+04, 1.834e+04] | 2693 [2481, 2908] | 3775 [3514, 4040] | 9795 [9534, 1.006e+04] | 1.17e+04 [1.132e+04, 1.208e+04] |
| yin_qoe_vmaf | 88.25 [87.66, 88.81] | 84.34 [83.66, 84.98] | 82.17 [81.48, 82.83] | 80.79 [79.96, 81.59] | 75.14 [71.76, 78.05] | 3.907 [3.68, 4.131] | 6.077 [5.784, 6.378] | 7.461 [7.071, 7.873] | 13.11 [10.6, 16.06] |
| worst_stall_s (lower better) | 0.199 [0.167, 0.2332] | 0.3158 [0.2845, 0.349] | 0.2682 [0.2421, 0.2954] | 1.414 [1.299, 1.548] | 1.915 [1.711, 2.142] | 0.1168 [0.08502, 0.1475] | 0.06922 [0.03727, 0.0992] | 1.215 [1.103, 1.344] | 1.716 [1.525, 1.93] |
| worst_segment_vmaf | 63.23 [62.89, 63.57] | 57.02 [56.43, 57.59] | 44.89 [44.11, 45.67] | 57.67 [57.13, 58.2] | 62.06 [61.64, 62.48] | 6.211 [5.801, 6.622] | 18.34 [17.63, 19.06] | 5.562 [5.189, 5.939] | 1.169 [0.9863, 1.354] |
| vmaf_p5 | 84.7 [84.18, 85.21] | 79.05 [78.29, 79.79] | 69.67 [68.72, 70.6] | 79.38 [78.65, 80.08] | 85.07 [84.49, 85.65] | 5.647 [5.247, 6.043] | 15.03 [14.4, 15.67] | 5.323 [4.963, 5.698] | -0.3711 [-0.5618, -0.1779] |
| worst_segment_bitrate_kbps | 548.2 [543.7, 552.4] | 472.5 [465.9, 479.1] | 369.5 [361.3, 377.5] | 468.6 [461.7, 475.4] | 531.1 [525.7, 536.3] | 75.64 [70.96, 80.27] | 178.7 [171.3, 186] | 79.52 [74.68, 84.42] | 17.08 [15.02, 19.19] |
| worst_switch_step_rungs (lower better) | 3.231 [3.183, 3.279] | 3.986 [3.936, 4.035] | 4.474 [4.427, 4.523] | 3.76 [3.709, 3.809] | 3.992 [3.948, 4.036] | 0.7552 [0.7218, 0.7891] | 1.244 [1.197, 1.291] | 0.5288 [0.4958, 0.5615] | 0.761 [0.7314, 0.7909] |
| redownload_bytes (lower better) | 3.144e+05 [3.043e+05, 3.244e+05] | 2.753e+06 [2.622e+06, 2.887e+06] | 2.892e+06 [2.752e+06, 3.032e+06] | 3.788e+06 [3.649e+06, 3.93e+06] | 2.153e+06 [2.054e+06, 2.254e+06] | 2.438e+06 [2.303e+06, 2.577e+06] | 2.577e+06 [2.434e+06, 2.722e+06] | 3.474e+06 [3.331e+06, 3.619e+06] | 1.839e+06 [1.734e+06, 1.945e+06] |
| total_bytes (lower better) | 5.235e+07 [5.153e+07, 5.315e+07] | 5.285e+07 [5.199e+07, 5.37e+07] | 5.205e+07 [5.118e+07, 5.29e+07] | 5.398e+07 [5.317e+07, 5.479e+07] | 5.595e+07 [5.518e+07, 5.671e+07] | 5.047e+05 [3.051e+05, 6.985e+05] | -2.979e+05 [-5.051e+05, -9.969e+04] | 1.638e+06 [1.452e+06, 1.82e+06] | 3.599e+06 [3.373e+06, 3.82e+06] |
| ssim_db_mean | 18.88 [18.81, 18.94] | 18.5 [18.42, 18.57] | 18.35 [18.27, 18.43] | 18.53 [18.46, 18.6] | 18.88 [18.81, 18.94] | 0.3803 [0.3577, 0.4032] | 0.5238 [0.4966, 0.5517] | 0.3431 [0.3265, 0.3602] | -0.003081 [-0.01597, 0.01011] |
| ssim_db_abs_change (lower better) | 0.6894 [0.6857, 0.6931] | 0.8215 [0.8156, 0.8276] | 0.9034 [0.895, 0.9121] | 0.7067 [0.7014, 0.7121] | 0.6726 [0.6673, 0.6781] | 0.1321 [0.1259, 0.1385] | 0.214 [0.2043, 0.224] | 0.01727 [0.01234, 0.02233] | -0.01681 [-0.02188, -0.01163] |
| puffer_objective | 18 [17.9, 18.09] | 17.42 [17.31, 17.53] | 17.25 [17.13, 17.35] | 16.79 [16.64, 16.92] | 15.6 [14.95, 16.16] | 0.5768 [0.5411, 0.613] | 0.7493 [0.7085, 0.7909] | 1.21 [1.141, 1.283] | 2.395 [1.894, 2.988] |
| ssim_db_switch_part (lower better) | 0.1586 [0.1566, 0.1607] | 0.2784 [0.2721, 0.2849] | 0.3808 [0.3698, 0.3919] | 0.3219 [0.3167, 0.3271] | 0.3221 [0.3153, 0.3291] | 0.1198 [0.1133, 0.1263] | 0.2222 [0.211, 0.2336] | 0.1633 [0.1579, 0.1686] | 0.1635 [0.1566, 0.1706] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1673 [0.05896, 0.3059] | 1.146 [0.9453, 1.295] | 0.8816 [0.7398, 1.027] | 7.304 [6.953, 7.785] | 11.61 [11.12, 12.11] | 0.9787 (ub 1.12) | 0.7143 (ub 0.8407) | 7.137 (ub 7.489) | 11.44 (ub 11.83) |
| stall_duration_s_p99 | 9.808 [7.968, 12.66] | 9.734 [8.126, 12.9] | 6.759 [5.533, 9.066] | 22.97 [18.63, 27.72] | 36.35 [29.76, 46.3] | -0.07457 (ub 1.249) | -3.05 (ub -1.653) | 13.16 (ub 15.15) | 26.54 (ub 33.63) |
| stall_duration_s_max | 109.8 [77.88, 109.8] | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 172.1 [84.34, 172.1] | 1456 [866.1, 1456] | 7.892 (ub 16.81) | 7.892 (ub 7.892) | 62.29 (ub 87.79) | 1346 (ub 1371) |
| startup_time_s_p90 | 1.448 [1.318, 1.576] | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.318, 1.576] | 1.448 [1.318, 1.576] | 0.000427 (ub 0.01976) | 0.000427 (ub 0.01976) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 7.062 [5.222, 7.526] | 5.412 [4.238, 7.075] | 5.412 [4.238, 7.075] | 7.062 [5.222, 7.526] | 7.062 [5.222, 7.526] | -1.65 (ub -0.253) | -1.65 (ub -0.253) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 30.42 [20.51, 30.42] | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 30.42 [20.51, 30.42] | 30.42 [20.51, 30.42] | -10.3 (ub -2.888) | -10.3 (ub -2.888) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / startup_time_s / dashjs_throughput: ML advantage -0.04003, p 1.1e-06, Holm 8.8e-05
- pooled / startup_time_s / dashjs_bola: ML advantage -0.04003, p 1.1e-06, Holm 8.8e-05
(uncorrected one-sided 0.05 cells, descriptive: 5 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 303.4 [282.2, 325.4], p 0.0001 | 367.9 [343.9, 393.1], p 0.0001 | 571.3 [550.9, 592], p 0.0001 | 544.9 [467.4, 635.4], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 411.1 [384.2, 438.6], p 0.0001 | 518.9 [486.7, 552.5], p 0.0001 | 963.1 [935.4, 991.1], p 0.0001 | 1013 [929.2, 1109], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 311.1 [288.7, 334], p 0.0001 | 367.9 [343, 393.9], p 0.0001 | 698.9 [671.9, 726.6], p 0.0001 | 907 [755.2, 1086], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 248.1 [229.9, 267.1], p 0.0001 | 298.3 [277.8, 319.6], p 0.0001 | 470.5 [452.5, 488.8], p 0.0001 | 472.9 [395.7, 563.1], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
