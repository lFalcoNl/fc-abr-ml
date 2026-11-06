# R16 independent checks (R16-V)

Checker: R16-V. Read-only towards other branches. Data read: calib300 browser logs (claude/r14-w1-calib-0..21), W3's committed sim twin rows, and code and LEDGERs from W3, W1 and C2. No CONF, reserve_fresh, holdout500 or stageB500 rows were read. Tools are in `pipeline/r16/v/` on this branch.

Verdicts are CONFIRMED, NOT REPRODUCED or CONCERN. In each section the newest entry is at the bottom.

## 0. Summary (R16-V, 2026-11-06 ~18:45Z)
R16-V's outcome-independent scope is complete (coordinator 18:11Z). R16-V is standing by idle; the preserved interim files stay untouched until the owner decides. Scope after the coordinator's 17:50Z decision: outcome-independent items only. The screen verdict, the C4 kill check and the screen recompute are R16-V2's.

| item | verdict |
|---|---|
| W3 calib300 split (by recording, seeded) | CONFIRMED (byte-identical re-run) |
| W3 knobs fitted on half A only | CONFIRMED in code; minor provenance CONCERN (overhead knob prompted by the A+B STALL_DIAG) |
| W3 fit procedure | CONCERNs (single-run noise; noise-rule scale) -> adopted (3-member screen; paired + unpaired entry); step 1 (gaps x1) and FINAL re-derived exactly |
| W3 half-B look | FAIL CONFIRMED (independent recomputation): the ML keeps about +29% excess; rho moves away from 1, so the sim is untrusted for ranking |
| Evaluator vs the R15 reserve_fresh tie | CONCERN: a ratio-corrected evaluator predicts z of about 3, not a tie; gate-scale CONCERN (SEL z ~ sqrt(N)) -> adopted (projected z at look size) |
| W3 SEL descriptive report | CONFIRMED (after fixing my own averaging bug); spot checks c01, c09, c11, c02 match to 2 decimals |
| C1 (planner margin) | bm0.6 KILLED (VMAF -0.107/-0.112); bm0.3 survives C1_kill (10/10 other primaries, VMAF -0.059) |
| C2 (browser risk) | registration, off-path and bit-identity CONFIRMED (real torch); coverage claims 1-3 REPRODUCED exactly; claim 2 alignment-sensitive (CONCERN); circularity moot (overhead never entered) |
| C3 (startup cap) | registration CONFIRMED; stop-early arithmetic CONFIRMED (ceiling at or below the noise floor) |
| C4 (refill rule) | registration and package CONFIRMED; premise 'P20 is a median in the browser' NOT REPRODUCED (an RTT-definition artifact) -> withdrawn by C4; sim-port faithfulness CONCERN |
| Browser kit d8a4cde7 | CONFIRMED (frozen tree b92fedba; 17 tests; names -> registered params; C1 port equivalence) |
| Screen windows (218 rp + 392 windows4_dev) | CONFIRMED burned and disjoint from CONF union / reserve_fresh / holdout500 / stageB500 / calib300 / SEL / D300 / windows4_test (14 CONF-recording windows found and dropped first) |
| Confirmation sources, Option A (13 months) | CONFIRMED never-read against the draw files |
| A8 identity table | registered (51de5ef0); enforcement tested on the smoke branch |
| A7 inventory | reviewed: no protected-set stage ancestor; stale tips -> fixed by tip pinning; inherited sealed INPUT files on worker disks -> exclude them for A11 |
| W1 report/verdict kit (A1-A9) | mechanical review done: 4 defects -> fixed in 1835cc6f (adopted as DECISIONS 18:02Z); 2% ML first-rung refusal registered (DECISIONS 18:03Z, d715c0c7); kit frozen at 931be120 |
| Data hygiene | no protected-row access seen in W3/C2/C3/C4/W1 commits. R16-V's own incidents disclosed: (1) a scratch copy of a SEL branch tree included CONF rows (not read, deleted); (2) a grep printed one hash line of a reserve_fresh gate.json; (3) interim screen outcome values read at ~17:31Z and ~17:35Z before the 17:50Z blinding entry (preserved, recorded, role narrowed) |

## 1. Evaluator (W3 browser-faithful sim15)

### 1a. calib300 split by recording, seeded: CONFIRMED
- Re-running `r16/split_calib300.py` (claude/r14-w3) gives a byte-identical `calib300_split.json` (sha256 e223cef51acb2106).
- 263 recordings. No recording is in both halves. A has 150 windows (101 slow); B has 150 (99 slow).
- Each `r16/lists/calib{A,B}_{slow,normal}.json` is a subset of its half and has the right strata.
- The seed, Random(16100), is in the prereg line at 10:35:56Z, in the same commit as the split file.

### 1b. Knobs selected on half A only: CONFIRMED in the code, with CONCERNs on provenance and noise
- `measure_a.py` and `fit16.py` read only the A ids, and the loss uses only the A slow list.
- CONCERN (minor, disclosed by W3 at 11:49:38Z): the 'overhead' knob group was added after W1's STALL_DIAG, which used all 200 slow windows, B included. Its value (35.1 ms) was measured on A only.
- CONCERN (noise, fit log as of 11:35Z): single-run step-1 screens were not monotone in the multiplier.
  - Stall floor at x0.5 / x1 / x1.5 gave loss .414 / .493 / .389, and ML r 1.66 / 1.72 / 1.67. A stall floor can only add sim stalls, so ML r should fall as the floor grows. One run's noise was at least as large as the knob's effect.
  - The overhead pick, x1.5 (53 ms), sat at the edge of the grid. It is 1.5 times the measured 35 ms, so it is a fitted factor rather than a measurement.
  - W3 responded at 11:49:38Z, before any step-1 ensemble result: screening on 3 members, a gain that must exceed the members' sd before a knob enters, a preference for the measured x1 value when within noise, and the grid extended to x2. Accepted. Note that the grid was extended after the single-run screens (A only) had been seen.
- CONCERN (reproducibility, 11:35Z): the fit rows were not committed. W3 committed all r16fit rows in 2f651354 (their V1). I will re-check this at the B look.

### 1c. Reproduction from committed rows (no fidelity knobs, member 0)
- I rebuilt W3's `browser.pkl` with W3's `extract_browser.py`, over W1's calib logs and W1's dff65713 scorer: 1497 sessions (300 x 5, minus 3 Fugu).
- Half A with the committed plain sim twin rows: browser, sim and r per arm match `p_none` in FIT16.json exactly. CONFIRMED.
  - ML .00519 / .00307 / 1.69; Thr .01084 / .00627 / 1.73; BOLA r 1.01; RMPC r 1.10; Fugu r 1.00.
- Half B with the plain sim (no knobs), slow windows, recording-clustered bootstrap (B=4000, seed 14), `v/halves.py`:

| arm | n | browser | sim | r [95% CI] | browser - sim, 95% CI |
|---|---|---|---|---|---|
| ML | 99 | .01217 | .00858 | 1.42 [1.11, 3.41] | [+.00086, +.00732] |
| Thr | 99 | .01523 | .01272 | 1.20 [1.00, 1.66] | [+.00004, +.00537] |
| BOLA | 99 | .01336 | .01075 | 1.24 [0.99, 1.87] | [-.00008, +.00547] |
| RMPC | 99 | .05177 | .04273 | 1.21 [1.02, 1.44] | [+.00111, +.01688] |
| Fugu | 97 | .07024 | .06239 | 1.13 [0.99, 1.26] | [-.00040, +.01606] |

- CONCERN (the halves disagree): the quantity the Thr rebuffer gate depends on is the ML's browser penalty relative to Thr, r_ml / r_thr.
  - With no knobs, A gives r_ml 1.69 and r_thr 1.73. The ratio is 0.98, so the ML has no extra browser penalty over Thr.
  - B gives r_ml 1.42 and r_thr 1.20. The ratio is 1.18.
  - Knobs fitted on A to match Thr's x1.73 may overcorrect Thr on B. That would understate the ML's relative penalty.
- CONCERN (power of the registered B test): PASS means every arm's 95% CI of (browser - sim) covers 0.
  - With about 99 windows the CIs are wide. The plain sim already covers 0 for BOLA and Fugu, and misses for Thr by only .00004.
  - "Covers 0" is a failure to reject a difference. It does not show equivalence.
  - Recommendation: also report, as a non-gating number, the relative ratio r_ml / r_thr on B with its CI, under the final profile.

### 1d. Noise floor (jitter ensemble)
- p_none on A, 5 members. CV of the per-member sim mean: ML 5.4%, Thr 9.7%, BOLA 5.0%, RMPC 5.4%, Fugu 1.9%. Over the members, ML r ranges 1.52-1.75 and Thr r 1.47-1.88.
- Sim ML - Thr slow rebuffer per member on A: -.0032, -.0030, -.0026, -.0038, -.0039 (mean -.0033, sd .00055).
- A candidate's gain on the ML - Thr margin that is smaller than about 2 sd (.0011 on A) is within timing noise.

