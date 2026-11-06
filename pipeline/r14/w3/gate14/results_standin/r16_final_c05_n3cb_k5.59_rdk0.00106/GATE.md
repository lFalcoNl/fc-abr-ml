# R16 SEL descriptive (r16_final_c05_n3cb_k5.59_rdk0.00106): FAIL

Candidate r16_final_c05_n3cb_k5.59_rdk0.00106. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 6.36. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 557.1 | 24.22 | True |
| dashjs_throughput:rebuffer_ratio | 0.002567 | 7.73 | True |
| dashjs_throughput:vmaf_mean | 3.338 | 20.73 | True |
| dashjs_bola:yin_qoe_bitrate | 642.6 | 24.55 | True |
| dashjs_bola:vmaf_mean | 5.173 | 25.72 | True |
| robustmpc:yin_qoe_bitrate | 764.2 | 38.31 | True |
| robustmpc:rebuffer_ratio | 0.01716 | 22.51 | True |
| robustmpc:vmaf_mean | 2.366 | 24.12 | True |
| fugu:yin_qoe_bitrate | 796.3 | 6.36 | True |
| fugu:rebuffer_ratio | 0.03643 | 21.19 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001246 | 3.83 | - |
| (fugu:vmaf_mean, descriptive) | 0.2896 | 4.58 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- vmaf_p5 vs fugu: ML advantage -1.435, 95% CI [-1.748, -1.132]
- total_bytes vs dashjs_throughput: ML advantage -1.736e+06, 95% CI [-2.091e+06, -1.402e+06]
- total_bytes vs dashjs_bola: ML advantage -2.775e+06, 95% CI [-3.172e+06, -2.404e+06]
- total_bytes vs robustmpc: ML advantage -3.688e+05, 95% CI [-6.129e+05, -1.292e+05]
- ssim_db_abs_change vs fugu: ML advantage -0.03025, 95% CI [-0.03889, -0.02106]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4218 | 3661 | 557.1 | [512.1, 602.8] | 23.01 | 24.22 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004709 | 0.007276 | 0.002567 | [0.001911, 0.003226] | 0.0003323 | 7.726 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.71 | 90.37 | 3.338 | [3.035, 3.663] | 0.1611 | 20.73 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4218 | 3576 | 642.6 | [591.8, 694.1] | 26.17 | 24.55 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.71 | 88.53 | 5.173 | [4.783, 5.571] | 0.2011 | 25.72 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4218 | 3454 | 764.2 | [725.3, 803.6] | 19.95 | 38.31 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004709 | 0.02187 | 0.01716 | [0.01568, 0.01866] | 0.0007624 | 22.51 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.71 | 91.34 | 2.366 | [2.177, 2.558] | 0.09809 | 24.12 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4218 | 3422 | 796.3 | [589.5, 1072] | 125.1 | 6.364 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004709 | 0.04114 | 0.03643 | [0.03315, 0.03989] | 0.001719 | 21.19 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004709 | 0.005955 | 0.001246 | [0.0005991, 0.001878] | 0.0003253 | 3.831 | 0.00040 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.71 | 93.42 | 0.2896 | [0.1601, 0.4059] | 0.06322 | 4.58 | 0.00020 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 557.1 [512.1, 602.8] | 132.4 [88.06, 182.7] | 981.9 [922.5, 1043] | n/a | 15.22 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002567 [0.001911, 0.003226] | 0.00034 [0.0001852, 0.0005239] | 0.004794 [0.00352, 0.006048] | n/a | 9.241 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.338 [3.035, 3.663] | 0.4891 [0.2182, 0.836] | 6.188 [5.742, 6.645] | n/a | 3.338 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 642.6 [591.8, 694.1] | 171.5 [120.2, 227.9] | 1114 [1046, 1184] | n/a | 17.97 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 5.173 [4.783, 5.571] | 0.8593 [0.5379, 1.25] | 9.486 [8.991, 10] | n/a | 5.173 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 764.2 [725.3, 803.6] | 331.5 [299.5, 366.1] | 1197 [1146, 1249] | n/a | 22.13 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01716 [0.01568, 0.01866] | 0.001037 [0.0006344, 0.001491] | 0.03328 [0.03096, 0.03564] | n/a | 61.77 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.366 [2.177, 2.558] | 0.2603 [0.188, 0.3388] | 4.472 [4.188, 4.761] | n/a | 2.366 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 796.3 [589.5, 1072] | 157.5 [144, 172.6] | 1435 [1022, 1966] | n/a | 23.27 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03643 [0.03315, 0.03989] | 0.001481 [0.0009326, 0.002113] | 0.07138 [0.06634, 0.077] | n/a | 131.2 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 132.4 [88.06, 182.7] | 0.00034 [0.0001852, 0.0005239] | 0.4891 [0.2182, 0.836] | 171.5 [120.2, 227.9] | 0.8593 [0.5379, 1.25] | 331.5 [299.5, 366.1] | 0.001037 [0.0006344, 0.001491] | 0.2603 [0.188, 0.3388] | 157.5 [144, 172.6] | 0.001481 [0.0009326, 0.002113] |
| slow | 600 | 981.9 [922.5, 1043] | 0.004794 [0.00352, 0.006048] | 6.188 [5.742, 6.645] | 1114 [1046, 1184] | 9.486 [8.991, 10] | 1197 [1146, 1249] | 0.03328 [0.03096, 0.03564] | 4.472 [4.188, 4.761] | 1435 [1022, 1966] | 0.07138 [0.06634, 0.077] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4218 [4113, 4325] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 557.1 [512.1, 602.8] | 642.6 [591.8, 694.1] | 764.2 [725.3, 803.6] | 796.3 [589.5, 1072] |
| rebuffer_ratio (lower better) | 0.004709 [0.003366, 0.006293] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.002567 [0.001911, 0.003226] | 0.001246 [0.0005991, 0.001878] | 0.01716 [0.01568, 0.01866] | 0.03643 [0.03315, 0.03989] |
| vmaf_mean | 93.71 [93.27, 94.13] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 3.338 [3.035, 3.663] | 5.173 [4.783, 5.571] | 2.366 [2.177, 2.558] | 0.2896 [0.1601, 0.4059] |
| p1203_o46 | 4.095 [4.057, 4.133] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.3692 [0.3408, 0.3979] | 0.4398 [0.4063, 0.4731] | 0.4923 [0.4612, 0.5239] | 0.5818 [0.5435, 0.6207] |
| stall_count (lower better) | 0.5192 [0.3887, 0.6737] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.46 [0.3796, 0.5396] | 0.2692 [0.2017, 0.3337] | 1.312 [1.199, 1.427] | 3.431 [3.2, 3.663] |
| stall_duration_s (lower better) | 0.5684 [0.379, 0.7955] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.2646 [0.1905, 0.3375] | 0.1171 [0.04149, 0.1889] | 1.859 [1.69, 2.031] | 7.747 [4.274, 12.42] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4421 [4323, 4519] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 488.6 [449.2, 528.7] | 558.9 [515, 603.6] | 454 [424.9, 483.3] | 91.82 [73.43, 109.7] |
| switch_count (lower better) | 4.857 [4.591, 5.128] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 1.307 [1.051, 1.559] | 2.967 [2.611, 3.317] | 7.748 [7.435, 8.064] | 8.232 [7.882, 8.585] |
| switch_magnitude_rungs (lower better) | 8.082 [7.798, 8.37] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 3.67 [3.239, 4.094] | 7.38 [6.7, 8.05] | 9.329 [8.928, 9.733] | 10.1 [9.57, 10.63] |
| switch_magnitude_kbps (lower better) | 7591 [7352, 7837] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 2733 [2365, 3099] | 3980 [3536, 4428] | 9578 [9154, 1e+04] | 1.175e+04 [1.115e+04, 1.235e+04] |
| yin_qoe_vmaf | 89.06 [88.07, 89.96] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 4.803 [4.384, 5.245] | 7.598 [7.033, 8.186] | 6.905 [6.403, 7.414] | 16.16 [9.249, 25.4] |
| worst_stall_s (lower better) | 0.2422 [0.1898, 0.2989] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.186 [0.1435, 0.2302] | 0.1445 [0.09464, 0.1932] | 1.121 [1.014, 1.233] | 1.759 [1.433, 2.158] |
| worst_segment_vmaf | 63.66 [63.06, 64.22] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 7.488 [6.698, 8.271] | 19.88 [18.66, 21.12] | 5.941 [5.31, 6.6] | 0.4993 [0.2394, 0.7578] |
| vmaf_p5 | 85.17 [84.3, 86.01] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 6.688 [5.901, 7.478] | 17.22 [16.06, 18.36] | 5.01 [4.416, 5.631] | -1.435 [-1.748, -1.132] |
| worst_segment_bitrate_kbps | 554.6 [547.3, 561.5] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 94.08 [85.27, 102.8] | 199 [186.6, 211.4] | 88.07 [79.62, 96.77] | 6.285 [2.98, 9.49] |
| worst_switch_step_rungs (lower better) | 3.475 [3.394, 3.556] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 0.6587 [0.5954, 0.7217] | 1.178 [1.09, 1.268] | 0.3762 [0.3212, 0.4325] | 0.6162 [0.5579, 0.6754] |
| redownload_bytes (lower better) | 2.52e+05 [2.323e+05, 2.716e+05] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | 3.03e+06 [2.79e+06, 3.269e+06] | 3.232e+06 [2.979e+06, 3.484e+06] | 4.027e+06 [3.784e+06, 4.279e+06] | 2.102e+06 [1.932e+06, 2.271e+06] |
| total_bytes (lower better) | 5.558e+07 [5.435e+07, 5.682e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | -1.736e+06 [-2.091e+06, -1.402e+06] | -2.775e+06 [-3.172e+06, -2.404e+06] | -3.688e+05 [-6.129e+05, -1.292e+05] | 2.097e+06 [1.833e+06, 2.365e+06] |
| ssim_db_mean | 19.12 [19.03, 19.22] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.5793 [0.534, 0.627] | 0.7752 [0.7185, 0.8335] | 0.4848 [0.456, 0.514] | 0.07968 [0.05952, 0.09846] |
| ssim_db_abs_change (lower better) | 0.7052 [0.6983, 0.7123] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1388 [0.1278, 0.1501] | 0.2399 [0.2222, 0.2574] | 0.005969 [-0.001754, 0.01396] | -0.03025 [-0.03889, -0.02106] |
| puffer_objective | 18.21 [18.05, 18.35] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.8213 [0.7554, 0.8892] | 1.057 [0.9766, 1.14] | 1.234 [1.144, 1.326] | 3.149 [1.765, 5.001] |
| ssim_db_switch_part (lower better) | 0.1967 [0.1908, 0.2028] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.121 [0.109, 0.1327] | 0.2423 [0.222, 0.2622] | 0.1354 [0.1269, 0.1441] | 0.1326 [0.1216, 0.1443] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.7267 [0.4277, 1.043] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.105 (ub 1.403) | 0.6287 (ub 0.8384) | 5.753 (ub 6.136) | 10.91 (ub 11.81) |
| stall_duration_s_p99 | 9.1 [5.164, 23.64] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | 1.923 (ub 4.679) | -2.429 (ub 0.3208) | 6.911 (ub 13.77) | 27.5 (ub 42.35) |
| stall_duration_s_max | 71.4 [34.75, 71.4] | 77.32 [39.91, 77.32] | 75.79 [39.9, 75.79] | 62.2 [36.46, 62.2] | 1729 [287.5, 1729] | 5.918 (ub 5.918) | 4.385 (ub 4.385) | -9.199 (ub -0.2914) | 1657 (ub 1684) |
| startup_time_s_p90 | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 0 (ub 0.0147) | 0 (ub 0.0147) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.138 [4.553, 10.53] | 5.69 [4.405, 7.137] | 5.69 [4.405, 7.137] | 6.138 [4.553, 10.53] | 6.138 [4.553, 10.53] | -0.4478 (ub 0.5756) | -0.4478 (ub 0.5756) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.89 [12.93, 22.89] | 14.91 [8.692, 14.91] | 14.91 [8.692, 14.91] | 22.89 [12.93, 22.89] | 22.89 [12.93, 22.89] | -7.978 (ub 0) | -7.978 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / total_bytes / dashjs_throughput: ML advantage -1.736e+06, p 3e-23, Holm 2.4e-21
- pooled / total_bytes / dashjs_bola: ML advantage -2.775e+06, p 4.9e-46, Holm 3.9e-44
(uncorrected one-sided 0.05 cells, descriptive: 5 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 2 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 557.1 [512.1, 602.8], p 0.0001 | 642.6 [591.8, 694.1], p 0.0001 | 764.2 [725.3, 803.6], p 0.0001 | 796.3 [589.5, 1072], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 666.5 [611.8, 722.2], p 0.0001 | 801.8 [737.1, 866.6], p 0.0001 | 1147 [1096, 1200], p 0.0001 | 1266 [1050, 1552], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 570.7 [523.8, 618.4], p 0.0001 | 647.2 [595, 700.8], p 0.0001 | 875.8 [830, 922.1], p 0.0001 | 1261 [845.7, 1814], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 470.4 [431.9, 510.1], p 0.0001 | 538.3 [494.8, 582.8], p 0.0001 | 641.8 [607.5, 676.6], p 0.0001 | 704.5 [497.2, 981.2], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
