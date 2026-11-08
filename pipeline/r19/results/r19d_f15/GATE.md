# R19 simulator development check (r19d_f15, none_j0, 4000 windows): PASS

Candidate R19_r19d_f15_none_j0. 4000 windows, 3625 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 7.51. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 301.8 | 27.45 | True |
| dashjs_throughput:rebuffer_ratio | 0.001653 | 7.51 | True |
| dashjs_throughput:vmaf_mean | 2.672 | 33.25 | True |
| dashjs_bola:yin_qoe_bitrate | 366.3 | 29.53 | True |
| dashjs_bola:vmaf_mean | 4.056 | 40.67 | True |
| robustmpc:yin_qoe_bitrate | 569.7 | 54.54 | True |
| robustmpc:rebuffer_ratio | 0.0191 | 32.55 | True |
| robustmpc:vmaf_mean | 2.154 | 33.47 | True |
| fugu:yin_qoe_bitrate | 543.3 | 12.64 | True |
| fugu:rebuffer_ratio | 0.03545 | 38.53 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0005253 | 2.62 | - |
| (fugu:vmaf_mean, descriptive) | 0.2813 | 7.05 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -58.79, 95% CI [-72.37, -44.81]
- vmaf_p5 vs fugu: ML advantage -0.9205, 95% CI [-1.156, -0.6808]
- total_bytes vs dashjs_bola: ML advantage -2.524e+05, 95% CI [-4.576e+05, -5.591e+04]
- ssim_db_abs_change vs fugu: ML advantage -0.01718, 95% CI [-0.02223, -0.01201]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3982 | 3681 | 301.8 | [280.6, 323.6] | 10.99 | 27.45 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003954 | 0.005607 | 0.001653 | [0.00122, 0.002075] | 0.0002201 | 7.512 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.68 | 90.01 | 2.672 | [2.512, 2.83] | 0.08036 | 33.25 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3982 | 3616 | 366.3 | [342.4, 391.3] | 12.4 | 29.53 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.68 | 88.62 | 4.056 | [3.864, 4.253] | 0.09971 | 40.67 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3982 | 3413 | 569.7 | [549.1, 590.5] | 10.45 | 54.54 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003954 | 0.02305 | 0.0191 | [0.01793, 0.02027] | 0.0005866 | 32.55 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.68 | 90.52 | 2.154 | [2.031, 2.282] | 0.06435 | 33.47 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3982 | 3439 | 543.3 | [465.5, 633.7] | 42.99 | 12.64 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003954 | 0.03941 | 0.03545 | [0.03372, 0.03733] | 0.0009202 | 38.53 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003954 | 0.004479 | 0.0005253 | [0.0001245, 0.0009104] | 0.0002001 | 2.625 | 0.00630 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.68 | 92.4 | 0.2813 | [0.2031, 0.3606] | 0.03988 | 7.053 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 301.8 [280.6, 323.6] | -0.03673 [-18.03, 19.75] | 603.6 [573.1, 635.2] | n/a | 8.199 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001653 [0.00122, 0.002075] | 0.0001677 [8.784e-05, 0.0002602] | 0.003139 [0.002276, 0.003966] | n/a | 5.952 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.672 [2.512, 2.83] | 0.05667 [-0.006282, 0.1264] | 5.287 [5.046, 5.542] | n/a | 2.672 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 366.3 [342.4, 391.3] | 26.84 [5.619, 49.67] | 705.8 [671.9, 740.1] | n/a | 10.13 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.056 [3.864, 4.253] | 0.3136 [0.2208, 0.4142] | 7.798 [7.527, 8.076] | n/a | 4.056 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 569.7 [549.1, 590.5] | 202.2 [189.1, 215.6] | 937.2 [909.6, 965.9] | n/a | 16.69 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0191 [0.01793, 0.02027] | 0.0005242 [0.0003527, 0.0007123] | 0.03767 [0.03579, 0.03954] | n/a | 68.75 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.154 [2.031, 2.282] | 0.01674 [-0.01878, 0.0525] | 4.292 [4.087, 4.506] | n/a | 2.154 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 543.3 [465.5, 633.7] | 77.79 [67.75, 87.58] | 1009 [860.9, 1188] | n/a | 15.8 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03545 [0.03372, 0.03733] | 0.0007831 [0.0005207, 0.001065] | 0.07012 [0.06751, 0.07287] | n/a | 127.6 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 2000 | -0.03673 [-18.03, 19.75] | 0.0001677 [8.784e-05, 0.0002602] | 0.05667 [-0.006282, 0.1264] | 26.84 [5.619, 49.67] | 0.3136 [0.2208, 0.4142] | 202.2 [189.1, 215.6] | 0.0005242 [0.0003527, 0.0007123] | 0.01674 [-0.01878, 0.0525] | 77.79 [67.75, 87.58] | 0.0007831 [0.0005207, 0.001065] |
| slow | 2000 | 603.6 [573.1, 635.2] | 0.003139 [0.002276, 0.003966] | 5.287 [5.046, 5.542] | 705.8 [671.9, 740.1] | 7.798 [7.527, 8.076] | 937.2 [909.6, 965.9] | 0.03767 [0.03579, 0.03954] | 4.292 [4.087, 4.506] | 1009 [860.9, 1188] | 0.07012 [0.06751, 0.07287] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3982 [3914, 4050] | 3681 [3601, 3759] | 3616 [3536, 3695] | 3413 [3333, 3491] | 3439 [3308, 3559] | 301.8 [280.6, 323.6] | 366.3 [342.4, 391.3] | 569.7 [549.1, 590.5] | 543.3 [465.5, 633.7] |
| rebuffer_ratio (lower better) | 0.003954 [0.003168, 0.004808] | 0.005607 [0.00481, 0.006486] | 0.004479 [0.00374, 0.005269] | 0.02305 [0.02164, 0.02451] | 0.03941 [0.03718, 0.04175] | 0.001653 [0.00122, 0.002075] | 0.0005253 [0.0001245, 0.0009104] | 0.0191 [0.01793, 0.02027] | 0.03545 [0.03372, 0.03733] |
| vmaf_mean | 92.68 [92.39, 92.96] | 90.01 [89.6, 90.4] | 88.62 [88.21, 89.03] | 90.52 [90.15, 90.89] | 92.4 [92.09, 92.7] | 2.672 [2.512, 2.83] | 4.056 [3.864, 4.253] | 2.154 [2.031, 2.282] | 0.2813 [0.2031, 0.3606] |
| p1203_o46 | 4.044 [4.02, 4.068] | 3.761 [3.731, 3.791] | 3.701 [3.669, 3.732] | 3.581 [3.547, 3.614] | 3.504 [3.465, 3.541] | 0.2832 [0.2685, 0.2983] | 0.3433 [0.3257, 0.3613] | 0.4634 [0.444, 0.4832] | 0.5403 [0.5162, 0.5648] |
| stall_count (lower better) | 0.4215 [0.3419, 0.5068] | 0.7275 [0.6529, 0.8091] | 0.5833 [0.5128, 0.6604] | 1.847 [1.744, 1.953] | 3.735 [3.571, 3.903] | 0.306 [0.254, 0.3555] | 0.1618 [0.1138, 0.2069] | 1.426 [1.347, 1.505] | 3.313 [3.175, 3.456] |
| stall_duration_s (lower better) | 0.5102 [0.3843, 0.6513] | 0.6769 [0.5505, 0.8176] | 0.5487 [0.4307, 0.6826] | 2.635 [2.439, 2.847] | 6.545 [5.19, 8.136] | 0.1668 [0.1152, 0.2164] | 0.03854 [-0.008714, 0.08341] | 2.125 [1.971, 2.288] | 6.035 [4.787, 7.505] |
| startup_time_s (lower better) | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.646 [0.601, 0.6934] | 0.646 [0.601, 0.6934] | 0 [0, 0] | 0 [0, 0] | 0.04003 [0.02494, 0.05788] | 0.04003 [0.02494, 0.05788] |
| delivered_bitrate_kbps | 4155 [4091, 4219] | 3916 [3842, 3990] | 3865 [3789, 3938] | 3917 [3846, 3986] | 4214 [4146, 4281] | 239.1 [220.2, 258.6] | 290.6 [269.8, 312.2] | 238.4 [224.3, 252.7] | -58.79 [-72.37, -44.81] |
| switch_count (lower better) | 4.191 [4.069, 4.318] | 5.434 [5.248, 5.624] | 6.779 [6.531, 7.034] | 12.29 [12.03, 12.55] | 13.02 [12.71, 13.34] | 1.242 [1.096, 1.39] | 2.588 [2.379, 2.802] | 8.1 [7.888, 8.314] | 8.829 [8.582, 9.079] |
| switch_magnitude_rungs (lower better) | 6.779 [6.664, 6.896] | 10.16 [9.887, 10.43] | 13.22 [12.81, 13.65] | 16.66 [16.38, 16.94] | 17.75 [17.38, 18.13] | 3.38 [3.139, 3.619] | 6.445 [6.061, 6.837] | 9.885 [9.639, 10.13] | 10.97 [10.63, 11.31] |
| switch_magnitude_kbps (lower better) | 6208 [6101, 6317] | 8910 [8661, 9163] | 9993 [9693, 1.03e+04] | 1.601e+04 [1.573e+04, 1.631e+04] | 1.792e+04 [1.751e+04, 1.834e+04] | 2702 [2491, 2918] | 3785 [3526, 4049] | 9804 [9548, 1.007e+04] | 1.171e+04 [1.134e+04, 1.209e+04] |
| yin_qoe_vmaf | 88.23 [87.66, 88.78] | 84.34 [83.66, 84.98] | 82.17 [81.48, 82.83] | 80.79 [79.96, 81.59] | 75.14 [71.76, 78.05] | 3.892 [3.67, 4.115] | 6.062 [5.773, 6.359] | 7.446 [7.056, 7.86] | 13.1 [10.58, 16.06] |
| worst_stall_s (lower better) | 0.2004 [0.1679, 0.236] | 0.3158 [0.2845, 0.349] | 0.2682 [0.2421, 0.2954] | 1.414 [1.299, 1.548] | 1.915 [1.711, 2.142] | 0.1153 [0.08242, 0.1468] | 0.06776 [0.03536, 0.09809] | 1.213 [1.103, 1.341] | 1.714 [1.523, 1.929] |
| worst_segment_vmaf | 62.83 [62.45, 63.2] | 57.02 [56.43, 57.59] | 44.89 [44.11, 45.67] | 57.67 [57.13, 58.2] | 62.06 [61.64, 62.48] | 5.815 [5.413, 6.223] | 17.94 [17.23, 18.66] | 5.166 [4.782, 5.553] | 0.7728 [0.571, 0.979] |
| vmaf_p5 | 84.15 [83.58, 84.7] | 79.05 [78.29, 79.79] | 69.67 [68.72, 70.6] | 79.38 [78.65, 80.08] | 85.07 [84.49, 85.65] | 5.098 [4.727, 5.48] | 14.48 [13.86, 15.12] | 4.774 [4.395, 5.172] | -0.9205 [-1.156, -0.6808] |
| worst_segment_bitrate_kbps | 545.6 [540.9, 550] | 472.5 [465.9, 479.1] | 369.5 [361.3, 377.5] | 468.6 [461.7, 475.4] | 531.1 [525.7, 536.3] | 73.06 [68.51, 77.63] | 176.1 [168.8, 183.4] | 76.95 [72.02, 81.95] | 14.5 [12.31, 16.75] |
| worst_switch_step_rungs (lower better) | 3.224 [3.175, 3.272] | 3.986 [3.936, 4.035] | 4.474 [4.427, 4.523] | 3.76 [3.709, 3.809] | 3.992 [3.948, 4.036] | 0.7625 [0.73, 0.7958] | 1.251 [1.205, 1.298] | 0.536 [0.5029, 0.5693] | 0.7682 [0.7373, 0.7998] |
| redownload_bytes (lower better) | 3.179e+05 [3.073e+05, 3.282e+05] | 2.753e+06 [2.622e+06, 2.887e+06] | 2.892e+06 [2.752e+06, 3.032e+06] | 3.788e+06 [3.649e+06, 3.93e+06] | 2.153e+06 [2.054e+06, 2.254e+06] | 2.435e+06 [2.3e+06, 2.573e+06] | 2.574e+06 [2.431e+06, 2.718e+06] | 3.471e+06 [3.328e+06, 3.615e+06] | 1.835e+06 [1.731e+06, 1.942e+06] |
| total_bytes (lower better) | 5.23e+07 [5.149e+07, 5.31e+07] | 5.285e+07 [5.199e+07, 5.37e+07] | 5.205e+07 [5.118e+07, 5.29e+07] | 5.398e+07 [5.317e+07, 5.479e+07] | 5.595e+07 [5.518e+07, 5.671e+07] | 5.502e+05 [3.496e+05, 7.432e+05] | -2.524e+05 [-4.576e+05, -5.591e+04] | 1.683e+06 [1.496e+06, 1.867e+06] | 3.645e+06 [3.416e+06, 3.87e+06] |
| ssim_db_mean | 18.87 [18.8, 18.93] | 18.5 [18.42, 18.57] | 18.35 [18.27, 18.43] | 18.53 [18.46, 18.6] | 18.88 [18.81, 18.94] | 0.3704 [0.3482, 0.3929] | 0.5139 [0.487, 0.5418] | 0.3332 [0.3166, 0.3506] | -0.01298 [-0.02618, 0.0005757] |
| ssim_db_abs_change (lower better) | 0.6898 [0.6861, 0.6934] | 0.8215 [0.8156, 0.8276] | 0.9034 [0.895, 0.9121] | 0.7067 [0.7014, 0.7121] | 0.6726 [0.6673, 0.6781] | 0.1317 [0.1255, 0.1381] | 0.2136 [0.2039, 0.2236] | 0.0169 [0.01198, 0.02195] | -0.01718 [-0.02223, -0.01201] |
| puffer_objective | 17.99 [17.89, 18.08] | 17.42 [17.31, 17.53] | 17.25 [17.13, 17.35] | 16.79 [16.64, 16.92] | 15.6 [14.95, 16.16] | 0.5662 [0.5313, 0.6012] | 0.7387 [0.6976, 0.7803] | 1.2 [1.131, 1.272] | 2.384 [1.885, 2.975] |
| ssim_db_switch_part (lower better) | 0.1581 [0.1561, 0.1602] | 0.2784 [0.2721, 0.2849] | 0.3808 [0.3698, 0.3919] | 0.3219 [0.3167, 0.3271] | 0.3221 [0.3153, 0.3291] | 0.1204 [0.114, 0.1268] | 0.2227 [0.2116, 0.2341] | 0.1638 [0.1585, 0.1691] | 0.164 [0.157, 0.1712] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1048 [0.02359, 0.2134] | 1.146 [0.9453, 1.295] | 0.8816 [0.7398, 1.027] | 7.304 [6.953, 7.785] | 11.61 [11.12, 12.11] | 1.041 (ub 1.173) | 0.7768 (ub 0.8974) | 7.2 (ub 7.554) | 11.5 (ub 11.9) |
| stall_duration_s_p99 | 9.8 [7.739, 12.66] | 9.734 [8.126, 12.9] | 6.759 [5.533, 9.066] | 22.97 [18.63, 27.72] | 36.35 [29.76, 46.3] | -0.06587 (ub 1.409) | -3.041 (ub -1.516) | 13.17 (ub 15.3) | 26.55 (ub 33.55) |
| stall_duration_s_max | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 172.1 [84.34, 172.1] | 1456 [866.1, 1456] | 0 (ub 8.618) | 0 (ub 0) | 54.4 (ub 79.6) | 1338 (ub 1363) |
| startup_time_s_p90 | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.318, 1.576] | 1.448 [1.318, 1.576] | 0 (ub 0) | 0 (ub 0) | -0.000427 (ub 0) | -0.000427 (ub 0) |
| startup_time_s_p99 | 5.412 [4.238, 7.075] | 5.412 [4.238, 7.075] | 5.412 [4.238, 7.075] | 7.062 [5.222, 7.526] | 7.062 [5.222, 7.526] | 0 (ub 0) | 0 (ub 0) | 1.65 (ub 2.179) | 1.65 (ub 2.179) |
| startup_time_s_max | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 30.42 [20.51, 30.42] | 30.42 [20.51, 30.42] | 0 (ub 0) | 0 (ub 0) | 10.3 (ub 10.3) | 10.3 (ub 10.3) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 1 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 5 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 301.8 [280.6, 323.6], p 0.0001 | 366.3 [342.4, 391.3], p 0.0001 | 569.7 [549.1, 590.5], p 0.0001 | 543.3 [465.5, 633.7], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 409.9 [383, 437.2], p 0.0001 | 517.7 [485.8, 550.8], p 0.0001 | 961.9 [934.1, 989.7], p 0.0001 | 1012 [927.7, 1109], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 311.8 [289.5, 334.4], p 0.0001 | 368.6 [344, 394.2], p 0.0001 | 699.6 [672.4, 727.5], p 0.0001 | 907.8 [755.4, 1087], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 247.2 [229.1, 266], p 0.0001 | 297.5 [277.1, 318.6], p 0.0001 | 469.6 [451.4, 488.3], p 0.0001 | 472 [394.6, 562.5], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
