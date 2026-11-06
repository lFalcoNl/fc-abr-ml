# R16-C3 step 1: startup behaviour, ML vs ThroughputRule vs BOLA (burned calib300, slow windows)

Data: browser per-second logs of claude/r14-w1-calib-0..21 (report dff65713; ML = frozen R15 fcabr), slow stratum
(realdash14/results/calib_r15/slow_ids.json), 200 windows with all three arms. Script `startup_diag.py`, numbers in
`results/startup_diag.json (force-added: results/ is gitignored)`. No CONF / reserve_fresh / holdout500 / stageB500 data used.
Startup = stalls whose playhead is in the first 4 segments (media < 8 s), the same rule as realdash14/stall_diag.py
(so the awaited segment can be index 1..4). Seconds here are whole stall durations (STALL_DIAG's 30.7 s ML startup
excludes the Chrome floor part).

| | ML | Thr | BOLA |
|---|---|---|---|
| time to first frame, median / mean (s) | 1.479 / 2.054 | 1.388 / 1.847 | 1.384 / 1.852 |
| seg0 loaded -> first frame, mean (s) | 0.058 | 0.012 | 0.012 |
| seg0 loaded -> seg1 request, median (s) | 0.032 | 0.293 | 0.297 |
| first-download rung, idx 0/1/2/3 (mean) | 2.00 / 1.73 / 1.87 / 3.25 | 1.86 / 2.76 / 2.68 / 2.74 | 1.89 / 2.78 / 2.69 / 2.66 |
| played rung, idx 0/1/2/3 (mean) | 2.00 / 2.05 / 2.94 / 3.48 | 1.86 / 3.05 / 3.26 / 3.09 | 1.89 / 3.10 / 3.16 / 2.96 |
| startup stalls: count / seconds / windows | 51 / 36.96 / 35 | 73 / 46.03 / 54 | 64 / 41.75 / 52 |
| ... by awaited index 1/2/3/4 | 29/3/10/9 | 35/10/16/12 | 35/11/11/7 |
| startup replacements per window | 0.77 | 1.03 | 0.99 |

Paired startup stall s per window: ML - Thr -0.045 (z -1.24), ML - BOLA -0.024 (z -0.66). The ML is already
(not significantly) better than both at startup.

## First-decision latency (the "~680 ms")
- k=1 /decide: median 26 ms, mean 51, p90 44 ms (n=200). Only 9/200 slow sessions (14/300 overall) exceed 100 ms
  (mean 558 ms; 448-1285 ms). They are the first 1-4 windows a worker plays (cold decider process), not a per-session cost.
- In those sessions dash.js holds BOTH first_frame and the segment-1 request until the decide returns
  (seg0 -> first frame 0.566 s ~ k1 latency), so playback and download shift together: the latency adds TTFF and
  cannot starve the buffer. Their startup stall seconds: **0.0**. Pooled TTFF cost 0.024 s per window.
- => Latency-attributable startup stall = 0 s. Warming the decider would only trim TTFF (and is a kit/runner
  change, e.g. one dummy /decide per worker before window 1), not an fcabr policy option. Not chosen as C3.

## Where the ML's startup stalls are
- Mostly the segment awaited at k=1 (29/51): segment 0 is fixed at rung 2 (config first_rung = dash.js start; Thr/BOLA
  pick rung 0 on some ultra-slow links from their own initial estimate), and with only ONE throughput sample the ML
  then requests rung 1 for idx 1-3 on links where Thr has already fallen to rung 0
  (e.g. windows 793, 1305, 100451, 2998: ML 1.4/0.7/1.6/2.7 s, Thr 0 s; ML first rungs 2,1,1,1 vs Thr 2,0,0,0).
- The reverse also happens (4205, 4704, 213, 1523: ML better). Net ML is ahead; the lever is the subset of slow
  windows where the first samples already show the link cannot carry rung >= 1 within the buffer.
