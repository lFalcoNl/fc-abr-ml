# R16 SEL descriptive (r16_final_c01_R15_n3cb3): PASS

Candidate r16_final_c01_R15_n3cb3. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.87. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 371.1 | 18.75 | True |
| dashjs_throughput:rebuffer_ratio | 0.003436 | 9.40 | True |
| dashjs_throughput:vmaf_mean | 3.03 | 18.87 | True |
| dashjs_bola:yin_qoe_bitrate | 456.6 | 20.22 | True |
| dashjs_bola:vmaf_mean | 4.865 | 24.41 | True |
| robustmpc:yin_qoe_bitrate | 578.2 | 34.57 | True |
| robustmpc:rebuffer_ratio | 0.01803 | 22.47 | True |
| robustmpc:vmaf_mean | 2.058 | 21.05 | True |
| fugu:yin_qoe_bitrate | 610.3 | 4.87 | True |
| fugu:rebuffer_ratio | 0.0373 | 21.35 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.002115 | 6.03 | - |
| (fugu:vmaf_mean, descriptive) | -0.01865 | -0.29 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -119.6, 95% CI [-142.5, -97.36]
- vmaf_p5 vs fugu: ML advantage -1.377, 95% CI [-1.711, -1.05]
- ssim_db_mean vs fugu: ML advantage -0.0767, 95% CI [-0.09943, -0.05466]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4032 | 3661 | 371.1 | [332.9, 410] | 19.8 | 18.75 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.00384 | 0.007276 | 0.003436 | [0.002715, 0.004125] | 0.0003656 | 9.397 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.4 | 90.37 | 3.03 | [2.729, 3.356] | 0.1606 | 18.87 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4032 | 3576 | 456.6 | [413, 501.6] | 22.58 | 20.22 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.4 | 88.53 | 4.865 | [4.479, 5.261] | 0.1993 | 24.41 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4032 | 3454 | 578.2 | [545.4, 611.6] | 16.73 | 34.57 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.00384 | 0.02187 | 0.01803 | [0.01647, 0.01962] | 0.0008023 | 22.47 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.4 | 91.34 | 2.058 | [1.868, 2.251] | 0.09777 | 21.05 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4032 | 3422 | 610.3 | [402.4, 884.8] | 125.3 | 4.87 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.00384 | 0.04114 | 0.0373 | [0.03395, 0.04084] | 0.001747 | 21.35 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.00384 | 0.005955 | 0.002115 | [0.001412, 0.002781] | 0.0003507 | 6.031 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.4 | 93.42 | -0.01865 | [-0.15, 0.102] | 0.06503 | -0.2867 | 0.60124 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 371.1 [332.9, 410] | 37.39 [-3.655, 84.66] | 704.9 [654.2, 757.9] | n/a | 10.14 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.003436 [0.002715, 0.004125] | 0.0003384 [0.0001875, 0.0005182] | 0.006534 [0.005128, 0.007889] | n/a | 12.37 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.03 [2.729, 3.356] | 0.3189 [0.05207, 0.6639] | 5.742 [5.284, 6.209] | n/a | 3.03 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 456.6 [413, 501.6] | 76.46 [30.14, 128.7] | 836.7 [779, 896.5] | n/a | 12.77 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.865 [4.479, 5.261] | 0.689 [0.3752, 1.075] | 9.04 [8.537, 9.559] | n/a | 4.865 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 578.2 [545.4, 611.6] | 236.5 [207.5, 267.1] | 920 [876.3, 963.9] | n/a | 16.74 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01803 [0.01647, 0.01962] | 0.001035 [0.0006394, 0.001485] | 0.03502 [0.03259, 0.03748] | n/a | 64.9 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.058 [1.868, 2.251] | 0.09 [0.02213, 0.1659] | 4.026 [3.731, 4.325] | n/a | 2.058 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 610.3 [402.4, 884.8] | 62.47 [45.19, 79.09] | 1158 [743.5, 1691] | n/a | 17.84 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.0373 [0.03395, 0.04084] | 0.001479 [0.0009343, 0.002111] | 0.07312 [0.06801, 0.07875] | n/a | 134.3 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 37.39 [-3.655, 84.66] | 0.0003384 [0.0001875, 0.0005182] | 0.3189 [0.05207, 0.6639] | 76.46 [30.14, 128.7] | 0.689 [0.3752, 1.075] | 236.5 [207.5, 267.1] | 0.001035 [0.0006394, 0.001485] | 0.09 [0.02213, 0.1659] | 62.47 [45.19, 79.09] | 0.001479 [0.0009343, 0.002111] |
| slow | 600 | 704.9 [654.2, 757.9] | 0.006534 [0.005128, 0.007889] | 5.742 [5.284, 6.209] | 836.7 [779, 896.5] | 9.04 [8.537, 9.559] | 920 [876.3, 963.9] | 0.03502 [0.03259, 0.03748] | 4.026 [3.731, 4.325] | 1158 [743.5, 1691] | 0.07312 [0.06801, 0.07875] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4032 [3926, 4140] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 371.1 [332.9, 410] | 456.6 [413, 501.6] | 578.2 [545.4, 611.6] | 610.3 [402.4, 884.8] |
| rebuffer_ratio (lower better) | 0.00384 [0.002506, 0.005385] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.003436 [0.002715, 0.004125] | 0.002115 [0.001412, 0.002781] | 0.01803 [0.01647, 0.01962] | 0.0373 [0.03395, 0.04084] |
| vmaf_mean | 93.4 [92.96, 93.82] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 3.03 [2.729, 3.356] | 4.865 [4.479, 5.261] | 2.058 [1.868, 2.251] | -0.01865 [-0.15, 0.102] |
| p1203_o46 | 4.102 [4.065, 4.137] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.3754 [0.3469, 0.4039] | 0.4459 [0.4125, 0.4791] | 0.4985 [0.467, 0.5301] | 0.5879 [0.5489, 0.627] |
| stall_count (lower better) | 0.3742 [0.2508, 0.5238] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.605 [0.525, 0.6833] | 0.4142 [0.3504, 0.4746] | 1.458 [1.342, 1.573] | 3.576 [3.334, 3.818] |
| stall_duration_s (lower better) | 0.4781 [0.2914, 0.6987] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.3549 [0.267, 0.4371] | 0.2074 [0.1186, 0.2881] | 1.95 [1.772, 2.131] | 7.838 [4.362, 12.5] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4210 [4110, 4310] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 277.1 [243, 312.2] | 347.4 [310.4, 385.7] | 242.5 [218.9, 266.4] | -119.6 [-142.5, -97.36] |
| switch_count (lower better) | 4.413 [4.197, 4.636] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 1.75 [1.494, 2] | 3.41 [3.041, 3.768] | 8.191 [7.86, 8.527] | 8.676 [8.288, 9.057] |
| switch_magnitude_rungs (lower better) | 6.983 [6.78, 7.194] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 4.768 [4.33, 5.208] | 8.478 [7.759, 9.178] | 10.43 [10.01, 10.85] | 11.2 [10.63, 11.77] |
| switch_magnitude_kbps (lower better) | 6469 [6297, 6641] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 3856 [3464, 4254] | 5103 [4626, 5583] | 1.07e+04 [1.026e+04, 1.114e+04] | 1.287e+04 [1.223e+04, 1.352e+04] |
| yin_qoe_vmaf | 89.01 [88.04, 89.89] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 4.757 [4.319, 5.214] | 7.552 [6.979, 8.147] | 6.859 [6.338, 7.387] | 16.11 [9.202, 25.32] |
| worst_stall_s (lower better) | 0.1761 [0.13, 0.2282] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.2521 [0.2083, 0.2969] | 0.2105 [0.162, 0.2586] | 1.188 [1.076, 1.302] | 1.825 [1.495, 2.228] |
| worst_segment_vmaf | 63.91 [63.33, 64.45] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 7.743 [6.946, 8.544] | 20.14 [18.9, 21.38] | 6.196 [5.545, 6.868] | 0.7544 [0.4967, 1.016] |
| vmaf_p5 | 85.22 [84.37, 86.04] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 6.746 [5.944, 7.561] | 17.28 [16.12, 18.44] | 5.067 [4.456, 5.72] | -1.377 [-1.711, -1.05] |
| worst_segment_bitrate_kbps | 560.6 [553.8, 567.3] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 100.2 [90.93, 109.3] | 205.1 [192.4, 217.6] | 94.14 [85.19, 103.2] | 12.35 [9.208, 15.58] |
| worst_switch_step_rungs (lower better) | 3.185 [3.109, 3.26] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 0.9496 [0.8879, 1.01] | 1.469 [1.383, 1.554] | 0.6671 [0.6104, 0.725] | 0.9071 [0.8521, 0.9617] |
| redownload_bytes (lower better) | 3.481e+05 [3.294e+05, 3.675e+05] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | 2.934e+06 [2.691e+06, 3.171e+06] | 3.136e+06 [2.884e+06, 3.389e+06] | 3.931e+06 [3.685e+06, 4.184e+06] | 2.006e+06 [1.836e+06, 2.177e+06] |
| total_bytes (lower better) | 5.304e+07 [5.178e+07, 5.43e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | 8.056e+05 [4.156e+05, 1.176e+06] | -2.336e+05 [-6.332e+05, 1.44e+05] | 2.173e+06 [1.853e+06, 2.501e+06] | 4.639e+06 [4.248e+06, 5.043e+06] |
| ssim_db_mean | 18.97 [18.88, 19.06] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.423 [0.3791, 0.4692] | 0.6188 [0.5651, 0.6749] | 0.3284 [0.3007, 0.356] | -0.0767 [-0.09943, -0.05466] |
| ssim_db_abs_change (lower better) | 0.6799 [0.6737, 0.6863] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1642 [0.152, 0.1763] | 0.2652 [0.2466, 0.2839] | 0.03129 [0.02258, 0.04003] | -0.004927 [-0.01387, 0.004595] |
| puffer_objective | 18.11 [17.96, 18.26] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.7258 [0.6572, 0.7953] | 0.9617 [0.8812, 1.046] | 1.139 [1.047, 1.232] | 3.054 [1.671, 4.905] |
| ssim_db_switch_part (lower better) | 0.1597 [0.1561, 0.1634] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.1581 [0.146, 0.1703] | 0.2794 [0.2584, 0.2998] | 0.1725 [0.1634, 0.1815] | 0.1697 [0.1579, 0.1818] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1718 [0, 0.3748] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.659 (ub 1.947) | 1.184 (ub 1.346) | 6.308 (ub 6.713) | 11.46 (ub 12.4) |
| stall_duration_s_p99 | 10.57 [4.4, 33.68] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | 0.4487 (ub 3.975) | -3.903 (ub 0.6888) | 5.436 (ub 15.4) | 26.02 (ub 42.11) |
| stall_duration_s_max | 65.21 [34.51, 65.21] | 77.32 [39.91, 77.32] | 75.79 [39.9, 75.79] | 62.2 [36.46, 62.2] | 1729 [287.5, 1729] | 12.11 (ub 12.11) | 10.58 (ub 10.58) | -3.008 (ub -0.2914) | 1663 (ub 1684) |
| startup_time_s_p90 | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 0 (ub 0.0147) | 0 (ub 0.0147) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.138 [4.553, 10.53] | 5.69 [4.405, 7.137] | 5.69 [4.405, 7.137] | 6.138 [4.553, 10.53] | 6.138 [4.553, 10.53] | -0.4478 (ub 0.5756) | -0.4478 (ub 0.5756) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.89 [12.93, 22.89] | 14.91 [8.692, 14.91] | 14.91 [8.692, 14.91] | 22.89 [12.93, 22.89] | 22.89 [12.93, 22.89] | -7.978 (ub 0) | -7.978 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 371.1 [332.9, 410], p 0.0001 | 456.6 [413, 501.6], p 0.0001 | 578.2 [545.4, 611.6], p 0.0001 | 610.3 [402.4, 884.8], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 525.4 [477, 574.8], p 0.0001 | 660.7 [603.3, 719.5], p 0.0001 | 1006 [961.3, 1052], p 0.0001 | 1125 [910.1, 1411], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 390.1 [349.6, 431], p 0.0001 | 466.7 [421, 513.6], p 0.0001 | 695.2 [654.5, 735.9], p 0.0001 | 1081 [664.1, 1632], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 305.5 [273, 339], p 0.0001 | 373.3 [336.1, 411.9], p 0.0001 | 476.9 [447.8, 506.2], p 0.0001 | 539.5 [330.8, 813.3], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
