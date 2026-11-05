# R14 dev-holdout gate: FAIL  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate k50_l40_rwa0.5. 1200 windows, 1200 recordings, B=1000, seed 14050. analysis14 56f269c163cc1dcd from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.00. analysis14 gate: primary_all_rejected True, secondary_ok False (5 violations of 92 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 269.1 | 15.70 | True |
| dashjs_throughput:rebuffer_ratio | 0.001867 | 4.00 | True |
| dashjs_throughput:vmaf_mean | 2.502 | 18.23 | True |
| dashjs_bola:yin_qoe_bitrate | 347.3 | 17.48 | True |
| dashjs_bola:vmaf_mean | 4.181 | 23.61 | True |
| robustmpc:yin_qoe_bitrate | 481.3 | 35.57 | True |
| robustmpc:rebuffer_ratio | 0.02075 | 21.62 | True |
| robustmpc:vmaf_mean | 1.364 | 17.90 | True |
| fugu:yin_qoe_bitrate | 450.6 | 4.42 | True |
| fugu:rebuffer_ratio | 0.03909 | 22.12 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0003655 | 0.76 | - |
| (fugu:vmaf_mean, descriptive) | -0.4811 | -7.57 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -216.7, 95% CI [-244.4, -191.4]
- vmaf_p5 vs fugu: ML advantage -0.6964, 95% CI [-0.9269, -0.463]
- total_bytes vs dashjs_throughput: ML advantage -4.685e+05, 95% CI [-8.985e+05, -5.252e+04]
- total_bytes vs dashjs_bola: ML advantage -1.437e+06, 95% CI [-1.847e+06, -9.948e+05]
- ssim_db_mean vs fugu: ML advantage -0.1644, 95% CI [-0.1882, -0.1415]
- ssim_db_abs_change vs fugu: ML advantage -0.0545, 95% CI [-0.06199, -0.04523]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.48 | 0.06 | 0.61 | 0.07 | 0.20 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=1000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 56f269c163cc1dcd.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3956 | 3687 | 269.1 | [236.7, 302.1] | 17.14 | 15.7 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004495 | 0.006363 | 0.001867 | [0.0009582, 0.002825] | 0.0004664 | 4.004 | 0.00100 | 0.00999 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.96 | 90.46 | 2.502 | [2.235, 2.765] | 0.1373 | 18.23 | 0.00100 | 0.00999 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3956 | 3609 | 347.3 | [312.7, 387.8] | 19.86 | 17.48 | 0.00100 | 0.00999 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.96 | 88.78 | 4.181 | [3.823, 4.527] | 0.1771 | 23.61 | 0.00100 | 0.00999 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3956 | 3475 | 481.3 | [456, 508.4] | 13.53 | 35.57 | 0.00100 | 0.00999 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004495 | 0.02525 | 0.02075 | [0.019, 0.02266] | 0.0009598 | 21.62 | 0.00100 | 0.00999 | yes |
| robustmpc | vmaf_mean | superiority | 92.96 | 91.6 | 1.364 | [1.215, 1.509] | 0.07619 | 17.9 | 0.00100 | 0.00999 | yes |
| fugu | yin_qoe_bitrate | superiority | 3956 | 3506 | 450.6 | [306.6, 679.7] | 102 | 4.415 | 0.00100 | 0.00999 | yes |
| fugu | rebuffer_ratio | superiority | 0.004495 | 0.04358 | 0.03909 | [0.03592, 0.04291] | 0.001767 | 22.12 | 0.00100 | 0.00999 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004495 | 0.004861 | 0.0003655 | [-0.0005597, 0.001295] | 0.0004793 | 0.7627 | 0.22278 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.96 | 93.44 | -0.4811 | [-0.6192, -0.3675] | 0.06356 | -7.569 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 269.1 [236.7, 302.1] | 70.55 [30.71, 112.6] | 467.6 [420.5, 512.8] | n/a | 7.298 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001867 [0.0009582, 0.002825] | 0.0001765 [4.61e-05, 0.0003208] | 0.003558 [0.00175, 0.005249] | n/a | 6.723 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.502 [2.235, 2.765] | 0.4782 [0.1973, 0.7992] | 4.525 [4.114, 4.923] | n/a | 2.502 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 347.3 [312.7, 387.8] | 87.39 [42.31, 134.9] | 607.1 [549.8, 662.7] | n/a | 9.623 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.181 [3.823, 4.527] | 0.7131 [0.4243, 1.068] | 7.648 [7.164, 8.133] | n/a | 4.181 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 481.3 [456, 508.4] | 249.6 [228, 270.3] | 713 [668.5, 758.4] | n/a | 13.85 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.02075 [0.019, 0.02266] | 0.001227 [0.0006405, 0.001964] | 0.04028 [0.03689, 0.04332] | n/a | 74.71 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.364 [1.215, 1.509] | 0.1725 [0.1275, 0.2225] | 2.555 [2.286, 2.808] | n/a | 1.364 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 450.6 [306.6, 679.7] | 98.99 [76.81, 121.7] | 802.1 [521.5, 1267] | n/a | 12.85 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03909 [0.03592, 0.04291] | 0.001213 [0.000611, 0.001846] | 0.07696 [0.07204, 0.08215] | n/a | 140.7 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 70.55 [30.71, 112.6] | 0.0001765 [4.61e-05, 0.0003208] | 0.4782 [0.1973, 0.7992] | 87.39 [42.31, 134.9] | 0.7131 [0.4243, 1.068] | 249.6 [228, 270.3] | 0.001227 [0.0006405, 0.001964] | 0.1725 [0.1275, 0.2225] | 98.99 [76.81, 121.7] | 0.001213 [0.000611, 0.001846] |
| slow | 600 | 467.6 [420.5, 512.8] | 0.003558 [0.00175, 0.005249] | 4.525 [4.114, 4.923] | 607.1 [549.8, 662.7] | 7.648 [7.164, 8.133] | 713 [668.5, 758.4] | 0.04028 [0.03689, 0.04332] | 2.555 [2.286, 2.808] | 802.1 [521.5, 1267] | 0.07696 [0.07204, 0.08215] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3956 [3843, 4066] | 3687 [3567, 3806] | 3609 [3483, 3733] | 3475 [3349, 3595] | 3506 [3223, 3717] | 269.1 [236.7, 302.1] | 347.3 [312.7, 387.8] | 481.3 [456, 508.4] | 450.6 [306.6, 679.7] |
| rebuffer_ratio (lower better) | 0.004495 [0.003139, 0.006065] | 0.006363 [0.004937, 0.008053] | 0.004861 [0.003558, 0.006416] | 0.02525 [0.02303, 0.02796] | 0.04358 [0.0395, 0.04815] | 0.001867 [0.0009582, 0.002825] | 0.0003655 [-0.0005597, 0.001295] | 0.02075 [0.019, 0.02266] | 0.03909 [0.03592, 0.04291] |
| vmaf_mean | 92.96 [92.45, 93.44] | 90.46 [89.83, 91.07] | 88.78 [88.12, 89.44] | 91.6 [91.02, 92.15] | 93.44 [92.99, 93.85] | 2.502 [2.235, 2.765] | 4.181 [3.823, 4.527] | 1.364 [1.215, 1.509] | -0.4811 [-0.6192, -0.3675] |
| p1203_o46 | 4.049 [4.008, 4.086] | 3.758 [3.708, 3.806] | 3.681 [3.629, 3.732] | 3.6 [3.546, 3.655] | 3.516 [3.457, 3.574] | 0.2907 [0.2655, 0.3153] | 0.3671 [0.3368, 0.3979] | 0.4484 [0.4198, 0.4778] | 0.5326 [0.4966, 0.5699] |
| stall_count (lower better) | 0.4108 [0.2883, 0.5617] | 0.8367 [0.705, 0.9992] | 0.6633 [0.5416, 0.8217] | 1.992 [1.833, 2.183] | 3.982 [3.705, 4.292] | 0.4258 [0.3608, 0.4859] | 0.2525 [0.1958, 0.3075] | 1.581 [1.454, 1.713] | 3.572 [3.334, 3.818] |
| stall_duration_s (lower better) | 0.5379 [0.3567, 0.7587] | 0.7395 [0.5362, 0.9937] | 0.5702 [0.3832, 0.8083] | 2.825 [2.544, 3.178] | 7.193 [4.709, 11.09] | 0.2016 [0.0796, 0.3352] | 0.03235 [-0.0992, 0.1626] | 2.287 [2.066, 2.528] | 6.655 [4.28, 10.48] |
| startup_time_s (lower better) | 0.5852 [0.5129, 0.6774] | 0.5464 [0.4928, 0.6125] | 0.5464 [0.4928, 0.6125] | 0.5852 [0.5129, 0.6774] | 0.5852 [0.5129, 0.6774] | -0.03876 [-0.07449, -0.01003] | -0.03876 [-0.07449, -0.01003] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4130 [4021, 4233] | 3949 [3834, 4061] | 3884 [3767, 4002] | 4025 [3917, 4130] | 4347 [4244, 4445] | 181.2 [152.9, 209.9] | 245.8 [214.7, 279.2] | 104.8 [84.89, 125.2] | -216.7 [-244.4, -191.4] |
| switch_count (lower better) | 3.771 [3.558, 3.988] | 6.056 [5.724, 6.381] | 7.677 [7.232, 8.109] | 12.97 [12.52, 13.44] | 13.33 [12.81, 13.87] | 2.285 [2.042, 2.548] | 3.906 [3.556, 4.265] | 9.203 [8.847, 9.588] | 9.556 [9.151, 10] |
| switch_magnitude_rungs (lower better) | 6.869 [6.632, 7.103] | 11.66 [11.14, 12.14] | 15.43 [14.67, 16.18] | 17.99 [17.48, 18.55] | 18.32 [17.72, 18.97] | 4.788 [4.347, 5.251] | 8.562 [7.887, 9.28] | 11.12 [10.67, 11.61] | 11.45 [10.88, 12.11] |
| switch_magnitude_kbps (lower better) | 6456 [6189, 6719] | 1.028e+04 [9808, 1.072e+04] | 1.15e+04 [1.096e+04, 1.204e+04] | 1.817e+04 [1.763e+04, 1.875e+04] | 1.962e+04 [1.896e+04, 2.038e+04] | 3821 [3427, 4248] | 5047 [4572, 5530] | 1.171e+04 [1.119e+04, 1.225e+04] | 1.316e+04 [1.251e+04, 1.392e+04] |
| yin_qoe_vmaf | 88.42 [87.41, 89.36] | 84.68 [83.53, 85.74] | 82.03 [80.89, 83.13] | 81.76 [80.44, 82.96] | 75.29 [67.25, 80.69] | 3.738 [3.332, 4.163] | 6.383 [5.833, 6.952] | 6.654 [6.126, 7.198] | 13.12 [8.391, 20.72] |
| worst_stall_s (lower better) | 0.2682 [0.1987, 0.348] | 0.3823 [0.3197, 0.4451] | 0.301 [0.2532, 0.3537] | 1.509 [1.356, 1.669] | 2.046 [1.72, 2.465] | 0.1141 [0.03406, 0.1912] | 0.03282 [-0.03732, 0.1053] | 1.241 [1.102, 1.39] | 1.777 [1.472, 2.189] |
| worst_segment_vmaf | 63.3 [62.68, 63.88] | 56.56 [55.55, 57.52] | 44.13 [42.91, 45.41] | 58.3 [57.44, 59.14] | 63.49 [62.9, 64.08] | 6.739 [5.95, 7.484] | 19.17 [17.95, 20.3] | 4.995 [4.338, 5.676] | -0.1938 [-0.4434, 0.04718] |
| vmaf_p5 | 86.2 [85.31, 87.03] | 78.75 [77.5, 80] | 68.74 [67.16, 70.34] | 80.8 [79.66, 81.94] | 86.89 [86.04, 87.7] | 7.446 [6.684, 8.216] | 17.45 [16.29, 18.55] | 5.394 [4.816, 5.971] | -0.6964 [-0.9269, -0.463] |
| worst_segment_bitrate_kbps | 553.5 [546.4, 560.6] | 466.6 [455.2, 477.1] | 361.4 [348.4, 374] | 475 [463.6, 486.2] | 551.2 [543.7, 558.1] | 86.86 [77.55, 96.35] | 192.1 [179.6, 203.7] | 78.46 [68.46, 88.12] | 2.249 [-2.034, 6.389] |
| worst_switch_step_rungs (lower better) | 3.518 [3.425, 3.602] | 4.134 [4.058, 4.205] | 4.662 [4.587, 4.739] | 3.853 [3.767, 3.931] | 4.082 [4.011, 4.152] | 0.6167 [0.5533, 0.6775] | 1.145 [1.06, 1.225] | 0.335 [0.2741, 0.3967] | 0.565 [0.515, 0.6192] |
| redownload_bytes (lower better) | 2.668e+06 [2.515e+06, 2.826e+06] | 3.248e+06 [3.018e+06, 3.496e+06] | 3.398e+06 [3.164e+06, 3.646e+06] | 4.702e+06 [4.442e+06, 4.995e+06] | 2.594e+06 [2.423e+06, 2.784e+06] | 5.801e+05 [3.262e+05, 8.56e+05] | 7.298e+05 [4.75e+05, 1.01e+06] | 2.034e+06 [1.729e+06, 2.34e+06] | -7.405e+04 [-3.093e+05, 1.733e+05] |
| total_bytes (lower better) | 5.446e+07 [5.304e+07, 5.581e+07] | 5.399e+07 [5.269e+07, 5.527e+07] | 5.302e+07 [5.172e+07, 5.426e+07] | 5.663e+07 [5.543e+07, 5.782e+07] | 5.826e+07 [5.712e+07, 5.935e+07] | -4.685e+05 [-8.985e+05, -5.252e+04] | -1.437e+06 [-1.847e+06, -9.948e+05] | 2.169e+06 [1.751e+06, 2.663e+06] | 3.8e+06 [3.298e+06, 4.361e+06] |
| ssim_db_mean | 18.89 [18.79, 18.99] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.7 [18.59, 18.8] | 19.06 [18.96, 19.15] | 0.3328 [0.2966, 0.37] | 0.5121 [0.4661, 0.5611] | 0.1998 [0.1785, 0.2211] | -0.1644 [-0.1882, -0.1415] |
| ssim_db_abs_change (lower better) | 0.7293 [0.7233, 0.7357] | 0.8423 [0.8312, 0.8533] | 0.9491 [0.9324, 0.9656] | 0.7287 [0.7194, 0.7382] | 0.6748 [0.6658, 0.6845] | 0.113 [0.1027, 0.1235] | 0.2198 [0.202, 0.2377] | -0.0005542 [-0.008686, 0.007888] | -0.0545 [-0.06199, -0.04523] |
| puffer_objective | 17.97 [17.8, 18.12] | 17.44 [17.25, 17.61] | 17.22 [17.04, 17.4] | 16.85 [16.63, 17.05] | 15.52 [13.95, 16.57] | 0.5241 [0.4603, 0.5958] | 0.7405 [0.6663, 0.8244] | 1.114 [1.023, 1.213] | 2.444 [1.5, 3.973] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.4698 [0.2865, 0.7497] | 1.473 [1.155, 1.694] | 1.01 [0.8405, 1.149] | 8.056 [7.379, 8.953] | 12.91 [12.1, 14.03] | 1.003 (ub 1.198) | 0.5398 (ub 0.6953) | 7.587 (ub 8.384) | 12.44 (ub 13.32) |
| stall_duration_s_p99 | 9.36 [7.058, 32.19] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 19.6 [15.5, 33.61] | 40.58 [27.35, 60.84] | 0.7061 (ub 3.16) | -2.778 (ub -0.7059) | 10.24 (ub 16.03) | 31.22 (ub 44.9) |
| stall_duration_s_max | 55.05 [41.32, 55.05] | 76.68 [39.47, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 1857 [133.5, 1857] | 21.62 (ub 35.13) | 19.39 (ub 32.9) | 30.38 (ub 43.88) | 1802 (ub 1813) |
| startup_time_s_p90 | 1.102 [1.016, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.018, 1.226] | 1.102 [1.016, 1.226] | 1.102 [1.016, 1.226] | 0 (ub 0.004155) | 0 (ub 0.004155) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.513, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.513, 10.51] | 6.082 [4.513, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 5)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 92 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 0 cells of EXCLUDED_CELLS are outside the family, descriptive only; audit R3 A1).
- pooled / delivered_bitrate_kbps / fugu: ML advantage -216.7, p 1.1e-60, Holm 9.7e-59
- pooled / vmaf_p5 / fugu: ML advantage -0.6964, p 2.5e-09, Holm 2.2e-07
- pooled / total_bytes / dashjs_bola: ML advantage -1.437e+06, p 2e-11, Holm 1.7e-09
- pooled / ssim_db_mean / fugu: ML advantage -0.1644, p 7.9e-45, Holm 7.2e-43
- pooled / ssim_db_abs_change / fugu: ML advantage -0.0545, p 6.1e-37, Holm 5.5e-35
(uncorrected one-sided 0.05 cells, descriptive: 8 of 92)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 269.1 [236.7, 302.1], p 0.000999 | 347.3 [312.7, 387.8], p 0.000999 | 481.3 [456, 508.4], p 0.000999 | 450.6 [306.6, 679.7], p 0.000999 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 421.9 [377.6, 465.6], p 0.000999 | 549.1 [501.7, 601.8], p 0.000999 | 949.7 [911.7, 991.7], p 0.000999 | 977.1 [822.7, 1220], p 0.000999 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 278.8 [244.5, 316.7], p 0.000999 | 346.9 [309.2, 389.8], p 0.000999 | 618.6 [584.1, 656.8], p 0.000999 | 849.8 [566.3, 1304], p 0.000999 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 221.6 [193.9, 250.2], p 0.000999 | 284 [254.3, 318.7], p 0.000999 | 398 [375.4, 422.2], p 0.000999 | 395.6 [252.2, 623.6], p 0.000999 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
