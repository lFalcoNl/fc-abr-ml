# E1 gate table: f100, SEL 1200 imod, K76, mode-c Fugu (analysis14 origin/main, B 10000)

| cell | eligible | gate_holds | 10/10 Holm | secondary_ok | min raw z | at | blocking cells |
|---|---|---|---|---|---|---|---|
| f100_l40_rwa0.5 | yes | False | True | False | 3.67 | fugu:yin_qoe_bitrate | pooled:ssim_db_abs_change vs fugu (-0.05255) |
| f100_l40_rwa0.25 | yes | False | True | False | 3.65 | fugu:yin_qoe_bitrate | pooled:ssim_db_abs_change vs fugu (-0.05214) |
| f100_l80_j2 | yes | False | True | False | 3.64 | fugu:yin_qoe_bitrate | pooled:ssim_db_abs_change vs robustmpc (-0.01825); pooled:ssim_db_abs_change vs fugu (-0.06073) |
| f100_l40_rwb6 | yes | False | True | False | 3.61 | dashjs_throughput:rebuffer_ratio | pooled:ssim_db_abs_change vs fugu (-0.05197) |
| f100_l160_j2 | yes | False | True | False | 3.60 | fugu:yin_qoe_bitrate | pooled:ssim_db_abs_change vs robustmpc (-0.01756); pooled:ssim_db_abs_change vs fugu (-0.06005) |
| f100_l40_rw | yes | False | True | False | 3.53 | fugu:yin_qoe_bitrate | pooled:ssim_db_abs_change vs fugu (-0.0503) |
| f100_l40_j2 | yes | False | True | False | 3.39 | dashjs_throughput:rebuffer_ratio | pooled:ssim_db_abs_change vs robustmpc (-0.01374); pooled:ssim_db_abs_change vs fugu (-0.05622) |
| f100_l40_j2_hys5 | reported only | False | True | False | 3.25 | dashjs_throughput:rebuffer_ratio | pooled:ssim_db_abs_change vs fugu (-0.03987) |

## All 10 raw z (+ the 2 excluded cells, descriptive)

| cell | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio | dashjs_bola:rebuffer_ratio | fugu:vmaf_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| f100_l160_j2 | 14.25 | 5.21 | 16.37 | 16.63 | 22.38 | 31.62 | 18.98 | 16.45 | 3.60 | 20.64 | (1.87) | (-8.63) |
| f100_l40_j2 | 14.90 | 3.39 | 17.53 | 17.14 | 23.31 | 32.44 | 18.58 | 18.62 | 3.71 | 20.63 | (-0.03) | (-5.83) |
| f100_l40_j2_hys5 | 13.97 | 3.25 | 16.94 | 16.12 | 22.79 | 30.21 | 17.85 | 17.55 | 3.63 | 20.45 | (-0.18) | (-6.86) |
| f100_l40_rw | 14.42 | 5.26 | 16.40 | 16.57 | 22.54 | 32.91 | 18.82 | 15.90 | 3.53 | 20.35 | (1.63) | (-8.09) |
| f100_l40_rwa0.25 | 15.07 | 5.15 | 17.27 | 17.07 | 23.06 | 33.38 | 19.11 | 17.87 | 3.65 | 20.65 | (1.49) | (-6.90) |
| f100_l40_rwa0.5 | 15.26 | 4.33 | 17.61 | 17.30 | 23.28 | 33.86 | 18.95 | 18.34 | 3.67 | 20.61 | (0.73) | (-6.30) |
| f100_l40_rwb6 | 15.18 | 3.61 | 17.50 | 17.27 | 23.23 | 33.65 | 18.41 | 18.45 | 3.66 | 20.63 | (0.22) | (-6.39) |
| f100_l80_j2 | 14.40 | 4.70 | 16.63 | 16.77 | 22.52 | 31.43 | 18.88 | 16.87 | 3.64 | 20.59 | (1.57) | (-7.76) |

E1 SELECTION: NONE holds the gate -> R14 stops before CONF
