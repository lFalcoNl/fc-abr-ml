# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate plumb_k76. 1200 windows, 1200 recordings, B=1000, seed 14050. analysis14 56f269c163cc1dcd from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.60. analysis14 gate: primary_all_rejected True, secondary_ok False (5 violations of 92 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 282.2 | 15.80 | True |
| dashjs_throughput:rebuffer_ratio | 0.001856 | 4.01 | True |
| dashjs_throughput:vmaf_mean | 2.554 | 18.32 | True |
| dashjs_bola:yin_qoe_bitrate | 360.3 | 17.83 | True |
| dashjs_bola:vmaf_mean | 4.232 | 23.73 | True |
| robustmpc:yin_qoe_bitrate | 499.8 | 33.57 | True |
| robustmpc:rebuffer_ratio | 0.01653 | 18.70 | True |
| robustmpc:vmaf_mean | 1.623 | 19.07 | True |
| fugu:yin_qoe_bitrate | 502.5 | 3.60 | True |
| fugu:rebuffer_ratio | 0.03486 | 20.35 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.000354 | 0.80 | - |
| (fugu:vmaf_mean, descriptive) | -0.4031 | -5.83 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -194.7, 95% CI [-224.8, -169.1]
- vmaf_p5 vs fugu: ML advantage -0.6983, 95% CI [-0.9299, -0.4495]
- ssim_db_mean vs fugu: ML advantage -0.1383, 95% CI [-0.1649, -0.1167]
- ssim_db_abs_change vs robustmpc: ML advantage -0.01365, 95% CI [-0.02109, -0.00585]
- ssim_db_abs_change vs fugu: ML advantage -0.05614, 95% CI [-0.0638, -0.04775]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.59 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=1000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 56f269c163cc1dcd.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3969 | 3687 | 282.2 | [246.6, 317.3] | 17.86 | 15.8 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004507 | 0.006363 | 0.001856 | [0.0009644, 0.002803] | 0.0004627 | 4.011 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.01 | 90.46 | 2.554 | [2.294, 2.823] | 0.1394 | 18.32 | 0.00100 | 0.00999 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3969 | 3609 | 360.3 | [322.8, 400.8] | 20.21 | 17.83 | 0.00100 | 0.00999 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.01 | 88.78 | 4.232 | [3.872, 4.583] | 0.1784 | 23.73 | 0.00100 | 0.00999 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3969 | 3469 | 499.8 | [471, 530.4] | 14.89 | 33.57 | 0.00100 | 0.00999 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004507 | 0.02104 | 0.01653 | [0.01488, 0.01834] | 0.0008839 | 18.7 | 0.00100 | 0.00999 | yes |
| robustmpc | vmaf_mean | superiority | 93.01 | 91.39 | 1.623 | [1.453, 1.786] | 0.08512 | 19.07 | 0.00100 | 0.00999 | yes |
| fugu | yin_qoe_bitrate | superiority | 3969 | 3467 | 502.5 | [296.7, 846.1] | 139.5 | 3.601 | 0.00100 | 0.00999 | yes |
| fugu | rebuffer_ratio | superiority | 0.004507 | 0.03937 | 0.03486 | [0.03174, 0.03852] | 0.001713 | 20.35 | 0.00100 | 0.00999 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004507 | 0.004861 | 0.000354 | [-0.0004764, 0.001168] | 0.0004447 | 0.7961 | 0.22178 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.01 | 93.42 | -0.4031 | [-0.5491, -0.2857] | 0.06912 | -5.831 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 282.2 [246.6, 317.3] | 77.5 [36.14, 120.7] | 486.8 [437.6, 536.7] | n/a | 7.653 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001856 [0.0009644, 0.002803] | 0.0001627 [4.688e-05, 0.0002947] | 0.003549 [0.001605, 0.005192] | n/a | 6.681 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.554 [2.294, 2.823] | 0.4896 [0.2025, 0.822] | 4.617 [4.195, 5.035] | n/a | 2.554 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 360.3 [322.8, 400.8] | 94.34 [49.03, 142.7] | 626.4 [571.4, 683.2] | n/a | 9.985 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.232 [3.872, 4.583] | 0.7245 [0.4318, 1.089] | 7.74 [7.253, 8.222] | n/a | 4.232 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 499.8 [471, 530.4] | 276.9 [252.7, 303.6] | 722.6 [677.2, 767.8] | n/a | 14.4 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01653 [0.01488, 0.01834] | 0.001176 [0.0006294, 0.001859] | 0.03189 [0.02875, 0.03481] | n/a | 59.52 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.623 [1.453, 1.786] | 0.2087 [0.1526, 0.2704] | 3.038 [2.734, 3.334] | n/a | 1.623 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 502.5 [296.7, 846.1] | 102.3 [76.17, 128.6] | 902.7 [498.2, 1515] | n/a | 14.49 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03486 [0.03174, 0.03852] | 0.001079 [0.0005369, 0.001729] | 0.06865 [0.06374, 0.07396] | n/a | 125.5 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 77.5 [36.14, 120.7] | 0.0001627 [4.688e-05, 0.0002947] | 0.4896 [0.2025, 0.822] | 94.34 [49.03, 142.7] | 0.7245 [0.4318, 1.089] | 276.9 [252.7, 303.6] | 0.001176 [0.0006294, 0.001859] | 0.2087 [0.1526, 0.2704] | 102.3 [76.17, 128.6] | 0.001079 [0.0005369, 0.001729] |
| slow | 600 | 486.8 [437.6, 536.7] | 0.003549 [0.001605, 0.005192] | 4.617 [4.195, 5.035] | 626.4 [571.4, 683.2] | 7.74 [7.253, 8.222] | 722.6 [677.2, 767.8] | 0.03189 [0.02875, 0.03481] | 3.038 [2.734, 3.334] | 902.7 [498.2, 1515] | 0.06865 [0.06374, 0.07396] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3969 [3856, 4083] | 3687 [3567, 3806] | 3609 [3483, 3733] | 3469 [3343, 3590] | 3467 [3089, 3735] | 282.2 [246.6, 317.3] | 360.3 [322.8, 400.8] | 499.8 [471, 530.4] | 502.5 [296.7, 846.1] |
| rebuffer_ratio (lower better) | 0.004507 [0.003147, 0.00602] | 0.006363 [0.004937, 0.008053] | 0.004861 [0.003558, 0.006416] | 0.02104 [0.01898, 0.02351] | 0.03937 [0.03549, 0.04396] | 0.001856 [0.0009644, 0.002803] | 0.000354 [-0.0004764, 0.001168] | 0.01653 [0.01488, 0.01834] | 0.03486 [0.03174, 0.03852] |
| vmaf_mean | 93.01 [92.5, 93.5] | 90.46 [89.83, 91.07] | 88.78 [88.12, 89.44] | 91.39 [90.8, 91.96] | 93.42 [92.99, 93.83] | 2.554 [2.294, 2.823] | 4.232 [3.872, 4.583] | 1.623 [1.453, 1.786] | -0.4031 [-0.5491, -0.2857] |
| p1203_o46 | 4.058 [4.018, 4.095] | 3.758 [3.708, 3.806] | 3.681 [3.629, 3.732] | 3.624 [3.571, 3.677] | 3.548 [3.49, 3.605] | 0.3004 [0.2725, 0.3263] | 0.3768 [0.3475, 0.4084] | 0.4345 [0.4053, 0.4642] | 0.5104 [0.475, 0.5461] |
| stall_count (lower better) | 0.415 [0.2958, 0.5617] | 0.8367 [0.705, 0.9992] | 0.6633 [0.5416, 0.8217] | 1.667 [1.519, 1.844] | 3.705 [3.427, 3.998] | 0.4217 [0.3508, 0.4875] | 0.2483 [0.1858, 0.3083] | 1.252 [1.145, 1.37] | 3.29 [3.057, 3.522] |
| stall_duration_s (lower better) | 0.5351 [0.3567, 0.7492] | 0.7395 [0.5362, 0.9937] | 0.5702 [0.3832, 0.8083] | 2.346 [2.082, 2.666] | 7.758 [4.255, 13.73] | 0.2044 [0.08601, 0.3325] | 0.03511 [-0.08649, 0.1595] | 1.811 [1.608, 2.024] | 7.222 [3.813, 12.97] |
| startup_time_s (lower better) | 0.5852 [0.5129, 0.6774] | 0.5464 [0.4928, 0.6125] | 0.5464 [0.4928, 0.6125] | 0.5852 [0.5129, 0.6774] | 0.5852 [0.5129, 0.6774] | -0.03876 [-0.07449, -0.01003] | -0.03876 [-0.07449, -0.01003] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4142 [4034, 4247] | 3949 [3834, 4061] | 3884 [3767, 4002] | 3976 [3865, 4084] | 4336 [4233, 4434] | 192.7 [161.5, 221.8] | 257.2 [224.1, 291.6] | 165.5 [142.7, 190.2] | -194.7 [-224.8, -169.1] |
| switch_count (lower better) | 3.662 [3.461, 3.889] | 6.056 [5.724, 6.381] | 7.677 [7.232, 8.109] | 12.46 [12.02, 12.9] | 13.13 [12.64, 13.64] | 2.394 [2.134, 2.644] | 4.015 [3.682, 4.371] | 8.795 [8.471, 9.153] | 9.473 [9.051, 9.893] |
| switch_magnitude_rungs (lower better) | 6.899 [6.628, 7.175] | 11.66 [11.14, 12.14] | 15.43 [14.67, 16.18] | 17.27 [16.8, 17.75] | 18.15 [17.55, 18.76] | 4.758 [4.291, 5.203] | 8.532 [7.851, 9.233] | 10.37 [9.928, 10.82] | 11.25 [10.68, 11.91] |
| switch_magnitude_kbps (lower better) | 6379 [6095, 6651] | 1.028e+04 [9808, 1.072e+04] | 1.15e+04 [1.096e+04, 1.204e+04] | 1.721e+04 [1.673e+04, 1.774e+04] | 1.928e+04 [1.866e+04, 2.001e+04] | 3898 [3495, 4308] | 5123 [4661, 5589] | 1.083e+04 [1.037e+04, 1.131e+04] | 1.29e+04 [1.226e+04, 1.363e+04] |
| yin_qoe_vmaf | 88.48 [87.46, 89.42] | 84.68 [83.53, 85.74] | 82.03 [80.89, 83.13] | 82.51 [81.23, 83.68] | 74.12 [61.84, 81.52] | 3.804 [3.381, 4.241] | 6.449 [5.902, 6.987] | 5.976 [5.47, 6.475] | 14.36 [7.56, 25.87] |
| worst_stall_s (lower better) | 0.2438 [0.188, 0.3064] | 0.3823 [0.3197, 0.4451] | 0.301 [0.2532, 0.3537] | 1.326 [1.184, 1.49] | 1.868 [1.539, 2.309] | 0.1385 [0.07584, 0.2026] | 0.05725 [0.004091, 0.1097] | 1.083 [0.9518, 1.225] | 1.625 [1.306, 2.056] |
| worst_segment_vmaf | 63.19 [62.53, 63.79] | 56.56 [55.55, 57.52] | 44.13 [42.91, 45.41] | 58.04 [57.17, 58.86] | 63.33 [62.71, 63.92] | 6.633 [5.871, 7.417] | 19.06 [17.86, 20.21] | 5.155 [4.503, 5.802] | -0.1408 [-0.4422, 0.1349] |
| vmaf_p5 | 86.02 [85.14, 86.84] | 78.75 [77.5, 80] | 68.74 [67.16, 70.34] | 80.27 [79.09, 81.41] | 86.72 [85.84, 87.52] | 7.273 [6.529, 8.054] | 17.28 [16.11, 18.36] | 5.75 [5.126, 6.366] | -0.6983 [-0.9299, -0.4495] |
| worst_segment_bitrate_kbps | 553.9 [546.5, 560.8] | 466.6 [455.2, 477.1] | 361.4 [348.4, 374] | 468.7 [457.1, 479.9] | 549.7 [542.2, 556.9] | 87.28 [78.52, 96.21] | 192.5 [180, 204.8] | 85.2 [75.66, 94.6] | 4.15 [0.6301, 7.754] |
| worst_switch_step_rungs (lower better) | 3.494 [3.406, 3.573] | 4.134 [4.058, 4.205] | 4.662 [4.587, 4.739] | 3.843 [3.757, 3.923] | 4.1 [4.027, 4.166] | 0.64 [0.5775, 0.6992] | 1.168 [1.078, 1.255] | 0.3492 [0.29, 0.405] | 0.6058 [0.5533, 0.6567] |
| redownload_bytes (lower better) | 8.061e+05 [7.144e+05, 9.061e+05] | 3.248e+06 [3.018e+06, 3.496e+06] | 3.398e+06 [3.164e+06, 3.646e+06] | 4.422e+06 [4.184e+06, 4.708e+06] | 2.418e+06 [2.257e+06, 2.598e+06] | 2.442e+06 [2.237e+06, 2.665e+06] | 2.592e+06 [2.382e+06, 2.817e+06] | 3.616e+06 [3.396e+06, 3.86e+06] | 1.611e+06 [1.447e+06, 1.781e+06] |
| total_bytes (lower better) | 5.27e+07 [5.136e+07, 5.4e+07] | 5.399e+07 [5.269e+07, 5.527e+07] | 5.302e+07 [5.172e+07, 5.426e+07] | 5.548e+07 [5.425e+07, 5.668e+07] | 5.787e+07 [5.671e+07, 5.901e+07] | 1.296e+06 [8.79e+05, 1.712e+06] | 3.279e+05 [-8.963e+04, 7.4e+05] | 2.785e+06 [2.411e+06, 3.227e+06] | 5.177e+06 [4.73e+06, 5.696e+06] |
| ssim_db_mean | 18.91 [18.8, 19.01] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.14] | 0.3492 [0.3115, 0.3879] | 0.5285 [0.481, 0.5781] | 0.2626 [0.2364, 0.2886] | -0.1383 [-0.1649, -0.1167] |
| ssim_db_abs_change (lower better) | 0.7314 [0.7252, 0.7381] | 0.8423 [0.8312, 0.8533] | 0.9491 [0.9324, 0.9656] | 0.7177 [0.7084, 0.727] | 0.6752 [0.6662, 0.6848] | 0.1109 [0.1005, 0.1214] | 0.2178 [0.201, 0.2353] | -0.01365 [-0.02109, -0.00585] | -0.05614 [-0.0638, -0.04775] |
| puffer_objective | 17.98 [17.82, 18.13] | 17.44 [17.25, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.79, 17.2] | 15.28 [12.88, 16.73] | 0.5396 [0.471, 0.6135] | 0.756 [0.6836, 0.8384] | 0.9736 [0.8832, 1.066] | 2.696 [1.336, 4.996] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.3954 [0.2272, 0.7497] | 1.473 [1.155, 1.694] | 1.01 [0.8405, 1.149] | 6.643 [5.963, 7.534] | 11.73 [10.72, 12.49] | 1.078 (ub 1.277) | 0.6141 (ub 0.753) | 6.247 (ub 6.985) | 11.33 (ub 11.97) |
| stall_duration_s_p99 | 11.54 [6.147, 28.35] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -1.47 (ub 2.895) | -4.953 (ub -0.5607) | 6.752 (ub 13.07) | 23.26 (ub 37.89) |
| stall_duration_s_max | 55.05 [35.69, 55.05] | 76.68 [39.47, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 21.62 (ub 38.36) | 19.39 (ub 36.12) | 30.38 (ub 47.11) | 2126 (ub 2143) |
| startup_time_s_p90 | 1.102 [1.016, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.016, 1.226] | 1.102 [1.016, 1.226] | 0 (ub 0.004155) | 0 (ub 0.004155) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.513, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.513, 10.51] | 6.082 [4.513, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 5)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 92 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 0 cells of EXCLUDED_CELLS are outside the family, descriptive only; audit R3 A1).
- pooled / delivered_bitrate_kbps / fugu: ML advantage -194.7, p 8.2e-45, Holm 7.6e-43
- pooled / vmaf_p5 / fugu: ML advantage -0.6983, p 1.5e-08, Holm 1.3e-06
- pooled / ssim_db_mean / fugu: ML advantage -0.1383, p 2.5e-29, Holm 2.3e-27
- pooled / ssim_db_abs_change / robustmpc: ML advantage -0.01365, p 0.00024, Holm 0.021
- pooled / ssim_db_abs_change / fugu: ML advantage -0.05614, p 2.3e-40, Holm 2.1e-38
(uncorrected one-sided 0.05 cells, descriptive: 7 of 92)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 282.2 [246.6, 317.3], p 0.000999 | 360.3 [322.8, 400.8], p 0.000999 | 499.8 [471, 530.4], p 0.000999 | 502.5 [296.7, 846.1], p 0.000999 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 438.1 [392.7, 482], p 0.000999 | 565.3 [515.6, 617.7], p 0.000999 | 933 [894.4, 976], p 0.000999 | 1018 [804.5, 1373], p 0.000999 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 292.1 [255.7, 331.8], p 0.000999 | 360.1 [321.6, 404.2], p 0.000999 | 608.4 [571.1, 646.3], p 0.000999 | 935.8 [529.2, 1637], p 0.000999 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 230.2 [199.5, 260.9], p 0.000999 | 292.5 [260.4, 327.8], p 0.000999 | 409 [383.6, 436.8], p 0.000999 | 445.7 [240.1, 792.2], p 0.000999 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
