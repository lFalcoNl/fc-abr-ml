# R19 simulator development check (r19c, none_j0, 4000 windows): PASS

Candidate R19_r19c_none_j0. 4000 windows, 3625 recordings, B=10000, seed 14050. analysis14 19fbb1887094aec9 from git origin/main (matches HASHES14.json). Primary: 10 of 10 Holm-rejected (all); min z 7.56. analysis14 gate: primary_all_rejected True, secondary_ok True (0 violations of 80 cells) -> gate_holds True.

PASS iff analysis14 gate_holds (all 10 primaries Holm-rejected AND secondary_ok).

## Primary z (advantage / boot_sd)

| test | advantage | z | Holm reject |
|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 297.2 | 26.90 | True |
| dashjs_throughput:rebuffer_ratio | 0.001662 | 7.56 | True |
| dashjs_throughput:vmaf_mean | 2.662 | 33.08 | True |
| dashjs_bola:yin_qoe_bitrate | 361.7 | 29.03 | True |
| dashjs_bola:vmaf_mean | 4.046 | 40.52 | True |
| robustmpc:yin_qoe_bitrate | 565.1 | 53.81 | True |
| robustmpc:rebuffer_ratio | 0.0191 | 32.58 | True |
| robustmpc:vmaf_mean | 2.144 | 33.27 | True |
| fugu:yin_qoe_bitrate | 538.7 | 12.53 | True |
| fugu:rebuffer_ratio | 0.03546 | 38.54 | True |
| (dashjs_bola:rebuffer_ratio, descriptive) | 0.0005341 | 2.68 | - |
| (fugu:vmaf_mean, descriptive) | 0.2713 | 6.80 | - |

## Informational: W3 secondary LOSS cells (pooled 95% CI < 0, startup excluded)

- delivered_bitrate_kbps vs fugu: ML advantage -63.29, 95% CI [-76.88, -49.42]
- vmaf_p5 vs fugu: ML advantage -0.9494, 95% CI [-1.185, -0.709]
- total_bytes vs dashjs_bola: ML advantage -2.205e+05, 95% CI [-4.256e+05, -2.368e+04]
- ssim_db_mean vs fugu: ML advantage -0.01825, 95% CI [-0.03143, -0.00461]
- ssim_db_abs_change vs fugu: ML advantage -0.01764, 95% CI [-0.0227, -0.01246]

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
| dashjs_throughput | yin_qoe_bitrate | superiority | 3978 | 3681 | 297.2 | [276, 319.2] | 11.05 | 26.9 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | rebuffer_ratio | superiority | 0.003945 | 0.005607 | 0.001662 | [0.00123, 0.002083] | 0.0002198 | 7.563 | 0.00010 | 0.00100 | yes |
| dashjs_throughput | vmaf_mean | superiority | 92.67 | 90.01 | 2.662 | [2.502, 2.82] | 0.08047 | 33.08 | 0.00010 | 0.00100 | yes |
| dashjs_bola | yin_qoe_bitrate | superiority | 3978 | 3616 | 361.7 | [337.7, 386.7] | 12.46 | 29.03 | 0.00010 | 0.00100 | yes |
| dashjs_bola | vmaf_mean | superiority | 92.67 | 88.62 | 4.046 | [3.855, 4.243] | 0.09984 | 40.52 | 0.00010 | 0.00100 | yes |
| robustmpc | yin_qoe_bitrate | superiority | 3978 | 3413 | 565.1 | [544.4, 586] | 10.5 | 53.81 | 0.00010 | 0.00100 | yes |
| robustmpc | rebuffer_ratio | superiority | 0.003945 | 0.02305 | 0.0191 | [0.01794, 0.02028] | 0.0005865 | 32.58 | 0.00010 | 0.00100 | yes |
| robustmpc | vmaf_mean | superiority | 92.67 | 90.52 | 2.144 | [2.02, 2.272] | 0.06445 | 33.27 | 0.00010 | 0.00100 | yes |
| fugu | yin_qoe_bitrate | superiority | 3978 | 3439 | 538.7 | [461, 629.3] | 43 | 12.53 | 0.00010 | 0.00100 | yes |
| fugu | rebuffer_ratio | superiority | 0.003945 | 0.03941 | 0.03546 | [0.03373, 0.03734] | 0.0009202 | 38.54 | 0.00010 | 0.00100 | yes |

