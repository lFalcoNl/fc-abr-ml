# R15 SEL Stage 2 gate (SEL 1200 imod, K76, mode-c Fugu; analysis14 origin/main, B 10000)

| cell | gate_holds | 10/10 Holm | secondary_ok | min raw z | at | Thr rebuffer advantage [95% CI] (z) | blocking |
|---|---|---|---|---|---|---|---|
| ho_n3cb3 | True | True | True | 4.34 | fugu:yin_qoe_bitrate | +0.00273 [+0.00195, +0.00347] (7.06) | - |

ML minus comparator, pooled 50/50, MB per session (+ = ML downloads more):

| cell | dashjs_throughput total | dashjs_throughput redownload | dashjs_bola total | dashjs_bola redownload | released_robustmpc total | released_robustmpc redownload | released_fugu total | released_fugu redownload |
|---|---|---|---|---|---|---|---|---|
| ho_n3cb3 | -0.84 | -2.90 | +0.13 | -3.05 | -2.33 | -4.07 | -4.72 | -2.07 |

| cell | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| ho_n3cb3 | 17.84 | 7.06 | 18.63 | 18.99 | 23.89 | 34.78 | 20.04 | 20.28 | 4.34 | 21.31 |

STAGE 2 SELECTION: ho_n3cb3 (min raw z 4.34)
