# R16 SEL descriptive (r16_none_c08_R14pick_f100): PASS

Candidate r16_none_c08_R14pick_f100. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.39. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 275.1 | 14.90 | True |
| dashjs_throughput:rebuffer_ratio | 0.001489 | 3.39 | True |
| dashjs_throughput:vmaf_mean | 2.545 | 17.53 | True |
| dashjs_bola:yin_qoe_bitrate | 353.3 | 17.14 | True |
| dashjs_bola:vmaf_mean | 4.224 | 23.31 | True |
| robustmpc:yin_qoe_bitrate | 492.7 | 32.44 | True |
| robustmpc:rebuffer_ratio | 0.01617 | 18.58 | True |
| robustmpc:vmaf_mean | 1.614 | 18.62 | True |
| fugu:yin_qoe_bitrate | 495.4 | 3.71 | True |
| fugu:rebuffer_ratio | 0.0345 | 20.63 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | -1.299e-05 | -0.03 | - |
| (fugu:vmaf_mean, descriptive) | -0.412 | -5.83 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -199.8, 95% CI [-229.1, -171.7]
- vmaf_p5 vs fugu: ML advantage -0.344, 95% CI [-0.59, -0.09848]
- ssim_db_mean vs fugu: ML advantage -0.1436, 95% CI [-0.1696, -0.1189]
- ssim_db_abs_change vs robustmpc: ML advantage -0.01374, 95% CI [-0.02144, -0.005931]
- ssim_db_abs_change vs fugu: ML advantage -0.05622, 95% CI [-0.06423, -0.04779]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.64 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3962 | 3687 | 275.1 | [238.8, 311.9] | 18.46 | 14.9 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004874 | 0.006363 | 0.001489 | [0.0006064, 0.002318] | 0.0004391 | 3.391 | 0.00050 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93 | 90.46 | 2.545 | [2.268, 2.837] | 0.1452 | 17.53 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3962 | 3609 | 353.3 | [313.1, 394.2] | 20.62 | 17.14 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93 | 88.78 | 4.224 | [3.873, 4.584] | 0.1812 | 23.31 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3962 | 3469 | 492.7 | [463.4, 523.3] | 15.19 | 32.44 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004874 | 0.02104 | 0.01617 | [0.01448, 0.01789] | 0.0008702 | 18.58 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93 | 91.39 | 1.614 | [1.445, 1.785] | 0.08671 | 18.62 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3962 | 3467 | 495.4 | [290.6, 803.6] | 133.4 | 3.713 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004874 | 0.03937 | 0.0345 | [0.03133, 0.0379] | 0.001672 | 20.63 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004874 | 0.004861 | -1.299e-05 | [-0.0008917, 0.0007892] | 0.0004331 | -0.02999 | 0.49535 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93 | 93.42 | -0.412 | [-0.5577, -0.2817] | 0.07062 | -5.833 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 275.1 [238.8, 311.9] | 81.04 [39.69, 129.8] | 469.2 [416.5, 522.1] | n/a | 7.462 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001489 [0.0006064, 0.002318] | 0.000162 [6.312e-05, 0.0002823] | 0.002816 [0.001031, 0.00447] | n/a | 5.36 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.545 [2.268, 2.837] | 0.4948 [0.2152, 0.8568] | 4.594 [4.181, 5.007] | n/a | 2.545 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 353.3 [313.1, 394.2] | 97.89 [53.05, 150.6] | 608.7 [550.5, 668.1] | n/a | 9.79 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.224 [3.873, 4.584] | 0.7297 [0.426, 1.107] | 7.717 [7.25, 8.19] | n/a | 4.224 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 492.7 [463.4, 523.3] | 280.5 [253.3, 308.9] | 705 [657.5, 751.4] | n/a | 14.2 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01617 [0.01448, 0.01789] | 0.001175 [0.0006066, 0.00185] | 0.03116 [0.02823, 0.03407] | n/a | 58.2 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.614 [1.445, 1.785] | 0.214 [0.1605, 0.2769] | 3.015 [2.727, 3.311] | n/a | 1.614 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 495.4 [290.6, 803.6] | 105.8 [76.78, 131.7] | 885.1 [478.1, 1473] | n/a | 14.29 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.0345 [0.03133, 0.0379] | 0.001078 [0.0005509, 0.001713] | 0.06791 [0.06288, 0.07338] | n/a | 124.2 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 81.04 [39.69, 129.8] | 0.000162 [6.312e-05, 0.0002823] | 0.4948 [0.2152, 0.8568] | 97.89 [53.05, 150.6] | 0.7297 [0.426, 1.107] | 280.5 [253.3, 308.9] | 0.001175 [0.0006066, 0.00185] | 0.214 [0.1605, 0.2769] | 105.8 [76.78, 131.7] | 0.001078 [0.0005509, 0.001713] |
| slow | 600 | 469.2 [416.5, 522.1] | 0.002816 [0.001031, 0.00447] | 4.594 [4.181, 5.007] | 608.7 [550.5, 668.1] | 7.717 [7.25, 8.19] | 705 [657.5, 751.4] | 0.03116 [0.02823, 0.03407] | 3.015 [2.727, 3.311] | 885.1 [478.1, 1473] | 0.06791 [0.06288, 0.07338] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3962 [3849, 4079] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 275.1 [238.8, 311.9] | 353.3 [313.1, 394.2] | 492.7 [463.4, 523.3] | 495.4 [290.6, 803.6] |
| rebuffer_ratio (lower better) | 0.004874 [0.00344, 0.006523] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.001489 [0.0006064, 0.002318] | -1.299e-05 [-0.0008917, 0.0007892] | 0.01617 [0.01448, 0.01789] | 0.0345 [0.03133, 0.0379] |
| vmaf_mean | 93 [92.51, 93.48] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.545 [2.268, 2.837] | 4.224 [3.873, 4.584] | 1.614 [1.445, 1.785] | -0.412 [-0.5577, -0.2817] |
| p1203_o46 | 4.057 [4.017, 4.096] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.2991 [0.2733, 0.3252] | 0.3755 [0.3438, 0.4071] | 0.4332 [0.4042, 0.4625] | 0.5091 [0.4729, 0.5459] |
| stall_count (lower better) | 0.4483 [0.3208, 0.6] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.3883 [0.315, 0.4592] | 0.215 [0.1525, 0.275] | 1.219 [1.104, 1.337] | 3.257 [3.025, 3.493] |
| stall_duration_s (lower better) | 0.5968 [0.3936, 0.8395] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.1426 [0.03385, 0.2404] | -0.02661 [-0.1403, 0.07324] | 1.749 [1.553, 1.952] | 7.161 [3.769, 12.26] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4137 [4029, 4247] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 187.6 [155.1, 220.6] | 252.1 [217.5, 287.6] | 160.4 [136.3, 185.3] | -199.8 [-229.1, -171.7] |
| switch_count (lower better) | 3.642 [3.421, 3.866] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 2.414 [2.146, 2.682] | 4.035 [3.673, 4.392] | 8.815 [8.464, 9.17] | 9.492 [9.063, 9.926] |
| switch_magnitude_rungs (lower better) | 6.814 [6.548, 7.084] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.843 [4.386, 5.316] | 8.617 [7.896, 9.34] | 10.46 [10, 10.91] | 11.33 [10.73, 11.96] |
| switch_magnitude_kbps (lower better) | 6284 [6028, 6545] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3992 [3578, 4408] | 5218 [4726, 5709] | 1.093e+04 [1.045e+04, 1.142e+04] | 1.299e+04 [1.231e+04, 1.369e+04] |
| yin_qoe_vmaf | 88.34 [87.3, 89.3] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 3.665 [3.246, 4.096] | 6.31 [5.771, 6.864] | 5.837 [5.346, 6.339] | 14.22 [7.487, 24.37] |
| worst_stall_s (lower better) | 0.2729 [0.2108, 0.3402] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.1094 [0.04701, 0.1714] | 0.02807 [-0.03234, 0.08574] | 1.053 [0.9234, 1.193] | 1.596 [1.293, 1.986] |
| worst_segment_vmaf | 63.41 [62.78, 64] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 6.847 [6.071, 7.647] | 19.28 [18.06, 20.51] | 5.369 [4.711, 6.033] | 0.07282 [-0.1795, 0.3166] |
| vmaf_p5 | 86.38 [85.53, 87.21] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 7.628 [6.845, 8.436] | 17.63 [16.47, 18.77] | 6.104 [5.487, 6.734] | -0.344 [-0.59, -0.09848] |
| worst_segment_bitrate_kbps | 557 [549.8, 564] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 90.41 [81.21, 99.84] | 195.7 [183.2, 208.2] | 88.33 [78.9, 97.69] | 7.284 [3.68, 10.85] |
| worst_switch_step_rungs (lower better) | 3.521 [3.434, 3.607] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.6133 [0.5533, 0.6733] | 1.142 [1.053, 1.228] | 0.3225 [0.2633, 0.3808] | 0.5792 [0.5275, 0.6317] |
| redownload_bytes (lower better) | 8.034e+05 [7.114e+05, 8.985e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.445e+06 [2.223e+06, 2.67e+06] | 2.595e+06 [2.368e+06, 2.816e+06] | 3.618e+06 [3.384e+06, 3.86e+06] | 1.614e+06 [1.446e+06, 1.783e+06] |
| total_bytes (lower better) | 5.262e+07 [5.129e+07, 5.396e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 1.375e+06 [9.264e+05, 1.823e+06] | 4.065e+05 [-4.427e+04, 8.392e+05] | 2.864e+06 [2.448e+06, 3.288e+06] | 5.255e+06 [4.772e+06, 5.749e+06] |
| ssim_db_mean | 18.91 [18.8, 19.01] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.3439 [0.3041, 0.3856] | 0.5232 [0.4739, 0.5736] | 0.2573 [0.2313, 0.2839] | -0.1436 [-0.1696, -0.1189] |
| ssim_db_abs_change (lower better) | 0.7315 [0.7248, 0.7383] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1108 [0.1003, 0.1218] | 0.2177 [0.2003, 0.2352] | -0.01374 [-0.02144, -0.005931] | -0.05622 [-0.06423, -0.04779] |
| puffer_objective | 17.95 [17.78, 18.11] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.5096 [0.4433, 0.5744] | 0.7259 [0.6501, 0.8024] | 0.9435 [0.8565, 1.034] | 2.666 [1.314, 4.707] |
| ssim_db_switch_part (lower better) | 0.2075 [0.2009, 0.2142] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1077 [0.09623, 0.1194] | 0.2344 [0.2147, 0.2542] | 0.1271 [0.1183, 0.1361] | 0.1214 [0.1101, 0.1333] |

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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 275.1 [238.8, 311.9], p 0.0001 | 353.3 [313.1, 394.2], p 0.0001 | 492.7 [463.4, 523.3], p 0.0001 | 495.4 [290.6, 803.6], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 434.8 [389.3, 481.5], p 0.0001 | 562 [508.1, 616.6], p 0.0001 | 929.7 [888, 972.8], p 0.0001 | 1015 [800.2, 1330], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 281.4 [243.3, 320.2], p 0.0001 | 349.4 [306.7, 392.6], p 0.0001 | 597.7 [561.4, 636.1], p 0.0001 | 925.1 [518.5, 1538], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 224.6 [193.4, 256.4], p 0.0001 | 287 [252.5, 322], p 0.0001 | 403.5 [377.7, 430.5], p 0.0001 | 440.1 [235.5, 748.2], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
