# R15 SEL development gate (s2d_r150; SEL rows, results_standin dir): PASS  [title corrected; content unchanged]

Candidate s2d_r150. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.35. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 360.9 | 17.87 | True |
| dashjs_throughput:rebuffer_ratio | 0.002825 | 7.41 | True |
| dashjs_throughput:vmaf_mean | 2.995 | 18.59 | True |
| dashjs_bola:yin_qoe_bitrate | 439.1 | 19.01 | True |
| dashjs_bola:vmaf_mean | 4.674 | 23.86 | True |
| robustmpc:yin_qoe_bitrate | 578.5 | 34.13 | True |
| robustmpc:rebuffer_ratio | 0.0175 | 20.25 | True |
| robustmpc:vmaf_mean | 2.065 | 20.19 | True |
| fugu:yin_qoe_bitrate | 581.2 | 4.35 | True |
| fugu:rebuffer_ratio | 0.03583 | 21.27 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001323 | 3.48 | - |
| (fugu:vmaf_mean, descriptive) | 0.03834 | 0.59 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -115.3, 95% CI [-138.4, -92.4]
- vmaf_p5 vs fugu: ML advantage -1.433, 95% CI [-1.77, -1.1]
- ssim_db_mean vs fugu: ML advantage -0.06963, 95% CI [-0.09224, -0.04749]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.55 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4048 | 3687 | 360.9 | [322.3, 400.9] | 20.2 | 17.87 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003538 | 0.006363 | 0.002825 | [0.002075, 0.003563] | 0.000381 | 7.414 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.45 | 90.46 | 2.995 | [2.687, 3.32] | 0.1611 | 18.59 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4048 | 3609 | 439.1 | [394.1, 484.7] | 23.09 | 19.01 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.45 | 88.78 | 4.674 | [4.3, 5.063] | 0.1959 | 23.86 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4048 | 3469 | 578.5 | [544.9, 612.4] | 16.95 | 34.13 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003538 | 0.02104 | 0.0175 | [0.0158, 0.01922] | 0.0008642 | 20.25 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.45 | 91.39 | 2.065 | [1.865, 2.267] | 0.1023 | 20.19 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4048 | 3467 | 581.2 | [376.8, 887] | 133.5 | 4.353 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003538 | 0.03937 | 0.03583 | [0.03261, 0.03921] | 0.001685 | 21.27 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003538 | 0.004861 | 0.001323 | [0.0005492, 0.002044] | 0.0003798 | 3.484 | 0.00070 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.45 | 93.42 | 0.03834 | [-0.09609, 0.159] | 0.06483 | 0.5914 | 0.26977 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 360.9 [322.3, 400.9] | 31.79 [-10.63, 81.18] | 690 [637.7, 743.9] | n/a | 9.788 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002825 [0.002075, 0.003563] | 0.0002265 [0.0001152, 0.000361] | 0.005424 [0.003947, 0.006883] | n/a | 10.17 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.995 [2.687, 3.32] | 0.3273 [0.04714, 0.687] | 5.663 [5.2, 6.117] | n/a | 2.995 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 439.1 [394.1, 484.7] | 48.64 [2.247, 102.9] | 829.5 [769.2, 890.5] | n/a | 12.17 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.674 [4.3, 5.063] | 0.5622 [0.2574, 0.9419] | 8.786 [8.293, 9.283] | n/a | 4.674 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 578.5 [544.9, 612.4] | 231.2 [203.3, 261.2] | 925.8 [880.3, 971.3] | n/a | 16.67 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0175 [0.0158, 0.01922] | 0.00124 [0.000659, 0.001939] | 0.03376 [0.03097, 0.03661] | n/a | 63.01 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.065 [1.865, 2.267] | 0.04645 [-0.009255, 0.1101] | 4.083 [3.758, 4.411] | n/a | 2.065 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 581.2 [376.8, 887] | 56.58 [35.63, 76.04] | 1106 [700.1, 1688] | n/a | 16.77 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03583 [0.03261, 0.03921] | 0.001143 [0.0006067, 0.001785] | 0.07052 [0.06561, 0.07586] | n/a | 129 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 31.79 [-10.63, 81.18] | 0.0002265 [0.0001152, 0.000361] | 0.3273 [0.04714, 0.687] | 48.64 [2.247, 102.9] | 0.5622 [0.2574, 0.9419] | 231.2 [203.3, 261.2] | 0.00124 [0.000659, 0.001939] | 0.04645 [-0.009255, 0.1101] | 56.58 [35.63, 76.04] | 0.001143 [0.0006067, 0.001785] |
| slow | 600 | 690 [637.7, 743.9] | 0.005424 [0.003947, 0.006883] | 5.663 [5.2, 6.117] | 829.5 [769.2, 890.5] | 8.786 [8.293, 9.283] | 925.8 [880.3, 971.3] | 0.03376 [0.03097, 0.03661] | 4.083 [3.758, 4.411] | 1106 [700.1, 1688] | 0.07052 [0.06561, 0.07586] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4048 [3942, 4156] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 360.9 [322.3, 400.9] | 439.1 [394.1, 484.7] | 578.5 [544.9, 612.4] | 581.2 [376.8, 887] |
| rebuffer_ratio (lower better) | 0.003538 [0.002269, 0.004998] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002825 [0.002075, 0.003563] | 0.001323 [0.0005492, 0.002044] | 0.0175 [0.0158, 0.01922] | 0.03583 [0.03261, 0.03921] |
| vmaf_mean | 93.45 [93.02, 93.87] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 2.995 [2.687, 3.32] | 4.674 [4.3, 5.063] | 2.065 [1.865, 2.267] | 0.03834 [-0.09609, 0.159] |
| p1203_o46 | 4.111 [4.075, 4.146] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3532 [0.3247, 0.3817] | 0.4295 [0.395, 0.4651] | 0.4872 [0.4553, 0.5188] | 0.5632 [0.5242, 0.6025] |
| stall_count (lower better) | 0.3608 [0.24, 0.5067] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4758 [0.4025, 0.5483] | 0.3025 [0.2392, 0.3633] | 1.307 [1.195, 1.421] | 3.344 [3.107, 3.583] |
| stall_duration_s (lower better) | 0.4378 [0.2636, 0.6454] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.3016 [0.2123, 0.3899] | 0.1324 [0.03468, 0.2229] | 1.908 [1.711, 2.11] | 7.32 [3.927, 12.42] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4221 [4121, 4321] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 272.1 [238.1, 307.9] | 336.7 [298.5, 376] | 245 [220.6, 269.2] | -115.3 [-138.4, -92.4] |
| switch_count (lower better) | 4.416 [4.197, 4.639] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.64 [1.374, 1.908] | 3.261 [2.893, 3.628] | 8.041 [7.697, 8.385] | 8.718 [8.314, 9.117] |
| switch_magnitude_rungs (lower better) | 7.009 [6.805, 7.225] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.648 [4.183, 5.12] | 8.422 [7.694, 9.158] | 10.26 [9.829, 10.69] | 11.14 [10.58, 11.7] |
| switch_magnitude_kbps (lower better) | 6514 [6333, 6699] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3763 [3347, 4189] | 4988 [4499, 5470] | 1.07e+04 [1.024e+04, 1.116e+04] | 1.276e+04 [1.212e+04, 1.341e+04] |
| yin_qoe_vmaf | 89.26 [88.31, 90.11] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.579 [4.145, 5.031] | 7.223 [6.655, 7.808] | 6.75 [6.213, 7.295] | 15.13 [8.384, 25.29] |
| worst_stall_s (lower better) | 0.155 [0.1124, 0.2048] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.2273 [0.1753, 0.2811] | 0.146 [0.09501, 0.1945] | 1.171 [1.041, 1.311] | 1.713 [1.404, 2.106] |
| worst_segment_vmaf | 63.93 [63.35, 64.47] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.368 [6.575, 8.169] | 19.8 [18.56, 21.03] | 5.891 [5.212, 6.568] | 0.5946 [0.3414, 0.842] |
| vmaf_p5 | 85.29 [84.45, 86.11] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 6.539 [5.742, 7.369] | 16.55 [15.39, 17.68] | 5.016 [4.36, 5.679] | -1.433 [-1.77, -1.1] |
| worst_segment_bitrate_kbps | 561 [554.1, 567.8] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 94.43 [85.12, 103.9] | 199.7 [187.1, 212.3] | 92.34 [82.86, 101.7] | 11.3 [7.853, 14.87] |
| worst_switch_step_rungs (lower better) | 3.198 [3.123, 3.275] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.9358 [0.8725, 0.9992] | 1.464 [1.377, 1.55] | 0.645 [0.585, 0.7058] | 0.9017 [0.8467, 0.9567] |
| redownload_bytes (lower better) | 3.443e+05 [3.26e+05, 3.639e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.904e+06 [2.658e+06, 3.152e+06] | 3.054e+06 [2.798e+06, 3.307e+06] | 4.078e+06 [3.815e+06, 4.341e+06] | 2.073e+06 [1.896e+06, 2.249e+06] |
| total_bytes (lower better) | 5.315e+07 [5.19e+07, 5.442e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 8.374e+05 [4.309e+05, 1.236e+06] | -1.31e+05 [-5.404e+05, 2.556e+05] | 2.326e+06 [1.979e+06, 2.674e+06] | 4.718e+06 [4.314e+06, 5.131e+06] |
| ssim_db_mean | 18.98 [18.89, 19.07] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.4179 [0.3739, 0.4641] | 0.5972 [0.5428, 0.6523] | 0.3313 [0.3029, 0.3598] | -0.06963 [-0.09224, -0.04749] |
| ssim_db_abs_change (lower better) | 0.6788 [0.6726, 0.6853] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1635 [0.1508, 0.1762] | 0.2704 [0.2509, 0.2898] | 0.03895 [0.02947, 0.04833] | -0.003542 [-0.01276, 0.005854] |
| puffer_objective | 18.14 [17.99, 18.28] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.6988 [0.6313, 0.7679] | 0.9151 [0.8329, 0.998] | 1.133 [1.036, 1.23] | 2.855 [1.502, 4.892] |
| ssim_db_switch_part (lower better) | 0.16 [0.1562, 0.1639] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1553 [0.1427, 0.1682] | 0.2819 [0.2606, 0.3034] | 0.1746 [0.165, 0.1842] | 0.169 [0.1573, 0.181] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.01943 [0, 0.2414] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.454 (ub 1.604) | 0.9901 (ub 1.072) | 6.623 (ub 7.308) | 11.71 (ub 12.32) |
| stall_duration_s_p99 | 9.046 [4.382, 26.62] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 1.019 (ub 5.042) | -2.464 (ub 1.558) | 9.241 (ub 14.53) | 25.75 (ub 41.04) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 360.9 [322.3, 400.9], p 0.0001 | 439.1 [394.1, 484.7], p 0.0001 | 578.5 [544.9, 612.4], p 0.0001 | 581.2 [376.8, 887], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 511.4 [461.8, 561.3], p 0.0001 | 638.6 [578.6, 697.9], p 0.0001 | 1006 [960.4, 1053], p 0.0001 | 1092 [875.9, 1406], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 376.7 [335.9, 418.6], p 0.0001 | 444.7 [397.4, 492.2], p 0.0001 | 693 [651.6, 734.5], p 0.0001 | 1020 [613.3, 1632], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 296.2 [263, 331], p 0.0001 | 358.6 [320.2, 397.7], p 0.0001 | 475.1 [445.3, 505.1], p 0.0001 | 511.8 [307.7, 817.5], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
