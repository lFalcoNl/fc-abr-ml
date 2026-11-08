# R19 Fix B (browser first-frame latency) and the browser form of Fix A: code investigation only

Nothing here was run in a browser, and the R18 kit (`claude/r18-kit` 68a550b0) is unchanged. The one measurement used is a read-only pass over the
committed R18 browser event logs of slice 0 (`claude/r18-0`, `realdash14/runs/r18/r18_0.jsonl.logs.jsonl.gz`, 41 windows x 5 arms; the gz is truncated after
about 9.7 MB, the 41 windows that decode are all that was used).

## 1. What the page does (files: `realdash14/arms.js`, `player.html`, `session.py`, `decider14.py`)

* The served dash.js is **4.7.4** (`third_party/dashjs/MANIFEST.json`, tarball sha256 62a9c283...; `useDefaultABRRules` exists in it). The 5.2.1 sources vendored under
  `third_party/Dash-Industry-Forum/dash.js@a9a8542...` (tag v5.2.1) are a different version (e.g. `minThroughputSamplesThreshold` 6, no `useDefaultABRRules`) and are NOT what Chrome runs.
  The simulator port (`dashjs14.py`, minLengthToAverage 5, graceTimeThreshold 500, abandonMultiplier 1.8) matches 4.7.4. `player.html` / `arms.js` comments mix the two versions.
* The svc arms (ml, robustmpc, fugu) use `useDefaultABRRules:false` and one custom quality rule (`FcabrQualityRule.getMaxIndex`). Its `/decide` call is a **synchronous
  XMLHttpRequest** (`postSync`) because dash.js needs the answer at once. The chain is page -> `session.py` `ThreadingHTTPServer` (one lock) -> Unix socket -> `decider14.py`
  thread -> `answer()` -> controller -> reply.
* dash.js 4.7.4 asks the rule from `ScheduleController.schedule()` (a timer callback): `abrController.checkPlaybackQuality()` -> `abrRulesCollection.getMaxQuality()` -> our `getMaxIndex`.
  That runs right after segment 0 has loaded and been appended. So decision k=1 is a blocking call on Chrome's main thread inside the window between "segment 0 loaded" and "first frame".
* `first_frame` is logged inside the `requestVideoFrameCallback` callback with `performance.now()` (`player.html` `ffc` -> `ev("first_frame")`); that callback also runs on the main thread.
  `harness14.run_session` and the report take startup = `first_frame` - `play_request`.

## 2. Evidence (R18 browser logs, slice 0, 41 windows)

| arm | median (first_frame - segment 0 loaded) | median `/decide` k=1 (ms, from `extra.decisions`) | median `/decide` k=3..6 | fit: delay = a x decide(k=1) + b |
|---|---|---|---|---|
| dashjs_throughput / dashjs_bola | 11.2 / 11.3 ms | (no service) | | |
| ml | 34.4 ms | 28.5 | 21.5 to 30.6 (k=2..6) | 1.05 x + 5.9 ms, r = 0.99 |
| robustmpc | 190.5 ms | 183.2 | 5.8 to 6.1 | 1.04 x - 0.3 ms, r = 0.99 |
| fugu | 221.8 ms | 210.1 | 8.7 to 17.8 (k=3..5) | 1.01 x + 3.5 ms, r = 1.00 |

* The extra delay is the synchronous k=1 `/decide` round trip, one for one.
* ML: k=1 (28.5 ms) is not a cold start; the controller costs about 25 ms at every decision. The delay can only be cut by taking the call out of the pre-first-frame window, or by a faster planner.
* RobustMPC and Fugu: k=1 costs 183 / 210 ms against 6 / 9 ms from k=3, so their first real call pays a one-off initialisation (C++ shim / model first use). That is a harness warm-up
  effect, not an algorithm property. It makes the comparators look slower at startup in the browser and so flatters ML on startup against them. (Reported, not changed here: any change
  to a comparator belongs in a new pre-registration.)

Cannot be settled from the code or the logs (needs the smoke test, section 5): whether the frame is actually presented late (the video pipeline needs main-thread tasks for `updateend` /
`playing`) or only the callback that logs it (Chrome presents frames from the compositor; the `requestVideoFrameCallback` callback is the part that waits for the blocked main thread).
The callback's `metadata.presentationTime` / `expectedDisplayTime` is not logged today.

## 3. Proposed fixes for the ML arm (smallest first; none touches the algorithm or its inputs)

* **B0 (measurement only, recommended first).** In `ffc`, also record `md.presentationTime`, `md.expectedDisplayTime`, `md.mediaTime`, and wrap `postSync` with `performance.now()`
  before/after (`ctl.extra.sync_ms`). If `presentationTime` of the first frame is about 11 ms after segment 0 for the ML arm too, the 23 ms is a logging artifact and the first-frame
  event should be taken from the presented-frame time for every arm. That one definition change applies to all arms alike, so it is a metric correction (needs a note in the
  pre-registration, not an ML change).
