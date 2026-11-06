# R16 SEL descriptive (r16_none_c10_R15_bm0.6): PASS

Candidate r16_none_c10_R15_bm0.6. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.25. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 346.4 | 17.47 | True |
| dashjs_throughput:rebuffer_ratio | 0.002719 | 7.52 | True |
| dashjs_throughput:vmaf_mean | 2.883 | 18.29 | True |
| dashjs_bola:yin_qoe_bitrate | 424.6 | 18.85 | True |
| dashjs_bola:vmaf_mean | 4.562 | 23.74 | True |
| robustmpc:yin_qoe_bitrate | 564 | 35.16 | True |
| robustmpc:rebuffer_ratio | 0.0174 | 20.48 | True |
| robustmpc:vmaf_mean | 1.953 | 19.90 | True |
| fugu:yin_qoe_bitrate | 566.7 | 4.25 | True |
| fugu:rebuffer_ratio | 0.03573 | 21.16 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001217 | 3.30 | - |
| (fugu:vmaf_mean, descriptive) | -0.07345 | -1.15 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -128.7, 95% CI [-151.7, -106]
- vmaf_p5 vs fugu: ML advantage -2.511, 95% CI [-2.883, -2.156]
- ssim_db_mean vs fugu: ML advantage -0.08659, 95% CI [-0.1091, -0.06464]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.64 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4033 | 3687 | 346.4 | [308.6, 385.7] | 19.83 | 17.47 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003644 | 0.006363 | 0.002719 | [0.002018, 0.003442] | 0.0003614 | 7.524 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.34 | 90.46 | 2.883 | [2.577, 3.199] | 0.1577 | 18.29 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4033 | 3609 | 424.6 | [380.9, 469.1] | 22.52 | 18.85 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.34 | 88.78 | 4.562 | [4.196, 4.945] | 0.1922 | 23.74 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4033 | 3469 | 564 | [531.8, 595.7] | 16.04 | 35.16 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003644 | 0.02104 | 0.0174 | [0.01574, 0.01911] | 0.0008493 | 20.48 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.34 | 91.39 | 1.953 | [1.761, 2.148] | 0.09813 | 19.9 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4033 | 3467 | 566.7 | [362.4, 871.3] | 133.4 | 4.248 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003644 | 0.03937 | 0.03573 | [0.03249, 0.03911] | 0.001688 | 21.16 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003644 | 0.004861 | 0.001217 | [0.0004622, 0.001925] | 0.0003689 | 3.299 | 0.00130 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.34 | 93.42 | -0.07345 | [-0.2062, 0.04411] | 0.06382 | -1.151 | 0.87791 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 346.4 [308.6, 385.7] | 39.56 [-3.133, 88.72] | 653.2 [601.6, 706.4] | n/a | 9.394 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002719 [0.002018, 0.003442] | 0.0002083 [8.759e-05, 0.000352] | 0.00523 [0.003856, 0.006607] | n/a | 9.788 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.883 [2.577, 3.199] | 0.3599 [0.08075, 0.7193] | 5.406 [4.951, 5.853] | n/a | 2.883 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 424.6 [380.9, 469.1] | 56.4 [9.918, 110.1] | 792.7 [734.1, 852.5] | n/a | 11.76 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.562 [4.196, 4.945] | 0.5948 [0.2906, 0.9725] | 8.529 [8.043, 9.02] | n/a | 4.562 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 564 [531.8, 595.7] | 239 [212.4, 268] | 888.9 [846, 931.6] | n/a | 16.26 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0174 [0.01574, 0.01911] | 0.001221 [0.0006362, 0.001921] | 0.03357 [0.03087, 0.03633] | n/a | 62.62 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 1.953 [1.761, 2.148] | 0.07902 [0.02393, 0.1417] | 3.827 [3.513, 4.147] | n/a | 1.953 VMAF points (SESOI 2: below) |
| fugu:yin_qoe_bitrate | 566.7 [362.4, 871.3] | 64.35 [44.07, 83.5] | 1069 [662.7, 1654] | n/a | 16.35 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03573 [0.03249, 0.03911] | 0.001125 [0.0005931, 0.00176] | 0.07033 [0.06538, 0.07572] | n/a | 128.6 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 39.56 [-3.133, 88.72] | 0.0002083 [8.759e-05, 0.000352] | 0.3599 [0.08075, 0.7193] | 56.4 [9.918, 110.1] | 0.5948 [0.2906, 0.9725] | 239 [212.4, 268] | 0.001221 [0.0006362, 0.001921] | 0.07902 [0.02393, 0.1417] | 64.35 [44.07, 83.5] | 0.001125 [0.0005931, 0.00176] |
| slow | 600 | 653.2 [601.6, 706.4] | 0.00523 [0.003856, 0.006607] | 5.406 [4.951, 5.853] | 792.7 [734.1, 852.5] | 8.529 [8.043, 9.02] | 888.9 [846, 931.6] | 0.03357 [0.03087, 0.03633] | 3.827 [3.513, 4.147] | 1069 [662.7, 1654] | 0.07033 [0.06538, 0.07572] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4033 [3927, 4142] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 346.4 [308.6, 385.7] | 424.6 [380.9, 469.1] | 564 [531.8, 595.7] | 566.7 [362.4, 871.3] |
| rebuffer_ratio (lower better) | 0.003644 [0.002388, 0.005106] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002719 [0.002018, 0.003442] | 0.001217 [0.0004622, 0.001925] | 0.0174 [0.01574, 0.01911] | 0.03573 [0.03249, 0.03911] |
| vmaf_mean | 93.34 [92.9, 93.77] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.883 [2.577, 3.199] | 4.562 [4.196, 4.945] | 1.953 [1.761, 2.148] | -0.07345 [-0.2062, 0.04411] |
| p1203_o46 | 4.1 [4.064, 4.135] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3424 [0.3143, 0.3704] | 0.4188 [0.385, 0.4534] | 0.4765 [0.4455, 0.5072] | 0.5524 [0.5137, 0.5905] |
| stall_count (lower better) | 0.355 [0.2367, 0.5] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4817 [0.4125, 0.5517] | 0.3083 [0.2492, 0.365] | 1.312 [1.202, 1.424] | 3.35 [3.113, 3.585] |
| stall_duration_s (lower better) | 0.447 [0.2736, 0.6524] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2925 [0.2083, 0.3787] | 0.1232 [0.02945, 0.211] | 1.899 [1.708, 2.098] | 7.311 [3.927, 12.41] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4208 [4108, 4308] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 258.7 [224.9, 294.4] | 323.2 [286.1, 361.7] | 231.5 [208.7, 254.2] | -128.7 [-151.7, -106] |
| switch_count (lower better) | 4.391 [4.176, 4.616] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.665 [1.395, 1.938] | 3.286 [2.917, 3.653] | 8.066 [7.726, 8.408] | 8.743 [8.333, 9.148] |
| switch_magnitude_rungs (lower better) | 7.018 [6.806, 7.233] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.64 [4.173, 5.116] | 8.413 [7.695, 9.14] | 10.25 [9.822, 10.68] | 11.13 [10.56, 11.7] |
| switch_magnitude_kbps (lower better) | 6534 [6343, 6724] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3743 [3331, 4161] | 4968 [4481, 5450] | 1.068e+04 [1.022e+04, 1.114e+04] | 1.274e+04 [1.21e+04, 1.34e+04] |
| yin_qoe_vmaf | 89.13 [88.19, 89.99] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.449 [4.024, 4.888] | 7.093 [6.529, 7.667] | 6.62 [6.104, 7.154] | 15.01 [8.266, 25.14] |
| worst_stall_s (lower better) | 0.1803 [0.135, 0.2332] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.202 [0.1494, 0.258] | 0.1207 [0.06487, 0.1726] | 1.146 [1.018, 1.285] | 1.688 [1.378, 2.083] |
| worst_segment_vmaf | 63.72 [63.12, 64.27] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.157 [6.382, 7.942] | 19.59 [18.35, 20.82] | 5.68 [5.019, 6.342] | 0.3838 [0.1309, 0.6291] |
| vmaf_p5 | 84.21 [83.32, 85.07] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 5.461 [4.66, 6.27] | 15.47 [14.35, 16.57] | 3.937 [3.263, 4.606] | -2.511 [-2.883, -2.156] |
| worst_segment_bitrate_kbps | 558.5 [551.5, 565.3] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 91.92 [82.64, 101.3] | 197.2 [184.6, 209.8] | 89.84 [80.48, 99.12] | 8.791 [5.193, 12.43] |
| worst_switch_step_rungs (lower better) | 3.24 [3.163, 3.317] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.8942 [0.8292, 0.9592] | 1.423 [1.337, 1.509] | 0.6033 [0.5417, 0.6667] | 0.86 [0.805, 0.9159] |
| redownload_bytes (lower better) | 3.137e+05 [2.946e+05, 3.352e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.935e+06 [2.694e+06, 3.176e+06] | 3.084e+06 [2.834e+06, 3.331e+06] | 4.108e+06 [3.848e+06, 4.369e+06] | 2.104e+06 [1.932e+06, 2.274e+06] |
| total_bytes (lower better) | 5.304e+07 [5.179e+07, 5.429e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 9.538e+05 [5.416e+05, 1.35e+06] | -1.458e+04 [-4.189e+05, 3.696e+05] | 2.443e+06 [2.105e+06, 2.779e+06] | 4.834e+06 [4.427e+06, 5.242e+06] |
| ssim_db_mean | 18.96 [18.87, 19.06] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.4009 [0.3576, 0.4464] | 0.5803 [0.5272, 0.6342] | 0.3144 [0.287, 0.3412] | -0.08659 [-0.1091, -0.06464] |
| ssim_db_abs_change (lower better) | 0.6775 [0.6714, 0.684] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1648 [0.1522, 0.1774] | 0.2716 [0.2524, 0.2912] | 0.04022 [0.03088, 0.04961] | -0.002266 [-0.01119, 0.006941] |
| puffer_objective | 18.12 [17.97, 18.26] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.6794 [0.6136, 0.7463] | 0.8957 [0.8152, 0.9776] | 1.113 [1.02, 1.21] | 2.835 [1.485, 4.873] |
| ssim_db_switch_part (lower better) | 0.1576 [0.1538, 0.1617] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1577 [0.145, 0.1708] | 0.2843 [0.2629, 0.3059] | 0.177 [0.1674, 0.1867] | 0.1714 [0.1596, 0.1836] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1975 [0.02798, 0.4475] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.276 (ub 1.499) | 0.8121 (ub 0.9803) | 6.445 (ub 7.184) | 11.53 (ub 12.2) |
| stall_duration_s_p99 | 6.258 [4.012, 28.84] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 3.808 (ub 5.86) | 0.3244 (ub 2.28) | 12.03 (ub 15.34) | 28.53 (ub 41.93) |
| stall_duration_s_max | 59.4 [33.61, 59.4] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 17.28 (ub 17.28) | 15.05 (ub 15.05) | 26.04 (ub 26.04) | 2122 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 2 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 3 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 346.4 [308.6, 385.7], p 0.0001 | 424.6 [380.9, 469.1], p 0.0001 | 564 [531.8, 595.7], p 0.0001 | 566.7 [362.4, 871.3], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 496.1 [447.4, 545.8], p 0.0001 | 623.3 [564.5, 681.6], p 0.0001 | 991 [946, 1036], p 0.0001 | 1076 [861.1, 1390], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 361.6 [322.1, 402.3], p 0.0001 | 429.6 [383.5, 475.5], p 0.0001 | 677.9 [638.4, 717.9], p 0.0001 | 1005 [598.4, 1616], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 280.8 [248.4, 315], p 0.0001 | 343.2 [305.6, 381.4], p 0.0001 | 459.7 [431, 488], p 0.0001 | 496.3 [292, 801.2], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
