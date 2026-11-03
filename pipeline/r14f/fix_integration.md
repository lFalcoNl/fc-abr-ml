# Fix integration (phase B)

Changed (no locked file, no commit):
- gate_r14.py: cmd_shard passes fail_log=<ops>/lane_failures.log to play(); browser_sha256() (harness.chrome_sha256) is written to <ops>/chrome.sha256, committed with the shard and named in the commit message.
- keeper_r14.sh: gate exit 4 ("gate changed after pull") restarts at once and does not count as a restart without progress; exit 5 = wait; NEW launch_check: refuses with `restart refused: HEAD != LAUNCH` unless `git rev-parse --short HEAD` matches the last line of pipeline/p14_runs/rp14_ops/LAUNCH (else $LAUNCH; prefix match; none recorded = no check); self-test cases for all.
- rp14_final_poller.sh: calls `gate_r14.py final --require-local-shard`.
- launch_checklist_r14.md: step B.0 writes `launch <ISO utc> LAUNCH <sha>` to coordinator.log (first word `launch`, what gate_r14.launch_time() parses); step A.5 appends `LAUNCH <sha>` to rp14_ops/LAUNCH (amendments append a new line).
- gate_r14_selftest.py: new cases: harness failed row (play._play_job) -> shards -> cmd_final: failures section and claim14.failure_table agree (slot, class, tries); cmd_shard fail_log and browser hash; the checklist's launch line parsed by launch_time().
- test_from_findings14.py: retry tests pass sleep=lambda s: None.
- r14/outage14.py, real_trigger14.py, ssimb_core.py, leakage_dyn_imports.py, leakage_import_walk.py, test_comparator14.py docstring: repository from FCABR_REPO or the ancestor holding pipeline/lock_r13.py.
Left as is (reason): r14/dev_queue.sh (may be running), r14/statistics_rp9_*.py (read sealed rp9: not touched), markdown notes in r14/ (history).
Failed-row shape already agreed (failure.class, failure.slot, top-level tries); now tested end to end.
Open: LOST_DEADLINE_H and the lock_r14 DRAFT placeholders remain DRAFT; DRAFT = True kept.
Results: pipeline/r14f/TESTS.md.