### 1e. Can a ratio-calibrated evaluator predict R15's reserve_fresh tie? (calib300 + SEL only; `v/project.py`): CONCERN
- Inputs. SEL rows are committed: R15 is `runs/m/sel_s2d_r150k76` and Thr is `runs/sel_v2k76imod`. calib300 browser rows come from the rebuilt pkl, and the sim twin rows are committed. No reserve_fresh rows were read; only the published aggregate (z 0.33, slow n=147) is used.
- calib300, all 200 slow windows: r_ml 1.49 and r_thr 1.38, which reproduces W1's report exactly. The relative penalty is 1.08.
- SEL in the plain sim: slow ML .00705 vs Thr .01247 (paired z -7.30, n=600); normal ML .00003 vs Thr .00026.
- Projection: scale SEL-slow per arm by the calib300 ratios, then bootstrap over calib recordings and SEL windows.
  - Projected browser ML - Thr = -.0066, with 95% CI [-.0116, +.0004] and P(>= 0) = 0.03.
  - Rescaled to reserve_fresh size (147 slow windows), that is a browser z of about 3.1. If the relative penalty is the B-half value of 1.18, it is about 2.5; at 1.30 it is about 1.8. A tie (z 0.33) needs a relative penalty of 1.5 or more.
- Reading:
  - An evaluator that only corrects mean browser/sim ratios per arm predicts that R15 wins on reserve_fresh at z of about 2.5-3. It gets the direction right (ML <= Thr) but not the tie.
  - The tie looks like a mix of sampling variability between browser window sets and a window-level effect. calib300's browser ML - Thr was -.0044 (z -3.1, n=200); reserve_fresh's was -.0006, CI [-.0031, +.0041].
  - STALL_DIAG agrees on the window-level effect: 84% of the ML's excess sits in 10 windows where the sim predicts no stall. A mean-ratio fit does not model that.
