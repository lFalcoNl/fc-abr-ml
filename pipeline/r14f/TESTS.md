# R14 test sweep (phase B integration)

Every command was run from /home/user/fc-abr-ml (the cd inside a command is part of it) with the output below copied from the run files; scratch dir /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/INT. The sweep ran sequentially after all integration edits (rows 1-3 and 27-29 are the lock checks before and after). A dev run shared the CPUs. Output shown = the last lines (long lines cut at 400 characters).

## 1. PASS

```
$ python3 pipeline/lock_rp10.py check
RP10.lock OK
[exit 0]
```

## 2. PASS

```
$ python3 pipeline/lock_s11.py check
S11.lock OK
[exit 0]
```

## 3. PASS

```
$ python3 pipeline/lock_r13.py check
R13.lock OK
[exit 0]
```

## 4. PASS

```
$ cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml PYTHONPATH=../pipeline python3 ../pipeline/gate_r14.py --self-test
ok   gate.launch_time() reads the checklist's line
machine 1: 0 pushed rows restored
ok   cmd_shard passes fail_log=<ops>/lane_failures.log to play()
ok   cmd_shard records the browser sha256 (commit message and ops/chrome.sha256)
ok   the real files are bound at import (gate, from_findings14, claim14)
ok   realplayer14/control.py COMPARATORS == claim14.comparators()
ok   ... and its fallback roster (used if claim14 cannot be imported) names the same comparators
gate_r14 self-test OK
[exit 0]
```

## 5. PASS

```
$ cd abr_v2 && python3 ../pipeline/gate_r14.py protocol
{"DRAFT": true, "order_seed": 14052, "machines": 50, "push_every": 3000, "windows": 6000, "windows_per_machine": [120], "segments": 2, "segment_windows_per_machine": 60, "windows_per_machine_seed": [24], "windows_per_machine_seed_segment": [12], "problems": []}
50 machines (machine 0 = the coordinator), 6000 windows: [120] per machine in 2 segments of 60 (PUSH_EVERY 3000); per machine-seed cell [24], per segment [12]; CONSISTENT
[exit 0]
```

## 6. PASS

```
$ cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml WORKERS=2 GATE_DRY_OUT=/tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/INT/dry python3 ../pipeline/gate_r14.py dry 12 --compare ../pipeline/p11_runs/t15_rp9/rp9.jsonl --allow-partial --allow-new-metrics
[1;33mWARNING[1;0m - p1203Pq - O21 has no scores, will assume constant high quality audio.
[1;33mWARNING[1;0m - p1203Pq - O21 has no scores, will assume constant high quality audio.
{"dry_rp9_12": true, "passed": 289, "of": 540, "second_seed_passed": 290}
dry_compare: 1020 values compared over 12 windows and 5 labels, 0 differences (tol 0.0)
  labels compared: ml_s0, ml_s1, ml_s2, ml_s3, ml_s4
  gate labels with no development file/rows (NOT compared): bba, bola, cons_bola_bt12, cons_mpc_h8, cons_robustmpc_h8, fugu, mpc, pensieve_puffer, robustmpc, ttp_mpc
  development rows not in the dry output (not compared): 14940
dry_compare OK: 0 differences
[exit 0]
```

## 7. PASS

```
$ python3 pipeline/dry_compare_r14.py --self-test
ok 13: empty input fails (nothing compared)
ok 14: candidate-prefixed label maps
ok 15: ambiguous prefixed label is not mapped
ok 16: files: gate rows.jsonl directory vs per-controller directory, exit 0, JSON written
ok 17: files: a planted difference gives exit 1
ok 18: files: the same rows.jsonl file on both sides, exit 0
ok 19: a missing path exits 2
dry_compare self-test OK (19 checks)
[exit 0]
```

## 8. PASS

```
$ cd pipeline && python3 -m pytest -q -p no:cacheprovider test_claim14.py test_lock_r14.py
...............................                                          [100%]
31 passed in 8.05s
[exit 0]
```

## 9. PASS

```
$ cd pipeline && python3 claim14.py --self-test
ok   a missing window is refused
ok   4 exclusions exceed MAX_EXCLUDED=3
ok   2 failed windows: excluded, listed, per-slot table
ok   tipping point: bba qoe_lin flips at some k in 1..30
ok   lost machines 3 and 17: 5760 windows, seeds balanced
ok   losing 11 machines (< MIN_ANALYSED) is refused
ok   format_p at the floor
claim14 self-test OK
[exit 0]
```

## 10. PASS

```
$ cd pipeline && python3 prereg14_check.py --self-test
ok   a changed NI stall margin is reported
ok   a pool that differs from the code is reported
ok   a missing claim constant is reported
ok   module_consts evaluates arithmetic and tuple targets
ok   the real skeleton has no problem except open decisions and not-yet-written claim constants (T3 keys)
info 0 claim constants are not yet in PREREG section 8
info the skeleton still has 0 open-marker lines covering []
prereg14_check self-test OK
[exit 0]
```

## 11. PASS

```
$ python3 pipeline/lock_r14.py --self-test
lock_r14 self-test: 11 scenarios passed (TODO block, uncovered refusal, prune+ledger, full write/check, edit caught, new spec file caught, stale lock vs new import caught, draw output joins, missing file/gate, environment record + warning, rp13 look without result refuses; more in test_lock_r14.py)
lock_r14 self-test OK
[exit 0]
```

