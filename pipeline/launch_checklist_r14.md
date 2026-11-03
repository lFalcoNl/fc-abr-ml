# RP14 launch checklist (coordinating session; stage 4 of PIPELINE_R14.md)

Parameters: `M` = number of worker machines (`MACHINES` in `gate_r14.py`), `LAUNCH` = the commit every worker must run.
Nothing here changes a registered quantity; it is scheduling and recording. Tick every box in order; write the
answers to `pipeline/p14_runs/rp14_ops/coordinator.log` (one line per step, UTC first).

## A. Before any worker session exists

1. **Stages 1-3 are done and on `main`.** `python pipeline/lock_r14.py check` prints `R14.lock OK` (this includes the
   import-graph test); the draw `pipeline/p14/draw_r14.json` is committed and locked; the simulator confirm and test
   looks have their results; the rp14 look is logged (`gate_r14.py log-rp`) with the lock hash, `machines`,
   `push_every`, `order_seed`, `windows`. No RP14 row, shard or week file exists yet
   (`git ls-tree -r origin/main pipeline/p14_runs/sealed_rp14` is empty).
2. **Duration.** Playing time per machine = (6000 / M) windows x about 25 minutes per window / 8 lanes, plus the
   machine setup (45-60 min), the week build (about 1 h) and segment tails: M = 10 gives 31.3 h, M = 12 gives 26.0 h of
   play (arithmetic, `python3 -c "print(6000/10*25/8/60)"`; the 25 minutes is the protocol's own figure, not measured
   here). Choose M so that the whole run fits between two known limit resets (step 3). Write M, the planned finish and
   the reset times to the log.
