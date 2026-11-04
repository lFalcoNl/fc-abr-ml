# candidate15 decider interface (for W1's browser decider)

candidate15 wraps a built candidate14 `Candidate` (frozen sw15) and changes ONE thing: before the planner is called, `State.sizes_ahead_kbit[0]`
(the next segment's size at every rung) is increased per rung q by  `repl_scale * R(q) * [q triggers a replacement] + qc_s * thr_kbps * [q != last rung]`
(kbit).  Nothing else is changed: same planner, same networks, same `fetch_rule`/`stepwise_abandon`, same `first_rung()` / `decide_first()`.

## Calls (same as candidate14, plus k)

```python
import candidate15 as C15
cand = C15.build_frozen15("ml_s2", "cand15/frozen/<name>_variant.json", "cand15/frozen/r15_shared_<name>.json")   # refuses on any hash mismatch
cand.reset()                       # start of every session (clears the inner policy AND the wrapper's record)
r0 = cand.decide_first()           # k = 0, as before
rk = cand.decide(state, k)         # k = 1, 2, ...  once per NEW segment, exactly as candidate14 (k optional: counted from reset())
cand.fetch_rule / C15.CAND14.stepwise_abandon(cand.base)   # unchanged abandonment (bound to the inner policy, `cand.base`)
```

`state` is the candidate14 wire state (`state_from_json`).  Extra state the wrapper needs, all available to the decider:

| needed | where from | note |
|---|---|---|
| `k`, index of the segment being decided | decider's own counter (or omitted: counted from `reset()`) | must be the index of the NEW segment (replacement requests do not advance it) |
| `state.buffer_s` | media buffer in s at the consultation (the browser decider consults while the buffer is below the target) | the wrapper caps it at 12 s (30 s when the last rung is the top rung) because the simulator decides before its wait; a no-op in the browser |
| `state.last_rung` | rung that was actually REQUESTED/played for segment k-1 (after an abandonment refetch, not the rung the decider returned) | the wrapper stores it as the buffered rung of k-1 |
| `state.throughput_kbps` | last measured goodput (only if `qc_s > 0`) | |
| its own past decisions | recorded inside the wrapper (`policy.rungs`: rung of the latest request of every index 0..k-1) | replaced indices take the new rung after a decision that triggered a replacement |
| real segment sizes of indices 0..k-1 | `ladder14.SIZES_KBIT[rung][index % 76]` (the planner's own table, pinned by sha256 in the shared config) | for R(q) |

Playhead p = 2 k - min(buffer_s, target(last_rung)) (2-s segments).  A rung q triggers a replacement iff `q > last_rung`, `cov = floor((p+3)/2) <= k-1`,
`rungs[cov] < q` and `buffer_s >= 3` (dash.js `_prepareForFastQualitySwitch`; sim15/SOURCE.md R2).  R(q) = sum of the real sizes at q of indices cov..k-1.

If the played rung of k-1 is not above the rung before the decision although the decision was an up-switch (dash.js refused it: ABANDON_LOAD, 10 s after an
abandonment), the wrapper undoes the replaced indices at the next call.  `policy.log` holds per-decision diagnostics (p, cov, rb, replace, R, cap).

## Levers (variant json `levers`)
`repl_scale` in {0, 0.5, 1}; `repl_guard` in {null, 8, 12} (buffer_s below it: rungs that would trigger a replacement are not allowed; the chosen rung is capped
to `max(last_rung, rung buffered at cov)`); `qc_s` in {0, 0.36}.  `repl_scale=0, repl_guard=null, qc_s=0` passes the original state object: bit-identical to sw15.

## Freeze format
`python3 -I candidate15.py freeze NAME --repl-scale 1 --repl-guard 8 --qc-s 0.36 [--out DIR]` writes `NAME_variant.json` (levers + sha256 of the base sw15 variant and
shared files) and `r15_shared_NAME.json` (own sha256 over the canonical JSON, the variant file sha256, sha256 of candidate15.py and candidate14.py, the size-table
sha256, constants).  `build_frozen15` refuses on any mismatch.  Nothing is frozen by the screen; the engineer freezes with a LEDGER line.

## F1 / rcabr15 (exact h=0 fastSwitch burst inside the planner)
Levers (variant json): `f1` 1 turns it on; `qc_s` is then an exact DEAD TIME in the planner (default 0.36 in the F1 cells; no size augmentation); `credit` {0,1};
`floor_s` F in {1, 2} s with `tau` in {"P10eff", "P05eff"} (nominal capacity quantile read from `cand15/f1_config.json` `tau_cal`, calibrated by `calib_f1.py`; the value is
pinned in the frozen shared config); `switch_weight` overrides the planner's `cfg.switch_weight`; `f1_price` 0 = bookkeeping only (decisions = sw15).  `f1` excludes
`repl_scale`, `repl_guard`, `chance_eps` (no stacking).  Code: `cand15/rcabr15.py` (mixin installed on the built planner instance, nothing in abr_v2/sim14/sim15 touched) +
`ReplAwarePolicy._decide_f1`.
Extra decider inputs: none beyond the cost-scale wrapper, plus an OPTIONAL `abandoned` bool on `decide(state, k, abandoned)` (whether the previous segment's download was
abandoned; if omitted it is inferred as `last_rung < the rung returned` unless the mirror itself predicted a refused up-switch).  The ABANDON_LOAD mirror runs on the
decider's own clock T (per decision T += max(playhead advance, observed download time of k-1), playhead = 2k - min(buffer, target)); 10 s after the detecting decision
(0.9 of the way from the previous decision) up-switches are not priced as bursts and not blocked (dash.js refuses them).
`decide` p50/p99 on 25 slow windows (1 core, sim15 decide_s, includes build_state): sw15 11.5/23.2 ms, F1 cells ~15/27 ms (max 40 ms).

## L3 `up` and L4 `ab` (R14 W3, levers default off = bit-identical)
Variant json levers: `up_f` F_up in {6, 10} s (+ `up_w` w_up in {1, 2}, default 1) and `ab_ts` (thr_scale; divides the learned abandon threshold, > 1 fires earlier) / `ab_g` (buffer guard, s).
* `up` (cand15/rcabr15_up.py, `_up_ctx` in candidate15.py): for every up-switch rung q that triggers a fastSwitch replacement (F1.fs_replay), the full burst (dead time qc + the n_rep replacement
  requests of the real sizes + segment k, one RTT each) is run on the tau_cal P10eff capacity path (F1.Paths / F1Mixin._f1_row, the F1 floor's path).  safe(q) = start buffer - T_burst >= F_up + 0.15.
  For safe q only: (1) + w_up * sum of the VMAF utility credit (a_scale*(VMAF[q][j]-VMAF[E[j]][j]), F1's landing test on the same path) of the upgraded buffered segments is added to q's h=0 utility
  (additive per-rung bonus like `la`, not in the switch term); (2) the planner's chance filter is OR-ed with safe(q).  p_stall cap / max_dl_ratio filters stay.  Works on f1=0 (dead time 0.36 s) and f1=1 cells.
  Extra decider inputs: none (E[] record, buffer, last rung, the real size table, as F1).  Decision log gets up_safe / up_bonus / up_t_burst / up_b_start.
* `ab` (candidate15.Candidate15.fetch_rule / stepwise_abandon): the learned11 rule rebuilt on the same inner policy and trigger network with threshold = 0.24 * 1.5 / ab_ts and guard = ab_g
  (fire only if buffer_left < ab_g + remaining kbit / cautious rate).  The browser decider builds it with `cand.stepwise_abandon()` (= candidate14.stepwise_abandon when the lever is off).
Calibration of `ab`: cand15/calib_ab.py -> results/AB_CALIB.md (burned precheck rows, false-abandon / missed-stall table).