## 12. PASS

```
$ python3 pipeline/lock_r14.py status --gate pipeline/gate_r14.py
  DRAFT TODO: model files of the frozen candidate
  DRAFT TODO: new policy, rule and test modules of the frozen candidate
files to lock: 299; listed but missing: 0 []
import-graph test on the files to lock: OK

preconditions (base lock sha256, rp13 look without result): OK
INFO: abandoned gate in LOCKS / locked files: ['pipeline/gate_s11.py']
problems: 0; write still refuses while the 3 DRAFT placeholders are open (freeze step)
[exit 0]
```

## 13. PASS

```
$ python3 pipeline/import_graph.py --self-test
import_graph self-test OK
[exit 0]
```

## 14. PASS

```
$ python3 pipeline/draw_r14.py --self-test
draw_r14 self-test: 10 checks passed
draw_r14 self-test OK
[exit 0]
```

## 15. PASS

```
$ cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml PYTHONPATH=src:../pipeline python3 -m pytest -q -p no:cacheprovider ../pipeline/test_from_findings14.py ../pipeline/r14/test_comparator14.py ../realplayer14/tests
pipeline/test_from_findings14.py::test_profile_cleanup_and_disk
  /usr/local/lib/python3.13/site-packages/_pytest/python.py:191: PytestReturnNotNoneWarning: Test functions should return None, but pipeline/test_from_findings14.py::test_profile_cleanup_and_disk returned <class 'str'>.
  Did you mean to use `assert` instead of `return`?
  See https://docs.pytest.org/en/stable/how-to/assert.html#return-not-none for more information.
    warnings.warn(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
92 passed, 11 warnings in 316.93s (0:05:16)
[exit 0]
```

## 16. PASS

```
$ sh pipeline/keeper_r14.sh --self-test
ok   12-character LAUNCH, 7-character HEAD: ok
ok   HEAD != LAUNCH: refused with a message
ok   an amendment line moves LAUNCH (last line wins; the file beats the env)
ok   tick refuses to start on HEAD != LAUNCH
ok   tick: exit 4 restarts at once, noprog unchanged
ok   tick: exit 5 waits (no restart, noprog unchanged)
ok   SOCK_GLOB equals the harness's socket pattern
keeper self-test OK (fake directory /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/INT/tmp/tmp.bBnKFv9Z0Q)
[exit 0]
```

## 17. PASS

```
$ sh pipeline/rp14_m0_restore.sh --self-test
ok   heavy job is listed
ok   heavy refusal logged (one line)
ok   heavy refusal: no start line
ok   unfinished rebase refuses
ok   failed lock check refuses
ok   failed lock check logged
ok   final recorded refuses
rp14_m0_restore self-test OK (fake directory /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/INT/tmp/tmp.qaE8R3W0C7)
[exit 0]
```

## 18. PASS

```
$ sh pipeline/rp14_machine_setup.sh --self-test
ok   second add_excludes adds none (idempotent)
ok   an unrelated existing line is kept
ok   rows.jsonl, gate_run.log and lane_failures.log are ignored (3)
ok   the shard, interruptions.log and heartbeat stay visible to git
ok   plan checks lock_r13 then lock_r14
ok   plan names the pinned Chromium
ok   setup lock list equals gate_r14.py LOCKS
rp14_machine_setup self-test OK (fake directory /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/INT/tmp/tmp.EIRH88FScH)
[exit 0]
```

## 19. PASS

```
$ sh pipeline/rp14_final_poller.sh --self-test
ok   different key order does not match (gate must keep the order)
ok   coordinator.log is on origin/main
ok   the commit touches only coordinator.log
ok   the unrelated staged file stays staged, uncommitted
ok   the work tree is clean of coordinator.log changes
ok   commit_coord waits for the gate's git lock
ok   the locked commit reached origin
rp14_final_poller self-test OK (fake directory /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/INT/tmp/tmp.RivT5OraSc)
[exit 0]
```

## 20. PASS

```
$ sh pipeline/rp14_status.sh --self-test
ok   no final result yet
ok   coordinator.log counted
ok   no row content printed
ok   final result counted
ok   M = 50: shards out of 50, 120 per machine, segments of 60
ok   fresh local heartbeat is ok
ok   non-integer MACHINES reported
rp14_status self-test OK (fake directory /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/INT/tmp/tmp.SHXgt6OASb)
[exit 0]
```

## 21. PASS

```
$ python3 pipeline/rp14_kill.py --self-test
ok   SIGKILL only to the one that ignored SIGTERM
ok   no keeper, poller, scoring gate, RP13 process, caller or ancestor was signalled
ok   real process found by its unique mark only
ok   real marked process stopped
ok   unmarked process untouched
ok   R14 marks name no R13 file
ok   every R13 name is a keeper (never signalled)
rp14_kill self-test OK
[exit 0]
```

## 22. PASS

```
$ sh pipeline/test_rp14_worker_wait.sh
ok   it prints the last line
ok   a new 'finished' line ends the wait
ok   a stale heartbeat ends the wait with KEEPER DEAD
ok   KEEPER DEAD also prints the last log line
ok   a missing heartbeat ends the wait after the limit
ok   model pin stated
ok   workers never commit is stated in the Never section and the setup section
worker wait test OK
[exit 0]
```

