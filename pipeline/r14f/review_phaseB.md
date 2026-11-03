# Adversarial review of the phase B R14 tooling (branch claude/r14-fable, `git diff 187e9ef1 HEAD`)

Reviewer: subagent, 2026-11-03. Binding rules of `pipeline/r14f/briefs/fix/COMMON_B.md` obeyed: no sealed row opened,
nothing edited except this file, no commit, no simulation (the largest Python probe used 150 synthetic rows and no
simulator). Scratch: `/tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/review/`.

Count: **3 high, 5 medium, 11 low.**

## Commands run (exact output, last lines)

```
$ python3 pipeline/lock_rp10.py check; python3 pipeline/lock_s11.py check; python3 pipeline/lock_r13.py check   (before)
RP10.lock OK
S11.lock OK
R13.lock OK
$ nice -n 19 python3 pipeline/claim14.py --self-test
... (18 ok lines)
claim14 self-test OK            [exit 0]
$ cd abr_v2 && PYTHONPATH=../pipeline nice -n 19 python3 ../pipeline/gate_r14.py --self-test
... (97 ok lines, no FAIL)
gate_r14 self-test OK           [exit 0]
$ nice -n 19 python3 pipeline/lock_r14.py status
import-graph test on the files to lock: OK
problems: 0; write still refuses while the 3 DRAFT placeholders are open (freeze step)     [exit 0]
$ python3 pipeline/prereg14_check.py pipeline/PREREG_R14.md
PREREG_R14 check OK: nothing open, constants agree
$ dash -n on keeper_r14.sh, rp14_final_poller.sh, rp14_m0_restore.sh, rp14_machine_setup.sh, rp14_status.sh   -> all ok
$ <script> --self-test with *_SELFTEST_DIR in the scratch dir: keeper, poller, m0_restore, machine_setup, status -> all "self-test OK"
$ probe1.py (claim14 on 150 synthetic rows)
signflip null: share p<0.05 = 0.08 mean p 0.488            (200 reps, 20 clusters: within noise of 0.05)
accounting hole: accepted, n_windows 149 excluded [0]       (see L1)
out-of-range failed index accepted: [99999]                 (see L1)
$ probe2.py (gate_r14.lost_machines with a patched launch time; no data)
lost: [9] still missing (final waits forever): 60 owners [7]
MAX_EXCLUDED 30 -> 60 failed > 30: no analysis
windows per machine-segment: [60] seeds per cell: [5]
$ lc.sh (keeper's launch_check functions, extracted with sed, in a 2-commit scratch repo)
HEAD != LAUNCH (HEAD ac43410, LAUNCH 7353d5f)
rc=1
$ probe3.py: P.1203 O46: 44 ms per call (nice 19, loaded box)
```

## HIGH

### H1. HEAD == LAUNCH is an exact-commit test, so every restart after any pull or push is refused (and take-over is impossible)
`pipeline/keeper_r14.sh:188-207` (`launch_expected`, `launch_check`), used by `start_shard` (`:209-214`) on EVERY start,
including restarts; `RP14_WORKER.md:25` and `:97`; `launch_checklist_r14.md:37-40`, `:94-96`.
- Scenario A (machine 0): the keeper of machine 0 starts at HEAD == LAUNCH; the final poller then logs "started" and
  commits+pushes `coordinator.log` (`rp14_final_poller.sh:59-78`), so HEAD moves within seconds. Any later restart of
  machine 0's shard (lane failure, 45-min stall, gate exit 4, `rp14_m0_restore.sh`) logs `restart refused: HEAD != LAUNCH`
  and the keeper exits (`verdict=refused`). Verified: in a scratch repo with one commit after LAUNCH, the keeper's own
  `launch_check` prints `HEAD != LAUNCH (HEAD ac43410, LAUNCH 7353d5f)`, rc 1.
