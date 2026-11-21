# RC-ABR v2 development log (TRAIN for the allocation, VALIDATION for everything else)

Every run and variant tried is listed, including those that lost.

## Pool and replay (CI run 37489500972)

Pool (pool.md, written before any v2 controller ran): the unused candidate scenarios are belgium_4g
bicycle (4 windows), foot (9), train (6) and norway_3g tram (107). By the committed thresholds all four
are "medium". All four, 126 windows, form the external test. None shares a recording with v1.

Replay: the v1 test windows were replayed with the extended metrics. The primary QoE of every
controller on every window reproduced the committed v1 rows exactly (replay_v1/report.md).

## v2_d1 (CI run 37489500972), spec real10_specs/v2_d1.json: per-state risk allocation

**Allocation on TRAIN: nothing to allocate.**
* Every start-level vector stalls on about 11% of played segments of the train windows. The train
  split holds 61 windows of norway_3g:car, where 44% of seconds are outages. So the stall constraint
  (3%) is infeasible on train, and the search kept v1's levels.
* Ignoring the constraint, QoE is flat in every cell for levels 6 to 18 (within 0.001). Lower levels
  only lose QoE: the calm cell at -6 gives -10.82 vs -8.90.

**Certification on VALIDATION.**
* CRC is feasible everywhere: the bound is 0.026 at the top level, below alpha 0.03.
* QoE rises with the level up to 7 and is flat above. At 7 and above, the chance constraint never
  binds; the planner's expected-QoE term decides.

**Result.**
* v2 = v2_uniform = v1, identical on every validation window: 4.926 pooled, 8/10 scenarios.
* Under a 2x optimistic forecast, the cells add almost nothing per session (2.686 vs 2.659 with cells
  off) or on the stream (4.405 vs 4.403).
* The online control still holds the stream at 3.4% stalls vs 9.9% for a fixed level.

**Conclusion: a negative result, reported.**
* Allocating the stall budget across player states gives no QoE on real data, because the risk level
  is not the binding lever. The learned forecaster's whole distribution drives the expected-QoE
  planner, and the stall constraint only matters when that distribution is wrong.
* This points to the lever that matters: keep the forecast distribution itself calibrated online.

**Next (v2_d2).** Online recalibration of every forecast quantile level by quantile tracking (Gibbs
and Candes per level; MultiQT of Ding, Gibbs and Tibshirani for the multi-level case). It is tested in
three conditions:
* as trained;
* 2x optimistic;
* 0.5x pessimistic.

## v2_d2 (CI run 37505186425), spec real10_specs/v2_d2.json: online recalibration, first version

All variants use the v1 forecaster and levels (z0 = 14). They differ in recal_eta (per-level
quantile-tracking step) and in a deliberate miscalibration of the forecast (x2: 2x optimistic; x05: 2x
pessimistic). Pooled validation QoE (73 windows):

| variant | as trained | x2 optimistic | x0.5 pessimistic |
|---|---|---|---|
| no recalibration | **4.926** (8/10) | 2.854 (4/10) | 2.823 |
| recal 0.02 | 4.797 (8/10) | 4.329 (8/10) | |
| recal 0.05 | 4.632 (8/10) | **4.818 (9/10)** | 2.706 |
| recal 0.10 | 4.254 (6/10) | 4.787 (9/10) | |
| classical forecast, recal 0 / 0.05 | 3.845 / 3.837 | | |

One-client stream with the offsets carried across sessions: recal 0.05 has stream QoE 2.54 against
4.93 without it.

**Reading.**
* Recalibration repairs an over-optimistic forecaster almost completely: 2.85 to 4.82, with 9/10
  scenarios above the best competitor.
* On the forecaster as trained it COSTS QoE, and most of the loss is on 5G (ireland static
  13.30 vs 13.87, driving 5.70 vs 6.48).
* Cause, found in the code: the forecaster was trained on link CAPACITY (trace bandwidth / level),
  while the recalibration compared it with measured GOODPUT, size / (RTT + transfer). Goodput sits
  below capacity, most on fast links where the RTT is a large part of a short download. So the
  tracker learned a spurious pessimistic offset, and carried across sessions it accumulated.
* It also cannot help a pessimistic forecaster quickly (x0.5: 2.71 vs 2.82). Low levels rise by only
  eta * tau per segment.

