## 7. Operations

Auditor "operations", 2026-11-03 00:30-01:00 UTC, on the coordinating machine (main checkout `/home/user/fc-abr`
at d3f38cc; the brief's 691ca83 plus three coordinator log commits). Every number below was re-derived from the
ops logs and the code with the commands shown; `pipeline/r14/operations_count_interruptions.py` reproduces the class
counts (`cd /home/user/fc-abr/abr_v2 && python -I ../../fc-abr-r14/pipeline/r14/operations_count_interruptions.py`).

**Verdict.** The science of RP10 was not touched by any interruption (every failure lost only windows in flight,
which replayed unseen), but the operations design has one structural weakness that caused most of the lost time and
now threatens RP13 outright: everything that keeps a machine playing (the keeper, and after a container restart the
worker's Claude session that restarts the keeper) depends on the account having model capacity, while the worker
sessions themselves consume that capacity with periodic status turns. The live state at 2026-11-03T00:35Z is the
consequence: all 49 RP13 worker sessions failed between 20:15Z and 21:01Z on 2026-11-02 with `usage_limit_reached`
(five-hour limit), and `pipeline/p13_runs/sealed_rp13/` does not exist on `origin/main` 5.5 hours after the workers
started playing, when the first 50-window segments were due around 22:45-23:45Z. The second-largest cost is the
harness's all-or-nothing lane rule: one failed session (two distinct classes: a "Failed to fetch" of an *init
segment* before the trace starts, and a 1200 s session hang that occurs only in the first shard after a container
restart) kills all 8 lanes, which cost RP10 at least 35 shard restarts and about 2 hours of zero output on machine 0
alone. Neither class touches a measured value, so a per-session retry inside the lane is protocol-neutral. The rest
(segment tails, leaked browser profiles, an unprotected Chromium after a restart, the shared `m0` path) are
hygiene with concrete fixes below.

### 7.1 The usage limit has stopped RP13 a second time; the worker design burns the budget it depends on (high)

**Evidence.**

- Live session listing (read-only `list_sessions`, 2026-11-03T00:38Z): sessions "RP13 worker 0".."RP13 worker 48"
  all `session_status: IDLE`, `status_bucket: FAILED`, `updated_at` between `2026-11-02T20:15:01Z` (worker 32)
  and `2026-11-02T21:01:23Z` (worker 23); "RP13 worker 49".."59" `ARCHIVED` (never started, LEDGER R13-ops-1).
- Worker 0's transcript (`list_events`, kinds result/system/assistant): at `2026-11-02T20:40:12Z` two system events
  `"reason":"worker_restart","status":"stopped","summary":"Stopped by a worker restart: Wait 55 minutes before next
  status check"` and the same for "Wait until machine 0 keeper logs finished"; the next turn:
  `"api_error":"usage_limit_reached"`, `"rateLimitType":"five_hour"`, `"resetsAt":1793664000` (= 2026-11-03T00:00:00Z),
  text `You've hit your 5-hour limit · resets 12am (UTC)`. Its last successful turn (20:01:07Z) shows
  `cacheReadInputTokens: 1557849`, `costUSD: 1.24` after 4 turns in about two hours (each 55-minute "status check"
  re-reads a ~77k-token context: `cache_read_input_tokens: 77074`).
- `pipeline/p13_runs/rp13_ops/coordinator.log:4`: `2026-11-03T00:02:43Z coordinator: container restart (account
  5-hour limit ~20:30-00:00Z stopped the coordinating session and the status schedules; keepers run detached on the
  workers); origin reset to lFalcoNl, final poller restarted`.
- `pipeline/p13_runs/rp13_ops/m0/interruptions.log:4`: `2026-11-02T18:12:33Z machine 0: container restart; account
  weekly usage limit (reset 2026-11-04T20:00Z) stopped the coordinating session and all 9 worker sessions at launch
  (2026-10-31T18:40Z); 0 rows` (the first launch, same class).
- Progress: `gh api repos/lFalcoNl/fc-abr-ml/contents/pipeline/p13_runs/sealed_rp13/shards` -> `404 Not Found`
  (also for `.../sealed_rp13`), at 00:35Z; `git ls-tree -l -r origin/main pipeline/p13_runs/sealed_rp13/shards/ | wc -l`
  -> `0`; `final_poller.log` 00:22:43Z run: `6000 of 6000 windows not yet played; nothing scored`. Expected first push:
  `coordinator.log:3` says 49 workers were playing from ~19:05-19:20Z and worker 0 had 8 rows at 19:48Z (its
  transcript); a segment is 50 windows on 8 lanes = 7 rounds at 25-40 min per window (RP13_WORKER.md:11-12,
  rp13_machine_keeper.sh:7), so the first `RP13 machine K` commits were due about 22:00-23:45Z. None exists.
- Why a lost session matters: `RP13_WORKER.md:14-17` ("Keep the session alive ... After a container restart: cd to the
  repository, git pull, and start the keeper again") makes the *session* the only thing that restarts a keeper after a
  container restart; `rp13_machine_keeper.sh:11` runs the keeper with `setsid nohup`, which survives a CLI worker
  restart but not a container restart. With every session in `FAILED`, no keeper can be restarted until the account
  has capacity and someone sends a message to 49 sessions.

**Why it matters for the ML winning honestly.** RP13 is the registered browser test on the new pool; it cannot pass
or fail while nothing is played. Every day lost also raises the pressure to shorten or alter the registered test,
which is the one thing the protocol forbids. A test that stalls at 0 windows twice is also a reproducibility problem
for the paper: the published procedure must be one that finishes.

**Fix (new files; nothing locked changes).**

1. `pipeline/rp14_launch_check.sh` (coordinator, before `create_session`): refuse to create workers unless the
   coordinator's own most recent turn result carried no `rate_limit_event`/429 and the number of live `rp14`-tagged
   sessions is below a configured ceiling; create workers in batches of N with a pause, and record the check in
   `coordinator.log`. This is scheduling within the limit, not circumvention.
2. Make the workers nearly silent: the worker prompt (`RP14_WORKER.md`) must run exactly one background wait with a
   long timeout (hours) that exits only on `finished`/`stopped`/`giving up` in `interruptions.log`, and must never
   schedule periodic model turns; every status check is a shell command whose output is at most one line. Budget
   target: under 50k tokens per worker per day (worker 0 used 1.6M in two hours).
3. Make the keeper the unit of resume, not the session: `rp14_machine_keeper.sh` writes
   `p14_runs/rp14_ops/mK/heartbeat` every tick; the coordinator's poller lists heartbeats older than 30 minutes on
   `origin/main` (the gate commits the heartbeat with each shard; between pushes the worker's *own* `git fetch` is not
   needed) and the resume procedure (`RP14_RESUME.md`) names exactly which K to take over with a fresh session.
4. Fewer, longer workers: 10-12 machines playing 500-600 windows each need 10-12 sessions, which the account has run
   before (RP10 finished in 32 h with 10). Sixty sessions did not fit the platform (11 never started) or the budget.

**Test.** (a) Dry run of `rp14_launch_check.sh` with a fabricated 429 in the last result -> exits non-zero and
creates nothing. (b) A 2-worker pilot on dev windows (`realplayer11/pilot11.py` via the keeper) for 3 hours: the
worker sessions' `modelUsage` totals (from `list_events`) must stay under the budget; kill one worker's container,
confirm the heartbeat age is reported by the poller within one cycle and the documented take-over replays only the
missing windows (`restore_own` semantics, gate_r13.py:293-310).

### 7.2 One failed session kills all 8 lanes: two classes, both protocol-neutral, both fixable by a per-session retry (high)

**Evidence (code path).** `realplayer13/play.py:47-59`: `_lane_worker` calls `run_session` with no `try` around it;
`realplayer13/harness.py:214-221`: `run_session` raises on `TimeoutExpired` (`subprocess.run(..., timeout=
SESSION_TIMEOUT_S)`, 1200 s), on a missing result (`produced no result`) and on a player error (`raise RuntimeError(
f"player error in {sid}: {res['error']}")`); the lane process dies with exit 1; `play.py:64-73` `_next_result`
raises `a lane process exited with 1`, and `gate_r13.py:329` lets the exception end the shard, so the other 7 lanes'
windows in flight (up to 7 x 25 min) are lost; the keeper notices within 120 s (`rp13_machine_keeper.sh:40,58`) and
restarts everything with `rp13_kill.py`.

**Class A, "Failed to fetch" = the init-segment fetch before the trace starts.** Every occurrence with a stack is at
`player.html:118:44`:
```
pipeline/p11_runs/rp10_ops/m0/gate_run.log:481  RuntimeError: player error in w320-ttp_mpc: TypeError: Failed to fetch
    at main (http://127.0.0.1:8700/player?sid=w320-ttp_mpc&n=49&media=http://10.0.0.3:8800/media&start_at=...:118:44)
gate_run.log:1665  w1040-robustmpc ... :118:44        gate_run.log:5750  w3540-pensieve_puffer ... :118:44
realplayer11/runs/r10b_extra.log:37-38  w14-ml ... :118:44;  r10b_extra2.log:39-40 w15-ml, :106-107 w32-ml ... :118:44
```
`realplayer13/player.html:117-118`: `for (let r = 0; r < cfg.n_rungs; r++) // before the session clock starts (link
unshaped)` / `inits.push(new Uint8Array(await (await fetch(`${MEDIA}/r${r}/init.mp4`, {cache: "no-store"})).arrayBuffer()));`.
So it is the Chromium -> mahimahi -> host segment server path (`server.py`, port 8800), not the decider socket (that
path is `post()` at line 30 and would show `at post`), and it happens during the 20 s warm-up before `t0` is set
(`player.html:140-146`): no media request has been sent, nothing of the session has been measured. Rate on machine 0
in RP10: 3 in 486 windows x 7 sessions ~ 0.09% of sessions (6 of 6 inspected cases are this class; the keeper's
"lane failure" label does not distinguish classes, see 7.5). Within Chromium the exact net error is not logged
(**not verified** which of connection reset / empty response it is; `server.py:90-93` discards
`ConnectionResetError`/`BrokenPipeError` without logging).

**Class B, 1200 s session hang, only in the first shard after a container restart.** `operations_count_interruptions.py`
over m0's `gate_run.log` (all 12 start blocks):
```
10-30 07:46 (keeper start)   windows=0 ftf=0 timeouts=1 next_start_in_min=36
10-30 09:26 (keeper start)   windows=0 ftf=0 timeouts=5 next_start_in_min=38
10-30 18:45 (keeper start)   windows=0 ftf=0 timeouts=1 next_start_in_min=36
```
and all 9 other blocks: `timeouts=0`. Every post-restart first shard on machine 0 (3 of 3; `interruptions.log:10,13,17`
are the container restarts) produced 0 windows and ended with `subprocess.TimeoutExpired ... timed out after 1200.0
seconds` (`gate_run.log:3612,3842,3868,3894,3920,3946,6018`; the sids are the comparator slots `w2240-robustmpc`,
`w2400-robustmpc`, `w2370-bola`, `w2340-ttp_mpc6`, `w2390-bola`, `w2330-robustmpc`, `w3620-pensieve_puffer`). The
same signature opened RP13: `p13_runs/rp13_ops/m0/gate_run.log` block `2026-10-31T19:16:24Z` ends with two
`TimeoutExpired` (w10-robustmpc, w60-pensieve_puffer) and `a lane process exited with 1`. Note that `session.py`
has its own 1100 s timeout (`session.py:88,107-108`) which should have produced an `error` result before the harness's
1200 s; that it did not means the in-shell proxy itself did not progress (**not verified** whether it hung at the
decider handshake `session.py:94-98`, in Chromium start-up on a cold machine, or in the mahimahi shell). A worker
shows the same pattern: `rp10_ops/m2/interruptions.log:4-5` keeper start 17:02:48Z -> `restart 1: shard not running
(=== exit 1)` 17:41:04Z (38 min, the 1200 s + tick signature). Cost on m0 alone: 3 x ~37 min of zero output plus the
in-flight loss at each of the 35 restarts across machines.

**Counts (re-derived).** RP10, `p11_runs/rp10_ops/m*/interruptions.log`, 78 lines: 32 `lane failure` (m0..m9 =
5,5,1,1,4,1,5,5,5,0), 3 `shard not running (=== exit 1)` (m0:12, m2:5, m7:3; same failure, gate exited before the
keeper's check), 3 `no new window for 45 min` (m1:2, m3:2, m9:2), 31 `keeper start` (10 first starts + 21 after
container restarts or keeper swaps), 5 coordinator notes of container restarts on m0 (lines 5,6,10,13,17), 2 stops.
This matches PARTB8_REPORT.md:1023-1026. RP13 so far (`p13_runs/rp13_ops/m0/interruptions.log`, 6 lines): 2 keeper
starts, 1 `shard not running (=== exit 137)` (SIGKILL during the week build, `gate_run.log:12` "Killed"; cause
**not verified**, OOM or platform), 1 lane failure (the class-B pair above), 1 container-restart note, 1 stop.

**Why it matters.** No measured value is affected (a window replays whole, unseen), so RP10's PASS stands. But the
rule multiplies every single-session failure by 8 and, under RP13's 60 x 100 layout, a 20-minute hang after any
container restart costs each affected machine ~40 minutes; the time lost is what pushed the owner to 60 sessions,
which is what hit the limit (7.1).

**Fix (new file `realplayer14/play.py`, a copy of `realplayer13/play.py` with these changes; the harness and player
are untouched):**
```python
def _lane_worker(n, jobs, results):
    ...
    for slot, pol in job["order"]:
        for attempt in range(1, RETRIES + 1):            # RETRIES = 3
            try:
                res = run_session(decider, f"w{job['i']}-{slot}", pol, job["bw"], job["rtt"], job["n_segments"]); break
            except (RuntimeError, subprocess.TimeoutExpired) as e:
                out["retries"].append({"slot": slot, "attempt": attempt, "error": str(e)[:300]})
                if attempt == RETRIES: raise
```
with `"retries": []` added to the row (so the final report can count per-class retries from the rows' metadata
without opening the metrics) and the whole window replayed (`continue` to the next job after resetting `out`) rather
than only the slot, so the within-window pairing stays "same lane, back to back" as PREREG_R13/AMENDMENT_RP13_1.md:39-41
describe. Also in `session.py`'s successor: a liveness watchdog (no `/decide`, `/progress` or `/done` for 180 s ->
`{"error": "no player event for 180 s"}`) so class B fails in 3 minutes, not 20, and the retry heals it. Cost of a
retry: at most one window-duration on one lane, instead of eight.

**Test.** (a) Unit: a fake `run_session` that raises once then returns a fixed result -> the row carries one `retries`
entry and the lane survives; raising `RETRIES` times -> the lane dies as today. (b) Dev pilot (`pilot11`-style, 16
windows, 8 lanes) with a fault injector in the segment server (`--fail-init-once sid`) returning an empty response to
one init request: the run completes with exactly one retry recorded and all 16 rows present. (c) The post-restart
hang: run the pilot right after a `stage()` of a cleared `/dev/shm/rp` with the watchdog set to 180 s and confirm no
session exceeds 400 s wall time.

### 7.3 Segment tails idle 6 of 8 lanes for one window per segment (12% of lane time) (medium)

**Evidence.** `gate_r13.py:325-329`: `for n in [*range(PUSH_EVERY, RP_WINDOWS, PUSH_EVERY), RP_WINDOWS]: ... play(wins[:n],
...)`; `play.py:117-118`: `for proc in lanes: proc.join()` — each segment is a barrier. Per machine a segment is
`PUSH_EVERY / MACHINES` = 500/10 = 50 (RP10) or 3000/60 = 50 (RP13, AMENDMENT_RP13_1.md:16) windows on 8 lanes:
50 = 6 x 8 + 2, so in round 7 two lanes play while six idle for one window (~25 min); idle lane-time per segment
= 6 window-durations of 50 = 12%, wall-clock per segment 7 rounds instead of 6.25. RP10: 12 segments x ~19 min
~ 3.8 h per machine of a ~32 h run; RP13 as amended: 2 x 19 min ~ 38 min of a ~5.5 h plan (11%). Duration variance
across the 7 sessions of a window adds to this (not quantified: the per-window durations are in the sealed logs).

**Fix.** Either make the per-machine segment a multiple of the lane count (PUSH_EVERY/MACHINES in {48, 56}: for 10
machines PUSH_EVERY 480 or 560; for 12 machines 576), or remove the barrier: `play()` keeps the lanes running across
segments and a pusher in the gate commits `_write_shard()` whenever `rows.jsonl` has grown by the segment size
(rows are appended line by line with `flush()` at `play.py:109-112`; the pusher must read the `.logs.jsonl.gz` tolerant
of a truncated last member, or write the logs one gzip member per row). **Test:** a dev run with 8 lanes and segment
16 (`--push-every`) logs push times; the gap between a segment's last row and the next row must be under one session
duration, and `wins` ownership checks (`check_identity`, `merged_rows`) must pass on the pushed shards.

### 7.4 Browser profiles leak on every kill; disk is at 90% with 4.0 GB free (medium)

**Evidence.** `realplayer13/session.py:101`: `profile = tempfile.mkdtemp(prefix="rp_profile_")` (in `/tmp`, as user
`rp`); removed only in the `finally` at `session.py:116`, which never runs when `session.py` is killed (the harness's
timeout kills the `runuser` process tree, `rp13_kill.py:17-18` sends SIGTERM/SIGKILL to `realplayer13/session.py`
and `mm-link`; Python's default SIGTERM action skips `finally`). Measured now: `ls -d /tmp/rp_profile_* | wc -l` ->
`181`, by day `60 Oct 27, 45 Oct 28, 20 Oct 29, 42 Oct 30, 14 Oct 31`; `du -shc /tmp/rp_profile_*` -> `1.2G`;
`df -h /` -> `252G 36G 4.0G 90%` (the usable quota is far below the device size; `/home` 18G of which `.git` 3.8G,
`/home/user/venv` 5.3G, `/usr` 11G). The 14 profiles of Oct 31 are RP13's own stopped shard: each kill leaks one per
lane. PARTB8_REPORT.md:1035-1036 says the old profiles "were deleted" on machine 0; they are present again (60 dated
Oct 27), so the cleanup was not persistent (**not verified** whether a restore of the container image brought them
back).

**Why it matters.** The final poller pulls 60 shards (RP10's 20 shard files were 112 MB on `origin/main`; RP13's
logs carry SSIM and TCP_INFO per segment, so expect 300-500 MB) and the week build writes under `datasets/`; at 4 GB
free a full disk would make `gate_r13.py final` or a `git pull --rebase --autostash` fail on the one machine that
scores the test.

**Fix.** (1) `session.py` successor installs `signal.signal(SIGTERM, ...)` that raises `SystemExit` so `finally`
runs, and `run_session` removes `rp_profile_*` directories owned by its own sid (pass `--profile work/profile` so the
profile lives in the per-session work dir that `harness.py:219` already removes). (2) Keeper tick: `find /tmp
-maxdepth 1 -name 'rp_profile_*' -mmin +180 -exec rm -rf {} +` (a session lasts at most 20 min; the brief's "older
than 3 hours"). (3) `rp14_m0_restore.sh` and the keeper refuse to start when `df --output=avail /` is below 10 GB and
log it. **Test:** kill a dev session with SIGTERM and SIGKILL and check no `rp_profile_*` remains after the keeper's
next tick; run the keeper on a filesystem with a 1 GB loop device to see the refusal line.

### 7.5 The committed logs cannot tell the failure classes apart; workers' `gate_run.log` are never committed (medium)

**Evidence.** `rp13_machine_keeper.sh:58`: the only classification is `grep -q "a lane process exited\|lane process
exited" && why="lane failure"`; `.git/info/exclude` lists `pipeline/p13_runs/rp13_ops/m*/gate_run.log` (and RP10's),
so the Python tracebacks that name the class (`Failed to fetch` vs `TimeoutExpired` vs `produced no result`) exist
only on the machine that failed. For RP10, only machine 0's `gate_run.log` is on this machine; the report's sentence
"lane failures were single sessions that the browser could not fetch ... or that passed the 1200 s session timeout"
(PARTB8_REPORT.md:1028-1029) is therefore verified for m0 (3 + 7) and for the 5 inspected machines only.

**Fix.** The keeper appends the class to the interruptions line: after detecting a lane failure, `awk` the last
start block for `Failed to fetch` / `TimeoutExpired` / `produced no result` / `ConnectionRefused` and write
`lane failure: <class> <sid>` (sids are window-slot names, not metrics). With 7.2's `retries` field in the rows the
final report can count every class from committed data. **Test:** feed the keeper a synthetic `gate_run.log` block
with each traceback and check the logged class.

### 7.6 After a container restart a worker restarts its keeper with no Chromium/mahimahi check (medium)

**Evidence.** `RP13_WORKER.md:16-17`: "After a container restart: cd to the repository, git pull, and start the keeper
again (step 3)"; `rp13_machine_keeper.sh:26-35` `start()` checks nothing about the binary; `harness.py:123-124`
`stage()` copies `/opt/pw-browsers/chromium-*` into `/dev/shm/rp` whenever the RAM copy is missing (always after a
container restart) without a hash check. The platform step that altered Chromium is alive on this machine right now:
`ps -eo pid,etimes,args | grep "[c]cr-ca-store"` -> pid 85, started at the 00:00Z restart, with the marker test
`[ -f /var/lib/ccr-ca-store/programs.c31f6e89a142 ]`; `/var/lib/ccr-ca-store/log` ends `programs: overwritten
/opt/pw-browsers/chromium-1194/chrome-linux/chrome` (2026-10-27 22:29); `p11_runs/rp10_ops/m0/chromium_restored.txt`
documents the 607 changed bytes (three root-store keys zeroed). Today the binary is intact (`sha256sum` ->
`85918a99...a1a95`, the locked value in `rp9_machine_setup.sh:40`), and the step skips while the marker exists, but
"it runs once per policy version", so a new policy version on a worker between its setup and a restart would alter
the binary that `stage()` then copies. Only `rp10_m0_restore.sh:11-12` (machine 0 only, RP10 only) checks the hash,
mahimahi and the `rp` user; there is no `rp13_m0_restore.sh` and no worker-side equivalent.

**Why it matters.** The harness is part of the locked protocol (PREREG_R13.md:32: Chromium 141.0.7390.37); a machine
playing in a different binary is a deviation the final report must disclose, and nothing would detect it.

**Fix.** `rp14_machine_keeper.sh start()` runs the three checks of `rp10_m0_restore.sh:11-12` (sha256 of the
`/opt` build, `command -v mm-delay`, `id rp`) and compares `/dev/shm/rp/chromium/.../chrome` with the locked hash
when it exists; on mismatch it logs `restart refused: Chromium differs` and exits non-zero instead of starting, and
the worker instructions say to rerun setup. **Test:** flip one byte in a copy of the binary under a temp `/opt`
prefix (`CHROME_ROOT` variable) and check the refusal; restore and check the start.

### 7.7 The `rp13_ops/m0` path is shared by worker 0 and the coordinator; coordinator notes are committed by hand (low)

**Evidence.** AMENDMENT_RP13_1.md:67-68 moves the coordinator to `rp13_ops/coordinator.log`; `gate_r13.py:324,331`
commit `p13_runs/rp13_ops/m{machine}/interruptions.log` with each shard, so worker 0's gate will `git add -f` its
own `m0/interruptions.log`, which on worker 0's clone is the file at 691ca83 (6 lines) plus its keeper lines, while
the coordinator's copy already contains lines 4-6 written by the coordinator (18:12-18:21Z). Both derive from the
same committed version, so a worker-0 push is a fast-forward of that file; the coordinator's working copy is clean
(`git status --short` prints nothing), so `rp13_final_poller.sh:16`'s `pull --rebase --autostash` has nothing to
stash. The risk is only future hand edits of `m0/interruptions.log` on the coordinator (a conflict would make every
poller cycle fail silently into `final_poller.log`). `coordinator.log` is committed by hand (d3f38cc, b2deb4c,
f1c3c35) — acceptable, but the poller should also commit it so a coordinator-side container restart does not lose
notes. The `rp13_final_poller.sh:19-20` still writes its stop line into `m0/interruptions.log`, contradicting the
amendment.

**Fix.** `rp14_final_poller.sh` writes to `coordinator.log` only and commits it (with the git lock) after each cycle
if it changed; the poller log shows the exit status of the pull. **Test:** run the poller once with a deliberately
dirty tracked file and confirm the cycle logs the pull failure explicitly.

### 7.8 Keeper stall rule and restore scripts: sound, with two gaps (low)

**Evidence.** `rp13_machine_keeper.sh:37,59-61`: `built=0` until `windows6_rp13.npz` exists, `limit=10800` before and
`2700` after, with `last_t` reset when the week appears — the RP10 fix (0ec876a, d9d50c2) is in. Gaps: (a) the
`WEEK` test is on the local file, so a *rebuilt* week (deleted cache) on a machine that already has rows is
correctly covered, but a machine whose build is killed (RP13 m0 `exit 137` at 19:06-19:16Z) is restarted only by
the `shard not running` rule, fine; (b) `n -lt 30` restarts then "giving up" with no notification path except the
log line — a worker whose session is dead (7.1) never reports it. `rp10_m0_restore.sh` is RP10-specific (paths,
keeper names) and has no RP13/RP14 counterpart; the coordinator did the RP13 restore by hand (coordinator.log:4).

**Fix.** `rp14_m0_restore.sh` parameterised by test name; the keeper's "giving up" and "finished" lines are also
written to `heartbeat` (7.1) so the poller reports them. **Test:** run the restore script twice (idempotent: second
run starts nothing new and reports the running poller).

### What I checked and found sound

- RP10 interruption counts in PARTB8_REPORT.md:1023-1026 match the logs exactly (32 / 3 / 3 / 31; per-machine
  5,5,1,1,4,1,5,5,5,0), re-derived with `operations_count_interruptions.py`.
- Every interruption class in RP10 lost only windows in flight; resume is by rows already written (`play.py:84-87`
  skips done windows; `gate_r13.py:293-310` `restore_own` restores pushed rows and refuses foreign windows). No row
  was inspected or changed by any restart; the scoring happened once (RP10 look 2 final, keepers stopped on the
  `FINAL` pattern, `rp10_machine_keeper.sh:20,43-47`).
- The keeper's `FINAL` grep pattern (`rp13_machine_keeper.sh:20`, `rp13_final_poller.sh:11`) matches the key order
  `json.dumps` writes in `gate_r13.py:355-360` (`prereg, event, kind, final`), with `PREREG = "PREREG_R13"`
  (`gate_r13.py:52`).
- `rp13_kill.py:17-20,23-35` matches PIDs from `/proc` command lines and never the keeper, poller or itself, as the
  worker rules require (no `pkill -f`).
- Push contention: `gate_r13.py:143-153` pulls with rebase and retries the push at 0/2/4/8/16 s under a file lock;
  a failed push stays committed locally and goes with the next segment (AMENDMENT_RP13_1.md:65-66).
- The segment server's memory design (`server.py:17-20,83-88` keep-warm thread) and the decider's one-time torch
  load (`decider.py:107-110`) address the cold-memory VM; `harness.py:93-99` writes the trace one second at a time
  (RP9 Amendment 2's 6 GB fix).
- Machine 0's Chromium is the locked build now (`sha256sum` -> `85918a99...a1a95`), origin is `lFalcoNl/fc-abr-ml`,
  the coordinator runs only `rp13_final_poller.sh` (pid 360, started at the 00:00Z restart; no keeper or shard
  process, as the amendment requires), and the poller cycle completes (00:22:43Z -> 00:33:19Z, 10.6 min for the
  lock checks and week load; "nothing scored").
- Disk: `/dev/shm` empty (RAM staging not used on the coordinator), `/tmp` 2.1 GB; `free -m` 16 GB total, 8.7 GB free.

### Not verified / open

- Which Chromium net error underlies the init-segment "Failed to fetch" (reset vs empty response vs refused): the
  server logs neither (`server.py:90-93`), Chromium's stderr is discarded (`session.py:104-105`). Reproduction on dev
  windows was not attempted (a browser pilot is heavy compute, forbidden in the main checkout; the worktree has no
  staged media/Chromium and the live test is running on the account).
- Where the post-restart 1200 s hang sits (decider handshake, Chromium start, mahimahi): no stderr survives a
  `TimeoutExpired`. The watchdog in 7.2 will name it on the next occurrence.
- Whether the RP13 workers' containers (and detached keepers) survived the 20:40Z `worker_restart` or only the
  sessions died: inferred from 0 shards at 00:35Z against an expected first push at 22:00-23:45Z; the per-worker
  logs are on their machines.
- The RP13 m0 `exit 137` during the week build (OOM vs platform kill).
- Workers' `gate_run.log` class split for RP10 (only m0's is on this machine).
- Whether the leaked profiles from Oct 27-28 reappeared through a container-image restore or were never deleted.
