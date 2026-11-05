# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate k50_l40_rwa0.25. 1200 windows, 1200 recordings, B=1000, seed 14050. analysis14 56f269c163cc1dcd from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.32. analysis14 gate: primary_all_rejected True, secondary_ok False (5 violations of 92 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 262.4 | 15.43 | True |
| dashjs_throughput:rebuffer_ratio | 0.001931 | 4.32 | True |
| dashjs_throughput:vmaf_mean | 2.458 | 17.90 | True |
| dashjs_bola:yin_qoe_bitrate | 340.6 | 17.29 | True |
| dashjs_bola:vmaf_mean | 4.137 | 23.38 | True |
| robustmpc:yin_qoe_bitrate | 474.7 | 35.27 | True |
| robustmpc:rebuffer_ratio | 0.02082 | 21.82 | True |
| robustmpc:vmaf_mean | 1.32 | 17.28 | True |
| fugu:yin_qoe_bitrate | 443.9 | 4.35 | True |
| fugu:rebuffer_ratio | 0.03915 | 22.08 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.000429 | 0.98 | - |
| (fugu:vmaf_mean, descriptive) | -0.5247 | -8.09 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -222.9, 95% CI [-251, -197.2]
- worst_segment_vmaf vs fugu: ML advantage -0.2658, 95% CI [-0.5381, -0.02266]
- vmaf_p5 vs fugu: ML advantage -0.7664, 95% CI [-0.9926, -0.5125]
- total_bytes vs dashjs_bola: ML advantage -1.368e+06, 95% CI [-1.784e+06, -9.277e+05]
- ssim_db_mean vs fugu: ML advantage -0.1725, 95% CI [-0.1975, -0.1496]
- ssim_db_abs_change vs fugu: ML advantage -0.05522, 95% CI [-0.06295, -0.04577]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.47 | 0.06 | 0.61 | 0.07 | 0.20 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=1000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 56f269c163cc1dcd.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3949 | 3687 | 262.4 | [230.4, 294.2] | 17.01 | 15.43 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004432 | 0.006363 | 0.001931 | [0.001036, 0.002812] | 0.0004466 | 4.324 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.92 | 90.46 | 2.458 | [2.197, 2.725] | 0.1373 | 17.9 | 0.00100 | 0.00999 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3949 | 3609 | 340.6 | [306.9, 380.7] | 19.7 | 17.29 | 0.00100 | 0.00999 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.92 | 88.78 | 4.137 | [3.786, 4.486] | 0.1769 | 23.38 | 0.00100 | 0.00999 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3949 | 3475 | 474.7 | [449.8, 500.9] | 13.46 | 35.27 | 0.00100 | 0.00999 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004432 | 0.02525 | 0.02082 | [0.01896, 0.02277] | 0.0009539 | 21.82 | 0.00100 | 0.00999 | yes |
| robustmpc | vmaf_mean | superiority | 92.92 | 91.6 | 1.32 | [1.173, 1.467] | 0.07638 | 17.28 | 0.00100 | 0.00999 | yes |
| fugu | yin_qoe_bitrate | superiority | 3949 | 3506 | 443.9 | [298.3, 674.7] | 102.1 | 4.349 | 0.00100 | 0.00999 | yes |
| fugu | rebuffer_ratio | superiority | 0.004432 | 0.04358 | 0.03915 | [0.03583, 0.043] | 0.001773 | 22.08 | 0.00100 | 0.00999 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004432 | 0.004861 | 0.000429 | [-0.0004086, 0.001267] | 0.0004368 | 0.9821 | 0.15984 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.92 | 93.44 | -0.5247 | [-0.6606, -0.4069] | 0.06486 | -8.09 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 262.4 [230.4, 294.2] | 69.26 [28.94, 112.3] | 455.6 [409.5, 503.1] | n/a | 7.118 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001931 [0.001036, 0.002812] | 0.0001765 [4.61e-05, 0.0003208] | 0.003685 [0.001949, 0.005241] | n/a | 6.951 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.458 [2.197, 2.725] | 0.4778 [0.1945, 0.8014] | 4.439 [4.025, 4.847] | n/a | 2.458 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 340.6 [306.9, 380.7] | 86.1 [40.65, 134.6] | 595.1 [539.1, 650.3] | n/a | 9.438 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.137 [3.786, 4.486] | 0.7127 [0.4243, 1.071] | 7.562 [7.068, 8.062] | n/a | 4.137 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 474.7 [449.8, 500.9] | 248.3 [226.6, 269.3] | 701 [656.4, 745.9] | n/a | 13.66 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.02082 [0.01896, 0.02277] | 0.001227 [0.0006405, 0.001964] | 0.04041 [0.03718, 0.0435] | n/a | 74.94 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.32 [1.173, 1.467] | 0.1722 [0.127, 0.2232] | 2.468 [2.2, 2.737] | n/a | 1.32 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 443.9 [298.3, 674.7] | 97.71 [75.19, 121.1] | 790.1 [511.3, 1259] | n/a | 12.66 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03915 [0.03583, 0.043] | 0.001213 [0.000611, 0.001846] | 0.07709 [0.07206, 0.08217] | n/a | 140.9 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 69.26 [28.94, 112.3] | 0.0001765 [4.61e-05, 0.0003208] | 0.4778 [0.1945, 0.8014] | 86.1 [40.65, 134.6] | 0.7127 [0.4243, 1.071] | 248.3 [226.6, 269.3] | 0.001227 [0.0006405, 0.001964] | 0.1722 [0.127, 0.2232] | 97.71 [75.19, 121.1] | 0.001213 [0.000611, 0.001846] |
| slow | 600 | 455.6 [409.5, 503.1] | 0.003685 [0.001949, 0.005241] | 4.439 [4.025, 4.847] | 595.1 [539.1, 650.3] | 7.562 [7.068, 8.062] | 701 [656.4, 745.9] | 0.04041 [0.03718, 0.0435] | 2.468 [2.2, 2.737] | 790.1 [511.3, 1259] | 0.07709 [0.07206, 0.08217] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3949 [3837, 4060] | 3687 [3567, 3806] | 3609 [3483, 3733] | 3475 [3349, 3595] | 3506 [3223, 3717] | 262.4 [230.4, 294.2] | 340.6 [306.9, 380.7] | 474.7 [449.8, 500.9] | 443.9 [298.3, 674.7] |
| rebuffer_ratio (lower better) | 0.004432 [0.003067, 0.006031] | 0.006363 [0.004937, 0.008053] | 0.004861 [0.003558, 0.006416] | 0.02525 [0.02303, 0.02796] | 0.04358 [0.0395, 0.04815] | 0.001931 [0.001036, 0.002812] | 0.000429 [-0.0004086, 0.001267] | 0.02082 [0.01896, 0.02277] | 0.03915 [0.03583, 0.043] |
| vmaf_mean | 92.92 [92.41, 93.4] | 90.46 [89.83, 91.07] | 88.78 [88.12, 89.44] | 91.6 [91.02, 92.15] | 93.44 [92.99, 93.85] | 2.458 [2.197, 2.725] | 4.137 [3.786, 4.486] | 1.32 [1.173, 1.467] | -0.5247 [-0.6606, -0.4069] |
| p1203_o46 | 4.046 [4.007, 4.084] | 3.758 [3.708, 3.806] | 3.681 [3.629, 3.732] | 3.6 [3.546, 3.655] | 3.516 [3.457, 3.574] | 0.2886 [0.2634, 0.3131] | 0.365 [0.3355, 0.3966] | 0.4463 [0.4186, 0.4756] | 0.5304 [0.4937, 0.5689] |
| stall_count (lower better) | 0.3892 [0.2707, 0.5433] | 0.8367 [0.705, 0.9992] | 0.6633 [0.5416, 0.8217] | 1.992 [1.833, 2.183] | 3.982 [3.705, 4.292] | 0.4475 [0.3833, 0.5067] | 0.2742 [0.2217, 0.3275] | 1.603 [1.478, 1.736] | 3.593 [3.353, 3.845] |
| stall_duration_s (lower better) | 0.5343 [0.3458, 0.7617] | 0.7395 [0.5362, 0.9937] | 0.5702 [0.3832, 0.8083] | 2.825 [2.544, 3.178] | 7.193 [4.709, 11.09] | 0.2052 [0.09146, 0.3289] | 0.03595 [-0.08163, 0.1545] | 2.291 [2.067, 2.523] | 6.658 [4.28, 10.49] |
| startup_time_s (lower better) | 0.5852 [0.5129, 0.6774] | 0.5464 [0.4928, 0.6125] | 0.5464 [0.4928, 0.6125] | 0.5852 [0.5129, 0.6774] | 0.5852 [0.5129, 0.6774] | -0.03876 [-0.07449, -0.01003] | -0.03876 [-0.07449, -0.01003] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4124 [4015, 4228] | 3949 [3834, 4061] | 3884 [3767, 4002] | 4025 [3917, 4130] | 4347 [4244, 4445] | 175 [146.6, 202.7] | 239.6 [208.4, 273.8] | 98.64 [78.69, 119] | -222.9 [-251, -197.2] |
| switch_count (lower better) | 3.757 [3.544, 3.972] | 6.056 [5.724, 6.381] | 7.677 [7.232, 8.109] | 12.97 [12.52, 13.44] | 13.33 [12.81, 13.87] | 2.298 [2.061, 2.563] | 3.919 [3.572, 4.278] | 9.216 [8.847, 9.596] | 9.569 [9.147, 10.02] |
| switch_magnitude_rungs (lower better) | 6.872 [6.62, 7.138] | 11.66 [11.14, 12.14] | 15.43 [14.67, 16.18] | 17.99 [17.48, 18.55] | 18.32 [17.72, 18.97] | 4.786 [4.348, 5.233] | 8.559 [7.886, 9.267] | 11.12 [10.66, 11.61] | 11.45 [10.87, 12.1] |
| switch_magnitude_kbps (lower better) | 6478 [6213, 6757] | 1.028e+04 [9808, 1.072e+04] | 1.15e+04 [1.096e+04, 1.204e+04] | 1.817e+04 [1.763e+04, 1.875e+04] | 1.962e+04 [1.896e+04, 2.038e+04] | 3799 [3398, 4234] | 5024 [4549, 5516] | 1.169e+04 [1.118e+04, 1.223e+04] | 1.314e+04 [1.249e+04, 1.391e+04] |
| yin_qoe_vmaf | 88.38 [87.38, 89.34] | 84.68 [83.53, 85.74] | 82.03 [80.89, 83.13] | 81.76 [80.44, 82.96] | 75.29 [67.25, 80.69] | 3.703 [3.296, 4.118] | 6.347 [5.808, 6.89] | 6.619 [6.107, 7.144] | 13.09 [8.365, 20.7] |
| worst_stall_s (lower better) | 0.262 [0.1959, 0.3416] | 0.3823 [0.3197, 0.4451] | 0.301 [0.2532, 0.3537] | 1.509 [1.356, 1.669] | 2.046 [1.72, 2.465] | 0.1203 [0.04397, 0.1942] | 0.03902 [-0.02411, 0.1021] | 1.247 [1.103, 1.399] | 1.784 [1.479, 2.193] |
| worst_segment_vmaf | 63.23 [62.6, 63.8] | 56.56 [55.55, 57.52] | 44.13 [42.91, 45.41] | 58.3 [57.44, 59.14] | 63.49 [62.9, 64.08] | 6.667 [5.898, 7.415] | 19.1 [17.9, 20.24] | 4.923 [4.255, 5.613] | -0.2658 [-0.5381, -0.02266] |
| vmaf_p5 | 86.13 [85.26, 86.94] | 78.75 [77.5, 80] | 68.74 [67.16, 70.34] | 80.8 [79.66, 81.94] | 86.89 [86.04, 87.7] | 7.376 [6.62, 8.165] | 17.38 [16.23, 18.46] | 5.324 [4.758, 5.902] | -0.7664 [-0.9926, -0.5125] |
| worst_segment_bitrate_kbps | 552.6 [545.4, 559.9] | 466.6 [455.2, 477.1] | 361.4 [348.4, 374] | 475 [463.6, 486.2] | 551.2 [543.7, 558.1] | 86.02 [76.63, 95.56] | 191.3 [178.9, 203.1] | 77.62 [67.56, 87.45] | 1.409 [-3.055, 5.797] |
| worst_switch_step_rungs (lower better) | 3.522 [3.431, 3.605] | 4.134 [4.058, 4.205] | 4.662 [4.587, 4.739] | 3.853 [3.767, 3.931] | 4.082 [4.011, 4.152] | 0.6117 [0.5475, 0.6725] | 1.14 [1.057, 1.221] | 0.33 [0.2708, 0.3933] | 0.56 [0.5067, 0.615] |
| redownload_bytes (lower better) | 2.679e+06 [2.524e+06, 2.837e+06] | 3.248e+06 [3.018e+06, 3.496e+06] | 3.398e+06 [3.164e+06, 3.646e+06] | 4.702e+06 [4.442e+06, 4.995e+06] | 2.594e+06 [2.423e+06, 2.784e+06] | 5.699e+05 [3.107e+05, 8.445e+05] | 7.196e+05 [4.596e+05, 1.006e+06] | 2.023e+06 [1.717e+06, 2.331e+06] | -8.424e+04 [-3.238e+05, 1.777e+05] |
| total_bytes (lower better) | 5.439e+07 [5.295e+07, 5.577e+07] | 5.399e+07 [5.269e+07, 5.527e+07] | 5.302e+07 [5.172e+07, 5.426e+07] | 5.663e+07 [5.543e+07, 5.782e+07] | 5.826e+07 [5.712e+07, 5.935e+07] | -3.993e+05 [-8.325e+05, 3.875e+04] | -1.368e+06 [-1.784e+06, -9.277e+05] | 2.238e+06 [1.8e+06, 2.733e+06] | 3.87e+06 [3.347e+06, 4.455e+06] |
| ssim_db_mean | 18.89 [18.78, 18.99] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.7 [18.59, 18.8] | 19.06 [18.96, 19.15] | 0.3246 [0.2885, 0.3615] | 0.5039 [0.4576, 0.5535] | 0.1917 [0.1702, 0.2131] | -0.1725 [-0.1975, -0.1496] |
| ssim_db_abs_change (lower better) | 0.73 [0.724, 0.7365] | 0.8423 [0.8312, 0.8533] | 0.9491 [0.9324, 0.9656] | 0.7287 [0.7194, 0.7382] | 0.6748 [0.6658, 0.6845] | 0.1123 [0.102, 0.123] | 0.2191 [0.2017, 0.2369] | -0.001273 [-0.009247, 0.007083] | -0.05522 [-0.06295, -0.04577] |
| puffer_objective | 17.96 [17.79, 18.11] | 17.44 [17.25, 17.61] | 17.22 [17.04, 17.4] | 16.85 [16.63, 17.05] | 15.52 [13.95, 16.57] | 0.5167 [0.4549, 0.5856] | 0.7331 [0.6637, 0.8127] | 1.107 [1.01, 1.204] | 2.437 [1.49, 3.967] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.3857 [0.2343, 0.6793] | 1.473 [1.155, 1.694] | 1.01 [0.8405, 1.149] | 8.056 [7.379, 8.953] | 12.91 [12.1, 14.03] | 1.087 (ub 1.27) | 0.6239 (ub 0.7537) | 7.671 (ub 8.45) | 12.52 (ub 13.41) |
| stall_duration_s_p99 | 9.535 [6.74, 32.19] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 19.6 [15.5, 33.61] | 40.58 [27.35, 60.84] | 0.5307 (ub 2.827) | -2.953 (ub -0.5873) | 10.07 (ub 13.69) | 31.04 (ub 42.28) |
| stall_duration_s_max | 55.05 [35.69, 55.05] | 76.68 [39.47, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 1857 [133.5, 1857] | 21.62 (ub 35.13) | 19.39 (ub 32.9) | 30.38 (ub 43.88) | 1802 (ub 1813) |
| startup_time_s_p90 | 1.102 [1.016, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.016, 1.226] | 1.102 [1.016, 1.226] | 0 (ub 0.004155) | 0 (ub 0.004155) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.513, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.513, 10.51] | 6.082 [4.513, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 5)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 92 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 0 cells of EXCLUDED_CELLS are outside the family, descriptive only; audit R3 A1).
- pooled / delivered_bitrate_kbps / fugu: ML advantage -222.9, p 5.7e-62, Holm 5.2e-60
- pooled / vmaf_p5 / fugu: ML advantage -0.7664, p 2.1e-10, Holm 1.9e-08
- pooled / total_bytes / dashjs_bola: ML advantage -1.368e+06, p 2.4e-10, Holm 2.1e-08
- pooled / ssim_db_mean / fugu: ML advantage -0.1725, p 5.7e-47, Holm 5.1e-45
- pooled / ssim_db_abs_change / fugu: ML advantage -0.05522, p 1.9e-36, Holm 1.7e-34
(uncorrected one-sided 0.05 cells, descriptive: 9 of 92)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 262.4 [230.4, 294.2], p 0.000999 | 340.6 [306.9, 380.7], p 0.000999 | 474.7 [449.8, 500.9], p 0.000999 | 443.9 [298.3, 674.7], p 0.000999 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 414.4 [370.3, 458.5], p 0.000999 | 541.6 [492.7, 593.1], p 0.000999 | 942.2 [904, 984.6], p 0.000999 | 969.6 [812.1, 1214], p 0.000999 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 272.4 [239.2, 308.3], p 0.000999 | 340.5 [303.9, 382.5], p 0.000999 | 612.1 [578.1, 649.3], p 0.000999 | 843.4 [559.6, 1300], p 0.000999 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 215.4 [188.3, 243.3], p 0.000999 | 277.8 [248.8, 312.1], p 0.000999 | 391.9 [369.7, 415.9], p 0.000999 | 389.4 [243.5, 618.4], p 0.000999 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