**Fix for v2_d3.** The realised outcome is the capacity seen by the transfer, size / (download time
minus RTT), the quantity the forecaster was trained on. Per-session realised coverage per level is now
logged (recal_cov in rows.json).

## v2_d3 (CI run 37507735292), spec real10_specs/v2_d3.json: recalibration against capacity

| variant | as trained | x2 optimistic | x0.5 pessimistic |
|---|---|---|---|
| no recalibration | **4.926** (8/10) | 2.854 (4/10) | 2.823 |
| recal 0.02 | 4.813 (8/10) | 4.298 (7/10) | |
| recal 0.05 | 4.650 (8/10) | **4.717 (9/10)** | 2.710 |

**Coverage.**
* Realised coverage of the recalibrated forecaster (recal 0.05, mean over sessions) at levels 0.01,
  0.05, 0.1, 0.2, 0.5, 0.7, 0.9 is 0.064, 0.13, 0.18, 0.27, 0.52, 0.69, 0.87. The median is at its
  level in every scenario (0.50 to 0.54).
* Under x2 the median hit rate is 0.78, against 0.50 if calibrated.

**QoE.**
* Correcting the target barely changed QoE as trained (4.650 vs 4.632). Recalibrating a forecaster
  that is already about right still costs QoE, because within a 4-minute session the offsets are
  noisy.
* Carried across a client's stream, the offsets cost even more (stream QoE 2.92 vs 4.93).

**Reading.**
* Always-on recalibration trades in-distribution QoE (-0.11 to -0.28) for robustness to a
  miscalibrated forecaster (+1.4 to +1.9 under x2). That is a trade-off, not an improvement.

**Next (v2_d4): turn recalibration on only when the data reject calibration.**
* A test martingale (betting e-process) runs on the probability integral transform of each realised
  capacity under the RAW forecast: E+- = prod(1 +- b (u - 1/2)), b = 1.5.
* The offsets, tracked all the time, are applied only after max(E+, E-) >= 2 / delta.
* By Ville's inequality, a forecaster calibrated in the conditional mean triggers this with
  probability at most delta. So the gate keeps v1's decisions unless the data show miscalibration.
* Per-session trigger rate and mean PIT are logged.

## v2_d4 (CI run 37510115091), spec real10_specs/v2_d4.json: recalibration gated by a test martingale

Gate at delta = 0.05 (g05), 0.01 (g01); recal step 0.05 unless noted. Pooled validation QoE:

| variant | as trained | x1.5 optimistic | x2 optimistic | x0.5 pessimistic |
|---|---|---|---|---|
| no recalibration (= v1) | 4.926 (8/10) | 4.726 (8/10) | 2.854 (4/10) | 2.823 (d2) |
| gated, delta 0.05 | **4.926 (8/10)** | **4.972 (9/10)** | 4.555 (7/10) | 2.808 |
| gated, delta 0.01 | 4.926 | | 4.342 | |
| gated, delta 0.05, step 0.1 | 4.926 | | **4.577 (8/10)** | |

**Trigger rates.**

| condition | sessions that triggered | mean PIT |
|---|---|---|
| as trained | **0 of 73** | 0.462 |
| x1.5 | 73 of 73 | 0.18 |
| x2 | 73 of 73 | 0.09 |
| x0.5 | 70 of 73 | 0.82 |

**Reading.**
* As trained, the gate never fires, so the controller is v1 exactly, on every window.
* When the forecaster is wrong, the gate fires and the recalibrated controller recovers:
  * x2: 4.56 vs 2.85;
  * x1.5: 4.97 vs 4.73, which is above v1 as trained.
* A pessimistic forecaster is detected but not repaired (2.81 vs 2.82). Low quantile levels move by
  only eta * tau per segment.

**One-client stream with the offsets carried across sessions.** The stall share is 0.83%, but stream
QoE is 2.47 under x2. The offsets of the lowest levels are pushed far down and come back at eta * tau
per segment. Offsets therefore restart with each session (recal_carry false, the default from now on);
the risk levels are still carried.

**Next (v2_d5): a real deployment shift instead of a scaled forecast.**
* A forecaster trained only on the 3G train recordings, played on all validation windows (4G and 5G
  are unseen network types).
* One trained only on 4G and 5G, played on 3G.
* Each is run with and without the gate.

