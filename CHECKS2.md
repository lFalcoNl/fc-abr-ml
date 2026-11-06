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
