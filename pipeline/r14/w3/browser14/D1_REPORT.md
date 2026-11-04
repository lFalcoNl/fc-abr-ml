# D1: browser (W1 dash.js / mahimahi) segment download time vs sim14 physics

Development data only (burned weeks rp9, rp13). Source: W1 fcbc69f7 logs, pilot (rp13 120 + rp9 120 windows), parity40 (40), precheck (240 rp13). 5 arms.
Code: `d1_fetch.py extract|analyze`, `d1_analyze.py`, `d1_redownload.py`. Numbers: `results/d1_analysis.json`, `results/d1_redownload.json`, rows `results/d1_rows.jsonl.gz` (177,956 completed video requests).
sim14 delivery = `abr.eval.abandon._deliver(win, t0, kbit, rtt_s = window sample rtt at t0, wrap)` (via simulator.fetch_a1; physics5 only changes abandoned fetches). sim14.py was not touched.

## Method and alignment
Trace second 0 = START_AT = the `play_request` event; request trace time = (t_request_ms - t_play_request)/1000 + offset. A scan over offsets using big back-to-back trace-limited downloads (>900 kB, gap<0.3 s, >1 s) gave the tightest ratio spread at offset -0.075 s (MAD of log ratio 0.36% vs 0.62% at 0, 1.7% at -0.4/+0.2); used. Check: those downloads have browser/sim median 1.011 (7329 requests, p10 0.975, p90 1.151). Residual alignment uncertainty ~ +-50 ms (mm-link start-up vs START_AT). Windows names were asserted equal to the rows' names. Browser link RTT = 2 x median(rtt)/2 fixed; sim uses the per-second sample RTT (the difference is immaterial: median ratio vs sim_link is the same).
Flags: `redownload` (2nd+ completed request of an index = dash.js fastSwitch replacement; 19,171 rows, 10.8%), `post_abandon` (249). Ratio tables below use first downloads only (n=158,597) unless stated. buf_req (buffer at request) = buffer at completion + fetch time (only when buffer at completion > 0.05 s). "stall in progress" = request interval contains a `waiting` event after first frame (1,975 requests, 1,801 non-redownload).
Damaged logs: 8 gzip members (4 pilot_rp9, 4 precheck) skipped by the resync reader => 4 pilot_rp9 and 4 precheck windows missing (116/120, 236/240 windows with logs).

## Headline
1. Per-request browser fetch time is close to the sim: median ratio 1.041, sum ratio 1.065, median overhead +13 ms; ttfb = 1.10 x link RTT (+7 ms). The sim underestimates total fetch time by ~5% (precheck: predicted 49,916 s vs actual 52,435 s).
2. On stall-relevant first-download requests the ratio is ~1.01-1.04 (table below): sim physics is not the main source of mismatch there.
3. No slow-start-after-idle effect: ratio does NOT rise with idle gap (1.031 / 1.032 / 1.041 / 1.070 / 1.056 for gap <0.3 / 0.3-1 / 1-2 / 2-5 / >5 s) and the server's cwnd at request arrival after gaps of 1-5 s is large (median 694-972 packets; 148 only for 0.3-1 s gaps, which occur right after abandon/low-buffer activity). A model that resets cwnd to IW after idle >1 s is much WORSE than sim (precheck median abs error 0.052 s vs 0.022 s).
4. Real effects: (a) first two requests: k=0 median ratio 2.26 (+115 ms), k=1 1.54 (+89 ms); (b) very small objects relative to BDP (size/BDP < 1): 1.39; (c) high link rates: ratio 1.03 (20-50 Mbit/s), 1.06 (50-100), 1.13 (>100), tail p90 1.85, i.e. a window/loss-limited ceiling on fast links; (d) constant ~+10-15 ms. (e) tail: p90 ratio 1.40.
5. The big missing piece is the fastSwitch re-download traffic (below), not per-request physics.

## Ratio browser/sim (first downloads)
| idle gap | n | median | sum | p90 | med f-s (s) |
|---|---|---|---|---|---|
| <0.3 s | 72594 | 1.031 | 1.035 | 1.25 | 0.013 |
| 0.3-1 | 8099 | 1.032 | 1.060 | 1.74 | 0.020 |
| 1-2 | 49165 | 1.041 | 1.087 | 1.32 | 0.013 |
| 2-5 | 25009 | 1.070 | 1.191 | 1.94 | 0.013 |
| >5 | 1291 | 1.056 | 1.056 | 1.29 | 0.012 |

