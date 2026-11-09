# R19 simulator CONF (r19n, none_j0, 6000 windows): FAIL

Candidate R19_CONF_none_r19n. 6000 windows, 5139 recordings, B=10000, seed 19050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 11.42. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 302.5 | 36.44 | True |
| dashjs_throughput:rebuffer_ratio | 0.002151 | 11.42 | True |
| dashjs_throughput:vmaf_mean | 2.694 | 38.74 | True |
| dashjs_bola:yin_qoe_bitrate | 370.4 | 39.29 | True |
| dashjs_bola:vmaf_mean | 4.046 | 48.79 | True |
| robustmpc:yin_qoe_bitrate | 570 | 69.68 | True |
| robustmpc:rebuffer_ratio | 0.01809 | 36.02 | True |
| robustmpc:vmaf_mean | 2.189 | 41.45 | True |
| fugu:yin_qoe_bitrate | 522.6 | 14.87 | True |
| fugu:rebuffer_ratio | 0.03408 | 42.04 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0008729 | 4.95 | - |
| (fugu:vmaf_mean, descriptive) | 0.3563 | 11.59 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -56.08, 95% CI [-67.15, -44.8]
- vmaf_p5 vs fugu: ML advantage -0.4294, 95% CI [-0.5909, -0.2644]
- ssim_db_abs_change vs fugu: ML advantage -0.014, 95% CI [-0.01816, -0.009852]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.00 | 0.01 | 0.01 | 0.01 | 0.16 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

