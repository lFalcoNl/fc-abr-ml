# R14F re-audit: operations

Date: 2026-11-03. Branch `claude/r14-fable`, HEAD 14681047. Reviewer: independent finder (operations).
Scope: Opus findings operations-1..7 (`pipeline/AUDIT_R14.md:962-1176`), the drafted R14 operations tooling under
`pipeline/r14/`, and the owner's M = 50 browser layout (DECISIONS.md 2026-11-03 14:05Z). No sealed or registered row was
opened; nothing was edited except this file; no simulation, training or browser was run.

## Commands run (all read-only, short)

```
cat pipeline/r14f/briefs/finder_operations.md; sed -n 962,1176p pipeline/AUDIT_R14.md
python3 pipeline/lock_rp10.py check; lock_s11.py check; lock_r13.py check   -> RP10.lock OK / S11.lock OK / R13.lock OK
python3 -I -c "...gate_r14.protocol_problems(...)..."                        (output quoted in F-operations-1)
python3 pipeline/r14/gate_r14.py protocol                                    -> {"DRAFT": true, "machines": 12, "push_every": 600, ... "problems": []}
cd abr_v2 && PYTHONPATH=../pipeline python3 ../pipeline/r14/gate_r14.py --self-test   -> gate_r14 self-test OK (also from pipeline/r14)
cd abr_v2 && python3 -m pytest -q ../pipeline/r14/realplayer14/tests/test_play14.py ../pipeline/r14/realplayer14/tests/test_session14.py -> 12 passed
python3 -c "import test_from_findings14 as t; t.run_all()"                   -> 14 of 16 True; 2 False (hard-coded /home/user/fc-abr path; see F-operations-8)
sh -n keeper_r14.sh; dash -n keeper_r14.sh                                    -> both OK
sh pipeline/r14/keeper_r14.sh check                                           -> "Chromium missing: /opt/pw-browsers/chromium-1194/... run the machine setup", rc=1 (this container is not set up)
df -h /                                                                       -> /dev/vda 252G 24G 15G 62% /
python3 -c "print(120*25/8/60, 16*25/60, 15*25/60)"                           -> 6.25 6.666666666666667 6.25
python3 -c "datetime.utcfromtimestamp(1793664000)"                            -> 2026-11-03 00:00:00
grep/sed/cat -n on: gate_r14.py, gate_r14_selftest.py, keeper_r14.sh, RP14_WORKER.md, launch_checklist_r14.md,
  rp14_m0_restore.sh, rp14_final_poller.sh, rp14_machine_setup.sh, rp14_status.sh, rp14_kill.py,
  operations_count_interruptions.py, from_findings14.py, claim14.py, realplayer14/{play,harness,session}.py,
  PREREG_R14.md, PIPELINE_R14.md, DECISIONS.md, AMENDMENT_RP13_2.md
git status --short                                                            -> empty before writing this note
```
The keeper, restore, poller and setup `--self-test`s were NOT run: each refuses any directory outside
`/tmp/claude-0/*/scratchpad/r14/...` (`keeper_r14.sh:252-253` even requires `.../r14/implementer/`), and this finder may
write only under `.../scratchpad/r14f/operations/`.

## Existing findings

### operations-1: usage limit; worker sessions burn the capacity the keepers depend on
- **Status: needs_registration. Severity (R14): high.**
- Evidence: `resetsAt 1793664000` decodes to 2026-11-03 00:00:00 UTC (re-derived). The structural dependency is unchanged
  in R14: `RP14_WORKER.md:71-85` still makes the worker session the only thing that restarts a keeper after a container
  restart. Mitigations drafted: 2-hour background waits (`RP14_WORKER.md:46-56`), `from_findings14.launch_decision`
  (`from_findings14.py:452-464`, test `test_launch_check_refuses_429` True). But its defaults are `ceiling=12, batch=4`
  (`:452`, CLI `:721-722`) and fix item (4) "fewer, longer workers (10-12)" (`AUDIT_R14.md` 7.1) is overridden by the
  owner's M = 50 (49 Haiku workers + the coordinator). The ops cost was real: RP13 was cut to 4900 of 6000 windows by
  Amendment RP13-2 (`AMENDMENT_RP13_2.md`: machines 7, 8, 51..59 excluded; 18% fewer windows), after the 5-hour limit
  killed the first relaunch (DECISIONS.md 05:25Z).
