# R14 dev-holdout gate: PASS  (STAND-IN PLUMBING TEST, NOT A GATE RESULT)

Candidate r15ref_f100_l40_j2. 1200 windows, 1200 recordings, B=2000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.46. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 275.1 | 15.21 | True |
| dashjs_throughput:rebuffer_ratio | 0.001489 | 3.46 | True |
| dashjs_throughput:vmaf_mean | 2.545 | 17.76 | True |
| dashjs_bola:yin_qoe_bitrate | 353.3 | 17.55 | True |
| dashjs_bola:vmaf_mean | 4.224 | 23.69 | True |
| robustmpc:yin_qoe_bitrate | 492.7 | 32.52 | True |
| robustmpc:rebuffer_ratio | 0.01617 | 18.54 | True |
| robustmpc:vmaf_mean | 1.614 | 18.60 | True |
| fugu:yin_qoe_bitrate | 495.4 | 3.66 | True |
| fugu:rebuffer_ratio | 0.0345 | 20.45 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | -1.299e-05 | -0.03 | - |
| (fugu:vmaf_mean, descriptive) | -0.412 | -5.74 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -199.8, 95% CI [-229.4, -171.3]
- vmaf_p5 vs fugu: ML advantage -0.344, 95% CI [-0.5806, -0.09554]
- ssim_db_mean vs fugu: ML advantage -0.1436, 95% CI [-0.1694, -0.1191]
- ssim_db_abs_change vs robustmpc: ML advantage -0.01374, 95% CI [-0.02144, -0.006203]
- ssim_db_abs_change vs fugu: ML advantage -0.05622, 95% CI [-0.06407, -0.04757]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.63 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=2000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3962 | 3687 | 275.1 | [238.9, 311] | 18.09 | 15.21 | 0.00050 | 0.00500 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004874 | 0.006363 | 0.001489 | [0.0006326, 0.002305] | 0.0004304 | 3.459 | 0.00100 | 0.00500 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93 | 90.46 | 2.545 | [2.271, 2.831] | 0.1433 | 17.76 | 0.00050 | 0.00500 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3962 | 3609 | 353.3 | [313.9, 394] | 20.13 | 17.55 | 0.00050 | 0.00500 | yes |
| dashjs_bola | vmaf_mean | superiority | 93 | 88.78 | 4.224 | [3.873, 4.57] | 0.1783 | 23.69 | 0.00050 | 0.00500 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3962 | 3469 | 492.7 | [463.5, 523] | 15.15 | 32.52 | 0.00050 | 0.00500 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004874 | 0.02104 | 0.01617 | [0.01447, 0.01789] | 0.0008719 | 18.54 | 0.00050 | 0.00500 | yes |
| robustmpc | vmaf_mean | superiority | 93 | 91.39 | 1.614 | [1.445, 1.786] | 0.0868 | 18.6 | 0.00050 | 0.00500 | yes |
| fugu | yin_qoe_bitrate | superiority | 3962 | 3467 | 495.4 | [290.2, 820.2] | 135.5 | 3.657 | 0.00050 | 0.00500 | yes |
| fugu | rebuffer_ratio | superiority | 0.004874 | 0.03937 | 0.0345 | [0.03133, 0.03807] | 0.001687 | 20.45 | 0.00050 | 0.00500 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004874 | 0.004861 | -1.299e-05 | [-0.0008412, 0.0007986] | 0.0004287 | -0.0303 | 0.49325 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93 | 93.42 | -0.412 | [-0.5639, -0.282] | 0.07178 | -5.739 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 275.1 [238.9, 311] | 81.04 [40.02, 129.9] | 469.2 [418.2, 520.5] | n/a | 7.462 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001489 [0.0006326, 0.002305] | 0.000162 [5.78e-05, 0.0002855] | 0.002816 [0.001051, 0.004469] | n/a | 5.36 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.545 [2.271, 2.831] | 0.4948 [0.213, 0.8492] | 4.594 [4.18, 4.996] | n/a | 2.545 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 353.3 [313.9, 394] | 97.89 [54.04, 149.2] | 608.7 [550, 666.7] | n/a | 9.79 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.224 [3.873, 4.57] | 0.7297 [0.4361, 1.112] | 7.717 [7.24, 8.165] | n/a | 4.224 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 492.7 [463.5, 523] | 280.5 [253.1, 308.8] | 705 [657.4, 750.9] | n/a | 14.2 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01617 [0.01447, 0.01789] | 0.001175 [0.0006187, 0.001862] | 0.03116 [0.02819, 0.03398] | n/a | 58.2 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.614 [1.445, 1.786] | 0.214 [0.1589, 0.2735] | 3.015 [2.719, 3.307] | n/a | 1.614 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 495.4 [290.2, 820.2] | 105.8 [77.71, 131.7] | 885.1 [481.6, 1503] | n/a | 14.29 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.0345 [0.03133, 0.03807] | 0.001078 [0.0005593, 0.001711] | 0.06791 [0.06287, 0.07315] | n/a | 124.2 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 81.04 [40.02, 129.9] | 0.000162 [5.78e-05, 0.0002855] | 0.4948 [0.213, 0.8492] | 97.89 [54.04, 149.2] | 0.7297 [0.4361, 1.112] | 280.5 [253.1, 308.8] | 0.001175 [0.0006187, 0.001862] | 0.214 [0.1589, 0.2735] | 105.8 [77.71, 131.7] | 0.001078 [0.0005593, 0.001711] |
| slow | 600 | 469.2 [418.2, 520.5] | 0.002816 [0.001051, 0.004469] | 4.594 [4.18, 4.996] | 608.7 [550, 666.7] | 7.717 [7.24, 8.165] | 705 [657.4, 750.9] | 0.03116 [0.02819, 0.03398] | 3.015 [2.719, 3.307] | 885.1 [481.6, 1503] | 0.06791 [0.06287, 0.07315] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3962 [3850, 4077] | 3687 [3565, 3811] | 3609 [3484, 3735] | 3469 [3347, 3592] | 3467 [3107, 3731] | 275.1 [238.9, 311] | 353.3 [313.9, 394] | 492.7 [463.5, 523] | 495.4 [290.2, 820.2] |
| rebuffer_ratio (lower better) | 0.004874 [0.003399, 0.006556] | 0.006363 [0.004937, 0.00804] | 0.004861 [0.003597, 0.006396] | 0.02104 [0.01882, 0.02338] | 0.03937 [0.03549, 0.04381] | 0.001489 [0.0006326, 0.002305] | -1.299e-05 [-0.0008412, 0.0007986] | 0.01617 [0.01447, 0.01789] | 0.0345 [0.03133, 0.03807] |
| vmaf_mean | 93 [92.5, 93.49] | 90.46 [89.81, 91.12] | 88.78 [88.12, 89.46] | 91.39 [90.81, 91.96] | 93.42 [92.99, 93.84] | 2.545 [2.271, 2.831] | 4.224 [3.873, 4.57] | 1.614 [1.445, 1.786] | -0.412 [-0.5639, -0.282] |
| p1203_o46 | 4.057 [4.016, 4.096] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.677] | 3.548 [3.489, 3.606] | 0.2991 [0.2742, 0.3239] | 0.3755 [0.3449, 0.4067] | 0.4332 [0.4051, 0.4607] | 0.5091 [0.473, 0.5443] |
| stall_count (lower better) | 0.4483 [0.3217, 0.6017] | 0.8367 [0.7025, 0.9933] | 0.6633 [0.5433, 0.8175] | 1.667 [1.512, 1.84] | 3.705 [3.423, 3.999] | 0.3883 [0.3133, 0.4583] | 0.215 [0.1533, 0.2758] | 1.219 [1.106, 1.334] | 3.257 [3.025, 3.49] |
| stall_duration_s (lower better) | 0.5968 [0.3905, 0.8407] | 0.7395 [0.5376, 0.9875] | 0.5702 [0.3878, 0.799] | 2.346 [2.068, 2.661] | 7.758 [4.259, 13.3] | 0.1426 [0.04169, 0.2387] | -0.02661 [-0.1348, 0.07634] | 1.749 [1.556, 1.95] | 7.161 [3.75, 12.6] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.676] | 0.5464 [0.4893, 0.6128] | 0.5464 [0.4893, 0.6128] | 0.5852 [0.5113, 0.676] | 0.5852 [0.5113, 0.676] | -0.03876 [-0.07467, -0.01077] | -0.03876 [-0.07467, -0.01077] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4137 [4029, 4244] | 3949 [3835, 4063] | 3884 [3769, 4001] | 3976 [3866, 4086] | 4336 [4236, 4437] | 187.6 [155.8, 219.7] | 252.1 [218.4, 287.4] | 160.4 [136.2, 186.3] | -199.8 [-229.4, -171.3] |
| switch_count (lower better) | 3.642 [3.419, 3.871] | 6.056 [5.731, 6.365] | 7.677 [7.238, 8.109] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.63] | 2.414 [2.147, 2.684] | 4.035 [3.681, 4.391] | 8.815 [8.482, 9.176] | 9.492 [9.074, 9.922] |
| switch_magnitude_rungs (lower better) | 6.814 [6.538, 7.088] | 11.66 [11.13, 12.14] | 15.43 [14.66, 16.2] | 17.27 [16.81, 17.74] | 18.15 [17.52, 18.78] | 4.843 [4.392, 5.309] | 8.617 [7.904, 9.323] | 10.46 [10.03, 10.91] | 11.33 [10.74, 11.96] |
| switch_magnitude_kbps (lower better) | 6284 [6017, 6543] | 1.028e+04 [9804, 1.074e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.673e+04, 1.772e+04] | 1.928e+04 [1.864e+04, 2e+04] | 3992 [3580, 4406] | 5218 [4728, 5708] | 1.093e+04 [1.047e+04, 1.141e+04] | 1.299e+04 [1.235e+04, 1.372e+04] |
| yin_qoe_vmaf | 88.34 [87.32, 89.33] | 84.68 [83.58, 85.76] | 82.03 [80.95, 83.15] | 82.51 [81.29, 83.73] | 74.12 [62.73, 81.43] | 3.665 [3.253, 4.084] | 6.31 [5.775, 6.85] | 5.837 [5.34, 6.325] | 14.22 [7.47, 24.97] |
| worst_stall_s (lower better) | 0.2729 [0.2091, 0.3383] | 0.3823 [0.3216, 0.4449] | 0.301 [0.2527, 0.3532] | 1.326 [1.175, 1.49] | 1.868 [1.545, 2.287] | 0.1094 [0.04744, 0.1722] | 0.02807 [-0.02855, 0.08485] | 1.053 [0.9212, 1.193] | 1.596 [1.292, 1.995] |
| worst_segment_vmaf | 63.41 [62.79, 63.98] | 56.56 [55.53, 57.54] | 44.13 [42.9, 45.41] | 58.04 [57.14, 58.91] | 63.33 [62.73, 63.92] | 6.847 [6.082, 7.649] | 19.28 [18.08, 20.41] | 5.369 [4.703, 6.024] | 0.07282 [-0.1694, 0.3063] |
| vmaf_p5 | 86.38 [85.52, 87.2] | 78.75 [77.47, 80] | 68.74 [67.19, 70.35] | 80.27 [79.1, 81.45] | 86.72 [85.84, 87.57] | 7.628 [6.867, 8.449] | 17.63 [16.49, 18.7] | 6.104 [5.486, 6.739] | -0.344 [-0.5806, -0.09554] |
| worst_segment_bitrate_kbps | 557 [550.1, 563.7] | 466.6 [455.2, 478] | 361.4 [348.6, 374.3] | 468.7 [456.4, 480.2] | 549.7 [542.2, 557.3] | 90.41 [81.28, 100] | 195.7 [183.1, 207.9] | 88.33 [78.64, 97.79] | 7.284 [3.897, 10.75] |
| worst_switch_step_rungs (lower better) | 3.521 [3.437, 3.604] | 4.134 [4.058, 4.206] | 4.662 [4.587, 4.737] | 3.843 [3.757, 3.92] | 4.1 [4.028, 4.167] | 0.6133 [0.5517, 0.6717] | 1.142 [1.05, 1.228] | 0.3225 [0.2633, 0.3817] | 0.5792 [0.5275, 0.6317] |
| redownload_bytes (lower better) | 8.034e+05 [7.107e+05, 8.958e+05] | 3.248e+06 [3.011e+06, 3.496e+06] | 3.398e+06 [3.162e+06, 3.642e+06] | 4.422e+06 [4.174e+06, 4.698e+06] | 2.418e+06 [2.252e+06, 2.588e+06] | 2.445e+06 [2.216e+06, 2.674e+06] | 2.595e+06 [2.373e+06, 2.819e+06] | 3.618e+06 [3.392e+06, 3.87e+06] | 1.614e+06 [1.448e+06, 1.781e+06] |
| total_bytes (lower better) | 5.262e+07 [5.132e+07, 5.394e+07] | 5.399e+07 [5.269e+07, 5.524e+07] | 5.302e+07 [5.172e+07, 5.428e+07] | 5.548e+07 [5.422e+07, 5.674e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 1.375e+06 [9.249e+05, 1.815e+06] | 4.065e+05 [-2.658e+04, 8.343e+05] | 2.864e+06 [2.455e+06, 3.3e+06] | 5.255e+06 [4.778e+06, 5.777e+06] |
| ssim_db_mean | 18.91 [18.8, 19.01] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.3439 [0.3052, 0.3844] | 0.5232 [0.4745, 0.5719] | 0.2573 [0.2309, 0.2842] | -0.1436 [-0.1694, -0.1191] |
| ssim_db_abs_change (lower better) | 0.7315 [0.7249, 0.7384] | 0.8423 [0.8303, 0.8533] | 0.9491 [0.9322, 0.9659] | 0.7177 [0.7083, 0.7268] | 0.6752 [0.6662, 0.6851] | 0.1108 [0.1003, 0.1211] | 0.2177 [0.2005, 0.235] | -0.01374 [-0.02144, -0.006203] | -0.05622 [-0.06407, -0.04757] |
| puffer_objective | 17.95 [17.79, 18.11] | 17.44 [17.26, 17.62] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.02, 16.71] | 0.5096 [0.4473, 0.5732] | 0.7259 [0.6513, 0.8014] | 0.9435 [0.8558, 1.032] | 2.666 [1.313, 4.831] |
| ssim_db_switch_part (lower better) | 0.2075 [0.2007, 0.2142] | 0.3153 [0.3025, 0.3269] | 0.4419 [0.4212, 0.4628] | 0.3346 [0.3254, 0.3438] | 0.329 [0.3173, 0.3411] | 0.1077 [0.09617, 0.1188] | 0.2344 [0.2148, 0.2534] | 0.1271 [0.1185, 0.1361] | 0.1214 [0.11, 0.1337] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.5108 [0.3078, 0.7497] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 0.9622 (ub 1.18) | 0.4988 (ub 0.6715) | 6.132 (ub 6.839) | 11.22 (ub 11.89) |
| stall_duration_s_p99 | 11.95 [7.214, 32.19] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -1.885 (ub 2.237) | -5.368 (ub -1.594) | 6.337 (ub 12.86) | 22.84 (ub 40.57) |
| stall_duration_s_max | 80.4 [41.08, 80.4] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | -3.717 (ub -0.1298) | -5.952 (ub -0.1298) | 5.037 (ub 5.037) | 2101 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 5 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 275.1 [238.9, 311], p 0.0005 | 353.3 [313.9, 394], p 0.0005 | 492.7 [463.5, 523], p 0.0005 | 495.4 [290.2, 820.2], p 0.0005 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 434.8 [388.7, 479.2], p 0.0005 | 562 [508.2, 615.5], p 0.0005 | 929.7 [889.4, 972.7], p 0.0005 | 1015 [801.6, 1348], p 0.0005 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 281.4 [244.4, 318.9], p 0.0005 | 349.4 [308.5, 392.1], p 0.0005 | 597.7 [561.1, 635], p 0.0005 | 925.1 [519.9, 1574], p 0.0005 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 224.6 [193.7, 256.1], p 0.0005 | 287 [253, 321.5], p 0.0005 | 403.5 [377.7, 430.4], p 0.0005 | 440.1 [234.9, 763.7], p 0.0005 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
