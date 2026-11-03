# Phase B review fixes: follow-up (verify, triage item 15, finish, re-sweep)

Read pipeline/r14f/briefs/resume/COMMON_R.md and pipeline/r14f/briefs/fix/COMMON_B.md first. Tag: fixB2.
The previous implementer (pipeline/r14f/fix_review_phaseB.md) applied the fixes for pipeline/r14f/review_phaseB.md (H1-H3, M1-M5,
L1-L11) and was stopped while its final 29-command sweep ran. Everything on disk is committed (HEAD of claude/r14-fable).
The sweep output is at /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/fixB/sweep/results.md:
item 15 FAILED (6 failures in abr_v2/tests/unit: test_ceiling x3, test_export x3 (ModuleNotFoundError?)), the rest passed.

Do:
1. Verify that every change claimed in fix_review_phaseB.md's table is actually in the committed tree (grep the named functions:
   keeper_r14.sh launch_check with merge-base, claim14.exclude_lost, gate_r14.locked_paths/BOUND_AT_IMPORT/check_bound,
   rp14_final_poller.sh worktree pull, ff.lane_escalation, EXIT_PUSH 6, _pull exit 7, prereg14_check.OPS_KEYS, _check_accounting,
   repair_jsonl, chrome_override, secondary_missing, p1203_variants(which=), environment.json, pathspec commit, script_procs).
   List anything missing or half-done and finish it.
2. Triage item 15: run the 6 failing tests alone; decide whether each fails on origin/main too (use `git worktree add` of
   origin/main in the scratch dir, same command) and whether it is environmental (missing onnx / onnxruntime: say so, do not
   install anything from the network without reporting it) or caused by the R14 changes. Fix only what the R14 changes broke.
   Record the verdict per test.
3. L5 leftover (hash the whole chrome-linux/ dir, keeper preflight hashing the RAM copy): implement if < 1 h, else write the exact
   remaining steps in fix_review_phaseB.md.
4. Re-run the full sweep (scratchpad r14f/fixB/sweep.py, same 29 commands + 15b) and replace/append the section
   "Re-run after the phase B review fixes" in pipeline/r14f/TESTS.md with the real outputs (PASS/FAIL per item, item 15 with the
   triage verdict). The three lock checks must print OK at the end.
5. Report: what was missing, what you changed (file:line), the sweep table, what remains open.
