# R16-V2 checks (blind independent checker)

Session: R16-V2. Branch claude/r16-v2. Times UTC, 2026-11-06.

## §0 Blindness record
- Read so far: main DECISIONS.md (14:20Z–17:52Z entries), pipeline/r16/AUDIT_R16_PRE_VERDICT.md; claude/r14-w1 kit code
  (screen_run.sh, screen_report.py, screen_verdict.py) and results/r16/A7_branch_inventory.txt (names/SHAs/counts only);
  claude/r14-w3 LEDGER.jsonl lines 486–517 and r16/c4_kill16.py (code only, no C4_KILL16 output exists yet at de11f0aa).
- NOT fetched: any claude/r14-w1-screen*/screenR*/screen2* branch. No screen outcome value seen. No R16-V scratch or screen_check.py read.

## §T3 tolerance (registered BEFORE any screen or W1 verdict output is seen)
My calculator is my own code: it parses the raw .logs.jsonl.gz session logs and scores rebuffer ratio and VMAF itself
(the registered scorer score_rows.score_window is used only as a separate cross-check, reported apart).
Agreement with W1's screen_report/screen_verdict output requires ALL of:
1. Sets: identical per-(arm, window) presence, source branch (A3), failure class (harness / arm, A2) and counts per arm. Any difference = defect.
2. Per-window values: |Δ rebuffer_ratio| ≤ 1e-6, |Δ vmaf_mean| ≤ 1e-4 on every (arm, window).
3. Pooled point estimates (each candidate−R15, ML−Thr, per group): |Δ mean rebuffer| ≤ 1e-6, |Δ mean VMAF| ≤ 1e-4.
4. Bootstrap CIs: implemented to the registered spec (recording-clustered, B 4000, seed 16, percentile). If the RNG draw order is the same,
   endpoints must match to ≤ 1e-9; otherwise |Δ endpoint| ≤ 0.10 × CI half-width. I also report a second seed as MC-error estimate.
5. Decisions: identical pass/fail on each of (a)–(d), the A2 arm-failure rule, A4 ADVANCE (sign + required N), and the winner.
   Required N (A4): |Δ| ≤ 1% (or ≤ 5 windows). If a rule's statistic sits within the MC tolerance of its threshold, it is flagged
   BORDERLINE and reported, not silently resolved.

## §Q Coordinator answers (17:57Z), recorded
- A4: the lower 80% bound is ONE-sided, the 80th percentile of the recording-clustered bootstrap distribution of ML−Thr.
  Required N = N_obs × ((2.5 + 1.2816) × SE_boot / |bound|)². A bound ≥ 0 means no advance. The per-window-SD formula is a descriptive cross-check.
- A2: the worst-arm imputation is taken over all 7 arms, c1b included.
- A3: from screenR-k, read only the files tagged _k. Copies of other slices on that branch are non-source. Do not open the other_runs_files.

## §T1-pre LEDGER_C4 vs W3 registration (bf8a8847) and c4_kill16.py (de11f0aa). Wording check only, no results
- Source: claude/r16-c4 pipeline/r16/c4/LEDGER_C4.jsonl line 1 (commit d1ddf3a8, 11:57:42Z).
- Kill part (ii) in LEDGER_C4: "pooled SEL vmaf_mean lower than c01's by > 0.1 VMAF" (STRICT, the same as C1_kill).
  W3's bf8a8847 text says "lower by >= 0.1", and c4_kill16.py implements `dvmaf <= -0.1`.
  DISCREPANCY: this differs only at exactly −0.1, but the registered wording is ">". The coordinator's 17:57Z message also says "≥ 0.1", which does not match LEDGER_C4.
- Part (iii) matches: the other 9 primaries must be Holm-rejected and secondary_ok must hold.
- Part (i) is moot by A5. LEDGER_C4 says "same members as c01", and W3 uses members 0+2 (the same as c01). OK.
- LEDGER_C4's 12:25Z correction says W3 scores c15/c16 with and without the fidelity profile. W3 reports none alongside final; the evaluator is final. OK.
- c4_kill16 checks "other9" by excluding the key dashjs_throughput:rebuffer_ratio. In T1 I will check that the primary list has exactly 10 keys.

## §T2 Review of W1's A1–A9 kit fixes (claude/r14-w1 43960e16): NO SIGN-OFF YET, 6 blocking defects
Method: I read screen_report.py, screen_verdict.py, sim_prepare.py and the tests against DECISIONS 17:50Z A1–A9, the 17:57Z clarifications and audit M1–M8 / m1–m9.
- I ran the report on the burned kit smoke branch screen-smoke-0 (d343dd8c). That run used an identity table taken from the smoke logs' own meta, because torch is absent here; the circularity is acceptable for exercising the mechanics.
- Only structural fields were printed. No real screen branch was fetched.
- W1's tests: 2/2 pass. My own synthetic probes are described below.

BLOCKING
- D1 (A2/M2): classify() is string-based and its HARNESS pattern list is broader than play14's registered harness list.
  "decider", "chromium", "setup", "launch", "mm-", "port " and "no result" all map to HARNESS.
  Errored rows carry no logs, so started=False for every one of them.
  Probe results:
    "player error in w5-ml: decider socket closed" -> HARNESS
    "player error ...: MediaSource error chromium" -> HARNESS
    "produced no result (exit 1)" -> HARNESS
  A mid-playback, arm-caused failure can therefore be classified as HARNESS and replayed or excluded, which is the M2 false-pass path. A2 defines HARNESS as "no media request was made".
  Fix: HARNESS only for the exact pre-playback messages ("did not start", "late start", "Address already in use", "init.mp4 is not available", "segment server did not start", "decider N did not start"). "player error ..." and "produced no result" are ARM unless stderr or logs prove that no media request was made. Everything else is UNCLASSIFIED.
  Disclose: play14 itself already retried "produced no result" up to 3 times in-run. Earlier attempts appear only in the worker /tmp logs, not in the rows.
- D2 (A2): every HARNESS_FAIL is put on the re-play list (verdict_input = PENDING_HARNESS_REPLAY), whatever its attempts count. play14 already makes 3 in-run attempts, and the rows store `attempts`, which the report never uses.
  So a failure that persists after 3 attempts blocks the verdict forever, and A2's complete-case path is unreachable.
  Nothing defines the branch that re-played rows go to, or how they merge under A3's single-source rule.
  Fix: attempts ≥ 3 -> HARNESS_PERSIST (excluded as complete-case, counted per arm). Register the replay branch and the merge rule.
- D3 (A8/m1): first_rung_mismatch windows are dropped silently, all arms at once. verdict_input stays OK, and the verdict output has no count.
  Probe: 20 planted mismatches gave c2a (a) n 610 -> 590 with no mention in o.json.
  A8 says such sessions are refused. Fix: count and print them per arm, and treat them as an A8 refusal (or a registered class), never silently.
