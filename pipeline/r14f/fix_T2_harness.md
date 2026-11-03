# Fix report T2: realplayer14 harness

Files changed (all mine): realplayer14/{play,harness,control,pilot14}.py; tests: realplayer14/tests/{test_play14,test_control14_arms}.py
(edited), {test_harness14,test_tcpinfo,test_pilot14}.py (new); pipeline/from_findings14.py: `FAIL_CLASSES`, new `MACHINE_CLASSES`,
`BACKOFF_S`, `MachineFault`, `WindowFailure`, `classify_failure`, `run_window_with_retry`, `failure_row` (`quiet_watchdog` reviewed, unchanged).
Not touched: player.html, session.py, server.py, decider.py (node --check on player.html's script: OK), realplayer13/**, any locked file.

## What changed, per finding
- F-operations-3 (D11 draft): `run_window_with_retry(..., retries=3, backoff=(10,30,60), sleep, on_fail)`. A failure of class quiet_hang,
  timeout, conn_refused or decider_dead raises `MachineFault` AT ONCE (no replay, no backoff slept): the lane dies, the keeper restarts the
  shard, the window replays unseen, no failed row. Window-level classes (init_fetch, player_error, no_result, other) replay the whole window
  after 10, 30, 60 s; after the last failure `WindowFailure` -> `play._play_job` writes the failed row. (Both exceptions subclass RuntimeError and carry `.tries`.)
  New classes in `classify_failure`: `decider_dead` (text "decider ... dead/died"; `harness.run_session` now raises that text when the decider
  process is gone), `player_error` ("player error in", after init_fetch). Choice made: machine-level means immediate stop, not "retry 3 times then stop".
- statistics-8 / F-statistics-4: the failed row is `{i,name,lane,order,failed:true,failure:{error,class,slot},tries:[{attempt,slot,class,err}...],retries:len(tries)}`
  (every attempt's slot and class). A successful window with retries keeps `tries` too. `failure_row(slot, timeout_s, ..., tries=None)` adds
  `failing_slots` ({slot: n failed attempts}) and `classes` when `tries` is given (sensitivity imputation keeps who failed).
- operations-5: `play.write_lane_failure` appends `<UTC> lane L window i attempt a slot S class C` per failed attempt (also for machine-level ones)
  to the file `play.lane_failure_log()` names: `$RP14_LANE_FAILURES`, else `pipeline/p14_runs/rp14_ops/m$RP14_MACHINE/lane_failures.log`, else none; or the
  new `play(..., fail_log=Path)` argument (see patch 1 below). S is the slot NAME (ml, bba, ...). The keeper's `lane_class` regexes read this format.
- operations-6: `harness.CHROME_SRC` (pinned chromium-1194, `$RP14_CHROME_SRC`) and `CHROME_SHA` (85918a99...a1a95, `$RP14_CHROME_SHA`);
  `stage()` copies ONLY CHROME_SRC (the `glob(...)[-1]` is gone), then `verify_chrome()` checks the RAM binary (new or pre-existing) and refuses
  (`ChromeMismatch`, a SystemExit, so no retry loop swallows it); `run_session` re-verifies before every session (hash cached on inode/size/mtime) and
  puts `chrome_sha256` in the result; each slot's `logs` carries it; `stage()` writes `/dev/shm/rp/chrome.sha256`; `harness.chrome_sha256()` is the call for the gate's shard commit.
- F-metrics-2 / F-rp13risk-3: real and sim metrics carry `p1203` (registered, from metrics4), `p1203_14`, `p1203_1080` (`play._p1203_extra`, through
  `from_findings14.p1203_variants` on the SAME session object). Sim side now goes through `from_findings14.play_one14(..., abandon.fetch_a1, variants=False)`
  (= r13.play_one plus the kept session; test asserts p1203/qoe/rebuffer/ssim equal r13.play_one's).
- fairness-9: `tests/test_tcpinfo.py` (the docstring now cites a real test): offsets 16/80/120/128/160 etc. against the kernel on an 8 MB loopback transfer
  (sender bytes_acked in [N, N+1]: the kernel counts the SYN).
- F-planner-4: `or True` removed (trigger arms must have `_hist`); each parity arm must abandon at least once (all five do); new A1 rung-parity test
  (`MeasuredSession.decide` vs the simulator, five A1 arms, fake downloads read back from the simulator's next State) passes.
- F-planner-5: pilot14 resolves the repository from `$FCABR_REPO` or the nearest ancestor holding pipeline/lock_r13.py (no /home/user/fc-abr);
  `SEALED_OK` is set only inside `load_rp9()` for the split "rp9", cleared in a finally; the docstring says why (rp9 is not in puffer6.OPEN though its week is dev data).
- F-fairness-3: `control.COMPARATORS = claim14.comparators()` (fallback to the same ten names if claim14 lacks it); `_specs()` adds `ttp_mpc` (specs8) and the
  three `cons_*` labels (`from_findings14.CONS_ROSTER` -> CONSERVATIVE). `control.COMPARATORS_R13` is the old six. Page needs no change (test asserts it names no comparator).
  Note: claim14.comparators() already existed when I tested (T3 landed), so the fallback was not exercised by the final run.
- F-rp13risk-4: `pilot14.py --windows pool` = rp9 `step5` (600 windows, by position only) with the `pool` slots (ml seed i mod 5 + all 10 comparators);
  `--windows ablation` as before (238 distinct); `--slots pool|ablation` overrides; rows `realplayer14/runs/<tag>.jsonl`, plus `<tag>.indices.json` (window j = rp9 position indices[j]) and `<tag>.meta.json`.

## Patches for files I do not own (not applied)
1. pipeline/gate_r14.py `cmd_shard` (T1): pass the log and record the browser build:
   `play(wins[:n], slots, lanes, OUT / "rows.jsonl", order_seed=ORDER_SEED, only=lambda i: owner(i) == machine, fail_log=ops / "lane_failures.log")`
   and add `ops / "lane_failures.log"` to `extra` (the committed paths); for the shard commit's browser hash use
   `harness.chrome_sha256()` (needs `stage()` run; also in `/dev/shm/rp/chrome.sha256`). Without the argument set `RP14_MACHINE=<K>` in the environment of the shard command (keeper), same effect.
2. pipeline/test_from_findings14.py `test_retry_keeps_lane_alive` (T3/coordinator): the persistent-failure call now sleeps the real 10 + 30 s backoff (the whole function took 50 s);
   add `sleep=lambda s: None` to both `run_window_with_retry(... retries=2 ...)` calls; the `hang` TimeoutExpired case now raises `ff.MachineFault` (a RuntimeError containing "timeout"), the test still passes.
3. claim14 / gate (T3/T1): failed rows still have `failed` and `failure.error`; they now also have `failure.class`, `failure.slot` and `tries`. D11 text (PREREG_R14, T4): N = 3 replays, backoff 10/30/60 s, machine classes = quiet_hang|timeout|conn_refused|decider_dead stop the shard.
4. Open (not mine): `no_result` ("produced no result": mahimahi/runuser failed) is window-level here, as the brief lists; if it proves machine-wide add it to `MACHINE_CLASSES`.
   `SESSION_TIMEOUT_S = 1200` still applies to a hang before session.py's watchdog starts (reaudit_operations operations-2 residual): not changed.

## Commands and output
Baseline locks and final locks (before my work and after, all OK):
```
$ python3 pipeline/lock_rp10.py check | tail -1 ; lock_s11 ; lock_r13   (before)   -> RP10.lock OK / S11.lock OK / R13.lock OK
$ same three (after the final test run)                                              -> RP10.lock OK / S11.lock OK / R13.lock OK
```
Full suite (new code):
```
$ cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml PYTHONPATH=src:../pipeline python3 -m pytest -q ../realplayer14/tests
......................................................................   [100%]
70 passed in 331.81s (0:05:31)
```
(331 s because the planner ablation dev run shares the 4 CPUs and test_abandon11/13_parity are slow; the new/changed files alone: test_play14 18 passed 0.62 s, test_harness14 6 passed 0.12 s,
test_tcpinfo 2 passed 0.04 s, test_pilot14 5 passed 0.24 s, test_control14_arms 26 passed 18.14 s.)
```
$ node --check <script of realplayer14/player.html extracted to scratchpad/r14f/T2/player.js>   -> NODE_OK
```
Fail-before check (the same new tests run against the pre-phase-B tree, commit 187e9ef1's realplayer14/ and pipeline/from_findings14.py in
scratchpad/r14f/T2/old, FCABR_REPO pointing there):
```
FAILED test_play14.py: test_machine_level_class_raises_and_writes_no_failed_row[x4], test_window_level_failure_keeps_every_attempts_slot_and_class,
  test_timeout_is_machine_level_and_stops_the_lane, test_the_chrome_hash_is_in_each_slots_logs, test_successful_retry_stores_the_failing_slot,
  test_p1203_variants_on_both_sides, test_lane_failure_log_path, test_failure_row_keeps_the_failing_slots (+ 6 old tests that now pass sleep=)
FAILED test_pilot14.py: all 5 ; ERROR test_harness14.py: all 6 (no CHROME_SRC) ; ERROR test_control14_arms.py (no control.COMPARATORS_R13 at collection)
test_tcpinfo.py: 2 passed on the old tree too (the item is the missing test file itself: it exists now).
```
Existing protocol tests still pass with the new from_findings14 (python3 -c with pipeline/test_from_findings14 functions):
```
test_failure_row PASS / test_failure_classes PASS (6 synthetic tracebacks classified) / test_quiet_watchdog PASS /
test_retry_keeps_lane_alive: "1 failure -> 1 retry recorded init_fetch, lane alive, 3 slots present; persistent failure raises after 3 tries" (50 s, real backoff sleeps)
```
Not run (cannot here): a real Chromium/mahimahi session (no rp user, no pinned chromium-1194 on this VM; /opt/pw-browsers has chromium-1243 only), `pilot14` on windows, `harness.py sanity`.
