# R19 simulator development check (r19n, none_j0, 4000 windows): FAIL

Candidate R19_r19n_none_j0. 4000 windows, 3625 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 6.96. analysis14 gate: primary_all_rejected True, secondary_ok False (3 violations of 80 cells) -> gate_holds False.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 326.9 | 30.38 | True |
| dashjs_throughput:rebuffer_ratio | 0.001585 | 6.96 | True |
| dashjs_throughput:vmaf_mean | 2.827 | 34.32 | True |
| dashjs_bola:yin_qoe_bitrate | 391.4 | 32.13 | True |
| dashjs_bola:vmaf_mean | 4.211 | 41.73 | True |
| robustmpc:yin_qoe_bitrate | 594.8 | 58.68 | True |
| robustmpc:rebuffer_ratio | 0.01903 | 32.82 | True |
| robustmpc:vmaf_mean | 2.309 | 35.63 | True |
| fugu:yin_qoe_bitrate | 568.4 | 13.30 | True |
| fugu:rebuffer_ratio | 0.03538 | 38.61 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.000457 | 2.18 | - |
| (fugu:vmaf_mean, descriptive) | 0.4362 | 11.40 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -31.69, 95% CI [-45.08, -17.93]
- vmaf_p5 vs fugu: ML advantage -0.2242, 95% CI [-0.4121, -0.03227]
- total_bytes vs dashjs_bola: ML advantage -4.529e+05, 95% CI [-6.574e+05, -2.563e+05]
- ssim_db_abs_change vs fugu: ML advantage -0.01579, 95% CI [-0.02075, -0.01064]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 4007 | 3681 | 326.9 | [305.9, 348.2] | 10.76 | 30.38 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.004022 | 0.005607 | 0.001585 | [0.001134, 0.002021] | 0.0002277 | 6.961 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.83 | 90.01 | 2.827 | [2.666, 2.989] | 0.08237 | 34.32 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 4007 | 3616 | 391.4 | [367.8, 415.9] | 12.18 | 32.13 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.83 | 88.62 | 4.211 | [4.016, 4.412] | 0.1009 | 41.73 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 4007 | 3413 | 594.8 | [575, 614.9] | 10.14 | 58.68 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.004022 | 0.02305 | 0.01903 | [0.01789, 0.02018] | 0.0005798 | 32.82 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.83 | 90.52 | 2.309 | [2.185, 2.438] | 0.06481 | 35.63 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 4007 | 3439 | 568.4 | [490.9, 658.7] | 42.73 | 13.3 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.004022 | 0.03941 | 0.03538 | [0.03365, 0.03727] | 0.0009165 | 38.61 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.004022 | 0.004479 | 0.000457 | [3.666e-05, 0.0008571] | 0.0002093 | 2.183 | 0.01680 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.83 | 92.4 | 0.4362 | [0.3602, 0.5121] | 0.03828 | 11.4 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 326.9 [305.9, 348.2] | 45.58 [27.83, 65.48] | 608.1 [577.6, 639.6] | n/a | 8.881 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001585 [0.001134, 0.002021] | 0.000177 [0.0001058, 0.0002634] | 0.002993 [0.002098, 0.003846] | n/a | 5.706 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.827 [2.666, 2.989] | 0.1726 [0.102, 0.2549] | 5.481 [5.234, 5.745] | n/a | 2.827 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 391.4 [367.8, 415.9] | 72.45 [51.16, 95.41] | 710.3 [676.5, 744.5] | n/a | 10.82 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.211 [4.016, 4.412] | 0.4295 [0.3298, 0.5377] | 7.992 [7.717, 8.274] | n/a | 4.211 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 594.8 [575, 614.9] | 247.8 [235.3, 260.5] | 941.8 [914, 970.2] | n/a | 17.43 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01903 [0.01789, 0.02018] | 0.0005335 [0.0003593, 0.0007303] | 0.03752 [0.03567, 0.03937] | n/a | 68.5 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.309 [2.185, 2.438] | 0.1327 [0.1058, 0.1632] | 4.486 [4.277, 4.701] | n/a | 2.309 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 568.4 [490.9, 658.7] | 123.4 [114, 132.8] | 1013 [866.7, 1192] | n/a | 16.53 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03538 [0.03365, 0.03727] | 0.0007924 [0.0005247, 0.001087] | 0.06998 [0.06739, 0.07271] | n/a | 127.4 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 2000 | 45.58 [27.83, 65.48] | 0.000177 [0.0001058, 0.0002634] | 0.1726 [0.102, 0.2549] | 72.45 [51.16, 95.41] | 0.4295 [0.3298, 0.5377] | 247.8 [235.3, 260.5] | 0.0005335 [0.0003593, 0.0007303] | 0.1327 [0.1058, 0.1632] | 123.4 [114, 132.8] | 0.0007924 [0.0005247, 0.001087] |
| slow | 2000 | 608.1 [577.6, 639.6] | 0.002993 [0.002098, 0.003846] | 5.481 [5.234, 5.745] | 710.3 [676.5, 744.5] | 7.992 [7.717, 8.274] | 941.8 [914, 970.2] | 0.03752 [0.03567, 0.03937] | 4.486 [4.277, 4.701] | 1013 [866.7, 1192] | 0.06998 [0.06739, 0.07271] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 4007 [3938, 4076] | 3681 [3601, 3759] | 3616 [3536, 3695] | 3413 [3333, 3491] | 3439 [3308, 3559] | 326.9 [305.9, 348.2] | 391.4 [367.8, 415.9] | 594.8 [575, 614.9] | 568.4 [490.9, 658.7] |
| rebuffer_ratio (lower better) | 0.004022 [0.003249, 0.004866] | 0.005607 [0.00481, 0.006486] | 0.004479 [0.00374, 0.005269] | 0.02305 [0.02164, 0.02451] | 0.03941 [0.03718, 0.04175] | 0.001585 [0.001134, 0.002021] | 0.000457 [3.666e-05, 0.0008571] | 0.01903 [0.01789, 0.02018] | 0.03538 [0.03365, 0.03727] |
| vmaf_mean | 92.83 [92.56, 93.1] | 90.01 [89.6, 90.4] | 88.62 [88.21, 89.03] | 90.52 [90.15, 90.89] | 92.4 [92.09, 92.7] | 2.827 [2.666, 2.989] | 4.211 [4.016, 4.412] | 2.309 [2.185, 2.438] | 0.4362 [0.3602, 0.5121] |
| p1203_o46 | 4.05 [4.026, 4.074] | 3.761 [3.731, 3.791] | 3.701 [3.669, 3.732] | 3.581 [3.547, 3.614] | 3.504 [3.465, 3.541] | 0.2889 [0.2741, 0.3038] | 0.349 [0.3314, 0.3671] | 0.4691 [0.4501, 0.4886] | 0.546 [0.5221, 0.5703] |
| stall_count (lower better) | 0.4562 [0.3721, 0.5476] | 0.7275 [0.6529, 0.8091] | 0.5833 [0.5128, 0.6604] | 1.847 [1.744, 1.953] | 3.735 [3.571, 3.903] | 0.2712 [0.2085, 0.3292] | 0.127 [0.06756, 0.1805] | 1.391 [1.309, 1.474] | 3.279 [3.139, 3.421] |
| stall_duration_s (lower better) | 0.511 [0.3894, 0.6462] | 0.6769 [0.5505, 0.8176] | 0.5487 [0.4307, 0.6826] | 2.635 [2.439, 2.847] | 6.545 [5.19, 8.136] | 0.1659 [0.112, 0.2187] | 0.03767 [-0.01201, 0.08436] | 2.124 [1.973, 2.286] | 6.034 [4.779, 7.512] |
| startup_time_s (lower better) | 0.646 [0.601, 0.6934] | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.646 [0.601, 0.6934] | 0.646 [0.601, 0.6934] | -0.04003 [-0.05788, -0.02494] | -0.04003 [-0.05788, -0.02494] | 0 [0, 0] | 0 [0, 0] |
| delivered_bitrate_kbps | 4182 [4118, 4247] | 3916 [3842, 3990] | 3865 [3789, 3938] | 3917 [3846, 3986] | 4214 [4146, 4281] | 266.2 [248, 285.3] | 317.7 [297.4, 338.8] | 265.5 [251.9, 279.2] | -31.69 [-45.08, -17.93] |
| switch_count (lower better) | 4.056 [3.929, 4.187] | 5.434 [5.248, 5.624] | 6.779 [6.531, 7.034] | 12.29 [12.03, 12.55] | 13.02 [12.71, 13.34] | 1.378 [1.232, 1.525] | 2.724 [2.52, 2.935] | 8.236 [8.029, 8.448] | 8.964 [8.722, 9.208] |
| switch_magnitude_rungs (lower better) | 6.839 [6.724, 6.958] | 10.16 [9.887, 10.43] | 13.22 [12.81, 13.65] | 16.66 [16.38, 16.94] | 17.75 [17.38, 18.13] | 3.32 [3.078, 3.561] | 6.385 [6, 6.778] | 9.824 [9.578, 10.07] | 10.91 [10.57, 11.25] |
| switch_magnitude_kbps (lower better) | 6239 [6130, 6349] | 8910 [8661, 9163] | 9993 [9693, 1.03e+04] | 1.601e+04 [1.573e+04, 1.631e+04] | 1.792e+04 [1.751e+04, 1.834e+04] | 2671 [2460, 2885] | 3754 [3494, 4016] | 9773 [9514, 1.004e+04] | 1.168e+04 [1.13e+04, 1.206e+04] |
| yin_qoe_vmaf | 88.29 [87.7, 88.85] | 84.34 [83.66, 84.98] | 82.17 [81.48, 82.83] | 80.79 [79.96, 81.59] | 75.14 [71.76, 78.05] | 3.954 [3.728, 4.181] | 6.125 [5.834, 6.422] | 7.508 [7.122, 7.912] | 13.16 [10.65, 16.11] |
| worst_stall_s (lower better) | 0.1993 [0.1679, 0.2337] | 0.3158 [0.2845, 0.349] | 0.2682 [0.2421, 0.2954] | 1.414 [1.299, 1.548] | 1.915 [1.711, 2.142] | 0.1165 [0.08454, 0.1465] | 0.06888 [0.03694, 0.0985] | 1.214 [1.106, 1.341] | 1.715 [1.525, 1.931] |
| worst_segment_vmaf | 63.23 [62.89, 63.56] | 57.02 [56.43, 57.59] | 44.89 [44.11, 45.67] | 57.67 [57.13, 58.2] | 62.06 [61.64, 62.48] | 6.208 [5.795, 6.621] | 18.33 [17.63, 19.06] | 5.559 [5.186, 5.938] | 1.166 [0.9822, 1.351] |
| vmaf_p5 | 84.85 [84.32, 85.36] | 79.05 [78.29, 79.79] | 69.67 [68.72, 70.6] | 79.38 [78.65, 80.08] | 85.07 [84.49, 85.65] | 5.794 [5.4, 6.188] | 15.17 [14.55, 15.82] | 5.47 [5.107, 5.845] | -0.2242 [-0.4121, -0.03227] |
| worst_segment_bitrate_kbps | 548 [543.6, 552.3] | 472.5 [465.9, 479.1] | 369.5 [361.3, 377.5] | 468.6 [461.7, 475.4] | 531.1 [525.7, 536.3] | 75.47 [70.8, 80.12] | 178.5 [171.2, 185.9] | 79.36 [74.52, 84.25] | 16.91 [14.86, 18.99] |
| worst_switch_step_rungs (lower better) | 3.421 [3.368, 3.474] | 3.986 [3.936, 4.035] | 4.474 [4.427, 4.523] | 3.76 [3.709, 3.809] | 3.992 [3.948, 4.036] | 0.565 [0.5314, 0.5995] | 1.053 [1.004, 1.104] | 0.3385 [0.306, 0.3703] | 0.5707 [0.5405, 0.6017] |
| redownload_bytes (lower better) | 1.874e+05 [1.804e+05, 1.943e+05] | 2.753e+06 [2.622e+06, 2.887e+06] | 2.892e+06 [2.752e+06, 3.032e+06] | 3.788e+06 [3.649e+06, 3.93e+06] | 2.153e+06 [2.054e+06, 2.254e+06] | 2.566e+06 [2.434e+06, 2.7e+06] | 2.704e+06 [2.565e+06, 2.845e+06] | 3.601e+06 [3.462e+06, 3.743e+06] | 1.966e+06 [1.865e+06, 2.069e+06] |
| total_bytes (lower better) | 5.25e+07 [5.169e+07, 5.331e+07] | 5.285e+07 [5.199e+07, 5.37e+07] | 5.205e+07 [5.118e+07, 5.29e+07] | 5.398e+07 [5.317e+07, 5.479e+07] | 5.595e+07 [5.518e+07, 5.671e+07] | 3.497e+05 [1.496e+05, 5.441e+05] | -4.529e+05 [-6.574e+05, -2.563e+05] | 1.483e+06 [1.295e+06, 1.666e+06] | 3.444e+06 [3.214e+06, 3.671e+06] |
| ssim_db_mean | 18.9 [18.84, 18.96] | 18.5 [18.42, 18.57] | 18.35 [18.27, 18.43] | 18.53 [18.46, 18.6] | 18.88 [18.81, 18.94] | 0.4075 [0.3856, 0.43] | 0.551 [0.5245, 0.5785] | 0.3703 [0.3541, 0.387] | 0.02412 [0.0114, 0.03713] |
| ssim_db_abs_change (lower better) | 0.6884 [0.6847, 0.6921] | 0.8215 [0.8156, 0.8276] | 0.9034 [0.895, 0.9121] | 0.7067 [0.7014, 0.7121] | 0.6726 [0.6673, 0.6781] | 0.1331 [0.127, 0.1394] | 0.215 [0.2054, 0.2249] | 0.01829 [0.01341, 0.02328] | -0.01579 [-0.02075, -0.01064] |
| puffer_objective | 18.02 [17.93, 18.12] | 17.42 [17.31, 17.53] | 17.25 [17.13, 17.35] | 16.79 [16.64, 16.92] | 15.6 [14.95, 16.16] | 0.6043 [0.5692, 0.6399] | 0.7768 [0.7365, 0.8175] | 1.238 [1.17, 1.31] | 2.422 [1.922, 3.015] |
| ssim_db_switch_part (lower better) | 0.1599 [0.1578, 0.1621] | 0.2784 [0.2721, 0.2849] | 0.3808 [0.3698, 0.3919] | 0.3219 [0.3167, 0.3271] | 0.3221 [0.3153, 0.3291] | 0.1185 [0.112, 0.125] | 0.2208 [0.2098, 0.2322] | 0.162 [0.1566, 0.1672] | 0.1621 [0.1553, 0.1693] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1717 [0.07044, 0.3113] | 1.146 [0.9453, 1.295] | 0.8816 [0.7398, 1.027] | 7.304 [6.953, 7.785] | 11.61 [11.12, 12.11] | 0.9743 (ub 1.115) | 0.7099 (ub 0.8364) | 7.133 (ub 7.48) | 11.43 (ub 11.83) |
| stall_duration_s_p99 | 10.41 [8.311, 13.87] | 9.734 [8.126, 12.9] | 6.759 [5.533, 9.066] | 22.97 [18.63, 27.72] | 36.35 [29.76, 46.3] | -0.6727 (ub 1.058) | -3.648 (ub -1.801) | 12.56 (ub 14.76) | 25.95 (ub 32.75) |
| stall_duration_s_max | 109.8 [77.88, 109.8] | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 172.1 [84.34, 172.1] | 1456 [866.1, 1456] | 7.892 (ub 16.81) | 7.892 (ub 7.892) | 62.29 (ub 87.79) | 1346 (ub 1371) |
| startup_time_s_p90 | 1.448 [1.318, 1.576] | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.318, 1.576] | 1.448 [1.318, 1.576] | 0.000427 (ub 0.01976) | 0.000427 (ub 0.01976) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_p99 | 7.062 [5.222, 7.526] | 5.412 [4.238, 7.075] | 5.412 [4.238, 7.075] | 7.062 [5.222, 7.526] | 7.062 [5.222, 7.526] | -1.65 (ub -0.253) | -1.65 (ub -0.253) | 0 (ub 0) | 0 (ub 0) |
| startup_time_s_max | 30.42 [20.51, 30.42] | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 30.42 [20.51, 30.42] | 30.42 [20.51, 30.42] | -10.3 (ub -2.888) | -10.3 (ub -2.888) | 0 (ub 0) | 0 (ub 0) |

