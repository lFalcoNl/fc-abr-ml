# R19 simulator development check (r19b, none_j0, 4000 windows): PASS

Candidate R19_r19b_none_j0. 4000 windows, 3625 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 7.40. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 296.7 | 26.82 | True |
| dashjs_throughput:rebuffer_ratio | 0.001654 | 7.40 | True |
| dashjs_throughput:vmaf_mean | 2.651 | 33.04 | True |
| dashjs_bola:yin_qoe_bitrate | 361.2 | 28.95 | True |
| dashjs_bola:vmaf_mean | 4.035 | 40.49 | True |
| robustmpc:yin_qoe_bitrate | 564.6 | 54.12 | True |
| robustmpc:rebuffer_ratio | 0.0191 | 32.96 | True |
| robustmpc:vmaf_mean | 2.134 | 33.18 | True |
| fugu:yin_qoe_bitrate | 538.2 | 12.52 | True |
| fugu:rebuffer_ratio | 0.03545 | 38.59 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0005255 | 2.55 | - |
| (fugu:vmaf_mean, descriptive) | 0.2608 | 6.51 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -63.71, 95% CI [-77.32, -49.85]
- vmaf_p5 vs fugu: ML advantage -0.9247, 95% CI [-1.159, -0.69]
- total_bytes vs dashjs_bola: ML advantage -2.202e+05, 95% CI [-4.272e+05, -2.204e+04]
- ssim_db_mean vs fugu: ML advantage -0.01931, 95% CI [-0.03247, -0.005607]
- ssim_db_abs_change vs fugu: ML advantage -0.01848, 95% CI [-0.02356, -0.01332]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3977 | 3681 | 296.7 | [275.6, 318.8] | 11.06 | 26.82 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003954 | 0.005607 | 0.001654 | [0.001214, 0.00208] | 0.0002234 | 7.4 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.66 | 90.01 | 2.651 | [2.492, 2.81] | 0.08024 | 33.04 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3977 | 3616 | 361.2 | [337.2, 386.3] | 12.48 | 28.95 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.66 | 88.62 | 4.035 | [3.845, 4.231] | 0.09966 | 40.49 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3977 | 3413 | 564.6 | [544, 585.4] | 10.43 | 54.12 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003954 | 0.02305 | 0.0191 | [0.01795, 0.02025] | 0.0005793 | 32.96 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.66 | 90.52 | 2.134 | [2.01, 2.262] | 0.0643 | 33.18 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3977 | 3439 | 538.2 | [460.6, 628.8] | 43 | 12.52 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003954 | 0.03941 | 0.03545 | [0.03372, 0.03732] | 0.0009187 | 38.59 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003954 | 0.004479 | 0.0005255 | [0.0001118, 0.0009198] | 0.0002062 | 2.549 | 0.00660 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.66 | 92.4 | 0.2608 | [0.1821, 0.3403] | 0.04009 | 6.506 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 296.7 [275.6, 318.8] | -8.286 [-26.48, 11.69] | 601.7 [571.3, 633.4] | n/a | 8.061 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001654 [0.001214, 0.00208] | 0.0001773 [9.921e-05, 0.0002673] | 0.00313 [0.002246, 0.003971] | n/a | 5.953 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.651 [2.492, 2.81] | 0.03903 [-0.02426, 0.1095] | 5.264 [5.023, 5.517] | n/a | 2.651 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 361.2 [337.2, 386.3] | 18.59 [-3.074, 41.56] | 703.9 [669.8, 738.4] | n/a | 9.989 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.035 [3.845, 4.231] | 0.2959 [0.2028, 0.3964] | 7.774 [7.505, 8.052] | n/a | 4.035 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 564.6 [544, 585.4] | 193.9 [180.8, 207.4] | 935.3 [907.9, 963.4] | n/a | 16.54 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0191 [0.01795, 0.02025] | 0.0005338 [0.0003641, 0.0007215] | 0.03766 [0.03581, 0.03949] | n/a | 68.75 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.134 [2.01, 2.262] | -0.0009024 [-0.03624, 0.03454] | 4.268 [4.063, 4.483] | n/a | 2.134 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 538.2 [460.6, 628.8] | 69.55 [59.61, 79.39] | 1007 [859.3, 1186] | n/a | 15.65 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03545 [0.03372, 0.03732] | 0.0007927 [0.000529, 0.00108] | 0.07011 [0.06752, 0.07286] | n/a | 127.6 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 2000 | -8.286 [-26.48, 11.69] | 0.0001773 [9.921e-05, 0.0002673] | 0.03903 [-0.02426, 0.1095] | 18.59 [-3.074, 41.56] | 0.2959 [0.2028, 0.3964] | 193.9 [180.8, 207.4] | 0.0005338 [0.0003641, 0.0007215] | -0.0009024 [-0.03624, 0.03454] | 69.55 [59.61, 79.39] | 0.0007927 [0.000529, 0.00108] |
| slow | 2000 | 601.7 [571.3, 633.4] | 0.00313 [0.002246, 0.003971] | 5.264 [5.023, 5.517] | 703.9 [669.8, 738.4] | 7.774 [7.505, 8.052] | 935.3 [907.9, 963.4] | 0.03766 [0.03581, 0.03949] | 4.268 [4.063, 4.483] | 1007 [859.3, 1186] | 0.07011 [0.06752, 0.07286] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3977 [3909, 4045] | 3681 [3601, 3759] | 3616 [3536, 3695] | 3413 [3333, 3491] | 3439 [3308, 3559] | 296.7 [275.6, 318.8] | 361.2 [337.2, 386.3] | 564.6 [544, 585.4] | 538.2 [460.6, 628.8] |
| rebuffer_ratio (lower better) | 0.003954 [0.003164, 0.004812] | 0.005607 [0.00481, 0.006486] | 0.004479 [0.00374, 0.005269] | 0.02305 [0.02164, 0.02451] | 0.03941 [0.03718, 0.04175] | 0.001654 [0.001214, 0.00208] | 0.0005255 [0.0001118, 0.0009198] | 0.0191 [0.01795, 0.02025] | 0.03545 [0.03372, 0.03732] |
| vmaf_mean | 92.66 [92.37, 92.94] | 90.01 [89.6, 90.4] | 88.62 [88.21, 89.03] | 90.52 [90.15, 90.89] | 92.4 [92.09, 92.7] | 2.651 [2.492, 2.81] | 4.035 [3.845, 4.231] | 2.134 [2.01, 2.262] | 0.2608 [0.1821, 0.3403] |
| p1203_o46 | 4.043 [4.019, 4.067] | 3.761 [3.731, 3.791] | 3.701 [3.669, 3.732] | 3.581 [3.547, 3.614] | 3.504 [3.465, 3.541] | 0.2822 [0.2674, 0.2973] | 0.3423 [0.3246, 0.3605] | 0.4624 [0.4429, 0.4822] | 0.5393 [0.5152, 0.5639] |
| stall_count (lower better) | 0.42 [0.3415, 0.5053] | 0.7275 [0.6529, 0.8091] | 0.5833 [0.5128, 0.6604] | 1.847 [1.744, 1.953] | 3.735 [3.571, 3.903] | 0.3075 [0.2553, 0.357] | 0.1633 [0.1162, 0.2082] | 1.427 [1.349, 1.507] | 3.315 [3.177, 3.457] |
| stall_duration_s (lower better) | 0.5107 [0.3863, 0.6511] | 0.6769 [0.5505, 0.8176] | 0.5487 [0.4307, 0.6826] | 2.635 [2.439, 2.847] | 6.545 [5.19, 8.136] | 0.1662 [0.114, 0.2164] | 0.03797 [-0.01115, 0.08405] | 2.124 [1.975, 2.283] | 6.034 [4.784, 7.501] |
| startup_time_s (lower better) | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.646 [0.601, 0.6934] | 0.646 [0.601, 0.6934] | 0 [0, 0] | 0 [0, 0] | 0.04003 [0.02494, 0.05788] | 0.04003 [0.02494, 0.05788] |
| delivered_bitrate_kbps | 4150 [4086, 4214] | 3916 [3842, 3990] | 3865 [3789, 3938] | 3917 [3846, 3986] | 4214 [4146, 4281] | 234.2 [215.3, 253.8] | 285.7 [264.8, 307.4] | 233.5 [219.5, 247.9] | -63.71 [-77.32, -49.85] |
| switch_count (lower better) | 4.211 [4.091, 4.336] | 5.434 [5.248, 5.624] | 6.779 [6.531, 7.034] | 12.29 [12.03, 12.55] | 13.02 [12.71, 13.34] | 1.223 [1.077, 1.371] | 2.568 [2.36, 2.782] | 8.081 [7.868, 8.295] | 8.809 [8.562, 9.062] |
| switch_magnitude_rungs (lower better) | 6.765 [6.651, 6.882] | 10.16 [9.887, 10.43] | 13.22 [12.81, 13.65] | 16.66 [16.38, 16.94] | 17.75 [17.38, 18.13] | 3.394 [3.155, 3.633] | 6.459 [6.076, 6.851] | 9.899 [9.652, 10.15] | 10.98 [10.65, 11.32] |
| switch_magnitude_kbps (lower better) | 6203 [6096, 6313] | 8910 [8661, 9163] | 9993 [9693, 1.03e+04] | 1.601e+04 [1.573e+04, 1.631e+04] | 1.792e+04 [1.751e+04, 1.834e+04] | 2707 [2496, 2922] | 3790 [3526, 4054] | 9809 [9550, 1.007e+04] | 1.172e+04 [1.134e+04, 1.21e+04] |
| yin_qoe_vmaf | 88.2 [87.63, 88.75] | 84.34 [83.66, 84.98] | 82.17 [81.48, 82.83] | 80.79 [79.96, 81.59] | 75.14 [71.76, 78.05] | 3.864 [3.643, 4.088] | 6.035 [5.744, 6.331] | 7.419 [7.035, 7.822] | 13.07 [10.55, 16.03] |
| worst_stall_s (lower better) | 0.2012 [0.1671, 0.2387] | 0.3158 [0.2845, 0.349] | 0.2682 [0.2421, 0.2954] | 1.414 [1.299, 1.548] | 1.915 [1.711, 2.142] | 0.1146 [0.0796, 0.1469] | 0.06699 [0.03243, 0.0988] | 1.212 [1.106, 1.332] | 1.713 [1.522, 1.928] |
| worst_segment_vmaf | 62.84 [62.46, 63.21] | 57.02 [56.43, 57.59] | 44.89 [44.11, 45.67] | 57.67 [57.13, 58.2] | 62.06 [61.64, 62.48] | 5.819 [5.417, 6.227] | 17.94 [17.23, 18.66] | 5.17 [4.786, 5.556] | 0.7773 [0.5757, 0.9829] |
| vmaf_p5 | 84.15 [83.59, 84.69] | 79.05 [78.29, 79.79] | 69.67 [68.72, 70.6] | 79.38 [78.65, 80.08] | 85.07 [84.49, 85.65] | 5.094 [4.726, 5.477] | 14.47 [13.86, 15.11] | 4.769 [4.392, 5.163] | -0.9247 [-1.159, -0.69] |
| worst_segment_bitrate_kbps | 545.5 [540.8, 549.9] | 472.5 [465.9, 479.1] | 369.5 [361.3, 377.5] | 468.6 [461.7, 475.4] | 531.1 [525.7, 536.3] | 72.94 [68.38, 77.51] | 176 [168.7, 183.3] | 76.82 [71.88, 81.82] | 14.38 [12.2, 16.63] |
| worst_switch_step_rungs (lower better) | 3.192 [3.144, 3.239] | 3.986 [3.936, 4.035] | 4.474 [4.427, 4.523] | 3.76 [3.709, 3.809] | 3.992 [3.948, 4.036] | 0.7943 [0.7618, 0.8276] | 1.282 [1.237, 1.33] | 0.5677 [0.5347, 0.6008] | 0.8 [0.7694, 0.8312] |
| redownload_bytes (lower better) | 3.444e+05 [3.325e+05, 3.563e+05] | 2.753e+06 [2.622e+06, 2.887e+06] | 2.892e+06 [2.752e+06, 3.032e+06] | 3.788e+06 [3.649e+06, 3.93e+06] | 2.153e+06 [2.054e+06, 2.254e+06] | 2.408e+06 [2.273e+06, 2.547e+06] | 2.547e+06 [2.404e+06, 2.693e+06] | 3.444e+06 [3.301e+06, 3.59e+06] | 1.809e+06 [1.704e+06, 1.916e+06] |
| total_bytes (lower better) | 5.227e+07 [5.146e+07, 5.307e+07] | 5.285e+07 [5.199e+07, 5.37e+07] | 5.205e+07 [5.118e+07, 5.29e+07] | 5.398e+07 [5.317e+07, 5.479e+07] | 5.595e+07 [5.518e+07, 5.671e+07] | 5.824e+05 [3.813e+05, 7.754e+05] | -2.202e+05 [-4.272e+05, -2.204e+04] | 1.715e+06 [1.529e+06, 1.899e+06] | 3.677e+06 [3.449e+06, 3.901e+06] |
| ssim_db_mean | 18.86 [18.8, 18.92] | 18.5 [18.42, 18.57] | 18.35 [18.27, 18.43] | 18.53 [18.46, 18.6] | 18.88 [18.81, 18.94] | 0.3641 [0.3417, 0.3868] | 0.5076 [0.4803, 0.5359] | 0.3268 [0.3101, 0.3442] | -0.01931 [-0.03247, -0.005607] |
| ssim_db_abs_change (lower better) | 0.6911 [0.6873, 0.6948] | 0.8215 [0.8156, 0.8276] | 0.9034 [0.895, 0.9121] | 0.7067 [0.7014, 0.7121] | 0.6726 [0.6673, 0.6781] | 0.1304 [0.1242, 0.1367] | 0.2123 [0.2026, 0.2223] | 0.0156 [0.01065, 0.02069] | -0.01848 [-0.02356, -0.01332] |
| puffer_objective | 17.98 [17.88, 18.07] | 17.42 [17.31, 17.53] | 17.25 [17.13, 17.35] | 16.79 [16.64, 16.92] | 15.6 [14.95, 16.16] | 0.5583 [0.523, 0.5935] | 0.7308 [0.6895, 0.7729] | 1.192 [1.124, 1.263] | 2.376 [1.878, 2.967] |
| ssim_db_switch_part (lower better) | 0.1577 [0.1557, 0.1597] | 0.2784 [0.2721, 0.2849] | 0.3808 [0.3698, 0.3919] | 0.3219 [0.3167, 0.3271] | 0.3221 [0.3153, 0.3291] | 0.1208 [0.1144, 0.1272] | 0.2231 [0.212, 0.2346] | 0.1642 [0.1589, 0.1695] | 0.1644 [0.1574, 0.1716] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.0976 [0.01688, 0.2024] | 1.146 [0.9453, 1.295] | 0.8816 [0.7398, 1.027] | 7.304 [6.953, 7.785] | 11.61 [11.12, 12.11] | 1.048 (ub 1.182) | 0.784 (ub 0.9045) | 7.207 (ub 7.562) | 11.51 (ub 11.91) |
| stall_duration_s_p99 | 9.808 [7.43, 13.87] | 9.734 [8.126, 12.9] | 6.759 [5.533, 9.066] | 22.97 [18.63, 27.72] | 36.35 [29.76, 46.3] | -0.07457 (ub 1.354) | -3.05 (ub -1.551) | 13.16 (ub 15.04) | 26.54 (ub 33.43) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 296.7 [275.6, 318.8], p 0.0001 | 361.2 [337.2, 386.3], p 0.0001 | 564.6 [544, 585.4], p 0.0001 | 538.2 [460.6, 628.8], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 405 [377.9, 432.6], p 0.0001 | 512.8 [480.7, 546.1], p 0.0001 | 957 [929.3, 985], p 0.0001 | 1007 [922.7, 1104], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 306.7 [284.6, 329.6], p 0.0001 | 363.5 [338.7, 389.5], p 0.0001 | 694.5 [667.5, 722], p 0.0001 | 902.7 [750.5, 1082], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 243.1 [224.9, 262.1], p 0.0001 | 293.3 [272.9, 314.8], p 0.0001 | 465.5 [447.4, 483.9], p 0.0001 | 467.9 [390.5, 558.3], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
