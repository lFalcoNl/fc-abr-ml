# R16 SEL descriptive (r16_final_c08_R14pick_f100): PASS

Candidate r16_final_c08_R14pick_f100. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.25. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 292.1 | 16.70 | True |
| dashjs_throughput:rebuffer_ratio | 0.002194 | 4.81 | True |
| dashjs_throughput:vmaf_mean | 2.623 | 18.02 | True |
| dashjs_bola:yin_qoe_bitrate | 377.5 | 18.67 | True |
| dashjs_bola:vmaf_mean | 4.457 | 24.01 | True |
| robustmpc:yin_qoe_bitrate | 499.2 | 34.26 | True |
| robustmpc:rebuffer_ratio | 0.01679 | 20.42 | True |
| robustmpc:vmaf_mean | 1.65 | 19.95 | True |
| fugu:yin_qoe_bitrate | 531.3 | 4.25 | True |
| fugu:rebuffer_ratio | 0.03606 | 20.56 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0008729 | 1.96 | - |
| (fugu:vmaf_mean, descriptive) | -0.4263 | -5.95 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -194.1, 95% CI [-222, -167.6]
- vmaf_p5 vs fugu: ML advantage -0.3192, 95% CI [-0.5612, -0.07732]
- ssim_db_mean vs fugu: ML advantage -0.1401, 95% CI [-0.1654, -0.1157]
- ssim_db_abs_change vs robustmpc: ML advantage -0.0248, 95% CI [-0.03148, -0.01784]
- ssim_db_abs_change vs fugu: ML advantage -0.06102, 95% CI [-0.06895, -0.05225]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3953 | 3661 | 292.1 | [258.6, 327.3] | 17.49 | 16.7 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.005082 | 0.007276 | 0.002194 | [0.001269, 0.003035] | 0.0004559 | 4.812 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.99 | 90.37 | 2.623 | [2.347, 2.922] | 0.1455 | 18.02 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3953 | 3576 | 377.5 | [338.6, 417.8] | 20.22 | 18.67 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.99 | 88.53 | 4.457 | [4.093, 4.829] | 0.1856 | 24.01 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3953 | 3454 | 499.2 | [470.9, 528.3] | 14.57 | 34.26 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.005082 | 0.02187 | 0.01679 | [0.01518, 0.01843] | 0.000822 | 20.42 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.99 | 91.34 | 1.65 | [1.492, 1.813] | 0.08272 | 19.95 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3953 | 3422 | 531.3 | [323.9, 806.6] | 125.1 | 4.245 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.005082 | 0.04114 | 0.03606 | [0.03272, 0.03966] | 0.001754 | 20.56 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.005082 | 0.005955 | 0.0008729 | [-4.627e-05, 0.001702] | 0.0004458 | 1.958 | 0.02970 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.99 | 93.42 | -0.4263 | [-0.5702, -0.2946] | 0.07167 | -5.949 | 1.00000 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 292.1 [258.6, 327.3] | 91.59 [54.12, 135.8] | 492.6 [441.7, 543.9] | n/a | 7.979 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002194 [0.001269, 0.003035] | 0.0002709 [0.0001139, 0.0004604] | 0.004117 [0.002281, 0.005794] | n/a | 7.898 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.623 [2.347, 2.922] | 0.5144 [0.2456, 0.8597] | 4.731 [4.311, 5.167] | n/a | 2.623 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 377.5 [338.6, 417.8] | 130.7 [86.94, 180.2] | 624.4 [567.5, 682] | n/a | 10.56 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.457 [4.093, 4.829] | 0.8846 [0.5673, 1.268] | 8.029 [7.552, 8.532] | n/a | 4.457 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 499.2 [470.9, 528.3] | 290.7 [265.2, 317.9] | 707.7 [662.5, 752.2] | n/a | 14.45 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01679 [0.01518, 0.01843] | 0.0009679 [0.0005926, 0.001391] | 0.0326 [0.02991, 0.03531] | n/a | 60.43 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.65 [1.492, 1.813] | 0.2856 [0.2199, 0.3604] | 3.015 [2.747, 3.293] | n/a | 1.65 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 531.3 [323.9, 806.6] | 116.7 [92.7, 137.5] | 945.9 [529.4, 1478] | n/a | 15.53 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03606 [0.03272, 0.03966] | 0.001412 [0.0008882, 0.002015] | 0.0707 [0.06546, 0.07652] | n/a | 129.8 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 91.59 [54.12, 135.8] | 0.0002709 [0.0001139, 0.0004604] | 0.5144 [0.2456, 0.8597] | 130.7 [86.94, 180.2] | 0.8846 [0.5673, 1.268] | 290.7 [265.2, 317.9] | 0.0009679 [0.0005926, 0.001391] | 0.2856 [0.2199, 0.3604] | 116.7 [92.7, 137.5] | 0.001412 [0.0008882, 0.002015] |
| slow | 600 | 492.6 [441.7, 543.9] | 0.004117 [0.002281, 0.005794] | 4.731 [4.311, 5.167] | 624.4 [567.5, 682] | 8.029 [7.552, 8.532] | 707.7 [662.5, 752.2] | 0.0326 [0.02991, 0.03531] | 3.015 [2.747, 3.293] | 945.9 [529.4, 1478] | 0.0707 [0.06546, 0.07652] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3953 [3840, 4070] | 3661 [3537, 3787] | 3576 [3448, 3703] | 3454 [3331, 3580] | 3422 [3098, 3687] | 292.1 [258.6, 327.3] | 377.5 [338.6, 417.8] | 499.2 [470.9, 528.3] | 531.3 [323.9, 806.6] |
| rebuffer_ratio (lower better) | 0.005082 [0.003653, 0.006678] | 0.007276 [0.005906, 0.008903] | 0.005955 [0.004704, 0.007447] | 0.02187 [0.01985, 0.02395] | 0.04114 [0.037, 0.04555] | 0.002194 [0.001269, 0.003035] | 0.0008729 [-4.627e-05, 0.001702] | 0.01679 [0.01518, 0.01843] | 0.03606 [0.03272, 0.03966] |
| vmaf_mean | 92.99 [92.49, 93.47] | 90.37 [89.72, 90.99] | 88.53 [87.84, 89.2] | 91.34 [90.78, 91.89] | 93.42 [92.99, 93.83] | 2.623 [2.347, 2.922] | 4.457 [4.093, 4.829] | 1.65 [1.492, 1.813] | -0.4263 [-0.5702, -0.2946] |
| p1203_o46 | 4.048 [4.008, 4.087] | 3.726 [3.677, 3.775] | 3.656 [3.603, 3.708] | 3.603 [3.551, 3.656] | 3.514 [3.455, 3.574] | 0.3213 [0.2956, 0.3474] | 0.3919 [0.3609, 0.4224] | 0.4445 [0.4155, 0.4734] | 0.5339 [0.4976, 0.5699] |
| stall_count (lower better) | 0.465 [0.3421, 0.6142] | 0.9792 [0.8425, 1.14] | 0.7883 [0.6658, 0.9383] | 1.832 [1.672, 2.006] | 3.95 [3.657, 4.247] | 0.5142 [0.4367, 0.5925] | 0.3233 [0.2596, 0.3854] | 1.367 [1.247, 1.488] | 3.485 [3.245, 3.726] |
| stall_duration_s (lower better) | 0.6127 [0.4161, 0.8436] | 0.833 [0.6393, 1.071] | 0.6855 [0.5046, 0.9069] | 2.428 [2.173, 2.698] | 8.316 [4.762, 13.06] | 0.2204 [0.08136, 0.3465] | 0.07283 [-0.06684, 0.1988] | 1.815 [1.619, 2.013] | 7.703 [4.216, 12.35] |
| startup_time_s (lower better) | 0.6341 [0.5603, 0.72] | 0.595 [0.5371, 0.6599] | 0.595 [0.5371, 0.6599] | 0.6341 [0.5603, 0.72] | 0.6341 [0.5603, 0.72] | -0.03913 [-0.07336, -0.01064] | -0.03913 [-0.07336, -0.01064] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4135 [4028, 4245] | 3933 [3818, 4049] | 3862 [3745, 3981] | 3967 [3858, 4078] | 4329 [4228, 4432] | 202.6 [172.4, 234.2] | 272.9 [239.6, 307.9] | 168.1 [145.3, 192.2] | -194.1 [-222, -167.6] |
| switch_count (lower better) | 3.743 [3.528, 3.96] | 6.163 [5.838, 6.483] | 7.824 [7.379, 8.261] | 12.6 [12.19, 13.02] | 13.09 [12.58, 13.59] | 2.421 [2.173, 2.666] | 4.081 [3.729, 4.423] | 8.862 [8.532, 9.199] | 9.347 [8.932, 9.76] |
| switch_magnitude_rungs (lower better) | 7.001 [6.734, 7.265] | 11.75 [11.25, 12.24] | 15.46 [14.69, 16.21] | 17.41 [16.95, 17.88] | 18.18 [17.55, 18.81] | 4.75 [4.329, 5.181] | 8.46 [7.775, 9.135] | 10.41 [9.982, 10.84] | 11.18 [10.57, 11.79] |
| switch_magnitude_kbps (lower better) | 6507 [6242, 6776] | 1.032e+04 [9878, 1.077e+04] | 1.157e+04 [1.103e+04, 1.21e+04] | 1.717e+04 [1.67e+04, 1.764e+04] | 1.934e+04 [1.866e+04, 2.004e+04] | 3817 [3431, 4209] | 5064 [4602, 5530] | 1.066e+04 [1.022e+04, 1.111e+04] | 1.283e+04 [1.215e+04, 1.352e+04] |
| yin_qoe_vmaf | 88.19 [87.17, 89.13] | 84.26 [83.15, 85.3] | 81.46 [80.31, 82.58] | 82.16 [80.97, 83.34] | 72.9 [63.21, 80.3] | 3.935 [3.493, 4.386] | 6.73 [6.158, 7.3] | 6.037 [5.539, 6.541] | 15.29 [8.345, 24.52] |
| worst_stall_s (lower better) | 0.288 [0.2273, 0.3533] | 0.4282 [0.3721, 0.487] | 0.3867 [0.3376, 0.4386] | 1.364 [1.236, 1.494] | 2.001 [1.651, 2.421] | 0.1401 [0.08275, 0.1966] | 0.09864 [0.04177, 0.1535] | 1.076 [0.9635, 1.191] | 1.713 [1.384, 2.113] |
| worst_segment_vmaf | 63.37 [62.75, 63.95] | 56.17 [55.17, 57.14] | 43.77 [42.47, 45.06] | 57.72 [56.83, 58.57] | 63.16 [62.5, 63.79] | 7.199 [6.423, 7.972] | 19.6 [18.36, 20.83] | 5.653 [5.025, 6.297] | 0.2109 [-0.02049, 0.4474] |
| vmaf_p5 | 86.28 [85.43, 87.12] | 78.48 [77.2, 79.74] | 67.94 [66.36, 69.54] | 80.16 [79.02, 81.28] | 86.6 [85.71, 87.46] | 7.804 [7.011, 8.6] | 18.34 [17.14, 19.51] | 6.125 [5.547, 6.73] | -0.3192 [-0.5612, -0.07732] |
| worst_segment_bitrate_kbps | 556.2 [549.1, 563.2] | 460.5 [449.3, 471.6] | 355.5 [342.2, 369] | 466.5 [455.1, 477.9] | 548.3 [540.5, 555.9] | 95.73 [86.82, 104.8] | 200.7 [188, 213.3] | 89.71 [81, 98.6] | 7.931 [4.99, 10.96] |
| worst_switch_step_rungs (lower better) | 3.531 [3.446, 3.617] | 4.134 [4.06, 4.207] | 4.654 [4.579, 4.728] | 3.852 [3.771, 3.93] | 4.092 [4.02, 4.163] | 0.6029 [0.5446, 0.6608] | 1.123 [1.036, 1.209] | 0.3204 [0.2646, 0.3767] | 0.5604 [0.5075, 0.6138] |
| redownload_bytes (lower better) | 7.833e+05 [6.999e+05, 8.703e+05] | 3.282e+06 [3.049e+06, 3.515e+06] | 3.484e+06 [3.238e+06, 3.731e+06] | 4.279e+06 [4.039e+06, 4.525e+06] | 2.354e+06 [2.192e+06, 2.517e+06] | 2.499e+06 [2.285e+06, 2.717e+06] | 2.701e+06 [2.483e+06, 2.922e+06] | 3.495e+06 [3.276e+06, 3.718e+06] | 1.571e+06 [1.419e+06, 1.727e+06] |
| total_bytes (lower better) | 5.259e+07 [5.127e+07, 5.394e+07] | 5.385e+07 [5.254e+07, 5.516e+07] | 5.281e+07 [5.147e+07, 5.414e+07] | 5.521e+07 [5.396e+07, 5.647e+07] | 5.768e+07 [5.653e+07, 5.882e+07] | 1.258e+06 [8.285e+05, 1.679e+06] | 2.189e+05 [-2.19e+05, 6.481e+05] | 2.625e+06 [2.242e+06, 3.005e+06] | 5.091e+06 [4.619e+06, 5.574e+06] |
| ssim_db_mean | 18.9 [18.8, 19.01] | 18.55 [18.42, 18.67] | 18.35 [18.22, 18.48] | 18.64 [18.53, 18.75] | 19.04 [18.95, 19.14] | 0.3596 [0.3201, 0.4014] | 0.5554 [0.5065, 0.606] | 0.265 [0.2411, 0.2903] | -0.1401 [-0.1654, -0.1157] |
| ssim_db_abs_change (lower better) | 0.736 [0.7293, 0.7428] | 0.844 [0.8333, 0.8552] | 0.9451 [0.9289, 0.9613] | 0.7112 [0.7025, 0.72] | 0.675 [0.666, 0.6849] | 0.1081 [0.09816, 0.1182] | 0.2091 [0.1928, 0.2255] | -0.0248 [-0.03148, -0.01784] | -0.06102 [-0.06895, -0.05225] |
| puffer_objective | 17.94 [17.78, 18.1] | 17.38 [17.2, 17.56] | 17.15 [16.96, 17.33] | 16.97 [16.77, 17.17] | 15.06 [13.14, 16.51] | 0.5536 [0.4802, 0.6251] | 0.7895 [0.7083, 0.8719] | 0.9667 [0.8785, 1.055] | 2.881 [1.491, 4.736] |
| ssim_db_switch_part (lower better) | 0.2126 [0.2059, 0.2191] | 0.3178 [0.3059, 0.3295] | 0.439 [0.4189, 0.4591] | 0.3322 [0.3233, 0.341] | 0.3294 [0.3177, 0.3414] | 0.1052 [0.09466, 0.1158] | 0.2265 [0.2079, 0.245] | 0.1196 [0.1114, 0.1279] | 0.1168 [0.1053, 0.129] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.7238 [0.4872, 0.9619] | 1.831 [1.524, 2.189] | 1.355 [1.222, 1.528] | 6.479 [5.954, 7.043] | 11.63 [10.69, 12.76] | 1.107 (ub 1.406) | 0.6316 (ub 0.8351) | 5.756 (ub 6.177) | 10.91 (ub 11.9) |
| stall_duration_s_p99 | 11.65 [6.11, 33.88] | 11.02 [6.746, 21.58] | 6.671 [4.547, 18.61] | 16.01 [13.88, 31.51] | 36.6 [26.1, 70.18] | -0.6238 (ub 4.593) | -4.976 (ub -0.4487) | 4.364 (ub 13.21) | 24.95 (ub 40.78) |
| stall_duration_s_max | 59.78 [43.38, 59.78] | 77.32 [39.91, 77.32] | 75.79 [39.9, 75.79] | 62.2 [36.46, 62.2] | 1729 [287.5, 1729] | 17.54 (ub 32.25) | 16 (ub 30.72) | 2.42 (ub 17.13) | 1669 (ub 1684) |
| startup_time_s_p90 | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 1.138 [1.043, 1.268] | 0 (ub 0.0147) | 0 (ub 0.0147) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.138 [4.553, 10.53] | 5.69 [4.405, 7.137] | 5.69 [4.405, 7.137] | 6.138 [4.553, 10.53] | 6.138 [4.553, 10.53] | -0.4478 (ub 0.5756) | -0.4478 (ub 0.5756) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.89 [12.93, 22.89] | 14.91 [8.692, 14.91] | 14.91 [8.692, 14.91] | 22.89 [12.93, 22.89] | 22.89 [12.93, 22.89] | -7.978 (ub 0) | -7.978 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 5 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 292.1 [258.6, 327.3], p 0.0001 | 377.5 [338.6, 417.8], p 0.0001 | 499.2 [470.9, 528.3], p 0.0001 | 531.3 [323.9, 806.6], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 444.8 [402.7, 488.5], p 0.0001 | 580.1 [528.1, 632.3], p 0.0001 | 925.7 [886.6, 965.4], p 0.0001 | 1045 [830.1, 1333], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 303 [266.1, 341.3], p 0.0001 | 379.6 [337.5, 422.5], p 0.0001 | 608.1 [572.2, 644.7], p 0.0001 | 993.5 [576.2, 1546], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 241.1 [211.9, 271.9], p 0.0001 | 308.9 [275.4, 343.6], p 0.0001 | 412.5 [387, 438.8], p 0.0001 | 475.1 [266.9, 750.3], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
