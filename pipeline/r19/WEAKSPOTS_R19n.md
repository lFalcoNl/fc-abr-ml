# Weak spots of r19n (from rows; ML advantage, positive = ML better)

## delivered_bitrate_kbps vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 4182.5 | 4214.2 | -31.69 | 26% | 75% | vmaf 0.436, kbps -31.7, p5 -0.224, sw 8.96, mag 10.9, redo 1.97e+06, stalls 3.28, startup 0 |
| slow | 2588.7 | 2632.1 | -43.4 | 37% | 63% | vmaf 0.932, kbps -43.4, p5 0.0865, sw 14, mag 17.6, redo 4.02e+06, stalls 6.43, startup 0 |
| normal | 5776.2 | 5796.2 | -19.97 | 16% | 87% | vmaf -0.0594, kbps -20, p5 -0.535, sw 3.92, mag 4.23, redo -8.68e+04, stalls 0.128, startup 0 |

## vmaf_p5 vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 84.847 | 85.071 | -0.2242 | 32% | 68% | vmaf 0.436, kbps -31.7, p5 -0.224, sw 8.96, mag 10.9, redo 1.97e+06, stalls 3.28, startup 0 |
| slow | 74.88 | 74.793 | 0.08645 | 48% | 53% | vmaf 0.932, kbps -43.4, p5 0.0865, sw 14, mag 17.6, redo 4.02e+06, stalls 6.43, startup 0 |
| normal | 94.815 | 95.35 | -0.5348 | 15% | 89% | vmaf -0.0594, kbps -20, p5 -0.535, sw 3.92, mag 4.23, redo -8.68e+04, stalls 0.128, startup 0 |

## ssim_db_abs_change vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.68839 | 0.6726 | -0.01579 | 67% | 21% | vmaf 0.436, kbps -31.7, p5 -0.224, sw 8.96, mag 10.9, redo 1.97e+06, stalls 3.28, startup 0 |
| slow | 0.66416 | 0.72313 | 0.05897 | 39% | 50% | vmaf 0.932, kbps -43.4, p5 0.0865, sw 14, mag 17.6, redo 4.02e+06, stalls 6.43, startup 0 |
| normal | 0.71262 | 0.62208 | -0.09054 | 95% | 11% | vmaf -0.0594, kbps -20, p5 -0.535, sw 3.92, mag 4.23, redo -8.68e+04, stalls 0.128, startup 0 |

## ssim_db_mean vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 18.903 | 18.879 | 0.02412 | 25% | 76% | vmaf 0.436, kbps -31.7, p5 -0.224, sw 8.96, mag 10.9, redo 1.97e+06, stalls 3.28, startup 0 |
| slow | 17.522 | 17.47 | 0.05231 | 35% | 66% | vmaf 0.932, kbps -43.4, p5 0.0865, sw 14, mag 17.6, redo 4.02e+06, stalls 6.43, startup 0 |
| normal | 20.284 | 20.288 | -0.004068 | 16% | 85% | vmaf -0.0594, kbps -20, p5 -0.535, sw 3.92, mag 4.23, redo -8.68e+04, stalls 0.128, startup 0 |

## total_bytes vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 5.2502e+07 | 5.2049e+07 | -4.529e+05 | 76% | 63% | vmaf 4.21, kbps 318, p5 15.2, sw 2.72, mag 6.38, redo 2.7e+06, stalls 0.127, startup -0.04 |
| slow | 3.2535e+07 | 3.1638e+07 | -8.976e+05 | 67% | 44% | vmaf 7.99, kbps 589, p5 27.8, sw 4.9, mag 11.2, redo 4.94e+06, stalls 0.228, startup -0.0805 |
| normal | 7.2468e+07 | 7.246e+07 | -8183 | 86% | 78% | vmaf 0.43, kbps 46.2, p5 2.52, sw 0.546, mag 1.59, redo 4.69e+05, stalls 0.026, startup 0.000394 |

## rebuffer_ratio vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.004022 | 0.004479 | 0.000457 | 7% | 100% | vmaf 4.21, kbps 318, p5 15.2, sw 2.72, mag 6.38, redo 2.7e+06, stalls 0.127, startup -0.04 |
| slow | 0.0080225 | 0.0088129 | 0.0007905 | 15% | 97% | vmaf 7.99, kbps 589, p5 27.8, sw 4.9, mag 11.2, redo 4.94e+06, stalls 0.228, startup -0.0805 |
| normal | 2.162e-05 | 0.0001451 | 0.0001235 | 0% | 100% | vmaf 0.43, kbps 46.2, p5 2.52, sw 0.546, mag 1.59, redo 4.69e+05, stalls 0.026, startup 0.000394 |

## Share of segments at each rung (final copy), by stratum

- slow: ml 0.02 0.08 0.11 0.08 0.16 0.37 0.04 0.13; fugu 0.03 0.08 0.11 0.10 0.18 0.22 0.09 0.19; bola 0.12 0.11 0.10 0.14 0.18 0.17 0.06 0.12
- normal: ml 0.00 0.00 0.02 0.00 0.00 0.02 0.01 0.95; fugu 0.00 0.00 0.02 0.00 0.00 0.00 0.04 0.93; bola 0.00 0.00 0.02 0.01 0.00 0.01 0.01 0.94
