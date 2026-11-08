# Weak spots of r19l (from rows; ML advantage, positive = ML better)

## delivered_bitrate_kbps vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 4175.5 | 4214.2 | -38.7 | 28% | 73% | vmaf 0.328, kbps -38.7, p5 -0.798, sw 8.98, mag 11, redo 2.04e+06, stalls 3.31, startup 0.04 |
| slow | 2581.8 | 2632.1 | -50.29 | 38% | 62% | vmaf 0.747, kbps -50.3, p5 -0.81, sw 14.1, mag 17.7, redo 4.02e+06, stalls 6.49, startup 0.0805 |
| normal | 5769.1 | 5796.2 | -27.11 | 19% | 82% | vmaf -0.0922, kbps -27.1, p5 -0.787, sw 3.88, mag 4.23, redo 6.1e+04, stalls 0.126, startup -0.000394 |

## vmaf_p5 vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 84.273 | 85.071 | -0.7982 | 34% | 71% | vmaf 0.328, kbps -38.7, p5 -0.798, sw 8.98, mag 11, redo 2.04e+06, stalls 3.31, startup 0.04 |
| slow | 73.983 | 74.793 | -0.8097 | 52% | 58% | vmaf 0.747, kbps -50.3, p5 -0.81, sw 14.1, mag 17.7, redo 4.02e+06, stalls 6.49, startup 0.0805 |
| normal | 94.563 | 95.35 | -0.7868 | 17% | 89% | vmaf -0.0922, kbps -27.1, p5 -0.787, sw 3.88, mag 4.23, redo 6.1e+04, stalls 0.126, startup -0.000394 |

## ssim_db_abs_change vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.68848 | 0.6726 | -0.01587 | 67% | 21% | vmaf 0.328, kbps -38.7, p5 -0.798, sw 8.98, mag 11, redo 2.04e+06, stalls 3.31, startup 0.04 |
| slow | 0.66452 | 0.72313 | 0.05861 | 40% | 49% | vmaf 0.747, kbps -50.3, p5 -0.81, sw 14.1, mag 17.7, redo 4.02e+06, stalls 6.49, startup 0.0805 |
| normal | 0.71244 | 0.62208 | -0.09036 | 95% | 11% | vmaf -0.0922, kbps -27.1, p5 -0.787, sw 3.88, mag 4.23, redo 6.1e+04, stalls 0.126, startup -0.000394 |

## ssim_db_mean vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 18.89 | 18.879 | 0.01124 | 28% | 74% | vmaf 0.328, kbps -38.7, p5 -0.798, sw 8.98, mag 11, redo 2.04e+06, stalls 3.31, startup 0.04 |
| slow | 17.505 | 17.47 | 0.03502 | 36% | 64% | vmaf 0.747, kbps -50.3, p5 -0.81, sw 14.1, mag 17.7, redo 4.02e+06, stalls 6.49, startup 0.0805 |
| normal | 20.276 | 20.288 | -0.01254 | 19% | 79% | vmaf -0.0922, kbps -27.1, p5 -0.787, sw 3.88, mag 4.23, redo 6.1e+04, stalls 0.126, startup -0.000394 |

## total_bytes vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 5.2337e+07 | 5.2049e+07 | -2.879e+05 | 35% | 67% | vmaf 4.1, kbps 311, p5 14.6, sw 2.74, mag 6.43, redo 2.78e+06, stalls 0.157, startup 0 |
| slow | 3.2451e+07 | 3.1638e+07 | -8.129e+05 | 64% | 45% | vmaf 7.81, kbps 582, p5 26.9, sw 4.97, mag 11.3, redo 4.94e+06, stalls 0.288, startup 0 |
| normal | 7.2223e+07 | 7.246e+07 | 2.37e+05 | 5% | 100% | vmaf 0.397, kbps 39.1, p5 2.26, sw 0.504, mag 1.59, redo 6.16e+05, stalls 0.0245, startup 0 |

## rebuffer_ratio vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.0040292 | 0.004479 | 0.0004498 | 7% | 100% | vmaf 4.1, kbps 311, p5 14.6, sw 2.74, mag 6.43, redo 2.78e+06, stalls 0.157, startup 0 |
| slow | 0.008035 | 0.0088129 | 0.0007779 | 13% | 99% | vmaf 7.81, kbps 582, p5 26.9, sw 4.97, mag 11.3, redo 4.94e+06, stalls 0.288, startup 0 |
| normal | 2.3423e-05 | 0.0001451 | 0.0001217 | 0% | 100% | vmaf 0.397, kbps 39.1, p5 2.26, sw 0.504, mag 1.59, redo 6.16e+05, stalls 0.0245, startup 0 |

## Share of segments at each rung (final copy), by stratum

- slow: ml 0.03 0.08 0.11 0.08 0.16 0.37 0.04 0.13; fugu 0.03 0.08 0.11 0.10 0.18 0.22 0.09 0.19; bola 0.12 0.11 0.10 0.14 0.18 0.17 0.06 0.12
- normal: ml 0.00 0.00 0.02 0.00 0.00 0.02 0.01 0.94; fugu 0.00 0.00 0.02 0.00 0.00 0.00 0.04 0.93; bola 0.00 0.00 0.02 0.01 0.00 0.01 0.01 0.94