- D4 (A4): required N uses sd_window. The 17:57Z clarification requires N_obs × ((2.5 + 1.2816) × SE_boot / |ub80|)², with the per-window-SD version printed as descriptive. Known; W1 is fixing it. The ub80 = 80th percentile is correct.
- D5 (A6): the report says "cpu_busy is not logged". It is: play14 rows carry arms[slot].cpu_busy (checked on a smoke row). A6 registers cpu_busy explicitly. Fix: add it per label and per host.
- D6 (A7/M7/m9): A7_branch_inventory.txt has names, tips and counts only. Missing:
  - the `merge-base --is-ancestor` results (descends from the kit, no stage ancestor) per screen/screenR/screen2 tip;
  - the m9 list of non-screen branches that carry runs/screen paths;
  - the name/size identification of the K10/K29 scratch copies.

MINOR
- d7 (rho, descriptive): sim_prepare keys twin rows by W3's list ids. The verdict then merges every list of a label with dict.update, so calib_slow ids can overwrite w1scr ids that are numerically equal. If W3's w1scr i is a list position, it does not equal the screen id (rp13 list value; rp9 = 100000 + list value). Fix: map the ids explicitly and use only w1scr and dev4. Verify the twin id semantics with W3.
- d8: when the secondary is missing or incomplete, the verdict prints "WINNER: None". It should print VERDICT INCOMPLETE (A1) and no winner line.
- d9 (A1/m5): the input hashes omit vmaf_table/ssim_table, score_rows.py, onscreen.py, score_session.py and the groups files. The verdict output records neither its own commit nor the hashes of windows.json, provenance.json, groups and sim inputs.
- d10 (A3 ii / M6): "pos" is the list index within the slice and week. The session start ts is available and is a truer play order. Also report each window's candidate−R15 start-time gap.
- d11 (A3 i): the excluding-reassigned sensitivity reuses the arm-failure counts of all 610 windows. Recompute them on the subset.
- d12 (info): (c) uses no imputation (triple-complete over ok sessions), while (a) and (b) use the imputed values. This is defensible, but state it in DECISIONS.
- Info: the row_sha256 note "non-blind runs carry none" is wrong. play14 always writes row_sha256, and the smoke run verified 10/10. This is harmless, because the check does run.

VERIFIED OK
- A1: per-branch fetch with rc, tips, found/missing lists, refusal on unclassified gaps (smoke: 1 branch found; 608 windows correctly unclassified; REFUSED).
- A3: one source branch per window (screen-k if complete, else screenR-k). From screenR-k only the _k files are read (Q3).
- A2: imputation is the worst over the window's ok arms among the 7. The candidate fails when its ARM count exceeds R15's. Complete-case sensitivity is present.
- A4: one-sided ub80; (c) on the triple-complete set; a missing secondary is incomplete, not a (d) fail.
- A5: c4 is in DESC by default.
- A9: DESC = {c1b} ∪ override; asserts 610/200 windows and half-B 99; rp_218/w4dev_392 groups with a heterogeneity line.
- Bootstrap = registered spec (recording-clustered, B 4000, seed 16, sorted recordings, percentile).

## §T2b Re-review of W1's final kit claude/r14-w1 1835cc6f (supersedes 43960e16), against DECISIONS up to 18:03Z (main d715c0c7)
I did not read R16-V's CHECKS.md review (a68f7846), to keep this review independent.
Runs: 7/7 W1 tests pass. The smoke-branch run with the registered A8 table (A8_IDENTITY_51de5ef0.json) gives 0 identity failures on the 2 smoke windows, and row_sha256 matches 10/10. No real screen branch was fetched.

Status of the earlier findings:
- D1 HARNESS classification: FIXED in substance.
  - HARNESS_PHRASES are now "no result", "late start" and "lane start-up", or a zero-request log.
  - **"late start" (checked specifically, as asked).** The only source is player.html:88, `throw new Error("late start: ...")`. It fires when START_AT has already passed. That throw comes BEFORE `player.initialize(...)`/`play()`, so before the manifest request and any ABR decision. The decider handshake before it is a policy hello only, with no decision. The phrase is not produced anywhere else in realdash14 (git grep).
  - It therefore cannot hide an arm-caused playback failure: a late start is positive evidence of zero media requests. A late start can depend on host load, which is higher in the 4-ML-lane candidate passes. That is a harness/load effect handled by re-play and A6, not an arm-caused stall.
  - **"no result"** comes from harness14.py:156, when session.py exits without writing result.json. session.py catches every exception and always writes a result, including the 1100 s timeout. "no result" therefore means session.py or the mahimahi/runuser wrapper died, or the session was killed. That is host-side and not arm-caused: the decider is a separate lane process, and a decider crash surfaces as a "player error". But it is NOT positive evidence of zero media requests, because a kill mid-playback is possible.
    Required: report the count of "no result" HARNESS rows per arm and per pass. If any persists, list it.
    Minor: "lane start-up" is never emitted (dead phrase, harmless). "did not start", "Address already in use" and "init.mp4 is not available" now give UNCLASSIFIED, so the verdict refuses. That is conservative.
- D2 HARNESS attempts: OPEN (conditional).
  - The report still puts every HARNESS row on the re-play list (verdict_input PENDING_HARNESS_REPLAY). The rows' `attempts` field is stored and never read.
  - play14 already retries "produced no result"/"late start" up to 3 times in-run, so a row with attempts == 3 has used up A2's "up to 3 attempts total". A2 sends such windows to complete-case.
  - The way through is: attempts ≥ 3 → HARNESS_PERSIST, counted, complete-case. A re-play of attempts < 3 rows needs a registered target branch and merge rule under A3, and does not apply if every HARNESS row already has attempts = 3.
  - This cannot produce a false PASS. It can only block the verdict or force an ad-hoc override.
- D3 first rung: FIXED.
  - The check is now ML-only (18:02Z), with the all-arm drop kept as a sensitivity, and the verdict refuses above 2% (18:03Z).
  - Residual minor: below 2%, mismatched windows are still dropped from every pair. If a candidate's own segment-0 choice differs, that drop could select on outcome.
  - Add the count per candidate to the verdict output, plus a "keep mismatches" sensitivity.
- D4 required N: FIXED. n_req = n × ((2.5 + 1.2816) × se_boot / |ub80|)², with ub80 = the 80th percentile, mean < 0 and ub80 < 0. The per-window-SD N is descriptive. This matches 17:59Z.
- D5 cpu_busy: OPEN (A6 registers cpu_busy). The report still says "not logged", although play14 rows carry arms[slot].cpu_busy. This is diagnostic only, not verdict-critical, but A6 names it.
- D6 A7: RESOLVED for ancestry and m9 (DECISIONS 17:55Z/17:57Z and A1_completeness_and_A7_notes.md). The K10/K29 scratch-copy identification is not in this kit. Coordinator item.
- d7 (rho twin-id join), d8 ("WINNER: None" with a missing secondary), d10 (pos = list index) and d11 (arm-fail counts in the excluding-reassigned sensitivity) are unchanged and minor.
- d9 is FIXED on the report side (scorer and media hashes, tip map). The verdict output still lacks the hashes of windows.json and provenance.json.

