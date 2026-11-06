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
