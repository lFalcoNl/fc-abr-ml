# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate k50_l160_j2. 1200 windows, 1200 recordings, B=1000, seed 14050. analysis14 56f269c163cc1dcd from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.34. analysis14 gate: primary_all_rejected True, secondary_ok False (7 violations of 92 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 261.7 | 14.45 | True |
| dashjs_throughput:rebuffer_ratio | 0.002224 | 4.77 | True |
| dashjs_throughput:vmaf_mean | 2.276 | 16.82 | True |
| dashjs_bola:yin_qoe_bitrate | 339.9 | 16.83 | True |
| dashjs_bola:vmaf_mean | 3.955 | 22.72 | True |
| robustmpc:yin_qoe_bitrate | 474 | 32.16 | True |
| robustmpc:rebuffer_ratio | 0.02111 | 21.73 | True |
| robustmpc:vmaf_mean | 1.138 | 15.36 | True |
| fugu:yin_qoe_bitrate | 443.2 | 4.34 | True |
| fugu:rebuffer_ratio | 0.03944 | 21.91 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0007223 | 1.76 | - |
| (fugu:vmaf_mean, descriptive) | -0.7072 | -10.06 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -221.9, 95% CI [-251.9, -195.7]
- worst_segment_vmaf vs fugu: ML advantage -1.579, 95% CI [-1.949, -1.243]
- vmaf_p5 vs fugu: ML advantage -2.108, 95% CI [-2.439, -1.806]
- worst_segment_bitrate_kbps vs fugu: ML advantage -16.21, 95% CI [-21.66, -10.83]
- ssim_db_mean vs fugu: ML advantage -0.1838, 95% CI [-0.2099, -0.1593]
- ssim_db_abs_change vs robustmpc: ML advantage -0.01503, 95% CI [-0.02313, -0.007087]
- ssim_db_abs_change vs fugu: ML advantage -0.06897, 95% CI [-0.07727, -0.05935]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3949 | 3687 | 261.7 | [226.3, 298] | 18.11 | 14.45 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004139 | 0.006363 | 0.002224 | [0.001339, 0.003155] | 0.0004665 | 4.768 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.73 | 90.46 | 2.276 | [2.02, 2.539] | 0.1353 | 16.82 | 0.00100 | 0.00999 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3949 | 3609 | 339.9 | [301.3, 379.9] | 20.2 | 16.83 | 0.00100 | 0.00999 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.73 | 88.78 | 3.955 | [3.62, 4.303] | 0.1741 | 22.72 | 0.00100 | 0.00999 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3949 | 3475 | 474 | [446.3, 503.5] | 14.74 | 32.16 | 0.00100 | 0.00999 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004139 | 0.02525 | 0.02111 | [0.01933, 0.02312] | 0.0009716 | 21.73 | 0.00100 | 0.00999 | yes |
| robustmpc | vmaf_mean | superiority | 92.73 | 91.6 | 1.138 | [1, 1.283] | 0.07405 | 15.36 | 0.00100 | 0.00999 | yes |
| fugu | yin_qoe_bitrate | superiority | 3949 | 3506 | 443.2 | [298.5, 672.1] | 102.2 | 4.337 | 0.00100 | 0.00999 | yes |
| fugu | rebuffer_ratio | superiority | 0.004139 | 0.04358 | 0.03944 | [0.03623, 0.0432] | 0.0018 | 21.91 | 0.00100 | 0.00999 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004139 | 0.004861 | 0.0007223 | [-7.072e-05, 0.001519] | 0.0004093 | 1.765 | 0.03996 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.73 | 93.44 | -0.7072 | [-0.8505, -0.5796] | 0.07028 | -10.06 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 261.7 [226.3, 298] | 58.13 [14.08, 102.2] | 465.3 [413.9, 514.2] | n/a | 7.099 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002224 [0.001339, 0.003155] | 0.0001298 [-3.003e-06, 0.000275] | 0.004319 [0.002434, 0.006184] | n/a | 8.007 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.276 [2.02, 2.539] | 0.4388 [0.1431, 0.7735] | 4.113 [3.711, 4.512] | n/a | 2.276 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 339.9 [301.3, 379.9] | 74.97 [27.46, 123.6] | 604.9 [545.7, 662.4] | n/a | 9.419 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 3.955 [3.62, 4.303] | 0.6737 [0.3777, 1.038] | 7.236 [6.75, 7.701] | n/a | 3.955 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 474 [446.3, 503.5] | 237.2 [212.6, 262.3] | 710.8 [664.9, 756.6] | n/a | 13.64 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.02111 [0.01933, 0.02312] | 0.00118 [0.000615, 0.001907] | 0.04104 [0.03782, 0.04421] | n/a | 76 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.138 [1, 1.283] | 0.1332 [0.08057, 0.1889] | 2.142 [1.893, 2.392] | n/a | 1.138 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 443.2 [298.5, 672.1] | 86.57 [60.11, 113.5] | 799.8 [518.1, 1259] | n/a | 12.64 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03944 [0.03623, 0.0432] | 0.001166 [0.000572, 0.001811] | 0.07772 [0.07272, 0.08295] | n/a | 142 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 58.13 [14.08, 102.2] | 0.0001298 [-3.003e-06, 0.000275] | 0.4388 [0.1431, 0.7735] | 74.97 [27.46, 123.6] | 0.6737 [0.3777, 1.038] | 237.2 [212.6, 262.3] | 0.00118 [0.000615, 0.001907] | 0.1332 [0.08057, 0.1889] | 86.57 [60.11, 113.5] | 0.001166 [0.000572, 0.001811] |
| slow | 600 | 465.3 [413.9, 514.2] | 0.004319 [0.002434, 0.006184] | 4.113 [3.711, 4.512] | 604.9 [545.7, 662.4] | 7.236 [6.75, 7.701] | 710.8 [664.9, 756.6] | 0.04104 [0.03782, 0.04421] | 2.142 [1.893, 2.392] | 799.8 [518.1, 1259] | 0.07772 [0.07272, 0.08295] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3949 [3833, 4060] | 3687 [3567, 3806] | 3609 [3483, 3733] | 3475 [3349, 3595] | 3506 [3223, 3717] | 261.7 [226.3, 298] | 339.9 [301.3, 379.9] | 474 [446.3, 503.5] | 443.2 [298.5, 672.1] |
| rebuffer_ratio (lower better) | 0.004139 [0.00289, 0.005666] | 0.006363 [0.004937, 0.008053] | 0.004861 [0.003558, 0.006416] | 0.02525 [0.02303, 0.02796] | 0.04358 [0.0395, 0.04815] | 0.002224 [0.001339, 0.003155] | 0.0007223 [-7.072e-05, 0.001519] | 0.02111 [0.01933, 0.02312] | 0.03944 [0.03623, 0.0432] |
| vmaf_mean | 92.73 [92.2, 93.24] | 90.46 [89.83, 91.07] | 88.78 [88.12, 89.44] | 91.6 [91.02, 92.15] | 93.44 [92.99, 93.85] | 2.276 [2.02, 2.539] | 3.955 [3.62, 4.303] | 1.138 [1, 1.283] | -0.7072 [-0.8505, -0.5796] |
| p1203_o46 | 4.042 [4.002, 4.08] | 3.758 [3.708, 3.806] | 3.681 [3.629, 3.732] | 3.6 [3.546, 3.655] | 3.516 [3.457, 3.574] | 0.2847 [0.2588, 0.3105] | 0.361 [0.3313, 0.3927] | 0.4424 [0.4126, 0.474] | 0.5265 [0.4897, 0.5655] |
| stall_count (lower better) | 0.3258 [0.2125, 0.4709] | 0.8367 [0.705, 0.9992] | 0.6633 [0.5416, 0.8217] | 1.992 [1.833, 2.183] | 3.982 [3.705, 4.292] | 0.5108 [0.4492, 0.575] | 0.3375 [0.2883, 0.3884] | 1.666 [1.539, 1.794] | 3.657 [3.416, 3.918] |
| stall_duration_s (lower better) | 0.4884 [0.3221, 0.6965] | 0.7395 [0.5362, 0.9937] | 0.5702 [0.3832, 0.8083] | 2.825 [2.544, 3.178] | 7.193 [4.709, 11.09] | 0.2511 [0.1291, 0.3927] | 0.08185 [-0.02726, 0.1976] | 2.337 [2.125, 2.589] | 6.704 [4.32, 10.49] |
| startup_time_s (lower better) | 0.5852 [0.5129, 0.6774] | 0.5464 [0.4928, 0.6125] | 0.5464 [0.4928, 0.6125] | 0.5852 [0.5129, 0.6774] | 0.5852 [0.5129, 0.6774] | -0.03876 [-0.07449, -0.01003] | -0.03876 [-0.07449, -0.01003] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4125 [4015, 4229] | 3949 [3834, 4061] | 3884 [3767, 4002] | 4025 [3917, 4130] | 4347 [4244, 4445] | 176.1 [145.5, 204.4] | 240.6 [206.9, 275.4] | 99.69 [77.58, 123.8] | -221.9 [-251.9, -195.7] |
| switch_count (lower better) | 3.775 [3.548, 3.994] | 6.056 [5.724, 6.381] | 7.677 [7.232, 8.109] | 12.97 [12.52, 13.44] | 13.33 [12.81, 13.87] | 2.281 [2.024, 2.553] | 3.902 [3.568, 4.233] | 9.198 [8.847, 9.594] | 9.552 [9.125, 10.01] |
| switch_magnitude_rungs (lower better) | 7.287 [6.965, 7.6] | 11.66 [11.14, 12.14] | 15.43 [14.67, 16.18] | 17.99 [17.48, 18.55] | 18.32 [17.72, 18.97] | 4.37 [3.901, 4.841] | 8.143 [7.456, 8.845] | 10.71 [10.23, 11.23] | 11.03 [10.44, 11.69] |
| switch_magnitude_kbps (lower better) | 6714 [6402, 7033] | 1.028e+04 [9808, 1.072e+04] | 1.15e+04 [1.096e+04, 1.204e+04] | 1.817e+04 [1.763e+04, 1.875e+04] | 1.962e+04 [1.896e+04, 2.038e+04] | 3563 [3144, 4006] | 4789 [4309, 5274] | 1.145e+04 [1.091e+04, 1.2e+04] | 1.291e+04 [1.225e+04, 1.37e+04] |
| yin_qoe_vmaf | 88.21 [87.2, 89.12] | 84.68 [83.53, 85.74] | 82.03 [80.89, 83.13] | 81.76 [80.44, 82.96] | 75.29 [67.25, 80.69] | 3.533 [3.112, 3.962] | 6.177 [5.667, 6.71] | 6.449 [5.927, 6.995] | 12.92 [8.205, 20.51] |
| worst_stall_s (lower better) | 0.2512 [0.1932, 0.3195] | 0.3823 [0.3197, 0.4451] | 0.301 [0.2532, 0.3537] | 1.509 [1.356, 1.669] | 2.046 [1.72, 2.465] | 0.1311 [0.07217, 0.1946] | 0.04982 [-0.007406, 0.1032] | 1.258 [1.123, 1.412] | 1.794 [1.485, 2.193] |
| worst_segment_vmaf | 61.91 [61.17, 62.58] | 56.56 [55.55, 57.52] | 44.13 [42.91, 45.41] | 58.3 [57.44, 59.14] | 63.49 [62.9, 64.08] | 5.353 [4.574, 6.158] | 17.78 [16.55, 18.9] | 3.61 [3.001, 4.245] | -1.579 [-1.949, -1.243] |
| vmaf_p5 | 84.78 [83.81, 85.71] | 78.75 [77.5, 80] | 68.74 [67.16, 70.34] | 80.8 [79.66, 81.94] | 86.89 [86.04, 87.7] | 6.035 [5.262, 6.819] | 16.04 [14.92, 17.16] | 3.982 [3.386, 4.577] | -2.108 [-2.439, -1.806] |
| worst_segment_bitrate_kbps | 535 [526.4, 543.4] | 466.6 [455.2, 477.1] | 361.4 [348.4, 374] | 475 [463.6, 486.2] | 551.2 [543.7, 558.1] | 68.4 [58.87, 78.34] | 173.6 [160.6, 186.5] | 60 [50.57, 69.56] | -16.21 [-21.66, -10.83] |
| worst_switch_step_rungs (lower better) | 3.553 [3.458, 3.644] | 4.134 [4.058, 4.205] | 4.662 [4.587, 4.739] | 3.853 [3.767, 3.931] | 4.082 [4.011, 4.152] | 0.5808 [0.5141, 0.6442] | 1.109 [1.008, 1.202] | 0.2992 [0.2325, 0.3617] | 0.5292 [0.4641, 0.5942] |
| redownload_bytes (lower better) | 1.611e+06 [1.513e+06, 1.722e+06] | 3.248e+06 [3.018e+06, 3.496e+06] | 3.398e+06 [3.164e+06, 3.646e+06] | 4.702e+06 [4.442e+06, 4.995e+06] | 2.594e+06 [2.423e+06, 2.784e+06] | 1.638e+06 [1.427e+06, 1.87e+06] | 1.787e+06 [1.575e+06, 2.023e+06] | 3.091e+06 [2.84e+06, 3.362e+06] | 9.834e+05 [8.017e+05, 1.174e+06] |
| total_bytes (lower better) | 5.336e+07 [5.198e+07, 5.466e+07] | 5.399e+07 [5.269e+07, 5.527e+07] | 5.302e+07 [5.172e+07, 5.426e+07] | 5.663e+07 [5.543e+07, 5.782e+07] | 5.826e+07 [5.712e+07, 5.935e+07] | 6.363e+05 [2.298e+05, 1.045e+06] | -3.321e+05 [-7.36e+05, 8.89e+04] | 3.274e+06 [2.863e+06, 3.754e+06] | 4.905e+06 [4.415e+06, 5.437e+06] |
| ssim_db_mean | 18.88 [18.77, 18.98] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.7 [18.59, 18.8] | 19.06 [18.96, 19.15] | 0.3133 [0.2746, 0.353] | 0.4927 [0.4477, 0.5422] | 0.1804 [0.1577, 0.205] | -0.1838 [-0.2099, -0.1593] |
| ssim_db_abs_change (lower better) | 0.7438 [0.7361, 0.7522] | 0.8423 [0.8312, 0.8533] | 0.9491 [0.9324, 0.9656] | 0.7287 [0.7194, 0.7382] | 0.6748 [0.6658, 0.6845] | 0.09853 [0.08789, 0.1096] | 0.2054 [0.1881, 0.223] | -0.01503 [-0.02313, -0.007087] | -0.06897 [-0.07727, -0.05935] |
| puffer_objective | 17.95 [17.79, 18.1] | 17.44 [17.25, 17.61] | 17.22 [17.04, 17.4] | 16.85 [16.63, 17.05] | 15.52 [13.95, 16.57] | 0.5103 [0.4426, 0.5826] | 0.7267 [0.6554, 0.8056] | 1.1 [1.006, 1.205] | 2.43 [1.484, 3.957] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.2063 [0.06381, 0.4842] | 1.473 [1.155, 1.694] | 1.01 [0.8405, 1.149] | 8.056 [7.379, 8.953] | 12.91 [12.1, 14.03] | 1.267 (ub 1.445) | 0.8033 (ub 0.9168) | 7.85 (ub 8.634) | 12.7 (ub 13.62) |
| stall_duration_s_p99 | 10.26 [6.156, 18.33] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 19.6 [15.5, 33.61] | 40.58 [27.35, 60.84] | -0.1935 (ub 4.005) | -3.677 (ub -0.2826) | 9.341 (ub 17.56) | 30.32 (ub 47.09) |
| stall_duration_s_max | 55.05 [35.69, 55.05] | 76.68 [39.47, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 1857 [133.5, 1857] | 21.62 (ub 39.86) | 19.39 (ub 37.63) | 30.38 (ub 48.61) | 1802 (ub 1813) |
| startup_time_s_p90 | 1.102 [1.016, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.016, 1.226] | 1.102 [1.016, 1.226] | 0 (ub 0.004155) | 0 (ub 0.004155) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.513, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.513, 10.51] | 6.082 [4.513, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 7)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 92 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 0 cells of EXCLUDED_CELLS are outside the family, descriptive only; audit R3 A1).
- pooled / delivered_bitrate_kbps / fugu: ML advantage -221.9, p 3.2e-59, Holm 3e-57
- pooled / worst_segment_vmaf / fugu: ML advantage -1.579, p 1.4e-17, Holm 1.3e-15
- pooled / vmaf_p5 / fugu: ML advantage -2.108, p 5.2e-42, Holm 4.6e-40
- pooled / worst_segment_bitrate_kbps / fugu: ML advantage -16.21, p 5.9e-09, Holm 5.1e-07
- pooled / ssim_db_mean / fugu: ML advantage -0.1838, p 4.7e-50, Holm 4.2e-48
- pooled / ssim_db_abs_change / robustmpc: ML advantage -0.01503, p 0.0002, Holm 0.017
- pooled / ssim_db_abs_change / fugu: ML advantage -0.06897, p 7.6e-52, Holm 6.9e-50
(uncorrected one-sided 0.05 cells, descriptive: 9 of 92)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 261.7 [226.3, 298], p 0.000999 | 339.9 [301.3, 379.9], p 0.000999 | 474 [446.3, 503.5], p 0.000999 | 443.2 [298.5, 672.1], p 0.000999 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 404.3 [356.2, 449.4], p 0.000999 | 531.5 [480.6, 584.9], p 0.000999 | 932.1 [891.9, 976], p 0.000999 | 959.5 [803.9, 1200], p 0.000999 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 274.5 [236.7, 313.8], p 0.000999 | 342.5 [302.4, 386], p 0.000999 | 614.2 [577.2, 655.2], p 0.000999 | 845.5 [558.9, 1301], p 0.000999 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 214.9 [184.7, 245.5], p 0.000999 | 277.2 [244, 312.8], p 0.000999 | 391.3 [367.4, 418.6], p 0.000999 | 388.8 [243.5, 616.5], p 0.000999 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