- Scenario B (workers): the gate pulls at the start of each segment (`gate_r14.py:612-613`) and commits its shard
  (`:623`), so after segment 1 HEAD != LAUNCH on every machine. Exit 4 ("gate changed after pull") is by construction
  always preceded by a pull, so the GATE_CHANGED restart (`keeper_r14.sh:255-258`) can never pass. (On workers the check
  only bites if the LAUNCH file exists or `$LAUNCH` is exported: the checklist writes `rp14_ops/LAUNCH` on machine 0 only,
  with "no hand commits", so on workers the check is in fact a no-op, the opposite failure.)
- Scenario C (take-over / container restart): `RP14_WORKER.md` 1.1-1.2 pulls and then requires `HEAD == LAUNCH`; once any
  machine has pushed, a fresh clone's HEAD is the tip, so the replacement worker sends `BLOCKED version` and K can never be
  replayed. Section 4 pulls and then restarts the keeper, which refuses (Scenario B).
- Severity high: a single interruption on any machine after its first push stops that machine for good; with H2 the final
  is then impossible.
- Fix: test "LAUNCH is an ancestor of HEAD and nothing that runs differs from LAUNCH", e.g.
  `git merge-base --is-ancestor "$LAUNCH" HEAD && git diff --quiet "$LAUNCH" HEAD -- . ':(exclude)pipeline/p14_runs' ':(exclude)pipeline/TEST_LOOKS.jsonl'`
  (an amendment appends a new LAUNCH line); commit the LAUNCH file once before the workers are created (or pass `LAUNCH=`
  in the keeper start line of `RP14_WORKER.md`); change `RP14_WORKER.md` 1.2 to the same ancestor test. Add a keeper
  self-test: LAUNCH, then a shard commit, then a restart must pass; LAUNCH, then a commit touching `realplayer14/` must fail.