VERDICT ON T2: CONDITIONAL SIGN-OFF.
The rule logic for A1, A3, A4, A5, A8 and A9, and A2's classification and imputation, is correct as written.
Before the verdict is computed: (1) handle D2 (attempts ≥ 3 → persisting, complete-case), or confirm that the real data have 0 HARNESS rows; (2) add cpu_busy to A6 (D5); (3) print the counts of "no result" rows and of ML first-rung mismatches per arm.
d7, d8, d10 and d11 may be fixed later; they do not affect pass/fail.

## §T2c Final re-review of W1's kit claude/r14-w1 75187ae4 (skipping 085d9b6e), against DECISIONS 18:06Z
Runs: test_screen_verdict.py and test_screen_report_logic.py give 9 passed. The coordinator quoted 15 tests; I ran these two files only. Classify probes:
- "player error ...: Error: late start ..." -> HARNESS (correct: pre-playback, player.html:88)
- "player error: decider socket closed" -> ARM
- "produced no result" -> ARM (18:06Z)
- "did not finish in 1100 s" -> ARM
- "Address already in use" -> HARNESS
- "tcp_congestion_control is cubic" -> UNCLASSIFIED (refuse)
All four HARNESS_EXACT phrases are in play14's in-run retry list, so attempts == 3 really means 3 tries.

My conditions:
- (1) D2 is MET. attempts ≥ 3 -> HARNESS_FINAL, which the verdict excludes pairwise (values() -> None) and which does not block verdict_input. attempts < 3 -> a whole-window re-play on screenH/screen2H, chosen first only when complete. The one-source rule is kept (choose_source). Note: screenH windows count as "reassigned" in the excluding-reassigned sensitivity, which is conservative.
- (2) D5 is MET. cpu_busy is read from the rows into A6 per label and host kind.
- (3) Counts are MET: ML first-rung mismatches per candidate vs r15 are printed. "produced no result" is now ARM and so falls inside the per-arm ARM counts; the error strings are kept in windows.json.
- D1, D3, D4 and D6 (the A7 inventory now has merge-base results for all 75 tips, stage ancestors, non-screen branches with runs/screen = smoke/test only) are all MET.
- d7: rho is keyed on {L|w1scr, L|dev4}. d8: VERDICT INCOMPLETE and winner = None when the SECONDARY is missing. d9: the verdict records its commit, command and input hashes. d10: play position comes from timestamps, per (slice, source). d11: the subset ARM recount is in rules(). d12: (c) uses imputed data, with the non-imputed version as a sensitivity.

Remaining items (NOT blocking; they cannot change any pass/fail):
- O1: values() still drops ML-first-rung-mismatch windows (≤ 2% by the refusal rule), but the printed line says "windows kept unless > 2%". The drop is counted, not silent, so the printed text is wrong. Fix the wording, or keep the windows and add a keep/drop sensitivity.
- O2: `harness_failures_persisting` counts status "HARNESS_FAIL", which is always 0 after the OK gate. It should count "HARNESS_FINAL", so that the number of complete-case exclusions is printed.

T2 FINAL: SIGN-OFF for 75187ae4 as the verdict kit, with O1/O2 recommended as cosmetic follow-ups.

## §T2d Confirmation on W1's kit claude/r14-w1 a444bddf (on top of 75187ae4)
- The diff is small, and I read all of it. 9/9 tests pass in test_screen_verdict.py and test_screen_report_logic.py.
- HARNESS_PERSIST rename: the verdict's values() maps any status other than ok or ARM_FAIL to None, so these rows drop out of the pairs (complete-case). They are not re-played and do not block. OK.
- "produced no result" counts per arm and per source kind (pass) are in provenance and printed. OK.
- The keep-ML-first-rung-mismatch sensitivity has been added (values(..., keep_mm=True)). OK.
- The verdict prints the hashes of windows.json and provenance.json, and its out JSON already records commit, command and input hashes. OK.
- Still cosmetic, unchanged since §T2c:
  - O1: the main analysis drops ML-mismatch windows (≤ 2%) while the print says "windows kept unless > 2%". The keep version now exists as a sensitivity, so only the wording is wrong.
  - O2: `harness_failures_persisting` counts "HARNESS_FAIL". It should count "HARNESS_PERSIST", so the number printed is always 0. The per-arm counts in provenance (failures_per_arm) are correct, so the information is still available.
T2: SIGN-OFF CONFIRMED for a444bddf. O1 and O2 cannot change any pass/fail; fixing them is recommended but not required.

## §T2e Delta check: a444bddf..931be120 (W1's FINAL verdict kit)
- One file changed (screen_verdict.py), 2 lines:
  - O2: harness_failures_persisting now counts HARNESS_PERSIST, plus the legacy HARNESS_FINAL and HARNESS_FAIL. HARNESS_FAIL rows cannot reach the verdict, because provenance refuses them as PENDING.
  - O1: the print now states that the MAIN analysis excludes ML first-rung-mismatch windows (≤ 2%) and that the keep-mismatches sensitivity keeps them.
- Nothing else changed: no edit to screen_report.py and no change to any rule. 9/9 tests pass.
T2 FINAL: SIGN-OFF on claude/r14-w1 931be120 as the verdict kit. No open items.

## §T1 C4 kill check (DECISIONS A5; LEDGER_C4 line 1, strict ΔVMAF < −0.1 per 18:00Z). Verifies W3 claude/r14-w3 5879c7b4 (C4_KILL16)
Method (own code: pipeline/r16/v2/extract.py and c4kill_v2.py; output c4kill_v2.json):
- Data was copied only from the named row directories:
  - r16sel_<cell>_<member> on the 8 r16-w3-sel-{c01,c15,c16}-* refs;
  - r16sel_comps_j0/j2, sel_s2d_r150k76 (tbk0.000126 files), sel_v2k76imod and sel_v2_x1ck76 (fugu) on claude/r14-w3.
  - No tree globbing.
- Each copy of a member directory that appears on several branches is byte-identical (same sha), and every set has 1200 rows.
- Member averaging is my own recursive mean of the whole `m` dict. It asserts identical key sets, so it cannot silently drop or shallow-copy a key. ML and each comparator use members 0+2 under final, and the single plain run under none.
- ΔVMAF is pooled 50/50 over slow/normal (600/600), the same pooling as C1_kill.
- Holm and secondary_ok come from the registered scorer score_gate14.py with analysis14 from origin/main: the scorer verified sha 19fbb188… against HASHES14.json. B 10000, seed 14050.

Run identity (manifests, every shard):
- c15 is the fcabr variant `…_batch_rfB4_m0.2`, tree_sha256 4f1c1a39… = the A8 table "c4", kit commit d8a4cde7.
- c16 is `…_rfB4_m0`, tree c2785395… (ablation, not in A8).
- fidelity_sha256: final_j0 559c39de… and final_j2 5d01b2e1… equal the sha256 of the committed r16/profiles/final_j0.json / final_j2.json, the same profile hashes as the c01 and comparator inputs. none_j0 = 0618f1ea….
- Parity: no port exists, because c15/c16 are the fcabr variants themselves. The baseline c01 is W3's own R15 runner; fcabr-base = W3-R15 rests on runner16f preflight (a), 8/8 identical (LEDGER 13:30:50Z/13:33:19Z). That is outside this check.

