# R15 SEL development gate (ho_k1; SEL rows, results_standin dir): PASS  [title corrected; content unchanged]

Candidate ho_k1. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git 6f48192f (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 4.33. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 358 | 17.71 | True |
| dashjs_throughput:rebuffer_ratio | 0.002631 | 6.52 | True |
| dashjs_throughput:vmaf_mean | 3.002 | 18.63 | True |
| dashjs_bola:yin_qoe_bitrate | 436.2 | 18.86 | True |
| dashjs_bola:vmaf_mean | 4.68 | 23.83 | True |
| robustmpc:yin_qoe_bitrate | 575.6 | 34.58 | True |
| robustmpc:rebuffer_ratio | 0.01731 | 19.79 | True |
| robustmpc:vmaf_mean | 2.071 | 20.19 | True |
| fugu:yin_qoe_bitrate | 578.3 | 4.33 | True |
| fugu:rebuffer_ratio | 0.03564 | 21.24 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.001129 | 2.68 | - |
| (fugu:vmaf_mean, descriptive) | 0.04496 | 0.69 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -117.2, 95% CI [-140.2, -94.43]
- vmaf_p5 vs fugu: ML advantage -1.326, 95% CI [-1.635, -1.017]
- ssim_db_mean vs fugu: ML advantage -0.06975, 95% CI [-0.09231, -0.04749]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.93 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4045 | 3687 | 358 | [319.4, 398] | 20.21 | 17.71 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003732 | 0.006363 | 0.002631 | [0.00184, 0.003422] | 0.0004036 | 6.519 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.46 | 90.46 | 3.002 | [2.688, 3.323] | 0.1611 | 18.63 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4045 | 3609 | 436.2 | [390.9, 481.8] | 23.12 | 18.86 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.46 | 88.78 | 4.68 | [4.302, 5.069] | 0.1964 | 23.83 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4045 | 3469 | 575.6 | [542.5, 608.9] | 16.64 | 34.58 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003732 | 0.02104 | 0.01731 | [0.01559, 0.01906] | 0.0008746 | 19.79 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.46 | 91.39 | 2.071 | [1.87, 2.274] | 0.1026 | 20.19 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4045 | 3467 | 578.3 | [373.2, 884.3] | 133.5 | 4.331 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003732 | 0.03937 | 0.03564 | [0.03242, 0.03901] | 0.001678 | 21.24 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003732 | 0.004861 | 0.001129 | [0.0002645, 0.001925] | 0.0004213 | 2.68 | 0.00680 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.46 | 93.42 | 0.04496 | [-0.08945, 0.1662] | 0.0652 | 0.6895 | 0.23918 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 358 [319.4, 398] | 33.24 [-9.412, 83.06] | 682.7 [630.2, 736.7] | n/a | 9.709 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.002631 [0.00184, 0.003422] | 0.0002403 [0.0001283, 0.0003746] | 0.005022 [0.003458, 0.006545] | n/a | 9.472 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.002 [2.688, 3.323] | 0.3267 [0.04779, 0.6861] | 5.676 [5.215, 6.133] | n/a | 3.002 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 436.2 [390.9, 481.8] | 50.08 [2.839, 104.6] | 822.3 [761.8, 884.3] | n/a | 12.09 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.68 [4.302, 5.069] | 0.5616 [0.2549, 0.942] | 8.799 [8.302, 9.299] | n/a | 4.68 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 575.6 [542.5, 608.9] | 232.7 [205.3, 262.9] | 918.5 [873.9, 963] | n/a | 16.59 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01731 [0.01559, 0.01906] | 0.001253 [0.0006718, 0.001956] | 0.03336 [0.03055, 0.03628] | n/a | 62.31 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.071 [1.87, 2.274] | 0.04582 [-0.009812, 0.1083] | 4.097 [3.772, 4.431] | n/a | 2.071 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 578.3 [373.2, 884.3] | 58.03 [37.97, 77.07] | 1099 [691.6, 1682] | n/a | 16.68 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03564 [0.03242, 0.03901] | 0.001157 [0.0006125, 0.001806] | 0.07012 [0.06526, 0.07549] | n/a | 128.3 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | 33.24 [-9.412, 83.06] | 0.0002403 [0.0001283, 0.0003746] | 0.3267 [0.04779, 0.6861] | 50.08 [2.839, 104.6] | 0.5616 [0.2549, 0.942] | 232.7 [205.3, 262.9] | 0.001253 [0.0006718, 0.001956] | 0.04582 [-0.009812, 0.1083] | 58.03 [37.97, 77.07] | 0.001157 [0.0006125, 0.001806] |
| slow | 600 | 682.7 [630.2, 736.7] | 0.005022 [0.003458, 0.006545] | 5.676 [5.215, 6.133] | 822.3 [761.8, 884.3] | 8.799 [8.302, 9.299] | 918.5 [873.9, 963] | 0.03336 [0.03055, 0.03628] | 4.097 [3.772, 4.431] | 1099 [691.6, 1682] | 0.07012 [0.06526, 0.07549] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4045 [3940, 4153] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 358 [319.4, 398] | 436.2 [390.9, 481.8] | 575.6 [542.5, 608.9] | 578.3 [373.2, 884.3] |
| rebuffer_ratio (lower better) | 0.003732 [0.002405, 0.005286] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.002631 [0.00184, 0.003422] | 0.001129 [0.0002645, 0.001925] | 0.01731 [0.01559, 0.01906] | 0.03564 [0.03242, 0.03901] |
| vmaf_mean | 93.46 [93.03, 93.88] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 3.002 [2.688, 3.323] | 4.68 [4.302, 5.069] | 2.071 [1.87, 2.274] | 0.04496 [-0.08945, 0.1662] |
| p1203_o46 | 4.112 [4.076, 4.147] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.354 [0.3253, 0.3827] | 0.4304 [0.3959, 0.4661] | 0.4881 [0.456, 0.5198] | 0.564 [0.5248, 0.6032] |
| stall_count (lower better) | 0.3675 [0.245, 0.5192] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.4692 [0.3933, 0.5442] | 0.2958 [0.2283, 0.3608] | 1.3 [1.186, 1.417] | 3.337 [3.102, 3.574] |
| stall_duration_s (lower better) | 0.467 [0.2803, 0.6904] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.2725 [0.1756, 0.3653] | 0.1032 [-0.006149, 0.203] | 1.879 [1.681, 2.083] | 7.291 [3.899, 12.39] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4219 [4121, 4319] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 270.2 [236.3, 305.9] | 334.8 [296.5, 373.8] | 243.1 [219.5, 266.7] | -117.2 [-140.2, -94.43] |
| switch_count (lower better) | 4.337 [4.127, 4.553] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 1.719 [1.455, 1.982] | 3.34 [2.973, 3.7] | 8.12 [7.775, 8.459] | 8.797 [8.387, 9.202] |
| switch_magnitude_rungs (lower better) | 6.941 [6.739, 7.147] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.717 [4.256, 5.188] | 8.49 [7.767, 9.221] | 10.33 [9.904, 10.76] | 11.21 [10.64, 11.78] |
| switch_magnitude_kbps (lower better) | 6471 [6291, 6658] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3806 [3397, 4224] | 5031 [4546, 5516] | 1.074e+04 [1.029e+04, 1.119e+04] | 1.281e+04 [1.217e+04, 1.345e+04] |
| yin_qoe_vmaf | 89.21 [88.24, 90.08] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.535 [4.099, 4.993] | 7.18 [6.604, 7.77] | 6.707 [6.177, 7.251] | 15.09 [8.352, 25.2] |
| worst_stall_s (lower better) | 0.1778 [0.128, 0.2343] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.2045 [0.1527, 0.2578] | 0.1232 [0.0717, 0.1743] | 1.148 [1.019, 1.288] | 1.691 [1.386, 2.08] |
| worst_segment_vmaf | 63.91 [63.32, 64.46] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.354 [6.558, 8.159] | 19.78 [18.54, 21.02] | 5.877 [5.206, 6.552] | 0.5805 [0.3188, 0.8373] |
| vmaf_p5 | 85.4 [84.55, 86.21] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 6.646 [5.839, 7.475] | 16.65 [15.49, 17.81] | 5.122 [4.463, 5.787] | -1.326 [-1.635, -1.017] |
| worst_segment_bitrate_kbps | 562 [555, 568.6] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 95.37 [85.93, 104.8] | 200.6 [188.1, 213.2] | 93.28 [83.71, 102.7] | 12.24 [8.971, 15.69] |
| worst_switch_step_rungs (lower better) | 3.209 [3.134, 3.284] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 0.925 [0.8633, 0.9867] | 1.453 [1.368, 1.538] | 0.6342 [0.5742, 0.695] | 0.8908 [0.8375, 0.945] |
| redownload_bytes (lower better) | 3.477e+05 [3.283e+05, 3.674e+05] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | 2.901e+06 [2.653e+06, 3.148e+06] | 3.05e+06 [2.796e+06, 3.3e+06] | 4.074e+06 [3.812e+06, 4.339e+06] | 2.07e+06 [1.894e+06, 2.245e+06] |
| total_bytes (lower better) | 5.314e+07 [5.189e+07, 5.44e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | 8.526e+05 [4.448e+05, 1.251e+06] | -1.158e+05 [-5.23e+05, 2.768e+05] | 2.341e+06 [2e+06, 2.684e+06] | 4.733e+06 [4.325e+06, 5.149e+06] |
| ssim_db_mean | 18.98 [18.89, 19.07] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.4178 [0.3733, 0.464] | 0.5971 [0.5428, 0.6525] | 0.3312 [0.3026, 0.3595] | -0.06975 [-0.09231, -0.04749] |
| ssim_db_abs_change (lower better) | 0.6789 [0.673, 0.6854] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1634 [0.1507, 0.1761] | 0.2702 [0.2506, 0.2896] | 0.03879 [0.02949, 0.04809] | -0.003694 [-0.01277, 0.005574] |
| puffer_objective | 18.13 [17.98, 18.27] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.6868 [0.6189, 0.7564] | 0.9032 [0.8196, 0.9878] | 1.121 [1.024, 1.22] | 2.843 [1.493, 4.877] |
| ssim_db_switch_part (lower better) | 0.1592 [0.1558, 0.1628] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1561 [0.1435, 0.1689] | 0.2827 [0.2614, 0.3042] | 0.1754 [0.1659, 0.1849] | 0.1698 [0.158, 0.1818] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0 [0, 0.1815] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 1.473 (ub 1.629) | 1.01 (ub 1.079) | 6.643 (ub 7.325) | 11.73 (ub 12.34) |
| stall_duration_s_p99 | 8.004 [4.792, 32.19] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | 2.062 (ub 4.895) | -1.422 (ub 1.272) | 10.28 (ub 14.53) | 26.79 (ub 40.08) |
| stall_duration_s_max | 67.66 [33.74, 67.66] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 9.014 (ub 9.014) | 6.779 (ub 6.779) | 17.77 (ub 17.77) | 2114 (ub 2138) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 358 [319.4, 398], p 0.0001 | 436.2 [390.9, 481.8], p 0.0001 | 575.6 [542.5, 608.9], p 0.0001 | 578.3 [373.2, 884.3], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 510.2 [461.1, 560.8], p 0.0001 | 637.4 [577, 697.3], p 0.0001 | 1005 [959.5, 1051], p 0.0001 | 1091 [875.5, 1403], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 372 [331.3, 414], p 0.0001 | 440 [392.4, 487.6], p 0.0001 | 688.3 [647.2, 730], p 0.0001 | 1016 [609.2, 1627], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 293.5 [260.2, 328.1], p 0.0001 | 355.8 [317, 394.6], p 0.0001 | 472.4 [442.9, 501.8], p 0.0001 | 509 [304.9, 814.4], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
