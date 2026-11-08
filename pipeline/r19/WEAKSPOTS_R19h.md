# Weak spots of r19h (from rows; ML advantage, positive = ML better)

## delivered_bitrate_kbps vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 4167.3 | 4214.2 | -46.85 | 33% | 70% | vmaf 0.307, kbps -46.9, p5 -0.864, sw 8.93, mag 11, redo 2e+06, stalls 3.31, startup 0.04 |
| slow | 2580.3 | 2632.1 | -51.83 | 39% | 61% | vmaf 0.742, kbps -51.8, p5 -0.83, sw 14.1, mag 17.7, redo 4e+06, stalls 6.5, startup 0.0805 |
| normal | 5754.3 | 5796.2 | -41.88 | 28% | 71% | vmaf -0.129, kbps -41.9, p5 -0.899, sw 3.78, mag 4.24, redo 1.44e+03, stalls 0.128, startup -0.000394 |

## vmaf_p5 vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 84.207 | 85.071 | -0.8642 | 38% | 69% | vmaf 0.307, kbps -46.9, p5 -0.864, sw 8.93, mag 11, redo 2e+06, stalls 3.31, startup 0.04 |
| slow | 73.964 | 74.793 | -0.8296 | 52% | 57% | vmaf 0.742, kbps -51.8, p5 -0.83, sw 14.1, mag 17.7, redo 4e+06, stalls 6.5, startup 0.0805 |
| normal | 94.451 | 95.35 | -0.8987 | 24% | 81% | vmaf -0.129, kbps -41.9, p5 -0.899, sw 3.78, mag 4.24, redo 1.44e+03, stalls 0.128, startup -0.000394 |

## ssim_db_abs_change vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.6888 | 0.6726 | -0.01619 | 67% | 22% | vmaf 0.307, kbps -46.9, p5 -0.864, sw 8.93, mag 11, redo 2e+06, stalls 3.31, startup 0.04 |
| slow | 0.66436 | 0.72313 | 0.05876 | 40% | 49% | vmaf 0.742, kbps -51.8, p5 -0.83, sw 14.1, mag 17.7, redo 4e+06, stalls 6.5, startup 0.0805 |
| normal | 0.71323 | 0.62208 | -0.09115 | 95% | 12% | vmaf -0.129, kbps -41.9, p5 -0.899, sw 3.78, mag 4.24, redo 1.44e+03, stalls 0.128, startup -0.000394 |

## ssim_db_mean vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 18.881 | 18.879 | 0.001703 | 32% | 70% | vmaf 0.307, kbps -46.9, p5 -0.864, sw 8.93, mag 11, redo 2e+06, stalls 3.31, startup 0.04 |
| slow | 17.502 | 17.47 | 0.03294 | 37% | 64% | vmaf 0.742, kbps -51.8, p5 -0.83, sw 14.1, mag 17.7, redo 4e+06, stalls 6.5, startup 0.0805 |
| normal | 20.259 | 20.288 | -0.02953 | 28% | 66% | vmaf -0.129, kbps -41.9, p5 -0.899, sw 3.78, mag 4.24, redo 1.44e+03, stalls 0.128, startup -0.000394 |

## total_bytes vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 5.2276e+07 | 5.2049e+07 | -2.273e+05 | 35% | 67% | vmaf 4.08, kbps 303, p5 14.5, sw 2.69, mag 6.44, redo 2.74e+06, stalls 0.162, startup 0 |
| slow | 3.2445e+07 | 3.1638e+07 | -8.074e+05 | 65% | 45% | vmaf 7.8, kbps 581, p5 26.9, sw 4.96, mag 11.3, redo 4.93e+06, stalls 0.297, startup 0 |
| normal | 7.2107e+07 | 7.246e+07 | 3.527e+05 | 6% | 100% | vmaf 0.36, kbps 24.3, p5 2.15, sw 0.411, mag 1.59, redo 5.57e+05, stalls 0.026, startup 0 |

## rebuffer_ratio vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.0039684 | 0.004479 | 0.0005106 | 7% | 100% | vmaf 4.08, kbps 303, p5 14.5, sw 2.69, mag 6.44, redo 2.74e+06, stalls 0.162, startup 0 |
| slow | 0.0079199 | 0.0088129 | 0.0008931 | 13% | 99% | vmaf 7.8, kbps 581, p5 26.9, sw 4.96, mag 11.3, redo 4.93e+06, stalls 0.297, startup 0 |
| normal | 1.6991e-05 | 0.0001451 | 0.0001281 | 0% | 100% | vmaf 0.36, kbps 24.3, p5 2.15, sw 0.411, mag 1.59, redo 5.57e+05, stalls 0.026, startup 0 |

## Share of segments at each rung (final copy), by stratum

- slow: ml 0.03 0.08 0.11 0.08 0.16 0.37 0.04 0.13; fugu 0.03 0.08 0.11 0.10 0.18 0.22 0.09 0.19; bola 0.12 0.11 0.10 0.14 0.18 0.17 0.06 0.12
- normal: ml 0.00 0.00 0.02 0.00 0.00 0.02 0.02 0.93; fugu 0.00 0.00 0.02 0.00 0.00 0.00 0.04 0.93; bola 0.00 0.00 0.02 0.01 0.00 0.01 0.01 0.94
