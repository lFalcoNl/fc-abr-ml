# sim15: the fastSwitch replacement rule and where each part comes from

Pinned build: dash.js 4.7.4 `dist/dash.all.debug.js` (npm tarball of W1's MANIFEST), cited as `dash.all.debug.js:LINE`.
W1 harness: claude/r14-w1 fcbc69f7 `realdash14/arms.js` (cited `arms.js:LINE`). Settings of the run: fastSwitchEnabled true (`:3933`),
stableBufferTime 12, bufferTimeAtTopQuality 30, abandonLoadTimeout 10000 (`:3898`), scheduling.defaultTimeout 500 (`:3976`).

## The rule as implemented (sim15.py `_simulate15`)

R1  **Who decides when.** One iteration = one media request. `ScheduleController.schedule()` (`:30370`) runs after every append
    (`startScheduleTimer(0)`, `:22663`) and, while the buffer is at its target, every 500 ms (`:30391`). If `_shouldBuffer()`
    (buffer level < target, `:30473-30481`; target 30 s at the top quality else 12 s, `_getGenericBufferTarget :30567`) it calls
    `abrController.checkPlaybackQuality` (`:30384`) once per request, because `checkPlaybackQuality` is re-armed to true after every media
    request (`:30430`). sim15: wait until buffer <= target (same as sim14's player_step cap), then consult.
R2  **Fast switch test** (`_prepareForFastQualitySwitch`, `:22745-22780`; entered from `prepareQualityChange :22673` when the ABR changed the
    quality and fastSwitchEnabled `:22692`): `time` = playback position; `safeBufferLevel = 1.5 x fragmentDuration` = 3 s (`:22748`);
    `request` = the executed request covering `time + 3` (`getRequests EXECUTED, time+safe, threshold 0`, `:22749-22754`; the latest
    executed request of that segment, `getRequestForTime :37734`). Replace iff `request.quality < new quality` AND `bufferLevel >= 3 s`
    AND `abandonmentState != ABANDON_LOAD` (`:22759`); otherwise `_prepareForDefaultQualitySwitch` (`:22782`: append after the buffer).
    sim15: `cov = floor((pos + 3)/2)`; replace iff `cov <= newest buffered segment`, `last_dl[cov] < q`, `buffer >= 3` (pos = buffered end - buffer).
R3  **Where the replacement starts and how far it goes.** `setExplicitBufferingTime(time + 3)` (`:22765-22766`, def `:23355`) and
    `setCheckPlaybackQuality(false)` (`:22767`). The next request is `getSegmentRequestForTime(bufferingTime)` (`:22578`), for the
    SegmentTemplate MPD `index = floor(time / duration)` (`:13676`) = floor((pos+3)/2). After each request `bufferingTime = start+duration`
    (`:22467`) and the following requests are the following segments, i.e. the replacement runs on through the old buffer (no new media
    is added, the buffer level stays about the same) until it reaches the buffer end and then continues with NEW media, all at the
    quality the ABR keeps returning. There is no "stop at the buffer end" logic: it is the normal sequential pointer. It is held back
    only by R1 (buffer must be below its target before each request). sim15: pointer `ptr`; replacement requests are real transfers on
    the trace (same `_deliver` physics, abandonment rule included for native arms), the buffer drains by the download time, no media is
    added; a replaced segment counts as played at the new rung iff its download completes before playback reaches the segment start.
R4  **The ABR is re-consulted during a replacement** for native dash.js arms (every request goes through R1, `:30384`), except the
    first replacement request (`setCheckPlaybackQuality(false)`: the consultation that caused the switch is that request's). A later
    up-switch restarts the replacement at the new playback position + 3 s (R2 again); a down/equal answer continues sequentially (default
    switch). For the W1 `svc:` arms (released_robustmpc, released_fugu, ml) the custom rule returns the answer cached for
    `k = number of distinct completed segments` (`arms.js:55-76`) and ignores re-downloads (`arms.js:50`: `completed[r.index]` guard), so
    these arms are consulted once per NEW segment, see only new-segment downloads, and keep the cached rung through the whole replacement;
    they never abandon a re-download (`arms.js` abandon rule returns when `st.completed[req.index]`). sim15: `native` vs `svc` family.
    No consultation past the last segment for svc arms (`arms.js:62`); native arms get one last check (`:30384` before the stream-end test
    `:22524-22533`), which may start a replacement of the tail.
R5  **In-flight request abort** (`fragmentModel.abortRequests`, `:22764`, `:37705`). The check runs between requests (R1), when no
    request is loading, so the abort is a no-op: 0 of 7,787 browser replacement episodes was preceded by an aborted request
    (server `hung_up`: 55 of 173,220 requests, all abandonments or session-end truncation). sim15 therefore wastes nothing here; the
    only wasted bytes are the re-downloaded segments themselves (counted in `redo_bytes`) and abandonment partials (physics v5, as sim14).
R6  **ABANDON_LOAD** (`:24393`, reset after 10 s `:24404`): `checkPlaybackQuality` refuses any quality INCREASE while the state is
    ABANDON_LOAD (`:24774`), and R2 refuses replacement. sim15 (`abandon_block`): after an abandonment an up-switch decision is
    overridden by the current rung for 10 s. Browser: 0 of 262 abandonments was followed by an up-switch within 10 s.
R7  Everything else is unchanged from sim14: physics v5 (stale bytes of an abandonment), per-arm fetch rules, K = 50 new segments,
    targets 12/30 s, first rung, scoring through score14 on the PLAYED (final) rungs and the stalls (a stall during a replacement ends with
    the next new segment and is charged to it). With `Opts(replace=False, abandon_block=False)` sim15 reproduces sim14 exactly
    (test_sim15.py: 50/50 rows identical, 5 arms x 10 rp9 windows; test_sim15_dj14.py for the dashjs14 port).

## Optional, measured but not in dash.js source (flags, default OFF)
* `overhead_s` 0.010: D1's per-request overhead (browser/sim fetch ratio 1.04, +13 ms). Changes little.
* `qc_delay_s` 0.36: in the W1 logs the gap between a request's predecessor completing and the request starting is a median 5 ms when the rung
  is unchanged and 0.36 s [p25 0.23-0.29, p75 0.47-0.49] when the rung changes, whether or not the init segment had been used before
  (so it is the SourceBuffer timestamp-offset / init append of `updateBufferTimestampOffset`, `:22760`, `:22783`, not an init download).
  sim14 has no such dead time (PARITY.md lists it as unmodelled). Reported as a separate column.
* `port`: native arms on `ladder14/dashjs.py` (v5 EWMA port, sim14 default) or `sim14/dashjs14.py` (4.7.4 source port; as round8/gate14
  run it, with its BOLA-pause/500 ms-polling hook, applied per request).

## Not modelled
init-segment requests (cached after first use, not logged by the server), DroppedFramesRule, MSE append latency, the 0.5 s buffer-metric
granularity, mid-segment partial overwrite when playback is inside a replaced segment (counted as not applied), `forceReplace` reasons
(22 of 170,016 browser decisions look like a replacement without an up-switch).

## v2 additions (panel items 1 and 2; all default OFF in sim15, ON in the cand15 screen via run15.SCREEN_OPTS_V2)
* `Opts.puffer_first_rung` (default 0 = historical): first request of released_* arms. The screen uses 2 (dash.js default rung, as the ML and the dash.js arms).
* `Opts.log` (default off): `session.sim15` gets `copies` (per index: every executed copy as (rung, arrival wall t)), `playhead` (breakpoints (wall t, media pos), slope 0 = stall, 1 = playing), `last_dl`, `play_t0`.
* `onscreen.py`: own pure implementation of the time-weighted copy-on-screen rule (cross-check). `w1_ref/onscreen_af6f45bc.py`: W1's shared module, byte-identical (sha256 in w1_ref/PIN.txt); the scorer (`score15.py`, `score_main.py`) calls W1's module. Equality of the two: cand15/test_screen_v2.py (3440 checks, run at the old pins before main's metrics changed).
* `score15.py`: modes at sim14's old pins (what the sim writes into the rows). `score_main.py` (+ `metrics_main/`, main 53b0c107 vendored byte-identical): re-scores stored rows with main's current metrics; cand15/rescore_main.py rewrites the rows (m = onscreen_tw, alt = deltas of last_download / strict_in_time).