- CONCERN (gate scale): z grows with sqrt(N). A SEL z of 3 (1200 windows, 600 slow) corresponds to a z of about 1.5 on a ~300-window browser look (147 slow).
  - The browser-proxy target 'Thr rebuffer z >= 3 on SEL' (W3's R16 SEL re-rank) is too weak to predict a z >= 2.5 browser pass at that size.
  - To be equivalent it needs roughly z >= 5 on SEL, before any allowance for browser noise. Alternatively, report the projected z at the confirmatory N.

- Bug fix in W3's simulator (5041b297, 11:55Z): the stall floor no longer applies after end of stream, and the dash.js hook waits now respect the floor. This was logged before any floor-profile selection. Accepted.
  - It affected only the Thr and BOLA rows under floor profiles; W3 recomputed them.
  - It partly explains the non-monotone floor screen for Thr and BOLA. It does not explain the ML's (ML r 1.66 / 1.72 / 1.67); the ML rows were unaffected.

### 1f. W3's 12:00:58Z amendment (projected browser z ranking, rho on B): accepted, with one CONCERN
- W3 now ranks cells by projected browser z vs Thr rebuffer at N_look = 300 and 600. The projection uses rho_pess, the upper end of the 95% CI of rho = r_ml / r_thr on half B. This answers the gate-scale concern in 1e.
- CONCERN: with only 99 windows, rho's CI is very wide (plain sim, recording bootstrap, `v/rho_ci.py`): A 0.98 [0.55, 1.93]; B 1.18 [0.86, 2.88]; A+B 1.08 [0.80, 1.80].
  - With rho_pess around 2.9 and R15's SEL-slow sim rates (ML .00705, Thr .01247), d_slow = r_thr x (.01247 - 2.9 x .00705) < 0. Every R15-like cell would project as losing to Thr.
  - The ranking then reduces to "lowest ML sim stall", scaled by one noisy number.
  - Suggestion: report the projection at the rho point estimate and at rho_pess. Treat rho_pess as a stress test, not a ranking key. Note that rho is measured on R15's own behaviour, so it may not carry over to cells that change the stall mechanism (C2, C4).
- W3's 12:02:00Z amendment ranks by the rho point estimate and keeps rho_pess as a stress test: accepted.
  - CONCERN: the clause "advances only if the projected ML - Thr difference does not flip sign at rho_pess" is still a hard gate at rho_pess.
  - For R15 on SEL the sign flips once rho exceeds sim_thr / sim_ml, about 1.77. The plain-sim rho_pess on B is 2.88.
  - Suggestion: report rho_pess under the final profile before the screen. If it is above about 1.8, make the clause report-only.
- W3's 12:02:38Z amendment: accepted. The sign-flip clause only reports, and does not gate, when rho_pess > sim_thr/sim_ml. The binding gate stays the survivor's own browser rho on burned windows.
  - Minor note: the stress band uses the A+B rho under the FINAL profile. The fit pulls each arm's A-half ratio toward 1, so A's share of that band is narrowed by construction. The B-only CI is the honest one; report it alongside.

### 1g. W3's three crash-fix restarts and the rows reused in selection (coordinator request, 12:56Z)
- 0e53ee9f, runners read jobs and profiles from a private ref instead of the shared FETCH_HEAD: no effect on rows.
  - Job files are written once (`if not jf.exists()`) and carry their own profile, so a stale ref could only skip a job, not change one.
  - The rows' manifests record the code hashes they ran with (see below).
- 8a7d5957, an incomplete comparator output is deleted and redone: no effect on complete rows.
  - Before it, a complete RMPC output masked an incomplete Thr output from the same job. That would have hit the `sim_means` assert (all ids present) and crashed. It could not have been mis-scored silently.
- 5041b297, sim15 stall-floor fix: CONFIRMED that it does not affect rows already used or reusable.
  - Default and every non-floor profile: with `stall_floor_s` = 0, `hook_stall` = 0 and the dead-time block takes the old `else` branch, one assignment per request. The code path is identical, so all no-floor, gaps, overhead, transfer, start and jitter rows from before the fix are valid.
  - The only selection quantity computed so far is p_none_ENS3 (no floor), which is unaffected.
  - Floor profiles, rows made with the pre-fix sim15 (manifest sim15 sha 2d501114 vs post-fix 6a7db1db):
    - committed on claude/r14-w3: ML and Fugu of p_floor{0.5,1,1.5}_Aslow (member 0); ML of p_floor0.5_overhead1.5_Aslow (old step 2);
    - on r16-fitq-0: Fugu of p_floor0.5_j2.
    - Member 0 is reused by the 3-member screen (members 0, 2, 4).
  - Change (b), the hook waits, touches dash.js arms only, and W3 recomputed those.
  - Change (a), no floor in the tail: a pre-fix row differs only if `_pre` logged a floor stall phase in the tail. Tail rebuffer is charged 0, so such a phase is a logged-but-uncharged stall, and InlineScorer refuses the row. That is the window 684 crash, and Fugu runs through the same run_screen2 InlineScorer. If no phase was logged with the floor, none is logged without it (dt <= buffer - f <= buffer), and the buffer updates match.
  - So pre-fix floor ML and Fugu rows that passed the scorer are identical under the fix. The argument is sound.
  - Suggestion (cheap, empirical): re-run one pre-fix profile (p_floor1_Aslow ML, 101 windows) under 6a7db1db and diff the rows, or delete the 2d501114 floor rows and let fit16 recompute them.
- Follow-up from W3 (dec8ecf9, LEDGER 13:01:20Z):
  - p_floor1_Aslow ML was re-run under the fixed sim15, and 101/101 rows are identical to the reused pre-fix rows. CONFIRMED, which closes the floor-fix question.
  - fit16's row glob now matches `.s*of*.jsonl`, where it used to match only `.s*of4.jsonl`. Its risk is double counting if one directory held the same arm both sharded and unsharded.
  - I checked every arm directory under runs/m/r16fit: claude/r14-w3 has 289 and r16-fitq-0 has 110, and none has mixed shardings. There is no double-count risk in the committed rows.
  - Suggestion: fit16 should assert a single sharding per arm directory.

### 1h. Step-1 ensemble numbers (FIT16, 5 evaluations, ~13:05Z): CONCERN on the noise rule
- The member losses are correlated across profiles: member j4 is the lowest in every profile. The registered rule compares the gain with the sd of the candidate's own member losses (unpaired). The right scale for a within-member comparison is the sd of the per-member differences from the current profile (paired).

| candidate | gain | unpaired sd | paired sd |
|---|---|---|---|
| floor x0.5 | .186 | .112 | .076 |
| floor x1 | .139 | .132 | .084 |
| floor x1.5 | .232 | .113 | .094 |
| transfer x0.5 | .188 | .030 | .205 |

- Transfer x0.5 passes the unpaired rule by a wide margin but fails the paired one. The floor candidates pass both.
- The floor lowers the loss mainly through Thr and BOLA. Thr r is 1.44 / 1.39 / 1.20 (monotone); ML r is 1.53 / 1.57 / 1.49 (not monotone). The floor does not explain the ML's browser excess.
- Coordinator decision (13:03Z): tighten, do not swap. A knob enters only if its gain beats BOTH the unpaired sd (as registered) AND the paired sd.
  - W3 registered it at 13:03:55Z (b7bfe9f5), together with the one-sharding guard and the requested disclosure that the floor does not explain the ML's own excess.
  - FIT16 then had 5 of 16 step-1 evaluations and no step, so the amendment comes before the step-1 decision: CONFIRMED.
  - It was made after part of step 1 had been seen, but it can only make entry stricter. Accepted.

### 1i. Step 1 decision (1a23307b, 13:08Z): gaps x1 enters: CONFIRMED (re-derived from FIT16 member losses)
- I recomputed all 16 step-1 candidates against p_none_ENS3 (0.504) under the tightened rule. Candidates passing both noise scales and the 0.8 cut: floor x0.5 / 1 / 1.5, transfer x1.5, overhead x0.5, gaps x0.5 / 1 / 1.5. The lowest loss is gaps x1.5 (.144).
- Measured-x1 preference: gaps x1 (.222) minus gaps x1.5 is .069. The unpaired sd of gaps x1.5 is .090 and the paired sd between x1 and x1.5 is .074, so x1 is within noise on both scales and x1 is taken. Gaps x1 itself: gain .298, above unpaired .047 and paired .200, and loss .222 <= .403. Enters.
- Notes:
  - The measured overhead x1, the knob added after STALL_DIAG, fails the paired test (gain .144 < .237).
  - The 'start' group makes the loss worse at x1 and x1.5.
  - Gaps x1 (per-arm request dead time; dash.js 0.19-0.23 s at k = 1, 2) raises the ML's relative penalty on A, rho = r_ml / r_thr, from 0.97 to 1.10. For the Thr gate this moves the evaluator in the right direction (toward the browser), as far as half A shows.
  - BOLA's r falls to 0.79: the sim now over-predicts BOLA stalls by about 20% on A.

### 1j. run_fcabr_fid fix (88b63a98, 13:27:45Z), the evaluator wrapper for fcabr cells (C2/C4): CONFIRMED to fail safe
- Before the fix, spawn workers re-imported the wrapper without argv and crashed on `sys.argv.index("--fidelity")`. After it, they read the profile path from `R16_FIDELITY` and crash with a KeyError if it is missing. Neither version can produce rows from the plain sim without the profile.
- No fcabr cell rows exist yet: no `r16-w3-sel-*` branches as of 13:30Z.
- Suggestion: C2 and C4 are to be scored both with and without the fidelity profile (W3 V4; C4's correction), so each fcabr-cell row manifest should record the profile hash (or the patched SCREEN_OPTS_V2). That keeps the two scorings from being confused.
- v2 (f8490b63, 13:30:50Z): the patch runs only under `__main__`, because sessions play in the main process and InlineScorer's spawned worker must stay sim14-free.
  - This removes the fail-safe-by-construction property above. A future change that moves sessions into workers would run them unpatched, silently.
  - W3's preflight is the guard now: with an empty profile, 8/8 SEL rows are identical to sel_s2d; with a non-empty profile, 8/8 rows change. That shows the patch reaches the code that plays the sessions. CONFIRMED for the current code.
  - Suggestion: every fcabr-cell runner's preflight should repeat the "non-empty profile changes rows" check, with the profile hash in the manifest, and abort otherwise.
- Guard (29eb59cb, 13:32:02Z): CONFIRMED.
  - The run identity (manifest run_key and every row's run_key) now carries `fidelity_sha256`, the profile and the patched SCREEN_OPTS_V2.
  - `--cache` is refused under a profile (the RowCache is content-keyed without the profile).
  - Output dirs are per profile, and the preflight is 8/8 identical after the change.
  - Closed by 22754289 (13:33:19Z), `runner16f.sh` preflight: CONFIRMED.
    - An empty profile must give 8/8 rows identical to sel_s2d.
    - A fixed probe profile, and each fetched non-empty profile (one with common or ML-arm fields), must change at least 1 of the 8 rows.
    - The manifest must carry exactly one non-null fidelity_sha256. Any failure aborts the run.

### 1k. Fit result (0246eed5, 13:58:49Z): FINAL = gaps x1 only: CONFIRMED (re-derived)
- Step 2 (current gaps x1, 0.222):
  - The best candidate was floor x0.5 (.163). The registered measured-x1 preference took floor x1 (.193; .030 is within floor x0.5's sd of .042). Floor x1 misses the 0.8 cut (.178), so no knob entered and the fit stopped.
  - W3 disclosed that floor x0.5 itself would have entered: it passes both noise tests (gain .058 > unpaired .042 and > paired .031) and the cut.
  - The rule was applied as registered, and it errs on the conservative side.
- From the committed rows (all half-A rows were committed before the B look, as V1 required; `v/ens_loss.py`):
  - The 5-member A loss is 0.219, member losses .269 / .170 / .177 / .288 / .240 (sd .053).
  - r for ML / Thr / BOLA / RMPC / Fugu is 1.41 / 1.29 / 0.82 / 1.04 / 1.02.
  - Both match FIT16 and the LEDGER exactly.
- Reading:
  - Even on its own fit half, the final sim under-predicts browser stalls by x1.41 for the ML and x1.29 for Thr, and over-predicts BOLA by about 18%. It closes about 40% of the ML's log-excess (ln 1.62 -> ln 1.41).
  - rho_A = 1.41 / 1.29 = 1.09.
  - The evaluator is a partial correction. Its rankings should be read with the rho stress band (1f), and each survivor still needs its own burned-window browser check.
- Side observation: knobs that slow the ML's measured throughput (overhead, transfer) raise ML r. For example, overhead x1 with gaps x1 gives ML r 1.75. The ML adapts by choosing lower rungs, so its sim stalls fall. This is closed-loop behaviour, not noise, and it is why "add delay" knobs do not raise the ML's sim stall the way they do for Thr.

### 1l. Half-B look script (61d7ca08, 14:00:01Z): CONFIRMED registered before any B row
- Committed before any half-B sim row existed. At that commit there are 0 `r16fit/*_B{slow,normal}` rows on claude/r14-w3 and 0 on all 8 r16-fitq-* branches (I cannot see W3's local disk).
- The script matches the registration:
  - Gate: slow windows, final profile, every arm's recording-clustered bootstrap 95% CI of mean(browser - sim) covers 0 (4000 draws, seed 14).
  - Sim per window = mean of the 5 members.
  - rho uses the same recording draws for ML and Thr, so it is paired.
  - Non-gating: none and final, for slow and normal. "Trusted for ranking" iff |rho_final - 1| < |rho_none - 1|.
  - The browser paired ML - Thr variance on all 300 windows is reported for the z_proj SEs.
- Disclosure: the half-B plain-sim numbers from member 0 (my 1c, 11:50Z) were public before the fit. They shaped the reporting (rho, 12:00:58Z), not the knob choice, which used A only. The final-profile B numbers were never computed by anyone before this look.
- Cross-check to come: my 1c plain-sim B values (member 0) must equal member 0 of W3's 'none' B rows.
- Final profiles (1bbb3c93, 14:00:14Z): CONFIRMED.
  - `profiles/final_j0..4.json` equal fit16.profile({gaps: 1}, j). The members carry start offsets 0 / .05 / .10 / .15 / .20 s, with the measured per-arm gaps.
  - C2's sensitivity scoring is skipped because overhead never entered the fit, so 'final minus overhead' is the final profile. My C2 circularity concern (the evaluator adds the overhead C2 corrects for) is therefore moot.
  - C4's c15/c16 are registered (12:00:58Z) under the final profile AND the plain sim15. They run through the fcabr runner, which is why `cells16.json` lists only c01-c10.

### 1m. Half-B single look (92dc6734, 14:15:27Z): FAIL: CONFIRMED (independent recomputation, `v/blook_check.py`)
- I recomputed with my own code from the committed B rows (20 dirs: none and gaps1, 5 members, slow and normal), using a recording-clustered bootstrap with 4000 draws and a different seed (2026). The conclusions are the same as W3's.

| slow, final (gaps x1) | browser | sim (5-member mean) | r | browser - sim, 95% CI |
|---|---|---|---|---|
| ML | .01217 | .00944 | 1.29 | +.0027 [+.0005, +.0057] (excludes 0) |
| Thr | .01523 | .01390 | 1.10 | +.0013 [-.0009, +.0038] |
| BOLA | .01336 | .01285 | 1.04 | +.0005 [-.0018, +.0029] |
| RMPC | .05177 | .04681 | 1.11 | +.0050 [-.0009, +.0105] |
| Fugu | .07024 | .06801 | 1.03 | +.0022 [-.0049, +.0091] |

- rho (slow) = r_ml / r_thr: none 1.119 [0.85, 2.14]; final 1.176 [0.92, 2.09]. The final profile moves rho AWAY from 1. Under the registered rule the fitted sim is NOT trusted for ranking.
- Cross-check: member 0 of W3's 'none' B rows equals my 1c plain-sim values exactly (ML .00858, Thr .01272, BOLA .01075, RMPC .04273, Fugu .06239).
- Normal stratum: browser ML rebuffer is 0 on all 51 B normal windows, so rho is undefined there.
- CONCERN (bias in the ML's favour on the other tests): under the final profile, the sim over-stalls the comparators on normal windows. BOLA r .03, RMPC .38 and Fugu .08 all have CIs excluding 0, with sim above browser.
  - The per-arm request gaps (dash.js 0.19-0.23 s, RMPC 0.40 s, Fugu 0.50 s at k = 1, 2) add startup stalls in the sim that the browser does not show on fast links.
  - The SEL re-rank under this profile will overstate the ML's margins on the RMPC and Fugu rebuffer tests (and Yin) in the normal stratum. Those 9 'other' tests should be read under the 'none' profile too.
- Reading: the measured gaps close the comparators' gap on B (Thr 1.23 -> 1.10, BOLA 1.26 -> 1.04) but leave about 29% of the ML's excess, which they also leave on A (1c, 1k). The ML's browser stall excess is not reproduced by any physically measured knob tried. It looks ML-specific and window-specific (STALL_DIAG: concentrated in about 10 windows).

Still to do: the SEL re-rank and the candidate cells (C2 c11/c12, C4 c15/c16) under the flagged evaluator with the final profile; the SEL margin vs Thr against the ensemble spread.

### 1n. W3 SEL descriptive report (c960ee6c, SEL_REPORT16.json): reconciled and spot-checked: CONFIRMED
- Coordinator query: c09 final Thr-rebuffer z is 9.81 (W3) vs 8.96 (my 16:22Z). The cause was my bug, not W3's.
  - analysis14 `_metric` reads the primary metrics from `score['primary']`. My per-window member averaging (`v/gate_sel.py`) averaged only the top-level numbers and took the nested dict from member 0, so my 'final' primaries were member 0's.
  - W3's `merge_seeds.mean_dict` recurses into nested dicts. Fixed in `v/gate_sel.py` (recursive mean).
  - Seed, B, row sets and member choice were the same on both sides (seed 14050, B 10000, members 0 + 2 averaged per window, the same committed rows).
- After the fix, every z matches W3's report to 2 decimals:
  - c01 final: Thr reb 9.40, min 4.87.
  - c09 final: Thr reb 9.81, min 4.78.
  - Spot checks: c11 (C2a) final, Thr reb 9.63, RMPC reb 22.61, Fugu Yin 4.81, Fugu reb 21.43, 10/10. c02 none, Thr reb 7.23, RMPC reb 20.26, Fugu Yin 4.94, 10/10, with secondary_ok False (gate_holds False), matching W3's `sec`.
- My 'none' results (single run) were not affected by the bug.

## 2. Candidates

### C2 browser-aware risk calibration (claude/r16-c2)
- Registered before running, with at most 2 parameters: CONFIRMED.
  - The registration 9b6d3bf8 (11:25:37Z) comes before the code (bb2565b5, 11:40Z) and the result (a833db8c, 11:43Z).
  - The parameters are o and c, each with a fixed fit rule.
- Off by default and bit-identical when off: CONFIRMED.
  - `tests/test_browser_risk.py`: 5 passed here, with real torch 2.15.0 and numpy 2.5.3 (cbeea939).
  - `frozen.verify(R15) == []`; tree b92fedba.
  - The top-level `fcabr/*.py` files are unchanged against ba7aae4c. The edits are only in `fcabr/pipeline/{screen,manifest}.py` and the new `fcabr/variants/`, and the manifest hashes none of these.
- CONCERN (gain size): o = 19 ms and c = 0.96 are small next to the members' noise (1d). The stall gain has not yet been shown under the ensemble.
- CONCERN (circularity): C2 adds a request overhead in the planner, and the evaluator adds a request overhead in the sim for the same mechanism, so the evaluator may reward C2 by construction. W3's V4 handles this: c11/c12 are also scored without the overhead group. I will check when those rows land.
- Claim 1 (on calib300 slow ML requests the browser under-covers P05/P20 more than the sim does, in both halves): CONFIRMED.
  - I re-ran C2's `extract.py` and `analyze.py` with real torch 2.15.0 (C2 used a numpy stand-in) on the browser logs rebuilt independently.
  - All of COVERAGE.json reproduces exactly: 17159/17275 decisions replay identically, 17100 rows, A 5426 requests / 101 windows, B 5310 / 99.
  - Browser minus sim, 95% CI: A P05 [.004, .014], P20 [.022, .044]; B P05 [.004, .014], P20 [.024, .046].
- Claim 2 (o = 0.0188 s and c = 0.96, fitted on A, cut the browser - sim P20 gap on B from .0354 to .0132; P05 not significant): CONFIRMED as computed, with a CONCERN.
  - The C2b - none change in the gap on B has CI [-.041, -.0003] for P20 (barely excludes 0) and [-.013, +.005] for P05.
  - The result depends on how the sim is aligned in time, as C2 disclosed. |browser - sim| on B for P20, none / C2a / C2b:
    - shift -0.5 s: .079 / .065 / .031
    - shift 0: .035 / .022 / .013
    - shift +0.5 s: .015 / .001 / .034. Here C2b over-corrects and is worse than none.
  - So the P20 gap is real at every shift, but whether c = 0.96 is the right size is not settled. C2a (overhead only) improves on none at every shift for P20.
- Claim 3 (off by default and bit-identical when off): CONFIRMED with real torch (above).

### C3 startup feasibility cap (claude/r16-c3)
- Registered before running, with at most 2 parameter values: CONFIRMED.
  - LEDGER_C3 at 564d3c81 (11:47:21Z) comes after the diagnosis (cea7cf61, 11:46:52Z) and before any candidate run.
  - beta takes two values, 1.0 and 0.8. K = 3 is fixed.
- CONCERN (B not clean for C3): STARTUP_DIAG used all 200 slow windows, A and B. Its example windows come from both halves: 793, 1305, 2998 and 4205 are in A; 100451, 4704, 213 and 1523 are in B. The mechanism was then designed from that diagnosis, and the kill rule is judged on B. So B is not an untouched validation half for C3. Its SEL result under the evaluator is the cleaner test.
- CONCERN (ceiling): ML startup is already ahead of Thr at startup (paired -0.045 s per window, z -1.24). The ML's total startup stall is 37 s over 200 slow windows. Even removing all of it cuts the slow mean rebuffer ratio by roughly 0.18 s per window, which is small but comparable to the ML - Thr gap. A partial cut is likely within the ensemble noise (1d).
- Stopped early (31d815c2, 11:56Z), with cells 13-14 withdrawn: CONFIRMED that the arithmetic holds.
  - Removing all ML startup stall gives 36.96 s / 200 windows / 101.3 s per window = 0.0018.
  - The cap-binding bounds are .0006-.0012. Both are at or below the ~0.0011 noise floor in 1d.
  - The package was not tested: it was withdrawn and nothing was run with it.

### C4 low-buffer refill rule (claude/r16-c4)
- Registered before running, with at most 2 parameter values: CONFIRMED.
  - d1ddf3a8 (11:57Z) holds the characterisation, the registration and the rules, and no candidate run.
  - B is fixed at 4 s. m takes two values: 0.20, fitted on A by a fixed rule, and 0, the ablation.
  - Minor CONCERN: B = 4 s and the list of starving windows come from all 200 slow windows (A + B), and kill (i) is judged partly on half B.
- Premise "the forecast P20 behaves like a median in the browser (delivered < P20 48% A / 50% B on low-buffer rung >= 1 decisions)": NOT REPRODUCED as a browser effect.
  - Method: `v/c4_p20_check.py`, run on C2's per-request table, which I re-ran with real torch, on the same subset: slow, k >= 4, rung >= 1, buffer < 4 s. A has 417 requests, B 423.
  - C4's x is bytes*8 / (end - start), a throughput that includes RTT and request overhead. It is compared with P20 of the forecast mean capacity over 2 s, which contains no RTT.
  - With C4's definition, the plain sim transport (no browser) is below P20 44% of the time on A (46% on B). The browser is at 48% (50%).
  - With the time to first byte excluded, the browser figure is 19% (21%), close to nominal.
  - With the planner's own transfer model (time > P20-path time, RTT included), browser exceedance is .19 (A) and .21 (B), against sim .17 and .21.
  - So m = 0.20 mostly compensates for RTT being missing from the rule's own comparison. It is not a browser debias.
  - The rule may still help: it compares size to P20 x segment with no RTT term. But it will act in the plain sim as well. The "m = 0 = no browser debias" ablation does not isolate a browser effect.
  - Any gain should be checked under the evaluator with and without the fidelity profile.
- Package (b381c3b2): off by default and bit-identical when off: CONFIRMED for the fcabr variant.
  - The C4 branch holds only `fcabr/variants/` and the test. I overlaid them on the frozen W6 tree (ba7aae4c).
  - `tests/test_refill.py`: 6 passed with real torch 2.15.0. `frozen.verify(R15) == []`, tree b92fedba.
- W3 sim port (`port/c4_port.patch`): off by default by construction. Every new branch is guarded by `srch_rf_B in lv`, `rf_ok` is None when off, and the run key changes only when the option is set. I did not run it here, because the pinned sim worktrees did not fit the disk allowance. W3's bit-identity preflight should cover it.
  - CONCERN (port faithfulness): the port reads P20 at the grid point nearest 2 s (`rates[q=0.2, argmin|grid-2|]`). The variant uses "the 0.2-quantile of the mean capacity over the 2 s horizon". W3 should confirm that the port and the fcabr variant make identical decisions on a few calib windows before scoring c15/c16.
- CONCERN (write-up): C4_RESULT still states that the P20 behaves like a median in the browser, and calls this consistent with C2's coverage gap. C2's gap is .20 (browser) vs .17 (sim) overall. The 48% figure is mostly the RTT definition (above).
  - C4's caveat that the evaluator must reproduce the P20 shortfall has the risk backwards. By C4's own metric the plain sim already shows 44%, so the rule will fire in the sim with or without fidelity knobs.
- Minor: the LEDGER_C4 package line is stamped 12:35:00Z, but its commit is 12:19:18Z.
- C4's correction (9f10214d, LEDGER 12:25Z, before any screen result): the premise is withdrawn as a browser effect. Mechanism and values are unchanged as registered, and c15/c16 are to be scored with and without the fidelity profile. CONFIRMED that it matches my check.
- C4's hygiene disclosure: its scratch git-archive of W1's realdash14 contained `stagedata/{reserve_fresh,holdout500,stageB500}*` and `results/stage/reserve_fresh`; C4 says they were deleted at 12:24Z.
  - The committed C4 tools (characterise, fit_margin, preview) open only `--logs/*.logs.jsonl.gz`, the split file, the C4 output dir and the W1 `stall_diag`/`score_rows` modules.
  - The committed outputs reference only calib300 window ids: 14 starving and top ids, n_slow_complete 200, all inside the split.
  - No sign of access. CONFIRMED as far as the committed code and outputs show; I cannot inspect C4's machine.

### R16 browser kit (claude/r16-browser-kit d8a4cde7): C1 + C2 + C4 as fcabr variants with one resolver: CONFIRMED
- Frozen tree unchanged.
  - `frozen.verify(R15) == []`, tree b92fedba.
  - `named.tree_sha256(<plain R15 name>)` returns the same frozen hash.
  - The only edits outside `fcabr/variants/` and the tests are 1-line changes in `fcabr/pipeline/{screen,manifest}.py` (resolver import), which the manifest does not hash.
- Tests with real torch 2.15.0: 17 passed (test_browser_risk 5, test_refill 6, test_buffer_margin 6). They include the bit-identity of the off path and of the wrapped path with neutral values.
- Each name resolves to exactly its registered parameters, all on the R15 base:
  - C1 `_bm0.3` / `_bm0.6`: margin_s 0.3 / 0.6, as registered in W3's LEDGER ('R16 SEL re-rank', c09/c10).
  - C2a `_bro0.0188`: overhead_s 0.0188, lower_rate_scale 1.0 (o only).
  - C2b `_bro0.0188_lrs0.96`: overhead_s 0.0188, lower_rate_scale 0.96. It is also shipped; it is registered, but the coordinator's list named only C2a.
  - C4 `_rfB4_m0.2`: buffer 4.0 s, margin 0.20, quantile 0.2, horizon 2 s. `_rfB4_m0` is the registered ablation.
  - Variant names are unique across families (checked by the resolver).
- Identity with the source sessions:
  - `refill.py` = C4 b381c3b2 except the configs path (configs/refill/).
  - `browser_risk.py` = C2 02e9d350.
  - `buffer_margin.py` is a port of W3's `srch_bm`. In the sim the lever is `rebuild_state(K, k, max(0, buf - bm), ...)`, where ptr = k and nmax = k - 1 do not depend on buf. fcabr's `BatchSearch.values` derives the unplayed range from s.buf. So replacing state.buf while playing is equivalent. Only the planner's state changes; the record, fastSwitch, ABANDON mirror and log keep the measured buffer.
- Note: C4's earlier port concern (P20 at grid point vs mean over 2 s) applies to W3's sim port, not to this fcabr variant. The browser kit uses the fcabr variant, which is the registered definition.

- W3's C1 parity check (LEDGER 14:26:00Z): fcabr bm vs the W3 sim c09 on 8 SEL windows is 8/8 identical, and the margin changes 6/8 rows against plain. This is consistent with the equivalence argument above.

### Browser screen of the candidates (DECISIONS 14:20Z, ff363cb6): advice before W1's plan
- In-sample risk.
  - C2a's o and C4's m were fitted on calib300 half A. C4's B and its starving-window set came from all of calib300. C1 has no calib fit.
  - A screen on calib300 windows is therefore optimistic for C2 and C4. Their gain would be measured on the windows they were tuned to; C4's kill rule (i) even counts stall on its own pre-selected windows.
- Recommendation:
  - The primary screen windows should be burned rp13/rp9 windows NOT in calib300, and not in the 67-window CONF overlap.
  - Report calib300, if played, separately, with half B as the less-contaminated subset.
  - Use the R15 control's run-to-run spread, against its calib300 run, as the browser noise floor.

### W1 browser screen plan and lists (claude/r14-w1 8fd254a9): checked BEFORE the run (`v/screen_lists_check.py`, identity lists only)
Method: only window names and recordings were read, from W3's `browser14/lists/reserve_fresh.json`, `cand15/lists/conf.json` and the calib300 lists. No rows, traces or outcomes.
- reserve_fresh: 0 primary windows and 0 recordings shared. CONFIRMED.
- holdout500 / stageB500: disjoint by construction. They are dev14 windows (weeks holdout14b and stageB14); the screen uses rp13 and rp9 only. CONFIRMED.
- calib300: 0 windows and 0 recordings shared (W1's and W3's calib300 ids agree). CONFIRMED.
- The lists are consistent: `screen_primary_{rp13,rp9}.json` ids equal the meta ids (160 + 72); 232 unique names, 188 recordings; every recording field equals its name prefix. The classes are 29 'slow' and 203 'near_slow(1.5x)', as stated.
- CONF: CONCERN, must be fixed before the run.
  - 10 primary windows ARE R15 CONF windows (by name), and 14 share a CONF recording (12 recordings).
  - 5 of the 29 strict-slow windows are CONF windows: rp13 473, 1087, 3859, 4127, 4235.
  - Dropping the 14 by recording leaves 218 windows: 24 strict-slow and 194 near-slow, over 176 recordings.
  - Drop list (week, i): rp13 473, 980, 1087, 3799, 3859, 4127, 4196, 4235, 4348, 4525, 5999; rp9 434, 499, 1435.
- CONF definition: CONCERN. R15 `conf.json` (600 windows) overlaps calib300 by 28 windows / 31 recordings, not the 67 that DECISIONS 05:50Z cites for 'the already-read CONF lists'. So there may be further CONF-type lists (for example R14's). W3 should name every list that counts as CONF, and W1 should drop by recording against all of them.
- Near-slow rule (m8 < 2250 or median < 9000): NOT VERIFIED here, because the rp13/rp9 trace cache (windows6 npz) is not in git. W1 should commit the per-window m8 and median, so the class assignment can be re-checked.

Pairing and metrics (plan):
- Pairing is good. All 7 arms play the same windows in one run (mahimahi replay of the same trace). The primary metric per DECISIONS is candidate - R15 rebuffer, paired by window, with a recording-clustered bootstrap.
  - R15 is replayed fresh, so this CI already contains the browser run-to-run noise of both arms. A separate R15-vs-R15 noise floor is useful but not required for an honest CI.
- Power: CONCERN. Only 24 strict-slow windows remain.
  - On calib300 the ML's browser rebuffer on normal windows was 0, and near-slow windows sit between the two. Most near-slow windows will show 0 stall for every arm, so the pooled primary set has little power for a stall difference.
  - Recommendations: register before the run (a) the pooling (strict + near together, per-stratum descriptive) and (b) the 'noise' in the kill rule (for example, the 95% CI of candidate - R15 must exclude 0 in the favourable direction). Play the SECONDARY calib300 slow set as well. It is in-sample for C2a and C4, but it has 200 slow windows, and its half B is less contaminated.
- Missing windows: the 3-attempt rule is not applied. Analyse complete cases per pair (candidate, R15) and report missingness per arm, so a candidate cannot gain by losing hard windows.
- Selection: 4 candidates with best-of picking means the winner's estimate is biased upward. This screen only selects; confirmation needs new data (DECISIONS 09:00Z).
- Browser rho per candidate needs W3's sim twin rows for the screen windows; they must be produced (plain sim15) before rho can be reported.

- Final lists and kit, before the run (W1 973366ab + f7ad50e5; W3 cae3c248; DECISIONS 55a781c9): CONFIRMED.
  - PRIMARY is 218 windows (rp13 149, rp9 69), 24 strict-slow + 194 near-slow, 176 recordings. It shares 0 windows and 0 recordings with R15 CONF (conf.json), reserve_fresh and calib300. The list files equal the meta.
  - `calib300_halfB_slow_ids.json` (99 ids) equals W3 split B ∩ slow exactly.
  - W1's fcabr variants and tests equal claude/r16-browser-kit d8a4cde7 byte for byte, apart from 5 committed `__pycache__/*.pyc` files. Those are harmless, because Python recompiles a stale pyc, but should be removed. The top-level `fcabr/*.py`, `fcabr/pipeline` and `fcabr/configs` are identical to the kit.
  - decider14: a variant's frozen BASE must pass verify. It builds via `named.build_named` and logs config, tree_sha256 (the variant identity hash), base and the variant flag. The report refuses logs without them (plan).
  - Arms: r15 with ML + Thr + BOLA in one session set; c1a, c1b, c2a and c4 are ML-only. That is 7 arms on the same windows.
  - The analysis registered in DECISIONS 55a781c9 before any run covers my points: pooled primary, recording-clustered B=4000 seed 16, complete-case pairs, the pass rule (a)-(d), winner bias disclosed.
  - CONF-type union (W3 48e223fd, LEDGER 14:37:34Z): R15 `cand15/lists/conf.json` (600 recordings) + R14 `devweek14/lists/confirm14b.json` (1061 windows / 896 recordings).
    - I recomputed it: the union is 1,496 recordings, exactly r15 ∪ confirm14b.
    - The final 218 windows sit on 0 union recordings (0 on confirm14b). CONFIRMED: the screen is clear to run from the checker's side.
    - The '67' of DECISIONS 05:50Z is reproduced by no W3 list (conf.json vs calib300 = 28 windows, 36 calib300 windows on CONF recordings; confirm14b vs calib300 = 0). It should be corrected as a disclosure figure; it does not affect the screen.
- W3 sim twin rows for the screen (4fa4a30c, LEDGER 14:42:20Z), registered before any twin row: the lists are CONFIRMED.
  - `w1scr.json` (218) equals W1's final primary names. `calib_slow.json` (200) equals calib300 A+B slow.
  - Arms: 4 comparators and 5 ML configs from kit d8a4cde7. Profiles: none_j0..4 and final_j0..4.
  - runner16w has the fail-safe preflight.
- windows4_dev extension (DECISIONS 14:50Z amendment; W1 55f74a10 `screen_primary_w4dev.json`): CONFIRMED, clear to run (`v/w4dev_check.py`).
  - Integrity: 392 windows over 300 recordings. Names equal `windows4_dev.npz` names[i]; the npz sha matches (ec18663f); the dev4 id list equals the list.
  - Slow rule: m8 and median recomputed from the dev traces with draw14's own `slow_features` match W1's meta, and all 392 pass `draw14.is_slow`.
  - Completeness: they are ALL strict-slow windows of windows4_dev (392; none was removed by the reserve_fresh-recording exclusion). Complete, not cherry-picked.
  - 0 shared recordings with: the CONF union (1,496), reserve_fresh, holdout14b, stageB14, SEL, D300, calib300, windows4_test, and the 218 rp13/rp9 primary windows.
  - windows4_test was checked with its `names` array only; no traces were read.
  - train6: its names are not in git (windows6_train6.npz is a local cache). It is disjoint by construction: train6 is Puffer 2022-01-01..14, windows4_dev is 2022-03-01..07, and a Puffer recording is one session. Not checked by name.
  - Note: the pooled primary of 610 is now 64% windows4_dev, which is Puffer 2022 rather than the 2023 rp13 week. The registered per-source reporting matters. A candidate whose gain comes from one source only should be read with that in mind.
- W1 e575f4ec (15:07Z, run launch): the dev4 loader pins windows4_dev.npz to the verified sha256 (ec18663f...) and refuses any other file. The sparse checkout adds only `datasets/puffer/windows4_dev.*`; windows4_test is never fetched by workers. CONFIRMED. At 15:25Z the screen is running (29 `claude/r14-w1-screen-*` branches).

### C1 planner buffer margin: SEL VMAF cost (W3 2dad8e31, descriptive, sim-untrusted): REPRODUCED exactly (`v/c1_vmaf.py`, cell rows only)
- SEL 1200, paired per window against c01 (final = members 0 and 2; none = plain sim15, with c01 none = sel_s2d). Window bootstrap 2000, seed 14.
  - bm0.3: dVMAF -0.059 [-0.081, -0.038] final, -0.076 none. dRebuf +0.0001 / 0.0000.
  - bm0.6: dVMAF -0.107 [-0.135, -0.080] final, -0.112 none. dRebuf +0.0003 / +0.0001.
  - The cost falls on slow windows (bm0.3 -0.14; bm0.6 -0.25); normal windows gain slightly.
- VERDICT on C1 bm0.6 (c10): KILLED by W3's own registered rule ('R16 SEL re-rank' 11:18:34Z: c09/c10 killed if pooled VMAF is lower than c01's by more than 0.1). The VMAF loss is over 0.1 under both profiles. W3's LEDGER calls this a 'recommendation for delta 0.3'; it should be recorded as a kill.
  - In the browser screen, c1b (bm0.6) is also expected to fail screen rule (b), VMAF loss <= 0.1, unless the browser VMAF cost differs.
- Note: neither margin lowers sim stalls. A stall benefit, if any, must come from the browser.
- C1a (bm0.3, c09): other 9 primaries, independent check with the registered analysis14 (sha 19fbb188, file of main 6f48192f; B 10000, seed 14050; `v/gate_sel.py`).
  - Pipeline check: R15 c01 on plain SEL (sel_s2d + committed plain comparators) reproduces DECISIONS 02:55Z exactly: 10/10, min z 4.35 (Fugu Yin), Thr rebuffer z 7.41.
  - Under 'none' (plain sim15; c09 none_j0 + committed plain comparators): 10/10 Holm-rejected, gate_holds, secondary_ok.
    - z: Thr Yin 17.59, Thr reb 7.81, Thr VMAF 18.34; BOLA Yin 18.79, VMAF 23.73; RMPC Yin 34.57, reb 20.53, VMAF 19.90; Fugu Yin 4.29, reb 21.27.
  - Under 'final' (the registered evaluator; W3 31781476 comparator rows runs/m/r16sel_comps_j0/j2; members 0 and 2 averaged per window):
    - Sanity: the final comparator rows differ from the plain ones on about 55% of windows, and j0 vs j2 differ on all 1200.
    - C1a (CORRECTED 16:35Z, see 1n): 10/10 Holm-rejected, gate_holds, secondary_ok. z: Thr Yin 18.44, Thr reb 9.81, Thr VMAF 18.70; BOLA Yin 20.07, VMAF 24.33; RMPC Yin 35.43, reb 22.89, VMAF 20.86; Fugu Yin 4.78, reb 21.33.
    - R15 c01 reference, same rows (corrected): 10/10, min z 4.87 (Fugu Yin), Thr reb 9.40.
    - The first version (16:22Z: Thr reb 8.96, min z 4.80; c01 8.78 / 4.90) was wrong. My averaging took the nested `m['primary']` dict, from which analysis14 reads the primaries, from member 0 only. The verdict was 10/10 either way.
  - VERDICT C1a (bm0.3): survives the registered C1_kill. The other 9 primaries are all Holm-rejected under the evaluator (and under the plain sim), and the VMAF loss of 0.059 is within 0.1.
    - Caveat: under 'final' the comparators are over-stalled on normal windows (1m). The pass does not depend on that, because it also holds under 'none'.
- W3 bc0f2511 (15:48:18Z): c10 is recorded as KILLED under the registered rule, correcting the 15:3xZ entry. CONFIRMED. c09's other-9-primaries part is pending the comparator rows.
- W3 dev4 twin rows (2198992d, LEDGER 16:24:00Z): CONFIRMED.
  - The `cand15/lists/dev4.json` positions and names equal W1's 392 windows4_dev windows.
  - The twin npz (r16-w3-dev4data, sha 1080344584f14ed9) has the same 392 names, and its cap and rtt traces are identical to `windows4_dev.npz` at those positions.

### Browser screen verdict: independent calculator ready (`v/screen_check.py`)
- It scores with W1's `score_rows.score_window` (the shared scorer); everything else is independent:
  - all `claude/r14-w1-screen*` refs, with identical log blobs counted once;
  - window names from the companion rows files;
  - dedupe by first start time per (arm, window);
  - complete-case pairs;
  - a recording-clustered bootstrap, B 4000, seed 16;
  - rules (a)-(d) of DECISIONS 55a781c9; c1b descriptive.
- It was validated end to end on the partial screen data, 17:40-18:00Z. Interim numbers are deliberately not reported while the run is incomplete; the verdict follows W1's report.

### A8 identity table (DECISIONS 17:50Z): registered by R16-V in `pipeline/r16/A8_IDENTITY.json`
- From kit d8a4cde7, with base tree b92fedba. tree_sha256 per label:
  - r15: b92fedba... (frozen manifest)
  - c1a (bm0.3): ec974277...
  - c1b (bm0.6): a54f53f1...
  - c2a (bro0.0188): 7b9b87bb...
  - c4 (rfB4_m0.2): 4f1c1a39...
- Identical when computed on W1's fcabr tree. The table depends only on config identities, not on any screen outcome.

### R16-V disclosure: screen outcome values seen before the 17:50Z 'nobody has read' entry (preserved, not opened again; coordinator 17:50Z)
- What I read, timed from the file mtimes (my first message to the coordinator estimated ~17:45-17:55Z, which was too late; these are the correct times):
  - ~17:31-17:32Z: the output of the validation run that ended 17:31:09Z (per-candidate aggregates on partial PRIMARY/SECONDARY, with degenerate CIs).
  - ~17:35Z: the output of the bug-fixed re-run that ended 17:34:53Z. That output was printed into my session, not into a separate file; its JSON is screen_trial.json. It held per-candidate aggregates with real CIs and rule (a)-(d) flags.
  - Both reads are before the 17:48:21Z DECISIONS commit and before the coordinator's 17:48:53Z message reached me.
- Preserved files, untouched from now on. Content kind only, no values given:

| path (scratchpad = /tmp/claude-0/-home-user-fc-abr-ml/c52bd36f-2cf4-529b-8b0c-2da526e6aaac) | sha256 | bytes | mtime (UTC) | content kind |
|---|---|---|---|---|
| scratchpad/screen_trial.json | 308038e9606d5d36d93deae943d2df39295849d95dd4abcadf17db8bb9045ea3 | 3795 | 2026-11-06 17:34:53 | per-candidate aggregate screen outcomes (partial data), fixed-run JSON |
| tasks/bcjm0rbak.output | e245ee7df589873c73e01a6b0763a48cba557cabe7b2f01a517cd0b6af01f12b | 3417 | 2026-11-06 17:31:09 | stdout of the first value-producing run: per-candidate aggregates, degenerate CIs |
| tasks/bnobmyfk1.output | 5fea0ca5bb14816fd5af4ac58cf10d2f81d2e835aa28f1f71636ac66af85a32c | 501 | 2026-11-06 17:27:13 | import-error traceback only (no outcome values) |
| scratchpad/screen_trial.tmp/ (842 files) | (directory) | 41157961 | newest 2026-11-06 17:34:33 | raw copies of screen event-log files (scorer inputs) |

- None of this was shared, committed (beyond this metadata) or sent.
- R16-V's role from here (coordinator 17:50Z): outcome-INDEPENDENT items only (the A8 table; mechanical review of W1's kit fixes). The verdict sign-off, the C4 kill check and the screen recompute move to a fresh blind checker, R16-V2. R16-V gives no screen-derived impression to anyone.
- My calculator `pipeline/r16/v/screen_check.py` was committed in d8f64e1c (17:27:05Z) and last changed in 02cf5c8a (17:35:06Z). R16-V2 should not use it.

### A7 branch inventory (W1 b024a02d): mechanical review (outcome-independent: git plumbing, file names and sizes only)
- Coverage: all 75 verdict branches are listed (screen 0-28 and 43; screen2 0-29; screenR 29-42 and 44). Not listed: screen-smoke-0 and screen-test-0. They are not verdict inputs and should be named as excluded.
- Tips: 60 of 75 match `git ls-remote` at 18:10Z. Screen2-15..29 have moved on since the inventory (the SECONDARY was still finishing). DEFECT, to fix before the verdict: re-take the inventory after the SECONDARY is complete, or have the report pin and record the tips it reads (A1 requires the tip SHAs).
- Kit ancestry: e575f4ec (launch kit) is an ancestor of all 75 verdict tips (f7ad50e5 too). Only screen-smoke-0 and screen-test-0 lack it.
- Stage ancestry:
  - The only stage branch in any verdict tip's ancestry is `claude/r14-w1-stage-smoke20-retry9` (75/75). It is an ancestor of the kit e575f4ec itself, so it is inherited by construction, not introduced by any screen worker. smoke20 is burned (R15 blind smoke test on burned windows).
  - No reserve_fresh, holdout500 or stageB500 stage branch is an ancestor of any screen tip.
  - A7's literal 'no stage-branch ancestor' therefore fails for every tip, but only through the kit. Recommend restating it as 'no protected-set stage branch in the ancestry', which holds.
- Inherited files (in every screen tree, from W1's main line before the kit; names and sizes only):
  - `realdash14/stagedata/{holdout500,stageB500,reserve_fresh,smoke20}{.json,.npz,_ids.json}`: trace INPUTS and id lists, not outcome rows.
  - `realdash14/results/stage/reserve_fresh/rows.jsonl` (2.2 MB, already unsealed at R15) plus gate/verdict files.
  - `realdash14/runs/stage/smoke20_retry9.*`.
  - No holdout500 or stageB500 outcome rows are reachable from any screen tip.
- Worker exposure: the launch sparse paths (`pipeline/realdash14/launch/sparse_paths.txt` at e575f4ec) include `/realdash14/`, so every screen worker's checkout held those stagedata traces and the reserve_fresh rows on disk.
  - The screen code reads only `runs/screen` and the lists; there is no sign of access.
  - For A11 ('fresh containers with the sealed inputs absent'): the confirmation kit must exclude `/realdash14/stagedata/` and `/realdash14/results/stage/` (and `/realdash14/runs/stage/`) from its sparse paths, or build from a tree without them. CONCERN for the confirmation, a disclosure for the screen.
- A7 m9: none of the 118 non-screen `claude/r14-w1*` branches (claude/r14-w1 and every stage, calib and other branch) carries any `realdash14/runs/screen` path. CONFIRMED. Branches of other sessions were not scanned.

### W1 kit fixes for A1-A9 (43960e16): code review (outcome-independent; R16-V does NOT sign off the verdict)
Read: `screen_report.py`, `screen_verdict.py`, `tests/test_screen_verdict.py`. Ran: the synthetic tests (2 passed). No screen data was read.
Conforms:
- A1: per-branch fetch with return codes; tips, report commit, command and list/script hashes recorded; refuses on unclassified missing (arm, window), identity failures or a wrong window count.
- A3: one source branch per window (screen-K if complete, else screenR-K), and the source and tip are recorded.
- A2: worst-of-7 imputation of ARM failures for rebuffer and VMAF; persisting HARNESS failures excluded pairwise; the candidate fails if its ARM failures exceed R15's; complete-case result as a sensitivity.
- A4: (a) on the CI; (b), (c), (d) on points; (c) on the triple-complete set; a missing or incomplete SECONDARY counts as INCOMPLETE, not a fail; the advancement N = ((2.5 + 1.2816) x sd / |ub80|)^2 on strict-slow windows, with no advance if ub80 >= 0 or N > 1200.
- A5/A9: DESC = {c1b} plus the default c4 until the C4 kill clears; asserts 610 / 200 / half-B 99; rp_218 / w4dev_392 groups with a heterogeneity line.
- A6: start offset, wait_ms and decision latency per label x host (cpu_busy is not logged, which is disclosed).
- A8: the identity must equal the registered table, which is passed via --identity-table (use pipeline/r16/A8_IDENTITY.json at 51de5ef0).
- The slice mapping k = j % N equals play14's `--slice` (j % N over the week list).
DEFECTS (to fix before the verdict):
1. MAJOR: first_rung_mismatch drops WHOLE windows from every analysis (`values()`), and the mismatch is computed over all 7 arms, Thr and BOLA included.
   - In analysis14 an all-arm first-rung drop is only a registered sensitivity (`drop_first_rung_mismatch`, default off; DECISIONS 20:35Z).
   - The comparators legitimately start below the ML's fixed rung 2 on ultra-slow links (STARTUP_DIAG, burned calib300 data). So the default exclusion removes the slowest, most stall-relevant windows from the primary.
   - Fix: run the identity/integrity check on the ML arms only (r15 vs candidates must share segment 0). Keep the all-arm drop as a reported sensitivity only. Report the count.
2. classify(): error-only rows are always marked started=False, and HARNESS is matched by substrings including 'port ' and 'mm-'. 'port ' also matches 'import', 'report', 'support', 'transport'.
   - An arm failure with no log and such an error text would be classed HARNESS and re-played, which gives it a second chance and works against A2's intent.
   - Fix: HARNESS only on positive evidence that no media request was made (the session log is present with zero requests, or an explicit pre-playback error code). Otherwise ARM, or UNCLASSIFIED and refused. Tighten the patterns.
3. Provenance input hashes omit the scorer and its data: score_rows.py, score_session.py and the onscreen module, and pipeline/r14/media/{vmaf,ssim}_table.json. Add them (A1).
4. Tests do not cover classify(), the first-rung handling, single-source selection (complete screen-K vs screenR-K), the advancement-N computation, or an incomplete SECONDARY. Add synthetic tests for each.
5. Minor: the inventory/tip pinning defect from my A7 review is resolved by recording tips at report time (A1). The verdict output should echo the tip map.
6. Minor: `row_sha256` hashes json.dumps(win), which will not match a blind-run row_sha256 computed elsewhere. It is moot here (non-blind, 0 checked) but should not be reused for the confirmation kit unchanged.
Live mechanical test (coordinator 17:57Z: burned smoke branch only; provenance fields read, no outcome values; the smoke windows.json files were deleted unread):
- `screen_report.py --set primary --smoke` on claude/r14-w1-screen-smoke-0 (tip d343dd8c) runs. Fetch rc OK, 1 branch found, 0 missing, tip recorded, row_sha256 checked 10 / mismatch 0. Unplayed (arm, window) pairs are UNCLASSIFIED and cause REFUSED.
- Identity enforcement (A8): with R16-V's table there are 0 identity failures. With the c2a tree_sha256 tampered, exactly the c2a sessions become IDENTITY_FAIL and the report adds 'identity failures present' to its refusal reasons. WORKS.
Follow-up W1 e190b61f: CONFIRMED.
- `realdash14/lists/A8_IDENTITY_51de5ef0.json` is byte-identical to R16-V's registered file (sha256 cd2e8bcc...), and the report accepts the `labels` wrapper.
- The A7 restatement (no protected-set stage ancestor; smoke20-retry9 via the kit; smoke-0 and test-0 excluded) and the tip pinning match my A7 review.
- The A1 line reconciliation counts presence only.
Open at e190b61f: defects 1-4 above (first-rung whole-window drop; HARNESS classification; scorer/media hashes; missing tests).
- The coordinator adopted defects 1-3 as binding clarifications in DECISIONS 18:02Z, before any outcome was read: first-rung check on the ML arms only, with the all-arm drop as a sensitivity; HARNESS only on positive evidence of zero media requests; scorer and media-table hashes in provenance.
- W1 85a027ec (DECISIONS 17:59Z binding required-N): mechanically CONFIRMED.
  - N_req = N_obs x ((2.5 + 1.2816) x SE_boot / |ub80|)^2, with SE_boot the SD of the recording-clustered bootstrap distribution of the strict-slow ML-Thr mean, and ub80 its one-sided 80th percentile; no advance if ub80 >= 0.
  - N_obs x SE_boot^2 equals the per-window variance times the clustering design effect, so this is the per-window formula corrected for clustering.
  - The per-window-SD N is kept as descriptive.
- W1 1835cc6f, fixes for defects 1-4: CONFIRMED (code read; tests run with real deps: 7 passed; no screen data).
  1. First rung: `ml_first_rung_mismatch` runs over the ML arms only (r15 and the candidates, status ok). The all-arm drop is now a reported sensitivity (`drop_all_arm_first_rung_mismatch`), and its count is in provenance.
     - NEW, unregistered: the verdict REFUSES if more than 2% of windows have an ML first-rung mismatch. It is sensible, because all ML configs share the base's fixed segment-0 rung so mismatches should be about 0, but it should be registered in DECISIONS.
  2. classify(): HARNESS only on `zero_media` (a log with zero requests) or play14's three explicit pre-playback phrases ('no result', 'late start', 'lane start-up'); ARM if started or on the 1100 s timeout; otherwise UNCLASSIFIED, which refuses.
     - My adversarial cases: 'ImportError ... import ...' -> UNCLASSIFIED; 'report failed: transport closed' -> UNCLASSIFIED (both were HARNESS before); 'did not finish' -> ARM; zero-media log -> HARNESS. Correct.
  3. Input hashes now include score_rows.py, score_session.py, onscreen.py and the vmaf/ssim tables; the tip map is echoed in the verdict output.
  4. Tests: classify, ML-only first rung, single-source choice never mixes, refusal on more than 2% ML mismatch, the SE_boot required-N formula (checked to 1e-6 against N_obs x ((2.5 + 1.2816) x SE_boot / |ub80|)^2, with the descriptive N kept), and an incomplete secondary giving secondary_incomplete = True with no winner.
- Mechanical review complete: no open defects at 1835cc6f except registering the 2% refusal threshold. This is not a verdict sign-off (R16-V2).
- Follow-up: W1 085d9b6e (R16-V2's T2 clarifications; R16-V2's scope) dropped the `git`/`show`/`sha` helpers from screen_report.py, which would have crashed the report at run time. W1 75187ae4 restored them and added an end-to-end report test on the kit smoke branch.
  - 1835cc6f itself had the helpers, so my confirmation stands.
  - My review of 1835cc6f had run only the unit tests, not the full report. That gap is now covered by W1's end-to-end test.
  - At 75187ae4 the 9 tests pass (including the end-to-end smoke run).

## 2b. Confirmation-source inventory (W3 a3fa477c, CONF_SOURCES16.md, metadata only): Option A CONFIRMED never-read
- Each draw file's actual picks:
  - draw9: confirm9 2023-05, test9 2024-06.
  - draw_rp9: 2024-07.
  - draw_rp10: 2024-04.
  - draw_s11: 2024-08 (2024-12 skipped as incomplete).
  - draw_r13: confirm13 2023-11, test13 2023-02, rp13 2023-12.
  - draw_devweek14: 2024-05.
  - All of these are on W3's 'already used' list.
- draw_r13's `never_read` (17 months) minus the r13 picks and devweek14 leaves exactly the 13 Option A months: 2022-05, 08, 10, 12; 2023-04, 06, 07; 2024-02, 03, 09, 10, 11, 12.
- The only other mention of an Option A month in R14+ code is a dummy draw in `gate_r14_selftest.py` (a self-test fixture written to a temp file), not a real draw.
- Not checked: whether any older pre-R9 study (p4-p8, PREREG3-6) used a first week of these months. W3's list attributes 2022-02/03/04/06/07/09/11 and 2023-01/03 to those, and draw9's never_read (22) is the earliest consolidated list I can see.
- Option B (2025-01..2026-10) is outside every draw universe in the repo. Its caveat about newer Puffer software is fair.

## 3. Data hygiene
- R16-V minor note (15:55Z): a `git grep` over W1's `realdash14` tree, searching for the analysis14 hash, printed one line of `results/stage/reserve_fresh/gate.json`: its `analysis_sha256` field, a hash only. No outcome or row was shown, and the reserve_fresh aggregates are already public (R15_RESULT). Future greps exclude `results/stage/`.
- R16-V self-disclosure (15:35-15:45Z).
  - What happened: while fetching W3's SEL rows for c01/c09/c10, my script concatenated EVERY `.jsonl` in each `r16-w3-sel-*` branch tree. Each branch carries the whole repository, so this included R15 CONF rows (`pipeline/r14/w3/cand15/runs/m/conf_r15_r150k76/`) and older rounds' confirm rows. They went into scratch files.
  - What was read: no protected content was printed, parsed or analysed. The script ran `wc -l` and parsed line 1 of each concatenation, which came from `abr_v2/evidence/hard/guarantee_dev.jsonl` (not protected); that parse failed with KeyError 'm', so nothing was printed.
  - Outcome: I stopped the job and deleted the scratch files within about 10 minutes. No number derived from CONF exists in any R16-V output. From here on, rows are fetched only from the cell's own rows directory.
- W3's R16 diffs (df682c6b^..) and C2 (origin/main..claude/r16-c2) contain no reads of CONF, reserve_fresh, holdout500 or stageB500 rows or lists. CONFIRMED as of 11:50Z. C3 (origin/main..claude/r16-c3, 564d3c81) and C4 (d1ddf3a8..9f10214d) are clean too (see the C4 hygiene note).
- Note: claude/r14-w1 holds `realdash14/results/stage/reserve_fresh/rows.jsonl` and `realdash14/stagedata/stageB500*.npz`. Any session that checks out or copies the whole W1 tree must not read them. C2's cbeea939 copied only the W1 fcabr subtree, which is fine.
