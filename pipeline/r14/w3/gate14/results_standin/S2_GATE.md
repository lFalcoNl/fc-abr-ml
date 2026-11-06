# R15 SEL Stage 2 gate (SEL 1200 imod, K76, mode-c Fugu; analysis14 origin/main, B 10000)

| cell | gate_holds | 10/10 Holm | secondary_ok | min raw z | at | blocking | total bytes vs BOLA (MB/session) | redownload vs BOLA (MB) |
|---|---|---|---|---|---|---|---|---|
| s2_f100 | False | True | False | 3.72 | dashjs_throughput:rebuffer_ratio | pooled:redownload_bytes vs fugu (-1.028e+06); pooled:total_bytes vs dashjs_throughput (-3.86e+06); pooled:total_bytes vs dashjs_bola (-4.828e+06); pooled:total_bytes vs robustmpc (-2.371e+06) | +4.83 | +0.05 |
| s2_r150 | False | True | False | 3.66 | dashjs_throughput:rebuffer_ratio | pooled:redownload_bytes vs fugu (-9.944e+05); pooled:total_bytes vs dashjs_throughput (-3.759e+06); pooled:total_bytes vs dashjs_bola (-4.727e+06); pooled:total_bytes vs robustmpc (-2.27e+06) | +4.73 | +0.01 |

| cell | dashjs_throughput:yin_qoe_bitrate | dashjs_throughput:rebuffer_ratio | dashjs_throughput:vmaf_mean | dashjs_bola:yin_qoe_bitrate | dashjs_bola:vmaf_mean | robustmpc:yin_qoe_bitrate | robustmpc:rebuffer_ratio | robustmpc:vmaf_mean | fugu:yin_qoe_bitrate | fugu:rebuffer_ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| s2_f100 | 18.75 | 3.72 | 18.75 | 19.51 | 23.89 | 32.15 | 18.82 | 20.35 | 5.12 | 21.06 |
| s2_r150 | 18.51 | 3.66 | 18.67 | 19.32 | 23.81 | 31.89 | 18.55 | 20.44 | 5.07 | 21.10 |

STAGE 2 SELECTION: NONE holds the gate
