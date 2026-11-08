# Weak spots of r19c (from rows; ML advantage, positive = ML better)

## delivered_bitrate_kbps vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 4150.9 | 4214.2 | -63.29 | 45% | 66% | vmaf 0.271, kbps -63.3, p5 -0.949, sw 8.8, mag 11, redo 1.81e+06, stalls 3.31, startup 0.04 |
| slow | 2578 | 2632.1 | -54.09 | 40% | 61% | vmaf 0.736, kbps -54.1, p5 -0.839, sw 14.1, mag 17.7, redo 3.99e+06, stalls 6.5, startup 0.0805 |
| normal | 5723.7 | 5796.2 | -72.48 | 50% | 57% | vmaf -0.193, kbps -72.5, p5 -1.06, sw 3.55, mag 4.23, redo -3.62e+05, stalls 0.13, startup -0.000394 |

## vmaf_p5 vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 84.122 | 85.071 | -0.9494 | 47% | 66% | vmaf 0.271, kbps -63.3, p5 -0.949, sw 8.8, mag 11, redo 1.81e+06, stalls 3.31, startup 0.04 |
| slow | 73.954 | 74.793 | -0.8391 | 52% | 57% | vmaf 0.736, kbps -54.1, p5 -0.839, sw 14.1, mag 17.7, redo 3.99e+06, stalls 6.5, startup 0.0805 |
| normal | 94.29 | 95.35 | -1.06 | 42% | 69% | vmaf -0.193, kbps -72.5, p5 -1.06, sw 3.55, mag 4.23, redo -3.62e+05, stalls 0.13, startup -0.000394 |

## ssim_db_abs_change vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.69024 | 0.6726 | -0.01764 | 67% | 21% | vmaf 0.271, kbps -63.3, p5 -0.949, sw 8.8, mag 11, redo 1.81e+06, stalls 3.31, startup 0.04 |
| slow | 0.66421 | 0.72313 | 0.05892 | 39% | 49% | vmaf 0.736, kbps -54.1, p5 -0.839, sw 14.1, mag 17.7, redo 3.99e+06, stalls 6.5, startup 0.0805 |
| normal | 0.71628 | 0.62208 | -0.0942 | 95% | 12% | vmaf -0.193, kbps -72.5, p5 -1.06, sw 3.55, mag 4.23, redo -3.62e+05, stalls 0.13, startup -0.000394 |

## ssim_db_mean vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 18.861 | 18.879 | -0.01825 | 44% | 64% | vmaf 0.271, kbps -63.3, p5 -0.949, sw 8.8, mag 11, redo 1.81e+06, stalls 3.31, startup 0.04 |
| slow | 17.5 | 17.47 | 0.03011 | 38% | 63% | vmaf 0.736, kbps -54.1, p5 -0.839, sw 14.1, mag 17.7, redo 3.99e+06, stalls 6.5, startup 0.0805 |
| normal | 20.222 | 20.288 | -0.0666 | 51% | 49% | vmaf -0.193, kbps -72.5, p5 -1.06, sw 3.55, mag 4.23, redo -3.62e+05, stalls 0.13, startup -0.000394 |

## total_bytes vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 5.2269e+07 | 5.2049e+07 | -2.205e+05 | 58% | 63% | vmaf 4.05, kbps 286, p5 14.4, sw 2.56, mag 6.45, redo 2.55e+06, stalls 0.162, startup 0 |
| slow | 3.2435e+07 | 3.1638e+07 | -7.972e+05 | 65% | 45% | vmaf 7.8, kbps 578, p5 26.9, sw 4.94, mag 11.3, redo 4.91e+06, stalls 0.296, startup 0 |
| normal | 7.2104e+07 | 7.246e+07 | 3.563e+05 | 52% | 76% | vmaf 0.296, kbps -6.27, p5 1.99, sw 0.173, mag 1.59, redo 1.94e+05, stalls 0.028, startup 0 |

## rebuffer_ratio vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.0039449 | 0.004479 | 0.0005341 | 7% | 100% | vmaf 4.05, kbps 286, p5 14.4, sw 2.56, mag 6.45, redo 2.55e+06, stalls 0.162, startup 0 |
| slow | 0.0078686 | 0.0088129 | 0.0009444 | 13% | 99% | vmaf 7.8, kbps 578, p5 26.9, sw 4.94, mag 11.3, redo 4.91e+06, stalls 0.296, startup 0 |
| normal | 2.1308e-05 | 0.0001451 | 0.0001238 | 0% | 100% | vmaf 0.296, kbps -6.27, p5 1.99, sw 0.173, mag 1.59, redo 1.94e+05, stalls 0.028, startup 0 |

## Share of segments at each rung (final copy), by stratum

- slow: ml 0.03 0.08 0.11 0.08 0.16 0.37 0.04 0.13; fugu 0.03 0.08 0.11 0.10 0.18 0.22 0.09 0.19; bola 0.12 0.11 0.10 0.14 0.18 0.17 0.06 0.12
- normal: ml 0.00 0.00 0.02 0.00 0.00 0.02 0.04 0.91; fugu 0.00 0.00 0.02 0.00 0.00 0.00 0.04 0.93; bola 0.00 0.00 0.02 0.01 0.00 0.01 0.01 0.94
