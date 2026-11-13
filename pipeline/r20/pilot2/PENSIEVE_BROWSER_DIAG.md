# Pensieve in the browser vs the simulator: is the browser arm crippled? (R20 pilot 2 diagnosis)

Written 2026-11-13. Inputs: pilot 2 rows `claude/r20p2-0..18` (300 Pensieve sessions, 16,961 logged decisions), kit `claude/r20-kit`
24baf898 (`realdash14/decider14.py` PensieveSession, `realplayer13/{control,decider}.py`, `realdash14/arms.js`), simulator arm
`cand20/tree/pipeline/r14/pensieve20` (sim15, `run15.SCREEN_OPTS_V2`, the setting of `runs/pensieve_{A,B}`), training env
`r20_work/pensieve/code/train_r19.py`. Development data only (R19 windows, already used). Scripts and outputs: `pilot2/pensieve_diag/`.

## Verdict: no port defect. Nothing to fix, so no fix branch.

On identical inputs the browser adapter and the simulator arm build the same 6x8 state and pick the same rung: 0 differences in
31,661 decisions, and the largest state difference is 0.0. The browser's extra time at rung 0 comes from the browser's real network
timing: (1) the first segment downloads more slowly in the browser, which is true for every arm; (2) at rung 0, throughput readings
above about 1 Mbps are rarer in the browser. The 3 Pensieve timeouts are large requests (rung 5 or 7) that never finished on a link
that had dropped to 50-650 kbps. The same thing happened to Fugu and to the ML arm in the same windows.

## 1. Same code, same inputs (the port check)

The browser and the simulator use the same Pensieve code. `pipeline/r14/pensieve20/pensieve20.py` and `run_pensieve.py` are
byte-identical on the kit branch and in the cand20 tree (sha256 669d7abf... and b7316d25...). The only possible difference is the
`State` handed to `PensievePolicy.decide`. Item by item:

| state row | simulator (sim15 svc arm = training env) | browser (arms.js -> decider.answer -> MeasuredSession.record -> build_state v4) | same? |
|---|---|---|---|
| 0 last bitrate / max | `ps.last_rung` = rung of the last NEW segment. Replacement requests come before the new segment at the cached rung, so the next decision always follows a new segment: checked in 14,700/14,700 decisions | `last.rung` = `st.done[k-1].rung`. The `completed[]` guard excludes replacement downloads | yes |
| 1 buffer / 10 | buffer right after the last download completes (before the idle wait) | `bufLen()` when dash.js asks, i.e. after the idle wait (<= 12 s / 30 s target) | definition differs by the idle wait (see 1b); effect 0.07 % |
| 2 throughput = bytes / download ms / 1000 | `size_history_kbit[-1] * 125 / (dl_s*1000) / 1000`, with dl_s = RTT + transfer (request -> last byte) | same formula. `fetch_s` = request start -> last byte (TTFB included); svc arms are never abandoned, so fetch_s = final_s. Bytes = `bytesLoaded`, equal to `media_spec.sizes_bytes[rung][k-1]` in 16,961/16,961 decisions | yes |
| 3 download s / 10 | dl_s (RTT included) | fetch_s (TTFB included) | yes |
| 4 next chunk sizes (MB) | `sizes[r][k % 76]`, segment index k = number of new segments done | same code; row 4 equals `sizes_bytes[:,k]/1e6` in 16,961/16,961 decisions; the delivered rung of segment k equals the decided rung in 16,661/16,661 | yes |
| 5 chunks left | `min(50-k,50)/50` | same (goes negative after k=50, because browser sessions have 51-65 decisions) | the released graph never reads row 5 (its 6th branch reads row 4, last column), so this cannot affect any decision |
| first rung / RNG | rung 2 at segment 0; RandomState(42) per session | dash.js start rung 2 (row `first_rung` 2); a new PensieveSession per session, so RandomState(42); warm-up does not touch the RNG | yes |