Results (match W3 exactly: ΔVMAF and Δrebuffer to 1e-15, all 10 z values to 2 decimals):
| cell | profile | ΔVMAF vs c01 [95% window boot, 2000] | slow / normal | other-9 Holm | secondary_ok | min z (other 9) |
|---|---|---|---|---|---|---|
| c15 rfB4_m0.2 | final | −0.1655 [−0.196, −0.136] | −0.328 / −0.004 | 9/9 | True | 4.81 (Fugu Yin) |
| c16 rfB4_m0 | final | −0.1091 [−0.135, −0.084] | −0.217 / −0.001 | 9/9 | True | 4.84 |
| c15 | none | −0.1489 | −0.295 / −0.002 | 9/9 | True | 4.28 |
| c16 | none | −0.1002 | −0.198 / −0.003 | 9/9 | True | 4.31 |

VERDICT (evaluator = final):
- c15 (the screened C4) is KILLED by part (ii): −0.1655 < −0.1, not within rounding of the threshold. Part (iii) passes. Part (i) is moot.
- c16 is KILLED by part (ii): −0.1091.
- Note: under none, c16 is −0.10018, which IS within rounding of −0.1. none is not the evaluator, so this does not affect the verdict.
- Consequence (A5): C4's screen rows are descriptive only, and the verdict runs with DESC = {c1b, c4}.

## §T3 Independent screen verdict, recomputed from the raw logs (committed BEFORE I saw any W1 output)
Unblocked by the coordinator at 18:24Z (DECISIONS 18:25Z, main 270667fb). DESC = {c1b, c4}; live candidates are c1a and c2a.

Code: pipeline/r16/v2/t3/
- extract3.py copies only the own-slice files screen_<L>_<week>_<k>.jsonl and their .logs.jsonl.gz from each of the 75 branches (screen 0–28 and 43; screenR 29–42 and 44; screen2 0–29). Tips are in tips_read.json. There are no screenH branches.
- v2_screen.py is my own calculator. It does not import W1's report or verdict scripts, nor score_rows, onscreen or score_session.
  - rebuffer_ratio and the PRIMARY on-screen vmaf_mean (LEAD 0.33 s) are re-implemented from the registered definitions.
  - The bootstrap is recording-clustered (B 4000, seed 16, sorted recordings, rng.integers(0, n, n)), implemented as count vectors over the same draws.
  - A2 classification and imputation, A3 single source, A8 identity against A8_IDENTITY_51de5ef0, the ML first-rung rule with the 2% refusal, and the 17:59Z/18:06Z clarifications are all applied.
- Separate cross-check (xcheck.py): on all 5670 sessions, my scores against the registered score_rows.score_window at 931be120 give max |Δrebuffer| 1.1e-16 and max |ΔVMAF| 0.

Input checks:
- PRIMARY: 610 windows, 4270/4270 sessions ok. Sources: 427 original, 183 reassigned (screenR).
- SECONDARY: 200 windows, 1400/1400 ok.
- Zero across both sets: ARM failures, HARNESS failures, unclassified sessions, identity failures, ML first-rung mismatches, "no result" rows, torn gzip members, duplicate sessions, and row_sha256 disagreements.

Rules (point estimates; (a) uses the 95% CI; imputation is moot because there are no failures). Columns (a) and (c) are candidate−R15 rebuffer; (d) is candidate−R15 rebuffer on half B (n 99); ARM fails are shown as candidate vs R15.
| cand | (a) mean [95% CI], n 610 | (b) ΔVMAF | (c) | (d) | ARM fails | (a) | (b) | (c) | (d) | result |
|---|---|---|---|---|---|---|---|---|---|---|
| c1a | +0.000417 [−0.000316, +0.001132] | −0.0752 | +0.000417 | +0.000512 | 0 vs 0 | F | T | F | F | FAIL |
| c2a | +0.0000472 [−0.000563, +0.000745] | −0.0294 | +0.0000472 | +0.000301 | 0 vs 0 | F | T | F | F | FAIL |
| c1b (desc) | +0.000729 [−0.000308, +0.001747] | −0.1618 | +0.000729 | +0.004078 | 0 vs 0 | F | F | F | F | (fail) |
| c4 (desc) | −0.000619 [−0.001494, +0.000186] | −0.2077 | −0.000619 | −0.000936 | 0 vs 0 | F | F | T | T | (fail) |

- Sensitivities: complete-case, excluding the reassigned slices, and keep-mismatches all give the same result (no pass). fragile = [].
- By source (candidate−R15 rebuffer):
  - rp_218: c1a +0.000235, c2a −0.000124.
  - w4dev_392: c1a +0.000518, c2a +0.000143.
- A4 strict-slow ML−Thr (n 416; descriptive, since there is no winner):
| arm | mean | z | ub80 | N_req (binding: SE_boot) | N_req (per-window SD, descriptive) |
|---|---|---|---|---|---|
| r15 | −0.003006 | −2.91 | −0.002099 | 1444 | 1307 |
| c1a | −0.002553 | −2.49 | −0.001684 | 2209 | 1972 |
| c2a | −0.002923 | −2.64 | −0.001980 | 1862 | 1709 |
| c1b | −0.002080 | −2.03 | −0.001191 | 4401 | 4238 |
| c4 | −0.003876 | −4.23 | −0.003088 | 525 | 508 |

VERDICT (R16-V2, independent): no live candidate passes the screen. WINNER = none; ADVANCE = no. By A10, R16 closes as a negative result.
Next: compare against W1's verdict.json within the tolerance registered in §T3 (8afc18b6).

## §T3b Comparison with W1's verdict (claude/r14-w1 ff0c5b94, run at kit 931be120) under the tolerance registered at 8afc18b6: AGREE
I ran compare.py and wrote compare_w1.json, both in pipeline/r16/v2/t3/. All 78 checks pass, and nothing is borderline.
- Sets: identical window ids, source branch, reassigned flag, per-arm status and ML first-rung flags for all 610 primary and 200 secondary windows. W1's provenance tips (45 primary, 30 secondary) equal the tips I read. Both inputs are OK.
- Per window: max |Δrebuffer| 1.1e-16 and max |ΔVMAF| 0, against tolerances of 1e-6 and 1e-4.
- Pooled values: (a), (b), (c) and (d) agree for all four candidates within 1e-6 (rebuffer) and 1e-4 (VMAF). The n values and triple-complete n are equal.
- CIs: the draw order is the same, and every endpoint differs by ≤ 7e-19, within the 1e-9 tolerance. The ub80 and SE_boot values of the strict-slow ML−Thr effects also agree to ≤ 1e-9.
- Decisions: identical flags on (a)–(d) and on the ARM rule (0 failures in every arm), identical pass/fail, and identical sensitivities. fragile = [] in both.
- Required N: agrees within 3e-12 of 1444/2209/4401/1862/525, and advance_ok is identical. Winner = none, ADVANCE = no.
- Borderline: none. The nearest statistic to a threshold is c2a's (a) upper CI at +0.000745, far from 0 relative to its half-width of 0.000654. Both (b) values are far from −0.1.
FINAL (R16-V2): AGREE. No live candidate (C1a, C2a) passes the R16 browser screen. No winner, no advance. Per A10, R16 closes as a negative result.