- Recommendation: register a capacity budget for M = 50 (turns per worker, model pinned to Haiku, coordinator turn
  cadence), the stop rule if a limit hits mid-run, and set `launch_decision` to the owner's batch (10) and ceiling (50).

### operations-2: one failed session kills 8 lanes; Failed to fetch; 1200 s hang
- **Status: fixed (drafted, not run live). Severity (R14): low** (but see F-operations-3, which this fix creates).
- Evidence: in-lane whole-window retry `realplayer14/play.py:55-86` via `from_findings14.run_window_with_retry`
  (`from_findings14.py:479-503`); quiet watchdog `harness.py:68` `QUIET_S = 180.0`, `session.py:95-149`; tests 12 passed;
  `test_retry_keeps_lane_alive` and `test_quiet_watchdog` True. Residuals: a dead decider still kills the lane
  (`play.py:70-71`) and then the shard (`play.py:109,159`); the outer `SESSION_TIMEOUT_S = 1200.0` (`harness.py:67,217`)
  still applies if the post-restart hang sits before `session.py` starts its watchdog (runuser / mm-delay / mm-link);
  where the hang sits remains unknown.
- Recommendation: the dev pilot must inject a pre-session hang (e.g. a stalled mm-link) to show which limit applies.

### operations-3: segment barrier idles lanes at each segment's tail
- **Status: still_true. Severity (R14): low.**
- Evidence: `gate_r14.py:462-466` calls `play()` once per segment; `play.py:154-155` joins every lane. Owner layout:
  60 windows per segment / 8 lanes = 7 rounds + 4 windows, so 8 rounds per segment, 16 per machine instead of 15:
  6.67 h vs 6.25 h of play at 25 min/window (computed above); 4 idle lanes x 25 min x 2 segments = 200 lane-minutes per
  machine.
- Recommendation: segments that are a multiple of 8 per machine, e.g. 3 segments of 40 (`PUSH_EVERY = 2000`; each machine
  gets exactly 40 new windows per segment under `(i//5)%50`, 400 blocks of 5 per 2000 windows), which also gives one more
  committed heartbeat (F-operations-4). Or keep 2x60 and disclose the cost.

### operations-4: browser profiles leak on every kill; disk
- **Status: fixed (drafted, not run live). Severity (R14): low.**
- Evidence: profile now inside the harness work dir (`session.py:139` `mkdtemp(prefix="rp_profile_", dir=os.getcwd())`),
  SIGTERM handler (`session.py:127-129`), work dir removed in `finally` (`harness.py:203,222`); SIGKILL still leaves
  `/tmp/rp_<sid>_*`, which the keeper removes after 180 min (`keeper_r14.sh:115-129`); disk guard 10 GB
  (`keeper_r14.sh:55,158-167`); `test_profile_cleanup_and_disk` True. Disk here: 15 GB free (62%), only 5 GB above the
  guard, on a machine that also holds dev caches.
- Recommendation: if the coordinator plays m0 (F-operations-2), free disk on it to well above 10 GB before launch.

### operations-5: committed logs cannot distinguish lane-failure classes
- **Status: still_true. Severity (R14): low.**
- Evidence: retries now carry a class in the row (`from_findings14.py:502` `"class": classify_failure(...)`;
  `play.py:76-77`), but those are sealed rows, readable only after the final. The committed `interruptions.log` line is
  still class-less: `keeper_r14.sh:105` `echo "lane failure"`, `:177` "(re)started at N rows (restart n: lane failure)".
  The counter `operations_count_interruptions.py:2` hard-codes `R="/home/user/fc-abr/pipeline"` (that directory does not
  exist here: `ls` -> No such file), globs only `p11_runs/rp10_ops` and `p13_runs/rp13_ops` (`:12`; no p14), and has no
  class for `restart refused` / `giving up` (`:3-11`).
