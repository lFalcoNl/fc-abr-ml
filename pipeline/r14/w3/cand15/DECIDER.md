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
