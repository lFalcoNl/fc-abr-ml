# R15 SEL Stage 2 gate (SEL 1200 imod, K76, mode-c Fugu; analysis14 origin/main, B 10000)

| cell | gate_holds | 10/10 Holm | secondary_ok | min raw z | at | Thr rebuffer advantage [95% CI] (z) | blocking |
|---|---|---|---|---|---|---|---|
| s2c_r150 | False | True | False | 4.94 | fugu:yin_qoe_bitrate | +0.00274 [+0.00199, +0.00348] (7.23) | pooled:total_bytes vs dashjs_bola (-1.147e+06) |

ML minus comparator, pooled 50/50, MB per session (+ = ML downloads more):

| cell | dashjs_throughput total | dashjs_throughput redownload | dashjs_bola total | dashjs_bola redownload | released_robustmpc total | released_robustmpc redownload | released_fugu total | released_fugu redownload |
|---|---|---|---|---|---|---|---|---|
| s2c_r150 | +0.18 | -2.96 | +1.15 | -3.11 | -1.31 | -4.13 | -3.70 | -2.13 |

| cell | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| s2c_r150 | 20.96 | 7.23 | 19.35 | 21.50 | 24.45 | 37.38 | 20.26 | 21.44 | 4.94 | 21.25 |

STAGE 2 SELECTION: NONE holds the gate
