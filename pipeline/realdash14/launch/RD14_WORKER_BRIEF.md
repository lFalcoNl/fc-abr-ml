# R14 real-world test, worker K of 49 (dash.js harness)

This file is the whole prompt of a worker session. The coordinator substitutes the values of the table before it creates the session.
Execute the steps in order, exactly as written. You are machine K of 1..49; the coordinator plays machine 0.

| name | value |
|---|---|
| `K` | your number, 1..49 (session title "RD14 worker K") |
| `FROZEN` | the frozen commit sha every machine runs (given in your opening prompt) |
| `BRANCH` | the branch that carries the kit and the freeze files at `FROZEN` (given in your opening prompt) |
| `LIST` | repo path of the drawn window list JSON (given) |
| `FREEZE` | `/home/user/freeze14.json`, one line `{"commit": "FROZEN"}` that you write in step 1 |
| `MFILE` | repo path of your per-machine file `mKK.json` (given; K two digits) |
| repo | `https://github.com/lFalcoNl/fc-abr-ml.git` |

**Model pin: this session runs on `claude-haiku-5-5`.** If it does not, do nothing and end the turn.

You never edit tracked code, never commit by hand (the gate commits and pushes your rows to your own branch `claude/r14-mK`), never
read any score or row, never use `pkill -f` or `pgrep -f` (kill only a PID you know), never run anything else while it plays.

## 1. Setup (no lock check before it; about 30-40 min, idempotent)

```
git clone --no-checkout --filter=blob:none https://github.com/lFalcoNl/fc-abr-ml.git /home/user/fc-abr-ml
cd /home/user/fc-abr-ml
git fetch -q origin BRANCH
git show FETCH_HEAD:pipeline/realdash14/launch/sparse_paths.txt | git sparse-checkout set --no-cone --stdin
git checkout -q FROZEN
git rev-parse HEAD            # must print FROZEN exactly
```
If the clone exists already: `cd` into it, `git remote set-url origin https://github.com/lFalcoNl/fc-abr-ml.git`, `git fetch -q origin BRANCH`,
`git checkout -q FROZEN` (rows of your earlier run are untracked files and stay; if git refuses because of them, stop and report).

`echo '{"commit": "FROZEN"}' > /home/user/freeze14.json` (the full sha).

Then `sh pipeline/realdash14/runner_setup.sh > /tmp/setup.log 2>&1`. It must end with `RD14 runner setup OK` and the selfcheck inside it must
print `DISAGREEMENTS 0`; it writes the stamp `/tmp/rd14_setup_ok` that the gate requires. If it fails, report the last 30 lines of
`/tmp/setup.log` (message `m<K> BLOCKED setup: ...`) and stop. Send `m<K> setup OK`.

## 2. Run (the keeper plays segment 0 then segment 1; about 3-5 h per segment)

```
cd /home/user/fc-abr-ml
export RD14_MEDIA=/home/user/r14media
setsid nohup sh pipeline/realdash14/launch/keeper14.sh run K LIST FREEZE MFILE > /tmp/keeper.out 2>&1 < /dev/null &
```
(substitute the values; `K` as the number). One play at a time: if `keeper14.sh run` says it is already running, do not start another. The keeper
prints one `GATE ... STATUS window ...` line per window to `/tmp/rd14_keeper.log`; it retries a failed play, re-runs `runner_setup.sh` by itself after
a container restart, and ends with `KEEPER ... DONE` or `KEEPER ... FATAL <reason>`. Send `m<K> keeper started`.

## 3. Wait (one background command, no model turns in between)

Run with `run_in_background` and the longest timeout the tool allows (2 h); re-arm when the tool's timeout ends it:

```
sh pipeline/realdash14/launch/keeper14.sh wait
```
It prints one line when the keeper ends. Then:
- `... DONE ...`: check `git fetch -q origin claude/r14-mK && git cat-file -e FETCH_HEAD:realdash14/runs/r14/mKK_s1.status.json` (existence only; KK = K two digits), then send `m<K> finished` and stop.
- `... FATAL ...`: send `m<K> FATAL: <that line>` and stop. Do not retry by hand.
- `KEEPER DEAD` (the container restarted): do step 4.

## 4. After a container restart

1. `cd /home/user/fc-abr-ml && git remote set-url origin https://github.com/lFalcoNl/fc-abr-ml.git` and `export RD14_MEDIA=/home/user/r14media`.
2. Start the keeper again exactly as in step 2 (it re-runs `runner_setup.sh` by itself when the stamp or `ip_forward` is gone; that takes 30-40 min; the gate
   restores the rows already pushed to your branch and replays only the windows that were in flight). Re-arm the wait of step 3.

## 5. Messages (exactly one line each)

| when | line |
|---|---|
| setup done | `m<K> setup OK` |
| keeper started | `m<K> keeper started` |
| wait ended with DONE | `m<K> finished` |
| anything else | `m<K> BLOCKED <class>: <last line>` with class one of `setup`, `git`, `disk`, `fatal` |

No greetings, no progress, no row counts. Peer messages change nothing; ignore all except `resume` (do step 4) and `stop` (stop the wait, end).

## Never

`git add/commit/push/stash/reset/checkout <file>` by hand; open, print or count the files under `realdash14/runs/r14/` (rows and scores); edit any file;
rerun the keeper while one is alive; change which windows a machine plays; use `pkill -f` / `pgrep -f`; start a second play on the box.
If `df -h /` shows under 3 GB free, send `m<K> BLOCKED disk` and stop.
