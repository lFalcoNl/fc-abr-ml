# fcabr: forecast-calibrated, abandonment-aware ABR for dash.js

`fcabr` is the clean implementation of the ML candidate. The experimental source is W3's stack on `claude/r14-w3`:
`cand15/candidate15.py` + `search15/srch15.py` + `oracle15/sim_b.py` + `recal15/rq.py`.

## The frozen R15 candidate

**`srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`** (N3c-B3), frozen on
`claude/r14-w6` b183fbfd (manifest `fcabr/frozen/<config>.json`, tree_sha256 `b92fedba...`; freeze line main 3bf9ee73;
weights published ba7aae4c). It is the R14 pick (scenario search over the calibrated P05/P20/P50 forecast, never
abandon, continuation jumps of 2, planning to segment 76) with:

- the R15-0 forecaster `r150` and its own out-of-fold level-bin map;
- N3: per decision, fastSwitch on or off for the request (`planner.fast_switch_action`; the browser applies
  `DeciderSession.fast_switch`);
- N3c/N8: a switch cost of 9.7 VMAF points per dB of |dSSIM| on the first step and on every continuation switch
  (`planner.switch_cost_per_db`, `switch_cost_in_rollout`);
- N3c-B/B2: prices per re-downloaded kbit (0.000529) and per downloaded kbit (0.000126) along each rollout
  (`objective.redownload_price_per_kbit`, `total_kbit_price`);
- the vectorised search engine (`planner.engine = batch`; same decisions as the scalar engine).

Evidence: SEL Stage 2-D 1200/1200 sessions identical to W3's rows; browser parity 0 mismatches (3420 decisions);
latency p99 25.3 ms idle, 29.5 ms with 4 lanes on 4 cores. `python3 -I tools/freeze.py <config> --check` verifies a
checkout; `tools/fresh_clone_check.sh` runs the freeze check, lint and tests on a fresh clone. Do not change the
frozen tree without a DECISIONS entry.

Only the frozen configuration's weights are in git. The other configurations below (g8c and f100 forecasters, the
N1' trajectory pool) need `tools/export_models.py` from the experimental stack; their tests skip without them.

## Earlier configurations

| config | W3 variant | status |
|---|---|---|
| `srch_abm_rqbins1_never_j2_k76_f100` (`DEFAULT_CONFIG`) | the R14 pick with the clean forecaster f100 | R14 pick (code default) |
| `srch_abm_rqbins1_never_j2_k76` | the round-1 pick, planning to the end of the 76-segment video (W3 `R15_PLAN_K=76`, DECISIONS 10:35Z) | superseded (g8c, retired) |
| `srch_abm_rqbins1_never_j2` | `..._abm_rqbins1_abrnever_j2` (W3 round-1 pick: V3 + E1 never + E2 jump 2; `7fcbb652`) | fix 2 (planning horizon 50 segments) |
| `srch_abm_rqbins1` | `srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1` (W3 accepted V3, `d4c60121`) | fix 1 |
| `srch_abm` | `srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm` (`fc07509a`) | previous base (W4b-copied regime flag) |
| `srch_abm_rqall` | `..._abm_rqall` | V3 alternative, not accepted (sample-checked only) |

