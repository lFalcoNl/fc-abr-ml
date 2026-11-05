# R15 Stage 0 (offline, SEL 1200 imod K76 V4)

| arm | V4 match | |dSSIM| slow / normal / pooled | rung-mix part s/n/p | switch part s/n/p | switches/session p | Yin p |
|---|---|---|---|---|---|---|
| ML pick f100 | 1200/1200 | 0.7412 / 0.7217 / 0.7315 | 0.5018 / 0.5460 / 0.5239 | 0.2394 / 0.1757 / 0.2075 | 3.64 | 3962.2 |
| Fugu (mode c) | 1200/1200 | 0.7266 / 0.6239 / 0.6752 | 0.2646 / 0.4279 / 0.3463 | 0.4620 / 0.1960 / 0.3290 | 13.13 | 3466.7 |
| RobustMPC | 1200/1200 | 0.7907 / 0.6448 / 0.7177 | 0.3490 / 0.4173 / 0.3831 | 0.4417 / 0.2275 / 0.3346 | 12.46 | 3469.4 |

Gap ML - Fugu |dSSIM| +0.0562 dB = rung-mix +0.1777 (316%) + switch -0.1214 (-216%).
Fugu's dB per Yin: gap 0.0562 dB at ML - Fugu Yin +495.4 -> 1.13e-04 dB per Yin point (Fugu is smoother by 0.0562 dB while 495 Yin lower).
Offline re-pick bound (ML, one/two-segment excursions removed): |dSSIM| 0.7315 -> 0.7116 (-0.0198 dB, 35% of the Fugu gap); Yin bitrate term +35.8; switches/session 3.64 -> 2.35. Efficiency 1.98e+07 dB per Yin (vs Fugu 1.13e-04; ratio 174718023902.7x).
#7: decisions taken while an earlier index's replacement copy was in flight: 1534 of 60000 (2.56%); windows with any: 332 / 1200.

## Exact definition (reproducible; code: pipeline/r14/w3/cand15/stage0.py, functions `v4_rungs(row)` and `split(rungs, ss)`)

Per session (one row), K = 50 played indices:
- Played rung r_i, i = 0..K-1: the V4 primary copy per index, i.e. the scorer's own selection: `score_main.load()["w1v4"].onscreen(cb, playhead[0][0], stalls, 2.0*K, 2.0, ticks_per_s=1.0)["slices"]["primary"]`, with `cb` and `stalls` built from `row["st"]["copies"]` and `row["st"]["playhead"]` exactly as `score_main.rescore_row_v4` builds them (latest copy landed >= 0.33 s before the playhead reached the segment start).
- s_i = `ssim_table["ssim_db"][str(r_i)][i]`, i = the media segment index (the same table and index the scorer uses for ssim_db_abs_change: sim15/metrics_main/ssim_table.json = main pipeline/r14/media/ssim_table.json, 8 rungs x 76 segments).
- d_i = |s_i - s_{i-1}|, i = 1..K-1.
- **switch part** = (1 / (K-1)) * sum over i with r_i != r_{i-1} of d_i
- rung-mix (content) part = (1 / (K-1)) * sum over i with r_i == r_{i-1} of d_i
- switch part + rung-mix part = ssim_db_abs_change exactly (checked 1200/1200 rows for the ML, Fugu and RobustMPC).
Pooled = 0.5 * mean over slow windows + 0.5 * mean over normal windows.
