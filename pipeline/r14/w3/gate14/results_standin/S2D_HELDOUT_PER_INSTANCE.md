# R15 SEL Stage 2 gate (SEL 1200 imod, K76, mode-c Fugu; analysis14 origin/main, B 10000)

| cell | gate_holds | 10/10 Holm | secondary_ok | min raw z | at | Thr rebuffer advantage [95% CI] (z) | blocking |
|---|---|---|---|---|---|---|---|
| ho_k1 | True | True | True | 4.33 | fugu:yin_qoe_bitrate | +0.00263 [+0.00184, +0.00342] (6.52) | - |
| ho_k2 | True | True | True | 4.36 | fugu:yin_qoe_bitrate | +0.00268 [+0.00192, +0.00340] (7.10) | - |
| ho_k3 | True | True | True | 4.33 | fugu:yin_qoe_bitrate | +0.00280 [+0.00200, +0.00356] (7.07) | - |
| ho_k4 | True | True | True | 4.35 | fugu:yin_qoe_bitrate | +0.00280 [+0.00200, +0.00355] (7.09) | - |

ML minus comparator, pooled 50/50, MB per session (+ = ML downloads more):

| cell | dashjs_throughput total | dashjs_throughput redownload | dashjs_bola total | dashjs_bola redownload | released_robustmpc total | released_robustmpc redownload | released_fugu total | released_fugu redownload |
|---|---|---|---|---|---|---|---|---|
| ho_k1 | -0.85 | -2.90 | +0.12 | -3.05 | -2.34 | -4.07 | -4.73 | -2.07 |
| ho_k2 | -0.81 | -2.90 | +0.16 | -3.04 | -2.30 | -4.07 | -4.69 | -2.06 |
| ho_k3 | -0.86 | -2.90 | +0.10 | -3.05 | -2.35 | -4.07 | -4.74 | -2.07 |
| ho_k4 | -0.84 | -2.90 | +0.13 | -3.05 | -2.33 | -4.07 | -4.72 | -2.07 |

| cell | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| ho_k1 | 17.71 | 6.52 | 18.63 | 18.86 | 23.83 | 34.58 | 19.79 | 20.19 | 4.33 | 21.24 |
| ho_k2 | 17.84 | 7.10 | 18.62 | 18.91 | 23.88 | 34.43 | 20.08 | 20.25 | 4.36 | 21.32 |
| ho_k3 | 17.71 | 7.07 | 18.61 | 18.93 | 23.90 | 34.19 | 19.96 | 20.26 | 4.33 | 21.30 |
| ho_k4 | 17.66 | 7.09 | 18.60 | 18.87 | 23.89 | 34.62 | 20.07 | 20.28 | 4.35 | 21.30 |

STAGE 2 SELECTION: ho_k2 (min raw z 4.36)
