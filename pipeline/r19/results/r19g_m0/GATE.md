# R19 simulator development check (r19g_m0, none_j0, 4000 windows): FAIL

Candidate R19_r19g_m0_none_j0. 4000 windows, 3625 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 6.85. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 315.7 | 28.92 | True |
| dashjs_throughput:rebuffer_ratio | 0.001589 | 6.85 | True |
| dashjs_throughput:vmaf_mean | 2.805 | 33.87 | True |
| dashjs_bola:yin_qoe_bitrate | 380.2 | 30.81 | True |
| dashjs_bola:vmaf_mean | 4.189 | 41.32 | True |
| robustmpc:yin_qoe_bitrate | 583.6 | 56.76 | True |
| robustmpc:rebuffer_ratio | 0.01903 | 32.69 | True |
| robustmpc:vmaf_mean | 2.288 | 35.20 | True |
| fugu:yin_qoe_bitrate | 557.2 | 13.03 | True |
| fugu:rebuffer_ratio | 0.03539 | 38.62 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0004614 | 2.15 | - |
| (fugu:vmaf_mean, descriptive) | 0.4148 | 10.87 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -42.87, 95% CI [-56.36, -29.2]
- vmaf_p5 vs fugu: ML advantage -0.3147, 95% CI [-0.5043, -0.1213]
- total_bytes vs dashjs_bola: ML advantage -2.729e+05, 95% CI [-4.798e+05, -7.564e+04]
- ssim_db_abs_change vs fugu: ML advantage -0.01583, 95% CI [-0.02083, -0.01069]

## Descriptive: ML vs released_bba / released_mpc (not gating)

| comparator | metric | ML mean | comp mean | ML advantage | 95% CI |
|---|---|---|---|---|---|

## Mean sim seconds per window per arm

| ml | dashjs_throughput | dashjs_bola | released_robustmpc | released_fugu | released_bba | released_mpc |
|---|---|---|---|---|---|---|
| 0.00 | 0.01 | 0.01 | 0.02 | 0.20 | 0.00 | 0.00 |

---

# analysis14 report (pooled; strata, secondary, tails, regimes inside)

# R14 analysis: PASS (10 of 10 primary tests)

4000 windows, 3625 recordings (dropped incomplete: 0); cluster bootstrap B=10000, seed 14050; one-sided, Holm across 10, alpha 0.05; analysis14 sha256 19fbb1887094aec9.

