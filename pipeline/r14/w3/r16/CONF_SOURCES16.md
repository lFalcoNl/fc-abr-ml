# R16 candidate NEVER-READ confirmation sources (metadata only; nothing drawn, downloaded or read)

Coordinator 16:59Z. Sources: LEDGER / draw files (p9_runs/draw_rp9.json, p11_runs/draw_s11.json, draw_rp10.json, p13_runs/draw_r13.json),
dataset manifests (datasets/puffer/windows*.json), list summaries, W1 stagedata headers (week/sets fields only), and the Puffer bucket's
object METADATA (storage JSON API `?fields=size`, 2026-11-06 ~17:05Z). No trace file was downloaded or opened.

## Already used (excluded)
2021-07..2022-01 (train15x), 2022-01-01..14 (train6), 2022-02 (dev-select-6), 2022-03 (windows4_dev = PREREG4/5 dev; now W1's dev4),
2022-04 (dev-confirm-5), 2022-06 (PREREG3 test / windows4_test), 2022-07, 2022-09 (test-5), 2022-11 (dev-confirm-6), 2023-01 (test-6),
2023-02 (test13), 2023-03 (test7), 2023-05 (confirm9), 2023-08 (RP1), 2023-10 (confirm8), 2023-11 (confirm13), 2023-12 (rp13: SEL/CONF/
calib300/reserve_fresh), 2024-01 (test8), 2024-04 (RP10), 2024-05 (dev14/dev14x: confirm14b/holdout14b/stageB14/holdout500/stageB500),
2024-06 (test9), 2024-07 (rp9), 2024-08 (s11, burned unread). The established rule universe was 2022-01..2024-12 (draw files);
the month is the unit (any day of a used month counts as used).

## Option A — never-read months inside the established universe (13; the R11/R13 rule list minus later draws)
First week (days 01..07, the unit every earlier draw used). `video_sent` bytes from object metadata; windows estimated as
287 windows per MB (calibrated on 2024-07: 330,308 kept-candidate windows / 1,152 MB); recordings per 3,000-window draw ~2,240-2,340
(test-5 2,242; test-6 2,249; test7 2,340).

| month | days available (01-07) | video_sent MB | est. windows (week) |
|---|---|---|---|
| 2022-05 | 7/7 | 627 | ~180k |
| 2022-08 | 7/7 | 560 | ~160k |
| 2022-10 | 7/7 | 1003 | ~290k |
| 2022-12 | 7/7 | 1521 | ~440k |
| 2023-04 | 7/7 | 694 | ~200k |
| 2023-06 | 7/7 | 563 | ~160k |
| 2023-07 | 6/7 (one day missing) | 345 | ~100k |
| 2024-02 | 7/7 | 1116 | ~320k |
| 2024-03 | 7/7 | 1049 | ~300k |
| 2024-09 | 7/7 | 1267 | ~360k |
| 2024-10 | 6/7 | 591 | ~170k |
| 2024-11 | 7/7 | 1680 | ~480k |
| 2024-12 | 6/7 (s11 skipped it as incomplete) | 1315 | ~380k |

## Option B — months after the established universe (never in any list or rule): 2025-01 .. 2026-10 (22 complete months)
All present in the bucket (day-1 `video_sent` per month: 2025: 232/179/191/124/111/162/108/91/136/130/359/121 MB;
2026: 127/228/197/128/93/100/290/127/131/172 MB; 2026-11 partial). Day-1 size x7 suggests ~0.6-2.5 GB per first week, i.e. similar
traffic to 2024 (~150-700k windows per week). Caveat: newer ABR/server versions on Puffer may differ from the 2022-24 weeks the
simulator and calibration were built on (a check from metadata/README, not from traces, would be needed before choosing).

## Option C — before train15x: 2020-06 and 2021-01 present (day-1 56 / 51 MB, ~5x less traffic); 2019-06 absent. Older Puffer
software and a different traffic mix; least comparable. Not recommended.

## Expected slow windows (metadata-based prior, not measured on these months)
Slow share (median capacity < 6 Mb/s, w4b) of read weeks: 2022-03 12.4%, 2022-06 6.1%, 2023-12 3.9%, 2024-05 7.3% (first 40k), 2024-07 4.2%.
For a 3,000-window first-week draw: ~120-370 slow windows (2023-24 months ~120-220; 2022 months ~180-370). A slow-stratified draw
(as SEL/CONF) can target more (e.g. 750 slow of the ~5-35k slow windows a week holds).

## Downloadable now
Yes for A (11 full weeks + 3 weeks with one missing day), B (all 22 months) and C (from 2020-06), through the existing puffer.py
fetch path (storage.googleapis.com/puffer-data-release; allowed from this environment). Nothing has been fetched.

## Suggestion (owner decides; only if a candidate passes)
Keep the established procedure: a seeded random draw over Option A's 10 complete months (exclude the 3 with a missing day),
recorded in a draw file before any download, first week of the drawn month. Option B is a larger, equally unread pool if
more confirmation looks are expected.
