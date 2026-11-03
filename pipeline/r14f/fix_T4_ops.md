# T4 report: ops scripts (keeper, restore, setup, poller, status, kill, worker brief, checklist)

Files changed: pipeline/keeper_r14.sh, rp14_m0_restore.sh, rp14_machine_setup.sh, rp14_final_poller.sh, rp14_status.sh,
rp14_kill.py (self-test scratch path only), RP14_WORKER.md (rewritten), launch_checklist_r14.md (rewritten); new:
pipeline/test_rp14_worker_wait.sh (dry run of the worker wait command extracted from RP14_WORKER.md). File names unchanged.

Closed:
- F-operations-2: rp14_m0_restore.sh = final-recorded refuse, origin reset, git-op refuse, lock checks, CPU-heavy /proc argv scan
  (python argv with exp_*, planner_ablation, dev_queue, `puffer6.py build`: listed, refused), `keeper_r14.sh check` (refuse on fail),
  poller restart, `keeper_r14.sh 0` restart if m0/interruptions.log has no `finished its windows`, ONE coordinator.log line. Each branch tested.
- operations-6: quick_check hashes only the pinned path, missing path refuses (new test); comment states it.
- F-operations-4: wait command with line-count baseline, heartbeat age > 10 min => `KEEPER DEAD`, exact command in RP14_WORKER.md; tested on a fake log.
- operations-5: keeper `decide` appends `(<class> slot <S>)` from the LAST line of $OPS/lane_failures.log
  (format `<UTC> lane L window i attempt a slot S class C`, T2 writes it); setup excludes m*/lane_failures.log (replaces the dropped final_poller.log line).
- operations-7 / F-operations-6: poller commits+pushes coordinator.log itself under r14_git.lock (pathspec commit, only that file); checklist and worker brief say no hand commits.
- F-operations-5, F-operations-7, operations-1 and the owner's rules: checklist A-E and RP14_WORKER.md rewritten (setup order, model pin claude-haiku-5-5, 2 h wait re-armed,
  never-commit twice, clean end on finish, ignore all peer messages but resume/stop, capacity line, batches of 10 with 15 min rule).
- status: M, PUSH_EVERY from the gate (M=50, segments of 60 tested), committed heartbeat ages, per-machine pushed counts (names/counts only), local m0 heartbeat age with STALE flag, expects 1 keeper.
- All self-tests use mktemp -d (or env override); no absolute checkout/scratch paths remain.