## 23. PASS

```
$ for f in pipeline/*.sh; do sh -n $f && dash -n $f && echo "syntax ok $f"; done
syntax ok pipeline/rp14_machine_setup.sh
syntax ok pipeline/rp14_status.sh
syntax ok pipeline/rp9_look_poller.sh
syntax ok pipeline/rp9_machine_keeper.sh
syntax ok pipeline/rp9_machine_setup.sh
syntax ok pipeline/rp9_resume.sh
syntax ok pipeline/rp9_switch.sh
syntax ok pipeline/test_rp14_worker_wait.sh
[exit 0]
```

## 24. PASS

```
$ python3 -c "
import re;h=open(\"realplayer14/player.html\").read()
m=re.findall(r\"<script[^>]*>(.*?)</script>\",h,re.S);open(\"/tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/INT/player.js\",\"w\").write(\"\\n\".join(m))" && node --check /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/INT/player.js && echo NODE_OK
NODE_OK
[exit 0]
```

## 25. PASS (rerun)

```
$ python3 pipeline/r14/operations_count_interruptions.py | head -20
== RP13-coord: 58 lines
   45  finished
    7  other note
Traceback (most recent call last):
  File "/home/user/fc-abr-ml/pipeline/r14/operations_count_interruptions.py", line 29, in <module>
    for cls,n in tot.most_common(): print(f"  {n:3d}  {cls}")
                                    ~~~~~^^^^^^^^^^^^^^^^^^^^
BrokenPipeError: [Errno 32] Broken pipe
[exit 0]
```
First run (piped to head -20): rc 0 of the pipe, but the script died with BrokenPipeError when head closed the pipe (traceback below); rerun with output to a file: rc=0, same first lines.

## 26. PASS

```
$ cd pipeline && python3 prereg14_check.py PREREG_R14.md
PREREG_R14 check OK: nothing open, constants agree
[exit 0]
```

## 27. PASS

```
$ python3 pipeline/lock_rp10.py check
RP10.lock OK
[exit 0]
```

## 28. PASS

```
$ python3 pipeline/lock_s11.py check
S11.lock OK
[exit 0]
```

## 29. PASS

```
$ python3 pipeline/lock_r13.py check
R13.lock OK
[exit 0]
```

## Notes

- 25 rerun, exact command: python3 pipeline/r14/operations_count_interruptions.py > file (rc=0). First lines of the file: '== RP10: 78 lines', '32  lane failure (keeper rule)', '31  keeper start', '5  container restart'.
- keeper_r14.sh also passes under dash (keeper self-test run under sh and under dash, both ended 'keeper self-test OK').
- Added this phase B: keeper HEAD == LAUNCH check (rows: "HEAD != LAUNCH" cases in 16), exit 4 / exit 5 handling (16), gate cmd_shard fail_log + browser hash (4), launch line (4), failed-row end-to-end (4).
- Not run (impossible here): a real Chromium/mahimahi session, shellcheck, ruff.

## Table

| # | command | result | covers |
|---|---|---|---|
| 1 | `python3 pipeline/lock_rp10.py check` | PASS | lock integrity (all) |
| 2 | `python3 pipeline/lock_s11.py check` | PASS | lock integrity |
| 3 | `python3 pipeline/lock_r13.py check` | PASS | lock integrity |
| 4 | `cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml PYTHONPATH=../pipeline python3 ../pipeline/gate_r14.py --self-test` | PASS | gate self-test: operations-2/3/5/6, statistics-8, leakage-6/7, F-fairness-3, failed-row shape end to end, launch line, fail_log, browser hash, self-binding |
| 5 | `cd abr_v2 && python3 ../pipeline/gate_r14.py protocol` | PASS | protocol consistency (M=50, PUSH_EVERY 3000, segments of 60) |
| 6 | `cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml WORKERS=2 GATE_DRY_OUT=/tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad` | PASS | dry run on 12 rp9 windows equals the development rows (F-metrics-2, rp13risk-4) |
| 7 | `python3 pipeline/dry_compare_r14.py --self-test` | PASS | dry_compare tool |
| 8 | `cd pipeline && python3 -m pytest -q -p no:cacheprovider test_claim14.py test_lock_r14.py` | PASS | claim14 (statistics-8, F-statistics-3/4, metrics-1) and lock_r14 (leakage-2/3/4/6/7) |
| 9 | `cd pipeline && python3 claim14.py --self-test` | PASS | claim14 self-test |
| 10 | `cd pipeline && python3 prereg14_check.py --self-test` | PASS | prereg14_check self-test |
| 11 | `python3 pipeline/lock_r14.py --self-test` | PASS | lock_r14 self-test |
| 12 | `python3 pipeline/lock_r14.py status --gate pipeline/gate_r14.py` | PASS | lock_r14 status on the real tree (leakage-2..7) |
| 13 | `python3 pipeline/import_graph.py --self-test` | PASS | import graph (leakage-3/4) |
| 14 | `python3 pipeline/draw_r14.py --self-test` | PASS | draw_r14 |
| 15 | `cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml PYTHONPATH=src:../pipeline python3 -m pytest -q -p no:cacheprovider ../pipeline/test_from_findings14.py .` | PASS | from_findings14 retry/failure tests, comparator14 tests, realplayer14 tests (operations-3/5/6, planner-4/5, metrics-2, fairness-3/9) |
| 16 | `sh pipeline/keeper_r14.sh --self-test` | PASS | keeper: stall rules, lane class, exit 4/5, HEAD==LAUNCH (D12, leakage-1), Chromium pin (operations-6) |
| 17 | `sh pipeline/rp14_m0_restore.sh --self-test` | PASS | M0 restore (F-operations-2) |
| 18 | `sh pipeline/rp14_machine_setup.sh --self-test` | PASS | machine setup (operations-5/6) |
| 19 | `sh pipeline/rp14_final_poller.sh --self-test` | PASS | final poller (operations-7, F-operations-6) |
| 20 | `sh pipeline/rp14_status.sh --self-test` | PASS | status script |
| 21 | `python3 pipeline/rp14_kill.py --self-test` | PASS | kill script |
| 22 | `sh pipeline/test_rp14_worker_wait.sh` | PASS | worker wait command (F-operations-4) |
| 23 | `for f in pipeline/*.sh; do sh -n $f && dash -n $f && echo "syntax ok $f"; done` | PASS | POSIX syntax of every .sh |
| 24 | `python3 -c "
import re;h=open(\"realplayer14/player.html\").read()
m=re.findall(r\"<script[^>]*>(.*?)</script>\",h,re.S);open(\"/tmp/claude-0/-home-us` | PASS | player.html script parses |
| 25 | `python3 pipeline/r14/operations_count_interruptions.py / head -20` | PASS (rerun) | interruption counts (operations-1 classes) |
| 26 | `cd pipeline && python3 prereg14_check.py PREREG_R14.md` | PASS | PREREG_R14 constants vs code |
| 27 | `python3 pipeline/lock_rp10.py check` | PASS | lock |
| 28 | `python3 pipeline/lock_s11.py check` | PASS | lock |
| 29 | `python3 pipeline/lock_r13.py check` | PASS | lock |