## v2_d5 (CI run 37512109770), spec real10_specs/v2_d5.json: a real deployment shift

Forecasters trained with v1's recipe on a subset of the TRAIN recordings, played on all 73 validation
windows. Pooled validation QoE (scenarios above the best competitor):

| forecaster | no recalibration | gated (delta 0.05) | always on (0.05) | gate fired | mean PIT |
|---|---|---|---|---|---|
| all train (v1) | 4.926 (8/10) | 4.926 (8/10) | 4.632 (d2) | 0% | 0.46 |
| 3G only | 3.645 (5/10) | 3.633 (5/10) | 3.110 (4/10) | 1.4% | 0.53 |
| 4G and 5G only | 4.761 (9/10) | 4.761 (9/10) | 4.570 (8/10) | 19% | 0.43 |

One-client stream, offsets per session, levels carried, 2x optimistic forecast: stream QoE 4.79 with
the gate vs 4.38 without; stall share 2.6% vs 3.2%, both within the 4.55% bound.

**Reading.**
* A real network-type shift is not a bias in the mean.
  * The 3G-only forecaster is calibrated in the mean on 4G and 5G (PIT 0.53), so the gate rightly stays
    off. Its loss (3.6 vs 4.9) comes from being too uninformative on fast links, which no location
    correction fixes.
  * The 4G and 5G forecaster transfers to 3G well (4.76, 9/10). The gate fires in 19% of sessions,
    with no gain and no loss.
* Gated recalibration is therefore a safeguard against a biased model, not a QoE improvement. It is
  credited only with that (x1.5, x2, streams).
* The QoE lever is the forecaster itself. That is where v2_d6 goes:
  * five seeds;
  * a quantile-averaged five-seed ensemble;
  * smoother plans (max rung step 1).

FalcoN (2026-10-06): the ML must win significantly before the full multi-seed test; keep improving
until then. Gate added to the dev runs: each candidate alone, BH-corrected paired t-tests against all
7 competitors, pooled and per level.

## seeds 3, 4 and v2_d6 (CI run 37514479377), spec real10_specs/v2_d6.json: multi-seed gate

Forecaster seeds 3 and 4 were trained with v1's exact recipe (rc_s3.pt, rc_s4.pt). Gated recalibration
(delta 0.05). Pooled validation QoE and the significance gate: each variant alone, BH over its 28 paired
t-tests against the 7 competitors.

| variant | pooled QoE | scenarios won | better than all 7: pooled | easy (7 windows) | medium | hard |
|---|---|---|---|---|---|---|
| seed 0 | 4.926 | 8/10 | YES | no (4 of 7) | YES | YES |
| seed 1 | 4.896 | 8/10 | YES | no | YES | YES |
| seed 2 | 4.919 | 8/10 | YES | no | YES | YES |
| seed 3 | 4.924 | 8/10 | YES | no | YES | YES |
| seed 4 | 4.926 | 8/10 | YES | no | YES | YES |
| 5-seed quantile-averaged ensemble | 4.915 | 8/10 | YES | no | YES | YES |
| ensemble, max rung step 1 | 4.931 | 8/10 | YES | no | YES | YES |
| seed 0, max rung step 1 | 4.937 | 8/10 | YES | no | YES | YES |

**Gate result.**
* Every seed is significantly better than all 7 competitors pooled, on medium and on hard. The seeds
  agree within 0.03 QoE.
* Easy has 7 windows. For seed 0 the ties are dash.js throughput (+0.96, CI [+0.20, +1.77], p_adj
  0.07), BBA-0 (+1.12, [+0.31, +2.02], 0.06) and hls.js (+2.23, [+0.69, +4.01], 0.07). Every bootstrap
  interval is above zero, but 7 windows cannot clear the corrected threshold.

**Easy sessions, decomposed.**
* The ML starts at the lowest rung and climbs. Its utility is about 15.0 against 16 for a controller
  that sits at the top after a slow start, and its start-up is 0.2 s against 2.5 to 4.9 s.
* The smoothness cost of the climb (16 Mb/s over 50 segments, 0.32) is the same for any path from the
  bottom to the top.

The ensemble gives nothing over a single seed; max step 1 adds +0.01.

Under x2 the gate repairs every seed: seed 3 goes from 2.75 to 4.57 and seed 4 from 2.75 to 4.52.

