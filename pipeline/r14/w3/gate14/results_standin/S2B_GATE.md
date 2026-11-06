# R15 SEL Stage 2 gate (SEL 1200 imod, K76, mode-c Fugu; analysis14 origin/main, B 10000)

| cell | gate_holds | 10/10 Holm | secondary_ok | min raw z | at | Thr rebuffer advantage [95% CI] (z) | blocking |
|---|---|---|---|---|---|---|---|
| s2b_f100 | False | True | False | 4.44 | dashjs_throughput:rebuffer_ratio | +0.00187 [+0.00104, +0.00268] (4.44) | pooled:total_bytes vs dashjs_throughput (-1.403e+06); pooled:total_bytes vs dashjs_bola (-2.371e+06) |
| s2b_r150 | False | True | False | 5.25 | fugu:yin_qoe_bitrate | +0.00218 [+0.00138, +0.00297] (5.36) | pooled:total_bytes vs dashjs_throughput (-1.252e+06); pooled:total_bytes vs dashjs_bola (-2.221e+06) |

ML minus comparator, pooled 50/50, MB per session (+ = ML downloads more):

| cell | dashjs_throughput total | dashjs_throughput redownload | dashjs_bola total | dashjs_bola redownload | released_robustmpc total | released_robustmpc redownload | released_fugu total | released_fugu redownload |
|---|---|---|---|---|---|---|---|---|
| s2b_f100 | +1.40 | -2.54 | +2.37 | -2.69 | -0.09 | -3.72 | -2.48 | -1.71 |
| s2b_r150 | +1.25 | -2.55 | +2.22 | -2.70 | -0.24 | -3.73 | -2.63 | -1.72 |

| cell | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| s2b_f100 | 19.54 | 4.44 | 19.32 | 20.05 | 24.25 | 32.40 | 19.16 | 21.21 | 5.33 | 21.22 |
| s2b_r150 | 19.36 | 5.36 | 19.14 | 19.91 | 24.14 | 32.55 | 20.10 | 21.17 | 5.25 | 21.31 |

STAGE 2 SELECTION: NONE holds the gate