## Re-run after the phase B review fixes

Run 2026-11-03 by fixB2 (`sweep.py`, 29 commands + 15b, outputs below are the last 25 lines of each). The three lock checks
(rows 1-3 before, 27-29 after) print OK. Item 15 is FAIL in the raw table and is triaged as NOT caused by R14:

| failing test | origin/main (detached worktree, same command) | cause | verdict |
|---|---|---|---|
| tests/unit/test_export.py::test_onnx_export_matches_eager_within_tolerance | fails | `ModuleNotFoundError: onnxscript` (onnx / onnxruntime / onnxscript not installed; nothing installed from the network) | environmental |
| tests/unit/test_export.py::test_parity_reports_all_three_heads | fails | same | environmental |
| tests/unit/test_export.py::test_dynamic_batch_axis_allows_any_batch | fails | same | environmental |
| tests/unit/test_ceiling.py::test_reference_dominates_when_given_the_controller_schedule | fails | `FileNotFoundError datasets/real_traces/mobile_4g_lte/logs_all.zip` (untracked data not in this checkout) | environmental |
| tests/unit/test_ceiling.py::test_bare_search_is_strong_but_not_guaranteed_on_real_traces | fails | same | environmental |
| tests/unit/test_ceiling.py::test_fixed_rung_schedules_are_always_considered | fails | same | environmental |

All other tests of item 15 (pipeline/test_from_findings14.py and the remaining abr_v2 tests) pass; item 15b: 75 passed.

## 1. PASS

```
$ python3 pipeline/lock_rp10.py check
RP10.lock OK
[exit 0; 1 s]
```

## 2. PASS

```
$ python3 pipeline/lock_s11.py check
S11.lock OK
[exit 0; 1 s]
```

## 3. PASS

```
$ python3 pipeline/lock_r13.py check
R13.lock OK
[exit 0; 1 s]
```

## 4. PASS

```
$ cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml PYTHONPATH=../pipeline python3 ../pipeline/gate_r14.py --self-test
ok   L1: a scored index that is also failed is refused
ok   L1: a failed index outside the registered windows is refused
ok   local_shard_procs: only the 'gate_r14.py ... shard' process counts
ok   local_shard_procs finds a real running shard process
ok   ... and not after it exited
ok   unchanged code: check_bound passes
gate changed after pull; restart required (claim14.py)
ok   cmd_shard: a pull that changes claim14.py -> 'gate changed after pull; restart required', exit 4, nothing played
gate changed after pull; restart required (harness.py)
ok   H3a: a pull that changes only the harness -> 'gate changed after pull; restart required', exit 4, nothing played
ok   cmd_final: a pull that changes the gate -> exit 4 and the ops log
ok   H1: the checklist commits rp14_ops/LAUNCH once and the worker doc tests 'contains', not 'equals'
ok   the checklist's launch step writes a 'launch <ISO utc>' line
ok   gate.launch_time() reads the checklist's line
ok   M3: a clone behind origin restores the shard its pull delivers (4 rows) instead of replaying them
ok   L5: an environment override of the pinned Chromium is refused
machine 1: 0 pushed rows restored
ok   cmd_shard passes fail_log=<ops>/lane_failures.log to play()
ok   L9: every shard commit carries the environment record (python, packages, freeze hash, Chromium hash)
ok   M4: the committed copies come from the local ops files (heartbeat, lane_failures.log ... are copied under the lock)
ok   cmd_shard records the browser sha256 (commit message and ops/chrome.sha256)
ok   H3a: the whole locked set is bound at import (gate, from_findings14, claim14 AND harness, play, abr ...)
ok   realplayer14/control.py COMPARATORS == claim14.comparators()
ok   ... and its fallback roster (used if claim14 cannot be imported) names the same comparators
gate_r14 self-test OK
[exit 0; 16 s]
```