## Excluded cells (descriptive, outside Holm)

descriptive, outside Holm (DECISIONS 2026-11-05 14:10Z): same estimator as the primary tests; no Holm adjustment, no rejection.

| comparator | metric | test | ML mean | comparator mean | ML advantage | 95% CI | boot SD | z | p | p (Holm) | reject |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_bola | rebuffer_ratio | superiority | 0.003945 | 0.004479 | 0.0005341 | [0.0001342, 0.0009181] | 0.0001994 | 2.678 | 0.00560 | n/a | n/a |
| fugu | vmaf_mean | superiority | 92.67 | 92.4 | 0.2713 | [0.193, 0.3508] | 0.03991 | 6.798 | 0.00010 | n/a | n/a |

## Main table: pooled (claim population: enriched 50/50 sample), per stratum, natural mix; 95% CIs

| test | pooled | stratum normal | stratum slow | natural mix | SESOI label |
|---|---|---|---|---|---|
| dashjs_throughput:yin_qoe_bitrate | 297.2 [276, 319.2] | -8.53 [-26.6, 11.28] | 602.9 [572.5, 634.5] | n/a | 8.074 % of the comparator's mean Yin QoE |
| dashjs_throughput:rebuffer_ratio | 0.001662 [0.00123, 0.002083] | 0.0001773 [9.921e-05, 0.0002673] | 0.003147 [0.002285, 0.003974] | n/a | 5.984 stall s per hour of session (ratio x 3600) |
| dashjs_throughput:vmaf_mean | 2.662 [2.502, 2.82] | 0.03879 [-0.02438, 0.109] | 5.285 [5.043, 5.54] | n/a | 2.662 VMAF points (SESOI 2: clears) |
| dashjs_bola:yin_qoe_bitrate | 361.7 [337.7, 386.7] | 18.35 [-3.207, 41.2] | 705.1 [671.2, 739.4] | n/a | 10 % of the comparator's mean Yin QoE |
| dashjs_bola:vmaf_mean | 4.046 [3.855, 4.243] | 0.2957 [0.2028, 0.3962] | 7.796 [7.525, 8.074] | n/a | 4.046 VMAF points (SESOI 2: clears) |
| robustmpc:yin_qoe_bitrate | 565.1 [544.4, 586] | 193.7 [180.5, 207.1] | 936.6 [908.9, 965.1] | n/a | 16.56 % of the comparator's mean Yin QoE |
| robustmpc:rebuffer_ratio | 0.0191 [0.01794, 0.02028] | 0.0005338 [0.0003641, 0.0007215] | 0.03768 [0.0358, 0.03954] | n/a | 68.78 stall s per hour of session (ratio x 3600) |
| robustmpc:vmaf_mean | 2.144 [2.02, 2.272] | -0.001146 [-0.0365, 0.03443] | 4.29 [4.084, 4.504] | n/a | 2.144 VMAF points (SESOI 2: clears) |
| fugu:yin_qoe_bitrate | 538.7 [461, 629.3] | 69.3 [59.36, 79.14] | 1008 [860.4, 1188] | n/a | 15.66 % of the comparator's mean Yin QoE |
| fugu:rebuffer_ratio | 0.03546 [0.03373, 0.03734] | 0.0007927 [0.000529, 0.00108] | 0.07013 [0.06752, 0.07287] | n/a | 127.7 stall s per hour of session (ratio x 3600) |

## Primary tests per stratum (descriptive, not gating): ML advantage [95% CI]

| stratum | n | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| normal | 2000 | -8.53 [-26.6, 11.28] | 0.0001773 [9.921e-05, 0.0002673] | 0.03879 [-0.02438, 0.109] | 18.35 [-3.207, 41.2] | 0.2957 [0.2028, 0.3962] | 193.7 [180.5, 207.1] | 0.0005338 [0.0003641, 0.0007215] | -0.001146 [-0.0365, 0.03443] | 69.3 [59.36, 79.14] | 0.0007927 [0.000529, 0.00108] |
| slow | 2000 | 602.9 [572.5, 634.5] | 0.003147 [0.002285, 0.003974] | 5.285 [5.043, 5.54] | 705.1 [671.2, 739.4] | 7.796 [7.525, 8.074] | 936.6 [908.9, 965.1] | 0.03768 [0.0358, 0.03954] | 4.29 [4.084, 4.504] | 1008 [860.4, 1188] | 0.07013 [0.06752, 0.07287] |

