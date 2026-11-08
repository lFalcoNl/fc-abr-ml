# R15 under the 12-cell NI bar on the R18 browser data (4000 complete windows, 3625 recordings)

Kit report verdict_input: OK 

**NI bar (Holm over 12): MET**

| comparator | metric | margin | ML advantage | lower 95% bound | headroom | Holm p | non-inferior |
|---|---|---|---|---|---|---|---|
| dashjs_throughput | startup_time_s | 0.25 | -0.07028 | -0.09508 | 0.1549 | 0.0012 | True |
| dashjs_throughput | stall_count | 0.05 | 0.2142 | 0.1467 | 0.1967 | 0.0012 | True |
| dashjs_throughput | vmaf_p5 | 1.0 | 5.338 | 5.025 | 6.025 | 0.0012 | True |
| dashjs_bola | startup_time_s | 0.25 | -0.07229 | -0.09439 | 0.1556 | 0.0012 | True |
| dashjs_bola | stall_count | 0.05 | 0.042 | -0.02175 | 0.02825 | 0.0114 | True |
| dashjs_bola | vmaf_p5 | 1.0 | 10.27 | 9.794 | 10.79 | 0.0012 | True |
| robustmpc | startup_time_s | 0.25 | 0.1542 | 0.1512 | 0.4012 | 0.0012 | True |
| robustmpc | stall_count | 0.05 | 1.333 | 1.257 | 1.307 | 0.0012 | True |
| robustmpc | vmaf_p5 | 1.0 | 6.183 | 5.842 | 6.842 | 0.0012 | True |
| fugu | startup_time_s | 0.25 | 0.1753 | 0.1503 | 0.4003 | 0.0012 | True |
| fugu | stall_count | 0.05 | 3.179 | 3.059 | 3.109 | 0.0012 | True |
| fugu | vmaf_p5 | 1.0 | 0.6963 | 0.5165 | 1.517 | 0.0012 | True |

## normal stratum (n=2000, descriptive)

| comparator | metric | lower 95% bound (margin) |
|---|---|---|
| dashjs_throughput | startup_time_s | -0.03522 (-0.25) |
| dashjs_throughput | stall_count | 0.03856 (-0.05) |
| dashjs_throughput | vmaf_p5 | -0.5092 (-1) |
| dashjs_bola | startup_time_s | -0.0362 (-0.25) |
| dashjs_bola | stall_count | 0.03065 (-0.05) |
| dashjs_bola | vmaf_p5 | 0.1275 (-1) |
| robustmpc | startup_time_s | 0.152 (-0.25) |
| robustmpc | stall_count | 0.0655 (-0.05) |
| robustmpc | vmaf_p5 | 1.1 (-1) |
| fugu | startup_time_s | 0.2053 (-0.25) |
| fugu | stall_count | 0.1271 (-0.05) |
| fugu | vmaf_p5 | -1.353 (-1) |

## slow stratum (n=2000, descriptive)

| comparator | metric | lower 95% bound (margin) |
|---|---|---|
| dashjs_throughput | startup_time_s | -0.1586 (-0.25) |
| dashjs_throughput | stall_count | 0.2446 (-0.05) |
| dashjs_throughput | vmaf_p5 | 10.46 (-1) |
| dashjs_bola | startup_time_s | -0.1565 (-0.25) |
| dashjs_bola | stall_count | -0.08412 (-0.05) |
| dashjs_bola | vmaf_p5 | 19.41 (-1) |
| robustmpc | startup_time_s | 0.1481 (-0.25) |
| robustmpc | stall_count | 2.448 (-0.05) |
| robustmpc | vmaf_p5 | 10.42 (-1) |
| fugu | startup_time_s | 0.08881 (-0.25) |
| fugu | stall_count | 6.022 (-0.05) |
| fugu | vmaf_p5 | 2.304 (-1) |