## 5. PASS

```
$ cd abr_v2 && python3 ../pipeline/gate_r14.py protocol
{"DRAFT": true, "order_seed": 14052, "machines": 50, "push_every": 3000, "windows": 6000, "windows_per_machine": [120], "segments": 2, "segment_windows_per_machine": 60, "windows_per_machine_seed": [24], "windows_per_machine_seed_segment": [12], "problems": []}
50 machines (machine 0 = the coordinator), 6000 windows: [120] per machine in 2 segments of 60 (PUSH_EVERY 3000); per machine-seed cell [24], per segment [12]; CONSISTENT
[exit 0; 0 s]
```

## 6. PASS

```
$ cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml WORKERS=2 GATE_DRY_OUT=/tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/fixB/sweep/dry python3 ../pipeline/gate_r14.py dry 12 --compare ../pipeline/p11_runs/t15_rp9/rp9.jsonl --allow-partial --allow-new-metrics
{"dry_rp9_12": true, "passed": 289, "of": 540, "second_seed_passed": 290, "sup_passed": null, "sup_of": null, "ni_passed": null, "ni_of": null}
dry_compare: 1020 values compared over 12 windows and 5 labels, 0 differences (tol 0.0)
  labels compared: ml_s0, ml_s1, ml_s2, ml_s3, ml_s4
  gate labels with no development file/rows (NOT compared): bba, bola, cons_bola_bt12, cons_mpc_h8, cons_robustmpc_h8, fugu, mpc, pensieve_puffer, robustmpc, ttp_mpc
  development rows not in the dry output (not compared): 14940
dry_compare OK: 0 differences
[exit 0; 4 s]
```

## 7. PASS

```
$ python3 pipeline/dry_compare_r14.py --self-test
ok 1: identical rows: 24 values, 0 differences, pass
ok 2: one value changed by 1e-12: exactly 1 difference found, fail
ok 3: the same change passes only under an explicit tol 1e-9
ok 4: NaN equals NaN
ok 5: 1.0 vs NaN differs
ok 6: dry label with no development rows: listed, fails unless --allow-partial
ok 7: extra development row is reported, not a failure
ok 8: window name mismatch fails
ok 9: a metric on one side only fails
ok 10: a metric only the dry row has passes with --allow-new-metrics
ok 11: a metric only the development row has still fails
ok 12: development format {i, row: {name, m}} (t15_rp9/rp9.jsonl) loads
ok 13: empty input fails (nothing compared)
ok 14: candidate-prefixed label maps
ok 15: ambiguous prefixed label is not mapped
ok 16: files: gate rows.jsonl directory vs per-controller directory, exit 0, JSON written
ok 17: files: a planted difference gives exit 1
ok 18: files: the same rows.jsonl file on both sides, exit 0
ok 19: a missing path exits 2
dry_compare self-test OK (19 checks)
[exit 0; 0 s]
```

## 8. PASS

```
$ cd pipeline && python3 -m pytest -q -p no:cacheprovider test_claim14.py test_lock_r14.py
......................................                                   [100%]
38 passed in 8.32s
[exit 0; 9 s]
```

## 9. PASS

```
$ cd pipeline && python3 claim14.py --self-test
ok   tests(p1203='r13') equals claim13.tests() on the same rows and seed
ok   the R14 seeds differ from R13's
ok   pool: ten comparators, R13's six first
ok   CONS_COMPARATORS equals from_findings14.CONS_ROSTER
ok   conservative specs match their labels
ok   P.1203 is secondary by default (9 primary tests)
ok   counts are split: sup 45 + ni 45 = 90, all pass
ok   a stall_count regression of 0.1 vs cons_mpc_h8 fails that NI test only
ok   ... and it is a non-inferiority test
ok   ... while the same stalls vs bba stay superiority
ok   sign-flip p is in [0,1] and agrees in direction on a clear win
ok   a missing window is refused
ok   4 exclusions exceed MAX_EXCLUDED=3
ok   2 failed windows: excluded, listed, per-slot table
ok   tipping point: bba qoe_lin flips at some k in 1..30
ok   lost machines 3 and 17: 5760 windows, seeds balanced
ok   losing 11 machines (< MIN_ANALYSED) is refused
ok   one lost segment: 5940 windows, seeds balanced, machine 7's segment 1 kept
ok   the old whole-machine name is a wrapper
ok   format_p at the floor
claim14 self-test OK
[exit 0; 3 s]
```

## 10. PASS