### H2. A machine that pushed segment 1 and is lost afterwards makes the final impossible
`gate_r14.py:701-707` (`cmd_final`: only machines with NO row are lost; every other missing window keeps the final
waiting), `gate_r14.py:652-663` (`lost_machines`), `claim14.py:89-96` (`LOST_MACHINE_RULE`: "a machine that pushed
anything keeps every window it pushed and its remaining windows count as failed"), `claim14.py:86` (`MAX_EXCLUDED = 30`),
`PREREG_R14.md:252-258`.
- Scenario: machine 7 pushes its first 60 windows, then its container is lost and (H1) cannot be taken over. After the
  30 h deadline `lost_machines` returns only the machines with no row; machine 7's 60 unpushed windows stay "missing", so
  `cmd_final` prints "60 of 6000 windows not yet played; nothing scored" forever (verified, probe2). The registered rule
  says they "count as failed", but no code turns them into failed rows; and if it did, 60 > MAX_EXCLUDED = 30 so
  `claim14._check_accounting` raises and nothing is scored either. The rule as written cannot produce an analysis for
  the most likely loss (one segment of one machine).
- Fix: decide and implement one outcome-blind rule before the freeze, e.g. (a) at the deadline, a machine with a missing
  segment is excluded WHOLE (pushed rows too; the seed balance holds because every machine has 24 per seed), counted
  against MIN_ANALYSED; or (b) its unpushed windows become "lost" (not "failed") with a separate registered cap. Make
  `cmd_final` and `claim14.final` implement it, and add a gate self-test with a half-pushed machine after the deadline.

### H3. Self-binding and the lock do not cover the harness: pulled harness code is played without exit 4 and without a lock check
`gate_r14.py:126` (`BOUND_PATHS` = gate, from_findings14, claim14 only), `gate_r14.py:610-624` (lock checks run once in
`_rp_prepare`; per segment only `_verify_look`, which compares the lock FILE's hash, not the files), `realplayer14/play.py:181`
(lanes are `spawn` processes: they import `play`, `harness`, `control`, `from_findings14`, `claim14` from disk at every
segment, and `session.py` / `decider.py` / `server.py` are new subprocesses per session/lane), `rp14_final_poller.sh:44-47`
and `:69` (machine 0's poller runs `git pull --rebase --autostash` every 20 minutes INTO THE CLONE THAT IS PLAYING).
- Scenario A (machine 0, mid-segment): a commit changing `realplayer14/harness.py` (say `QUIET_S`, `SESSION_TIMEOUT_S`,
  `CHROME_SHA`) or `realplayer14/play.py` (`RETRIES`) reaches origin. Within 20 minutes machine 0's poller pulls it; the
  running shard's next sessions (session.py/decider.py subprocesses) and any new lane use the new code while the gate's main
  process still holds the old `play`/`harness`; no exit 4, no lock check, and nothing records the switch.
- Scenario B (any machine, segment 2): the segment pull brings the same change; `check_bound` passes (none of its three
  files changed), `_verify_look` passes (R14.lock unchanged, or amended), and segment 2's lanes import the new harness.
- Severity high: "a changed constant passes" in the browser test with mixed code inside one shard.
- Fix: bind the whole locked set (simplest: the sha256 of every file in `R14.lock`, or at least `realplayer14/**`,
  `from_findings14.py`, `claim14.py`, the gate) in `BOUND_PATHS`, and run `lock_r14.py check` (all LOCKS) before every
  segment, not only at start. On machine 0 the poller must not pull while a local shard runs (`local_shard_procs()`
  non-empty -> skip the pull and the gate call; `cmd_final --require-local-shard` already refuses then), or run the final
  from a separate worktree.

## MEDIUM

### M1. "timeout" is classed as machine-level although a session can exceed the hard limit because of the policy
`from_findings14.py:559` (`timeout` = "TimeoutExpired|did not finish"), `:567` (`MACHINE_CLASSES`), `realplayer14/session.py:148-149`
(`did not finish in 1100 s`), `harness.py` `SESSION_TIMEOUT_S = 1200`.
- Scenario: a window with a long outage; one slot (the one that stalls most) needs > 1100 s to play its 49 segments while
  the page keeps pinging (so it is not `quiet_hang`). The class is `timeout` -> `MachineFault` -> the lane dies, the keeper
  restarts, the whole window replays "unseen". The recorded result of that window is then conditioned on every slot
  finishing under 1100 s, i.e. the stalliest slot's worst draws are censored (a bias in its favour, invisible in the
  analysis). If the overrun is deterministic the window faults on every restart; the other windows finish, then each
  restart adds no row and the keeper gives up after 30 (`MAX_NOPROGRESS`): the machine never finishes (-> H2).
- Fix: machine-level only when the session went quiet (no player event / ping) or the decider/link died; a session that
  kept reporting and hit the hard limit is a WINDOW-level failure (failed row, D11) or, better, played to the trace end with
  the overrun recorded as stall. Also cap machine-level replays of one window across restarts (count its lines in
  `lane_failures.log`) and write a failed row after N.

### M2. A failed final push exits 0, so the keeper reports "finished" and the last segment is lost
`gate_r14.py:349-361` (`_commit` prints "push failed after retries; the record is committed locally" and returns), `:603-624`
(cmd_shard then exits 0), `keeper_r14.sh:113` (`=== exit 0` -> FINISHED), `RP14_WORKER.md:68-69` (worker sends finished,
the coordinator archives the session).
- Scenario: network trouble for ~30 s at the end of segment 2 (5 attempts, waits 0+2+4+8+16 s). The gate exits 0, the
  keeper logs "finished its windows", the worker ends, the coordinator archives the container: the 60 rows exist only in a
  local commit that is destroyed. The final then waits for a partially pushed machine (H2).
- Fix: `_commit` raises `SystemExit(6)` when the push did not succeed; the keeper treats exit 6 as "push pending" and
  re-runs the shard (which plays nothing and re-commits/pushes); `RP14_WORKER.md` "finished" only after the shard is on
  origin (e.g. `git cat-file -e origin/main:pipeline/p14_runs/sealed_rp14/shards/mK.jsonl` with the full count).

### M3. `restore_own` runs before the first pull, so a clone behind origin re-plays already pushed windows and overwrites the pushed shard
`gate_r14.py:608` (restore) precedes `:612-613` (first pull).
- Scenario: a take-over clone checked out at LAUNCH (what `RP14_WORKER.md` 1.2 demands) has no `shards/mK.jsonl`;
  `restore_own` restores 0 rows; the first loop pull then brings the pushed shard into the work tree, but `rows.jsonl` is
  already empty, so segment 1 is played a second time and `_write_shard` (`:557-569`) overwrites the pushed `mK.jsonl` with
  the new rows. The pushed (not inspected) first play is silently discarded; the protocol says a take-over "replays only
  unpushed windows".
- Fix: pull (under the lock) and `check_bound` before `restore_own`; after restoring, refuse if the committed shard holds a
  window that is not in `rows.jsonl`.

### M4. Git failures are ignored inside the gate, and tracked ops files are written outside the lock during autostash
`gate_r14.py:345-346` (`_pull` ignores the exit status; no `rebase --abort`), `:357-360`; `keeper_r14.sh:238` (heartbeat
rewritten every tick, outside `r14_git.lock`), `realplayer14/play.py:86-94` (lane_failures.log appended by lanes); both
files are force-added and so tracked (`gate_r14.py:621-622`); `keeper_r14.sh:239` and `rp14_status.sh:58` run `git fetch`
outside the lock.
- Scenario: `pull --rebase --autostash` stashes the tracked `heartbeat` / `lane_failures.log`; a lane appends a failure line
  (or the keeper rewrites the heartbeat) before the stash is popped; the pop conflicts, git keeps the old content in the
  stash list and the appended disclosure line is lost from the committed `lane_failures.log`. A rebase conflict leaves the
  clone mid-rebase; `_pull` returns silently, `_verify_look` reads `HEAD` of the half-done rebase, later commits land on a
  detached HEAD and every push fails while the shard keeps playing. A concurrent `git fetch` makes the gate's pull fail on a
  ref lock (also silent).
- Fix: check every git exit status, `git rebase --abort` and exit non-zero on failure; keep heartbeat / lane_failures /
  interruptions untracked and copy a snapshot into the commit under the lock (or take the lock when writing them); take
  `r14_git.lock` around the keeper's and the status script's `git fetch`.

### M5. `prereg14_check` does not compare several constants that decide the analysed sample
`prereg14_check.py:24-27`, `:103-107`. Not compared with the code: `LOST_DEADLINE_H` (gate; PREREG D11 lists it in its
constant column, `PREREG_R14.md:33`, `:65`), `RETRIES` and `BACKOFF_S` (play.py / from_findings14), `MACHINE_CLASSES`,
`QUIET_S` / `SESSION_TIMEOUT_S`, the `NI` margins of startup/bitrate/SSIM, `NI_OVERRIDES`; `lanes` is required in the
block but never compared with anything.
- Scenario: `LOST_DEADLINE_H` is changed to 6 h in the gate before the freeze; PREREG still says 30 h; `prereg14_check`
  prints "constants agree", the lock is written over the 6 h code, and the registration text disagrees with what runs.
- Fix: add these keys (and their code values) to `CONST_KEYS` / `want`.

## LOW

- **L1.** `claim14.py:251-267` `_check_accounting` checks only counts: a failed index that is also a scored row, a failed
  index outside 0..RP_WINDOWS-1, or a missing window compensated by a duplicate passes (probe1: "accepted, n_windows 149
  excluded [0]"; "out-of-range failed index accepted: [99999]"). The gate builds rows and failed rows from one dict so it
  cannot happen through `cmd_final` today. Fix: pass the scored indices and check scored ∪ failed == kept set, disjoint.
- **L2.** `realplayer14/play.py:200-205` writes the log line before the row; a crash between leaves a log for a window that
  is then replayed; `gate_r14.py:563-567` (`_write_shard`) keeps the FIRST log entry per window, i.e. the discarded play's.
  Fix: write the row first, or keep the last entry.
- **L3.** `gate_r14.py:429-430` `read_rows` and `play.py:175-176` fail with JSONDecodeError on a truncated last line (process
  killed mid-write): every restart crashes, the keeper gives up after 30. Fix: drop/truncate an incomplete last line.
- **L4.** Paths that still assume the pre-move layout: `gate_r14.py:178-180` (`_script` falls back to `pipeline/r14/`),
  `rp14_status.sh:55`, comments in `keeper_r14.sh:25,36`; `from_findings14.py:681` `STAGES = HERE/"results_from_findings"`
  now points at the non-existent `pipeline/results_from_findings` (D1 lives in `pipeline/r14/results_from_findings`;
  `pipeline/r14/exp_from_findings.py:42` writes there). No path assumes /home/user/fc-abr.
- **L5.** Chromium pin: `harness.py:67-68` and `keeper_r14.sh:53-54` take the build path and sha from the environment
  (`RP14_CHROME_SRC`, `RP14_CHROME_SHA`, `CHROME_SHA`) with no record of an override; only the `chrome` binary is hashed,
  not the rest of `chrome-linux/`; a RAM copy that fails `verify_chrome` is never re-staged (`stage()` copies only when
  absent), so the lane exits, the keeper's preflight (which hashes /opt, not /dev/shm) passes, and the loop runs to give-up.
- **L6.** Simulator looks: `gate_r14.py:413-416` uses `r13.play_one`, so `p1203_14` / `p1203_1080` are absent from
  confirm14/test14 and `claim14.sim_target` (`:403-404`) drops them silently, while PREREG D5/D7 reports P.1203 "under three
  inputs". `_sim_play` (`:380-397`) resumes rows without checking their names against the week.
- **L7.** `_secondary_keys` (`claim14.py:174-177`) silently drops a secondary metric when one row lacks it (e.g. one P.1203
  computation missing): the report loses the metric without a note.
- **L8.** `from_findings14.p1203_variants` computes four O46 per session and the harness keeps two (`play.py:39-47`); the
  `p1203_reg` value is never compared with metrics4's `p1203` (a free consistency check on the "same session object").
- **L9.** PREREG text out of date / unimplemented: `PREREG_R14.md:235` ("not yet verified in the draft scripts": the harness
  now verifies), `:259` and `:279` ("the draft keeper has no such check yet"), `:262` and `:281` (each shard "records its
  environment (pip freeze hash, Python version, Chromium hash)": the shard commit records only `chrome.sha256`), `:250-251`
  ("if failures concentrate in the ML slot ... that is stated beside the decision": no code does it).
- **L10.** `gate_r14.py:353-356` `git commit -m` commits the whole index, not the named paths (the poller uses a pathspec
  commit); anything staged on the clone joins a shard commit. Fix: `git commit -m ... -- <paths>`.
- **L11.** `rp14_status.sh:7` "about 3 h at M = 12" (stale); `keeper_r14.sh` `proc_matches "$GATE_PY shard"` is a substring
  test on the joined command line (any tool shell carrying the text counts as a running shard).

## Checked and found sound

- Owner/segment accounting at M = 50, PUSH_EVERY = 3000, SEGMENT = 60: 120 windows per machine, 60 per machine-segment,
  every machine-segment holds all 5 seeds, 12 per machine-seed-segment (probe2; gate self-test lines 3-21). `cmd_shard`
  plays `wins[:3000]` then `wins[:6000]` filtered by owner, so each segment adds exactly 60 windows; machine 0 owns 0-4.
- Seed balance under whole-machine exclusion: `exclude_lost_machines` always balanced with owner14 (24 per seed per
  machine); MIN_ANALYSED = 4800 accepts 10 lost machines, refuses 11.
- Sign conventions: `claim14.one` = claim13 (`(a-b)` for higher-better, `(b-a)` = comparator minus ML for lower-better);
  `tests(p1203='r13')` equals `claim13.tests` to the last digit (self-test). NI stall margins apply only to
  `CONS_COMPARATORS` (`_ni_for`), TTP-MPC and R13's six stay superiority; QoE superiority everywhere; startup/bitrate/SSIM
  NI margins identical to claim13; CI level 1 - alpha = 95%.
- Sign-flip p: statistic and H0 boundary consistent with the bootstrap's `p_ni` (diff + margin), calibrated under the null
  in probe1 (0.08 at 200 reps with 20 clusters, mean p 0.49).
- Tipping point: imputations are ML-worst-played and comparators at their mean, each in its own cluster; bisection only
  when the test passes at k=0 and fails at k_max; `ff.tipping_k` returns the smallest failing k under monotonicity.
- Failed-row exclusion: a failed row leaves every slot; per-slot table counts windows, tries, classes and `sunk_by`; the
  gate's `failures_section` and `claim14.failure_table` agree (gate self-test 71-75); MAX_EXCLUDED is enforced.
- Effective constants: latest committed amendment per key wins, lock hash compared, a look lacking a key is refused, an
  amendment of another kind is ignored (gate self-test 28-45).
- `final --require-local-shard` (exit 5) and the keeper's exit-4/exit-5 branches; `rp14_kill.py` spares
  `gate_r14.py final`, the poller and keepers.
- Poller commit: pathspec commit of `coordinator.log` under the same `<git-dir>/r14_git.lock` the gate's `git_lock` uses
  (same file via `rev-parse --absolute-git-dir`), so gate and poller commits are serialised on machine 0; no deadlock (the
  poller does not hold the lock while running the gate).
- m0 restore refusals: final recorded, unfinished rebase/merge/cherry-pick, lock_r13/lock_r14 failure, CPU-heavy jobs
  (argv scan), keeper check; it never signals; the awk `exit 1` -> END-exit paths return the right status.
- Machine-level vs window-level split in `run_window_with_retry`/`_play_job`: machine classes raise at once, a dead decider
  is promoted to MachineFault, `ChromeMismatch` (a SystemExit) is not swallowed by the retry loop.
- Chrome hash: harness stages only chromium-1194, verifies the RAM copy before every session, rows carry
  `chrome_sha256`; keeper and setup use the same pinned sha.
- P.1203 variants are computed on the same Session object as metrics4's registered `p1203`, on both the real
  (`to_session`) and the browser-sim side (`play_one14` returns its session).
- Lock coverage: `lock_r14.py status` finds the import graph covered (299 files, harness rglob, abr glob, ops scripts,
  video_sizes.json); `pipeline/p11_specs/cand_r11c.json` and its nested spec are in R13.lock.
- No row printed before the final: play prints "played (n retries)" / "FAILED" only; `cmd_final` prints counts until it
  scores; `rp14_status.sh` prints line counts only; the poller logs only the gate's last line.
- Shell: all five scripts pass `dash -n` and their self-tests; no bashisms found (`[[`, `==`, `local`, `<<<`, `echo -e`,
  `source`); expansions quoted except the intended `$SOCK_GLOB` glob. Linux-only tools used (`flock`, `setsid`,
  `date -d`, `stat -c`, `sha256sum`) are present on the target.

After the review: `python3 pipeline/lock_rp10.py check` -> `RP10.lock OK`; `python3 pipeline/lock_s11.py check` ->
`S11.lock OK`; `python3 pipeline/lock_r13.py check` -> `R13.lock OK`; `git status --short` shows only this file.
