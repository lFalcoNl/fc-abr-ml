# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate k50_l40_rwb6. 1200 windows, 1200 recordings, B=1000, seed 14050. analysis14 56f269c163cc1dcd from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.49. analysis14 gate: primary_all_rejected True, secondary_ok False (5 violations of 92 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 271 | 15.74 | True |
| dashjs_throughput:rebuffer_ratio | 0.001588 | 3.49 | True |
| dashjs_throughput:vmaf_mean | 2.501 | 18.19 | True |
| dashjs_bola:yin_qoe_bitrate | 349.2 | 17.63 | True |
| dashjs_bola:vmaf_mean | 4.18 | 23.63 | True |
| robustmpc:yin_qoe_bitrate | 483.3 | 35.13 | True |
| robustmpc:rebuffer_ratio | 0.02047 | 21.20 | True |
| robustmpc:vmaf_mean | 1.362 | 17.78 | True |
| fugu:yin_qoe_bitrate | 452.5 | 4.44 | True |
| fugu:rebuffer_ratio | 0.03881 | 21.97 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 8.615e-05 | 0.18 | - |
| (fugu:vmaf_mean, descriptive) | -0.4823 | -7.53 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -211.4, 95% CI [-238.7, -186.6]
- worst_segment_vmaf vs fugu: ML advantage -0.2727, 95% CI [-0.539, -0.01776]
- vmaf_p5 vs fugu: ML advantage -0.7323, 95% CI [-0.9616, -0.4859]
- total_bytes vs dashjs_throughput: ML advantage -5.478e+05, 95% CI [-9.784e+05, -1.461e+05]
- total_bytes vs dashjs_bola: ML advantage -1.516e+06, 95% CI [-1.938e+06, -1.085e+06]
- ssim_db_mean vs fugu: ML advantage -0.1618, 95% CI [-0.1869, -0.1394]
- ssim_db_abs_change vs fugu: ML advantage -0.0551, 95% CI [-0.06294, -0.04551]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.46 | 0.06 | 0.61 | 0.07 | 0.20 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=1000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 56f269c163cc1dcd.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3958 | 3687 | 271 | [237.9, 304.4] | 17.21 | 15.74 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004775 | 0.006363 | 0.001588 | [0.0007289, 0.002445] | 0.0004551 | 3.489 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.96 | 90.46 | 2.501 | [2.235, 2.767] | 0.1375 | 18.19 | 0.00100 | 0.00999 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3958 | 3609 | 349.2 | [314, 389.4] | 19.8 | 17.63 | 0.00100 | 0.00999 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.96 | 88.78 | 4.18 | [3.834, 4.527] | 0.1768 | 23.63 | 0.00100 | 0.00999 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3958 | 3475 | 483.3 | [457, 510] | 13.76 | 35.13 | 0.00100 | 0.00999 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004775 | 0.02525 | 0.02047 | [0.01867, 0.02244] | 0.0009657 | 21.2 | 0.00100 | 0.00999 | yes |
| robustmpc | vmaf_mean | superiority | 92.96 | 91.6 | 1.362 | [1.208, 1.511] | 0.07663 | 17.78 | 0.00100 | 0.00999 | yes |
| fugu | yin_qoe_bitrate | superiority | 3958 | 3506 | 452.5 | [306.2, 683.5] | 101.8 | 4.443 | 0.00100 | 0.00999 | yes |
| fugu | rebuffer_ratio | superiority | 0.004775 | 0.04358 | 0.03881 | [0.03554, 0.04251] | 0.001766 | 21.97 | 0.00100 | 0.00999 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004775 | 0.004861 | 8.615e-05 | [-0.0008275, 0.0009585] | 0.0004684 | 0.1839 | 0.43357 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.96 | 93.44 | -0.4823 | [-0.6172, -0.3681] | 0.06406 | -7.528 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 271 [237.9, 304.4] | 74.6 [32.96, 117.5] | 467.4 [423.1, 515.8] | n/a | 7.351 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001588 [0.0007289, 0.002445] | 0.0001765 [4.61e-05, 0.0003208] | 0.003 [0.001306, 0.00467] | n/a | 5.717 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.501 [2.235, 2.767] | 0.4835 [0.1972, 0.816] | 4.518 [4.102, 4.913] | n/a | 2.501 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 349.2 [314, 389.4] | 91.44 [45.63, 138.2] | 607 [552.5, 663] | n/a | 9.677 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.18 [3.834, 4.527] | 0.7184 [0.4272, 1.084] | 7.641 [7.148, 8.129] | n/a | 4.18 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 483.3 [457, 510] | 253.6 [232.6, 274.4] | 712.9 [669.7, 757.9] | n/a | 13.91 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.02047 [0.01867, 0.02244] | 0.001227 [0.0006405, 0.001964] | 0.03972 [0.03643, 0.04283] | n/a | 73.71 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.362 [1.208, 1.511] | 0.1779 [0.1321, 0.2257] | 2.547 [2.279, 2.81] | n/a | 1.362 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 452.5 [306.2, 683.5] | 103 [80.03, 126.5] | 802 [525.4, 1276] | n/a | 12.91 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03881 [0.03554, 0.04251] | 0.001213 [0.000611, 0.001846] | 0.0764 [0.07131, 0.0815] | n/a | 139.7 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 74.6 [32.96, 117.5] | 0.0001765 [4.61e-05, 0.0003208] | 0.4835 [0.1972, 0.816] | 91.44 [45.63, 138.2] | 0.7184 [0.4272, 1.084] | 253.6 [232.6, 274.4] | 0.001227 [0.0006405, 0.001964] | 0.1779 [0.1321, 0.2257] | 103 [80.03, 126.5] | 0.001213 [0.000611, 0.001846] |
| slow | 600 | 467.4 [423.1, 515.8] | 0.003 [0.001306, 0.00467] | 4.518 [4.102, 4.913] | 607 [552.5, 663] | 7.641 [7.148, 8.129] | 712.9 [669.7, 757.9] | 0.03972 [0.03643, 0.04283] | 2.547 [2.279, 2.81] | 802 [525.4, 1276] | 0.0764 [0.07131, 0.0815] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3958 [3844, 4069] | 3687 [3567, 3806] | 3609 [3483, 3733] | 3475 [3349, 3595] | 3506 [3223, 3717] | 271 [237.9, 304.4] | 349.2 [314, 389.4] | 483.3 [457, 510] | 452.5 [306.2, 683.5] |
| rebuffer_ratio (lower better) | 0.004775 [0.003325, 0.006423] | 0.006363 [0.004937, 0.008053] | 0.004861 [0.003558, 0.006416] | 0.02525 [0.02303, 0.02796] | 0.04358 [0.0395, 0.04815] | 0.001588 [0.0007289, 0.002445] | 8.615e-05 [-0.0008275, 0.0009585] | 0.02047 [0.01867, 0.02244] | 0.03881 [0.03554, 0.04251] |
| vmaf_mean | 92.96 [92.45, 93.44] | 90.46 [89.83, 91.07] | 88.78 [88.12, 89.44] | 91.6 [91.02, 92.15] | 93.44 [92.99, 93.85] | 2.501 [2.235, 2.767] | 4.18 [3.834, 4.527] | 1.362 [1.208, 1.511] | -0.4823 [-0.6172, -0.3681] |
| p1203_o46 | 4.05 [4.01, 4.087] | 3.758 [3.708, 3.806] | 3.681 [3.629, 3.732] | 3.6 [3.546, 3.655] | 3.516 [3.457, 3.574] | 0.2918 [0.2658, 0.3164] | 0.3682 [0.3387, 0.3996] | 0.4495 [0.4214, 0.4794] | 0.5337 [0.4974, 0.5708] |
| stall_count (lower better) | 0.4 [0.28, 0.55] | 0.8367 [0.705, 0.9992] | 0.6633 [0.5416, 0.8217] | 1.992 [1.833, 2.183] | 3.982 [3.705, 4.292] | 0.4367 [0.3717, 0.5] | 0.2633 [0.2092, 0.3159] | 1.592 [1.468, 1.725] | 3.583 [3.345, 3.838] |
| stall_duration_s (lower better) | 0.5745 [0.3772, 0.7982] | 0.7395 [0.5362, 0.9937] | 0.5702 [0.3832, 0.8083] | 2.825 [2.544, 3.178] | 7.193 [4.709, 11.09] | 0.1649 [0.04975, 0.2868] | -0.004327 [-0.1444, 0.1213] | 2.251 [2.026, 2.507] | 6.618 [4.253, 10.46] |
| startup_time_s (lower better) | 0.5852 [0.5129, 0.6774] | 0.5464 [0.4928, 0.6125] | 0.5464 [0.4928, 0.6125] | 0.5852 [0.5129, 0.6774] | 0.5852 [0.5129, 0.6774] | -0.03876 [-0.07449, -0.01003] | -0.03876 [-0.07449, -0.01003] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4136 [4028, 4238] | 3949 [3834, 4061] | 3884 [3767, 4002] | 4025 [3917, 4130] | 4347 [4244, 4445] | 186.6 [157.7, 215.3] | 251.1 [220.1, 284.7] | 110.2 [89.72, 130.9] | -211.4 [-238.7, -186.6] |
| switch_count (lower better) | 3.756 [3.545, 3.99] | 6.056 [5.724, 6.381] | 7.677 [7.232, 8.109] | 12.97 [12.52, 13.44] | 13.33 [12.81, 13.87] | 2.3 [2.058, 2.557] | 3.921 [3.583, 4.271] | 9.217 [8.865, 9.617] | 9.571 [9.137, 10.04] |
| switch_magnitude_rungs (lower better) | 6.925 [6.663, 7.195] | 11.66 [11.14, 12.14] | 15.43 [14.67, 16.18] | 17.99 [17.48, 18.55] | 18.32 [17.72, 18.97] | 4.732 [4.296, 5.184] | 8.506 [7.849, 9.213] | 11.07 [10.59, 11.56] | 11.4 [10.79, 12.06] |
| switch_magnitude_kbps (lower better) | 6514 [6233, 6802] | 1.028e+04 [9808, 1.072e+04] | 1.15e+04 [1.096e+04, 1.204e+04] | 1.817e+04 [1.763e+04, 1.875e+04] | 1.962e+04 [1.896e+04, 2.038e+04] | 3763 [3362, 4186] | 4988 [4522, 5460] | 1.165e+04 [1.113e+04, 1.22e+04] | 1.311e+04 [1.247e+04, 1.387e+04] |
| yin_qoe_vmaf | 88.35 [87.32, 89.3] | 84.68 [83.53, 85.74] | 82.03 [80.89, 83.13] | 81.76 [80.44, 82.96] | 75.29 [67.25, 80.69] | 3.671 [3.249, 4.093] | 6.316 [5.79, 6.88] | 6.587 [6.069, 7.13] | 13.06 [8.356, 20.74] |
| worst_stall_s (lower better) | 0.3008 [0.2169, 0.399] | 0.3823 [0.3197, 0.4451] | 0.301 [0.2532, 0.3537] | 1.509 [1.356, 1.669] | 2.046 [1.72, 2.465] | 0.08145 [0.001526, 0.1577] | 0.0001592 [-0.09018, 0.07287] | 1.208 [1.051, 1.374] | 1.745 [1.436, 2.143] |
| worst_segment_vmaf | 63.22 [62.6, 63.79] | 56.56 [55.55, 57.52] | 44.13 [42.91, 45.41] | 58.3 [57.44, 59.14] | 63.49 [62.9, 64.08] | 6.66 [5.885, 7.42] | 19.09 [17.9, 20.24] | 4.916 [4.251, 5.594] | -0.2727 [-0.539, -0.01776] |
| vmaf_p5 | 86.16 [85.27, 86.98] | 78.75 [77.5, 80] | 68.74 [67.16, 70.34] | 80.8 [79.66, 81.94] | 86.89 [86.04, 87.7] | 7.41 [6.668, 8.173] | 17.42 [16.25, 18.53] | 5.358 [4.807, 5.947] | -0.7323 [-0.9616, -0.4859] |
| worst_segment_bitrate_kbps | 552.1 [544.8, 559.4] | 466.6 [455.2, 477.1] | 361.4 [348.4, 374] | 475 [463.6, 486.2] | 551.2 [543.7, 558.1] | 85.44 [76.18, 95.18] | 190.7 [178, 202.6] | 77.05 [66.83, 86.62] | 0.8354 [-3.699, 5.207] |
| worst_switch_step_rungs (lower better) | 3.532 [3.44, 3.614] | 4.134 [4.058, 4.205] | 4.662 [4.587, 4.739] | 3.853 [3.767, 3.931] | 4.082 [4.011, 4.152] | 0.6025 [0.5424, 0.6625] | 1.131 [1.047, 1.214] | 0.3208 [0.2625, 0.3808] | 0.5508 [0.5016, 0.605] |
| redownload_bytes (lower better) | 2.679e+06 [2.532e+06, 2.826e+06] | 3.248e+06 [3.018e+06, 3.496e+06] | 3.398e+06 [3.164e+06, 3.646e+06] | 4.702e+06 [4.442e+06, 4.995e+06] | 2.594e+06 [2.423e+06, 2.784e+06] | 5.698e+05 [3.16e+05, 8.407e+05] | 7.196e+05 [4.695e+05, 1.001e+06] | 2.023e+06 [1.736e+06, 2.33e+06] | -8.432e+04 [-3.23e+05, 1.625e+05] |
| total_bytes (lower better) | 5.454e+07 [5.312e+07, 5.585e+07] | 5.399e+07 [5.269e+07, 5.527e+07] | 5.302e+07 [5.172e+07, 5.426e+07] | 5.663e+07 [5.543e+07, 5.782e+07] | 5.826e+07 [5.712e+07, 5.935e+07] | -5.478e+05 [-9.784e+05, -1.461e+05] | -1.516e+06 [-1.938e+06, -1.085e+06] | 2.09e+06 [1.668e+06, 2.576e+06] | 3.721e+06 [3.204e+06, 4.278e+06] |
| ssim_db_mean | 18.9 [18.79, 19] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.7 [18.59, 18.8] | 19.06 [18.96, 19.15] | 0.3353 [0.2984, 0.3719] | 0.5147 [0.4695, 0.5642] | 0.2024 [0.1797, 0.2241] | -0.1618 [-0.1869, -0.1394] |
| ssim_db_abs_change (lower better) | 0.7299 [0.724, 0.7362] | 0.8423 [0.8312, 0.8533] | 0.9491 [0.9324, 0.9656] | 0.7287 [0.7194, 0.7382] | 0.6748 [0.6658, 0.6845] | 0.1124 [0.1021, 0.1224] | 0.2192 [0.2022, 0.2372] | -0.001159 [-0.009296, 0.007413] | -0.0551 [-0.06294, -0.04551] |
| puffer_objective | 17.95 [17.78, 18.11] | 17.44 [17.25, 17.61] | 17.22 [17.04, 17.4] | 16.85 [16.63, 17.05] | 15.52 [13.95, 16.57] | 0.5115 [0.4454, 0.5791] | 0.7278 [0.6556, 0.8123] | 1.102 [1.006, 1.206] | 2.431 [1.488, 3.962] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.3857 [0.2299, 0.7502] | 1.473 [1.155, 1.694] | 1.01 [0.8405, 1.149] | 8.056 [7.379, 8.953] | 12.91 [12.1, 14.03] | 1.087 (ub 1.274) | 0.6239 (ub 0.7599) | 7.671 (ub 8.455) | 12.52 (ub 13.41) |
| stall_duration_s_p99 | 13.1 [6.74, 28.72] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 19.6 [15.5, 33.61] | 40.58 [27.35, 60.84] | -3.031 (ub 1.82) | -6.515 (ub -1.188) | 6.503 (ub 12.7) | 27.48 (ub 38.39) |
| stall_duration_s_max | 55.77 [35.63, 55.77] | 76.68 [39.47, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 1857 [133.5, 1857] | 20.9 (ub 32.93) | 18.67 (ub 30.69) | 29.66 (ub 41.68) | 1801 (ub 1813) |
| startup_time_s_p90 | 1.102 [1.016, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.016, 1.226] | 1.102 [1.016, 1.226] | 0 (ub 0.004155) | 0 (ub 0.004155) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.513, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.513, 10.51] | 6.082 [4.513, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 5)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 92 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 0 cells of EXCLUDED_CELLS are outside the family, descriptive only; audit R3 A1).
- pooled / delivered_bitrate_kbps / fugu: ML advantage -211.4, p 1.2e-57, Holm 1.1e-55
- pooled / vmaf_p5 / fugu: ML advantage -0.7323, p 6.3e-10, Holm 5.5e-08
- pooled / total_bytes / dashjs_bola: ML advantage -1.516e+06, p 4e-12, Holm 3.6e-10
- pooled / ssim_db_mean / fugu: ML advantage -0.1618, p 1.6e-42, Holm 1.4e-40
- pooled / ssim_db_abs_change / fugu: ML advantage -0.0551, p 4.8e-36, Holm 4.3e-34
(uncorrected one-sided 0.05 cells, descriptive: 9 of 92)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 271 [237.9, 304.4], p 0.000999 | 349.2 [314, 389.4], p 0.000999 | 483.3 [457, 510], p 0.000999 | 452.5 [306.2, 683.5], p 0.000999 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 421.5 [375.6, 464.9], p 0.000999 | 548.7 [501, 602.7], p 0.000999 | 949.3 [911.1, 990.9], p 0.000999 | 976.8 [821.6, 1224], p 0.000999 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 278.6 [243.1, 315.4], p 0.000999 | 346.6 [309.3, 389.4], p 0.000999 | 618.3 [583, 656.8], p 0.000999 | 849.6 [564.9, 1305], p 0.000999 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 223.1 [195.1, 252.2], p 0.000999 | 285.5 [254.4, 320.3], p 0.000999 | 399.6 [376.4, 423.6], p 0.000999 | 397.1 [252.4, 626.5], p 0.000999 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
