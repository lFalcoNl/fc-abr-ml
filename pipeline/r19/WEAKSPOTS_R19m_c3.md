# Weak spots of r19m_c3 (from rows; ML advantage, positive = ML better)

## delivered_bitrate_kbps vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 4179.4 | 4214.2 | -34.72 | 28% | 73% | vmaf 0.436, kbps -34.7, p5 -0.249, sw 8.94, mag 10.9, redo 2.04e+06, stalls 3.28, startup 0 |
| slow | 2587.3 | 2632.1 | -44.83 | 38% | 62% | vmaf 0.937, kbps -44.8, p5 0.0747, sw 14, mag 17.6, redo 4.02e+06, stalls 6.42, startup 0 |
| normal | 5771.6 | 5796.2 | -24.6 | 19% | 82% | vmaf -0.066, kbps -24.6, p5 -0.572, sw 3.88, mag 4.23, redo 5.97e+04, stalls 0.126, startup 0 |

## vmaf_p5 vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 84.823 | 85.071 | -0.2488 | 33% | 67% | vmaf 0.436, kbps -34.7, p5 -0.249, sw 8.94, mag 10.9, redo 2.04e+06, stalls 3.28, startup 0 |
| slow | 74.868 | 74.793 | 0.07474 | 48% | 53% | vmaf 0.937, kbps -44.8, p5 0.0747, sw 14, mag 17.6, redo 4.02e+06, stalls 6.42, startup 0 |
| normal | 94.777 | 95.35 | -0.5723 | 17% | 85% | vmaf -0.066, kbps -24.6, p5 -0.572, sw 3.88, mag 4.23, redo 5.97e+04, stalls 0.126, startup 0 |

## ssim_db_abs_change vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.68811 | 0.6726 | -0.01551 | 67% | 21% | vmaf 0.436, kbps -34.7, p5 -0.249, sw 8.94, mag 10.9, redo 2.04e+06, stalls 3.28, startup 0 |
| slow | 0.66374 | 0.72313 | 0.05939 | 39% | 50% | vmaf 0.937, kbps -44.8, p5 0.0747, sw 14, mag 17.6, redo 4.02e+06, stalls 6.42, startup 0 |
| normal | 0.71249 | 0.62208 | -0.09041 | 95% | 11% | vmaf -0.066, kbps -24.6, p5 -0.572, sw 3.88, mag 4.23, redo 5.97e+04, stalls 0.126, startup 0 |

## ssim_db_mean vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 18.9 | 18.879 | 0.02114 | 27% | 74% | vmaf 0.436, kbps -34.7, p5 -0.249, sw 8.94, mag 10.9, redo 2.04e+06, stalls 3.28, startup 0 |
| slow | 17.521 | 17.47 | 0.05142 | 36% | 65% | vmaf 0.937, kbps -44.8, p5 0.0747, sw 14, mag 17.6, redo 4.02e+06, stalls 6.42, startup 0 |
| normal | 20.279 | 20.288 | -0.009146 | 19% | 78% | vmaf -0.066, kbps -24.6, p5 -0.572, sw 3.88, mag 4.23, redo 5.97e+04, stalls 0.126, startup 0 |

## total_bytes vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 5.2382e+07 | 5.2049e+07 | -3.335e+05 | 35% | 67% | vmaf 4.21, kbps 315, p5 15.1, sw 2.7, mag 6.39, redo 2.78e+06, stalls 0.124, startup -0.04 |
| slow | 3.2509e+07 | 3.1638e+07 | -8.714e+05 | 65% | 44% | vmaf 8, kbps 588, p5 27.8, sw 4.89, mag 11.2, redo 4.95e+06, stalls 0.223, startup -0.0805 |
| normal | 7.2255e+07 | 7.246e+07 | 2.045e+05 | 5% | 100% | vmaf 0.423, kbps 41.6, p5 2.48, sw 0.503, mag 1.59, redo 6.15e+05, stalls 0.0245, startup 0.000394 |

## rebuffer_ratio vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.0040784 | 0.004479 | 0.0004006 | 7% | 100% | vmaf 4.21, kbps 315, p5 15.1, sw 2.7, mag 6.39, redo 2.78e+06, stalls 0.124, startup -0.04 |
| slow | 0.0081335 | 0.0088129 | 0.0006795 | 15% | 97% | vmaf 8, kbps 588, p5 27.8, sw 4.89, mag 11.2, redo 4.95e+06, stalls 0.223, startup -0.0805 |
| normal | 2.3423e-05 | 0.0001451 | 0.0001217 | 0% | 100% | vmaf 0.423, kbps 41.6, p5 2.48, sw 0.503, mag 1.59, redo 6.15e+05, stalls 0.0245, startup 0.000394 |

## Share of segments at each rung (final copy), by stratum

- slow: ml 0.02 0.08 0.11 0.08 0.16 0.37 0.04 0.13; fugu 0.03 0.08 0.11 0.10 0.18 0.22 0.09 0.19; bola 0.12 0.11 0.10 0.14 0.18 0.17 0.06 0.12
- normal: ml 0.00 0.00 0.02 0.00 0.00 0.02 0.01 0.94; fugu 0.00 0.00 0.02 0.00 0.00 0.00 0.04 0.93; bola 0.00 0.00 0.02 0.01 0.00 0.01 0.01 0.94
