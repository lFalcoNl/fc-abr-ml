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