**Replay through both code paths** (`pensieve_diag/both_paths.py`, `both_paths.json`). Path A is the real kit adapter:
`decider14.make_session("pensieve")` plus `decider.answer()` fed the /decide JSON bodies that arms.js sends. Path B is the simulator's
bookkeeping: a `PlayerState` updated the way `sim15._simulate15` updates it for a new segment, then `build_state(v4)` and
`PensievePolicy.decide`.

| input set | sessions | decisions | A vs logged rung | B vs logged rung | A vs B rung | max abs(state A - state B) |
|---|---|---|---|---|---|---|
| browser's logged inputs (pilot 2) | 300 | 16,961 | 0 | 0 | 0 | 0.0 |
| simulator's inputs (sim15 dump, same 300 windows) | 300 | 14,700 | 0 | 0 | 0 | 0.0 (also 0.0 against the sim15 dumped states) |

The sim15 dump reproduces the committed simulator rows `runs/pensieve_{A,B}` (first-copy rungs equal in 300/300 windows).

**1b. Buffer timing.** The buffer at decision time differs on purpose. The training env and sim15 return the buffer before the idle
wait. dash.js asks the rule when it schedules the request, i.e. after the wait. Median gap +0.53 s, 90th percentile +1.6 s (from
segment_loaded buffer + 2 s, 283 sessions with logs). Adding the gap back to every browser decision (same RNG draw) changes 12 of
16,117 decisions (0.07 %). Leaving rung 0 becomes slightly rarer, not more common (49 leaves become 43). So this difference does not
explain the gap. The browser forces it (dash.js decides when it asks), and it applies the same way to every svc arm.

## 2. What actually differs: the network inputs

Measured on the same 300 windows, using the same measure (decision rungs, k = 1..49):

| | browser | simulator |
|---|---|---|
| rung-0 share, all 300 windows | 38.6 % | 25.3 % |
| slow (225) | 49.8 % | 33.7 % |
| normal (75) | 5.5 % | 0.1 % |

The "about 13 %" in PILOT2_RESULT came from a different measure (first copies over the full simulator half), so the like-for-like gap
is 13 points, not 23.

**(a) The first decision drives 77 % of the gap.** At k = 1 both setups have just played segment 0 at rung 2: same bytes, buffer 2.0,
same RNG draw. The states differ only in rows 2 and 3, the throughput and download time of segment 0:

- Segment-0 fetch time: browser median 0.763 s vs simulator 0.481 s (median ratio 1.56). TTFB/RTT is 1.13, but the transfer phase
  takes 1.78x as long. This is slow start on a fresh connection, which the simulator's download model (RTT + size/capacity) leaves out.
- This is not specific to Pensieve. The ML arm's segment-0 fetch in the same windows is identical (median ratio 1.000, r = 0.99995).
  It is also behind the start-up ratio of 1.62 for Pensieve vs 1.63 for R19n.
- Swapping in the other setup's segment-0 download time reproduces the other setup's k = 1 rung in 300/300 windows, in both directions.
- Pensieve's k = 1 rule follows from its zero-initialised history plus one throughput sample. Segment-0 throughput below 1.2 Mbps
  gives rung 0 in 110/110 cases; 1.2-1.5 Mbps gives rung 0 in 56 %; 1.5 Mbps or more gives rung 0 in 0/156. Browser segment-0
  throughput: median 1,580 kbps vs 2,506 kbps in the simulator (ratio 0.64). So k = 1 lands on rung 0 in 43 % of browser sessions vs
  29 % in the simulator (slow windows: 54 % vs 37 %).
- Rung 0 is almost absorbing for this policy in both setups: P(stay at 0) is 0.992 in the browser and 0.980 in the simulator. Rung-0
  segments are about 36 KB, so their download time is mostly latency and they read as about 430-460 kbps whatever the capacity.

Paired decomposition (slow, 225 windows; rung-0 share browser / simulator):