## Secondary (reported, not tested): arm means and ML advantage, 95% CIs

| metric | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| yin_qoe_bitrate | 3978 [3910, 4045] | 3681 [3601, 3759] | 3616 [3536, 3695] | 3413 [3333, 3491] | 3439 [3308, 3559] | 297.2 [276, 319.2] | 361.7 [337.7, 386.7] | 565.1 [544.4, 586] | 538.7 [461, 629.3] |
| rebuffer_ratio (lower better) | 0.003945 [0.003159, 0.004799] | 0.005607 [0.00481, 0.006486] | 0.004479 [0.00374, 0.005269] | 0.02305 [0.02164, 0.02451] | 0.03941 [0.03718, 0.04175] | 0.001662 [0.00123, 0.002083] | 0.0005341 [0.0001342, 0.0009181] | 0.0191 [0.01794, 0.02028] | 0.03546 [0.03373, 0.03734] |
| vmaf_mean | 92.67 [92.38, 92.95] | 90.01 [89.6, 90.4] | 88.62 [88.21, 89.03] | 90.52 [90.15, 90.89] | 92.4 [92.09, 92.7] | 2.662 [2.502, 2.82] | 4.046 [3.855, 4.243] | 2.144 [2.02, 2.272] | 0.2713 [0.193, 0.3508] |
| p1203_o46 | 4.043 [4.019, 4.067] | 3.761 [3.731, 3.791] | 3.701 [3.669, 3.732] | 3.581 [3.547, 3.614] | 3.504 [3.465, 3.541] | 0.2823 [0.2675, 0.2974] | 0.3424 [0.3248, 0.3605] | 0.4625 [0.4431, 0.4823] | 0.5394 [0.5153, 0.5639] |
| stall_count (lower better) | 0.421 [0.3416, 0.5062] | 0.7275 [0.6529, 0.8091] | 0.5833 [0.5128, 0.6604] | 1.847 [1.744, 1.953] | 3.735 [3.571, 3.903] | 0.3065 [0.2543, 0.3561] | 0.1623 [0.1142, 0.2073] | 1.426 [1.347, 1.505] | 3.314 [3.176, 3.456] |
| stall_duration_s (lower better) | 0.5091 [0.3836, 0.6502] | 0.6769 [0.5505, 0.8176] | 0.5487 [0.4307, 0.6826] | 2.635 [2.439, 2.847] | 6.545 [5.19, 8.136] | 0.1678 [0.1163, 0.2173] | 0.0396 [-0.007338, 0.08438] | 2.126 [1.972, 2.29] | 6.036 [4.788, 7.505] |
| startup_time_s (lower better) | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.606 [0.5694, 0.6438] | 0.646 [0.601, 0.6934] | 0.646 [0.601, 0.6934] | 0 [0, 0] | 0 [0, 0] | 0.04003 [0.02494, 0.05788] | 0.04003 [0.02494, 0.05788] |
| delivered_bitrate_kbps | 4151 [4087, 4215] | 3916 [3842, 3990] | 3865 [3789, 3938] | 3917 [3846, 3986] | 4214 [4146, 4281] | 234.6 [215.8, 254.1] | 286.1 [265.1, 307.8] | 233.9 [219.8, 248.3] | -63.29 [-76.88, -49.42] |
| switch_count (lower better) | 4.221 [4.1, 4.348] | 5.434 [5.248, 5.624] | 6.779 [6.531, 7.034] | 12.29 [12.03, 12.55] | 13.02 [12.71, 13.34] | 1.212 [1.065, 1.361] | 2.558 [2.349, 2.773] | 8.07 [7.856, 8.286] | 8.799 [8.551, 9.051] |
| switch_magnitude_rungs (lower better) | 6.779 [6.664, 6.896] | 10.16 [9.887, 10.43] | 13.22 [12.81, 13.65] | 16.66 [16.38, 16.94] | 17.75 [17.38, 18.13] | 3.38 [3.14, 3.619] | 6.445 [6.061, 6.837] | 9.885 [9.639, 10.13] | 10.97 [10.63, 11.31] |
| switch_magnitude_kbps (lower better) | 6208 [6101, 6317] | 8910 [8661, 9163] | 9993 [9693, 1.03e+04] | 1.601e+04 [1.573e+04, 1.631e+04] | 1.792e+04 [1.751e+04, 1.834e+04] | 2702 [2490, 2918] | 3785 [3525, 4049] | 9804 [9547, 1.007e+04] | 1.171e+04 [1.134e+04, 1.209e+04] |
| yin_qoe_vmaf | 88.22 [87.65, 88.77] | 84.34 [83.66, 84.98] | 82.17 [81.48, 82.83] | 80.79 [79.96, 81.59] | 75.14 [71.76, 78.05] | 3.881 [3.659, 4.105] | 6.052 [5.763, 6.348] | 7.436 [7.046, 7.849] | 13.09 [10.57, 16.05] |
| worst_stall_s (lower better) | 0.2 [0.1674, 0.2356] | 0.3158 [0.2845, 0.349] | 0.2682 [0.2421, 0.2954] | 1.414 [1.299, 1.548] | 1.915 [1.711, 2.142] | 0.1158 [0.08293, 0.1474] | 0.06825 [0.03589, 0.09856] | 1.214 [1.103, 1.342] | 1.715 [1.524, 1.93] |
| worst_segment_vmaf | 62.83 [62.45, 63.2] | 57.02 [56.43, 57.59] | 44.89 [44.11, 45.67] | 57.67 [57.13, 58.2] | 62.06 [61.64, 62.48] | 5.815 [5.413, 6.223] | 17.94 [17.23, 18.66] | 5.166 [4.782, 5.553] | 0.7728 [0.571, 0.979] |
| vmaf_p5 | 84.12 [83.56, 84.67] | 79.05 [78.29, 79.79] | 69.67 [68.72, 70.6] | 79.38 [78.65, 80.08] | 85.07 [84.49, 85.65] | 5.069 [4.698, 5.452] | 14.45 [13.83, 15.09] | 4.745 [4.366, 5.142] | -0.9494 [-1.185, -0.709] |
| worst_segment_bitrate_kbps | 545.5 [540.8, 550] | 472.5 [465.9, 479.1] | 369.5 [361.3, 377.5] | 468.6 [461.7, 475.4] | 531.1 [525.7, 536.3] | 73.01 [68.44, 77.58] | 176.1 [168.8, 183.4] | 76.9 [71.97, 81.88] | 14.45 [12.26, 16.7] |
| worst_switch_step_rungs (lower better) | 3.193 [3.145, 3.241] | 3.986 [3.936, 4.035] | 4.474 [4.427, 4.523] | 3.76 [3.709, 3.809] | 3.992 [3.948, 4.036] | 0.793 [0.7606, 0.8262] | 1.281 [1.236, 1.328] | 0.5665 [0.5336, 0.5998] | 0.7987 [0.7683, 0.8301] |
| redownload_bytes (lower better) | 3.393e+05 [3.278e+05, 3.505e+05] | 2.753e+06 [2.622e+06, 2.887e+06] | 2.892e+06 [2.752e+06, 3.032e+06] | 3.788e+06 [3.649e+06, 3.93e+06] | 2.153e+06 [2.054e+06, 2.254e+06] | 2.414e+06 [2.278e+06, 2.553e+06] | 2.553e+06 [2.409e+06, 2.697e+06] | 3.449e+06 [3.307e+06, 3.595e+06] | 1.814e+06 [1.709e+06, 1.921e+06] |
| total_bytes (lower better) | 5.227e+07 [5.146e+07, 5.307e+07] | 5.285e+07 [5.199e+07, 5.37e+07] | 5.205e+07 [5.118e+07, 5.29e+07] | 5.398e+07 [5.317e+07, 5.479e+07] | 5.595e+07 [5.518e+07, 5.671e+07] | 5.821e+05 [3.816e+05, 7.751e+05] | -2.205e+05 [-4.256e+05, -2.368e+04] | 1.715e+06 [1.529e+06, 1.898e+06] | 3.677e+06 [3.45e+06, 3.901e+06] |
| ssim_db_mean | 18.86 [18.8, 18.92] | 18.5 [18.42, 18.57] | 18.35 [18.27, 18.43] | 18.53 [18.46, 18.6] | 18.88 [18.81, 18.94] | 0.3651 [0.3428, 0.3879] | 0.5086 [0.4814, 0.5368] | 0.3279 [0.3112, 0.3454] | -0.01825 [-0.03143, -0.00461] |
| ssim_db_abs_change (lower better) | 0.6902 [0.6866, 0.6938] | 0.8215 [0.8156, 0.8276] | 0.9034 [0.895, 0.9121] | 0.7067 [0.7014, 0.7121] | 0.6726 [0.6673, 0.6781] | 0.1312 [0.125, 0.1376] | 0.2132 [0.2034, 0.2232] | 0.01644 [0.01152, 0.02152] | -0.01764 [-0.0227, -0.01246] |
| puffer_objective | 17.98 [17.88, 18.07] | 17.42 [17.31, 17.53] | 17.25 [17.13, 17.35] | 16.79 [16.64, 16.92] | 15.6 [14.95, 16.16] | 0.5609 [0.5258, 0.5959] | 0.7334 [0.6925, 0.7752] | 1.194 [1.125, 1.267] | 2.379 [1.88, 2.969] |
| ssim_db_switch_part (lower better) | 0.158 [0.156, 0.1601] | 0.2784 [0.2721, 0.2849] | 0.3808 [0.3698, 0.3919] | 0.3219 [0.3167, 0.3271] | 0.3221 [0.3153, 0.3291] | 0.1204 [0.114, 0.1269] | 0.2227 [0.2117, 0.2341] | 0.1639 [0.1585, 0.1691] | 0.164 [0.157, 0.1713] |

