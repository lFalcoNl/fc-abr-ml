# R16 stall diagnosis (burned calib300, 200 slow windows, browser vs W3 sim twin 7b5a76cf)

Data: per-second event logs of claude/r14-w1-calib-0..21 (ML = frozen fcabr R15), slow stratum, windows with all three arms in browser and sim (n=200). Script: `realdash14/stall_diag.py` (numbers in `stall_diag.json`, timelines in `examples.json`). No holdout500/stageB500/reserve_fresh data used.

## Method
Each stall = [`waiting`, `playing`]. Its seconds are split: **(b) Chrome floor** = the early trigger (waiting fires with ~0.1 s still buffered) + the resume lag after the awaited segment arrived; the remaining starvation seconds [wait+0.1 s, arrival] go to the first matching cause: **(d)** startup (stall starts in the first 4 segments), **(a)** overlap with an in-flight replacement download, **(c)** overlap with a /decide > 100 ms (ML, window = previous request end + ms), **(e)** awaited segment is rung >= 3 (capacity drop on a high rung), **(f)** other = starvation at low rungs (rung 0-2; the link is slower than the rung needs).

## Stall seconds by cause (slow, n=200 windows)

| cause | ML | Thr | BOLA |
|---|---|---|---|
| a_replacement | 0.5 | 27.9 | 11.4 |
| b_chrome_floor | 28.8 | 32.1 | 24.5 |
| c_decision_latency | 0.0 | 0.0 | 0.0 |
| d_startup | 30.7 | 39.4 | 35.8 |
| e_high_rung_capacity | 27.2 | 35.0 | 23.6 |
| f_other | 131.5 | 172.0 | 139.8 |
| **browser total** | 218.6 | 306.4 | 235.1 |
| sim total (W3) | 149.9 | 225.0 | 202.7 |
| **excess browser-sim** | **68.7** | 81.4 | 32.4 |
| stalls browser / sim | 237 / 158 | 336 / 310 | 260 / 251 |
| floor s per stall | 0.121 | 0.096 | 0.094 |

## Share of the ML's browser-minus-sim excess (68.7 s) each cause explains
The sim has no per-cause breakdown, so a share is only meaningful for causes the sim structurally lacks. Cause seconds / excess (ML):

