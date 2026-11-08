## Diagnosis (R19a FAILS the criterion) and proposal for R19b

Which cells: the three primary cells `{dashjs_throughput, dashjs_bola, robustmpc}:vmaf_mean`, all the same quantity (the paired difference does not depend on the comparator): pooled VMAF
-0.120 [-0.147, -0.093], Holm p 0.001. The other seven cells are not significantly worse (Yin -1.85, 95% CI [-4.16, +0.36], Holm p 0.36; rebuffer ratio +6.7e-5 better).
Gate and startup are fixed: gate_holds True, 0 of 80 cross-check cells violated, min primary z 7.55, startup advantage over Thr / BOLA 0.0000 s (R15 -0.0400 s; slow stratum -0.0805 s -> 0).
Which windows: exactly the 111 windows in which dash.js abandons segment 0 (the same 111; 105 slow, 6 normal); no other window changed. In them: VMAF -4.32 per window (all 111 negative),
startup -1.44 s (66% shorter), Yin median +48 but mean -67, stall duration -0.006 s.
Why (`diagnose_r19.py`, `DIAGNOSIS_R19a.json`): only 23% of the VMAF loss is the segment-0 rung change itself (-1.01 per window; unavoidable, the dash.js arms pay it too). 77% (-3.31) is later:
after the abandonment the ML plays on average 10.8 segments below R15's rung and 3.4 above. The first history entry the controller sees is the abandoned rung-0 segment with `time_s` including the
abandoned attempt (`fcabr.state.Download.time_s`: "abandoned attempt included"), so its size/time goodput is a median 0.24 x R15's rung-2 first download (98% of the 111 windows below 0.5 x):
the forecaster starts from a link that looks four times slower than it is and stays low for about ten segments. (A second, smaller candidate: the controller's ABANDON_LOAD mirror has no previous decision at k=1,
so it does not know that sim15 / dash.js refuse up-switches for 10 s after the abandonment.)

Proposal R19b = R19a + fix C (not started): make the controller's first observation after an abandoned segment 0 describe the delivered request, as dash.js's own throughput history does:
in `StartupAbandonController.decide` at k=1, when the segment-0 check abandoned, replace `obs.last` by `Download(size_kbit, final_dl_s + rtt, rtt_ms, goodput_kbps)` (the delivered refetch alone;
`StartupAbandonRule.segment0` already records the abandoned attempt, `wasted_s`; `final_dl_s` is in the Fetch). Segment 0 only, later segments untouched, R15 files untouched, one tree sha.
In the browser: `BrowserSession.record(rung, size, fetch_s, final_s, ttfb_s)` is the same call with `fetch_s = final_s` for the first segment. If R19b still fails on VMAF, the next candidate is R19c = R19b + the lock mirror
(seed `_prev` with the first rung at k=1 so `_update_lock` sees the abandonment). Expected effect of fix C from the numbers above: it can recover at most the 77% later-segment part of the VMAF loss
(about -0.09 of the pooled -0.12); whether that reaches non-significance needs the run.
