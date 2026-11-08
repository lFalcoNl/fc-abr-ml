# R19 browser smoke test (R18 harness unchanged; development windows; NOT a verdict)

**Scope (DECISIONS 2026-11-08 10:55):** fix A dropped, B1 not applied, B0 skipped: every arm runs the R18 kit's page and service code unchanged (`realdash14/` files identical to kit 46d8919a, except the new `r19_smoke_report.py`). Only the served configs and the identity table differ:
ML slot `ml` = R19f (tree `bbf0fb9e...`), `ml_c3` = R19m_c3 (tree `413d46dd...`); identity check in `pipeline/realdash14/r19_smoke_run.sh` passed (frozen base verifies, trees equal IDENTITY_r19f/r19m_c3.json). The earlier fix A / B1 / B0 page code is kept, unused, on branch `claude/r19-browser-fixab-side` (e9c2b4bd).
Setup: `runner_setup.sh` OK (selfcheck all 5 arms, replay parity 0 disagreements), `fcabr_setup.sh` OK.
Windows: 40 R18 draw windows (draw18), 10 where the dash.js arms abandon segment 0 (slow stratum, taken from the simulator R19a rows with first_rung 0), 15 other slow, 15 normal; seeded pick sha256("r19-browser-smoke"); ids in BROWSER_SMOKE.json `groups`. Arms: R19f, R19m_c3, ThroughputRule, BOLA, RobustMPC, Fugu (R15 slot not run); play-s 60 (not the 100 s of R18), interleaved per window, 4 lanes, 6226 s. No rows pushed.

