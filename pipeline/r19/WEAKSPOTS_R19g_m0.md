# Weak spots of r19g_m0 (from rows; ML advantage, positive = ML better)

## delivered_bitrate_kbps vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 4171.3 | 4214.2 | -42.87 | 33% | 70% | vmaf 0.415, kbps -42.9, p5 -0.315, sw 8.89, mag 10.9, redo 2.01e+06, stalls 3.28, startup 0 |
| slow | 2585.8 | 2632.1 | -46.37 | 38% | 62% | vmaf 0.932, kbps -46.4, p5 0.0549, sw 14, mag 17.6, redo 4.01e+06, stalls 6.43, startup 0 |
| normal | 5756.8 | 5796.2 | -39.37 | 27% | 71% | vmaf -0.103, kbps -39.4, p5 -0.684, sw 3.78, mag 4.24, redo 200, stalls 0.128, startup 0 |

## vmaf_p5 vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 84.757 | 85.071 | -0.3147 | 36% | 65% | vmaf 0.415, kbps -42.9, p5 -0.315, sw 8.89, mag 10.9, redo 2.01e+06, stalls 3.28, startup 0 |
| slow | 74.848 | 74.793 | 0.05485 | 49% | 52% | vmaf 0.932, kbps -46.4, p5 0.0549, sw 14, mag 17.6, redo 4.01e+06, stalls 6.43, startup 0 |
| normal | 94.665 | 95.35 | -0.6843 | 24% | 75% | vmaf -0.103, kbps -39.4, p5 -0.684, sw 3.78, mag 4.24, redo 200, stalls 0.128, startup 0 |

## ssim_db_abs_change vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.68843 | 0.6726 | -0.01583 | 67% | 22% | vmaf 0.415, kbps -42.9, p5 -0.315, sw 8.89, mag 10.9, redo 2.01e+06, stalls 3.28, startup 0 |
| slow | 0.66359 | 0.72313 | 0.05954 | 39% | 51% | vmaf 0.932, kbps -46.4, p5 0.0549, sw 14, mag 17.6, redo 4.01e+06, stalls 6.43, startup 0 |
| normal | 0.71328 | 0.62208 | -0.0912 | 95% | 12% | vmaf -0.103, kbps -39.4, p5 -0.684, sw 3.78, mag 4.24, redo 200, stalls 0.128, startup 0 |

## ssim_db_mean vs released_fugu

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 18.89 | 18.879 | 0.0116 | 32% | 70% | vmaf 0.415, kbps -42.9, p5 -0.315, sw 8.89, mag 10.9, redo 2.01e+06, stalls 3.28, startup 0 |
| slow | 17.519 | 17.47 | 0.04934 | 36% | 65% | vmaf 0.932, kbps -46.4, p5 0.0549, sw 14, mag 17.6, redo 4.01e+06, stalls 6.43, startup 0 |
| normal | 20.262 | 20.288 | -0.02613 | 28% | 65% | vmaf -0.103, kbps -39.4, p5 -0.684, sw 3.78, mag 4.24, redo 200, stalls 0.128, startup 0 |

## total_bytes vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 5.2322e+07 | 5.2049e+07 | -2.729e+05 | 36% | 66% | vmaf 4.19, kbps 307, p5 15.1, sw 2.65, mag 6.4, redo 2.75e+06, stalls 0.129, startup -0.04 |
| slow | 3.2504e+07 | 3.1638e+07 | -8.659e+05 | 66% | 44% | vmaf 7.99, kbps 586, p5 27.8, sw 4.89, mag 11.2, redo 4.93e+06, stalls 0.232, startup -0.0805 |
| normal | 7.214e+07 | 7.246e+07 | 3.202e+05 | 6% | 100% | vmaf 0.386, kbps 26.8, p5 2.37, sw 0.41, mag 1.6, redo 5.56e+05, stalls 0.026, startup 0.000394 |

## rebuffer_ratio vs dashjs_bola

| stratum | ML | comp | ML adv | ML worse in | worst-10% windows carry | related ML advantage (rung level / switching / redownload / stalls) |
|---|---|---|---|---|---|---|
| pooled | 0.0040177 | 0.004479 | 0.0004614 | 7% | 100% | vmaf 4.19, kbps 307, p5 15.1, sw 2.65, mag 6.4, redo 2.75e+06, stalls 0.129, startup -0.04 |
| slow | 0.0080183 | 0.0088129 | 0.0007946 | 14% | 97% | vmaf 7.99, kbps 586, p5 27.8, sw 4.89, mag 11.2, redo 4.93e+06, stalls 0.232, startup -0.0805 |
| normal | 1.6991e-05 | 0.0001451 | 0.0001281 | 0% | 100% | vmaf 0.386, kbps 26.8, p5 2.37, sw 0.41, mag 1.6, redo 5.56e+05, stalls 0.026, startup 0.000394 |

## Share of segments at each rung (final copy), by stratum

- slow: ml 0.02 0.08 0.11 0.08 0.16 0.37 0.04 0.13; fugu 0.03 0.08 0.11 0.10 0.18 0.22 0.09 0.19; bola 0.12 0.11 0.10 0.14 0.18 0.17 0.06 0.12
- normal: ml 0.00 0.00 0.02 0.00 0.00 0.02 0.02 0.93; fugu 0.00 0.00 0.02 0.00 0.00 0.00 0.04 0.93; bola 0.00 0.00 0.02 0.01 0.00 0.01 0.01 0.94
