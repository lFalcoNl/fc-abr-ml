# Weak spots of r19a (from rows; ML advantage, positive = ML better)

## delivered_bitrate_kbps vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 4150.5 | 4214.2 | -63.69 | 45% | 66% | vmaf 0.26, kbps -63.7, p5 -0.925, sw 8.81, mag 11, redo 1.81e+06, stalls 3.32, startup 0.04 |
| slow | 2576.9 | 2632.1 | -55.23 | 40% | 61% | vmaf 0.712, kbps -55.2, p5 -0.789, sw 14.1, mag 17.7, redo 3.99e+06, stalls 6.5, startup 0.0805 |
| normal | 5724 | 5796.2 | -72.15 | 50% | 57% | vmaf -0.193, kbps -72.1, p5 -1.06, sw 3.54, mag 4.23, redo -3.71e+05, stalls 0.13, startup -0.000394 |

## vmaf_p5 vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 84.147 | 85.071 | -0.9246 | 47% | 66% | vmaf 0.26, kbps -63.7, p5 -0.925, sw 8.81, mag 11, redo 1.81e+06, stalls 3.32, startup 0.04 |
| slow | 74.004 | 74.793 | -0.7894 | 52% | 57% | vmaf 0.712, kbps -55.2, p5 -0.789, sw 14.1, mag 17.7, redo 3.99e+06, stalls 6.5, startup 0.0805 |
| normal | 94.29 | 95.35 | -1.06 | 42% | 69% | vmaf -0.193, kbps -72.1, p5 -1.06, sw 3.54, mag 4.23, redo -3.71e+05, stalls 0.13, startup -0.000394 |

## ssim_db_abs_change vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.69097 | 0.6726 | -0.01837 | 67% | 22% | vmaf 0.26, kbps -63.7, p5 -0.925, sw 8.81, mag 11, redo 1.81e+06, stalls 3.32, startup 0.04 |
| slow | 0.66549 | 0.72313 | 0.05764 | 40% | 50% | vmaf 0.712, kbps -55.2, p5 -0.789, sw 14.1, mag 17.7, redo 3.99e+06, stalls 6.5, startup 0.0805 |
| normal | 0.71646 | 0.62208 | -0.09437 | 95% | 12% | vmaf -0.193, kbps -72.1, p5 -1.06, sw 3.54, mag 4.23, redo -3.71e+05, stalls 0.13, startup -0.000394 |

## ssim_db_mean vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 18.859 | 18.879 | -0.01944 | 44% | 64% | vmaf 0.26, kbps -63.7, p5 -0.925, sw 8.81, mag 11, redo 1.81e+06, stalls 3.32, startup 0.04 |
| slow | 17.497 | 17.47 | 0.02754 | 38% | 63% | vmaf 0.712, kbps -55.2, p5 -0.789, sw 14.1, mag 17.7, redo 3.99e+06, stalls 6.5, startup 0.0805 |
| normal | 20.222 | 20.288 | -0.06643 | 51% | 49% | vmaf -0.193, kbps -72.1, p5 -1.06, sw 3.54, mag 4.23, redo -3.71e+05, stalls 0.13, startup -0.000394 |

## total_bytes vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 5.2269e+07 | 5.2049e+07 | -2.2e+05 | 58% | 64% | vmaf 4.03, kbps 286, p5 14.5, sw 2.57, mag 6.46, redo 2.55e+06, stalls 0.165, startup 0 |
| slow | 3.2421e+07 | 3.1638e+07 | -7.828e+05 | 65% | 45% | vmaf 7.77, kbps 577, p5 27, sw 4.97, mag 11.3, redo 4.91e+06, stalls 0.301, startup 0 |
| normal | 7.2117e+07 | 7.246e+07 | 3.427e+05 | 52% | 76% | vmaf 0.296, kbps -5.93, p5 1.99, sw 0.171, mag 1.59, redo 1.85e+05, stalls 0.028, startup 0 |

## rebuffer_ratio vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.0039275 | 0.004479 | 0.0005515 | 7% | 100% | vmaf 4.03, kbps 286, p5 14.5, sw 2.57, mag 6.46, redo 2.55e+06, stalls 0.165, startup 0 |
| slow | 0.0078337 | 0.0088129 | 0.0009792 | 13% | 99% | vmaf 7.77, kbps 577, p5 27, sw 4.97, mag 11.3, redo 4.91e+06, stalls 0.301, startup 0 |
| normal | 2.1308e-05 | 0.0001451 | 0.0001238 | 0% | 100% | vmaf 0.296, kbps -5.93, p5 1.99, sw 0.171, mag 1.59, redo 1.85e+05, stalls 0.028, startup 0 |

## Share of segments at each rung (final copy), by stratum

- slow: ml 0.03 0.08 0.11 0.08 0.16 0.37 0.04 0.13; fugu 0.03 0.08 0.11 0.10 0.18 0.22 0.09 0.19; bola 0.12 0.11 0.10 0.14 0.18 0.17 0.06 0.12
- normal: ml 0.00 0.00 0.02 0.00 0.00 0.02 0.04 0.91; fugu 0.00 0.00 0.02 0.00 0.00 0.00 0.04 0.93; bola 0.00 0.00 0.02 0.01 0.00 0.01 0.01 0.94