* **B1 (take the blocking call out of the pre-first-frame window).** Hold dash.js's next-segment scheduling until the first frame is presented, then let the existing synchronous
  `/decide` k=1 run. Mechanism: dash.js never asks the rule for segment 0 (no k=0 decision appears in any of the 41 logs), so capture the controller from the ML `AbandonRule`, which is called on the progress
  events of segment 0 with a rules context: `rc.getStreamProcessor().getScheduleController()`; on `FRAGMENT_LOADING_COMPLETED` of index 0 call `clearScheduleTimer()`, and restart it (`startScheduleTimer(0)`) from the
  `requestVideoFrameCallback` callback of the first frame (with a 200 ms safety timer). The decision still uses the same inputs (`buffer_s` read when the rule runs, `playing`),
  so decisions equal the base's; segment 1's request leaves about 10 ms later than now, which is irrelevant at a 2 s buffer. Risk: it relies on dash.js internals
  (`getStreamProcessor().getScheduleController()` are public methods of the 4.7.4 context objects but not documented), so it needs the smoke test; fall back to B0 if it misbehaves.
* **B2 (overlap, partial).** Start `/decide` k=1 with `fetch` at `FRAGMENT_LOADING_COMPLETED` of index 0 and let the rule use the answer if it has arrived (sync XHR otherwise).
  It saves only the time between load-complete and the rule call (about the 11 ms dash.js baseline) and it changes the `buffer_s` the service sees unless the page passes the value the
  rule would read, so it is the weakest option. Not recommended.
* **B3 (comparators, for fairness, not for ML).** Warm up the robustmpc/fugu sessions with a dummy decision at session creation (`decider14.py` `handle()`), so that k=1 is not 183-210 ms.

Recommendation: B0 in the next browser smoke test together with B1 behind a flag; keep B2 out.

## 4. Fix A in the browser: dash.js's own AbandonRequestsRule for segment 0 only

Today the ML arm is `useDefaultABRRules:false` plus its own `FcabrAbandonRule`, which returns "no opinion" for segment 0 (`st.check[0]` is false: `BrowserSession.checking` is
`rung > 0 and playing`, and segment 0 is requested before playback). To apply dash.js's rule on segment 0 and nothing else:

```js
// in installRules, ML arm only, next to AbandonRule
const factory = dashjs.FactoryMaker;
const ARR = factory.getClassFactoryByName("AbandonRequestsRule");            // 4.7.4 registers it by __dashjs_factory_name
const dashAbandon = ARR(this_context).create({
  dashMetrics: player.getDashMetrics(),
  mediaPlayerModel: factory.getSingletonFactoryByName("MediaPlayerModel")(this_context).getInstance(),
  settings: factory.getSingletonFactoryByName("Settings")(this_context).getInstance()   // same player context as the custom rules
});
// inside AbandonRule.shouldAbandon(rc), before the ML logic:
const req = rc.getCurrentRequest();
if (req && req.index === 0) return dashAbandon.shouldAbandon(rc);                // dash.js's own decision (grace 500 ms, multiplier 1.8, 5 samples, safety 0.9)
```

* Same parameters as the simulator arm because they are dash.js 4.7.4's defaults (`abrRulesParameters.abandonRequestsRule`: minLengthToAverage 5, graceTimeThreshold 500, abandonMultiplier 1.8;
  `bandwidthSafetyFactor` 0.9; buffer must be <= `stableBufferTime` 12 s, it is 0 at start). The rule picks the refetch quality itself (`getQualityForBitrate(measured x 0.9)`, rung 0 in every
  slow window of R18), and dash.js's AbrController aborts, switches and enters its ABANDON_LOAD state exactly as for the dash.js arms.
* Nothing else changes: later segments keep the ML rule (`st.check[k]` false -> "never" in R15 / `AbandonRule` unchanged). The service needs no change: `FRAGMENT_LOADING_ABANDONED` already sets
  `st.abandoned[0]`, and the k=1 `/decide` carries `last.abandoned`, `fetch_s` (first request to end) and `final_s` (refetch alone) that `BrowserSession.record` takes.
* The factory lookups are the part to verify in the smoke test; the fallback is a JS port of the same 25 lines (it mirrors `dashjs14.make_abandon_rule` and fcabr `startup_abandon.py`) driven by `req.bytesLoaded` / `req.firstByteDate` per progress event.
* Alternatives rejected: `useDefaultABRRules:true` + `additionalAbrRules.abandonRequestsRule` (also switches BOLA/Throughput back on and abandons every segment).
* Interplay with B1: none (abandonment happens during the segment-0 download, B1 acts after it).
* Known simulator/browser asymmetry that R19a keeps: the fcabr controller's ABANDON_LOAD mirror (`_update_lock`) has no previous decision at k=1, so it does not know that segment 0 was abandoned
  (dash.js and sim15 both refuse up-switches for 10 s afterwards). See SIMCHECK_R19a.md for whether this matters.