| size | n | median | sum | | sim rate (Mbit/s) | n | median | sum |
|---|---|---|---|---|---|---|---|---|
| <100 kB | 8126 | 1.215 | 1.071 | | <2 | 6809 | 1.014 | 1.010 |
| 100-300 kB | 10512 | 1.049 | 1.078 | | 2-5 | 14207 | 1.013 | 1.027 |
| 300-600 kB | 8667 | 1.017 | 1.031 | | 5-10 | 11532 | 1.013 | 1.033 |
| 0.6-1 MB | 12600 | 1.026 | 1.037 | | 10-20 | 15158 | 1.017 | 1.047 |
| 1-1.5 MB | 67120 | 1.044 | 1.078 | | 20-50 | 44311 | 1.029 | 1.081 |
| >1.5 MB | 51572 | 1.040 | 1.071 | | 50-100 / >100 | 40900 / 25680 | 1.056 / 1.126 | 1.152 / 1.283 |

By RTT: <40 ms 1.073, 40-60 1.050, 60-80 1.047, 80-120 1.034, >120 ms 1.012 (medians). By size/(rate x RTT): <1 1.39, 1-2 1.06, 2-4 1.04, 4-8 1.03, 8-16 1.03, >16 1.02.
By arm (all first downloads): throughput 1.041, bola 1.041, robustmpc 1.044, fugu 1.037, ml 1.043 (sum ratios 1.069, 1.073, 1.062, 1.053, 1.070). Slow-start-after-idle is absent for every arm (`by_arm_x_gap` in the JSON).

## Stall-relevant first downloads (browser/sim fetch)
| set | arm | n | median | sum f / sum s | p90 |
|---|---|---|---|---|---|
| buf_req<4 s | all | 17317 | 1.023 | 1.038 | 1.64 |
| | dashjs_throughput | 2545 | 1.025 | 1.031 | 1.42 |
| | dashjs_bola | 2509 | 1.028 | 1.035 | 1.53 |
| | robustmpc | 3588 | 1.026 | 1.047 | 1.98 |
| | fugu | 5667 | 1.017 | 1.037 | 1.32 |
| | ml | 3008 | 1.028 | 1.033 | 1.89 |
| buf_req<2 s | all | 4159 | 1.045 | 1.072 | 2.34 |
| | robustmpc / ml | 820 / 470 | 1.097 / 1.023 | 1.109 / 1.019 | 2.94 / 1.63 |
| stall in progress | all | 1801 | 1.012 | 1.027 | 1.19 |
| | throughput / bola / robustmpc / fugu / ml | 173/140/400/839/249 | 1.014/1.021/1.010/1.012/1.009 | 1.006/1.028/1.022/1.037/1.016 | 1.27/1.23/1.15/1.20/1.20 |

With buf_req<4 s the ratio depends strongly on link rate: <10 Mbit/s ~1.01-1.014 (n=12857); 20-50: 1.21; 50-100: 1.40; >100: 1.68 (short, fast fetches of 0.15-0.4 s, +0.05 s absolute). Absolute error stays small (median +0.019 s).

