# R18 simulator CONF (r15, none_j0, 4000 windows): FAIL

Candidate R18_CONF_none_r15. 4000 windows, 3625 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 7.13. analysis14 gate: primary_all_rejected True, secondary_ok False (2 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 298.8 | 26.97 | True |
| dashjs_throughput:rebuffer_ratio | 0.001613 | 7.13 | True |
| dashjs_throughput:vmaf_mean | 2.77 | 33.32 | True |
| dashjs_bola:yin_qoe_bitrate | 363.3 | 29.06 | True |
| dashjs_bola:vmaf_mean | 4.154 | 40.81 | True |
| robustmpc:yin_qoe_bitrate | 566.7 | 54.06 | True |
| robustmpc:rebuffer_ratio | 0.01906 | 32.47 | True |
| robustmpc:vmaf_mean | 2.252 | 34.44 | True |
| fugu:yin_qoe_bitrate | 540.3 | 12.61 | True |
| fugu:rebuffer_ratio | 0.03541 | 38.55 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0004849 | 2.33 | - |
| (fugu:vmaf_mean, descriptive) | 0.3794 | 9.88 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -59.3, 95% CI [-72.86, -45.52]
- vmaf_p5 vs fugu: ML advantage -0.4, 95% CI [-0.5901, -0.2068]
- total_bytes vs dashjs_bola: ML advantage -2.66e+05, 95% CI [-4.727e+05, -6.742e+04]
- ssim_db_abs_change vs fugu: ML advantage -0.01727, 95% CI [-0.02234, -0.01208]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3979 | 3681 | 298.8 | [277.6, 321] | 11.08 | 26.97 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003994 | 0.005607 | 0.001613 | [0.001167, 0.002046] | 0.0002261 | 7.134 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.78 | 90.01 | 2.77 | [2.607, 2.935] | 0.08313 | 33.32 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3979 | 3616 | 363.3 | [339.2, 388.6] | 12.5 | 29.06 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.78 | 88.62 | 4.154 | [3.958, 4.356] | 0.1018 | 40.81 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3979 | 3413 | 566.7 | [546.2, 587.5] | 10.48 | 54.06 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003994 | 0.02305 | 0.01906 | [0.0179, 0.02024] | 0.0005869 | 32.47 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.78 | 90.52 | 2.252 | [2.127, 2.382] | 0.0654 | 34.44 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3979 | 3439 | 540.3 | [462.9, 631] | 42.83 | 12.61 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003994 | 0.03941 | 0.03541 | [0.03368, 0.0373] | 0.0009185 | 38.55 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003994 | 0.004479 | 0.0004849 | [7.051e-05, 0.0008867] | 0.0002082 | 2.329 | 0.01280 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.78 | 92.4 | 0.3794 | [0.3034, 0.4555] | 0.0384 | 9.881 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 298.8 [277.6, 321] | -5.974 [-24.35, 14.38] | 603.6 [573, 635.3] | n/a | 8.119 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001613 [0.001167, 0.002046] | 0.0001773 [9.921e-05, 0.0002673] | 0.003049 [0.002166, 0.003897] | n/a | 5.807 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.77 [2.607, 2.935] | 0.06492 [-0.006527, 0.1474] | 5.475 [5.228, 5.74] | n/a | 2.77 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 363.3 [339.2, 388.6] | 20.9 [-1.074, 44.1] | 705.8 [671.6, 740.4] | n/a | 10.05 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.154 [3.958, 4.356] | 0.3218 [0.2217, 0.4309] | 7.986 [7.711, 8.27] | n/a | 4.154 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 566.7 [546.2, 587.5] | 196.2 [183.3, 209.5] | 937.3 [909.3, 965.8] | n/a | 16.61 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01906 [0.0179, 0.02024] | 0.0005338 [0.0003641, 0.0007215] | 0.03758 [0.03569, 0.03944] | n/a | 68.6 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.252 [2.127, 2.382] | 0.02499 [-0.00305, 0.05647] | 4.48 [4.272, 4.695] | n/a | 2.252 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 540.3 [462.9, 631] | 71.86 [62.33, 81.37] | 1009 [862.2, 1187] | n/a | 15.71 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03541 [0.03368, 0.0373] | 0.0007927 [0.000529, 0.00108] | 0.07003 [0.06743, 0.07278] | n/a | 127.5 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 2000 | -5.974 [-24.35, 14.38] | 0.0001773 [9.921e-05, 0.0002673] | 0.06492 [-0.006527, 0.1474] | 20.9 [-1.074, 44.1] | 0.3218 [0.2217, 0.4309] | 196.2 [183.3, 209.5] | 0.0005338 [0.0003641, 0.0007215] | 0.02499 [-0.00305, 0.05647] | 71.86 [62.33, 81.37] | 0.0007927 [0.000529, 0.00108] |
| slow | 2000 | 603.6 [573, 635.3] | 0.003049 [0.002166, 0.003897] | 5.475 [5.228, 5.74] | 705.8 [671.6, 740.4] | 7.986 [7.711, 8.27] | 937.3 [909.3, 965.8] | 0.03758 [0.03569, 0.03944] | 4.48 [4.272, 4.695] | 1009 [862.2, 1187] | 0.07003 [0.06743, 0.07278] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3979 [3911, 4048] | 3681 [3601, 3759] | 3616 [3536, 3695] | 3413 [3333, 3491] | 3439 [3308, 3559] | 298.8 [277.6, 321] | 363.3 [339.2, 388.6] | 566.7 [546.2, 587.5] | 540.3 [462.9, 631] |
| rebuffer_ratio (lower better) | 0.003994 [0.00322, 0.004837] | 0.005607 [0.00481, 0.006486] | 0.004479 [0.00374, 0.005269] | 0.02305 [0.02164, 0.02451] | 0.03941 [0.03718, 0.04175] | 0.001613 [0.001167, 0.002046] | 0.0004849 [7.051e-05, 0.0008867] | 0.01906 [0.0179, 0.02024] | 0.03541 [0.03368, 0.0373] |
| vmaf_mean | 92.78 [92.5, 93.05] | 90.01 [89.6, 90.4] | 88.62 [88.21, 89.03] | 90.52 [90.15, 90.89] | 92.4 [92.09, 92.7] | 2.77 [2.607, 2.935] | 4.154 [3.958, 4.356] | 2.252 [2.127, 2.382] | 0.3794 [0.3034, 0.4555] |
| p1203_o46 | 4.045 [4.021, 4.069] | 3.761 [3.731, 3.791] | 3.701 [3.669, 3.732] | 3.581 [3.547, 3.614] | 3.504 [3.465, 3.541] | 0.2839 [0.2689, 0.2991] | 0.344 [0.3261, 0.3623] | 0.4641 [0.4448, 0.4838] | 0.5409 [0.5169, 0.5654] |
| stall_count (lower better) | 0.4537 [0.3694, 0.5448] | 0.7275 [0.6529, 0.8091] | 0.5833 [0.5128, 0.6604] | 1.847 [1.744, 1.953] | 3.735 [3.571, 3.903] | 0.2737 [0.211, 0.3309] | 0.1295 [0.07039, 0.1828] | 1.393 [1.311, 1.477] | 3.281 [3.141, 3.423] |
| stall_duration_s (lower better) | 0.5081 [0.3878, 0.6431] | 0.6769 [0.5505, 0.8176] | 0.5487 [0.4307, 0.6826] | 2.635 [2.439, 2.847] | 6.545 [5.19, 8.136] | 0.1688 [0.1149, 0.2212] | 0.04056 [-0.009081, 0.08803] | 2.127 [1.973, 2.292] | 6.037 [4.784, 7.513] |
| startup_time_s (lower better) | 0.646 [0.601, 0.6934] | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.646 [0.601, 0.6934] | 0.646 [0.601, 0.6934] | -0.04003 [-0.05788, -0.02494] | -0.04003 [-0.05788, -0.02494] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4155 [4091, 4218] | 3916 [3842, 3990] | 3865 [3789, 3938] | 3917 [3846, 3986] | 4214 [4146, 4281] | 238.6 [219.7, 258.2] | 290.1 [269.3, 311.8] | 237.9 [224, 252.3] | -59.3 [-72.86, -45.52] |
| switch_count (lower better) | 4.258 [4.137, 4.385] | 5.434 [5.248, 5.624] | 6.779 [6.531, 7.034] | 12.29 [12.03, 12.55] | 13.02 [12.71, 13.34] | 1.175 [1.026, 1.327] | 2.521 [2.312, 2.737] | 8.033 [7.821, 8.249] | 8.762 [8.515, 9.012] |
| switch_magnitude_rungs (lower better) | 6.819 [6.705, 6.937] | 10.16 [9.887, 10.43] | 13.22 [12.81, 13.65] | 16.66 [16.38, 16.94] | 17.75 [17.38, 18.13] | 3.339 [3.099, 3.58] | 6.404 [6.021, 6.797] | 9.844 [9.598, 10.09] | 10.93 [10.59, 11.27] |
| switch_magnitude_kbps (lower better) | 6218 [6111, 6327] | 8910 [8661, 9163] | 9993 [9693, 1.03e+04] | 1.601e+04 [1.573e+04, 1.631e+04] | 1.792e+04 [1.751e+04, 1.834e+04] | 2692 [2480, 2908] | 3775 [3513, 4039] | 9795 [9534, 1.006e+04] | 1.17e+04 [1.132e+04, 1.208e+04] |
| yin_qoe_vmaf | 88.24 [87.65, 88.8] | 84.34 [83.66, 84.98] | 82.17 [81.48, 82.83] | 80.79 [79.96, 81.59] | 75.14 [71.76, 78.05] | 3.896 [3.669, 4.121] | 6.067 [5.774, 6.367] | 7.45 [7.06, 7.863] | 13.1 [10.59, 16.05] |
| worst_stall_s (lower better) | 0.1985 [0.1665, 0.2327] | 0.3158 [0.2845, 0.349] | 0.2682 [0.2421, 0.2954] | 1.414 [1.299, 1.548] | 1.915 [1.711, 2.142] | 0.1173 [0.08552, 0.148] | 0.06971 [0.03776, 0.09967] | 1.215 [1.103, 1.345] | 1.716 [1.525, 1.931] |
| worst_segment_vmaf | 63.23 [62.89, 63.57] | 57.02 [56.43, 57.59] | 44.89 [44.11, 45.67] | 57.67 [57.13, 58.2] | 62.06 [61.64, 62.48] | 6.211 [5.801, 6.622] | 18.34 [17.63, 19.06] | 5.562 [5.189, 5.939] | 1.169 [0.9863, 1.354] |
| vmaf_p5 | 84.67 [84.15, 85.18] | 79.05 [78.29, 79.79] | 69.67 [68.72, 70.6] | 79.38 [78.65, 80.08] | 85.07 [84.49, 85.65] | 5.618 [5.217, 6.015] | 15 [14.37, 15.64] | 5.294 [4.934, 5.67] | -0.4 [-0.5901, -0.2068] |
| worst_segment_bitrate_kbps | 548.1 [543.7, 552.4] | 472.5 [465.9, 479.1] | 369.5 [361.3, 377.5] | 468.6 [461.7, 475.4] | 531.1 [525.7, 536.3] | 75.59 [70.92, 80.2] | 178.7 [171.3, 186] | 79.47 [74.64, 84.36] | 17.03 [14.97, 19.13] |
| worst_switch_step_rungs (lower better) | 3.2 [3.153, 3.247] | 3.986 [3.936, 4.035] | 4.474 [4.427, 4.523] | 3.76 [3.709, 3.809] | 3.992 [3.948, 4.036] | 0.7857 [0.7523, 0.8195] | 1.274 [1.228, 1.322] | 0.5593 [0.5264, 0.5922] | 0.7915 [0.7618, 0.8211] |
| redownload_bytes (lower better) | 3.358e+05 [3.247e+05, 3.466e+05] | 2.753e+06 [2.622e+06, 2.887e+06] | 2.892e+06 [2.752e+06, 3.032e+06] | 3.788e+06 [3.649e+06, 3.93e+06] | 2.153e+06 [2.054e+06, 2.254e+06] | 2.417e+06 [2.281e+06, 2.556e+06] | 2.556e+06 [2.413e+06, 2.701e+06] | 3.453e+06 [3.309e+06, 3.598e+06] | 1.817e+06 [1.713e+06, 1.924e+06] |
| total_bytes (lower better) | 5.231e+07 [5.15e+07, 5.312e+07] | 5.285e+07 [5.199e+07, 5.37e+07] | 5.205e+07 [5.118e+07, 5.29e+07] | 5.398e+07 [5.317e+07, 5.479e+07] | 5.595e+07 [5.518e+07, 5.671e+07] | 5.366e+05 [3.367e+05, 7.306e+05] | -2.66e+05 [-4.727e+05, -6.742e+04] | 1.67e+06 [1.484e+06, 1.851e+06] | 3.631e+06 [3.406e+06, 3.852e+06] |
| ssim_db_mean | 18.87 [18.81, 18.93] | 18.5 [18.42, 18.57] | 18.35 [18.27, 18.43] | 18.53 [18.46, 18.6] | 18.88 [18.81, 18.94] | 0.375 [0.3524, 0.3981] | 0.5185 [0.4912, 0.5469] | 0.3378 [0.3211, 0.3551] | -0.008346 [-0.02121, 0.004899] |
| ssim_db_abs_change (lower better) | 0.6899 [0.6862, 0.6935] | 0.8215 [0.8156, 0.8276] | 0.9034 [0.895, 0.9121] | 0.7067 [0.7014, 0.7121] | 0.6726 [0.6673, 0.6781] | 0.1316 [0.1254, 0.138] | 0.2135 [0.2038, 0.2235] | 0.01681 [0.01186, 0.0219] | -0.01727 [-0.02234, -0.01208] |
| puffer_objective | 17.99 [17.9, 18.08] | 17.42 [17.31, 17.53] | 17.25 [17.13, 17.35] | 16.79 [16.64, 16.92] | 15.6 [14.95, 16.16] | 0.5715 [0.5358, 0.6079] | 0.744 [0.7029, 0.7859] | 1.205 [1.136, 1.278] | 2.389 [1.889, 2.983] |
| ssim_db_switch_part (lower better) | 0.1586 [0.1565, 0.1607] | 0.2784 [0.2721, 0.2849] | 0.3808 [0.3698, 0.3919] | 0.3219 [0.3167, 0.3271] | 0.3221 [0.3153, 0.3291] | 0.1199 [0.1134, 0.1263] | 0.2222 [0.2111, 0.2336] | 0.1633 [0.1579, 0.1686] | 0.1635 [0.1566, 0.1706] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1605 [0.05691, 0.2984] | 1.146 [0.9453, 1.295] | 0.8816 [0.7398, 1.027] | 7.304 [6.953, 7.785] | 11.61 [11.12, 12.11] | 0.9855 (ub 1.124) | 0.7211 (ub 0.8448) | 7.144 (ub 7.492) | 11.44 (ub 11.84) |
| stall_duration_s_p99 | 9.808 [7.968, 12.66] | 9.734 [8.126, 12.9] | 6.759 [5.533, 9.066] | 22.97 [18.63, 27.72] | 36.35 [29.76, 46.3] | -0.07457 (ub 1.249) | -3.05 (ub -1.653) | 13.16 (ub 15.15) | 26.54 (ub 33.63) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 298.8 [277.6, 321], p 0.0001 | 363.3 [339.2, 388.6], p 0.0001 | 566.7 [546.2, 587.5], p 0.0001 | 540.3 [462.9, 631], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 406.5 [379.7, 434.1], p 0.0001 | 514.3 [482.1, 548], p 0.0001 | 958.5 [930.6, 986.5], p 0.0001 | 1008 [924.5, 1105], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 306.5 [284.1, 329.7], p 0.0001 | 363.4 [338.4, 389.4], p 0.0001 | 694.3 [667.1, 722.1], p 0.0001 | 902.5 [750.7, 1081], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 244.4 [226.2, 263.5], p 0.0001 | 294.7 [274.1, 316], p 0.0001 | 466.8 [448.7, 485.3], p 0.0001 | 469.2 [392.1, 559.4], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