```
$ cd pipeline && python3 prereg14_check.py --self-test
ok   a missing constant is reported
ok   PUSH_EVERY 500 vs the code's 50 x MACHINES = 600 is reported
ok   a MAX_EXCLUDED that differs from the code is reported
ok   a P.1203 switch that differs from the code is reported
ok   a changed NI stall margin is reported
ok   a pool that differs from the code is reported
ok   a missing claim constant is reported
ok   module_consts evaluates arithmetic and tuple targets
ok   M5: a changed segment_deadline_h is reported
ok   M5: a changed retries is reported
ok   M5: a changed backoff_s is reported
ok   M5: a changed machine_classes is reported
ok   M5: a changed session_timeout_s is reported
ok   M5: a changed quiet_s is reported
ok   M5: a changed ni_startup_s is reported
ok   M5: a changed ni_bitrate_mbps is reported
ok   M5: a changed ni_ssim_db is reported
ok   M5: a changed ni_overrides is reported
ok   M5: a missing retries constant is reported
ok   M5: a SEGMENT_DEADLINE_H changed in the gate (PREREG still 18,30) is reported
ok   M5: lanes (compared with the gate's LANES) is reported when it differs
ok   the real skeleton has no problem except open decisions and not-yet-written claim constants (T3 keys)
info 0 claim constants are not yet in PREREG section 8
info the skeleton still has 0 open-marker lines covering []
prereg14_check self-test OK
[exit 0; 0 s]
```

## 11. PASS

```
$ python3 pipeline/lock_r14.py --self-test
lock_r14 self-test: 11 scenarios passed (TODO block, uncovered refusal, prune+ledger, full write/check, edit caught, new spec file caught, stale lock vs new import caught, draw output joins, missing file/gate, environment record + warning, rp13 look without result refuses; more in test_lock_r14.py)
lock_r14 self-test OK
[exit 0; 0 s]
```

## 12. PASS

```
$ python3 pipeline/lock_r14.py status --gate pipeline/gate_r14.py
gate: pipeline/gate_r14.py (present)
open TODO markers: 3 (3 documented DRAFT placeholders of the frozen candidate, 0 other)
  DRAFT TODO: candidate spec file(s)
  DRAFT TODO: model files of the frozen candidate
  DRAFT TODO: new policy, rule and test modules of the frozen candidate
files to lock: 299; listed but missing: 0 []
import-graph test on the files to lock: OK

preconditions (base lock sha256, rp13 look without result): OK
INFO: abandoned gate in LOCKS / locked files: ['pipeline/gate_s11.py']
problems: 0; write still refuses while the 3 DRAFT placeholders are open (freeze step)
[exit 0; 3 s]
```

## 13. PASS

```
$ python3 pipeline/import_graph.py --self-test
import_graph self-test OK
[exit 0; 0 s]
```

## 14. PASS

```
$ python3 pipeline/draw_r14.py --self-test
draw_r14 self-test: 10 checks passed
draw_r14 self-test OK
[exit 0; 0 s]
```

## 15. FAIL

```
$ cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml PYTHONPATH=src:../pipeline python3 -m pytest -q -p no:cacheprovider ../pipeline/test_from_findings14.py .
    warnings.warn(

::test_profile_cleanup_and_disk
  /usr/local/lib/python3.13/site-packages/_pytest/python.py:191: PytestReturnNotNoneWarning: Test functions should return None, but ::test_profile_cleanup_and_disk returned <class 'str'>.
  Did you mean to use `assert` instead of `return`?
  See https://docs.pytest.org/en/stable/how-to/assert.html#return-not-none for more information.
    warnings.warn(

tests/unit/test_model.py::test_output_ranges
  /home/user/fc-abr-ml/abr_v2/tests/unit/test_model.py:34: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
  Consider using tensor.detach() first. (Triggered internally at /__w/pytorch/pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:820.)
    assert float(out.stall_risk.min()) >= 0.0 and float(out.stall_risk.max()) <= 1.0

tests/unit/test_p1203.py::test_publication_scorer_reports_p1203
  /usr/local/lib/python3.13/site-packages/scipy/stats/_axis_nan_policy.py:601: RuntimeWarning: Precision loss occurred in moment calculation due to catastrophic cancellation. This occurs when the data are nearly identical. Results may be unreliable.
    res = hypotest_fun_out(*samples, **kwds)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/unit/test_ceiling.py::test_reference_dominates_when_given_the_controller_schedule
FAILED tests/unit/test_ceiling.py::test_bare_search_is_strong_but_not_guaranteed_on_real_traces
FAILED tests/unit/test_ceiling.py::test_fixed_rung_schedules_are_always_considered
FAILED tests/unit/test_export.py::test_onnx_export_matches_eager_within_tolerance
FAILED tests/unit/test_export.py::test_parity_reports_all_three_heads - Modul...
FAILED tests/unit/test_export.py::test_dynamic_batch_axis_allows_any_batch - ...
[exit 1; 108 s]
```

## 15b. PASS

```
$ cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml PYTHONPATH=src:../pipeline python3 -m pytest -q -p no:cacheprovider ../realplayer14/tests
........................................................................ [ 96%]
...                                                                      [100%]
75 passed in 216.00s (0:03:35)
[exit 0; 217 s]
```

## 16. PASS