### Tails (across windows): value [95% CI]; ML advantage = comparator minus ML (one-sided 95% upper bound)

| tail | ml | dashjs_throughput | dashjs_bola | robustmpc | fugu | adv vs dashjs_throughput | adv vs dashjs_bola | adv vs robustmpc | adv vs fugu |
|---|---|---|---|---|---|---|---|---|---|
| stall_duration_s_p90 | 0.1038 [0.02038, 0.208] | 1.146 [0.9453, 1.295] | 0.8816 [0.7398, 1.027] | 7.304 [6.953, 7.785] | 11.61 [11.12, 12.11] | 1.042 (ub 1.175) | 0.7778 (ub 0.8993) | 7.201 (ub 7.554) | 11.5 (ub 11.9) |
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
| balanced (lambda 1, mu = mu_s = 3000; the primary) | 297.2 [276, 319.2], p 0.0001 | 361.7 [337.7, 386.7], p 0.0001 | 565.1 [544.4, 586], p 0.0001 | 538.7 [461, 629.3], p 0.0001 |
| avoid instability (lambda 3, mu = mu_s = 3000) | 405.3 [378.1, 432.9], p 0.0001 | 513.1 [481.1, 546.5], p 0.0001 | 957.3 [929.3, 985.3], p 0.0001 | 1007 [923.1, 1104], p 0.0001 |
| avoid rebuffering (lambda 1, mu = mu_s = 6000) | 307.3 [284.9, 330.1], p 0.0001 | 364.1 [339.4, 389.9], p 0.0001 | 695.1 [667.7, 723], p 0.0001 | 903.2 [750.9, 1083], p 0.0001 |
| balanced weights, q = delivered bytes rate (pre-17:20Z form) | 243.6 [225.4, 262.6], p 0.0001 | 293.8 [273.4, 315.1], p 0.0001 | 466 [447.7, 484.6], p 0.0001 | 468.4 [391, 558.7], p 0.0001 |

## Worst-case sensitivity (descriptive): 10 of 10 rejected (ML worst seed on 0 windows, comparator best replicate on 0 arm-windows)