- Recommendation: keeper appends the tail of the failing exception (class + sid) to the line; counter gets a p14 glob,
  a repo-relative root and the R14 classes.

### operations-6: no Chromium/mahimahi/rp-user check before a restart
- **Status: still_true (partly fixed). Severity (R14): medium.**
- Evidence: the worker keeper runs `preflight` -> `quick_check` before every (re)start (`keeper_r14.sh:141-151,158-176`)
  and refuses on mismatch (self-test section 7, not re-run). But it hashes `/opt/pw-browsers/chromium-1194/chrome-linux/chrome`
  (`keeper_r14.sh:53`), while the harness plays the RAM copy `/dev/shm/rp/chromium/chrome-linux/chrome`
  (`harness.py:65,115-116`), made by `stage()` from `sorted(glob.glob("/opt/pw-browsers/chromium-*"))[-1]` (the
  lexicographically newest install, not the pinned 1194) only if no copy exists yet, and never hashed (`harness.py:126-127`).
  A newer platform Chromium, or a copy taken before setup restored the pinned build, would be played unnoticed. And the
  coordinator's restore script has no check at all (`rp14_m0_restore.sh:3-4`; see F-operations-2).
- Recommendation: `stage()` copies the pinned path only and verifies the sha256 of the RAM binary (refuse on mismatch);
  record the hash in the shard commit.

### operations-7: m0 path shared by worker 0 and the poller; coordinator.log committed by hand
- **Status: still_true (half fixed). Severity (R14): low.**
- Evidence: fixed half: `rp14_final_poller.sh:7-9,33,53-66` writes only `coordinator.log` and logs `pull exit` / `gate final
  exit`. Open half: nothing commits `coordinator.log`; `launch_checklist_r14.md:85` "committed by the coordinator after each
  entry" (hand commits). Under the owner layout the coordinator also plays m0, so the hand commits share a clone with the
  m0 gate's commits: F-operations-6.
- Recommendation: the poller commits `coordinator.log` itself under the gate's `r14_git.lock`.

## New findings

### F-operations-1: the gate's protocol check and self-test reject the owner's M = 50 layout
- **Status: still_true. Severity: medium.**
- Evidence: `gate_r14.py:83-84` `MACHINES = 12`, `PUSH_EVERY = 50 * MACHINES`; `:93` `SEGMENT = 50`; `:124-127` require
  `120 % M == 0` and `PUSH_EVERY == 50*M`. Run: `protocol_problems(50, 3000, 6000)` -> `['MACHINES 50 does not divide 120 ...',
  'PUSH_EVERY 3000 != 50 x MACHINES (2500) ...']`; with 2500 -> `does not divide 120` + `RP_WINDOWS 6000 is not a multiple
  of PUSH_EVERY 2500`. The owner rule itself is fine: `owner14` over 6000 at M = 50 gives every machine 120 windows, 60 in
  the first 3000, all 5 seeds (computed). `gate_r14_selftest.py:60-63,75-76` asserts M in {10..120 dividing 120} and
  `PUSH_EVERY // MACHINES == 50`, so it fails as soon as the constants change. `PREREG_R14.md:29` (D10 row) still says
  "M = 12 (must divide 120)"; `PIPELINE_R14.md:44-45,771` likewise.
- Recommendation: rewrite the rule as `RP_WINDOWS % M == 0`, `(RP_WINDOWS // M) % SEG == 0`, `PUSH_EVERY == SEG*M`, seed
  coverage; make `SEG` a registered constant (60 or 40); update the self-test and D10 text before the freeze.

