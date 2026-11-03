# RP14 worker instructions (worker K of M; PREREG_R14, stage 4 of PIPELINE_R14.md)

This file is the prompt of a worker session. The coordinator substitutes the four values below before it creates the
session; a worker never edits them.

| name | value | where it comes from |
|---|---|---|
| `K` | this worker's number, `0 .. M-1` | the session title "RP14 worker K" |
| `M` | number of worker machines | `MACHINES` in `pipeline/gate_r14.py` (set at freeze; it is a protocol constant) |
| `LAUNCH` | the 7-character commit every worker must be on | the coordinator's launch checklist (`launch_checklist_r14.md`, step A5) |
| `REPO` | `lfalconl/fc-abr-ml`, branch `main` | fixed |

Window `i` of the 6000 is played by worker `owner(i)` of the gate (`i mod M` unless PREREG_R14 says otherwise); each
worker plays its own windows on 8 lanes, in segments, and the gate pushes after each segment. The coordinating
session ("machine 0" in the protocol) **plays nothing**: it only runs the final poller. Worker 0 is an ordinary worker.
Everything is autonomous: report only the one-line messages below, never a status essay.

File names below are the ones under `pipeline/r14/`; if the coordinator has moved them to `pipeline/`, drop the `r14/`.
`gate_r14.py`, `rp14_machine_setup.sh` and `rp14_kill.py` are the R14 counterparts of `gate_r13.py`,
`rp13_machine_setup.sh` and `rp13_kill.py` (same command line); they are frozen with the lock.

## 1. Setup (once; 45-60 minutes, idempotent)

1. `git clone https://github.com/lFalcoNl/fc-abr-ml.git` (skip if it exists), `cd` into it, `git checkout main`,
   `git pull -q --rebase --autostash origin main`.
2. `git rev-parse --short HEAD` must equal `LAUNCH`, and `grep -E '^(MACHINES|PUSH_EVERY)' pipeline/gate_r14.py` must show
   `MACHINES = M`. If either differs, `git pull` again; if it still differs, stop and send `BLOCKED version`
   (a clone from before an amendment plays the wrong windows: this happened to RP13 workers on old clones).
3. `sh pipeline/rp14_machine_setup.sh`. It must end with `RP14 machine setup OK`. If a lock check fails, stop and send
   `BLOCKED lock`; **do not edit any file**.
4. `sh pipeline/r14/keeper_r14.sh check` must print `quick check OK` (Chromium sha256 against the pinned build,
   `mm-link`, the `rp` user). Send `m<K> setup OK <LAUNCH>`.

## 2. Start the keeper (detached) and wait

```
setsid nohup sh pipeline/r14/keeper_r14.sh K > /dev/null 2>&1 < /dev/null &
```

The keeper starts `gate_r14.py shard --machine K --lanes 8` (builds the drawn week the first time, about an hour),
and restarts it after a stop, a lane failure, or no new row for 45 minutes **counted from the moment the week
appears** (while the week is still being built the limit is 3 hours). It refuses to restart (and says so in
`interruptions.log`) when the pre-start checks fail: Chromium differs from the pinned build, `mm-link` or the `rp`
user is missing, or less than 10 GB is free. Send `m<K> keeper started`.

Then wait **with one background command and no model turns in between**:

```
until grep -qE 'finished its windows|stopped: the RP14 analysis|giving up|restart refused' \
      pipeline/p14_runs/rp14_ops/mK/interruptions.log 2>/dev/null; do sleep 600; done; tail -n 1 pipeline/p14_runs/rp14_ops/mK/interruptions.log
```

Run it with `run_in_background` and the longest timeout the tool allows (2 hours); when it ends because of the
timeout, start it again (that is the only periodic turn a worker takes). Never poll with a status turn every few
minutes: the RP13 workers did that, each turn re-read a 77k-token context, and the account's usage limit stopped all of
them (`audit_operations.md` 7.1).

## 3. Messages (exactly one line each, nothing else)

