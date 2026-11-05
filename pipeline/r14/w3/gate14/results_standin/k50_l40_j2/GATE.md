# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate k50_l40_j2. 1200 windows, 1200 recordings, B=1000, seed 14050. analysis14 56f269c163cc1dcd from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.88. analysis14 gate: primary_all_rejected True, secondary_ok False (5 violations of 92 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 280.2 | 15.45 | True |
| dashjs_throughput:rebuffer_ratio | 0.001807 | 3.88 | True |
| dashjs_throughput:vmaf_mean | 2.535 | 18.05 | True |
| dashjs_bola:yin_qoe_bitrate | 358.4 | 17.53 | True |
| dashjs_bola:vmaf_mean | 4.214 | 23.51 | True |
| robustmpc:yin_qoe_bitrate | 492.5 | 33.14 | True |
| robustmpc:rebuffer_ratio | 0.02069 | 21.39 | True |
| robustmpc:vmaf_mean | 1.397 | 17.85 | True |
| fugu:yin_qoe_bitrate | 461.7 | 4.53 | True |
| fugu:rebuffer_ratio | 0.03903 | 22.02 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0003055 | 0.68 | - |
| (fugu:vmaf_mean, descriptive) | -0.4482 | -7.28 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -200, 95% CI [-227.7, -174.9]
- worst_segment_vmaf vs fugu: ML advantage -0.6817, 95% CI [-0.9935, -0.3882]
- vmaf_p5 vs fugu: ML advantage -1.072, 95% CI [-1.341, -0.8148]
- worst_segment_bitrate_kbps vs fugu: ML advantage -7.662, 95% CI [-12.47, -2.541]
- total_bytes vs dashjs_bola: ML advantage -5.518e+05, 95% CI [-9.333e+05, -1.398e+05]
- ssim_db_mean vs fugu: ML advantage -0.1477, 95% CI [-0.1716, -0.1269]
- ssim_db_abs_change vs robustmpc: ML advantage -0.009902, 95% CI [-0.0179, -0.001915]
- ssim_db_abs_change vs fugu: ML advantage -0.06385, 95% CI [-0.0721, -0.05467]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.00 | 0.06 | 0.61 | 0.07 | 0.20 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=1000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 56f269c163cc1dcd.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3967 | 3687 | 280.2 | [244.4, 315.9] | 18.14 | 15.45 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004555 | 0.006363 | 0.001807 | [0.0009108, 0.002736] | 0.0004657 | 3.881 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.99 | 90.46 | 2.535 | [2.271, 2.805] | 0.1404 | 18.05 | 0.00100 | 0.00999 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3967 | 3609 | 358.4 | [320.3, 400.2] | 20.45 | 17.53 | 0.00100 | 0.00999 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.99 | 88.78 | 4.214 | [3.857, 4.569] | 0.1792 | 23.51 | 0.00100 | 0.00999 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3967 | 3475 | 492.5 | [464, 521.4] | 14.86 | 33.14 | 0.00100 | 0.00999 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004555 | 0.02525 | 0.02069 | [0.01893, 0.0226] | 0.0009672 | 21.39 | 0.00100 | 0.00999 | yes |
| robustmpc | vmaf_mean | superiority | 92.99 | 91.6 | 1.397 | [1.242, 1.551] | 0.07825 | 17.85 | 0.00100 | 0.00999 | yes |
| fugu | yin_qoe_bitrate | superiority | 3967 | 3506 | 461.7 | [316.1, 692.3] | 102 | 4.528 | 0.00100 | 0.00999 | yes |
| fugu | rebuffer_ratio | superiority | 0.004555 | 0.04358 | 0.03903 | [0.03585, 0.04272] | 0.001772 | 22.02 | 0.00100 | 0.00999 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004555 | 0.004861 | 0.0003055 | [-0.0005383, 0.001143] | 0.0004488 | 0.6807 | 0.24875 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.99 | 93.44 | -0.4482 | [-0.58, -0.3372] | 0.06153 | -7.284 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 280.2 [244.4, 315.9] | 66.01 [24.4, 108.7] | 494.5 [445.7, 544] | n/a | 7.601 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001807 [0.0009108, 0.002736] | 0.0001359 [4.681e-06, 0.0002817] | 0.003479 [0.00157, 0.00519] | n/a | 6.507 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.535 [2.271, 2.805] | 0.4579 [0.1712, 0.791] | 4.611 [4.196, 5.037] | n/a | 2.535 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 358.4 [320.3, 400.2] | 82.85 [37.21, 129] | 634 [578.3, 691.6] | n/a | 9.932 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.214 [3.857, 4.569] | 0.6928 [0.3932, 1.058] | 7.734 [7.251, 8.221] | n/a | 4.214 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 492.5 [464, 521.4] | 245.1 [221.8, 268] | 739.9 [692.2, 783.6] | n/a | 14.17 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.02069 [0.01893, 0.0226] | 0.001187 [0.0006182, 0.001893] | 0.0402 [0.03688, 0.04319] | n/a | 74.5 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.397 [1.242, 1.551] | 0.1523 [0.1006, 0.2066] | 2.641 [2.362, 2.912] | n/a | 1.397 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 461.7 [316.1, 692.3] | 94.45 [70.04, 119.6] | 829 [547.2, 1297] | n/a | 13.17 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03903 [0.03585, 0.04272] | 0.001173 [0.000586, 0.001807] | 0.07688 [0.07193, 0.0821] | n/a | 140.5 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 66.01 [24.4, 108.7] | 0.0001359 [4.681e-06, 0.0002817] | 0.4579 [0.1712, 0.791] | 82.85 [37.21, 129] | 0.6928 [0.3932, 1.058] | 245.1 [221.8, 268] | 0.001187 [0.0006182, 0.001893] | 0.1523 [0.1006, 0.2066] | 94.45 [70.04, 119.6] | 0.001173 [0.000586, 0.001807] |
| slow | 600 | 494.5 [445.7, 544] | 0.003479 [0.00157, 0.00519] | 4.611 [4.196, 5.037] | 634 [578.3, 691.6] | 7.734 [7.251, 8.221] | 739.9 [692.2, 783.6] | 0.0402 [0.03688, 0.04319] | 2.641 [2.362, 2.912] | 829 [547.2, 1297] | 0.07688 [0.07193, 0.0821] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3967 [3855, 4076] | 3687 [3567, 3806] | 3609 [3483, 3733] | 3475 [3349, 3595] | 3506 [3223, 3717] | 280.2 [244.4, 315.9] | 358.4 [320.3, 400.2] | 492.5 [464, 521.4] | 461.7 [316.1, 692.3] |
| rebuffer_ratio (lower better) | 0.004555 [0.003169, 0.00606] | 0.006363 [0.004937, 0.008053] | 0.004861 [0.003558, 0.006416] | 0.02525 [0.02303, 0.02796] | 0.04358 [0.0395, 0.04815] | 0.001807 [0.0009108, 0.002736] | 0.0003055 [-0.0005383, 0.001143] | 0.02069 [0.01893, 0.0226] | 0.03903 [0.03585, 0.04272] |
| vmaf_mean | 92.99 [92.48, 93.47] | 90.46 [89.83, 91.07] | 88.78 [88.12, 89.44] | 91.6 [91.02, 92.15] | 93.44 [92.99, 93.85] | 2.535 [2.271, 2.805] | 4.214 [3.857, 4.569] | 1.397 [1.242, 1.551] | -0.4482 [-0.58, -0.3372] |
| p1203_o46 | 4.049 [4.009, 4.088] | 3.758 [3.708, 3.806] | 3.681 [3.629, 3.732] | 3.6 [3.546, 3.655] | 3.516 [3.457, 3.574] | 0.2917 [0.2648, 0.3169] | 0.368 [0.3378, 0.4009] | 0.4494 [0.419, 0.4818] | 0.5335 [0.4974, 0.5728] |
| stall_count (lower better) | 0.42 [0.3024, 0.5692] | 0.8367 [0.705, 0.9992] | 0.6633 [0.5416, 0.8217] | 1.992 [1.833, 2.183] | 3.982 [3.705, 4.292] | 0.4167 [0.3466, 0.4825] | 0.2433 [0.1816, 0.3025] | 1.572 [1.445, 1.704] | 3.562 [3.321, 3.815] |
| stall_duration_s (lower better) | 0.5399 [0.3606, 0.7522] | 0.7395 [0.5362, 0.9937] | 0.5702 [0.3832, 0.8083] | 2.825 [2.544, 3.178] | 7.193 [4.709, 11.09] | 0.1996 [0.07914, 0.3287] | 0.03032 [-0.0918, 0.1563] | 2.285 [2.07, 2.533] | 6.653 [4.282, 10.47] |
| startup_time_s (lower better) | 0.5852 [0.5129, 0.6774] | 0.5464 [0.4928, 0.6125] | 0.5464 [0.4928, 0.6125] | 0.5852 [0.5129, 0.6774] | 0.5852 [0.5129, 0.6774] | -0.03876 [-0.07449, -0.01003] | -0.03876 [-0.07449, -0.01003] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4147 [4038, 4250] | 3949 [3834, 4061] | 3884 [3767, 4002] | 4025 [3917, 4130] | 4347 [4244, 4445] | 197.9 [167.8, 226.3] | 262.5 [229.3, 297.4] | 121.6 [99.45, 144.5] | -200 [-227.7, -174.9] |
| switch_count (lower better) | 3.779 [3.577, 4.009] | 6.056 [5.724, 6.381] | 7.677 [7.232, 8.109] | 12.97 [12.52, 13.44] | 13.33 [12.81, 13.87] | 2.277 [2.014, 2.544] | 3.897 [3.555, 4.254] | 9.194 [8.847, 9.575] | 9.547 [9.124, 9.996] |
| switch_magnitude_rungs (lower better) | 7.281 [6.974, 7.563] | 11.66 [11.14, 12.14] | 15.43 [14.67, 16.18] | 17.99 [17.48, 18.55] | 18.32 [17.72, 18.97] | 4.377 [3.909, 4.843] | 8.15 [7.441, 8.849] | 10.71 [10.25, 11.21] | 11.04 [10.46, 11.7] |
| switch_magnitude_kbps (lower better) | 6740 [6448, 7018] | 1.028e+04 [9808, 1.072e+04] | 1.15e+04 [1.096e+04, 1.204e+04] | 1.817e+04 [1.763e+04, 1.875e+04] | 1.962e+04 [1.896e+04, 2.038e+04] | 3537 [3124, 3994] | 4763 [4286, 5257] | 1.143e+04 [1.091e+04, 1.197e+04] | 1.288e+04 [1.222e+04, 1.363e+04] |
| yin_qoe_vmaf | 88.41 [87.37, 89.31] | 84.68 [83.53, 85.74] | 82.03 [80.89, 83.13] | 81.76 [80.44, 82.96] | 75.29 [67.25, 80.69] | 3.731 [3.309, 4.179] | 6.376 [5.838, 6.922] | 6.648 [6.11, 7.201] | 13.12 [8.39, 20.76] |
| worst_stall_s (lower better) | 0.2493 [0.1924, 0.3124] | 0.3823 [0.3197, 0.4451] | 0.301 [0.2532, 0.3537] | 1.509 [1.356, 1.669] | 2.046 [1.72, 2.465] | 0.133 [0.07153, 0.1984] | 0.05174 [-0.001861, 0.1053] | 1.26 [1.121, 1.409] | 1.796 [1.492, 2.212] |
| worst_segment_vmaf | 62.81 [62.17, 63.42] | 56.56 [55.55, 57.52] | 44.13 [42.91, 45.41] | 58.3 [57.44, 59.14] | 63.49 [62.9, 64.08] | 6.251 [5.448, 7.054] | 18.68 [17.45, 19.82] | 4.507 [3.859, 5.151] | -0.6817 [-0.9935, -0.3882] |
| vmaf_p5 | 85.82 [84.95, 86.64] | 78.75 [77.5, 80] | 68.74 [67.16, 70.34] | 80.8 [79.66, 81.94] | 86.89 [86.04, 87.7] | 7.071 [6.284, 7.871] | 17.08 [15.9, 18.18] | 5.019 [4.433, 5.595] | -1.072 [-1.341, -0.8148] |
| worst_segment_bitrate_kbps | 543.6 [535.4, 551.2] | 466.6 [455.2, 477.1] | 361.4 [348.4, 374] | 475 [463.6, 486.2] | 551.2 [543.7, 558.1] | 76.94 [67.71, 87.05] | 182.2 [169.2, 194.8] | 68.55 [59.33, 78.22] | -7.662 [-12.47, -2.541] |
| worst_switch_step_rungs (lower better) | 3.555 [3.458, 3.641] | 4.134 [4.058, 4.205] | 4.662 [4.587, 4.739] | 3.853 [3.767, 3.931] | 4.082 [4.011, 4.152] | 0.5792 [0.5158, 0.6401] | 1.107 [1.012, 1.195] | 0.2975 [0.2333, 0.3567] | 0.5275 [0.4683, 0.5858] |
| redownload_bytes (lower better) | 1.564e+06 [1.465e+06, 1.669e+06] | 3.248e+06 [3.018e+06, 3.496e+06] | 3.398e+06 [3.164e+06, 3.646e+06] | 4.702e+06 [4.442e+06, 4.995e+06] | 2.594e+06 [2.423e+06, 2.784e+06] | 1.684e+06 [1.473e+06, 1.92e+06] | 1.834e+06 [1.618e+06, 2.077e+06] | 3.138e+06 [2.893e+06, 3.414e+06] | 1.03e+06 [8.509e+05, 1.223e+06] |
| total_bytes (lower better) | 5.358e+07 [5.222e+07, 5.486e+07] | 5.399e+07 [5.269e+07, 5.527e+07] | 5.302e+07 [5.172e+07, 5.426e+07] | 5.663e+07 [5.543e+07, 5.782e+07] | 5.826e+07 [5.712e+07, 5.935e+07] | 4.167e+05 [3323, 8.222e+05] | -5.518e+05 [-9.333e+05, -1.398e+05] | 3.054e+06 [2.664e+06, 3.521e+06] | 4.686e+06 [4.221e+06, 5.207e+06] |
| ssim_db_mean | 18.91 [18.8, 19.01] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.7 [18.59, 18.8] | 19.06 [18.96, 19.15] | 0.3494 [0.3115, 0.3896] | 0.5288 [0.4821, 0.5782] | 0.2165 [0.1919, 0.2403] | -0.1477 [-0.1716, -0.1269] |
| ssim_db_abs_change (lower better) | 0.7386 [0.732, 0.7459] | 0.8423 [0.8312, 0.8533] | 0.9491 [0.9324, 0.9656] | 0.7287 [0.7194, 0.7382] | 0.6748 [0.6658, 0.6845] | 0.1037 [0.09333, 0.1144] | 0.2105 [0.1938, 0.2285] | -0.009902 [-0.0179, -0.001915] | -0.06385 [-0.0721, -0.05467] |
| puffer_objective | 17.97 [17.81, 18.12] | 17.44 [17.25, 17.61] | 17.22 [17.04, 17.4] | 16.85 [16.63, 17.05] | 15.52 [13.95, 16.57] | 0.5309 [0.463, 0.6048] | 0.7472 [0.6757, 0.8302] | 1.121 [1.024, 1.23] | 2.451 [1.506, 3.974] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.4223 [0.2344, 0.757] | 1.473 [1.155, 1.694] | 1.01 [0.8405, 1.149] | 8.056 [7.379, 8.953] | 12.91 [12.1, 14.03] | 1.051 (ub 1.255) | 0.5872 (ub 0.7341) | 7.634 (ub 8.431) | 12.49 (ub 13.36) |
| stall_duration_s_p99 | 10.64 [6.147, 28.35] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 19.6 [15.5, 33.61] | 40.58 [27.35, 60.84] | -0.5778 (ub 3.089) | -4.062 (ub -0.5481) | 8.957 (ub 15.72) | 29.93 (ub 44.37) |
| stall_duration_s_max | 55.05 [35.69, 55.05] | 76.68 [39.47, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 1857 [133.5, 1857] | 21.62 (ub 38.36) | 19.39 (ub 36.12) | 30.38 (ub 47.11) | 1802 (ub 1813) |
| startup_time_s_p90 | 1.102 [1.016, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.016, 1.226] | 1.102 [1.016, 1.226] | 0 (ub 0.004155) | 0 (ub 0.004155) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.513, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.513, 10.51] | 6.082 [4.513, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 5)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 92 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 0 cells of EXCLUDED_CELLS are outside the family, descriptive only; audit R3 A1).
- pooled / delivered_bitrate_kbps / fugu: ML advantage -200, p 1.3e-52, Holm 1.2e-50
- pooled / worst_segment_vmaf / fugu: ML advantage -0.6817, p 3.2e-06, Holm 0.00028
- pooled / vmaf_p5 / fugu: ML advantage -1.072, p 2e-16, Holm 1.8e-14
- pooled / ssim_db_mean / fugu: ML advantage -0.1477, p 4.5e-38, Holm 4e-36
- pooled / ssim_db_abs_change / fugu: ML advantage -0.06385, p 4.5e-48, Holm 4.1e-46
(uncorrected one-sided 0.05 cells, descriptive: 10 of 92)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 280.2 [244.4, 315.9], p 0.000999 | 358.4 [320.3, 400.2], p 0.000999 | 492.5 [464, 521.4], p 0.000999 | 461.7 [316.1, 692.3], p 0.000999 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 421.7 [374.8, 468.1], p 0.000999 | 548.9 [496.6, 604.5], p 0.000999 | 949.5 [907.4, 991.7], p 0.000999 | 977 [820.1, 1223], p 0.000999 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 289.9 [251.6, 330.5], p 0.000999 | 357.9 [317.3, 403.3], p 0.000999 | 629.6 [591.5, 670.4], p 0.000999 | 860.9 [575.2, 1319], p 0.000999 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 230.3 [199.7, 260.3], p 0.000999 | 292.6 [259.4, 328.2], p 0.000999 | 406.7 [381.9, 432.8], p 0.000999 | 404.2 [258.8, 631.8], p 0.000999 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
