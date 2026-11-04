# srch (L1): non-clairvoyant search oracle B  (R14 W3, development only, SEL)

Code: `search15/srch15.py` (search), `cand15/candidate15.py` (lever `srch`, `_decide_srch`), tests `test_srch.py` (+ `test_srch.out`), `bench_latency.py` (+ `latency.json`),
`time_l1.py`, cells `cand15/variants15_l1.json` (appended to `variants15.json`, `cand15/make_l1_variants.py`).  Nothing in abr_v2, sim14, sim15, oracle15 or the existing cand15 levers is edited.

## Design
At every new-segment decision k >= 1 (k = 0 stays the frozen first rung: no history, no forecast):
1. Forecast = the ML's own: `inner._hist.observe(state)` (once per decision, as `RCABR9.scores`), `features6`, `table = sort(inner._fc(feats))`, `rates = exp(table) * level`.
   Scenario s = quantile row tau_s of q_set (A = P05,P20,P50; B = P10,P30,P50; NOMINAL quantiles, not tau_cal-calibrated: nominal P10 is exceeded 17% on slow windows).
   Cumulative capacity c(t) = grid * rate (running max, linear between grid points, tail rate after 48 s) -> synthetic 1-s-tick Trace, bw[i] = c(i+1) - c(i) (>= 1 kbit/s),
   RTT = the last observed RTT, clock rebased so the decision is at t = 0.  The true trace is never read.
2. Model = oracle B's `sim_b` unchanged (bit-exact port of sim15): fastSwitch replacement (`_prepareForFastQualitySwitch`), 0.36 s quality-change dead time, ABANDON_LOAD refusal,
   svc (one consultation per new segment, replacements never abandoned), buffer-target idle wait.  Each of the 8 first rungs is advanced, then H more segments with
   {hold, -1, +1} continuations, beam 1 (greedy by cumulative objective, ties -> hold) or beam b.  J = sum VMAF[final rung] of unplayed segments (landed replacements count) - lam * (stall s + startup s).
3. Risk across scenarios, per first rung: `wmean` = 0.5/0.3/0.2 weighted mean (lowest quantile first); `cvar` = mean of the 2 worst J of the 3 scenarios (m = ceil(2K/3), equal weights).
   Play the first rung with maximal combined J (ties -> lower, as oracle B).
4. Model state from the decider's own observations: buffer, playing, last rung, k, its own record E[i] of the rung of the latest request of every index (as F1; replaced indices updated
   with `rcabr15.fs_replay`), ABANDON_LOAD mirror of candidate15 (`_f1_mirror`, remaining refusal time).  `final` is taken equal to E (a replacement that lands too late for playback is not
   tracked; in `true_trace` debug: 13 of 2000 decisions have a differing `final` entry, 0 changed a decision).
5. Abandonment: the MODEL uses the player rule A1 + physics v5 (as oracle B), bound at import (`FETCH_A1`), NOT the ML's learned rule.  The learned rule re-evaluates features6 and a network every
   simulated second of every simulated download (measured ~20x slower, 120 ms/decision) and would read the real decision's session context; infeasible in budget.  The WORLD (sim15 / browser)
   still uses the ML's own `fetch_rule`.  Model/world mismatch: the real rule abandons to rung 0 more eagerly than A1 refetches.
   NOTE for runners: sim15 `run_session15` patches `abandon.fetch_a1` with the ML rule during a session; `srch15` asserts at import that it got the original.

## Decider interface (browser)
Same as candidate15 (`DECIDER.md`): `cand.reset()`; `cand.decide_first()` at k = 0 (frozen first rung); `cand.decide(state, k[, abandoned])` once per NEW segment, `state` = candidate14 wire
state.  Needs the forecaster nets (already in the decider), the real size table `ladder14.SIZES_KBIT`, the VMAF table `ladder14.VMAF` (both pinned by the freeze config, sim_b reads them),
and the optional `abandoned` bool.  Segment count n_segments (default 50) bounds the rollout (`srch.K`; the session of the screen is 50 segments).  Pure Python, no extra state beyond candidate15's.
Freeze: `python3 -I candidate15.py freeze NAME --levers-json '{"srch":1,"srch_lam":80,"srch_H":6,"srch_beam":4,"srch_q":"P05_P20_P50","srch_risk":"cvar"}'`; the shared config additionally
pins sha256 of `search15/srch15.py`, `oracle15/sim_b.py`, `oracle15/search_b.py`.  srch refuses to stack with repl_scale/guard, qc_s, f1, F3 levers, bola_floor, step_up, chance_eps.

## Latency (decide(), 1 core, 25 SEL slow windows, 1500-1650 decisions each, includes build_state + forecaster; shared box)
see `latency.json`.  p50/p99 ms: sw15 reference 5.7/11.8; srch H6 beam1 5.5/10.1; H6 beam2 8.9/18.4; **H6 beam4 12.9/32.3 (max 96)**; H4 beam4 8.8/20.9; H3 beam4 6.6/13.1.
All within the ~50 ms p99 budget on this machine (K = 3 scenarios); the beam-4 tail (max 96 ms in 1647 decisions) is the only observation near 2x the budget; H6 beam1/2 and H4 beam4 have wide margin.
Memoisation inside the search (states reached by several paths) is what keeps beam 1 at ~5 ms; a slower browser CPU scales these linearly.

## Timing (one SEL slow window, sel i=0, all 16 cells, 1 core, `time_l1.py`, screen's own `play_one`, rows not written)
beam-1 cells 0.29-0.42 s per session, beam-4 cells 0.70-0.84 s; all 16 cells 7.0 s (+ the c0.5 anchor 1.1 s) = 8.1 s per slow window per 1 core
(about 2.3 h per 1200 SEL windows per core for the 16 cells, before any parallelism; the box was shared with other agents, so wall times are upper-ish).

## L1b: srch + rq, terminal value (srch_tv / srch_tvr)

* `srch` now stacks with `rq` / `rq_slowonly`: srch reads the forecaster through `inner._fc`, which `rq` wraps, so the scenario paths (the P05/P20/P50 rows) are
  those of the recalibrated table (rq_slowonly: only while the online slow flag is on).  For the flag to work the srch decision path now appends the measured
  goodput to `_thr` (it did not before; it is read only by rq).  Test B in test_srch_tv.py checks that the first-decision scenario rates change with rq, and with
  rq_slowonly change iff the flag is slow (bit-identical otherwise).  The scenario set {P05,P20,P50} on the recalibrated forecaster is what `rq` + default `srch_q` gives.
* `srch_tv` v > 0: at the end of each rollout (after H more steps) J += v * min(B_end, B_cap); B_cap = `srch_tv_cap` (20 s), B_end the rollout's final buffer (s).
  `srch_tvr` v2 > 0: J -= v2 * max(0, B_ref - B_end), B_ref = `srch_tv_ref` (8 s).  Units: J is in VMAF points (sum of the VMAF of the unplayed 2-s segments);
  lam is VMAF points per second of stall; v, v2 are VMAF points per second of buffer (v = 5: a second of buffer is worth 1/8 of a second of stall at lam 40;
  one 2-s segment at VMAF 80 counts 80, i.e. 40 per second of content).  A rollout that reaches the video end gets no terminal value.  With beam > 1 the beam is
  ranked by J + terminal value.  All defaults off: normalised dicts, run keys and decisions are bit-identical (test A).