# R17 (blind checker R16-V2, owner-approved 18:59Z). Reviewing pipeline/r17/R17_PREREG.md at main 9d5265d0
## §R17-0 Blindness record
At this point I have read no R17 variant, simulator or browser result. Everything I know of R16's screen outcomes I know as R16's checker (CHECKS2 §T3). R17's screen reuses R16's 416 strict-slow windows, so I am NOT blind to R15 or Thr on those windows. The R17 candidates F1 and F2 are new.

## §R17-1 Pre-registration review: gaps and ambiguities (sent to the coordinator)
G1 (§4c, outcome-informed cap): the 2,000 N_req cap was set after R16's screen showed, on these same 416 windows, R15 N_req 1444, c2a 1862 and c1a 2209.
- Under the old 1,200 cap R15 would not advance; under 2,000 it would, and so would c2a.
- Disclose this as outcome-informed, or justify the cap from browser variance and the confirmation budget, not from the R16 values.
G2 (§4, no browser VMAF rule): R16 rule (b), VMAF loss ≤ 0.1 vs R15 in the browser, is gone. The only VMAF check left is the sim kill.
- R16 C4 showed the browser loss can exceed the sim loss (−0.208 vs −0.166).
- Either restore (b) on the screen, or state that browser VMAF is reported but not gating.
G3 (§4c, A4 completeness): spell out that N_req requires ML−Thr mean < 0 and ub80 < 0 (else no pass), that it is computed on all 416 strict-slow windows with imputation, and that N_obs is the windows used.
G4 (§2, Step 0 underspecified):
- "one-sided 80% bound > 0" should read "20th percentile of the window-clustered bootstrap of the R15−Thr difference > 0".
- Unspecified: B and seed; how the 5 replays pair (mean per window per arm, then the difference); interleaving and blindness; the treatment of failures (A2?).
- R15's identity check and Step 0's exact analysis code must be committed before Step 0 runs.
G5 (§3, rule text):
- Which forecaster quantile is the "low quantile" (P05? P20?)?
- Is "rung 1" 0-based, i.e. 365 kbps, the second rung? Or the lowest rung (145)?
- What is the exact "may drop to the lowest rung" mechanism?
- W6's code fixes all of these, but the prose should name them before any run.
G6 (§3 sim kill, details):
- "Pooled" = 50/50 slow/normal, as in C1/C4.
- Evaluator = final, with none reported alongside.
- Comparators = the committed SEL comparator rows. Members are averaged recursively.
- Holm is the registered score_gate14 at HASHES14.
- State all of these.
G7 (§4, carried-over rules): state explicitly:
- the ML-only first-rung rule and the 2% refusal (18:02Z/18:03Z);
- worst-of-arms imputation now over 4 arms (R15, F1, F2, Thr);
- HARNESS_PERSIST at attempts ≥ 3;
- the re-play branch name;
- the per-window order seed formula (17);
- a registered A8-type identity table for F1/F2 (who computes it?);
- that R15's identity is b92fedba.
G8 (§5, sim CONF profile unspecified): name the profile (final? none?) and the members (0+2?) for the simulator CONF, and whether "final" means the R16 fitted profile. Also the scorer ref (analysis14 19fbb188, B 10000, seed 14050).
G9 (§5, feasibility and shortfall rule):
- CONF_SOURCES16 expects 120–370 slow windows per 3,000-window draw. N_S = 1,000–2,000 strict-slow windows therefore needs a draw of roughly 8k–50k windows across the Option A months.
- Register: the strict-slow definition (the same m8/median rule as R16 screen_primary_meta); that trace-bandwidth metadata may be read for stratification; and what happens if fewer than N_S windows exist (cap at available? fail? stop?).
G10 (§5, Tier G):
- Strata mix: 50/50 slow/normal as in R15?
- Exactly which 9 primaries? Does Thr rebuffer appear ONLY in Tier S, and is it excluded from Tier G?
- B and seed for the browser bootstrap (Tier S and Tier G).
- Whether A2 imputation and the ARM-fail rule apply in confirmation.
- How the Fugu 3-attempt drop enters the Fugu tests (complete-case).
- A power projection for the 9 Tier-G primaries at n = 500 before freeze, from already-read R15 browser looks. An underpowered Tier G can fail a real winner.
G11 (§5, disjointness): list the lists the draw must be disjoint from, as in the 14:50Z amendment: train6, train15x, SEL, D300, calib300, rp13/rp9, windows4_dev/test, conf.json, confirm14b, holdout14b/500, stageB, reserve_fresh, dev14/dev14x, the R16 screen lists and the R17 Step-0 list. The check is done by recording.
G12 (§6/A11, missing items):
- Chrome/torch identity logging with a single-value assert (m10/A11) is not in §6.
- The confirmation verdict script, and my sign-off of the confirmation kit, are not in §7.
- §7 does not say who registers the F1/F2 identity table.
G13 (§5, read order): register that neither the browser nor the sim CONF result is read before both runs are complete. Otherwise one could shape the reading of the other.

## §R17-2 Pre-registered recompute tolerance (before any R17 data exists)
I will recompute the Step 0, screen and confirmation verdicts, and the sim kill and sim CONF, with my own code. Agreement requires ALL of:
1. Identical (arm, window) presence, source branch, failure class, per-arm counts and first-rung flags.
2. Per window: |Δrebuffer| ≤ 1e-6 and |ΔVMAF| ≤ 1e-4. The other R15 primaries (Yin bitrate QoE etc.) must agree to |Δ| ≤ 1e-6 relative to scale (|Δ| ≤ 1e-6 · max(1, |value|)).
3. Pooled point estimates: within the same per-metric bounds.
4. Bootstrap: with the same draw order, CI endpoints, SE_boot and ub80 within 1e-9. Otherwise within 0.10 × CI half-width (z within 0.05).
5. Decisions identical: Step 0 REPRODUCES/STOP; each of (a), (b), (c) and the ARM rule; winner; N_S; each of the 10 browser primaries' z ≥ 2.5 flags; sim Holm, gate_holds and secondary_ok; QUALIFIES.
   N_req within 1% or 5 windows. Any statistic within MC tolerance of its threshold is flagged BORDERLINE, not resolved silently.
6. Sim kill and sim CONF: my averaging plus the registered scorer must reproduce W3's ΔVMAF to 1e-9 and every z to 2 decimals.

## §R17-3 Amendment 1 (main c972d630, committed 19:02:00Z) checked against G1–G13: CONFIRMED
All 13 items are addressed. Three minor notes remain. They are not blocking, but should be settled before the frozen points they affect:
- n1 (G10 power rule): the projection uses R15's reserve_fresh look. A winner with a larger VMAF/Yin cost than R15 will have lower Tier-G z on Thr/BOLA/RMPC VMAF and Yin.
  Suggestion: shift each projected z by the winner−R15 Yin/VMAF difference measured on the screen (vs Thr), before the n is frozen.
  Also state what happens if the projected z is still < 3.0 at the 1,000 cap. I assume Tier G proceeds at 1,000, and that this is reported.
