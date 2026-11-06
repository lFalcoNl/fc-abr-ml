# R15 SEL Stage 2 gate (SEL 1200 imod, K76, mode-c Fugu; analysis14 origin/main, B 10000)

| cell | gate_holds | 10/10 Holm | secondary_ok | min raw z | at | Thr rebuffer advantage [95% CI] (z) | blocking |
|---|---|---|---|---|---|---|---|
| s2d_r150 | True | True | True | 4.35 | fugu:yin_qoe_bitrate | +0.00283 [+0.00207, +0.00356] (7.41) | - |

ML minus comparator, pooled 50/50, MB per session (+ = ML downloads more):

| cell | dashjs_throughput total | dashjs_throughput redownload | dashjs_bola total | dashjs_bola redownload | released_robustmpc total | released_robustmpc redownload | released_fugu total | released_fugu redownload |
|---|---|---|---|---|---|---|---|---|
| s2d_r150 | -0.84 | -2.90 | +0.13 | -3.05 | -2.33 | -4.08 | -4.72 | -2.07 |

| cell | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| s2d_r150 | 17.87 | 7.41 | 18.59 | 19.01 | 23.86 | 34.13 | 20.25 | 20.19 | 4.35 | 21.27 |

STAGE 2 SELECTION: s2d_r150 (min raw z 4.35)