## v2_d7 (CI run 37515678352), spec real10_specs/v2_d7.json: improving the forecaster

All variants are seed 0 with gated recalibration; they differ in how the forecaster is trained.
* "big": hidden 256, 24 epochs (v1: 128, 12).
* "onp": one round of on-policy data aggregation. The training bank also holds the situations the v1
  controller (rc_s0) visits, as in DAgger.

| forecaster | pooled QoE | easy | medium | hard | gate (pooled, medium, hard) |
|---|---|---|---|---|---|
| v1 recipe (rc_s0) | 4.926 | 14.409 | 9.969 | 1.098 | YES |
| on-policy data | 4.932 | 14.485 | 9.954 | 1.102 | YES |
| bigger, longer | 5.002 | 14.415 | 10.078 | 1.169 | YES |
| on-policy + bigger | **5.015** | 14.441 | 10.067 | **1.191** | YES |

Across seeds, v1's recipe spreads by 0.03 (d6). On-policy + bigger gains +0.09, mostly on hard and
medium. It is a single seed, so v2_d8 trains it with seeds 1 to 4 and tries a larger net (hidden 512,
40 epochs).

## v2_d8 (CI run 37521947636), spec real10_specs/v2_d8.json: the d7 recipe over seeds, and a larger net

"onpbig" is on-policy data aggregation plus hidden 256 and 24 epochs. "huge" is hidden 512 and 40 epochs
on the same data, seed 0. All rows use gated recalibration.

| forecaster | pooled QoE | easy | medium | hard | CVaR10 | gate (pooled, medium, hard) |
|---|---|---|---|---|---|---|
| onpbig seed 0 | 5.015 | 14.441 | 10.067 | 1.191 | -7.385 | YES |
| onpbig seed 1 | 5.020 | 14.488 | 10.120 | 1.168 | -7.556 | YES |
| onpbig seed 2 | 4.956 | 14.560 | 10.096 | 1.063 | -7.889 | YES |
| onpbig seed 3 | **5.028** | 14.485 | 10.105 | 1.188 | -7.462 | YES |
| onpbig seed 4 | 4.975 | 14.475 | 10.112 | 1.098 | -7.938 | YES |
| huge seed 0 | 5.005 | 14.462 | 10.140 | 1.138 | -7.657 | YES |
| best competitor (RobustMPC) | 3.517 | 12.916 | 7.884 | 0.017 | -8.470 | |

* The recipe holds over seeds: mean 4.999 (range 4.956 to 5.028), against 4.914 for the v1 recipe over
  its 5 seeds (d6). Every seed is significantly better than all 7 competitors pooled, on medium and on
  hard, and is above the best competitor in 8 of 10 scenarios.
* The larger net is not better than the same seed of onpbig (5.005 against 5.015). Capacity is no
  longer the limit, so development stops here.
* Easy stays underpowered: 7 windows, every interval above zero, losses at most 0.18 per session and
  only where dash.js sits at the top rung after a 2.5 to 3.7 s start.
* Under x2 forecast stress, gated recalibration lifts onpbig seed 0 from 2.612 to 4.320.

**Selection (PROTOCOL.md rule).** Every row above has a feasible CRC certificate (CRC keeps z0 = 14) and
the stream check of seed 0 holds every bound. The rule takes the highest pooled validation QoE, which is
onpbig seed 3 (5.028). The other four seeds of the same recipe are scored as robustness rows, so the
choice of seed is visible in the test.

**Deviation from PROTOCOL.md, stated openly.** The protocol fixed the forecaster to rc_s0. Development
showed that per-state allocation is inert (d1) and that the forecaster limits QoE (d7, d8), so the
forecaster was retrained on TRAIN windows only, with the v1 controller as an extra behaviour policy. No
validation or test window entered training. The v1 forecaster (rc_s0) is scored as an ablation.

## v2_d9 (CI), spec real10_specs/v2_d9.json: selection check, no new training

The rule's pick (onpbig seed 3) and seeds 1, 2 and 4 were replayed on validation with the stream check.
* Every per-session number reproduces d8 exactly (seed 3: 5.028, CVaR10 -7.462), so scoring is
  deterministic.
* Every global and per-cell stream bound holds for all four seeds.
* Every seed passes the significance gate pooled, on medium and on hard.

Seed 3 meets both criteria of the selection rule and is locked (RULE.md, lock.json).