| k=1 rung 0 in browser / in simulator | n | browser | simulator | share of the 16.1-pt gap |
|---|---|---|---|---|
| no / no | 102 | 5.0 % | 4.8 % | ~0 |
| yes / no | 39 | 82.6 % | 10.8 % | 77 % |
| yes / yes | 82 | 89.6 % | 80.1 % | 22 % |
| no / yes | 2 | 38.8 % | 42.9 % | ~0 |

When both setups start above rung 0, Pensieve's time at rung 0 is the same (5.0 % vs 4.8 %).

**(b) Leaving rung 0 is rarer in the browser (the remaining 22 %).** The leave rule is identical in both setups. P(leave | rung-0
throughput sample) per bin: < 600 kbps 0.000 / 0.001; 600-800 kbps 0.007 / 0.009; 800-1000 kbps 0.022 / 0.031; >= 1 Mbps 0.293 /
0.292. What differs is how often a rung-0 sample exceeds 1 Mbps: 2.0 % of samples in the browser vs 6.0 % in the simulator. In paired
windows, the browser's 90th-percentile rung-0 throughput is 0.92x the simulator's. A rung-0 fetch takes about 3 TTFBs in the
browser, versus RTT + size/capacity in the simulator.

**VMAF −7.7 and QoE −455** follow from (a) and (b): more rung 0 and less rung 7 (30.6 % vs 35.2 % of decisions). Fewer stalls in the
browser (any_stall 0.33 vs 0.40) are the other side of the same thing: more time at rung 0 means fewer high-rung requests that run
into a capacity drop.

## 3. The 3 timeouts (w578 r0, w278 r0, w3616 r0; "did not finish in 1100 s")

Rows keep no player logs for arms that errored, so the exact hang cannot be traced. The decision logs show the same pattern in all
three sessions. Decisions stop after k = 22, 4 and 15, right after Pensieve requested a large segment (rung 7, rung 5, rung 7) on a
link that had dropped to about 650, 50-100 and 170-340 kbps. That request did not complete in the remaining ~1000 s, although at
those rates it should take about 20-100 s. Other arms show the same pattern:

- w578: Fugu also timed out in the same session.
- w3616: ML (R19n) timed out in rep 1.
- w278: segment 0 took 81 s for every arm (start-up 82 s for ml/r20).

The simulator agrees that these are Pensieve's worst windows: it holds rung 7 through the capacity drop with 51-73 s of stall (the
simulator caps a download at 600 s and has no transport-level hangs). Pensieve's high-rung choices on a weak link are its trained
policy. In w278 at k = 4 it chose rung 5 with P = 0.976, with an out-of-distribution 8.1 (81 s / 10) in its download-time history,
and in w3616 it chose rung 7 with P = 1.0 at a 2.1 s buffer. The non-completion itself is browser/emulated-link behaviour that also
hits other arms without abandonment (Fugu) and the ML arm.

## 4. What this means for the reviewer question

- The browser arm is the released Pensieve network and decision rule. Its weights are hash-checked (8c4672d4...) and its state is
  built exactly as in the simulator and the training environment. On identical inputs there are 0 disagreements and the state
  difference is 0.0.
- Pensieve loses more in the browser than the ML arm does because it is fragile, not because the port is broken. It decides from
  single last-chunk throughput samples. Its first decision depends on one throughput sample from a cold-start download that the
  browser makes 1.56x slower. Rung 0 traps it in both setups, because small segments read as low throughput.
- If a fairness sensitivity is wanted, one option is to retrain Pensieve under the simulator's R16 browser-fidelity options
  (`sim15.Opts`: start_delay_s, dl_scale, etc.) or with a slow-start first segment. That would be a new arm, not a correction of
  this one. Not done here.
- Side finding: the row log archives of slices 5, 15 and 18 (`*.logs.jsonl.gz`) are corrupt in the repository after a prefix
  (zlib "invalid block type"). That is why 283 of 300 Pensieve sessions have event logs. It does not affect the rows or decision logs
  used above.

No browser re-run was needed (there is no fix to verify). No branch was pushed.