- (b) Chrome floor: 28.8 s = **42%** (sim has no 0.1 s early trigger or resume lag; ML's floor per stall is 0.121 s vs 0.095/0.094 for Thr/BOLA, and ML has +79 stalls over the sim vs +26 Thr, +9 BOLA).
- (a) replacement burst: 0.5 s = **0.7%** (Thr: 27.9 s, BOLA 11.4 s; the ML arm hardly replaces).
- (c) decision latency: **0.0 s = 0%%**; only 29 of 10892 ML decisions exceed 100 ms (9 at k=1 in startup, 20 later), none overlaps a starvation interval after startup. The ~680 ms first decision falls inside (d) startup.
- (d) startup: 30.7 s of ML stall, but Thr/BOLA have 39.4/35.8 s too and the sim models startup; not an ML-specific excess.
- (e)+(f) capacity: 158.6 s of ML stall at starvation. Browser stalls in windows where the sim has **no** stall at all: **26.7 s = 39% of the excess** (19 windows; Thr 43.3 s in 25 windows, BOLA 31.0 s in 37).
- Concentration: the ML excess is one-sided (43 windows with browser>sim, 12 below; Thr 74/71, BOLA 72/72) and the 10 worst windows hold 57.5 of 68.7 s (84%); window 4704 alone is 13.7 s.

## Reading
1. Not replacement bursts, not decision latency: together <1% of the ML excess.
2. Roughly 40% is the Chrome floor, i.e. a measurement offset the sim does not model (every stall carries ~0.12 s), and it is larger for the ML because it has more, shorter stalls (its browser stalls are 237 vs 158 in the sim; only 16% of them are floor-only stalls, vs 19% Thr / 19% BOLA).
3. The rest is browser-only starvation at low rungs (f) and a few high-rung capacity misses (e), concentrated in ~19 windows where the sim predicts a clean session: there the ML sits on rung 1-2 on links (mean 0.4-1.4 Mbit/s, p10 0.14-0.7) where the real transport (mm-link, BBR, request overhead) delivers less than the sim's model.

## Three example windows (ML stall list, first stalls; full in examples.json)

### Window 4704: browser/sim stall s: ML 14.5/0.8, Thr 1.9/2.0, BOLA 5.6/1.3
| t (s) | media (s) | dur (s) | awaited seg | rung | floor | startup | replace | highrung | other |
|---|---|---|---|---|---|---|---|---|---|
| 24.6 | 1.88 | 0.87 | 1 | 1 | 0.13 | 0.74 | 0 | 0 | 0 |
| 55.4 | 31.9 | 1.52 | 16 | 1 | 0.15 | 0 | 0 | 0 | 1.38 |
| 62.9 | 37.89 | 0.11 | 19 | 1 | 0.11 | 0 | 0 | 0 | 0 |
| 65.0 | 39.89 | 0.18 | 20 | 1 | 0.13 | 0 | 0 | 0 | 0.05 |
| 67.2 | 41.9 | 0.69 | 21 | 1 | 0.13 | 0 | 0 | 0 | 0.56 |
| 69.8 | 43.88 | 2.51 | 22 | 1 | 0.13 | 0 | 0 | 0 | 2.38 |
4704 (mean 376 kbit/s, p10 137): ML 23 stalls vs 1 in sim, mostly rung 1 starvation (cause f) plus floor; Thr/BOLA stall 2/4 times.

### Window 3864: browser/sim stall s: ML 6.7/0.0, Thr 2.0/4.5, BOLA 0.5/2.1
| t (s) | media (s) | dur (s) | awaited seg | rung | floor | startup | replace | highrung | other |
|---|---|---|---|---|---|---|---|---|---|
| 64.4 | 43.88 | 6.65 | 22 | 4 | 0.11 | 0 | 0.48 | 6.06 | 0 |
3864 (mean 2.4 Mbit/s): ML one 6.65 s stall at rung 4 (cause e, a capacity drop on a high rung with a near-empty buffer); sim has none; Thr 2.0 s, BOLA 0.5 s.

### Window 523: browser/sim stall s: ML 4.2/0.0, Thr 6.8/8.4, BOLA 0.8/3.5
| t (s) | media (s) | dur (s) | awaited seg | rung | floor | startup | replace | highrung | other |
|---|---|---|---|---|---|---|---|---|---|
| 26.1 | 1.89 | 1.34 | 1 | 1 | 0.13 | 1.21 | 0 | 0 | 0 |
| 75.4 | 49.88 | 2.4 | 25 | 1 | 0.13 | 0 | 0 | 0 | 2.27 |
| 79.8 | 51.89 | 0.22 | 26 | 0 | 0.14 | 0 | 0 | 0 | 0.09 |
| 86.0 | 57.9 | 0.12 | 29 | 0 | 0.12 | 0 | 0 | 0 | 0 |
| 88.1 | 59.88 | 0.13 | 30 | 0 | 0.13 | 0 | 0 | 0 | 0 |
523 (mean 0.8 Mbit/s): ML 5 stalls vs 0 in sim (startup 1.2 s, then rung 1/0 starvation); Thr stalls more (6.8 s).

## Caveats
- Single calib run, one browser replay per window; 200 windows, one-sided ML excess dominated by ~10 windows. - Priority order of causes matters (startup first, then replacement, latency, high rung); floor is accounted separately per stall. - No sim per-cause breakdown, so 'share explained' is cause seconds over excess, valid only for causes absent in the sim (b, c). - Burned data only (calib300, rp13/rp9 development windows).