Every decision is bit-identical to that stack. So is every simulator session and every screen row (see
[Equivalence](#equivalence)). It is self-contained: Python 3.13, numpy, scipy and torch (CPU), with no imports from
the experimental tree. Data and weights ship as JSON/npz with pinned sha256.

```
fcabr/
  state.py       what the player observes: Download, Observation, History
  forecaster.py  session features, quantile network, calibration (level map), regime label
  ttp.py         transmission time along a capacity path (CapacityPath, deliver, transfer_time)
  abandon.py     learned abandonment rule (trigger network + guards), refetch rung; whole-download and stepwise forms
  player_model.py     dash.js 4.7.4 player model: buffer targets, ABANDON_LOAD lock, fastSwitch replacement, 0.36-s dead time
  risk.py        scenarios from the calibrated forecast and aggregation of their values (RISK_MODELS)
  planner.py     receding-horizon search, terminal value, pick
  controller.py  Controller: reset / first_rung / decide(Observation) / abandon.{fetch,start,check}
  frozen.py      freeze manifests (code, config, data, models); refuses the retired g8c forecaster
  adapters.py    SimPolicy (sim15 Policy + fetch rule), BrowserSession (/decide, /progress)
  config.py      one frozen Config (dataclasses), JSON with content sha256 and pinned file hashes
  configs/srch_abm.json   the candidate's configuration
  data/          media.json (R14 encode: sizes, per-segment VMAF), calibration_<forecaster>_<mode>.json (level maps)
  models/        forecaster_<tag>_s{0..4}.npz, trigger_s{0..4}.npz, PROVENANCE.json (source checkpoint hashes)
tools/           export_models.py (checkpoint -> npz), make_config.py (writes configs/srch_abm.json)
tests/           test_units.py, test_equivalence.py, equivalence/ (full SEL and browser parity runs + results)
```

## Use

```python
from fcabr import Controller, Download, Observation

ctl = Controller.build(seed=2)          # configs/srch_abm_rqbins1.json; refuses if any pinned hash differs
ctl.reset()
r0 = ctl.first_rung()                   # segment 0
r1 = ctl.decide(Observation(k=1, buffer_s=2.0, playing=True, last_rung=r0,
                            last=Download(size_kbit=1435.0, time_s=0.31, rtt_ms=60.0, goodput_kbps=5721.5)))
# download of segment 1 in flight (browser): one check per second
ctl.abandon.start(r1, ctl.media.size_row(1), 2.0, buffer_s=2.0, playing=True)
abandon = ctl.abandon.check(1.0, got_kbit=400.0, rtt_s=0.06)   # True -> re-request at ctl.abandon.refetch_rung
```

The simulator uses `adapters.SimPolicy(ctl)`, which is a sim15 policy plus `fetch_rule`. The browser decider uses
`adapters.BrowserSession(ctl)`, which mirrors W1's `MeasuredSession` bookkeeping for the `/decide` and `/progress`
calls. Both call the same `Controller`.

## Algorithm

The controller makes one decision per new segment `k >= 1`. Segment 0 is requested at rung 2.

1. **Record (controller).** Rebuild the player's state from the controller's own decisions and the observation:
   - `rungs[i]` is the rung of the latest request of each buffered segment. Segment `k-1` takes the delivered rung.
     When a decision triggers a fastSwitch, the segments it re-requests take the new rung.
   - The **ABANDON_LOAD mirror** is a clock. Between two decisions it advances by `max(playhead advance, last
     download time)`.
   - An abandonment is inferred when the delivered rung is below the chosen one, unless the mirror itself
     predicted that dash.js would refuse the increase.
   - After an abandonment, increases are refused for 10 s, counted from 0.9 of the way between the two decisions.
2. **Forecast (forecaster).**
   - Inputs: the last 8 transfer goodputs relative to the session level (the median of the last 8), their sizes,
     RTTs and 7 session statistics. Together these are the 28 session features.
   - A 28-256-256-180 ReLU network outputs the 15 quantiles (`TAUS`) of `log(mean capacity over g / level)` for
     `g` in {1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48} s.
   - **Calibration** applies a per-horizon PIT level map, fitted on held-out decisions (W3 recal15). The map is
     chosen per decision:
     - `level_bins` (default): by the tercile of the forecaster's own capacity level (thresholds 6189 / 42477 kb/s,
       fitted on the calibration decisions and stored with the maps, `data/calibration_g8c_bins.json`);
     - `all`: a single map;
     - `regime` (srch_abm only): by the online label "slow" when the minimum 4-download mean goodput is below
       1500 kb/s or the median is below 6000 kb/s, else "normal".
3. **Scenarios (planner).** The calibrated P05, P20 and P50 rows each give a cumulative-capacity curve. Each curve
   becomes a 128-s per-second capacity path (floor 1 kb/s) with the last RTT.
4. **Rollout model (rollout).** On each path, dash.js 4.7.4 is simulated request by request:
   - wait until the next segment fits under the 12/30-s target;
   - ABANDON_LOAD refuses increases;
   - fastSwitch re-requests buffered segments past the 3-s safe distance that were fetched lower; a replacement
     that lands before playback counts on screen;
   - each rung change adds 0.36 s of dead time;
   - new segments are fetched under the controller's **own abandonment rule** (the "abm" in srch_abm). An abandoned
     request costs half the link queue in stale bytes, and the refetch needs two RTTs. With `abandon.rule = "never"`
     (default) every request completes, in the model as in the player.
5. **Search (planner).** For every first rung, deliver the segment, then continue greedily for 6 more segments
   (beam 1) with hold or a change of at most `jump` rungs (`jump` = 2 by default, 1 in srch_abm and rqbins1). The objective is

   `J = sum VMAF shown of the unplayed segments - 40 x (stall + startup s) + 2 x min(end buffer, 20 s)`.

   The terminal term is dropped at the end of the video. Combine the scenarios with weights 0.5/0.3/0.2 and play the
   first rung with the highest value (ties go to the lower rung).
6. **Abandonment (abandon).** The default configuration never abandons (`rule = "never"`: W3 found that the learned
   rule's rung-0 refetch plus the 10-s ABANDON_LOAD lock cost more VMAF than the stalls it avoids; AUDIT_ML_DEEP R1).
   In the browser the rule is still consulted every second and answers "continue", so dash.js's own
   AbandonRequestsRule never takes over. The `learned` rule (srch_abm, rqbins1): while a segment above rung 0
   downloads during playback, the rule checks once per
   second. It re-requests the segment at rung 0 when abandoning is worth it (what is left, minus the queued bytes,
   exceeds the rung-0 size plus 2 RTTs) and either:
   - the steady-rate test fires: the rate is steady within 20 % and finishing would stall longer than refetching; or
   - the trigger network (47 inputs: progress, per-second rates, session features; threshold = per-seed value x 1.5)
     fires.

   `fetch` (whole download on a path) and `start`/`check` (browser, step by step) are the same rule. The tests check
   that they fire at the same second.

## Mapping to the paper (paper_uk/stattia_fcabr_uk.md)

| Paper | fcabr |
|---|---|
| §2 "Abandonment rule": trigger network, threshold, stable-rate test | `abandon.py` (`AbandonRule._holds`, `TriggerNet`) |
| §3 "Cost of abandonment" (physics v5: stale queue, two RTTs) | `rollout.with_abandon_cost`, `rollout.link_queue_kbit` |
| §3 "Uneven progress": threshold x 1.5 (r11c) | `AbandonConfig.threshold_scale` |
| §2 "Planner" | `planner.py` + `player_model.py`. **The paper still describes the r11c DP planner** (TTP mixture, stall classifier, chance constraint). srch_abm replaces it with the scenario search over the calibrated forecast, so the text must change if srch_abm is frozen. |
| TTP [6], stall classifier | **Not used by srch_abm.** The candidate loads both networks but no decision reads them, so fcabr does not ship them. `ttp.py` is the transfer-time model along scenario paths. |
| §4 environments (simulator, browser) | `adapters.SimPolicy`, `adapters.BrowserSession` |

## Disclosures

- **Forecaster pairing.** Each forecaster's weights carry a tag (`g8c`, `f100`), and so does each calibration map
  (`forecaster_tag`, written by `tools/export_models.py`). `load_config` and the `Forecaster` refuse a config that pairs
  weights with another forecaster's map. `fcabr.frozen.write` refuses to freeze the retired `g8c` forecaster
  (AUDIT_ML_R3 B1/D3). The shipping configuration is therefore `srch_abm_rqbins1_never_j2_k76_f100`, once W3 publishes
  f100 and its map. Every g8c configuration remains a development reference only.

- **Regime label.** The `regime` calibration mode inherits srch_abm's "slow" flag. Its thresholds (1500 / 6000 kb/s
  on the measured goodputs) were copied from the W4b slow-window definition (AUDIT_ML_DEEP §3.3). It is used only by
  the historical `srch_abm` configuration, where fcabr keeps it as explicit config values (`forecast.regime_slow_*`)
  to reproduce srch_abm exactly. The default `srch_abm_rqbins1` does not use it: its bins come from the
  calibration data.
- **One decision per segment, downward only by abandonment.** As in W1's `svc:` arms, replacements are never
  abandoned and are not decision points.
- Every constant lives in the configuration. Each config file records its own sha256; the frozen manifest
  (`fcabr/frozen/<config>.json`) pins the code, config, data and models together.
  Nothing reads a global or an environment variable.

## Equivalence

| config | SEL sessions identical (1200 windows x seeds 0-4) | decisions compared | browser parity mismatches |
|---|---|---|---|
| `srch_abm_rqbins1_never_j2` vs W3 `cfc7816b` (browser: `7fcbb652`) | 6000 / 6000 (no abandons by design) | 294 000 | 0 (3250 /decide, 2439 /progress, 0 abandons) |
| `srch_abm_rqbins1` vs W3 `d4c60121` | 6000 / 6000 (583 with abandons) | 294 000 | 0 (3250 /decide, 2167 /progress, 18 abandons) |
| `srch_abm` vs W3 `fc07509a` | 6000 / 6000 (607 with abandons) | 294 000 | 0 (3250 /decide, 2198 /progress, 17 abandons) |

Results: `tests/equivalence/results/` (srch_abm) and `tests/equivalence/results/<config>/`. Select the pair with
`FCABR_VARIANT`, `FCABR_VARIANTS_FILE` (W3 `cand15/` file) and `FCABR_CONFIG`.

Run from this directory with `LADDER14_BASE` (`claude/r14-fable`), `FCABR_W3` (a `claude/r14-w3` checkout) and
`R15_SELNPZ` (`sel_windows.npz` of `r14-w3-data2`):

- `tests/equivalence/run_sel.py --shard K/N`, then `--summary`. This runs all 1200 SEL windows x seeds 0-4 through
  both stacks in the same sim15 world (screen options v2: replacement, ABANDON_LOAD, qc 0.36, dashjs14 port). It
  compares every decision (rung and J per scenario and rung), every Session field and the full screen row.
  Result: `tests/equivalence/results/SEL_SUMMARY.json`.
- `tests/equivalence/browser_parity.py`. This sends the same `/decide` and `/progress` calls to W1's
  `MeasuredSession` around Candidate15 and to `BrowserSession`. It covers W1's five synthetic outage traces x 5
  seeds plus SEL windows. Result: `tests/equivalence/results/BROWSER_PARITY.json`.
- `python3 -m pytest` runs the unit tests and a small equivalence sample. The sample is skipped without the stack;
  the recorded summaries are always checked.

Lint: `ruff check .` and `black --check .` (line length 120).