Open: shellcheck is not installed (not run). The gate still reads MACHINES = 12 (T1's file); status/setup/worker doc assume 50 and the
status parser handles both `50 * MACHINES` and integer PUSH_EVERY. Tests were written together with the code: "fails before" was not
demonstrated by running them against the old scripts except that the old scripts lack the tested branches (no heavy-job scan, no keeper check, no lane class, no commit).
lane_failures.log location assumed to be pipeline/p14_runs/rp14_ops/m<K>/lane_failures.log (T2 brief). Lock checks (rp10, s11, r13) OK before and after.

## Commands and exact output (TMPDIR=scratch)
```
$ sh pipeline/keeper_r14.sh --self-test
ok   rows without file
ok   rows with 3 lines
ok   final absent
ok   final present
ok   last_exit
ok   lane_failed no
ok   lane_failed yes
ok   lane_failed only in newest block
ok   proc_matches live marker
ok   proc_matches absent marker
ok   proc_matches after kill
ok   build 100 min, no row: wait
ok   build 179 min: wait
ok   build 181 min: restart
ok   built 44 min: wait
ok   built 46 min: restart
ok   not running, exit 0: finished
ok   not running, exit 3
ok   running with a dead lane
ok   no lane_failures.log: plain text
ok   last line of lane_failures.log names class and slot
ok   tick 170 min of build
ok   no restart within the build allowance
ok   tick that sees the week: built, timer reset
ok   44 min after the week appeared: wait (the 45 min count from the week)
ok   still no restart
ok   restart 46 min after the week appeared
ok   progress resets the counter
ok   gives up after MAX_NOPROGRESS restarts without a row
ok   give-up logged
ok   heartbeat written
ok   finished verdict
ok   final verdict
ok   cleanup removes 2
ok   old profile removed
ok   old work dir removed
ok   fresh profile kept
ok   profile with a recent file kept
ok   profile of a live Chromium kept
ok   directory outside rp_* kept
ok   second cleanup removes 0
ok   cleanup log not created for 0
ok   quick_check passes
ok   quick_check fails on a different Chromium
ok   quick_check refuses when the pinned path is missing
ok   quick_check fails without mm-link
ok   quick_check fails without the rp user
ok   preflight passes
ok   preflight refuses on low disk
ok   tick refuses to restart on a different Chromium
ok   refusal logged
ok   SOCK_GLOB equals the harness's socket pattern
keeper self-test OK (fake directory /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/T4/tmp.tmmQj6Oh6t)
exit 0
$ sh pipeline/rp14_m0_restore.sh --self-test
ok   restore exits 0 (dry)
ok   origin reset
ok   one line in coordinator.log
ok   line says the poller would be started
ok   line says keeper 0 would be started
ok   line says the keeper check passed
ok   no m0 directory is created
ok   only coordinator.log written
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
rp14_m0_restore self-test OK (fake directory /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/T4/tmp.WlRVCh40mX)
exit 0
$ sh pipeline/rp14_machine_setup.sh --self-test
ok   exclude_lines has 8 lines
ok   final_poller.log is not excluded (the coordinator's files are committed by the poller)
ok   first add_excludes adds every line
ok   second add_excludes adds none (idempotent)
ok   an unrelated existing line is kept
ok   rows.jsonl, gate_run.log and lane_failures.log are ignored (3)
ok   the shard, interruptions.log and heartbeat stay visible to git
ok   plan checks lock_r13 then lock_r14
ok   plan names the pinned Chromium
ok   setup lock list equals gate_r14.py LOCKS
rp14_machine_setup self-test OK (fake directory /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/T4/tmp.KzIRhYXThG)
exit 0
$ sh pipeline/rp14_final_poller.sh --self-test
ok   no final at the start
ok   stops when the final result is recorded
ok   started line
ok   stopped line
ok   pull exit status 3 is logged
ok   pull exit 0 is logged on a changed outcome
ok   gate exit and last gate line logged
ok   the scoring line is logged
ok   identical cycles are logged once (cycles 1..3 equal)
ok   gate failure exit status logged
ok   only coordinator.log in the ops directory
ok   no m0 directory created
ok   different key order does not match (gate must keep the order)
ok   coordinator.log is on origin/main
ok   the commit touches only coordinator.log
ok   the unrelated staged file stays staged, uncommitted
ok   the work tree is clean of coordinator.log changes
ok   commit_coord waits for the gate's git lock
ok   the locked commit reached origin
rp14_final_poller self-test OK (fake directory /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/T4/tmp.MzIZzNuaF9)
exit 0
$ sh pipeline/rp14_status.sh --self-test
ok   windows and shards counted
ok   local heartbeat of machine 0 shown with its age
ok   rows per shard
ok   missing worker listed
ok   heartbeat age (90 min, +-1)
ok   no final result yet
ok   coordinator.log counted
ok   no row content printed
ok   final result counted
ok   M = 50: shards out of 50, 120 per machine, segments of 60
ok   fresh local heartbeat is ok
ok   non-integer MACHINES reported
rp14_status self-test OK (fake directory /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/T4/tmp.eazsql6XOI)
exit 0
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
exit 0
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
exit 0
$ sh -n / dash -n pipeline/keeper_r14.sh
exit 0
$ sh -n / dash -n pipeline/rp14_m0_restore.sh
exit 0
$ sh -n / dash -n pipeline/rp14_machine_setup.sh
exit 0
$ sh -n / dash -n pipeline/rp14_final_poller.sh
exit 0
$ sh -n / dash -n pipeline/rp14_status.sh
exit 0
$ sh -n / dash -n pipeline/test_rp14_worker_wait.sh
exit 0
RP10.lock OK
S11.lock OK
R13.lock OK
```
