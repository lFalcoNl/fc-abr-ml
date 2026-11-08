# R19 simulator development check (r19e_s2, none_j0, 4000 windows): PASS

Candidate R19_r19e_s2_none_j0. 4000 windows, 3625 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 7.25. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 296.6 | 26.81 | True |
| dashjs_throughput:rebuffer_ratio | 0.00163 | 7.25 | True |
| dashjs_throughput:vmaf_mean | 2.656 | 32.99 | True |
| dashjs_bola:yin_qoe_bitrate | 361.1 | 28.95 | True |
| dashjs_bola:vmaf_mean | 4.04 | 40.45 | True |
| robustmpc:yin_qoe_bitrate | 564.5 | 54.12 | True |
| robustmpc:rebuffer_ratio | 0.01907 | 32.97 | True |
| robustmpc:vmaf_mean | 2.139 | 33.10 | True |
| fugu:yin_qoe_bitrate | 538.1 | 12.52 | True |
| fugu:rebuffer_ratio | 0.03543 | 38.62 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0005022 | 2.42 | - |
| (fugu:vmaf_mean, descriptive) | 0.2657 | 6.61 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -63.67, 95% CI [-77.27, -49.83]
- vmaf_p5 vs fugu: ML advantage -0.9182, 95% CI [-1.151, -0.6837]
- total_bytes vs dashjs_bola: ML advantage -2.207e+05, 95% CI [-4.276e+05, -2.244e+04]
- ssim_db_mean vs fugu: ML advantage -0.01897, 95% CI [-0.03218, -0.00525]
- ssim_db_abs_change vs fugu: ML advantage -0.01837, 95% CI [-0.02344, -0.01321]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3977 | 3681 | 296.6 | [275.4, 318.8] | 11.07 | 26.81 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003977 | 0.005607 | 0.00163 | [0.001187, 0.00206] | 0.0002248 | 7.251 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.66 | 90.01 | 2.656 | [2.496, 2.815] | 0.08053 | 32.99 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3977 | 3616 | 361.1 | [337.1, 386.2] | 12.48 | 28.95 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.66 | 88.62 | 4.04 | [3.848, 4.238] | 0.09988 | 40.45 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3977 | 3413 | 564.5 | [543.9, 585.2] | 10.43 | 54.12 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003977 | 0.02305 | 0.01907 | [0.01793, 0.02022] | 0.0005785 | 32.97 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.66 | 90.52 | 2.139 | [2.015, 2.268] | 0.0646 | 33.1 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3977 | 3439 | 538.1 | [460.5, 628.7] | 42.99 | 12.52 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003977 | 0.03941 | 0.03543 | [0.0337, 0.0373] | 0.0009173 | 38.62 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003977 | 0.004479 | 0.0005022 | [8.284e-05, 0.0008986] | 0.0002075 | 2.42 | 0.00930 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.66 | 92.4 | 0.2657 | [0.1869, 0.3458] | 0.04018 | 6.613 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 296.6 [275.4, 318.8] | -8.286 [-26.48, 11.69] | 601.5 [571, 633.3] | n/a | 8.059 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.00163 [0.001187, 0.00206] | 0.0001773 [9.921e-05, 0.0002673] | 0.003083 [0.002191, 0.003928] | n/a | 5.869 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.656 [2.496, 2.815] | 0.03903 [-0.02426, 0.1095] | 5.273 [5.032, 5.528] | n/a | 2.656 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 361.1 [337.1, 386.2] | 18.59 [-3.074, 41.56] | 703.7 [669.6, 738.3] | n/a | 9.987 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.04 [3.848, 4.238] | 0.2959 [0.2028, 0.3964] | 7.784 [7.512, 8.064] | n/a | 4.04 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 564.5 [543.9, 585.2] | 193.9 [180.8, 207.4] | 935.2 [907.8, 963.3] | n/a | 16.54 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.01907 [0.01793, 0.02022] | 0.0005338 [0.0003641, 0.0007215] | 0.03761 [0.03577, 0.03944] | n/a | 68.66 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.139 [2.015, 2.268] | -0.0009024 [-0.03624, 0.03454] | 4.278 [4.071, 4.493] | n/a | 2.139 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 538.1 [460.5, 628.7] | 69.55 [59.61, 79.39] | 1007 [858.8, 1186] | n/a | 15.65 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03543 [0.0337, 0.0373] | 0.0007927 [0.000529, 0.00108] | 0.07007 [0.06748, 0.0728] | n/a | 127.5 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 2000 | -8.286 [-26.48, 11.69] | 0.0001773 [9.921e-05, 0.0002673] | 0.03903 [-0.02426, 0.1095] | 18.59 [-3.074, 41.56] | 0.2959 [0.2028, 0.3964] | 193.9 [180.8, 207.4] | 0.0005338 [0.0003641, 0.0007215] | -0.0009024 [-0.03624, 0.03454] | 69.55 [59.61, 79.39] | 0.0007927 [0.000529, 0.00108] |
| slow | 2000 | 601.5 [571, 633.3] | 0.003083 [0.002191, 0.003928] | 5.273 [5.032, 5.528] | 703.7 [669.6, 738.3] | 7.784 [7.512, 8.064] | 935.2 [907.8, 963.3] | 0.03761 [0.03577, 0.03944] | 4.278 [4.071, 4.493] | 1007 [858.8, 1186] | 0.07007 [0.06748, 0.0728] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3977 [3909, 4045] | 3681 [3601, 3759] | 3616 [3536, 3695] | 3413 [3333, 3491] | 3439 [3308, 3559] | 296.6 [275.4, 318.8] | 361.1 [337.1, 386.2] | 564.5 [543.9, 585.2] | 538.1 [460.5, 628.7] |
| rebuffer_ratio (lower better) | 0.003977 [0.003186, 0.004841] | 0.005607 [0.00481, 0.006486] | 0.004479 [0.00374, 0.005269] | 0.02305 [0.02164, 0.02451] | 0.03941 [0.03718, 0.04175] | 0.00163 [0.001187, 0.00206] | 0.0005022 [8.284e-05, 0.0008986] | 0.01907 [0.01793, 0.02022] | 0.03543 [0.0337, 0.0373] |
| vmaf_mean | 92.66 [92.38, 92.94] | 90.01 [89.6, 90.4] | 88.62 [88.21, 89.03] | 90.52 [90.15, 90.89] | 92.4 [92.09, 92.7] | 2.656 [2.496, 2.815] | 4.04 [3.848, 4.238] | 2.139 [2.015, 2.268] | 0.2657 [0.1869, 0.3458] |
| p1203_o46 | 4.043 [4.019, 4.067] | 3.761 [3.731, 3.791] | 3.701 [3.669, 3.732] | 3.581 [3.547, 3.614] | 3.504 [3.465, 3.541] | 0.282 [0.2672, 0.2971] | 0.3421 [0.3244, 0.3603] | 0.4622 [0.4428, 0.482] | 0.5391 [0.515, 0.5637] |
| stall_count (lower better) | 0.425 [0.3445, 0.5111] | 0.7275 [0.6529, 0.8091] | 0.5833 [0.5128, 0.6604] | 1.847 [1.744, 1.953] | 3.735 [3.571, 3.903] | 0.3025 [0.2474, 0.3538] | 0.1583 [0.1082, 0.2051] | 1.422 [1.343, 1.503] | 3.31 [3.171, 3.451] |
| stall_duration_s (lower better) | 0.5132 [0.3886, 0.654] | 0.6769 [0.5505, 0.8176] | 0.5487 [0.4307, 0.6826] | 2.635 [2.439, 2.847] | 6.545 [5.19, 8.136] | 0.1637 [0.1111, 0.2142] | 0.03548 [-0.01405, 0.08137] | 2.121 [1.972, 2.28] | 6.032 [4.781, 7.499] |
| startup_time_s (lower better) | 0.6056 [0.5689, 0.6434] | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.646 [0.601, 0.6934] | 0.646 [0.601, 0.6934] | 0.0004501 [-0.0006804, 0.002177] | 0.0004501 [-0.0006804, 0.002177] | 0.04048 [0.02542, 0.05822] | 0.04048 [0.02542, 0.05822] |
| delivered_bitrate_kbps | 4150 [4086, 4214] | 3916 [3842, 3990] | 3865 [3789, 3938] | 3917 [3846, 3986] | 4214 [4146, 4281] | 234.2 [215.4, 253.8] | 285.7 [264.8, 307.4] | 233.5 [219.5, 247.9] | -63.67 [-77.27, -49.83] |
| switch_count (lower better) | 4.213 [4.093, 4.338] | 5.434 [5.248, 5.624] | 6.779 [6.531, 7.034] | 12.29 [12.03, 12.55] | 13.02 [12.71, 13.34] | 1.221 [1.075, 1.369] | 2.567 [2.358, 2.78] | 8.079 [7.866, 8.293] | 8.807 [8.559, 9.061] |
| switch_magnitude_rungs (lower better) | 6.768 [6.654, 6.885] | 10.16 [9.887, 10.43] | 13.22 [12.81, 13.65] | 16.66 [16.38, 16.94] | 17.75 [17.38, 18.13] | 3.391 [3.152, 3.63] | 6.456 [6.074, 6.848] | 9.896 [9.65, 10.14] | 10.98 [10.64, 11.32] |
| switch_magnitude_kbps (lower better) | 6204 [6097, 6313] | 8910 [8661, 9163] | 9993 [9693, 1.03e+04] | 1.601e+04 [1.573e+04, 1.631e+04] | 1.792e+04 [1.751e+04, 1.834e+04] | 2706 [2495, 2921] | 3789 [3525, 4053] | 9808 [9549, 1.007e+04] | 1.172e+04 [1.134e+04, 1.21e+04] |
| yin_qoe_vmaf | 88.2 [87.63, 88.75] | 84.34 [83.66, 84.98] | 82.17 [81.48, 82.83] | 80.79 [79.96, 81.59] | 75.14 [71.76, 78.05] | 3.865 [3.644, 4.088] | 6.036 [5.744, 6.332] | 7.419 [7.036, 7.822] | 13.07 [10.55, 16.03] |
| worst_stall_s (lower better) | 0.2022 [0.1682, 0.2397] | 0.3158 [0.2845, 0.349] | 0.2682 [0.2421, 0.2954] | 1.414 [1.299, 1.548] | 1.915 [1.711, 2.142] | 0.1135 [0.07867, 0.1457] | 0.06596 [0.03138, 0.09788] | 1.211 [1.105, 1.331] | 1.712 [1.521, 1.927] |
| worst_segment_vmaf | 62.85 [62.47, 63.22] | 57.02 [56.43, 57.59] | 44.89 [44.11, 45.67] | 57.67 [57.13, 58.2] | 62.06 [61.64, 62.48] | 5.832 [5.429, 6.239] | 17.96 [17.25, 18.68] | 5.183 [4.8, 5.57] | 0.7902 [0.589, 0.9965] |
| vmaf_p5 | 84.15 [83.59, 84.7] | 79.05 [78.29, 79.79] | 69.67 [68.72, 70.6] | 79.38 [78.65, 80.08] | 85.07 [84.49, 85.65] | 5.1 [4.732, 5.484] | 14.48 [13.87, 15.12] | 4.776 [4.399, 5.17] | -0.9182 [-1.151, -0.6837] |
| worst_segment_bitrate_kbps | 545.5 [540.8, 550] | 472.5 [465.9, 479.1] | 369.5 [361.3, 377.5] | 468.6 [461.7, 475.4] | 531.1 [525.7, 536.3] | 73 [68.44, 77.58] | 176.1 [168.7, 183.3] | 76.89 [71.96, 81.88] | 14.44 [12.26, 16.69] |
| worst_switch_step_rungs (lower better) | 3.193 [3.145, 3.24] | 3.986 [3.936, 4.035] | 4.474 [4.427, 4.523] | 3.76 [3.709, 3.809] | 3.992 [3.948, 4.036] | 0.7935 [0.7609, 0.8268] | 1.282 [1.236, 1.329] | 0.567 [0.534, 0.6001] | 0.7993 [0.7687, 0.8304] |
| redownload_bytes (lower better) | 3.444e+05 [3.325e+05, 3.563e+05] | 2.753e+06 [2.622e+06, 2.887e+06] | 2.892e+06 [2.752e+06, 3.032e+06] | 3.788e+06 [3.649e+06, 3.93e+06] | 2.153e+06 [2.054e+06, 2.254e+06] | 2.408e+06 [2.273e+06, 2.547e+06] | 2.547e+06 [2.404e+06, 2.693e+06] | 3.444e+06 [3.301e+06, 3.59e+06] | 1.809e+06 [1.704e+06, 1.916e+06] |
| total_bytes (lower better) | 5.227e+07 [5.146e+07, 5.307e+07] | 5.285e+07 [5.199e+07, 5.37e+07] | 5.205e+07 [5.118e+07, 5.29e+07] | 5.398e+07 [5.317e+07, 5.479e+07] | 5.595e+07 [5.518e+07, 5.671e+07] | 5.819e+05 [3.806e+05, 7.75e+05] | -2.207e+05 [-4.276e+05, -2.244e+04] | 1.715e+06 [1.528e+06, 1.898e+06] | 3.676e+06 [3.448e+06, 3.901e+06] |
| ssim_db_mean | 18.86 [18.8, 18.92] | 18.5 [18.42, 18.57] | 18.35 [18.27, 18.43] | 18.53 [18.46, 18.6] | 18.88 [18.81, 18.94] | 0.3644 [0.342, 0.3872] | 0.5079 [0.4807, 0.5362] | 0.3272 [0.3104, 0.3445] | -0.01897 [-0.03218, -0.00525] |
| ssim_db_abs_change (lower better) | 0.691 [0.6872, 0.6947] | 0.8215 [0.8156, 0.8276] | 0.9034 [0.895, 0.9121] | 0.7067 [0.7014, 0.7121] | 0.6726 [0.6673, 0.6781] | 0.1305 [0.1243, 0.1369] | 0.2124 [0.2027, 0.2224] | 0.01571 [0.01075, 0.02078] | -0.01837 [-0.02344, -0.01321] |
| puffer_objective | 17.98 [17.88, 18.07] | 17.42 [17.31, 17.53] | 17.25 [17.13, 17.35] | 16.79 [16.64, 16.92] | 15.6 [14.95, 16.16] | 0.5578 [0.5222, 0.593] | 0.7303 [0.6888, 0.7724] | 1.191 [1.123, 1.262] | 2.376 [1.878, 2.967] |
| ssim_db_switch_part (lower better) | 0.1577 [0.1557, 0.1598] | 0.2784 [0.2721, 0.2849] | 0.3808 [0.3698, 0.3919] | 0.3219 [0.3167, 0.3271] | 0.3221 [0.3153, 0.3291] | 0.1207 [0.1143, 0.1272] | 0.223 [0.2119, 0.2345] | 0.1642 [0.1588, 0.1695] | 0.1644 [0.1573, 0.1716] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1048 [0.02359, 0.2215] | 1.146 [0.9453, 1.295] | 0.8816 [0.7398, 1.027] | 7.304 [6.953, 7.785] | 11.61 [11.12, 12.11] | 1.041 (ub 1.174) | 0.7768 (ub 0.8957) | 7.2 (ub 7.554) | 11.5 (ub 11.9) |
| stall_duration_s_p99 | 9.808 [7.912, 13.87] | 9.734 [8.126, 12.9] | 6.759 [5.533, 9.066] | 22.97 [18.63, 27.72] | 36.35 [29.76, 46.3] | -0.07457 (ub 1.341) | -3.05 (ub -1.584) | 13.16 (ub 15) | 26.54 (ub 33.43) |
| stall_duration_s_max | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 117.7 [85.29, 117.7] | 172.1 [84.34, 172.1] | 1456 [866.1, 1456] | 0 (ub 8.618) | 0 (ub 0) | 54.4 (ub 79.6) | 1338 (ub 1363) |
| startup_time_s_p90 | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.319, 1.575] | 1.448 [1.318, 1.576] | 1.448 [1.318, 1.576] | 0 (ub 0) | 0 (ub 0) | -0.000427 (ub 0) | -0.000427 (ub 0) |
| startup_time_s_p99 | 5.3 [4.238, 7.075] | 5.412 [4.238, 7.075] | 5.412 [4.238, 7.075] | 7.062 [5.222, 7.526] | 7.062 [5.222, 7.526] | 0.1119 (ub 0.4664) | 0.1119 (ub 0.4664) | 1.762 (ub 2.25) | 1.762 (ub 2.25) |
| startup_time_s_max | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 20.12 [15.26, 20.12] | 30.42 [20.51, 30.42] | 30.42 [20.51, 30.42] | 0 (ub 0) | 0 (ub 0) | 10.3 (ub 10.3) | 10.3 (ub 10.3) |

