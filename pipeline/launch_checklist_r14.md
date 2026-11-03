# RP14 launch checklist (coordinating session; stage 4 of PIPELINE_R14.md)

Layout (the owner's, 2026-11-03): `M` = 50 machines (`MACHINES` in `gate_r14.py`). The coordinator **plays machine 0 itself**;
49 Haiku worker sessions (`claude-haiku-5-5`) play K = 1..49. 120 windows per machine in 2 segments of 60 (`PUSH_EVERY` =
3000); `owner(i) = (i // 5) % 50`, so every machine plays all 5 ML seeds (24 windows per machine-seed cell, 12 per segment);
8 lanes. `LAUNCH` = the commit every machine runs. Nothing here changes a registered quantity; it is scheduling and
recording. Tick every box in order (P, then A); write the answers to the LOCAL file `pipeline/p14_runs/rp14_ops/coordinator.local.log` (one
line per step, UTC first; it is untracked). **No hand commits, pulls or checkouts on the playing clone while it plays** (it
holds machine 0): `rp14_final_poller.sh` appends the new local lines to the committed `coordinator.log` in its own separate
worktree `<repo>/../rp14_final_wt` (created by the poller's first cycle with `git worktree add --detach`, reset to
`origin/main` each cycle) and pushes from there, and it runs `gate_r14.py final` in that worktree, so the playing clone's
working tree changes only at the gate's own segment-boundary pull. Do not `git add` or `git commit` on the playing clone
after step A3 (the LAUNCH commit).

## P. Pre-setup: create the workers BEFORE the freeze (T4; the owner's order of 2026-11-03 20:34Z)

The 49 workers are created while the freeze is pending. They run `rp14_machine_setup.sh` (pip, the pinned Chromium, mahimahi,
the `rp` user, the media; no test data, no draw table, no `R14.lock` needed) and then wait for the `LAUNCH` file on `main`.
Only the owner's approval to create sessions is needed for this section; nothing in it touches a registered quantity.

1. **Archive every other session, the Fable session included**, so that only the coordinator and the workers will run.
   Never archive a session this checklist did not create except these, and never signal a process.
   Then count running sessions with `list_sessions`: **refuse to create workers unless 49 slots are free** (running sessions
   plus 49 must fit the platform's concurrency; on RP13, 11 of 60 sessions never started, `coordinator.log:3`). If
   fewer are free, wait; do not create a partial set.
2. **Capacity (the step RP13 skipped twice).** Log the answers; if any is "no", create nothing and re-check later.
   - Own limits: the coordinator's latest turn result carries no `rate_limit_event` / `usage_limit_reached`; if it ever
     did, note `resetsAt`.
   - Capacity line: target **at most about 12 model turns per worker per day** (the waits of `RP14_WORKER.md` sections 2 and 4
     are one background command of 2 hours each, re-armed, so a worker takes roughly one turn per 2 hours plus setup, under
     50k tokens per worker per day; the RP13 workers' 55-minute status turns used about 1.6M tokens in two hours). The
     pre-launch wait costs one turn per 2 hours too: it is the price of skipping the 45-60 minute setup after the launch.
     Multiply by 49 and by the planned days and compare with the allowance shown on the account page (not verified here).
   - **On a usage limit: wait for `resetsAt`; never recreate a session during a limit** (replacements spend the same
     limit). Log the `resetsAt` time.
3. **Machine prerequisites on the coordinator (machine 0).** `git remote get-url origin` is `lFalcoNl/fc-abr-ml`;
   `df -h /` shows at least 10 GB free; no CPU-heavy job runs (no `exp_*`, `planner_ablation`, `dev_queue`, `puffer6.py
   build`; `sh pipeline/rp14_m0_restore.sh` lists them and refuses); `sh pipeline/rp14_machine_setup.sh` ends with `RP14
   machine setup OK` (it builds the media; run it before any lock check on a fresh clone; before the freeze it defers the
   `lock_r14` check); then `sh pipeline/keeper_r14.sh check` prints `quick check OK`.
4. Prepare 49 prompts: the text of `RP14_WORKER.md` with `K` substituted (nothing else: `LAUNCH` is not known yet). The opening
   prompt holds the whole brief. Use the title `RP14 worker K`, the tag `rp14`, and the model `claude-haiku-5-5`.
5. Create the workers in **5 batches of 10** (the last batch of 9), K = 1..49 in order. After each batch, within **15
   minutes** every session of the batch must be `running` and have started its setup (a `m<K> pre-setup OK` line, or its
   `list_events` showing the clone). Any session still **pending** or **classifier-blocked** after 15 minutes
   is archived and recreated (same K, same prompt, once); **never wait for a pending session**. Do not start the next
   batch before the previous one is running. Never a second live session for the same K, never a K outside 1..49.
   Log `workers K=1..49 created HH:MM-HH:MM (pre-setup, freeze pending)` and the re-created Ks. Within about 70 minutes
   every worker should have reported `m<K> pre-setup OK`; list the Ks that have not and fix or recreate them before the launch.

## A. After stages 1-3 (freeze, draw, looks): build the week cache and launch

1. **Stages 1-3 are done and on `main`.** `python3 pipeline/lock_r14.py check` prints `R14.lock OK` (this includes the
   import-graph test); the draw `pipeline/p14/draw_r14.json` is committed and locked; the simulator confirm and test
   looks have their results; the rp14 look is logged (`gate_r14.py log-rp`) with the lock hash, `machines`, `push_every`,
   `order_seed`, `windows`. No RP14 row, shard, week file or `pipeline/p14/week_cache/` exists yet (`git ls-tree -r origin/main
   pipeline/p14_runs/sealed_rp14 pipeline/p14/week_cache` is empty). The locks `lock_rp10.py`, `lock_s11.py`, `lock_r13.py` check OK.
2. **Build the drawn week's window cache once (T4).** On the coordinator, no CPU-heavy job running:
   `cd abr_v2 && python ../pipeline/gate_r14.py build-cache`. It runs the gate's checks, builds `windows6_rp14.npz` (the step each
   worker used to repeat, about 1 hour), copies it with its `.json` to `pipeline/p14/week_cache/`, writes the sha256 record
   (`windows6_rp14.sha256`, `sha256sum -c` format) and `windows6_rp14.meta.json` (draw hash, week, windows, seconds, bytes),
   commits them (`git add -f`: the repository ignores `*.npz`) and pushes. About 9 MB (RP9's 3000-window table is 4.3 MB), well
   under GitHub's limit, so no LFS and no split. It prints `WEEKCACHE <sha256>`; write that line to `coordinator.local.log`. It
   refuses if a record exists (built once) or if `datasets/puffer/windows6_rp14.*` already exists. The coordinator's own copy
   in `datasets/puffer/` is the one it just built; `sh pipeline/keeper_r14.sh install-cache <sha256>` must print `week cache OK`.
   Nobody inspects the table.
3. **Fix `LAUNCH` and commit it, once.** `L=$(git rev-parse --short origin/main)` after the cache is pushed (this is the launch
   commit). Record it, with the cache hash, in the tracked file and commit and push that file now, before any shard exists
   (the one hand commit the checklist allows; the clone is not playing yet):
   `echo "LAUNCH $L WEEKCACHE <sha256>" >> pipeline/p14_runs/rp14_ops/LAUNCH && git add -f pipeline/p14_runs/rp14_ops/LAUNCH && git commit -m "RP14 LAUNCH $L" -- pipeline/p14_runs/rp14_ops/LAUNCH && git push origin main`.
   The waiting workers see this file on `main` within 2 minutes (their fetch loop) and start their launch steps
   (`RP14_WORKER.md` section 3: pull, `HEAD` contains `L`, the four lock checks, `install-cache <sha256>`, keeper check). The keeper
   reads only the first word after `LAUNCH` (the sha), so the added `WEEKCACHE` field is ignored by it. A machine may start (and
   restart) only if (a) `git merge-base --is-ancestor <LAUNCH> HEAD` holds, i.e. its HEAD **contains** the launch commit (a pull, a
   shard commit or a push after it is fine; the old `HEAD == LAUNCH` test refused every restart after the first push), (b)
   `python3 pipeline/lock_r14.py check` prints `R14.lock OK` (a locked file that changed is what it catches), and (c) the installed
   week cache equals the committed sha256 record. The keeper refuses with `restart refused: HEAD does not contain LAUNCH` /
   `restart refused: lock_r14 check failed: ...` / `restart refused: week cache differs or is not installed ...`, and with
   `R14.lock is missing` before the freeze. A committed protocol amendment that moves LAUNCH appends a new `LAUNCH <sha> WEEKCACHE
   <sha256>` line (the cache is never rebuilt: the same hash).
4. **Record the launch time, once, immediately after step 3** (the segment deadlines `SEGMENT_DEADLINE_H` = 18 h and 30 h count
   from it; `gate_r14.launch_time()` reads the first line of `coordinator.log` (committed) or, before the poller has synced, of
   `coordinator.local.log` whose FIRST word is `launch`, followed by an ISO UTC time; this one line does not start with the UTC
   stamp the other lines use):
   `echo "launch $(date -u +%FT%TZ) LAUNCH $(git rev-parse --short origin/main)" >> pipeline/p14_runs/rp14_ops/coordinator.local.log`
   (do not commit it by hand: the final poller commits `coordinator.log` from its worktree). Check it: `cd abr_v2 && python3 -c "import sys;
   sys.path.insert(0,'../pipeline'); import gate_r14; print(gate_r14.launch_time())"` prints the time, not `None`.
5. **Wake the workers (optional; the file already does).** `send_message` to each of the 49 sessions: `LAUNCH <L> <sha256>`. It is
   only a wake-up (a worker takes the values from the `LAUNCH` file and refuses on a mismatch). Then, within the same hour, every
   worker should report `m<K> setup OK <L>` and `m<K> keeper started`; list the Ks that have not and recreate them (section B).
6. The coordinator starts its own machine: `setsid nohup sh pipeline/keeper_r14.sh 0 > /dev/null 2>&1
   < /dev/null &`, and the final poller (`setsid nohup sh pipeline/rp14_final_poller.sh > /dev/null 2>&1 < /dev/null &`).
   From then on it runs nothing CPU-heavy while it plays and keeps one `run_in_background` wait armed (the same wait
   command as `RP14_WORKER.md` section 4 with `m0`). Log the planned finish (play time per machine = 120 windows x about 25
   minutes / 8 lanes = 6.3 h, plus segment tails; no setup and no week build after the launch any more; arithmetic `python3 -c
   "print(120*25/8/60)"`, the 25 minutes being the protocol's own figure).

## B. Workers that were not ready, and take-overs

A worker created after the `LAUNCH` file is on `main` (a replacement) runs the same `RP14_WORKER.md`: its section 1 setup takes
45-60 minutes (it runs `lock_r14` too, because `R14.lock` exists), its section 2 wait ends at once, section 3 installs the cache.
Same batches of 10 and the same 15-minute rule as section P.5. Never a second live session for the same K.

## C. During the run

Peer messages are only one-line status (`RP14_WORKER.md` section 5) and need no reply. **Archive each worker as it
finishes** (`m<K> finished` or `stopped: analysis recorded`), and only sessions you created. The coordinator's only routine
action is `sh pipeline/rp14_status.sh` (counts only, shows the heartbeat ages and the per-machine pushed counts) at long
intervals.

| file (under `pipeline/p14_runs/rp14_ops/`) | written by | content | committed |
|---|---|---|---|
| `coordinator.local.log` | the coordinator, `rp14_m0_restore.sh` and the poller | launch parameters, capacity checks, creations, take-overs, restarts, limit events, and the poller's lines (sync and gate exit status) | no (local, untracked); the poller appends its new lines to `coordinator.log` in its worktree and pushes them |
| `coordinator.log` | the final poller, from its worktree | the same lines, as committed | by the poller, under `r14_git.lock`, from `<repo>/../rp14_final_wt` (never on the playing clone) |
| `mK/interruptions.log`, `heartbeat`, `lane_failures.log`, `chrome.sha256` | machine K's keeper, lanes and gate | every (re)start with its reason (lane failures carry `(<class> slot <S>)`), `finished`, `stopped`, `giving up`, `restart refused`; the last tick; per-attempt failure classes; the browser hash | LOCAL and untracked; the gate copies each to `mK/committed/<name>` under `r14_git.lock` and commits that with each shard (M4) |
| `mK/gate_run.log`, `keeper.out`, `cleanup.log`, `dry.log` | keeper | raw gate output, removed profile dirs | no (local; `.git/info/exclude`) |

Rules: the coordinator writes `coordinator.local.log` and its own `m0/` files through its keeper only; a worker never writes
`coordinator.log` or `coordinator.local.log`; nobody opens `sealed_rp14/`.

## D. Resume procedure

First find out what was actually lost; the keepers run **detached inside each container**, so a failed session does not by
itself stop play.

| symptom | what it means | action |
|---|---|---|
| a worker session is `FAILED` / `IDLE` (limit, error) but its shards keep arriving on `main` | the keeper still runs | none; do not message it. After the limit resets one `send_message` "resume" |
| the shard of K is older than expected (a segment is 60 windows / 8 lanes x 25 min = about 3.1 h) and the session is dead | the container probably restarted: the keeper died with it | take-over below |
| **the coordinator was restarted** | its keeper 0, the poller and the origin setting are lost | `sh pipeline/rp14_m0_restore.sh`: it resets `origin`, fetches (under the git lock; no pull) and refuses if the final is already on `origin`, checks the locks, refuses while CPU-heavy jobs run (it lists them), runs `keeper_r14.sh check`, restarts the poller (which re-creates its worktree if the restart lost it), restarts `keeper_r14.sh 0` if machine 0 is unfinished (the keeper repeats the ancestor and lock tests), and writes ONE line to `coordinator.local.log` (the poller commits it from its worktree) |
| all sessions failed at once | account limit | create no replacements; wait for `resetsAt`, then take over in K order |

Take-over of K: create one new session `RP14 worker K` (same prompt, same `LAUNCH` unless a protocol amendment is on
`main`; then the new `LAUNCH` and the amendment's text). It runs `RP14_WORKER.md` from section 1 (its wait ends at once: the `LAUNCH` file is on `main`); the gate pulls first, then
restores the rows K already pushed and replays only unpushed windows. Archive the dead session after the new one reports
`keeper started`. **Deadlines:** a (machine, segment) that is not on `main` 18 h (segment 1) / 30 h (segment 2) after the
launch line is excluded whole from the analysis (the machine's other segment stays), so replace a lost machine early; the
analysis needs at least 4800 windows (40 machine-pairs of segments).
A window in flight at an interruption replays from scratch; this is the protocol, and every interruption is counted in the
report (classes: container restart, lane failure, no new window, shard not running, restart refused).

## E. After the final analysis is on `main`

The keepers see it within 20 minutes (they fetch every 20 minutes), stop their processes and write `stopped: the RP14
analysis is recorded`. Then: the poller exits by itself; archive any remaining worker session you created; copy the counts
of each interruption class from all `mK/interruptions.log` and `coordinator.log` into the report (stage 5); note every
deviation from the protocol text (amendments, take-overs, missing machines) with its commit.
