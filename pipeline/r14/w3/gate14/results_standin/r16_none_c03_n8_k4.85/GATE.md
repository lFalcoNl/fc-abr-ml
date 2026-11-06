# R16 SEL descriptive (r16_none_c03_n8_k4.85): FAIL

Candidate r16_none_c03_n8_k4.85. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 5.41. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 498.2 | 23.19 | True |
| dashjs_throughput:rebuffer_ratio | 0.002171 | 5.98 | True |
| dashjs_throughput:vmaf_mean | 3.336 | 20.64 | True |
| dashjs_bola:yin_qoe_bitrate | 576.4 | 23.31 | True |
| dashjs_bola:vmaf_mean | 5.015 | 25.39 | True |
| robustmpc:yin_qoe_bitrate | 715.8 | 39.85 | True |
| robustmpc:rebuffer_ratio | 0.01685 | 19.69 | True |
| robustmpc:vmaf_mean | 2.405 | 23.57 | True |
| fugu:yin_qoe_bitrate | 718.5 | 5.41 | True |
| fugu:rebuffer_ratio | 0.03518 | 21.17 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0006688 | 1.80 | - |
| (fugu:vmaf_mean, descriptive) | 0.379 | 6.02 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- total_bytes vs dashjs_throughput: ML advantage -9.886e+05, 95% CI [-1.357e+06, -6.403e+05]
- total_bytes vs dashjs_bola: ML advantage -1.957e+06, 95% CI [-2.349e+06, -1.593e+06]
- ssim_db_abs_change vs fugu: ML advantage -0.02904, 95% CI [-0.03722, -0.0205]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.41 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4185 | 3687 | 498.2 | [456.7, 540.9] | 21.48 | 23.19 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004192 | 0.006363 | 0.002171 | [0.00146, 0.002878] | 0.0003629 | 5.982 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.79 | 90.46 | 3.336 | [3.028, 3.658] | 0.1616 | 20.64 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4185 | 3609 | 576.4 | [527.8, 624.9] | 24.73 | 23.31 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.79 | 88.78 | 5.015 | [4.636, 5.405] | 0.1975 | 25.39 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4185 | 3469 | 715.8 | [680.1, 751] | 17.96 | 39.85 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004192 | 0.02104 | 0.01685 | [0.01517, 0.01856] | 0.0008557 | 19.69 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.79 | 91.39 | 2.405 | [2.206, 2.607] | 0.102 | 23.57 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4185 | 3467 | 718.5 | [515.2, 1023] | 132.9 | 5.407 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004192 | 0.03937 | 0.03518 | [0.03198, 0.03852] | 0.001662 | 21.17 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004192 | 0.004861 | 0.0006688 | [-8.445e-05, 0.001366] | 0.0003709 | 1.803 | 0.04110 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.79 | 93.42 | 0.379 | [0.2489, 0.4949] | 0.063 | 6.016 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 498.2 [456.7, 540.9] | 138.1 [93.75, 189.2] | 858.2 [801.9, 915.1] | n/a | 13.51 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002171 [0.00146, 0.002878] | 0.0001687 [7.129e-05, 0.0002902] | 0.004173 [0.00274, 0.005575] | n/a | 7.815 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.336 [3.028, 3.658] | 0.5467 [0.2644, 0.9099] | 6.125 [5.674, 6.571] | n/a | 3.336 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 576.4 [527.8, 624.9] | 155 [105.6, 211.2] | 997.8 [934, 1064] | n/a | 15.97 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 5.015 [4.636, 5.405] | 0.7816 [0.4742, 1.164] | 9.247 [8.764, 9.738] | n/a | 5.015 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 715.8 [680.1, 751] | 337.6 [308.9, 367.7] | 1094 [1046, 1142] | n/a | 20.63 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01685 [0.01517, 0.01856] | 0.001182 [0.0006001, 0.001883] | 0.03251 [0.0297, 0.03534] | n/a | 60.65 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.405 [2.206, 2.607] | 0.2658 [0.2116, 0.3285] | 4.545 [4.232, 4.864] | n/a | 2.405 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 718.5 [515.2, 1023] | 162.9 [150.1, 175.8] | 1274 [870.3, 1858] | n/a | 20.73 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03518 [0.03198, 0.03852] | 0.001085 [0.0005527, 0.001719] | 0.06927 [0.06442, 0.07459] | n/a | 126.6 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 138.1 [93.75, 189.2] | 0.0001687 [7.129e-05, 0.0002902] | 0.5467 [0.2644, 0.9099] | 155 [105.6, 211.2] | 0.7816 [0.4742, 1.164] | 337.6 [308.9, 367.7] | 0.001182 [0.0006001, 0.001883] | 0.2658 [0.2116, 0.3285] | 162.9 [150.1, 175.8] | 0.001085 [0.0005527, 0.001719] |
| slow | 600 | 858.2 [801.9, 915.1] | 0.004173 [0.00274, 0.005575] | 6.125 [5.674, 6.571] | 997.8 [934, 1064] | 9.247 [8.764, 9.738] | 1094 [1046, 1142] | 0.03251 [0.0297, 0.03534] | 4.545 [4.232, 4.864] | 1274 [870.3, 1858] | 0.06927 [0.06442, 0.07459] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4185 [4078, 4294] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 498.2 [456.7, 540.9] | 576.4 [527.8, 624.9] | 715.8 [680.1, 751] | 718.5 [515.2, 1023] |
| rebuffer_ratio (lower better) | 0.004192 [0.002883, 0.005732] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002171 [0.00146, 0.002878] | 0.0006688 [-8.445e-05, 0.001366] | 0.01685 [0.01517, 0.01856] | 0.03518 [0.03198, 0.03852] |
| vmaf_mean | 93.79 [93.36, 94.21] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 3.336 [3.028, 3.658] | 5.015 [4.636, 5.405] | 2.405 [2.206, 2.607] | 0.379 [0.2489, 0.4949] |
| p1203_o46 | 4.116 [4.079, 4.152] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3579 [0.3297, 0.3863] | 0.4343 [0.4004, 0.4689] | 0.492 [0.4601, 0.5234] | 0.5679 [0.5294, 0.6068] |
| stall_count (lower better) | 0.4383 [0.3142, 0.5867] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.3983 [0.3242, 0.4717] | 0.225 [0.1592, 0.2883] | 1.229 [1.116, 1.344] | 3.267 [3.036, 3.498] |
| stall_duration_s (lower better) | 0.5084 [0.3287, 0.7236] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2311 [0.1463, 0.3159] | 0.06186 [-0.03425, 0.1496] | 1.838 [1.644, 2.037] | 7.249 [3.867, 12.34] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4395 [4296, 4495] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 446.3 [409, 485.1] | 510.9 [469, 553.9] | 419.2 [393, 445.5] | 58.93 [41.86, 75.73] |
| switch_count (lower better) | 5.143 [4.857, 5.428] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 0.9125 [0.6625, 1.161] | 2.533 [2.199, 2.873] | 7.313 [7.003, 7.622] | 7.991 [7.644, 8.338] |
| switch_magnitude_rungs (lower better) | 8.473 [8.178, 8.775] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 3.184 [2.764, 3.612] | 6.957 [6.291, 7.633] | 8.797 [8.4, 9.192] | 9.673 [9.171, 10.2] |
| switch_magnitude_kbps (lower better) | 8207 [7912, 8502] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 2070 [1716, 2426] | 3296 [2882, 3717] | 9004 [8580, 9433] | 1.107e+04 [1.051e+04, 1.165e+04] |
| yin_qoe_vmaf | 89.37 [88.41, 90.24] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.689 [4.267, 5.132] | 7.333 [6.766, 7.912] | 6.86 [6.34, 7.391] | 15.25 [8.518, 25.36] |
| worst_stall_s (lower better) | 0.2075 [0.1597, 0.2622] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.1748 [0.1231, 0.2289] | 0.09354 [0.04147, 0.1429] | 1.119 [0.9876, 1.263] | 1.661 [1.355, 2.053] |
| worst_segment_vmaf | 63.73 [63.13, 64.29] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.17 [6.364, 7.959] | 19.6 [18.37, 20.81] | 5.692 [5.027, 6.366] | 0.3961 [0.1479, 0.6409] |
| vmaf_p5 | 86.54 [85.7, 87.37] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 7.786 [6.989, 8.613] | 17.79 [16.6, 18.97] | 6.262 [5.624, 6.903] | -0.1857 [-0.4658, 0.08707] |
| worst_segment_bitrate_kbps | 559.4 [552.5, 566.2] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 92.81 [83.48, 102.2] | 198 [185.5, 210.7] | 90.72 [81.29, 100.2] | 9.679 [6.379, 13.15] |
| worst_switch_step_rungs (lower better) | 3.639 [3.558, 3.721] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.495 [0.44, 0.5525] | 1.023 [0.9416, 1.106] | 0.2042 [0.1492, 0.2583] | 0.4608 [0.415, 0.5067] |
| redownload_bytes (lower better) | 2.523e+04 [1.903e+04, 3.197e+04] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 3.223e+06 [2.985e+06, 3.464e+06] | 3.373e+06 [3.126e+06, 3.617e+06] | 4.397e+06 [4.141e+06, 4.655e+06] | 2.392e+06 [2.225e+06, 2.559e+06] |
| total_bytes (lower better) | 5.498e+07 [5.374e+07, 5.622e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | -9.886e+05 [-1.357e+06, -6.403e+05] | -1.957e+06 [-2.349e+06, -1.593e+06] | 5.001e+05 [2.301e+05, 7.631e+05] | 2.892e+06 [2.595e+06, 3.193e+06] |
| ssim_db_mean | 19.13 [19.03, 19.22] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.5638 [0.5193, 0.611] | 0.7431 [0.6884, 0.8001] | 0.4772 [0.4486, 0.5058] | 0.07629 [0.05715, 0.0945] |
| ssim_db_abs_change (lower better) | 0.7043 [0.6979, 0.7111] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.138 [0.1262, 0.15] | 0.2449 [0.2267, 0.2632] | 0.01345 [0.00518, 0.02181] | -0.02904 [-0.03722, -0.0205] |
| puffer_objective | 18.23 [18.08, 18.38] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.7915 [0.7245, 0.8606] | 1.008 [0.9253, 1.091] | 1.225 [1.13, 1.323] | 2.948 [1.599, 4.981] |
| ssim_db_switch_part (lower better) | 0.2038 [0.1981, 0.2097] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1115 [0.09976, 0.1234] | 0.2381 [0.2181, 0.2583] | 0.1308 [0.1223, 0.1394] | 0.1252 [0.1148, 0.1361] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.498 [0.2672, 0.6959] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 0.975 (ub 1.21) | 0.5116 (ub 0.7067) | 6.145 (ub 6.893) | 11.23 (ub 11.9) |
| stall_duration_s_p99 | 9.527 [5.137, 31.56] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 0.5393 (ub 3.593) | -2.945 (ub 0.4646) | 8.761 (ub 13.22) | 25.27 (ub 41.28) |
| stall_duration_s_max | 59.4 [36.96, 59.4] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 17.28 (ub 17.28) | 15.05 (ub 15.05) | 26.04 (ub 26.04) | 2122 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / total_bytes / dashjs_throughput: ML advantage -9.886e+05, p 3.3e-08, Holm 2.6e-06
- pooled / total_bytes / dashjs_bola: ML advantage -1.957e+06, p 1.7e-24, Holm 1.4e-22
(uncorrected one-sided 0.05 cells, descriptive: 4 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 1 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 498.2 [456.7, 540.9], p 0.0001 | 576.4 [527.8, 624.9], p 0.0001 | 715.8 [680.1, 751], p 0.0001 | 718.5 [515.2, 1023], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 581 [530.5, 632.6], p 0.0001 | 708.2 [647, 768.2], p 0.0001 | 1076 [1029, 1124], p 0.0001 | 1161 [947.3, 1472], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 509.7 [466, 554.8], p 0.0001 | 577.8 [526.9, 628.9], p 0.0001 | 826 [782.6, 869.4], p 0.0001 | 1153 [748.2, 1761], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 421.9 [386, 459.1], p 0.0001 | 484.2 [442.3, 526.3], p 0.0001 | 600.7 [569.3, 632.2], p 0.0001 | 637.4 [434.1, 942], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