6000 windows, 5139 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 19050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4097 | 3794 | 302.5 | [286.4, 318.9] | 8.303 | 36.44 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003292 | 0.005443 | 0.002151 | [0.001784, 0.002521] | 0.0001883 | 11.42 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.19 | 90.5 | 2.694 | [2.557, 2.831] | 0.06954 | 38.74 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4097 | 3726 | 370.4 | [352, 388.7] | 9.427 | 39.29 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.19 | 89.14 | 4.046 | [3.883, 4.209] | 0.08292 | 48.79 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4097 | 3527 | 570 | [554, 586.1] | 8.179 | 69.68 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003292 | 0.02138 | 0.01809 | [0.0171, 0.01907] | 0.0005022 | 36.02 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.19 | 91 | 2.189 | [2.088, 2.294] | 0.05282 | 41.45 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4097 | 3574 | 522.6 | [459.6, 597] | 35.16 | 14.87 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003292 | 0.03737 | 0.03408 | [0.03252, 0.0357] | 0.0008107 | 42.04 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003292 | 0.004165 | 0.0008729 | [0.0005241, 0.001215] | 0.0001764 | 4.95 | 0.00010 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.19 | 92.83 | 0.3563 | [0.2958, 0.4158] | 0.03073 | 11.59 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 302.5 [286.4, 318.9] | 31.48 [19.49, 44.63] | 573.6 [549.3, 598.4] | n/a | 7.973 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002151 [0.001784, 0.002521] | 0.0001368 [8.948e-05, 0.000193] | 0.004165 [0.003434, 0.004903] | n/a | 7.744 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.694 [2.557, 2.831] | 0.1374 [0.08245, 0.1991] | 5.251 [5.037, 5.473] | n/a | 2.694 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 370.4 [352, 388.7] | 50.45 [36.08, 66.14] | 690.3 [663.2, 718.2] | n/a | 9.94 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.046 [3.883, 4.209] | 0.32 [0.2496, 0.3963] | 7.772 [7.546, 8.004] | n/a | 4.046 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 570 [554, 586.1] | 244.3 [234.6, 255] | 895.6 [873.4, 918.9] | n/a | 16.16 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01809 [0.0171, 0.01907] | 0.0005171 [0.0003596, 0.0006981] | 0.03566 [0.03409, 0.03728] | n/a | 65.12 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.189 [2.088, 2.294] | 0.1455 [0.1183, 0.1774] | 4.233 [4.067, 4.404] | n/a | 2.189 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 522.6 [459.6, 597] | 136.4 [129.9, 142.8] | 908.8 [784.5, 1055] | n/a | 14.62 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03408 [0.03252, 0.0357] | 0.0006075 [0.0004328, 0.0008081] | 0.06755 [0.06516, 0.07002] | n/a | 122.7 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 3000 | 31.48 [19.49, 44.63] | 0.0001368 [8.948e-05, 0.000193] | 0.1374 [0.08245, 0.1991] | 50.45 [36.08, 66.14] | 0.32 [0.2496, 0.3963] | 244.3 [234.6, 255] | 0.0005171 [0.0003596, 0.0006981] | 0.1455 [0.1183, 0.1774] | 136.4 [129.9, 142.8] | 0.0006075 [0.0004328, 0.0008081] |
| slow | 3000 | 573.6 [549.3, 598.4] | 0.004165 [0.003434, 0.004903] | 5.251 [5.037, 5.473] | 690.3 [663.2, 718.2] | 7.772 [7.546, 8.004] | 895.6 [873.4, 918.9] | 0.03566 [0.03409, 0.03728] | 4.233 [4.067, 4.404] | 908.8 [784.5, 1055] | 0.06755 [0.06516, 0.07002] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4097 [4036, 4156] | 3794 [3726, 3862] | 3726 [3657, 3795] | 3527 [3457, 3595] | 3574 [3466, 3673] | 302.5 [286.4, 318.9] | 370.4 [352, 388.7] | 570 [554, 586.1] | 522.6 [459.6, 597] |
| rebuffer_ratio (lower better) | 0.003292 [0.002729, 0.003904] | 0.005443 [0.004869, 0.006068] | 0.004165 [0.003653, 0.004733] | 0.02138 [0.02028, 0.02251] | 0.03737 [0.03556, 0.03931] | 0.002151 [0.001784, 0.002521] | 0.0008729 [0.0005241, 0.001215] | 0.01809 [0.0171, 0.01907] | 0.03408 [0.03252, 0.0357] |
| vmaf_mean | 93.19 [92.95, 93.42] | 90.5 [90.15, 90.83] | 89.14 [88.79, 89.49] | 91 [90.68, 91.3] | 92.83 [92.57, 93.09] | 2.694 [2.557, 2.831] | 4.046 [3.883, 4.209] | 2.189 [2.088, 2.294] | 0.3563 [0.2958, 0.4158] |
| p1203_o46 | 4.081 [4.06, 4.102] | 3.793 [3.767, 3.819] | 3.736 [3.71, 3.764] | 3.634 [3.604, 3.663] | 3.571 [3.538, 3.604] | 0.2887 [0.2761, 0.3014] | 0.3451 [0.3301, 0.3598] | 0.4476 [0.4316, 0.4642] | 0.5106 [0.4909, 0.5307] |
| stall_count (lower better) | 0.3743 [0.312, 0.4416] | 0.709 [0.6524, 0.7713] | 0.5412 [0.4903, 0.5975] | 1.616 [1.537, 1.701] | 3.397 [3.262, 3.535] | 0.3347 [0.2858, 0.3821] | 0.1668 [0.1219, 0.2099] | 1.242 [1.174, 1.31] | 3.023 [2.905, 3.141] |
| stall_duration_s (lower better) | 0.4183 [0.3275, 0.5217] | 0.632 [0.5447, 0.7305] | 0.4909 [0.409, 0.5849] | 2.396 [2.254, 2.545] | 6.144 [5.051, 7.439] | 0.2137 [0.1653, 0.26] | 0.07257 [0.02199, 0.1171] | 1.978 [1.857, 2.098] | 5.725 [4.698, 6.942] |
| startup_time_s (lower better) | 0.6096 [0.5762, 0.6452] | 0.5832 [0.5532, 0.6146] | 0.5832 [0.5532, 0.6146] | 0.6096 [0.5762, 0.6452] | 0.6096 [0.5762, 0.6452] | -0.0264 [-0.03671, -0.01662] | -0.0264 [-0.03671, -0.01662] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4264 [4206, 4321] | 4029 [3964, 4093] | 3971 [3906, 4036] | 4012 [3949, 4073] | 4320 [4261, 4378] | 235.2 [221.2, 249.5] | 292.5 [277.2, 307.8] | 252.2 [241.2, 263.5] | -56.08 [-67.15, -44.8] |
| switch_count (lower better) | 3.992 [3.876, 4.107] | 5.477 [5.314, 5.637] | 6.758 [6.546, 6.967] | 11.97 [11.75, 12.19] | 12.6 [12.34, 12.87] | 1.485 [1.359, 1.617] | 2.766 [2.592, 2.945] | 7.975 [7.8, 8.156] | 8.612 [8.41, 8.817] |
| switch_magnitude_rungs (lower better) | 6.861 [6.749, 6.971] | 10.41 [10.18, 10.65] | 13.36 [13, 13.7] | 16.5 [16.26, 16.75] | 17.43 [17.11, 17.74] | 3.553 [3.346, 3.765] | 6.496 [6.17, 6.821] | 9.643 [9.427, 9.868] | 10.57 [10.29, 10.85] |
| switch_magnitude_kbps (lower better) | 6271 [6173, 6367] | 9114 [8902, 9327] | 1.009e+04 [9845, 1.034e+04] | 1.59e+04 [1.567e+04, 1.615e+04] | 1.78e+04 [1.747e+04, 1.814e+04] | 2843 [2666, 3023] | 3819 [3607, 4034] | 9633 [9413, 9858] | 1.153e+04 [1.123e+04, 1.185e+04] |
| yin_qoe_vmaf | 88.94 [88.49, 89.37] | 84.99 [84.46, 85.5] | 82.9 [82.36, 83.43] | 81.88 [81.21, 82.52] | 76.54 [73.82, 78.89] | 3.951 [3.755, 4.15] | 6.041 [5.786, 6.293] | 7.065 [6.744, 7.384] | 12.4 [10.34, 14.85] |
| worst_stall_s (lower better) | 0.1809 [0.15, 0.2191] | 0.3277 [0.301, 0.3568] | 0.2761 [0.2518, 0.3012] | 1.338 [1.261, 1.416] | 1.838 [1.686, 2.003] | 0.1468 [0.1118, 0.179] | 0.09519 [0.05872, 0.1271] | 1.157 [1.081, 1.234] | 1.657 [1.516, 1.812] |
| worst_segment_vmaf | 63.39 [63.09, 63.67] | 56.95 [56.42, 57.46] | 45.77 [45.09, 46.44] | 57.82 [57.36, 58.29] | 62.35 [61.97, 62.72] | 6.44 [6.085, 6.809] | 17.61 [16.99, 18.24] | 5.564 [5.251, 5.886] | 1.038 [0.8823, 1.195] |
| vmaf_p5 | 85.33 [84.87, 85.77] | 79.4 [78.73, 80.06] | 70.26 [69.45, 71.1] | 79.91 [79.3, 80.51] | 85.76 [85.24, 86.25] | 5.924 [5.582, 6.274] | 15.06 [14.5, 15.61] | 5.413 [5.115, 5.717] | -0.4294 [-0.5909, -0.2644] |
| worst_segment_bitrate_kbps | 552.3 [548.5, 556] | 473.8 [468, 479.6] | 379.2 [372.3, 386.1] | 468.8 [462.8, 474.8] | 536.1 [531.6, 540.7] | 78.45 [74.41, 82.51] | 173.1 [166.8, 179.4] | 83.47 [79.2, 87.77] | 16.17 [14.38, 17.98] |
| worst_switch_step_rungs (lower better) | 3.513 [3.467, 3.559] | 4.082 [4.04, 4.124] | 4.524 [4.483, 4.563] | 3.863 [3.82, 3.906] | 4.051 [4.011, 4.089] | 0.569 [0.5412, 0.5975] | 1.01 [0.969, 1.052] | 0.35 [0.3225, 0.3785] | 0.5375 [0.5134, 0.5618] |
| redownload_bytes (lower better) | 1.939e+05 [1.88e+05, 2e+05] | 2.747e+06 [2.637e+06, 2.856e+06] | 2.918e+06 [2.802e+06, 3.033e+06] | 3.809e+06 [3.686e+06, 3.93e+06] | 2.083e+06 [2e+06, 2.167e+06] | 2.553e+06 [2.443e+06, 2.663e+06] | 2.725e+06 [2.608e+06, 2.84e+06] | 3.615e+06 [3.492e+06, 3.736e+06] | 1.889e+06 [1.805e+06, 1.974e+06] |
| total_bytes (lower better) | 5.353e+07 [5.28e+07, 5.424e+07] | 5.426e+07 [5.35e+07, 5.5e+07] | 5.342e+07 [5.266e+07, 5.417e+07] | 5.514e+07 [5.443e+07, 5.584e+07] | 5.716e+07 [5.649e+07, 5.782e+07] | 7.281e+05 [5.689e+05, 8.85e+05] | -1.05e+05 [-2.597e+05, 4.889e+04] | 1.608e+06 [1.448e+06, 1.765e+06] | 3.628e+06 [3.43e+06, 3.826e+06] |
| ssim_db_mean | 18.99 [18.93, 19.04] | 18.61 [18.54, 18.68] | 18.46 [18.39, 18.53] | 18.63 [18.57, 18.69] | 18.99 [18.93, 19.04] | 0.3795 [0.3615, 0.3977] | 0.5258 [0.504, 0.5474] | 0.3559 [0.3428, 0.3694] | 0.00415 [-0.006333, 0.01463] |
| ssim_db_abs_change (lower better) | 0.6893 [0.6863, 0.6924] | 0.8244 [0.8192, 0.8297] | 0.9037 [0.8964, 0.911] | 0.7097 [0.7049, 0.7144] | 0.6753 [0.6709, 0.6798] | 0.1351 [0.1296, 0.1407] | 0.2144 [0.2062, 0.2227] | 0.02037 [0.01582, 0.0249] | -0.014 [-0.01816, -0.009852] |
| puffer_objective | 18.15 [18.07, 18.22] | 17.55 [17.46, 17.63] | 17.38 [17.29, 17.47] | 16.98 [16.87, 17.09] | 15.87 [15.34, 16.32] | 0.5974 [0.5667, 0.6283] | 0.765 [0.7291, 0.8012] | 1.167 [1.111, 1.223] | 2.281 [1.87, 2.768] |
| ssim_db_switch_part (lower better) | 0.163 [0.161, 0.165] | 0.2857 [0.28, 0.2914] | 0.3842 [0.3749, 0.3936] | 0.3226 [0.3179, 0.3274] | 0.3204 [0.3146, 0.3262] | 0.1226 [0.1169, 0.1284] | 0.2212 [0.2116, 0.2307] | 0.1596 [0.1548, 0.1645] | 0.1574 [0.1516, 0.1631] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.09563 [0.006048, 0.1976] | 1.306 [1.131, 1.432] | 0.8792 [0.7968, 0.9661] | 7.225 [6.763, 7.63] | 11.65 [11.18, 12.2] | 1.21 (ub 1.307) | 0.7836 (ub 0.8708) | 7.13 (ub 7.45) | 11.56 (ub 11.99) |
| stall_duration_s_p99 | 8.003 [6.309, 10.46] | 9.906 [8.521, 11.47] | 7.688 [6.579, 9.001] | 19.65 [18.1, 21.54] | 33.85 [28.72, 38.54] | 1.903 (ub 3.237) | -0.3147 (ub 1.012) | 11.65 (ub 13.3) | 25.84 (ub 28.54) |
| stall_duration_s_max | 153.2 [79.65, 153.2] | 152.3 [75.34, 152.3] | 152.3 [75.34, 152.3] | 153.2 [73.42, 153.2] | 1789 [881.2, 1789] | -0.8692 (ub 1.196) | -0.8692 (ub 1.196) | 0 (ub 0) | 1636 (ub 1636) |
| startup_time_s_p90 | 1.368 [1.227, 1.518] | 1.37 [1.244, 1.531] | 1.37 [1.244, 1.531] | 1.368 [1.227, 1.518] | 1.368 [1.227, 1.518] | 0.002094 (ub 0.0197) | 0.002094 (ub 0.0197) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.093 [5.374, 7.091] | 5.554 [4.522, 6.314] | 5.554 [4.522, 6.314] | 6.093 [5.374, 7.091] | 6.093 [5.374, 7.091] | -0.5389 (ub -0.1627) | -0.5389 (ub -0.1627) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.99 [18.74, 22.99] | 19.7 [16.04, 19.7] | 19.7 [16.04, 19.7] | 22.99 [18.74, 22.99] | 22.99 [18.74, 22.99] | -3.295 (ub -0.1614) | -3.295 (ub -0.1614) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / startup_time_s / dashjs_throughput: ML advantage -0.0264, p 1.2e-07, Holm 9.7e-06
- pooled / startup_time_s / dashjs_bola: ML advantage -0.0264, p 1.2e-07, Holm 9.7e-06
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 302.5 [286.4, 318.9], p 0.0001 | 370.4 [352, 388.7], p 0.0001 | 570 [554, 586.1], p 0.0001 | 522.6 [459.6, 597], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 416.2 [395.3, 437.1], p 0.0001 | 523.2 [498, 547.6], p 0.0001 | 955.3 [933.3, 978], p 0.0001 | 983.8 [915.7, 1063], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 313.8 [296.5, 331.3], p 0.0001 | 373.2 [353.9, 392.4], p 0.0001 | 688.6 [667.3, 709.9], p 0.0001 | 866.1 [742.4, 1013], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 246.9 [233.1, 261], p 0.0001 | 301.2 [285.5, 316.7], p 0.0001 | 469.3 [455.1, 483.6], p 0.0001 | 452.5 [389.7, 526.9], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