## Primary (ML advantage: positive = ML better)

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | yin_qoe_bitrate | superiority | 3996 | 3681 | 315.7 | [294.7, 337.5] | 10.92 | 28.92 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004018 | 0.005607 | 0.001589 | [0.001131, 0.002031] | 0.0002322 | 6.846 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.81 | 90.01 | 2.805 | [2.643, 2.97] | 0.08282 | 33.87 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3996 | 3616 | 380.2 | [356.5, 405.1] | 12.34 | 30.81 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.81 | 88.62 | 4.189 | [3.994, 4.39] | 0.1014 | 41.32 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3996 | 3413 | 583.6 | [563.6, 604.1] | 10.28 | 56.76 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004018 | 0.02305 | 0.01903 | [0.01789, 0.02019] | 0.0005823 | 32.69 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.81 | 90.52 | 2.288 | [2.163, 2.416] | 0.06499 | 35.2 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3996 | 3439 | 557.2 | [479.9, 647.7] | 42.78 | 13.03 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004018 | 0.03941 | 0.03539 | [0.03365, 0.03727] | 0.0009164 | 38.62 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004018 | 0.004479 | 0.0004614 | [2.763e-05, 0.0008747] | 0.0002146 | 2.15 | 0.01790 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.81 | 92.4 | 0.4148 | [0.3396, 0.4905] | 0.03815 | 10.87 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 315.7 [294.7, 337.5] | 25.94 [7.655, 45.88] | 605.5 [575, 637.1] | n/a | 8.577 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001589 [0.001131, 0.002031] | 0.0001816 [0.0001062, 0.0002704] | 0.002997 [0.002099, 0.003863] | n/a | 5.722 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.805 [2.643, 2.97] | 0.1294 [0.05843, 0.2113] | 5.481 [5.235, 5.745] | n/a | 2.805 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 380.2 [356.5, 405.1] | 52.81 [31.39, 76.21] | 707.6 [673.7, 742.2] | n/a | 10.51 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.189 [3.994, 4.39] | 0.3863 [0.2871, 0.4954] | 7.992 [7.717, 8.275] | n/a | 4.189 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 583.6 [563.6, 604.1] | 228.1 [215.5, 241.1] | 939.1 [911.2, 967.6] | n/a | 17.1 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01903 [0.01789, 0.02019] | 0.0005382 [0.000366, 0.0007294] | 0.03753 [0.03567, 0.03937] | n/a | 68.52 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.288 [2.163, 2.416] | 0.08947 [0.06232, 0.1199] | 4.486 [4.279, 4.701] | n/a | 2.288 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 557.2 [479.9, 647.7] | 103.8 [94.13, 113.3] | 1011 [864, 1189] | n/a | 16.2 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03539 [0.03365, 0.03727] | 0.0007971 [0.0005297, 0.001088] | 0.06998 [0.06739, 0.07272] | n/a | 127.4 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 2000 | 25.94 [7.655, 45.88] | 0.0001816 [0.0001062, 0.0002704] | 0.1294 [0.05843, 0.2113] | 52.81 [31.39, 76.21] | 0.3863 [0.2871, 0.4954] | 228.1 [215.5, 241.1] | 0.0005382 [0.000366, 0.0007294] | 0.08947 [0.06232, 0.1199] | 103.8 [94.13, 113.3] | 0.0007971 [0.0005297, 0.001088] |
| slow | 2000 | 605.5 [575, 637.1] | 0.002997 [0.002099, 0.003863] | 5.481 [5.235, 5.745] | 707.6 [673.7, 742.2] | 7.992 [7.717, 8.275] | 939.1 [911.2, 967.6] | 0.03753 [0.03567, 0.03937] | 4.486 [4.279, 4.701] | 1011 [864, 1189] | 0.06998 [0.06739, 0.07272] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3996 [3928, 4065] | 3681 [3601, 3759] | 3616 [3536, 3695] | 3413 [3333, 3491] | 3439 [3308, 3559] | 315.7 [294.7, 337.5] | 380.2 [356.5, 405.1] | 583.6 [563.6, 604.1] | 557.2 [479.9, 647.7] |
| rebuffer_ratio (lower better) | 0.004018 [0.003241, 0.004864] | 0.005607 [0.00481, 0.006486] | 0.004479 [0.00374, 0.005269] | 0.02305 [0.02164, 0.02451] | 0.03941 [0.03718, 0.04175] | 0.001589 [0.001131, 0.002031] | 0.0004614 [2.763e-05, 0.0008747] | 0.01903 [0.01789, 0.02019] | 0.03539 [0.03365, 0.03727] |
| vmaf_mean | 92.81 [92.54, 93.08] | 90.01 [89.6, 90.4] | 88.62 [88.21, 89.03] | 90.52 [90.15, 90.89] | 92.4 [92.09, 92.7] | 2.805 [2.643, 2.97] | 4.189 [3.994, 4.39] | 2.288 [2.163, 2.416] | 0.4148 [0.3396, 0.4905] |
| p1203_o46 | 4.048 [4.024, 4.072] | 3.761 [3.731, 3.791] | 3.701 [3.669, 3.732] | 3.581 [3.547, 3.614] | 3.504 [3.465, 3.541] | 0.2869 [0.272, 0.3019] | 0.347 [0.3292, 0.3651] | 0.467 [0.4479, 0.4867] | 0.5439 [0.52, 0.5683] |
| stall_count (lower better) | 0.4545 [0.3701, 0.5456] | 0.7275 [0.6529, 0.8091] | 0.5833 [0.5128, 0.6604] | 1.847 [1.744, 1.953] | 3.735 [3.571, 3.903] | 0.273 [0.2103, 0.3303] | 0.1288 [0.06986, 0.1821] | 1.393 [1.311, 1.476] | 3.28 [3.141, 3.423] |
| stall_duration_s (lower better) | 0.5119 [0.3902, 0.6477] | 0.6769 [0.5505, 0.8176] | 0.5487 [0.4307, 0.6826] | 2.635 [2.439, 2.847] | 6.545 [5.19, 8.136] | 0.165 [0.1092, 0.219] | 0.03679 [-0.01481, 0.08562] | 2.123 [1.971, 2.286] | 6.033 [4.78, 7.509] |
| startup_time_s (lower better) | 0.646 [0.601, 0.6934] | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.646 [0.601, 0.6934] | 0.646 [0.601, 0.6934] | -0.04003 [-0.05788, -0.02494] | -0.04003 [-0.05788, -0.02494] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4171 [4106, 4235] | 3916 [3842, 3990] | 3865 [3789, 3938] | 3917 [3846, 3986] | 4214 [4146, 4281] | 255 [236.5, 274.4] | 306.5 [286, 328.1] | 254.3 [240.7, 268.3] | -42.87 [-56.36, -29.2] |
| switch_count (lower better) | 4.13 [4.006, 4.26] | 5.434 [5.248, 5.624] | 6.779 [6.531, 7.034] | 12.29 [12.03, 12.55] | 13.02 [12.71, 13.34] | 1.303 [1.156, 1.451] | 2.649 [2.443, 2.861] | 8.161 [7.952, 8.374] | 8.889 [8.645, 9.134] |
| switch_magnitude_rungs (lower better) | 6.82 [6.705, 6.938] | 10.16 [9.887, 10.43] | 13.22 [12.81, 13.65] | 16.66 [16.38, 16.94] | 17.75 [17.38, 18.13] | 3.339 [3.098, 3.58] | 6.404 [6.02, 6.796] | 9.844 [9.598, 10.09] | 10.93 [10.59, 11.27] |
| switch_magnitude_kbps (lower better) | 6216 [6109, 6325] | 8910 [8661, 9163] | 9993 [9693, 1.03e+04] | 1.601e+04 [1.573e+04, 1.631e+04] | 1.792e+04 [1.751e+04, 1.834e+04] | 2694 [2483, 2909] | 3776 [3515, 4039] | 9796 [9537, 1.006e+04] | 1.17e+04 [1.132e+04, 1.208e+04] |
| yin_qoe_vmaf | 88.27 [87.68, 88.83] | 84.34 [83.66, 84.98] | 82.17 [81.48, 82.83] | 80.79 [79.96, 81.59] | 75.14 [71.76, 78.05] | 3.931 [3.705, 4.157] | 6.101 [5.809, 6.402] | 7.485 [7.1, 7.893] | 13.13 [10.62, 16.09] |
| worst_stall_s (lower better) | 0.2012 [0.168, 0.2373] | 0.3158 [0.2845, 0.349] | 0.2682 [0.2421, 0.2954] | 1.414 [1.299, 1.548] | 1.915 [1.711, 2.142] | 0.1146 [0.07962, 0.1473] | 0.06704 [0.03301, 0.09898] | 1.212 [1.104, 1.339] | 1.713 [1.522, 1.926] |
| worst_segment_vmaf | 63.23 [62.89, 63.56] | 57.02 [56.43, 57.59] | 44.89 [44.11, 45.67] | 57.67 [57.13, 58.2] | 62.06 [61.64, 62.48] | 6.209 [5.797, 6.621] | 18.33 [17.63, 19.06] | 5.56 [5.186, 5.936] | 1.167 [0.9831, 1.352] |
| vmaf_p5 | 84.76 [84.24, 85.27] | 79.05 [78.29, 79.79] | 69.67 [68.72, 70.6] | 79.38 [78.65, 80.08] | 85.07 [84.49, 85.65] | 5.704 [5.304, 6.099] | 15.08 [14.46, 15.72] | 5.379 [5.02, 5.755] | -0.3147 [-0.5043, -0.1213] |
| worst_segment_bitrate_kbps | 548.1 [543.7, 552.4] | 472.5 [465.9, 479.1] | 369.5 [361.3, 377.5] | 468.6 [461.7, 475.4] | 531.1 [525.7, 536.3] | 75.59 [70.91, 80.22] | 178.7 [171.3, 186] | 79.47 [74.64, 84.37] | 17.03 [14.98, 19.12] |
| worst_switch_step_rungs (lower better) | 3.329 [3.278, 3.38] | 3.986 [3.936, 4.035] | 4.474 [4.427, 4.523] | 3.76 [3.709, 3.809] | 3.992 [3.948, 4.036] | 0.6573 [0.6231, 0.6919] | 1.145 [1.096, 1.195] | 0.4308 [0.3982, 0.4629] | 0.663 [0.6328, 0.6938] |
| redownload_bytes (lower better) | 1.468e+05 [1.378e+05, 1.557e+05] | 2.753e+06 [2.622e+06, 2.887e+06] | 2.892e+06 [2.752e+06, 3.032e+06] | 3.788e+06 [3.649e+06, 3.93e+06] | 2.153e+06 [2.054e+06, 2.254e+06] | 2.606e+06 [2.474e+06, 2.74e+06] | 2.745e+06 [2.606e+06, 2.885e+06] | 3.642e+06 [3.504e+06, 3.782e+06] | 2.006e+06 [1.907e+06, 2.108e+06] |
| total_bytes (lower better) | 5.232e+07 [5.151e+07, 5.312e+07] | 5.285e+07 [5.199e+07, 5.37e+07] | 5.205e+07 [5.118e+07, 5.29e+07] | 5.398e+07 [5.317e+07, 5.479e+07] | 5.595e+07 [5.518e+07, 5.671e+07] | 5.298e+05 [3.301e+05, 7.233e+05] | -2.729e+05 [-4.798e+05, -7.564e+04] | 1.663e+06 [1.476e+06, 1.844e+06] | 3.624e+06 [3.4e+06, 3.847e+06] |
| ssim_db_mean | 18.89 [18.83, 18.95] | 18.5 [18.42, 18.57] | 18.35 [18.27, 18.43] | 18.53 [18.46, 18.6] | 18.88 [18.81, 18.94] | 0.395 [0.3727, 0.4176] | 0.5385 [0.5117, 0.5663] | 0.3578 [0.3414, 0.3745] | 0.0116 [-0.001176, 0.02457] |
| ssim_db_abs_change (lower better) | 0.6884 [0.6848, 0.6921] | 0.8215 [0.8156, 0.8276] | 0.9034 [0.895, 0.9121] | 0.7067 [0.7014, 0.7121] | 0.6726 [0.6673, 0.6781] | 0.133 [0.1269, 0.1394] | 0.215 [0.2052, 0.2249] | 0.01825 [0.01332, 0.02325] | -0.01583 [-0.02083, -0.01069] |
| puffer_objective | 18.01 [17.91, 18.1] | 17.42 [17.31, 17.53] | 17.25 [17.13, 17.35] | 16.79 [16.64, 16.92] | 15.6 [14.95, 16.16] | 0.5914 [0.5551, 0.6276] | 0.7639 [0.7228, 0.806] | 1.225 [1.157, 1.297] | 2.409 [1.908, 3.003] |
| ssim_db_switch_part (lower better) | 0.1587 [0.1567, 0.1608] | 0.2784 [0.2721, 0.2849] | 0.3808 [0.3698, 0.3919] | 0.3219 [0.3167, 0.3271] | 0.3221 [0.3153, 0.3291] | 0.1197 [0.1132, 0.1262] | 0.2221 [0.211, 0.2335] | 0.1632 [0.1578, 0.1685] | 0.1634 [0.1564, 0.1705] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1613 [0.05896, 0.2984] | 1.146 [0.9453, 1.295] | 0.8816 [0.7398, 1.027] | 7.304 [6.953, 7.785] | 11.61 [11.12, 12.11] | 0.9847 (ub 1.12) | 0.7203 (ub 0.8418) | 7.143 (ub 7.492) | 11.44 (ub 11.84) |
| stall_duration_s_p99 | 10.02 [7.968, 13.87] | 9.734 [8.126, 12.9] | 6.759 [5.533, 9.066] | 22.97 [18.63, 27.72] | 36.35 [29.76, 46.3] | -0.2862 (ub 1.246) | -3.261 (ub -1.653) | 12.95 (ub 15.06) | 26.33 (ub 33.35) |
| stall_duration_s_max | 109.8 [77.88, 109.8] | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 172.1 [84.34, 172.1] | 1456 [866.1, 1456] | 7.892 (ub 16.81) | 7.892 (ub 7.892) | 62.29 (ub 87.79) | 1346 (ub 1371) |
| startup_time_s_p90 | 1.448 [1.318, 1.576] | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.318, 1.576] | 1.448 [1.318, 1.576] | 0.000427 (ub 0.01976) | 0.000427 (ub 0.01976) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 7.062 [5.222, 7.526] | 5.412 [4.238, 7.075] | 5.412 [4.238, 7.075] | 7.062 [5.222, 7.526] | 7.062 [5.222, 7.526] | -1.65 (ub -0.253) | -1.65 (ub -0.253) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 30.42 [20.51, 30.42] | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 30.42 [20.51, 30.42] | 30.42 [20.51, 30.42] | -10.3 (ub -2.888) | -10.3 (ub -2.888) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 2)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / startup_time_s / dashjs_throughput: ML advantage -0.04003, p 1.1e-06, Holm 8.8e-05
- pooled / startup_time_s / dashjs_bola: ML advantage -0.04003, p 1.1e-06, Holm 8.8e-05
(uncorrected one-sided 0.05 cells, descriptive: 5 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 315.7 [294.7, 337.5], p 0.0001 | 380.2 [356.5, 405.1], p 0.0001 | 583.6 [563.6, 604.1], p 0.0001 | 557.2 [479.9, 647.7], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 423.4 [396.7, 450.8], p 0.0001 | 531.3 [499.3, 564.5], p 0.0001 | 975.5 [947.9, 1003], p 0.0001 | 1025 [941.4, 1122], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 323.2 [301.1, 345.9], p 0.0001 | 380 [355.4, 405.5], p 0.0001 | 711 [684.3, 738.3], p 0.0001 | 919.2 [767.2, 1098], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 257.8 [239.7, 276.5], p 0.0001 | 308 [287.7, 329.1], p 0.0001 | 480.1 [462.4, 498.3], p 0.0001 | 482.6 [405.4, 573.1], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
