# R16 SEL descriptive (r16_final_c03_n8_k4.85): FAIL

Candidate r16_final_c03_n8_k4.85. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 5.92. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 500.4 | 24.26 | True |
| dashjs_throughput:rebuffer_ratio | 0.002871 | 8.67 | True |
| dashjs_throughput:vmaf_mean | 3.371 | 21.03 | True |
| dashjs_bola:yin_qoe_bitrate | 585.8 | 24.59 | True |
| dashjs_bola:vmaf_mean | 5.205 | 25.93 | True |
| robustmpc:yin_qoe_bitrate | 707.5 | 40.31 | True |
| robustmpc:rebuffer_ratio | 0.01746 | 22.30 | True |
| robustmpc:vmaf_mean | 2.398 | 24.73 | True |
| fugu:yin_qoe_bitrate | 739.6 | 5.92 | True |
| fugu:rebuffer_ratio | 0.03673 | 21.23 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.00155 | 4.87 | - |
| (fugu:vmaf_mean, descriptive) | 0.3216 | 5.10 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- total_bytes vs dashjs_throughput: ML advantage -9.126e+05, 95% CI [-1.264e+06, -5.802e+05]
- total_bytes vs dashjs_bola: ML advantage -1.952e+06, 95% CI [-2.335e+06, -1.589e+06]
- ssim_db_abs_change vs fugu: ML advantage -0.03066, 95% CI [-0.03879, -0.02175]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4161 | 3661 | 500.4 | [460.4, 541.3] | 20.62 | 24.26 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004405 | 0.007276 | 0.002871 | [0.002213, 0.003513] | 0.0003311 | 8.671 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.74 | 90.37 | 3.371 | [3.069, 3.695] | 0.1603 | 21.03 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4161 | 3576 | 585.8 | [539.9, 633.1] | 23.83 | 24.59 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.74 | 88.53 | 5.205 | [4.818, 5.601] | 0.2007 | 25.93 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4161 | 3454 | 707.5 | [673.4, 742.5] | 17.55 | 40.31 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004405 | 0.02187 | 0.01746 | [0.01595, 0.019] | 0.000783 | 22.3 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.74 | 91.34 | 2.398 | [2.21, 2.589] | 0.09697 | 24.73 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4161 | 3422 | 739.6 | [532.8, 1015] | 124.9 | 5.921 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004405 | 0.04114 | 0.03673 | [0.03342, 0.04024] | 0.00173 | 21.23 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004405 | 0.005955 | 0.00155 | [0.0009141, 0.002159] | 0.0003185 | 4.866 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.74 | 93.42 | 0.3216 | [0.1924, 0.437] | 0.06312 | 5.095 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 500.4 [460.4, 541.3] | 147 [104.4, 195.6] | 853.9 [801.3, 908.2] | n/a | 13.67 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002871 [0.002213, 0.003513] | 0.0002826 [0.0001427, 0.0004526] | 0.005459 [0.004167, 0.006708] | n/a | 10.33 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.371 [3.069, 3.695] | 0.566 [0.2975, 0.913] | 6.175 [5.73, 6.634] | n/a | 3.371 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 585.8 [539.9, 633.1] | 186 [136, 241.3] | 985.6 [924.8, 1049] | n/a | 16.38 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 5.205 [4.818, 5.601] | 0.9362 [0.6132, 1.326] | 9.473 [8.978, 9.985] | n/a | 5.205 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 707.5 [673.4, 742.5] | 346.1 [317, 377.2] | 1069 [1023, 1115] | n/a | 20.48 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01746 [0.01595, 0.019] | 0.0009796 [0.0005798, 0.001429] | 0.03394 [0.03156, 0.03635] | n/a | 62.86 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.398 [2.21, 2.589] | 0.3372 [0.2674, 0.4148] | 4.459 [4.178, 4.745] | n/a | 2.398 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 739.6 [532.8, 1015] | 172 [161.5, 183.6] | 1307 [892.6, 1839] | n/a | 21.61 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03673 [0.03342, 0.04024] | 0.001423 [0.00089, 0.002046] | 0.07205 [0.06697, 0.0776] | n/a | 132.2 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 147 [104.4, 195.6] | 0.0002826 [0.0001427, 0.0004526] | 0.566 [0.2975, 0.913] | 186 [136, 241.3] | 0.9362 [0.6132, 1.326] | 346.1 [317, 377.2] | 0.0009796 [0.0005798, 0.001429] | 0.3372 [0.2674, 0.4148] | 172 [161.5, 183.6] | 0.001423 [0.00089, 0.002046] |
| slow | 600 | 853.9 [801.3, 908.2] | 0.005459 [0.004167, 0.006708] | 6.175 [5.73, 6.634] | 985.6 [924.8, 1049] | 9.473 [8.978, 9.985] | 1069 [1023, 1115] | 0.03394 [0.03156, 0.03635] | 4.459 [4.178, 4.745] | 1307 [892.6, 1839] | 0.07205 [0.06697, 0.0776] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4161 [4054, 4271] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 500.4 [460.4, 541.3] | 585.8 [539.9, 633.1] | 707.5 [673.4, 742.5] | 739.6 [532.8, 1015] |
| rebuffer_ratio (lower better) | 0.004405 [0.003081, 0.005954] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.002871 [0.002213, 0.003513] | 0.00155 [0.0009141, 0.002159] | 0.01746 [0.01595, 0.019] | 0.03673 [0.03342, 0.04024] |
| vmaf_mean | 93.74 [93.3, 94.16] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 3.371 [3.069, 3.695] | 5.205 [4.818, 5.601] | 2.398 [2.21, 2.589] | 0.3216 [0.1924, 0.437] |
| p1203_o46 | 4.104 [4.066, 4.14] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.3773 [0.3497, 0.4056] | 0.4479 [0.4152, 0.4807] | 0.5005 [0.4694, 0.5316] | 0.5899 [0.5512, 0.6287] |
| stall_count (lower better) | 0.4742 [0.3475, 0.6246] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.505 [0.43, 0.5796] | 0.3142 [0.2537, 0.3717] | 1.357 [1.245, 1.472] | 3.476 [3.241, 3.71] |
| stall_duration_s (lower better) | 0.5355 [0.3495, 0.76] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.2975 [0.2188, 0.3714] | 0.15 [0.07154, 0.2228] | 1.892 [1.717, 2.07] | 7.78 [4.308, 12.44] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4378 [4278, 4478] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 445 [408.8, 482.2] | 515.3 [474.3, 557] | 410.4 [384.5, 436.4] | 48.26 [31.1, 64.69] |
| switch_count (lower better) | 5.216 [4.932, 5.506] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 0.9475 [0.7133, 1.178] | 2.608 [2.285, 2.927] | 7.389 [7.093, 7.682] | 7.873 [7.547, 8.201] |
| switch_magnitude_rungs (lower better) | 8.54 [8.253, 8.837] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 3.211 [2.821, 3.596] | 6.921 [6.288, 7.548] | 8.87 [8.501, 9.246] | 9.639 [9.135, 10.16] |
| switch_magnitude_kbps (lower better) | 8282 [7995, 8575] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 2043 [1719, 2364] | 3290 [2902, 3684] | 8888 [8496, 9285] | 1.106e+04 [1.051e+04, 1.161e+04] |
| yin_qoe_vmaf | 89.15 [88.16, 90.03] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 4.888 [4.466, 5.333] | 7.683 [7.12, 8.272] | 6.99 [6.48, 7.505] | 16.24 [9.35, 25.5] |
| worst_stall_s (lower better) | 0.2218 [0.1762, 0.2714] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.2064 [0.1688, 0.2466] | 0.1649 [0.1229, 0.2085] | 1.142 [1.032, 1.256] | 1.78 [1.45, 2.18] |
| worst_segment_vmaf | 63.74 [63.15, 64.29] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 7.567 [6.767, 8.358] | 19.96 [18.73, 21.21] | 6.021 [5.382, 6.673] | 0.5789 [0.314, 0.8471] |
| vmaf_p5 | 86.55 [85.71, 87.38] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 8.072 [7.267, 8.894] | 18.61 [17.39, 19.81] | 6.394 [5.797, 7.018] | -0.05107 [-0.3255, 0.2145] |
| worst_segment_bitrate_kbps | 557.7 [550.7, 564.5] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 97.26 [88.17, 106.3] | 202.2 [189.7, 214.7] | 91.24 [82.5, 100.2] | 9.46 [6.329, 12.7] |
| worst_switch_step_rungs (lower better) | 3.635 [3.554, 3.716] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 0.4992 [0.4458, 0.5537] | 1.019 [0.9375, 1.099] | 0.2167 [0.1638, 0.2696] | 0.4567 [0.4092, 0.5033] |
| redownload_bytes (lower better) | 2.396e+04 [1.867e+04, 2.964e+04] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | 3.258e+06 [3.026e+06, 3.49e+06] | 3.46e+06 [3.214e+06, 3.705e+06] | 4.255e+06 [4.017e+06, 4.5e+06] | 2.33e+06 [2.17e+06, 2.493e+06] |
| total_bytes (lower better) | 5.476e+07 [5.352e+07, 5.6e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | -9.126e+05 [-1.264e+06, -5.802e+05] | -1.952e+06 [-2.335e+06, -1.589e+06] | 4.548e+05 [2.041e+05, 7.048e+05] | 2.92e+06 [2.618e+06, 3.227e+06] |
| ssim_db_mean | 19.11 [19.02, 19.21] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.565 [0.5211, 0.6113] | 0.7609 [0.7058, 0.818] | 0.4705 [0.4429, 0.4984] | 0.06536 [0.04579, 0.0837] |
| ssim_db_abs_change (lower better) | 0.7056 [0.699, 0.7123] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1384 [0.1273, 0.1495] | 0.2395 [0.222, 0.2569] | 0.005561 [-0.001975, 0.01325] | -0.03066 [-0.03879, -0.02175] |
| puffer_objective | 18.2 [18.05, 18.35] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.8197 [0.7538, 0.8864] | 1.056 [0.9763, 1.137] | 1.233 [1.143, 1.324] | 3.147 [1.765, 4.999] |
| ssim_db_switch_part (lower better) | 0.2062 [0.2005, 0.212] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.1116 [0.1007, 0.1223] | 0.2329 [0.2137, 0.2518] | 0.126 [0.1181, 0.134] | 0.1232 [0.1129, 0.1341] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.6799 [0.3917, 0.8653] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.151 (ub 1.45) | 0.6755 (ub 0.9266) | 5.799 (ub 6.224) | 10.95 (ub 11.89) |
| stall_duration_s_p99 | 9.271 [5.164, 30.39] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | 1.752 (ub 5.196) | -2.6 (ub 0.8669) | 6.739 (ub 14.97) | 27.32 (ub 41.98) |
| stall_duration_s_max | 68.34 [35.25, 68.34] | 77.32 [39.91, 77.32] | 75.79 [39.9, 75.79] | 62.2 [36.46, 62.2] | 1729 [287.5, 1729] | 8.981 (ub 8.981) | 7.447 (ub 7.447) | -6.137 (ub -0.2914) | 1660 (ub 1684) |
| startup_time_s_p90 | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 0 (ub 0.0147) | 0 (ub 0.0147) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.138 [4.553, 10.53] | 5.69 [4.405, 7.137] | 5.69 [4.405, 7.137] | 6.138 [4.553, 10.53] | 6.138 [4.553, 10.53] | -0.4478 (ub 0.5756) | -0.4478 (ub 0.5756) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.89 [12.93, 22.89] | 14.91 [8.692, 14.91] | 14.91 [8.692, 14.91] | 22.89 [12.93, 22.89] | 22.89 [12.93, 22.89] | -7.978 (ub 0) | -7.978 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / total_bytes / dashjs_throughput: ML advantage -9.126e+05, p 9.4e-08, Holm 7.5e-06
- pooled / total_bytes / dashjs_bola: ML advantage -1.952e+06, p 7.6e-25, Holm 6.1e-23
(uncorrected one-sided 0.05 cells, descriptive: 4 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 1 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 500.4 [460.4, 541.3], p 0.0001 | 585.8 [539.9, 633.1], p 0.0001 | 707.5 [673.4, 742.5], p 0.0001 | 739.6 [532.8, 1015], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 582.1 [534.6, 630.8], p 0.0001 | 717.4 [659.8, 775.1], p 0.0001 | 1063 [1019, 1108], p 0.0001 | 1182 [966.9, 1466], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 515.9 [473.9, 558.6], p 0.0001 | 592.5 [545.3, 641.7], p 0.0001 | 821 [779.6, 863.3], p 0.0001 | 1206 [790.9, 1760], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 425.4 [390.9, 461], p 0.0001 | 493.2 [453.6, 534], p 0.0001 | 596.8 [566.3, 628.1], p 0.0001 | 659.5 [451.6, 935.3], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