```
$ sh pipeline/keeper_r14.sh --self-test
ok   quick_check refuses when the pinned path is missing
ok   quick_check fails without mm-link
ok   quick_check fails without the rp user
ok   preflight passes
ok   preflight refuses on low disk
ok   tick refuses to restart on a different Chromium
ok   refusal logged
ok   no LAUNCH recorded: no ancestor check, lock check passes
ok   HEAD == LAUNCH (env): ok
ok   40-character LAUNCH: ok
ok   H1: LAUNCH, then a shard commit, then a restart passes (the old HEAD == LAUNCH refused it)
ok   ... a commit touching realplayer14/ passes the ancestor test (the lock check is what catches it)
ok   H1: a changed locked file is refused through the lock check
ok   HEAD does not contain LAUNCH (a commit on another line): refused with a message
ok   LAUNCH not a commit of this clone: refused (pull first)
ok   R14.lock missing (before the freeze): refusal with a clear message
ok   an amendment line moves LAUNCH (last line wins; the file beats the env)
ok   tick refuses to start when HEAD does not contain LAUNCH
ok   tick refuses to start on a failed lock check
ok   M4: git_fetch waits for the gate's git lock
ok   M2: gate exit 6 (the last push failed) is not FINISHED
ok   tick: exit 4 restarts at once, noprog unchanged
ok   tick: exit 5 waits (no restart, noprog unchanged)
ok   SOCK_GLOB equals the harness's socket pattern
keeper self-test OK (fake directory /tmp/tmp.frC9XscWUl)
[exit 0; 31 s]
```

## 16b. PASS

```
$ dash pipeline/keeper_r14.sh --self-test
ok   quick_check refuses when the pinned path is missing
ok   quick_check fails without mm-link
ok   quick_check fails without the rp user
ok   preflight passes
ok   preflight refuses on low disk
ok   tick refuses to restart on a different Chromium
ok   refusal logged
ok   no LAUNCH recorded: no ancestor check, lock check passes
ok   HEAD == LAUNCH (env): ok
ok   40-character LAUNCH: ok
ok   H1: LAUNCH, then a shard commit, then a restart passes (the old HEAD == LAUNCH refused it)
ok   ... a commit touching realplayer14/ passes the ancestor test (the lock check is what catches it)
ok   H1: a changed locked file is refused through the lock check
ok   HEAD does not contain LAUNCH (a commit on another line): refused with a message
ok   LAUNCH not a commit of this clone: refused (pull first)
ok   R14.lock missing (before the freeze): refusal with a clear message
ok   an amendment line moves LAUNCH (last line wins; the file beats the env)
ok   tick refuses to start when HEAD does not contain LAUNCH
ok   tick refuses to start on a failed lock check
ok   M4: git_fetch waits for the gate's git lock
ok   M2: gate exit 6 (the last push failed) is not FINISHED
ok   tick: exit 4 restarts at once, noprog unchanged
ok   tick: exit 5 waits (no restart, noprog unchanged)
ok   SOCK_GLOB equals the harness's socket pattern
keeper self-test OK (fake directory /tmp/tmp.XsBWNCcp6Z)
[exit 0; 31 s]
```

## 17. PASS

```
$ sh pipeline/rp14_m0_restore.sh --self-test
ok   line says the keeper check passed
ok   no m0 directory is created
ok   only the local coordinator log written
ok   fake poller started
ok   fake keeper 0 started
ok   second run does not start a second poller
ok   second run does not start a second keeper 0
ok   finished machine 0: keeper not restarted
ok   failed keeper check refuses
ok   failed keeper check logged (one line)
ok   failed keeper check: no start line
ok   scan lists the exp_ script
ok   scan lists puffer6.py build
ok   scan ignores puffer6.py info
ok   heavy job refuses
ok   heavy job is listed
ok   heavy refusal logged (one line)
ok   heavy refusal: no start line
ok   unfinished rebase refuses
ok   failed lock check refuses
ok   failed lock check logged
ok   final recorded refuses
ok   final recorded on origin only (local TEST_LOOKS.jsonl absent): refuses
ok   ... and the playing clone was not pulled (no TEST_LOOKS.jsonl appeared)
rp14_m0_restore self-test OK (fake directory /tmp/tmp.cK6gmLERKT)
[exit 0; 93 s]
```

## 18. PASS

```
$ sh pipeline/rp14_machine_setup.sh --self-test
ok   exclude_lines has 14 lines
ok   the committed coordinator.log, the committed/ snapshots and LAUNCH are not excluded
ok   first add_excludes adds every line
ok   second add_excludes adds none (idempotent)
ok   an unrelated existing line is kept
ok   M4: rows.jsonl, gate_run.log, lane_failures.log, interruptions.log, heartbeat, chrome.sha256 and the local coordinator log are ignored (7)
ok   the shard, the committed/ snapshot, coordinator.log and LAUNCH stay visible to git (4)
ok   plan checks lock_r13 then lock_r14
ok   plan names the pinned Chromium
ok   setup lock list equals gate_r14.py LOCKS
rp14_machine_setup self-test OK (fake directory /tmp/tmp.IA1a2xtYJa)
[exit 0; 0 s]
```

## 19. PASS