- n2 (G9): the windows4_dev part of the R16 screen used the dev4 list's strict-slow flag. Confirm that the Option A stratification applies the same m8/median thresholds as screen_primary_meta.json, given as numbers in the draw script.
- n3 (G7/G12): state that the identity table, frozen_verified and the ML first-rung check are also enforced in Tier S and Tier G of the confirmation (the confirmation runner), not only in the screen.
I will register the F1/F2 identity table from W6's identity commit (G7).

## §R17-4 F1/F2 identities (W6, claude/r17-variants 7a0b510a / eeb959f4): VERIFIED; R17 identity table registered
- I recomputed tree_sha256 from the git blobs with the named.tree_sha256 formula: sha256 over sha256(base tree hex), sha256(overlay JSON) and sha256(buffer_floor.py). Results: F1 `…_batch_bf0.15_g1.5` = 423c7f63… and F2 `…_batch_bf0.3_g2.0` = a6d971d5…, the same at 7a0b510a and at eeb959f4. eeb959f4 adds only IDENTITY_R17.md, which is not hashed.
  Sanity check: the same recomputation gives R16 c4 = 4f1c1a39… at d8a4cde7, which equals A8.
- Base: the frozen tree b92fedba. The diff d8a4cde7..eeb959f4 touches only the variants/buffer_floor family, named.py (registration) and tests, so the frozen base files are unchanged.
- Code vs Amendment 1 G5:
  - The quantile is TAUS == 0.2 at the grid horizon nearest 2 s.
  - The threshold is gain × ladder_kbps[1] = 365 kb/s, giving 547.5 kb/s for F1 and 730 kb/s for F2.
  - The stall terms use max(0, buf − b_f), and only when the condition holds; otherwise the base search runs.
  - No action-set change is needed, because the base already searches every first rung.
  - Segment 0 is unchanged.
  - Overlay params match §3. The variant is off when floor_s ≤ 0. This is consistent.
- Registered table: pipeline/r17/v2/R17_IDENTITY.json, with labels r15, f1 and f2.

## §R17-5 W3's draw script, claude/r14-w3 219c4166 (pipeline/r14/w3/r17/draw17.py; not run): SIGN-OFF, with 3 minor notes
Checked against §5 and Amendments 1–2 (G9–G11, n2):
- Seed is 17. The 10 Option A months are asserted disjoint from CONF_SOURCES16's used months. The month order is written to DRAW17.json before any download.
- Single-draw and FROZEN guards: the script refuses without --go, --n-s and r17/FROZEN, and refuses if DRAW17.json already exists.
- Strict-slow = draw14.is_slow, loaded from origin/main and sha-checked against HASHES14. This is the same rule as screen_primary_meta.json ("m8 < 1500 kbps or median < 6000 kbps"), so n2 is met.
- Classification uses capacity metadata only.
- Tier G = the first G/2 strict-slow and the first G/2 other windows of the Random(17)-shuffled lists. G must be even and between 500 and 1000. The Tier S pool is the remaining strict-slow windows, and Tier S is its first N_S.
- SHORTFALL rule matches G9: if the pool is short, the script extends in drawn order. If still short, N_S = available. Below 1000 it exits 3 with no confirmation.
- One window per recording. Zero overlap with the exclusion set and between the tiers is asserted. Window ids are unique (pos < 6000 < 10000).
Minor notes:
- d1 (G11, by-recording check): most W1 realdash14/lists files are index-only (calib300_*, screen200_*, screen_primary_rp13/rp9/dev4, precheck*, parity*). The NAME_RE scan adds 0 recordings from them; only screen_primary_meta (176) and screen_primary_w4dev (301) contribute names.
  The recording-level coverage of those lists therefore rests on their parent windows*.npz being among the dev-box npz files. The month-level disjointness already guarantees it by date.
  Suggestion: resolve the index lists to names through their npz, or assert that each parent npz is an exclusion source, and print it.
- d2 (G9 wording): the extension keeps the first KEEP_M = 6000 windows of days 08..end in hash order, not the "full month". This is consistent with the docstring and the earlier draw rule, but it should be named as such in DECISIONS.
- d3: the shuffle runs after any extension, so Tier G membership depends on whether an extension happened, which depends on N_S. That is fixed at freeze, before the draw, so nothing leaks. Disclose it.