3. **Account capacity (the step that RP13 skipped twice).** Do all of these and log the answers; if any answer is "no",
   do not create a session, wait, and re-check at the reset.
   - Own limits: the coordinator's most recent turn result carries no `rate_limit_event` / `usage_limit_reached`;
     if it ever did, note `resetsAt` (RP13 launch 1: weekly limit, all 9 sessions stopped 2026-10-31, reset
     2026-11-04T20:00Z, `rp13_ops/m0/interruptions.log:4`; launch 2: five-hour limit, the coordinator's note is `rp13_ops/coordinator.log:4`; the time
     of each worker's failure, 20:15Z-21:01Z on 2026-11-02, is from `audit_operations.md` 7.1, not re-derived here).
   - Budget: M sessions x (their expected model turns). A worker following `RP14_WORKER.md` takes about 1 turn per 2 h
     (target under 50k tokens per worker per day, `audit_operations.md` 7.1; the RP13 workers' 55-minute status turns
     used about 1.6M tokens in two hours). Multiply by M and by the planned hours; compare with what is left of the
     current window. Not verified: the account's actual allowance; read it from the account page before launching.
   - Concurrency: `list_sessions` -> count of sessions not archived. On RP13, 11 of 60 sessions never started
     (platform concurrency, `coordinator.log:3`). Keep M at or below the number that ran together before (49) and
     create no more than M.
   - The live RP13 test: before launch, `sh pipeline/rp13_status.sh` (if RP13 is not yet analysed). Never stop, archive
     or message an RP13 worker; RP14 workers share the account's capacity with them, so subtract their turns too.
4. **Machine prerequisites on the coordinator.** `git remote get-url origin` is `lFalcoNl/fc-abr-ml`; `df -h /` shows
   at least 10 GB free (the final poller pulls M shards with logs; RP10's shards were 112 MB (`audit_operations.md` 7.4), RP13's are expected to be
   larger (not verified)); `sh pipeline/r14/keeper_r14.sh check` passes only if this machine is also to run a keeper, which
   it is **not**: the coordinator plays nothing.
5. **Fix `LAUNCH`.** `git rev-parse --short origin/main` after the look is pushed; every worker must be on exactly it
   (`RP14_WORKER.md` section 1.2). Record it.

## B. Creating the sessions: all M at once, in K order

Reason: each worker spends about 2 hours on setup and the week build before its first window, and the final analysis
waits for the slowest shard; a set created over several hours finishes several hours later and, if the limit hits in
between, leaves half-started machines. So:

1. Prepare M prompts: the text of `RP14_WORKER.md` with `K`, `M`, `LAUNCH` substituted. Use the title `RP14 worker K`
   and the tag `rp14` (`create_session`, `set_session_tags`), so that `list_sessions` can find them.
2. Create sessions K = 0, 1, ..., M-1 **in one pass, without waiting between calls** (the whole pass takes minutes).
   Do not create a second session for a K whose first creation returned an error until step 4.
3. Do not do anything for 10 minutes except note the creation time in `coordinator.log`; then one `list_sessions` call:
   every `RP14 worker K` must be `working` (not `FAILED`, not `ARCHIVED`).
4. Any K that is not working is created again once (same K, same prompt). If it fails again, stop creating; the
   run proceeds with a documented missing machine only if PREREG_R14 allows it, otherwise it waits for the next
   capacity window. Never create a K outside `0..M-1`, never a second live session for the same K.
5. Start `sh pipeline/rp14_final_poller.sh` on the coordinator (section D). Log `workers K=0..M-1 created HH:MM-HH:MM
   at LAUNCH <sha>` and the planned finish.

## C. If sessions are lost: resume procedure

First find out what was actually lost; the keepers run **detached inside each worker's container**, so a failed
session does not by itself stop play.

| symptom | what it means | action |
|---|---|---|
| a worker session is `FAILED` / `IDLE` (limit, error) but its shards keep arriving on `main` | the keeper still runs | none; do not message it. After the limit resets, one `send_message` "resume the wait (RP14_WORKER.md section 2)" so that it can restart the keeper after a later container restart |
| shard of K older than expected (one segment is about 50-60 windows / 8 lanes x 25 min = 2.6-3.1 h per segment on one machine, derived) and the session is dead | the container probably restarted: the keeper died with it | take-over below |
| the coordinator was restarted | final poller and origin reset lost | `git remote set-url origin https://github.com/lFalcoNl/fc-abr-ml.git`; restart the poller; log a `coordinator.log` line (never in a worker's `mK/`) |
| all sessions failed at once | account limit | do **not** create replacements (that spends the same limit); wait for `resetsAt`, then take over in K order |

Take-over of K: create one new session `RP14 worker K` (same prompt, same `LAUNCH` unless a protocol amendment is on
`main`; then the new `LAUNCH` and the amendment's text). It runs `RP14_WORKER.md` from section 1; the gate restores the
rows K already pushed (`shards/mK.jsonl`) and replays only unpushed windows. Archive the dead session after the new one
reports `keeper started`, and only sessions you created. Log: `K taken over at HH:MM; rows pushed so far from git (not
inspected)`. The count of pushed rows may be read with `git ls-tree` / `wc -l` of the pushed shard on `origin/main`
(`rp14_status.sh`); the content never.

A window in flight at an interruption replays from scratch; this is the protocol, and every interruption is counted
in the report (classes: container restart, lane failure, no new window, shard not running, restart refused).

## D. During the run: what is logged where

| file (under `pipeline/p14_runs/rp14_ops/`) | written by | content | committed |
|---|---|---|---|
| `coordinator.log` | coordinator only | launch parameters, capacity checks, creations, take-overs, coordinator restarts, limit events, and the poller's lines (one line when its outcome changes and every 6th cycle, with the pull and gate exit status; `rp14_final_poller.sh`) | by the coordinator after each entry |
| `mK/interruptions.log` | worker K's keeper (and the worker's one restart line) | every (re)start with its reason, `finished`, `stopped`, `giving up`, `restart refused` | with each shard by the gate |
| `mK/gate_run.log`, `mK/keeper.out`, `mK/heartbeat`, `mK/cleanup.log`, `mK/dry.log` | keeper | raw gate output, last tick, removed profile dirs | no (local; `.git/info/exclude`) |

Rules: the coordinator never writes into `mK/`; a worker never writes `coordinator.log`; nobody opens `sealed_rp14/`.
Between launch and the final analysis the coordinator's only routine action is `sh pipeline/rp14_status.sh` (counts
only) at long intervals; the worker messages are one line each (`RP14_WORKER.md` section 3) and need no reply.

## E. After the final analysis is on `main`

The keepers see it within 20 minutes (they fetch every 20 minutes), stop their processes and write `stopped: the RP14
analysis is recorded`. Then: stop the final poller (it exits by itself), archive the worker sessions you created, copy
the counts of each interruption class from all `mK/interruptions.log` and `coordinator.log` into the report (stage 5),
and note every deviation from the protocol text (amendments, take-overs, missing machines) with its commit.