```
$ sh pipeline/rp14_final_poller.sh --self-test
ok   identical cycles are logged once (cycles 1..3 equal)
ok   gate failure exit status logged
ok   only the local coordinator log in the ops directory
ok   no m0 directory created
ok   different key order does not match (gate must keep the order)
ok   default_pull succeeds (fetch under the lock, worktree created and reset)
ok   the pushed change is in the worktree
ok   H3b: the playing clone's work tree does not change (HEAD the same, the pushed file absent)
ok   the worktree is a registered git worktree
ok   the untracked media and the week table are borrowed by symlink
ok   default_gate runs gate_r14.py final in the worktree (cwd, FCABR_REPO, branch, lock)
ok   the final is skipped while the drawn week is not built here
ok   the coordinator line is on origin/main
ok   the commit touches only coordinator.log
ok   the next call appends only the new line (no duplicate)
ok   H3b: no commit and no tracked coordinator.log on the playing clone (HEAD the same, no committed file, staged file still staged)
ok   the local log keeps both lines
ok   origin gone: the offset did not move
ok   the lines of the outage arrive with the next successful call
ok   the poller stops when the final is on origin (read in the worktree)
ok   ... and the playing clone still has not moved
ok   a failed fetch is logged as such and the gate does not run
ok   commit_coord waits for the gate's git lock
ok   the locked commit reached origin
rp14_final_poller self-test OK (fake directory /tmp/tmp.nNJzA9AgYA)
[exit 0; 5 s]
```

## 20. PASS

```
$ sh pipeline/rp14_status.sh --self-test
ok   windows and shards counted
ok   local heartbeat of machine 0 shown with its age
ok   rows per shard
ok   missing worker listed
ok   heartbeat age (90 min, +-1) from the committed snapshot
ok   no final result yet
ok   coordinator.log counted (committed by the poller's worktree)
ok   no row content printed
ok   final result counted
ok   M = 50: shards out of 50, 120 per machine, segments of 60
ok   fresh local heartbeat is ok
ok   non-integer MACHINES reported
rp14_status self-test OK (fake directory /tmp/tmp.9IWoNqHs9L)
[exit 0; 2 s]
```

## 21. PASS

```
$ python3 pipeline/rp14_kill.py --self-test
ok   targets (pid 400 is the caller)
ok   ancestors of 400
ok   kill_all leaves none
ok   SIGTERM sent to all six
ok   SIGKILL only to the one that ignored SIGTERM
ok   no keeper, poller, scoring gate, RP13 process, caller or ancestor was signalled
ok   real process found by its unique mark only
ok   real marked process stopped
ok   unmarked process untouched
ok   R14 marks name no R13 file
ok   every R13 name is a keeper (never signalled)
rp14_kill self-test OK
[exit 0; 2 s]
```

## 22. PASS

```
$ sh pipeline/test_rp14_worker_wait.sh
ok   old 'finished' line is not seen; the wait still runs
ok   a new 'restart refused' line ends the wait
ok   it prints the last line
ok   a new 'finished' line ends the wait
ok   a stale heartbeat ends the wait with KEEPER DEAD
ok   KEEPER DEAD also prints the last log line
ok   a missing heartbeat ends the wait after the limit
ok   model pin stated
ok   workers never commit is stated in the Never section and the setup section
worker wait test OK
[exit 0; 15 s]
```

## 23. PASS

```
$ for f in pipeline/*.sh; do sh -n $f && dash -n $f && echo "syntax ok $f"; done
syntax ok pipeline/fetch_test.sh
syntax ok pipeline/keeper_r14.sh
syntax ok pipeline/rc9_pipeline.sh
syntax ok pipeline/rp10_look_poller.sh
syntax ok pipeline/rp10_m0_restore.sh
syntax ok pipeline/rp10_machine_keeper.sh
syntax ok pipeline/rp10_machine_setup.sh
syntax ok pipeline/rp13_final_poller.sh
syntax ok pipeline/rp13_machine_keeper.sh
syntax ok pipeline/rp13_machine_setup.sh
syntax ok pipeline/rp13_status.sh
syntax ok pipeline/rp14_final_poller.sh
syntax ok pipeline/rp14_m0_restore.sh
syntax ok pipeline/rp14_machine_setup.sh
syntax ok pipeline/rp14_status.sh
syntax ok pipeline/rp9_look_poller.sh
syntax ok pipeline/rp9_machine_keeper.sh
syntax ok pipeline/rp9_machine_setup.sh
syntax ok pipeline/rp9_resume.sh
syntax ok pipeline/rp9_switch.sh
syntax ok pipeline/test_rp14_worker_wait.sh
[exit 0; 0 s]
```

## 24. PASS

```
$ python3 -c "
import re;h=open(\"realplayer14/player.html\").read()
m=re.findall(r\"<script[^>]*>(.*?)</script>\",h,re.S);open(\"/tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/fixB/player.js\",\"w\").write(\"\\n\".join(m))" && node --check /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/fixB/player.js && echo NODE_OK
NODE_OK
[exit 0; 0 s]
```

## 25. PASS

```
$ python3 pipeline/r14/operations_count_interruptions.py > /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/fixB/sweep/interruptions.txt; echo rc=$?; head -4 /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/fixB/sweep/interruptions.txt
rc=0
== RP10: 78 lines
   32  lane failure (keeper rule)
   31  keeper start
    5  container restart
[exit 0; 0 s]
```

## 26. PASS

```
$ cd pipeline && python3 prereg14_check.py PREREG_R14.md
PREREG_R14 check OK: nothing open, constants agree
[exit 0; 0 s]
```

## 27. PASS

```
$ python3 pipeline/lock_rp10.py check
RP10.lock OK
[exit 0; 1 s]
```

## 28. PASS

```
$ python3 pipeline/lock_s11.py check
S11.lock OK
[exit 0; 1 s]
```

## 29. PASS

```
$ python3 pipeline/lock_r13.py check
R13.lock OK
[exit 0; 1 s]
```

