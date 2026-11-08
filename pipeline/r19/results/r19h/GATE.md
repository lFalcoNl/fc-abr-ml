# R19 simulator development check (r19h, none_j0, 4000 windows): PASS

Candidate R19_r19h_none_j0. 4000 windows, 3625 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 7.24. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 314.1 | 28.87 | True |
| dashjs_throughput:rebuffer_ratio | 0.001639 | 7.24 | True |
| dashjs_throughput:vmaf_mean | 2.697 | 33.65 | True |
| dashjs_bola:yin_qoe_bitrate | 378.6 | 30.80 | True |
| dashjs_bola:vmaf_mean | 4.081 | 41.04 | True |
| robustmpc:yin_qoe_bitrate | 582 | 56.51 | True |
| robustmpc:rebuffer_ratio | 0.01908 | 32.79 | True |
| robustmpc:vmaf_mean | 2.18 | 34.03 | True |
| fugu:yin_qoe_bitrate | 555.6 | 12.94 | True |
| fugu:rebuffer_ratio | 0.03544 | 38.60 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0005106 | 2.47 | - |
| (fugu:vmaf_mean, descriptive) | 0.3067 | 7.73 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -46.85, 95% CI [-60.38, -32.84]
- vmaf_p5 vs fugu: ML advantage -0.8642, 95% CI [-1.101, -0.6237]
- total_bytes vs dashjs_bola: ML advantage -2.273e+05, 95% CI [-4.333e+05, -3.145e+04]
- ssim_db_abs_change vs fugu: ML advantage -0.01619, 95% CI [-0.0212, -0.01103]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3995 | 3681 | 314.1 | [293.1, 335.5] | 10.88 | 28.87 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003968 | 0.005607 | 0.001639 | [0.00119, 0.002068] | 0.0002262 | 7.244 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.7 | 90.01 | 2.697 | [2.538, 2.855] | 0.08015 | 33.65 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3995 | 3616 | 378.6 | [355, 403.3] | 12.29 | 30.8 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.7 | 88.62 | 4.081 | [3.889, 4.277] | 0.09943 | 41.04 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3995 | 3413 | 582 | [561.7, 602.7] | 10.3 | 56.51 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003968 | 0.02305 | 0.01908 | [0.01793, 0.02024] | 0.0005819 | 32.79 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.7 | 90.52 | 2.18 | [2.057, 2.307] | 0.06406 | 34.03 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3995 | 3439 | 555.6 | [478, 645.9] | 42.95 | 12.94 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003968 | 0.03941 | 0.03544 | [0.03371, 0.03732] | 0.0009181 | 38.6 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003968 | 0.004479 | 0.0005106 | [9.702e-05, 0.0009063] | 0.0002063 | 2.475 | 0.00820 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.7 | 92.4 | 0.3067 | [0.229, 0.3856] | 0.03969 | 7.726 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 314.1 [293.1, 335.5] | 23.38 [5.487, 43.04] | 604.8 [574.5, 636.2] | n/a | 8.533 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001639 [0.00119, 0.002068] | 0.0001816 [0.0001062, 0.0002704] | 0.003096 [0.002208, 0.00394] | n/a | 5.899 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.697 [2.538, 2.855] | 0.1033 [0.04074, 0.1727] | 5.291 [5.05, 5.546] | n/a | 2.697 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 378.6 [355, 403.3] | 50.26 [29.22, 73.02] | 706.9 [673.1, 741.2] | n/a | 10.47 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.081 [3.889, 4.277] | 0.3602 [0.2682, 0.4594] | 7.802 [7.532, 8.08] | n/a | 4.081 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 582 [561.7, 602.7] | 225.6 [212.7, 238.6] | 938.4 [910.8, 967] | n/a | 17.05 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01908 [0.01793, 0.02024] | 0.0005382 [0.000366, 0.0007294] | 0.03762 [0.03577, 0.03948] | n/a | 68.69 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.18 [2.057, 2.307] | 0.06334 [0.02847, 0.09889] | 4.296 [4.092, 4.51] | n/a | 2.18 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 555.6 [478, 645.9] | 101.2 [91.11, 111.1] | 1010 [862.1, 1189] | n/a | 16.15 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03544 [0.03371, 0.03732] | 0.0007971 [0.0005297, 0.001088] | 0.07008 [0.06748, 0.07284] | n/a | 127.6 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 2000 | 23.38 [5.487, 43.04] | 0.0001816 [0.0001062, 0.0002704] | 0.1033 [0.04074, 0.1727] | 50.26 [29.22, 73.02] | 0.3602 [0.2682, 0.4594] | 225.6 [212.7, 238.6] | 0.0005382 [0.000366, 0.0007294] | 0.06334 [0.02847, 0.09889] | 101.2 [91.11, 111.1] | 0.0007971 [0.0005297, 0.001088] |
| slow | 2000 | 604.8 [574.5, 636.2] | 0.003096 [0.002208, 0.00394] | 5.291 [5.05, 5.546] | 706.9 [673.1, 741.2] | 7.802 [7.532, 8.08] | 938.4 [910.8, 967] | 0.03762 [0.03577, 0.03948] | 4.296 [4.092, 4.51] | 1010 [862.1, 1189] | 0.07008 [0.06748, 0.07284] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3995 [3926, 4063] | 3681 [3601, 3759] | 3616 [3536, 3695] | 3413 [3333, 3491] | 3439 [3308, 3559] | 314.1 [293.1, 335.5] | 378.6 [355, 403.3] | 582 [561.7, 602.7] | 555.6 [478, 645.9] |
| rebuffer_ratio (lower better) | 0.003968 [0.003173, 0.004829] | 0.005607 [0.00481, 0.006486] | 0.004479 [0.00374, 0.005269] | 0.02305 [0.02164, 0.02451] | 0.03941 [0.03718, 0.04175] | 0.001639 [0.00119, 0.002068] | 0.0005106 [9.702e-05, 0.0009063] | 0.01908 [0.01793, 0.02024] | 0.03544 [0.03371, 0.03732] |
| vmaf_mean | 92.7 [92.42, 92.98] | 90.01 [89.6, 90.4] | 88.62 [88.21, 89.03] | 90.52 [90.15, 90.89] | 92.4 [92.09, 92.7] | 2.697 [2.538, 2.855] | 4.081 [3.889, 4.277] | 2.18 [2.057, 2.307] | 0.3067 [0.229, 0.3856] |
| p1203_o46 | 4.046 [4.022, 4.07] | 3.761 [3.731, 3.791] | 3.701 [3.669, 3.732] | 3.581 [3.547, 3.614] | 3.504 [3.465, 3.541] | 0.2853 [0.2706, 0.3002] | 0.3454 [0.3278, 0.3634] | 0.4655 [0.4462, 0.4853] | 0.5424 [0.5183, 0.5668] |
| stall_count (lower better) | 0.4218 [0.3422, 0.5067] | 0.7275 [0.6529, 0.8091] | 0.5833 [0.5128, 0.6604] | 1.847 [1.744, 1.953] | 3.735 [3.571, 3.903] | 0.3058 [0.2534, 0.3554] | 0.1615 [0.1135, 0.2065] | 1.425 [1.346, 1.504] | 3.313 [3.175, 3.456] |
| stall_duration_s (lower better) | 0.5129 [0.3873, 0.6549] | 0.6769 [0.5505, 0.8176] | 0.5487 [0.4307, 0.6826] | 2.635 [2.439, 2.847] | 6.545 [5.19, 8.136] | 0.1641 [0.1111, 0.2154] | 0.03584 [-0.01314, 0.08223] | 2.122 [1.971, 2.284] | 6.032 [4.782, 7.501] |
| startup_time_s (lower better) | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.646 [0.601, 0.6934] | 0.646 [0.601, 0.6934] | 0 [0, 0] | 0 [0, 0] | 0.04003 [0.02494, 0.05788] | 0.04003 [0.02494, 0.05788] |
| delivered_bitrate_kbps | 4167 [4103, 4231] | 3916 [3842, 3990] | 3865 [3789, 3938] | 3917 [3846, 3986] | 4214 [4146, 4281] | 251.1 [232.3, 270.3] | 302.5 [282.1, 323.9] | 250.3 [236.5, 264.6] | -46.85 [-60.38, -32.84] |
| switch_count (lower better) | 4.094 [3.97, 4.222] | 5.434 [5.248, 5.624] | 6.779 [6.531, 7.034] | 12.29 [12.03, 12.55] | 13.02 [12.71, 13.34] | 1.339 [1.194, 1.486] | 2.685 [2.478, 2.897] | 8.197 [7.988, 8.411] | 8.926 [8.681, 9.173] |
| switch_magnitude_rungs (lower better) | 6.779 [6.665, 6.898] | 10.16 [9.887, 10.43] | 13.22 [12.81, 13.65] | 16.66 [16.38, 16.94] | 17.75 [17.38, 18.13] | 3.38 [3.14, 3.618] | 6.444 [6.061, 6.837] | 9.884 [9.638, 10.13] | 10.97 [10.63, 11.31] |
| switch_magnitude_kbps (lower better) | 6207 [6099, 6317] | 8910 [8661, 9163] | 9993 [9693, 1.03e+04] | 1.601e+04 [1.573e+04, 1.631e+04] | 1.792e+04 [1.751e+04, 1.834e+04] | 2703 [2493, 2918] | 3786 [3526, 4049] | 9806 [9548, 1.007e+04] | 1.171e+04 [1.134e+04, 1.209e+04] |
| yin_qoe_vmaf | 88.26 [87.68, 88.81] | 84.34 [83.66, 84.98] | 82.17 [81.48, 82.83] | 80.79 [79.96, 81.59] | 75.14 [71.76, 78.05] | 3.916 [3.693, 4.14] | 6.087 [5.797, 6.384] | 7.47 [7.085, 7.88] | 13.12 [10.6, 16.08] |
| worst_stall_s (lower better) | 0.2026 [0.1684, 0.2403] | 0.3158 [0.2845, 0.349] | 0.2682 [0.2421, 0.2954] | 1.414 [1.299, 1.548] | 1.915 [1.711, 2.142] | 0.1132 [0.0773, 0.1467] | 0.06558 [0.03095, 0.0976] | 1.211 [1.104, 1.336] | 1.712 [1.522, 1.925] |
| worst_segment_vmaf | 62.83 [62.45, 63.2] | 57.02 [56.43, 57.59] | 44.89 [44.11, 45.67] | 57.67 [57.13, 58.2] | 62.06 [61.64, 62.48] | 5.812 [5.409, 6.221] | 17.94 [17.23, 18.66] | 5.163 [4.78, 5.551] | 0.7703 [0.5682, 0.9768] |
| vmaf_p5 | 84.21 [83.64, 84.76] | 79.05 [78.29, 79.79] | 69.67 [68.72, 70.6] | 79.38 [78.65, 80.08] | 85.07 [84.49, 85.65] | 5.154 [4.784, 5.538] | 14.53 [13.92, 15.17] | 4.83 [4.452, 5.226] | -0.8642 [-1.101, -0.6237] |
| worst_segment_bitrate_kbps | 545.5 [540.9, 550] | 472.5 [465.9, 479.1] | 369.5 [361.3, 377.5] | 468.6 [461.7, 475.4] | 531.1 [525.7, 536.3] | 73.01 [68.45, 77.61] | 176.1 [168.7, 183.4] | 76.9 [71.94, 81.87] | 14.45 [12.27, 16.69] |
| worst_switch_step_rungs (lower better) | 3.322 [3.27, 3.373] | 3.986 [3.936, 4.035] | 4.474 [4.427, 4.523] | 3.76 [3.709, 3.809] | 3.992 [3.948, 4.036] | 0.6645 [0.6314, 0.6978] | 1.153 [1.104, 1.202] | 0.438 [0.4052, 0.4704] | 0.6703 [0.6388, 0.702] |
| redownload_bytes (lower better) | 1.502e+05 [1.408e+05, 1.596e+05] | 2.753e+06 [2.622e+06, 2.887e+06] | 2.892e+06 [2.752e+06, 3.032e+06] | 3.788e+06 [3.649e+06, 3.93e+06] | 2.153e+06 [2.054e+06, 2.254e+06] | 2.603e+06 [2.471e+06, 2.736e+06] | 2.742e+06 [2.602e+06, 2.882e+06] | 3.638e+06 [3.5e+06, 3.779e+06] | 2.003e+06 [1.903e+06, 2.105e+06] |
| total_bytes (lower better) | 5.228e+07 [5.147e+07, 5.308e+07] | 5.285e+07 [5.199e+07, 5.37e+07] | 5.205e+07 [5.118e+07, 5.29e+07] | 5.398e+07 [5.317e+07, 5.479e+07] | 5.595e+07 [5.518e+07, 5.671e+07] | 5.753e+05 [3.756e+05, 7.702e+05] | -2.273e+05 [-4.333e+05, -3.145e+04] | 1.708e+06 [1.521e+06, 1.892e+06] | 3.67e+06 [3.443e+06, 3.897e+06] |
| ssim_db_mean | 18.88 [18.82, 18.94] | 18.5 [18.42, 18.57] | 18.35 [18.27, 18.43] | 18.53 [18.46, 18.6] | 18.88 [18.81, 18.94] | 0.3851 [0.3633, 0.4074] | 0.5286 [0.5019, 0.5565] | 0.3479 [0.3315, 0.3648] | 0.001703 [-0.01124, 0.01517] |
| ssim_db_abs_change (lower better) | 0.6888 [0.6851, 0.6924] | 0.8215 [0.8156, 0.8276] | 0.9034 [0.895, 0.9121] | 0.7067 [0.7014, 0.7121] | 0.6726 [0.6673, 0.6781] | 0.1327 [0.1265, 0.139] | 0.2146 [0.205, 0.2245] | 0.01789 [0.01297, 0.0229] | -0.01619 [-0.0212, -0.01103] |
| puffer_objective | 18 [17.9, 18.09] | 17.42 [17.31, 17.53] | 17.25 [17.13, 17.35] | 16.79 [16.64, 16.92] | 15.6 [14.95, 16.16] | 0.5807 [0.5455, 0.6156] | 0.7532 [0.7123, 0.7946] | 1.214 [1.146, 1.286] | 2.399 [1.899, 2.989] |
| ssim_db_switch_part (lower better) | 0.1582 [0.1561, 0.1603] | 0.2784 [0.2721, 0.2849] | 0.3808 [0.3698, 0.3919] | 0.3219 [0.3167, 0.3271] | 0.3221 [0.3153, 0.3291] | 0.1203 [0.1139, 0.1267] | 0.2226 [0.2116, 0.234] | 0.1637 [0.1584, 0.169] | 0.1639 [0.1569, 0.1711] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1048 [0.02359, 0.208] | 1.146 [0.9453, 1.295] | 0.8816 [0.7398, 1.027] | 7.304 [6.953, 7.785] | 11.61 [11.12, 12.11] | 1.041 (ub 1.173) | 0.7768 (ub 0.8974) | 7.2 (ub 7.554) | 11.5 (ub 11.9) |
| stall_duration_s_p99 | 9.8 [7.739, 13.87] | 9.734 [8.126, 12.9] | 6.759 [5.533, 9.066] | 22.97 [18.63, 27.72] | 36.35 [29.76, 46.3] | -0.06587 (ub 1.4) | -3.041 (ub -1.554) | 13.17 (ub 15.19) | 26.55 (ub 33.35) |
| stall_duration_s_max | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 172.1 [84.34, 172.1] | 1456 [866.1, 1456] | 0 (ub 8.618) | 0 (ub 0) | 54.4 (ub 79.6) | 1338 (ub 1363) |
| startup_time_s_p90 | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.318, 1.576] | 1.448 [1.318, 1.576] | 0 (ub 0) | 0 (ub 0) | -0.000427 (ub 0) | -0.000427 (ub 0) |
| startup_time_s_p99 | 5.412 [4.238, 7.075] | 5.412 [4.238, 7.075] | 5.412 [4.238, 7.075] | 7.062 [5.222, 7.526] | 7.062 [5.222, 7.526] | 0 (ub 0) | 0 (ub 0) | 1.65 (ub 2.179) | 1.65 (ub 2.179) |
| startup_time_s_max | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 30.42 [20.51, 30.42] | 30.42 [20.51, 30.42] | 0 (ub 0) | 0 (ub 0) | 10.3 (ub 10.3) | 10.3 (ub 10.3) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 1 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 314.1 [293.1, 335.5], p 0.0001 | 378.6 [355, 403.3], p 0.0001 | 582 [561.7, 602.7], p 0.0001 | 555.6 [478, 645.9], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 422.2 [395.6, 449.3], p 0.0001 | 530 [498.2, 562.8], p 0.0001 | 974.2 [946.6, 1002], p 0.0001 | 1024 [940, 1121], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 323.9 [302.2, 346.3], p 0.0001 | 380.7 [356.4, 406.2], p 0.0001 | 711.7 [684.8, 739.4], p 0.0001 | 919.9 [767.4, 1100], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 256.9 [239, 275.4], p 0.0001 | 307.1 [286.9, 328.3], p 0.0001 | 479.3 [461.4, 497.5], p 0.0001 | 481.7 [404, 572.1], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