## Gate: FAIL (gate_holds: False; primary_all_rejected: True; secondary_ok: False; violations: 3)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
- pooled / startup_time_s / dashjs_throughput: ML advantage -0.04003, p 1.1e-06, Holm 8.8e-05
- pooled / startup_time_s / dashjs_bola: ML advantage -0.04003, p 1.1e-06, Holm 8.8e-05
- pooled / total_bytes / dashjs_bola: ML advantage -4.529e+05, p 5.1e-06, Holm 0.0004
(uncorrected one-sided 0.05 cells, descriptive: 5 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 4 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 326.9 [305.9, 348.2], p 0.0001 | 391.4 [367.8, 415.9], p 0.0001 | 594.8 [575, 614.9], p 0.0001 | 568.4 [490.9, 658.7], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 433.7 [407.4, 460.6], p 0.0001 | 541.5 [509.9, 574.3], p 0.0001 | 985.7 [958.6, 1013], p 0.0001 | 1036 [952.2, 1132], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 334.4 [312.6, 356.9], p 0.0001 | 391.2 [366.9, 416.4], p 0.0001 | 722.2 [696.2, 749.1], p 0.0001 | 930.4 [778.4, 1109], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 268 [250, 286.3], p 0.0001 | 318.2 [298.2, 339], p 0.0001 | 490.4 [472.9, 508.2], p 0.0001 | 492.8 [415.3, 583.4], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