### F-operations-2: the coordinator plays m0 under the owner layout, but every R14 tool assumes it plays nothing
- **Status: still_true. Severity: high.**
- Evidence: `rp14_m0_restore.sh:3-4` "the coordinator plays nothing, so there is no keeper, no shard and no Chromium to
  restore"; it restarts only the poller (`:89-97`); its self-test asserts "no m0 directory is created" (`:123`).
  `RP14_WORKER.md:15` "plays nothing ... Worker 0 is an ordinary worker"; `launch_checklist_r14.md:36-37` keeper check
  "which it is not: the coordinator plays nothing", `:89` "the coordinator never writes into mK/"; `PREREG_R14.md:100`;
  `PIPELINE_R14.md:43,331,773` (decision 3 gives the reason: keep the coordinator off a worker's load and limit). The risk
  that reasoning avoided is documented: DECISIONS.md 06:27Z, coordinator container "reclaimed three times in 1.5 h ... each
  time while the session sat idle"; each reclaim killed every detached process. With m0 on the coordinator, a reclaim kills
  m0's keeper and no script restarts it with the checks; m0's 120 windows are then missing and `gate_r14.py final` scores
  nothing (`gate_r14.py:488-490`). Also no checklist step enforces "nothing CPU-heavy on the coordinator while it plays",
  though dev runs D1-D4 and R14F-dev-1 ran on the coordinator (DECISIONS.md 05:25Z, 14:35Z); `grep -i 'cpu\|nice\|dev
  queue' launch_checklist_r14.md` -> no hit.
- Recommendation: `rp14_m0_restore.sh` also runs the machine quick check and restarts `keeper_r14.sh 0` (when absent); the
  coordinator always keeps a run_in_background wait armed; a launch step lists `/proc` for dev jobs and refuses; or keep
  the coordinator a non-player (M = 49 workers + coordinator, which also needs a divisible layout).

### F-operations-3: whole-window retries turn a transient machine-level fault into permanent excluded windows
- **Status: still_true. Severity: high.**
- Evidence: a window that fails `RETRIES + 1 = 4` times becomes `{"failed": true}` (`play.py:52,72-73`), written to rows
  (`:149`) and never replayed, since `done` includes it (`:121-123`). Retries are immediate, no backoff
  (`from_findings14.py:486-503`). RP10's class-B fault was machine-wide: every lane, 36-38 min, 0 windows after a container
  restart (`AUDIT_R14.md` 7.2); in R13 those windows replayed unseen at no loss. Derived, if the 180 s quiet watchdog catches
  such a hang: 4 attempts x 3 min = 12 min per window, so about 3 windows per lane, about 24 per machine per event (RP10 m0
  had 3 such events). Each becomes an exclusion, correlated with machine and time. And `claim14.py:60` `MAX_EXCLUDED = None`
  with `:112-113` "windows failed but ... D11 (MAX_EXCLUDED) is not set: amend before scoring": one failed window blocks
  the final until an amendment is made.
- Recommendation: (code) when failures hit at least 2 lanes in a short span, or a class is quiet_hang/timeout/conn_refused,
  raise to stop the shard instead of writing a failed row, so the keeper restarts and the window replays unseen; back off
  between attempts. (D11) register N, MAX_EXCLUDED and this split before the draw.

### F-operations-4: the worker's wait reads old log lines and never sees a dead keeper; the committed heartbeat is too sparse at M = 50
- **Status: still_true. Severity: medium.**
- Evidence: `RP14_WORKER.md:49-50` `until grep -qE 'finished its windows|...|giving up|restart refused' .../mK/interruptions.log`
  greps the whole file, not new lines. `interruptions.log` is committed with every shard (`gate_r14.py:468`), so a take-over
  session (section 6) clones the old file: an old `giving up` / `restart refused` ends every re-armed wait at once (a model
  turn each time). The wait has no keeper-liveness test, so a keeper that dies while the container lives is not seen; on
  timeout the worker only re-arms (`:53-54`). The keeper rewrites `heartbeat` every 120 s (`keeper_r14.sh:45,196`), but git
  gets it only at segment ends (`gate_r14.py:468-470`): at M = 50 that is 2 commits per machine, the first about 1 h of
  build + 8 rounds x 25 min (about 4.3 h) after start, so `rp14_status.sh:89` cannot see a dead machine for hours.
  `launch_checklist_r14.md:87` even lists `heartbeat` as "no (local)", contradicting the gate.
- Recommendation: the wait records `wc -l` at start and greps only later lines, and also ends when `heartbeat` is older
  than 10 min (`find ... -mmin +10`); fix checklist D; consider 3x40 segments (operations-3).

### F-operations-5: launch and replacement steps contradict the owner's plan, and there is no registered missing-machine rule (RP13 needed RP13-2)
- **Status: needs_registration. Severity: high.**
- Evidence: RP13 lost 1100 windows to session concurrency (51 at once) and classifier blocks (K = 7, 8 recreated; peer
  messages "blocked ... from starting processes", DECISIONS.md 06:00Z), fixed only afterwards by Amendment RP13-2.
  R14 drafts: no excluded-machine or late-machine rule in `PREREG_R14.md`, `gate_r14.py` or `claim14.py` (grep
  `missing machine|EXCLUDED_MACHINES` -> only `launch_checklist_r14.md:54` "only if PREREG_R14 allows it"). The checklist
  conflicts with the owner: `:49` creates all M "in one pass" (owner: batches of 10); `:51-55` waits 10 min and retries a
  failed K once, then stops (owner: archive and recreate pending/blocked within 15 min); `:30-31` "Keep M at or below ...
  49"; no step archives all other sessions before launch (grep `archive` -> lines 29, 32, 96 only); `:66` resumes a
  worker by `send_message`, the path the classifier blocks; `:14-16` gives durations only for M = 10/12 (M = 50: 6.25 h
  play, 6.67 h with the barrier).
- Recommendation: register a missing/late-machine rule before the draw (for example: every K must be started; a K that
  is not `working` 15 min after creation is archived and recreated; the analysis waits for all 6000; no outcome-blind
  index exclusion is allowed except by a pre-stated rule with a deadline), and rewrite checklist B/C for batches of 10,
  15-min recreation, archive-first, and self-contained opening prompts (no peer message needed to start a process).

### F-operations-6: on m0 the coordinator's hand commits share a clone with the gate's commits, outside the git lock
- **Status: still_true. Severity: low.**
- Evidence: `gate_r14.py:253-259` `git add -f <paths>` then `git commit` of the whole index, under `git_lock()`
  (`:233-241`, fcntl on `r14_git.lock`); the poller takes the same lock (`rp14_final_poller.sh:42-45`). A hand `git commit`
  of `coordinator.log` (`launch_checklist_r14.md:85`) takes no lock, so it can sweep m0's staged shard into a hand commit,
  or the gate's commit can carry `coordinator.log`. `RP14_WORKER.md:106-107` forbids hand commits on workers for this
  reason.
- Recommendation: the poller commits `coordinator.log` under the lock (operations-7); no hand commits on the playing clone.

### F-operations-7: setup runs the 45-60 min machine build before the cheap lock checks
- **Status: still_true. Severity: low.**
- Evidence: `rp14_machine_setup.sh:59` `sh pipeline/rp9_machine_setup.sh` runs first, then `:60-63` the lock checks;
  `RP14_WORKER.md:29-30` sends `BLOCKED lock` only after that. With 49 workers, a lock or version mismatch costs up to
  49 x 45-60 min of machine time and session turns before anyone sees it.
- Recommendation: run `lock_r14.py check` (and the `MACHINES` grep) before `rp9_machine_setup.sh`.

### F-operations-8: the drafted tooling is not runnable as-is from this checkout
- **Status: still_true. Severity: low.**
- Evidence: `test_from_findings14.run_all()` -> 14/16 True; `test_abandoned_look_is_closed` fails with `FileNotFoundError:
  '/home/user/fc-abr/pipeline/TEST_LOOKS.jsonl'` and `repo_conservative_selection` with `ValueError: max() iterable argument
  is empty` (AUDIT_R14 7.9 reported 16/16 in the other checkout). `operations_count_interruptions.py:2` uses the same
  absolute path. The keeper, restore, poller and setup self-tests refuse every directory outside one implementer's scratch
  layout (`keeper_r14.sh:252-253`, `rp14_m0_restore.sh:107-108`, `rp14_machine_setup.sh:83-84`). Runtime paths assume an
  unscripted freeze move: `gate_r14.py:92` `HARNESS = REPO / "realplayer14"`, `keeper_r14.sh:36` `$R/pipeline/rp14_kill.py`,
  `:183` `../pipeline/$GATE_PY`, `rp14_machine_setup.sh:70` `../realplayer14/tests`; `ls realplayer14 pipeline/gate_r14.py
  pipeline/rp14_kill.py` -> No such file for each. `rp14_machine_setup.sh:34` still excludes `final_poller.log`, though the
  checklist no longer lists it (`grep final_poller.log launch_checklist_r14.md` -> none; harmless).
- Recommendation: script the freeze move with a check that every path exists; make the self-tests take any scratch dir
  that `mktemp -d` returns; use repo-relative paths in the tests and the counter.

## Missing for the M = 50 plan (count)
1 gate constants (`MACHINES`, `PUSH_EVERY`); 2 `protocol_problems` rule (`120 % M`, `SEGMENT = 50`); 3 gate self-test;
4 `PREREG_R14.md` D10 row and line 100; 5 `PIPELINE_R14.md:43-45,331,773`; 6 `RP14_WORKER.md:13` (`i mod M`) and `:15`;
7 `rp14_m0_restore.sh` keeper restart + checks; 8 its self-test (`no m0 directory`); 9 checklist A2 durations; 10 A3 `<= 49`;
11 A4 coordinator keeper check; 12 B batches of 10; 13 B 15-min recreation; 14 archive-first step; 15 C `send_message`
resume; 16 D heartbeat row and the `mK/` rule; 17 no-CPU-job guard on the coordinator; 18 `launch_decision` ceiling 12 /
batch 4; 19 missing-machine rule; 20 `rp14_status.sh:7` comment "about 3 h at M = 12". That is **20 items**; none is
implemented on this branch.

## Not verified
- Keeper, restore, poller and setup self-tests (directory restriction; not re-run).
- Where the post-restart hang sits, so whether the 180 s watchdog or the 1200 s limit catches it.
- Whether a worker session is re-invoked after its container restarts (and its background wait dies).
- Whether a run_in_background wait actually prevents the idle reclaim of a container (DECISIONS.md 06:27Z asserts the
  practice, not its effect).
- The account allowance, and the token cost per Haiku worker turn at M = 50.
- The per-event count of permanently failed windows in F-operations-3 (arithmetic under the stated assumption, not measured).
- Whether this container is the R14 coordinator (disk 15 GB free measured here only).

## Decision proposals for PREREG_R14
1. D10: M = 50, owner `(i // 5) % 50`, `SEG` registered (60 as the owner set, or 40 with `PUSH_EVERY = 2000` to remove
   the barrier idle), the gate rule rewritten as in F-operations-1; the coordinator plays m0 only with the m0 restore +
   keeper path of F-operations-2.
2. D11: N retries with backoff; machine-level failure classes stop the shard (replay unseen) instead of writing a failed
   row; `MAX_EXCLUDED` set (F-operations-3).
3. A missing/late-machine rule written before the draw, so that no RP13-2-style amendment is needed (F-operations-5).
4. Launch protocol: archive all other sessions; create 5 batches of 10; recreate any pending or blocked K within 15 min;
   self-contained opening prompts; no peer message is ever needed to start a process (DECISIONS.md 06:00Z).
5. Coordinator: a run_in_background wait armed at all times; no CPU-heavy job while m0 plays (a checklist step with a
   `/proc` check).
6. Chromium: the harness stages the pinned build only and hashes the RAM copy (operations-6).
7. A capacity budget (turns per worker per day, model pinned) and the action on a usage-limit hit mid-run (operations-1).