## fastSwitch re-downloads (coordinator note)
Definition: 2nd or later completed request of an index. Precheck only (W1's slow list = precheck240_slow.json; normal = rest):
| class | arm | redl / session | share of requests | share of bytes | MB / session | download s / session | share of download time | share of session span |
|---|---|---|---|---|---|---|---|---|
| slow | dashjs_throughput | 16.5 | 23% | 26% | 11.3 | 24.1 | 29% | 24% |
| slow | dashjs_bola | 20.1 | 27% | 27% | 11.2 | 25.2 | 30% | 25% |
| slow | robustmpc | 25.5 | 32% | 33% | 14.0 | 30.7 | 35% | 29% |
| slow | fugu | 11.6 | 18% | 18% | 8.6 | 20.1 | 22% | 19% |
| slow | ml | 15.1 | 22% | 24% | 10.6 | 23.4 | 27% | 23% |
| normal | dashjs_throughput | 1.5 | 2.2% | 2.1% | 2.1 | 0.9 | 3.3% | 1.0% |
| normal | dashjs_bola | 1.5 | 2.3% | 2.0% | 2.0 | 0.9 | 3.1% | 0.9% |
| normal | robustmpc | 11.7 | 15.5% | 11.8% | 11.4 | 4.3 | 14.9% | 4.4% |
| normal | fugu | 1.1 | 1.7% | 1.6% | 1.5 | 0.6 | 2.1% | 0.6% |
| normal | ml | 1.5 | 2.3% | 2.0% | 2.0 | 0.9 | 3.2% | 0.9% |
(117-119 sessions per cell.) The re-downloads themselves match the sim physics like other requests (ratio median 1.02-1.05, `fetch_ratio_new_vs_redl`).
Stall relevance (all sets): among requests with buf_req<4 s, re-downloads are 15-22% of download time and 14-27% of bytes per arm (throughput 21%/25%, bola 22%/27%, robustmpc 15%/14%, fugu 19%/23%, ml 20%/25%); in the 10 s before a stall begins, re-downloads are 27% (fugu), 29% (throughput), 31% (bola), 39% (robustmpc), 40% (ml) of the session's download time. 7-12% of the requests in progress at a stall start are themselves re-downloads (13/188, 12/154, 42/442, 60/899, 34/292 for throughput/bola/robustmpc/fugu/ml), but 31%/33%/23%/28%/29% of the low-buffer new-segment requests (throughput/bola/robustmpc/fugu/ml) are issued immediately after a re-download, and 57-67% of the new segments in progress at a stall start for robustmpc/fugu/ml (31-39% for the dash arms). The new segment's own fetch ratio after a re-download is not worse (1.01-1.02): the cost is the link time and queue the re-download uses before the new segment can start (sequential, not concurrent), i.e. a wait that sim14 does not charge. Modelling it = sim14 must issue and charge the replacement downloads (time and bytes) before the next new-segment request.

## Candidate models (fit on pilot+parity40, test on precheck first downloads, n=70,098; buf<4 n=13,127; stall n=1,598)
| model | params | all: med / p90 abs err (s) | sum pred / actual (s) | buf<4: med / p90 | stall-in-progress: med / p90 |
|---|---|---|---|---|---|
| sim14 as is | - | 0.022 / 0.190 | 49916 / 52435 | 0.040 / 0.232 | 0.057 / 0.389 |
| M1: sim + c | c = 10 ms (scale a=1) | 0.016 / 0.185 | 50617 / 52435 | 0.036 / 0.229 | 0.053 / 0.386 |
| M2: fluid slow-start, cwnd persists across idle | IW 10, c0 10 ms, no cap | 0.016 / 0.175 | 51199 / 52435 | 0.032 / 0.230 | 0.054 / 0.387 |
| M2r: slow-start-after-idle (reset to IW if idle > 1 s) | IW 16 | 0.052 / 0.316 | 56868 / 52435 | 0.037 / 0.230 | 0.057 / 0.389 |
Per-arm sum of predicted vs actual fetch time on buf_req<4 requests (precheck; s): sim14: throughput 1817/1853, bola 1618/1656, robustmpc 3106/3206, fugu 5573/5735, ml 2763/2822 (-2.0%, -2.3%, -3.1%, -2.8%, -2.1%); M1: 1836/1853, 1636/1656, 3132/3206, 5616/5735, 2788/2822; M2: 1863/1853, 1665/1656, 3183/3206, 5685/5735, 2813/2822 (within 0.3-0.8%). Stall-in-progress: sim 363/364, 297/305, 834/852, 1566/1621, 576/585 (actual 364, 305, 852, 1621, 585) vs M2 365, 299, 837, 1576, 579.
Cwnd cap (200-600 packets) and the idle-reset variants (0.3 s, 1 s) did not help (grid in `ss_grid`). The mean error is dominated by a tail (p90 ~0.18 s) not explained by these models (fast-link loss/queue effects).

## Caveats
- Time alignment uncertainty ~ +-50 ms (offset -0.075 s fitted on the data itself); k=0/k=1 rows depend on it most.
- Buffer at request is reconstructed (completion buffer + fetch time); rows where the buffer hit 0 during the fetch have buf_req=None and fall out of the buf<4 set (stall_in set covers them).
- "Slow" for pilot/parity40 is not defined by W1; the report's slow/normal split is for precheck only (W1 list).
- Redownloads and post-abandon refetches are excluded from the ratio/model tables; 249 post-abandon refetches (ml only) not analysed (physics5 models them separately).
- Server cwnd (TCP_INFO) is sampled at request arrival, matched to requests by segment index + bytes + time; unmatched rows have null cwnd.
- All data is burned dev data; no devweek14 npz files were opened.