## Gate: PASS (gate_holds: True; primary_all_rejected: True; secondary_ok: True; violations: 0)

gate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok (no comparator significantly better after Holm, one-sided, family-wise 0.05, across 80 cells: secondary metrics, regime x metric, p90/p99 stall-time/startup tails; the 16 cells of EXCLUDED_CELLS / EXCLUDED_SECONDARY / DESCRIPTIVE_SECONDARY are outside the family, descriptive only; audit R3 A1, DECISIONS 2026-11-05 14:54Z, 18:12Z).
(uncorrected one-sided 0.05 cells, descriptive: 1 of 80)
(excluded cells, outside the gate family, descriptive: 16 cells, 5 with uncorrected p <= 0.05)

## Yin-weight sensitivity (registered, descriptive, outside Holm): ML advantage [95% CI], p

| preset | dashjs_throughput | dashjs_bola | robustmpc | fugu |
|---|---|---|---|---|
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 296.6 [275.4, 318.8], p 0.0001 | 361.1 [337.1, 386.2], p 0.0001 | 564.5 [543.9, 585.2], p 0.0001 | 538.1 [460.5, 628.7], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 404.9 [377.8, 432.5], p 0.0001 | 512.7 [480.5, 546], p 0.0001 | 956.9 [929.1, 984.9], p 0.0001 | 1007 [922.5, 1104], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 306.5 [284.4, 329.3], p 0.0001 | 363.3 [338.6, 389.3], p 0.0001 | 694.3 [667.2, 721.8], p 0.0001 | 902.4 [750.2, 1082], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 243 [224.8, 262.1], p 0.0001 | 293.2 [272.7, 314.7], p 0.0001 | 465.4 [447.3, 483.7], p 0.0001 | 467.8 [390.4, 558.3], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