| when | line |
|---|---|
| setup done | `m<K> setup OK <LAUNCH>` |
| keeper started | `m<K> keeper started` |
| the wait ended with `finished its windows` | `m<K> finished` |
| the wait ended with `stopped: the RP14 analysis` | `m<K> stopped: analysis recorded` |
| each new `RP14 machine K: its windows below n played` commit you happen to see | `m<K> segment n pushed` (optional; do not look for it) |
| a failure you cannot fix | `m<K> BLOCKED <class>: <what you tried>` with class one of `version`, `lock`, `chromium`, `disk`, `keeper-gave-up`, `restart-refused`, `git` |

No greetings, no progress percentages, no row counts.

## 4. After a container restart (the session is told, or `ps` shows no keeper)

A restart resets the git remote to the session's source repository, kills the detached keeper and may change the
platform-managed browser. In this order:

1. `cd` to the repository; `git remote set-url origin https://github.com/lFalcoNl/fc-abr-ml.git`.
2. `sh pipeline/r14/keeper_r14.sh check`. If it says Chromium differs, or `mm-link` / the `rp` user is missing: run
   `sh pipeline/rp14_machine_setup.sh` (it restores the pinned build from the repository), then check again. If it still
   fails, send `BLOCKED chromium` and stop. **Do not start a keeper on a machine that fails the check.**
3. `git pull -q --rebase --autostash origin main`.
4. Append one line to `pipeline/p14_runs/rp14_ops/mK/interruptions.log`:
   `<UTC> machine K: container restart; origin reset; Chromium sha256, mm-link and the rp user checked; keeper restarted`.
5. Start the keeper (section 2). The gate first restores the rows it already pushed (`shards/mK.jsonl`); windows that were
   in flight replay from scratch, as the protocol says. Re-arm the wait.

## 5. Disk

Every lane makes a browser profile `rp_profile_*` and a work directory `rp_*` in `/tmp`; a killed lane leaves them
behind. The keeper removes those older than 3 hours (nothing inside touched, no live Chromium on them) every 20
minutes and logs it in `rp14_ops/mK/cleanup.log`. By hand: `sh pipeline/r14/keeper_r14.sh cleanup`. If `df -h /` still
shows under 10 GB free after that, send `BLOCKED disk` (do not delete anything else).

## 6. A machine lost for good

The coordinator replaces it with a new session under the **same** K (section 1 onward); the gate restores K's pushed
rows. Never two live sessions with the same K.

## 7. Coordinating session only (no worker does this)

`setsid nohup sh pipeline/rp14_final_poller.sh > /dev/null 2>&1 < /dev/null &` - every 20 minutes it pulls the pushed
shards and runs `gate_r14.py final`, which scores the one analysis only when all 6000 windows are there. Its notes go
to `pipeline/p14_runs/rp14_ops/coordinator.log`, never to a worker's `mK/` directory.

## Never

- `git add`, `git commit`, `git push`, `git stash`, `git reset`, `git checkout <file>` by hand. The gate commits and
  pushes its own shards (`RP14 machine K: ...`); a hand commit can collide with it. The only `git` commands a
  worker runs are those written in sections 1 and 4: `clone`, `checkout main`, `pull -q --rebase --autostash`,
  `remote set-url`, `rev-parse`.
- Open, print, count, copy, `grep`, `tail`, `wc` or otherwise inspect anything under `pipeline/p14_runs/sealed_rp14/` (rows,
  logs, shards) or the week file, before the final analysis is on `main`. The keeper counts rows itself; you read only
  `interruptions.log` (and `cleanup.log`, `heartbeat`).
- Run anything else on the machine while it plays (CPU load distorts the player), edit a locked file
  (`python pipeline/lock_r14.py check` must stay OK), rerun the analysis, change which windows a machine plays,
  or change a keeper setting.
- Use `pkill -f` or `pgrep -f`. To stop the R14 processes use `python3 pipeline/rp14_kill.py`.
- Work around a usage limit or a refused check; send `BLOCKED` and wait.
