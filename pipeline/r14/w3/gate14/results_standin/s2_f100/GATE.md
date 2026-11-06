# R15 SEL development gate (s2_f100; SEL rows, results_standin dir): FAIL  [title corrected; content unchanged]

Candidate s2_f100. 1200 windows, 1200 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 3.72. analysis14 gate: primary_all_rejected True, secondary_ok False (4 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 461.5 | 18.75 | True |
| dashjs_throughput:rebuffer_ratio | 0.001525 | 3.72 | True |
| dashjs_throughput:vmaf_mean | 3.077 | 18.75 | True |
| dashjs_bola:yin_qoe_bitrate | 539.7 | 19.51 | True |
| dashjs_bola:vmaf_mean | 4.755 | 23.89 | True |
| robustmpc:yin_qoe_bitrate | 679.1 | 32.15 | True |
| robustmpc:rebuffer_ratio | 0.0162 | 18.82 | True |
| robustmpc:vmaf_mean | 2.146 | 20.35 | True |
| fugu:yin_qoe_bitrate | 681.8 | 5.12 | True |
| fugu:rebuffer_ratio | 0.03453 | 21.06 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 2.264e-05 | 0.05 | - |
| (fugu:vmaf_mean, descriptive) | 0.1199 | 1.87 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- vmaf_p5 vs fugu: ML advantage -2.58, 95% CI [-2.904, -2.254]
- redownload_bytes vs fugu: ML advantage -1.028e+06, 95% CI [-1.376e+06, -6.88e+05]
- total_bytes vs dashjs_throughput: ML advantage -3.86e+06, 95% CI [-4.258e+06, -3.48e+06]
- total_bytes vs dashjs_bola: ML advantage -4.828e+06, 95% CI [-5.236e+06, -4.441e+06]
- total_bytes vs robustmpc: ML advantage -2.371e+06, 95% CI [-2.694e+06, -2.043e+06]
- ssim_db_abs_change vs fugu: ML advantage -0.02122, 95% CI [-0.02982, -0.01242]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 1.30 | 0.06 | 0.61 | 0.03 | 0.26 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

1200 windows, 1200 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 4148 | 3687 | 461.5 | [413.7, 510.4] | 24.61 | 18.75 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004838 | 0.006363 | 0.001525 | [0.0007323, 0.002317] | 0.0004094 | 3.724 | 0.00040 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 93.54 | 90.46 | 3.077 | [2.761, 3.402] | 0.1641 | 18.75 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4148 | 3609 | 539.7 | [485.6, 594.4] | 27.67 | 19.51 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 93.54 | 88.78 | 4.755 | [4.374, 5.15] | 0.199 | 23.89 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4148 | 3469 | 679.1 | [637.9, 720.5] | 21.12 | 32.15 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004838 | 0.02104 | 0.0162 | [0.01452, 0.01791] | 0.000861 | 18.82 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 93.54 | 91.39 | 2.146 | [1.942, 2.356] | 0.1055 | 20.35 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4148 | 3467 | 681.8 | [476.2, 985] | 133.2 | 5.117 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004838 | 0.03937 | 0.03453 | [0.0314, 0.03786] | 0.00164 | 21.06 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004838 | 0.004861 | 2.264e-05 | [-0.0008464, 0.0008306] | 0.0004272 | 0.05299 | 0.46215 | n/a | n/a |
| fugu | vmaf_mean | superiority | 93.54 | 93.42 | 0.1199 | [-0.01158, 0.2395] | 0.06416 | 1.869 | 0.03550 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 461.5 [413.7, 510.4] | -7.016 [-54.37, 46.5] | 930 [866.4, 995.1] | n/a | 12.52 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001525 [0.0007323, 0.002317] | 0.0002313 [0.0001183, 0.0003675] | 0.002818 [0.001165, 0.004411] | n/a | 5.488 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 3.077 [2.761, 3.402] | 0.2112 [-0.07111, 0.5734] | 5.942 [5.476, 6.4] | n/a | 3.077 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 539.7 [485.6, 594.4] | 9.828 [-41.13, 67.68] | 1069 [997.2, 1143] | n/a | 14.95 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.755 [4.374, 5.15] | 0.4461 [0.1381, 0.829] | 9.065 [8.576, 9.559] | n/a | 4.755 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 679.1 [637.9, 720.5] | 192.4 [161.3, 225.5] | 1166 [1112, 1221] | n/a | 19.57 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0162 [0.01452, 0.01791] | 0.001244 [0.0006614, 0.001946] | 0.03116 [0.02827, 0.03408] | n/a | 58.32 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.146 [1.942, 2.356] | -0.06966 [-0.1278, -0.004904] | 4.362 [4.039, 4.694] | n/a | 2.146 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 681.8 [476.2, 985] | 17.77 [1.54, 34.91] | 1346 [942.2, 1930] | n/a | 19.67 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03453 [0.0314, 0.03786] | 0.001148 [0.0006098, 0.001793] | 0.06792 [0.06312, 0.07324] | n/a | 124.3 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 600 | -7.016 [-54.37, 46.5] | 0.0002313 [0.0001183, 0.0003675] | 0.2112 [-0.07111, 0.5734] | 9.828 [-41.13, 67.68] | 0.4461 [0.1381, 0.829] | 192.4 [161.3, 225.5] | 0.001244 [0.0006614, 0.001946] | -0.06966 [-0.1278, -0.004904] | 17.77 [1.54, 34.91] | 0.001148 [0.0006098, 0.001793] |
| slow | 600 | 930 [866.4, 995.1] | 0.002818 [0.001165, 0.004411] | 5.942 [5.476, 6.4] | 1069 [997.2, 1143] | 9.065 [8.576, 9.559] | 1166 [1112, 1221] | 0.03116 [0.02827, 0.03408] | 4.362 [4.039, 4.694] | 1346 [942.2, 1930] | 0.06792 [0.06312, 0.07324] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4148 [4046, 4253] | 3687 [3564, 3813] | 3609 [3483, 3738] | 3469 [3347, 3594] | 3467 [3125, 3729] | 461.5 [413.7, 510.4] | 539.7 [485.6, 594.4] | 679.1 [637.9, 720.5] | 681.8 [476.2, 985] |
| rebuffer_ratio (lower better) | 0.004838 [0.003442, 0.006429] | 0.006363 [0.004978, 0.007987] | 0.004861 [0.003638, 0.006336] | 0.02104 [0.01891, 0.02328] | 0.03937 [0.03544, 0.0435] | 0.001525 [0.0007323, 0.002317] | 2.264e-05 [-0.0008464, 0.0008306] | 0.0162 [0.01452, 0.01791] | 0.03453 [0.0314, 0.03786] |
| vmaf_mean | 93.54 [93.11, 93.94] | 90.46 [89.82, 91.09] | 88.78 [88.1, 89.46] | 91.39 [90.82, 91.94] | 93.42 [92.98, 93.84] | 3.077 [2.761, 3.402] | 4.755 [4.374, 5.15] | 2.146 [1.942, 2.356] | 0.1199 [-0.01158, 0.2395] |
| p1203_o46 | 4.092 [4.054, 4.129] | 3.758 [3.708, 3.807] | 3.681 [3.629, 3.734] | 3.624 [3.572, 3.676] | 3.548 [3.489, 3.607] | 0.3343 [0.3053, 0.3634] | 0.4106 [0.3761, 0.446] | 0.4683 [0.4367, 0.4999] | 0.5443 [0.5051, 0.5833] |
| stall_count (lower better) | 0.5067 [0.3708, 0.665] | 0.8367 [0.7058, 0.9925] | 0.6633 [0.5433, 0.8125] | 1.667 [1.51, 1.838] | 3.705 [3.422, 3.996] | 0.33 [0.2442, 0.4133] | 0.1567 [0.07417, 0.2333] | 1.161 [1.041, 1.282] | 3.198 [2.969, 3.428] |
| stall_duration_s (lower better) | 0.5862 [0.3938, 0.8148] | 0.7395 [0.5437, 0.9778] | 0.5702 [0.3939, 0.79] | 2.346 [2.069, 2.65] | 7.758 [4.283, 12.97] | 0.1533 [0.05964, 0.2445] | -0.01597 [-0.1275, 0.08276] | 1.76 [1.566, 1.959] | 7.171 [3.789, 12.25] |
| startup_time_s (lower better) | 0.5852 [0.5113, 0.6711] | 0.5464 [0.4884, 0.6117] | 0.5464 [0.4884, 0.6117] | 0.5852 [0.5113, 0.6711] | 0.5852 [0.5113, 0.6711] | -0.03876 [-0.07286, -0.01027] | -0.03876 [-0.07286, -0.01027] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4341 [4247, 4437] | 3949 [3835, 4065] | 3884 [3768, 4005] | 3976 [3867, 4086] | 4336 [4235, 4438] | 392.5 [350.7, 435.2] | 457 [411.4, 503.9] | 365.3 [335.2, 395.6] | 5.083 [-15.72, 25.4] |
| switch_count (lower better) | 5.152 [4.928, 5.382] | 6.056 [5.73, 6.383] | 7.677 [7.232, 8.117] | 12.46 [12.04, 12.87] | 13.13 [12.62, 13.65] | 0.9042 [0.6133, 1.193] | 2.525 [2.134, 2.918] | 7.305 [6.952, 7.657] | 7.982 [7.589, 8.38] |
| switch_magnitude_rungs (lower better) | 7.615 [7.357, 7.874] | 11.66 [11.14, 12.18] | 15.43 [14.64, 16.22] | 17.27 [16.8, 17.74] | 18.15 [17.51, 18.78] | 4.043 [3.575, 4.518] | 7.816 [7.088, 8.551] | 9.655 [9.227, 10.09] | 10.53 [9.998, 11.08] |
| switch_magnitude_kbps (lower better) | 7105 [6894, 7321] | 1.028e+04 [9805, 1.075e+04] | 1.15e+04 [1.094e+04, 1.205e+04] | 1.721e+04 [1.671e+04, 1.771e+04] | 1.928e+04 [1.859e+04, 1.998e+04] | 3171 [2754, 3596] | 4397 [3907, 4881] | 1.01e+04 [9644, 1.057e+04] | 1.217e+04 [1.156e+04, 1.279e+04] |
| yin_qoe_vmaf | 89 [88.01, 89.89] | 84.68 [83.57, 85.72] | 82.03 [80.9, 83.14] | 82.51 [81.29, 83.69] | 74.12 [63.45, 81.43] | 4.318 [3.889, 4.764] | 6.963 [6.387, 7.549] | 6.49 [5.972, 7.016] | 14.87 [8.134, 24.98] |
| worst_stall_s (lower better) | 0.23 [0.1796, 0.2852] | 0.3823 [0.3224, 0.4449] | 0.301 [0.2532, 0.3519] | 1.326 [1.181, 1.482] | 1.868 [1.542, 2.277] | 0.1523 [0.09847, 0.2075] | 0.07101 [0.01799, 0.1228] | 1.096 [0.9655, 1.238] | 1.638 [1.332, 2.028] |
| worst_segment_vmaf | 63.77 [63.17, 64.32] | 56.56 [55.53, 57.57] | 44.13 [42.85, 45.43] | 58.04 [57.15, 58.91] | 63.33 [62.71, 63.93] | 7.215 [6.421, 8.013] | 19.64 [18.41, 20.87] | 5.737 [5.073, 6.407] | 0.4412 [0.2164, 0.6717] |
| vmaf_p5 | 84.14 [83.29, 84.97] | 78.75 [77.47, 80.02] | 68.74 [67.16, 70.33] | 80.27 [79.13, 81.43] | 86.72 [85.84, 87.58] | 5.392 [4.595, 6.213] | 15.4 [14.27, 16.52] | 3.869 [3.238, 4.529] | -2.58 [-2.904, -2.254] |
| worst_segment_bitrate_kbps | 558.7 [551.7, 565.4] | 466.6 [455.1, 478.1] | 361.4 [348, 374.8] | 468.7 [456.9, 480.4] | 549.7 [542, 557.3] | 92.08 [82.74, 101.3] | 197.3 [184.9, 209.9] | 89.99 [80.59, 99.37] | 8.948 [5.395, 12.52] |
| worst_switch_step_rungs (lower better) | 2.688 [2.639, 2.737] | 4.134 [4.058, 4.208] | 4.662 [4.587, 4.738] | 3.843 [3.762, 3.922] | 4.1 [4.028, 4.17] | 1.446 [1.381, 1.511] | 1.974 [1.9, 2.049] | 1.155 [1.086, 1.222] | 1.412 [1.356, 1.469] |
| redownload_bytes (lower better) | 3.446e+06 [3.234e+06, 3.66e+06] | 3.248e+06 [3.011e+06, 3.491e+06] | 3.398e+06 [3.15e+06, 3.643e+06] | 4.422e+06 [4.165e+06, 4.681e+06] | 2.418e+06 [2.249e+06, 2.585e+06] | -1.973e+05 [-6.006e+05, 1.996e+05] | -4.763e+04 [-4.56e+05, 3.542e+05] | 9.761e+05 [5.612e+05, 1.387e+06] | -1.028e+06 [-1.376e+06, -6.88e+05] |
| total_bytes (lower better) | 5.785e+07 [5.653e+07, 5.918e+07] | 5.399e+07 [5.27e+07, 5.529e+07] | 5.302e+07 [5.17e+07, 5.436e+07] | 5.548e+07 [5.424e+07, 5.673e+07] | 5.787e+07 [5.673e+07, 5.901e+07] | -3.86e+06 [-4.258e+06, -3.48e+06] | -4.828e+06 [-5.236e+06, -4.441e+06] | -2.371e+06 [-2.694e+06, -2.043e+06] | 2.072e+04 [-3.608e+05, 4.052e+05] |
| ssim_db_mean | 19.05 [18.96, 19.14] | 18.56 [18.44, 18.68] | 18.38 [18.26, 18.51] | 18.65 [18.54, 18.76] | 19.05 [18.95, 19.15] | 0.4883 [0.4402, 0.5383] | 0.6676 [0.6094, 0.7271] | 0.4017 [0.3699, 0.433] | 0.0007561 [-0.02047, 0.02097] |
| ssim_db_abs_change (lower better) | 0.6965 [0.6897, 0.7032] | 0.8423 [0.8308, 0.8537] | 0.9491 [0.9319, 0.9665] | 0.7177 [0.7086, 0.7269] | 0.6752 [0.6663, 0.6849] | 0.1458 [0.1338, 0.158] | 0.2527 [0.2339, 0.2715] | 0.02127 [0.01256, 0.03002] | -0.02122 [-0.02982, -0.01242] |
| puffer_objective | 18.13 [17.98, 18.28] | 17.44 [17.26, 17.61] | 17.22 [17.04, 17.4] | 17.01 [16.8, 17.21] | 15.28 [13.18, 16.72] | 0.6925 [0.622, 0.7649] | 0.9088 [0.8211, 0.9975] | 1.126 [1.029, 1.226] | 2.849 [1.499, 4.875] |
| ssim_db_switch_part (lower better) | 0.1855 [0.1804, 0.1908] | 0.3153 [0.3029, 0.3278] | 0.4419 [0.4209, 0.4631] | 0.3346 [0.3254, 0.3439] | 0.329 [0.3172, 0.3412] | 0.1298 [0.1169, 0.1429] | 0.2564 [0.235, 0.2779] | 0.1491 [0.1397, 0.1583] | 0.1435 [0.1325, 0.155] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.5892 [0.2708, 1.055] | 1.473 [1.133, 1.699] | 1.01 [0.8287, 1.149] | 6.643 [5.963, 7.531] | 11.73 [10.72, 12.49] | 0.8838 (ub 1.153) | 0.4204 (ub 0.6888) | 6.053 (ub 6.725) | 11.14 (ub 11.74) |
| stall_duration_s_p99 | 12.31 [6.059, 31.39] | 10.07 [6.76, 20.89] | 6.582 [5.319, 11.14] | 18.29 [15.34, 32.19] | 34.79 [27.55, 60.58] | -2.241 (ub 2.875) | -5.725 (ub -0.514) | 5.98 (ub 13.35) | 22.49 (ub 37.47) |
| stall_duration_s_max | 65.89 [39.43, 65.89] | 76.68 [39.48, 76.68] | 74.44 [39.42, 74.44] | 85.43 [43.75, 85.43] | 2181 [133.5, 2181] | 10.78 (ub 10.78) | 8.55 (ub 8.55) | 19.54 (ub 19.54) | 2115 (ub 2138) |
| startup_time_s_p90 | 1.102 [1.019, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.025, 1.226] | 1.102 [1.019, 1.226] | 1.102 [1.019, 1.226] | 0 (ub 0.005934) | 0 (ub 0.005934) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 6.082 [4.516, 10.51] | 5.666 [4.404, 7.088] | 5.666 [4.404, 7.088] | 6.082 [4.516, 10.51] | 6.082 [4.516, 10.51] | -0.4163 (ub 0.6204) | -0.4163 (ub 0.6204) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 22.85 [12.9, 22.85] | 14.83 [8.642, 14.83] | 14.83 [8.642, 14.83] | 22.85 [12.9, 22.85] | 22.85 [12.9, 22.85] | -8.022 (ub 0) | -8.022 (ub 0) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 4)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / redownload_bytes / fugu: ML advantage -1.028e+06, p 2.1e-09, Holm 1.6e-07
- pooled / total_bytes / dashjs_throughput: ML advantage -3.86e+06, p 4.6e-83, Holm 3.7e-81
- pooled / total_bytes / dashjs_bola: ML advantage -4.828e+06, p 1e-125, Holm 8.3e-124
- pooled / total_bytes / robustmpc: ML advantage -2.371e+06, p 5.8e-47, Holm 4.5e-45
(uncorrected one-sided 0.05 cells, descriptive: 6 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 2 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 461.5 [413.7, 510.4], p 0.0001 | 539.7 [485.6, 594.4], p 0.0001 | 679.1 [637.9, 720.5], p 0.0001 | 681.8 [476.2, 985], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 588.3 [528.2, 649.1], p 0.0001 | 715.5 [645.3, 785.1], p 0.0001 | 1083 [1028, 1139], p 0.0001 | 1169 [950.4, 1482], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 468.3 [418.4, 519.4], p 0.0001 | 536.4 [479.6, 593.3], p 0.0001 | 784.6 [735.3, 833.4], p 0.0001 | 1112 [705, 1717], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 384.2 [343, 426.7], p 0.0001 | 446.5 [399.6, 493.7], p 0.0001 | 563.1 [526.2, 599.7], p 0.0001 | 599.7 [395, 903.1], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