## §R17-6 Step 0 analysis review (claude/r17-kit 60484f52 r17_step0_analysis.py + tests; step0_run.sh from 3781ef26): OK with one item to settle before launch
Matches §2/G4:
- Per window, the replay mean of R15 minus the replay mean of Thr; pooled mean over windows. REPRODUCES iff the 20th percentile of the bootstrap distribution (B 4000, seed 17) is > 0.
- HARNESS failures are classified by the kit's classify (exact phrases, 18:06Z). attempts ≥ 3 is HARNESS_PERSIST (that replay pair is complete-case). Fewer attempts are listed and the input is refused until the re-run.
- ARM failures are imputed as the worst of the 2 arms on that window and replay.
- The input is refused on missing branches, missing sessions, unclassified failures, R15 identity failures (config + b92fedba + frozen_verified) or a row_sha256 mismatch.
- step0_run.sh: RD14_BLIND=1, sealed_guard asserted, arms ml and dashjs_throughput interleaved per window inside one play14 call (seeded order, order-seed 17+REP), one replay per worker (REP 0..4), R15 config via ml_env.sh.
- The 2 tests pass.
ITEM S1 (settle before launch: code ≠ registered text): G4 says "window-clustered", but boot_means clusters by RECORDING. In the committed list, windows 4704 (#4.8) and 4351 (#4.1) are the SAME recording (puffer/kbkswi4dn…r3/oEVX+o=), so there are 9 clusters, not 10.
  Recording clustering is the more conservative choice and is the project standard. Recommendation: log a one-line DECISIONS clarification before Step 0 runs ("clusters = recordings, 9 clusters"), or change the code to window clusters. Either is acceptable, but code and registration must agree.
Minor:
- s2: if BOTH arms of a replay fail with ARM, no worst-of-2 value exists and the pair is dropped. Document this and count it in the output.
- s3: the tests cover only boot_means. main() (classification, imputation, refusals) has no synthetic end-to-end test.
- s4: the list rule is "ten largest ML browser-minus-sim stall seconds among the 200 calib300 slow windows (STALL_DIAG)", whereas §1/§2 speak of the R15−Thr excess. Confirm this is the STALL_DIAG set §2 intends.

## §R17-7 Step 0 recompute tolerance (registered before any Step 0 session exists)
I recompute Step 0 independently: my own parser and scorer (as in §T3), my own bootstrap, and the same cluster unit as the one finally registered. Agreement requires:
- identical session presence, classes and imputed pairs;
- per session |Δrebuffer| ≤ 1e-6;
- per-window replay-mean differences and the pooled mean within 1e-6;
- with the same draw order, bootstrap p20 within 1e-9; otherwise within 10% of the bootstrap SD;
- an identical REPRODUCES decision. If |p20| < 0.1 × SD_boot, the decision is flagged BORDERLINE.

## §R17-8 Review of W1's R17 kit, claude/r17-kit 0696442f (materialize_r17.sh delta pending)
I read every file the kit changed relative to 931be120. The screen, Step 0 and confirmation tests pass (7). test_ml_slots needs modules that are not in my sparse tree, so I did not run it.

### SCREEN: SIGN-OFF (subject to the materialize delta and the screenH note K1)
- Identity: the F1/F2 code blobs and named.py are byte-identical to claude/r17-variants eeb959f4, and the identity table file is byte-identical to my registered R17_IDENTITY.json (sha256 a16fe610…).
- Lists: r17_screen_rp13 (24) plus dev4 (392) equal R16 strict_slow_all (416).
- r17_screen_run.sh:
  - RD14_BLIND=1; sealed_guard runs at start-up and inside play14 and decider14.
  - Every name's frozen base is verified before play.
  - R15 = ml (base), F1/F2 = ml_f1/ml_f2 via RD14_ML_CONFIGS, plus Thr, all in ONE play14 invocation per window. The arm order is a permutation seeded with sha256("17:" + list id + week offset), as in G7.
  - The ML seed is i%5 and shared by all three ML arms, so they are paired.
  - Identity is logged per slot (config, tree_sha256, frozen_verified).
- G12: env_identity (Chrome version and sha256, torch version, git and build) is in every row. The report refuses unless there is a single value.
- r17_report.py: R16 A1–A3/A8 unchanged (per-branch fetch, own-slice files, one source per window, 18:06Z classify, HARNESS_PERSIST, identity per label, ML-only first rung, row_sha256, A6 incl. cpu_busy).
- r17_verdict.py implements §4/G3/G7:
  - (a) CI < 0;
  - (b) the sim kill read from a JSON input (refuses if a label is missing; hash recorded);
  - (c) N_req = N_obs × ((2.5 + 1.2816) × SE_boot / |ub80|)² ≤ 2000, only if mean < 0 and ub80 < 0, computed on all 416 windows with imputation;
  - the ARM-fail rule (≤ R15);
  - worst-of-4 imputation; the 2% first-rung refusal; B 4000 and seed 17 (via the boot defaults);
  - VMAF report-only; sensitivities complete-case, keep-mismatches and excluding-reassigned (fragile flag); per source; commit and hashes.
- K1 (not blocking): when a slice is re-played on claude/r17H-K, screen_run.sh replays the WHOLE slice, and the source rule takes r17H first wherever it is complete. Windows that were already complete on the original branch would therefore be replaced by their re-play.
  This is outcome-blind and keeps one source per window, but it is unnecessary re-rolling. Suggest re-playing only the listed windows (a --windows file of the replay list), or making the rule "original if complete, else r17H". Decide before any re-play happens.
- K2 (disclosure): stagedata, results/stage, runs/stage and windows4_test are removed from the TREE, but their blobs stay in the branch HISTORY (552eb357's parent). A full clone carries them as objects; a blob-filtered clone only fetches them on demand.
  The sealed_guard tree check holds. Disclose "removed from tree, not from history". Before confirmation, check that materialize_r17.sh (git cat-file version) can only extract its pinned list plus the named tier files.
- Minor: HASHES14.json is not in sparse_paths.txt. This matters only if a worker runs scoring; the verdict runs on W1's box.

### CONFIRMATION (r17_confirm_run.sh / _retry.sh / r17_confirm_verdict.py): NOT YET SIGNED OFF
- C1 (major, G10 "A2 imputation and the ARM rule apply"): the confirmation verdict does not classify HARNESS vs ARM and does no worst-of-arms imputation.
  - Any missing session without 3 attempts makes verify fail, and a session that failed after 3 attempts drops the WHOLE window (allow_incomplete) for every arm.
  - r17_confirm_retry.sh re-plays any failed (window, arm), for every arm including the winner. Under A2, ARM failures are imputed, not re-played; only HARNESS failures are re-played (≤ 3), and Fugu has its own registered R15 3-attempt rule.
  - Fix: apply the 18:06Z classification. HARNESS → re-play, at most 3 attempts. ARM → impute with the worst arm in that window for the metric (per Tier S/G arm set). Fugu keeps the 3-attempt rule with complete-case for the Fugu primaries. Also state what the "ARM rule" means in confirmation (e.g. winner ARM fails ≤ Thr's?), or register that only imputation applies.
- C2 (major, interface): draw17.py writes tierG.json, tierG_windows.npz (keys set/pos/names/cap/rtt) and the sha256 file. The runner expects PREFIX.npz, PREFIX.json and PREFIX_ids.json (selwin contract), and the verdict reads `ids` and `stratum` from `<g-npz>.npz`; neither key exists in draw17's npz.
  Register a converter, or align the formats before the draw, so the unseal step cannot abort.
- C3: no guard stops `--mode unseal` from running twice ("ONCE"). Refuse if out/confirm_verdict.json exists, or if a marker committed at unseal exists.
- C4 (cosmetic): the Tier S comment says B = 10000, while the code uses B = a.B = 4000 (correct per G10). Fix the comment.
- OK as implemented: analysis14 is loaded through fcabr.analysis.scorer, which is sha-checked against HASHES14 (19fbb188), with seed 17 and B 4000. Tier S primary 1 = Thr − ML rebuffer (positive = ML better), recording-clustered. The bar requires all 10 z ≥ 2.5 with Thr rebuffer removed from Tier G. Identity equals the winner. ML first-rung deviation is limited to 2%. Env is single-valued. Blind-row checks are in place. The sim CONF enters as gate_holds and secondary_ok (I verify W3 separately).

## §R17-9 Step 0, independent recompute (unblocked by the coordinator at 20:24Z; committed BEFORE seeing W1's output)
Inputs: claude/r17-step0-0..4 (tips 23c858af, 8c57b04b, 204ed58c, 58a5a69a, 388956ba), rows plus logs of r17step0_rep<k>. The list is r17_step0.json from claude/r17-kit.
Code: pipeline/r17/v2/step0/v2_step0.py, my own; it reuses my R16 T3 scorer, which matched the registered scorer exactly on 5670 sessions.
- Input checks: 100/100 sessions ok (10 windows × 5 replays × 2 arms). 0 failures, 0 row_sha256 mismatches, 0 R15 identity failures (base b92fedba, frozen_verified), 0 torn gzip members.
- Statistic (G4 + 19:16Z S1): per window, the replay mean of R15 rebuffer minus the replay mean of Thr; pooled mean over 10 windows. The bootstrap is clustered by recording (9 clusters), B 4000, seed 17.
- Per window (R15−Thr): 4704 +0.0855 | 3153 +0.0107 | 3864 +0.0596 | 4563 −0.0740 | 1826 +0.0059 | 5105 +0.0081 | 523 −0.0193 | 3208 −0.0300 | 4351 +0.0064 | 2998 +0.0464.
- Pooled mean: +0.009924. Bootstrap 20th percentile: −0.002610 (SD_boot 0.013551). Not borderline: |p20| > 0.1 × SD.
RESULT (R16-V2): Step 0 does NOT REPRODUCE (p20 ≤ 0). Per §2, R17 STOPS: the excess on these windows is not distinguishable from replay noise at the registered one-sided 80% level.
I will next compare this with W1's registered-script output under the §R17-7 tolerance.

## §R17-10 Step 0 comparison with W1's registered output (claude/r17-kit 66af6293, realdash14/results/r17/step0/) under §R17-7: AGREE
- Inputs: the same 5 tips. 100/100 sessions are ok in both runs, with 0 failures, 0 identity failures and 0 row_sha256 mismatches. Windows used are identical, in the same order.
- Per-window replay-mean difference: max |Δ| 5.6e-17 (tolerance 1e-6). Pooled mean: Δ 5e-18. Bootstrap p20: Δ 1.1e-17 (same draws, tolerance 1e-9). B 4000, seed 17, 9 recording clusters.
- Decision: REPRODUCES = False in both. Not borderline.
FINAL: AGREE. Step 0 does not reproduce, and per §2 R17 STOPS.

# R18 (blind checker R16-V2). Review of the DRAFT pipeline/r18/R18_PREREG.md at main ef454716
## §R18-0 Blindness
- I know R15's and Thr's browser values on burned windows: R16's 416 strict-slow windows and the R17 Step 0 windows.
- I have read no R15 CONF, reserve_fresh, holdout500 or stageB500 rows. No R18 window exists yet.

## §R18-1 Review
BLOCKING
- B1 (§4, failure rule: the M2 false-pass path is back). §4 re-plays "any other ARM failure" up to 3 attempts, then DROPS the window from analysis14, with worst-arm imputation only as a sensitivity.
  - This undoes R16 A2 (ARM failures are never re-played; they are imputed as worst-of-arms) and 18:06Z.
  - Re-playing R15's own arm-caused failures (hangs, player errors) re-rolls its worst sessions. Dropping windows where R15 failed removes exactly its hard windows.
  - Fix: (i) re-play only HARNESS failures (the exact pre-playback messages or a zero-request log), at most 3 attempts. (ii) For arm-caused failures, apply the window's worst value over the 5 arms per metric BEFORE analysis14 (pre-processing; analysis14 is unchanged). Keep complete-case as the sensitivity.
    (iii) Fugu keeps R15's registered 3-attempt "did not finish" rule if that is what R15's looks used, but state it for Fugu only.
    (iv) Add a symmetric guard: if R15's ARM-failure count exceeds that of any comparator by more than the noise, R15 does not QUALIFY. Or simply impute, so that no guard is needed.
- B2 (§5 vs §2, simulator procedure contradiction). §5 says "exactly the R15 CONF procedure (gate14/conf_r15.py as registered, evaluator final, members 0+2 …)".
  - R15's CONF (03:19Z, 06 Nov) ran on the PLAIN sim. The "final" fidelity profile and members 0+2 were created in R16 (fit 13:58Z) and are not part of R15's CONF procedure.
  - Choose one: plain sim exactly as conf_r15.py (the R15 procedure; z ≥ 4 was registered for it), or final members 0+2 (a new procedure). Then register that choice, with the other reported as descriptive.
- B3 (§3, selection rule ambiguity). "draw14.enrich_select, first n/2 slow and first n/2 normal in hash order" (R15's rule) conflicts with "a parameterised copy of draw17.py", which keeps KEEP_M = 6000 per month and then applies a Random(seed) shuffle.
  - Name ONE rule, precisely: per month, which windows (hash order within the first week? which KEEP?); which 200 slow and 200 normal; whether there is one window per recording; and the shortfall order.
  - The population must match "the same population as R15's earlier looks", as §3 claims.

SHOULD-FIX
- S1 (§2, wording): the claim that FWER ≤ 0.05 over two looks is not exact. Look 1 used z ≥ 2.5 per primary (p 0.0062) with all 10 required; look 2 uses 2.81 (0.0025). Under the intersection-union logic the error of "passes on some look" is ≤ 0.0062 + 0.0025. That is conservative, so fine; state it that way.
- S2 (§3, power): give the expected P2 power under BOTH estimates now. Under the burned estimate (N_req 1,690) it is about 90%. Under the fresh estimate (reserve_fresh, −0.00058) it is likely < 10%. The report then cannot be read as a surprise. Disclose that the P2 bar is likely to fail on fresh data.
- S3 (§4, reassignment and single source): carry over R16 A3. Each window is sourced from one branch (original, else a reassigned branch, else r18H). The r18H re-play covers only the listed windows (my R17 K1). Provenance is recorded per window.
- S4 (§4, Fugu and arms): give the exact Fugu mode, the released adapter commit, the BOLA variant (bola-fix?) and the RobustMPC build, all as used in R15's looks. Hashes belong in the kit.
- S5 (§6, verdict parameters): give analysis14's seed (14050?) and B 10,000; that clustering is by recording; the drop/imputation accounting per arm; and that the verdict refuses on a missing session, an identity failure, a non-single env value, or more than 2% ML first-rung deviations.
- S6 (§4 kit base): claude/r18-kit is built from r17-kit ba8ff586, whose confirmation runner and verdict were NOT signed off (my R17-8 C1–C4: retry-all policy, the draw→runner npz/ids/stratum interface, no once-only unseal guard).
  These must be fixed in r18-kit. The r17-kit history still contains the sealed-path blobs: disclose this, and the cat-file materialize may extract only its pinned list.
- S7 (§3, draw17 never ran): assert that r17/draw/DRAW17.json does not exist, so that R17 drew nothing from Option A and R18 is the first draw. The disjointness list should also name the R17 screen lists (unplayed, same windows as R16's) for completeness.
- S8 (§4, workers): R17 workers have run R17 Step 0. Confirm that their trees have no R17/R16 outcome rows beyond the burned ones and that sealed_guard passes. They are idle workers, so they hold no outcomes of R18 windows by construction.

## §R18-2 (after the freeze) my tolerance will be registered here before unblinding, as in §R17-2: per-window ≤ 1e-6 (relative, all metrics), same-draw bootstrap ≤ 1e-9, identical decisions, sim z to 2 decimals.

## §R18-2 Handoff c7c06322 (pipeline/r18/HANDOFF_R18.md §4): B1–B3 and S1–S8 accepted. The B1 tightening is CONFIRMED
- An ML ARM failure is imputed with the window's WORST value over the 5 arms per metric. A comparator ARM failure, including Fugu's "did not finish", gets the window's BEST value, per metric direction. This happens before analysis14, which is unmodified.
- Both imputations push against R15, so ARM failures cannot help R15 on either side. This is stricter than the symmetric worst-arm rule, which is now a sensitivity, and I agree with it.
- What I will check in the kit: "best/worst" follows each metric's direction (rebuffer: min is best; VMAF and Yin: max is best). The imputation applies to the primary and to the secondary metrics fed to analysis14.
- IDENTITY_FAIL is never imputed and voids the session, as stated.
I wait for the freeze commit, which may come from a new coordinator session. Then: r18-kit sign-off, the draw disjointness re-check, and my tolerance (§R18-3) before unblinding.