**Reading notes (descriptive only; n = 10/15/15, no tests):**
- Startup (first_frame - play_request): in normal and other-slow windows R19f / R19m_c3 sit within about 0.02-0.04 s of the dash.js arms (medians 0.50 / 0.52 vs 0.48 s normal; 1.98 / 1.99 vs 1.95 s other slow). In the abandon-slow windows they are slower (median 7.1 s vs 6.2 / 5.6 s) because the dash.js arms abandon segment 0 and R19f / R19m_c3 do not (fix A dropped), as expected.
- Segment-0 loaded to first frame: R19f 34.6 ms, R19m_c3 40.1 ms, dash.js arms about 10.5 ms, RobustMPC 197 ms, Fugu 251 ms (medians, all windows). Same pattern as the R18 logs.
- Segment-0 abandon: dash.js arms abandon in 7 (ThroughputRule) and 6 (BOLA) of 40 windows (the two disagree in 1); both ML arms in 0. Delivered first rung equals the dash.js arms in 33/40 (Thr) and 34/40 (BOLA); the differences are exactly those abandon windows. The requested (first-attempt) rung is equal in 40/40, so all arms start at the same rung. The harness flag FIRST RUNG MISMATCH appears in the 7 windows where a dash.js arm abandoned (125, 292, 1157, 1298, 1304, 1979, 2385) and is this expected effect, not a harness error.
- Ramp trigger (first-download goodput > 1.5 x top-rung mean bitrate 5902 kbps, computed from the logged segment-0 request): browser 1/40 windows for R19f (R19m_c3's first-download part is the same; its forecaster-capacity trigger cannot be computed from the logs). The simulator-side count for the same windows was not computed (the simulator rows carry no first-download goodput); the 10:55 DECISIONS note for the ramp family gives a changed-window share of a few percent (189/4000 for R19d). 1/40 is consistent with that order but is far too few windows to compare.
- Harness errors: Fugu timed out (1100 s, `did not finish`) in windows 125, 1304 and 1979 (Fugu n = 37); no retries were triggered (the timeout is not on the retry list), no other arm failed, no page errors logged. Not caused by the R19 changes (Fugu is unchanged).

# R19 browser smoke: results (40 windows; development data; descriptive, no gate, no significance claim)

## Group `all`

| slot | n | startup med / mean (s) | startup to presentationTime med / mean (s) | seg0 loaded -> first-frame cb med / mean (ms) | seg0 loaded -> presentationTime med (ms) | k=1 sync /decide med (ms) | seg0 abandoned |
|---|---|---|---|---|---|---|---|
| ml | 40 | 1.4929 / 4.2061 | - | 34.55 / 35.73 | - | - | 0 |
| ml_c3 | 40 | 1.5029 / 4.185 | - | 40.05 / 44.3175 | - | - | 0 |
| ml_r15 | 0 | - | - | - | - | - | 0 |
| dashjs_throughput | 40 | 1.4678 / 2.9084 | - | 10.45 / 10.47 | - | - | 7 |
| dashjs_bola | 40 | 1.4607 / 3.1577 | - | 10.7 / 11.585 | - | - | 6 |
| robustmpc | 40 | 1.6511 / 4.3435 | - | 196.95 / 199.3225 | - | - | 0 |
| fugu | 37 | 1.473 / 2.4394 | - | 250.6 / 252.8459 | - | - | 0 |

## Group `abandon_slow`

| slot | n | startup med / mean (s) | startup to presentationTime med / mean (s) | seg0 loaded -> first-frame cb med / mean (ms) | seg0 loaded -> presentationTime med (ms) | k=1 sync /decide med (ms) | seg0 abandoned |
|---|---|---|---|---|---|---|---|
| ml | 10 | 7.0864 / 12.8878 | - | 33.6 / 35.99 | - | - | 0 |
| ml_c3 | 10 | 7.0953 / 12.7767 | - | 44.9 / 45.81 | - | - | 0 |
| ml_r15 | 0 | - | - | - | - | - | 0 |
| dashjs_throughput | 10 | 6.2121 / 7.7619 | - | 6.35 / 7.66 | - | - | 7 |
| dashjs_bola | 10 | 5.6004 / 8.7594 | - | 9.0 / 9.49 | - | - | 6 |
| robustmpc | 10 | 7.2394 / 12.9215 | - | 195.4 / 195.54 | - | - | 0 |
| fugu | 7 | 6.0202 / 6.3245 | - | 242.2 / 241.0286 | - | - | 0 |

## Group `other_slow`

| slot | n | startup med / mean (s) | startup to presentationTime med / mean (s) | seg0 loaded -> first-frame cb med / mean (ms) | seg0 loaded -> presentationTime med (ms) | k=1 sync /decide med (ms) | seg0 abandoned |
|---|---|---|---|---|---|---|---|
| ml | 15 | 1.9809 / 1.9752 | - | 35.2 / 37.3667 | - | - | 0 |
| ml_c3 | 15 | 1.9931 / 1.9785 | - | 37.9 / 41.4 | - | - | 0 |
| ml_r15 | 0 | - | - | - | - | - | 0 |
| dashjs_throughput | 15 | 1.9462 / 1.949 | - | 10.2 / 10.8533 | - | - | 0 |
| dashjs_bola | 15 | 1.9662 / 1.9536 | - | 11.7 / 12.98 | - | - | 0 |
| robustmpc | 15 | 2.1783 / 2.1441 | - | 192.2 / 198.74 | - | - | 0 |
| fugu | 15 | 2.1967 / 2.1992 | - | 248.0 / 258.5467 | - | - | 0 |

## Group `normal`

| slot | n | startup med / mean (s) | startup to presentationTime med / mean (s) | seg0 loaded -> first-frame cb med / mean (ms) | seg0 loaded -> presentationTime med (ms) | k=1 sync /decide med (ms) | seg0 abandoned |
|---|---|---|---|---|---|---|---|
| ml | 15 | 0.5014 / 0.6493 | - | 33.1 / 33.92 | - | - | 0 |
| ml_c3 | 15 | 0.5164 / 0.6637 | - | 43.3 / 46.24 | - | - | 0 |
| ml_r15 | 0 | - | - | - | - | - | 0 |
| dashjs_throughput | 15 | 0.479 / 0.632 | - | 11.1 / 11.96 | - | - | 0 |
| dashjs_bola | 15 | 0.4811 / 0.6272 | - | 11.2 / 11.5867 | - | - | 0 |
| robustmpc | 15 | 0.701 / 0.8242 | - | 206.5 / 202.4267 | - | - | 0 |
| fugu | 15 | 0.7134 / 0.8665 | - | 252.5 / 252.66 | - | - | 0 |


## Segment-0 agreement of the R19 ML arm with the dash.js arms

Windows with the ML arm and both dash.js arms: 40. Abandon status equal to ThroughputRule / BOLA: 33/40 / 34/40. Delivered segment-0 rung equal: 33/40 / 34/40. Requested (first-attempt) rung equal: 40/40 / 40/40. The two dash.js arms disagree with each other on abandonment in 1 windows.

ML identity: {"ml": ["bbf0fb9ed9545d2f4e01b65e22bea6344834f6957d3bd47419cd6a6d2c3e6278"], "ml_c3": ["413d46dde20ec7184e48bf7dc27b2a92d0a2f9506fc186a25ffef4a6ff388fc1"], "ml_r15": []}

## Ramp trigger in the browser (first-download goodput > 1.5 x top-rung mean bitrate; R19f's whole trigger, and the first-download part of R19m_c3's)

top-rung mean bitrate 5902 kbps; per slot the windows with the trigger true (all / abandon_slow / other_slow / normal): ml: {'all': '1/40', 'abandon_slow': '0/10', 'other_slow': '0/15', 'normal': '1/15'}; ml_c3: {'all': '1/40', 'abandon_slow': '0/10', 'other_slow': '0/15', 'normal': '1/15'}; ml_r15: {'all': '0/0', 'abandon_slow': '0/0', 'other_slow': '0/0', 'normal': '0/0'}; dashjs_throughput: {'all': '1/40', 'abandon_slow': '0/10', 'other_slow': '0/15', 'normal': '1/15'}; dashjs_bola: {'all': '1/40', 'abandon_slow': '0/10', 'other_slow': '0/15', 'normal': '1/15'}; robustmpc: {'all': '1/40', 'abandon_slow': '0/10', 'other_slow': '0/15', 'normal': '1/15'}; fugu: {'all': '1/37', 'abandon_slow': '0/7', 'other_slow': '0/15', 'normal': '1/15'}

## Harness errors (10)

- window 125 fugu: player error in w125-fugu: session w125-fugu did not finish in 1100.0 s (attempts 1)
- window 125 *: FIRST RUNG MISMATCH {"dashjs_throughput": 0, "ml": 2, "robustmpc": 2, "dashjs_bola": 0, "ml_c3": 2} (attempts None)
- window 292 *: FIRST RUNG MISMATCH {"ml": 2, "fugu": 2, "ml_c3": 2, "dashjs_bola": 0, "robustmpc": 2, "dashjs_throughput": 0} (attempts None)
- window 1157 *: FIRST RUNG MISMATCH {"dashjs_bola": 2, "robustmpc": 2, "ml_c3": 2, "fugu": 2, "ml": 2, "dashjs_throughput": 0} (attempts None)
- window 1298 *: FIRST RUNG MISMATCH {"robustmpc": 2, "fugu": 2, "ml_c3": 2, "dashjs_throughput": 0, "dashjs_bola": 0, "ml": 2} (attempts None)
- window 1304 fugu: player error in w1304-fugu: session w1304-fugu did not finish in 1100.0 s (attempts 1)
- window 1304 *: FIRST RUNG MISMATCH {"robustmpc": 2, "dashjs_bola": 0, "ml": 2, "ml_c3": 2, "dashjs_throughput": 0} (attempts None)
- window 1979 fugu: player error in w1979-fugu: session w1979-fugu did not finish in 1100.0 s (attempts 1)
- window 1979 *: FIRST RUNG MISMATCH {"robustmpc": 2, "ml": 2, "ml_c3": 2, "dashjs_throughput": 0, "dashjs_bola": 0} (attempts None)
- window 2385 *: FIRST RUNG MISMATCH {"dashjs_throughput": 0, "robustmpc": 2, "ml_c3": 2, "dashjs_bola": 0, "ml": 2, "fugu": 2} (attempts None)
