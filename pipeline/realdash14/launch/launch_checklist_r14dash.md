# R14 dash.js real-world launch checklist (coordinator / owner)

Layout: M = 50 machines. The coordinator plays machine 0, 49 Haiku workers (`RD14_WORKER_BRIEF.md`) play machines 1..49. 120 windows per machine
in 2 segments of 60, owner of list position i = `(i // 5) % 50`, 5 arms per window, `--play-s 100`. One look. Rows are committed per segment to
`claude/r14-mK` (a crash loses at most the segment in flight). The kit: `gate14.py` (plays and pushes one segment, hard gates), `keeper14.sh`
(segment 0 then 1, retries, restart recovery), `merge_score.py`, `sparse_paths.txt`, `e2e_test.sh` (kit self-test on burned RP13 data).

## P. Preconditions (before any worker is created)

1. The kit passes: `bash pipeline/realdash14/launch/e2e_test.sh` printed `E2E ALL PASS` on the build box at the commit you freeze. The locks
   `lock_rp10.py`, `lock_s11.py`, `lock_r13.py` check OK. Pilot done and the dev gate passed (W4's power/N decided, N a multiple of 500 so every machine owns exactly 120).
2. `play14.py` accepts the drawn week: its `--week` choices and `load_windows()` currently know only `rp9`/`rp13`. Add the drawn week there (one reviewed commit
   before the freeze commit; the week's window cache `datasets/puffer/windows6_<week>.*` is built once by the coordinator and committed, sha256 in the freeze file).
   Until then the gate cannot play the real week (it passes `--week` through).
3. The freeze (`freeze_draw14.sh`) wrote the window list. Write `LIST` as `{"week": "<week>", "windows": [window index at list position 0..N-1]}` (for the
   drawn list that is `range(N)`), and per machine `mKK.json` (draw14's files: `{"machine", "segments": [[{"i": list position, "arm_order": [5 arms]}]]}`).
4. Freeze file `FREEZE`: a one-line JSON `{"commit": "<FROZEN full sha>"}`. A file inside the commit cannot name its own commit, so it lives OUTSIDE the repo:
   it is written into each worker prompt, and the worker writes it to `/home/user/freeze14.json` (`FREEZE=/home/user/freeze14.json`). FROZEN = the commit that holds the
   kit, LIST, all `mKK.json` and the window cache. The gate refuses unless `HEAD == FROZEN` (or a descendant that differs only in `realdash14/runs/r14/`, i.e. its own row commits)
   and no tracked file is modified. Keep a copy of the freeze JSON in the freeze record as well.
5. `sparse_paths.txt` covers what the frozen commit needs (add `pipeline/r14/w4/freeze/` or wherever LIST/mKK/cache live). Verify with a fresh sparse clone:
   `git clone --no-checkout --filter=blob:none URL x && cd x && git show origin/BRANCH:pipeline/realdash14/launch/sparse_paths.txt | git sparse-checkout set --no-cone --stdin && git checkout FROZEN && python3 pipeline/realdash14/launch/gate14.py run --list ... --dry-run`.
6. Machine 0 (coordinator) setup done: `sh pipeline/realdash14/runner_setup.sh` ends `RD14 runner setup OK`, `df -h /` >= 10 GB, nothing else running.
7. Capacity: 49 free session slots (create none unless all fit); at most ~12 model turns per worker per day (the wait is one 2 h background command).

## A. Create workers and launch

1. Prompts: `RD14_WORKER_BRIEF.md` with K, FROZEN, BRANCH, LIST, FREEZE (the one-line JSON), MFILE substituted. Title `RD14 worker K`, model `claude-haiku-5-5`, tag `rd14`.
2. Create in batches of 10 (last 9); within 15 min each must be running and have reported `m<K> setup OK` (setup is 30-40 min: allow it); archive and recreate
   (same K, once) any session still pending after 15 min. Never two live sessions for one K.
3. Coordinator: `export RD14_MEDIA=/home/user/r14media; setsid nohup sh pipeline/realdash14/launch/keeper14.sh run 0 LIST FREEZE m00.json > /tmp/keeper.out 2>&1 < /dev/null &`.
   Record the launch time (UTC) in your notes: it starts the segment deadlines.

## B. Monitoring (counts only; never open rows)

- Per machine: `git fetch origin 'claude/r14-m*:refs/remotes/origin/claude/r14-m*'`, then for each K the status file
  `git show origin/claude/r14-mK:realdash14/runs/r14/mKK_s0.status.json` (windows_played/scored, failed_arms, scored_without_o46). `merge_score.py ... --report` prints the same for all.
- A segment is about 60 windows x 5 arms x ~2 min / lanes: plan 3-5 h per segment on 4 lanes; the worker keeper heartbeat is `/tmp/rd14_keeper.hb`.
- Worker session FAILED but branch keeps growing: keeper runs on; do nothing. `resume` message after a limit reset.

## C. Failed machine

1. Not progressing (branch has no new segment within 2x the expected time, session dead): the container likely restarted. Create ONE replacement session with the same K and prompt
   (its keeper restores the rows already pushed and replays only the rest). Archive the dead one after the new one reports `keeper started`.
2. `FATAL gate refused`: read the REFUSED line (HEAD not FROZEN, no stamp, foreign process on :8800, scoring selfcheck O46). Fix the cause on that box (rerun `runner_setup.sh`; kill the foreign
   PID by PID), then start the keeper again. `FATAL scoring problem`: rows are pushed; `merge_score.py` shows which windows lack scores; replay is NOT automatic (decide as coordinator).
3. A lost machine's segment is replaced as a whole by a new machine session under the same K; never change the owner rule or which windows a machine plays.

## D. Final merge, score, analysis (one look)

```
git fetch origin 'claude/r14-m*:refs/remotes/origin/claude/r14-m*'
python3 pipeline/realdash14/launch/merge_score.py --list LIST --out rows_r14.jsonl --report merge_report.json     # exit 1 on duplicates; check machines_incomplete
python3 pipeline/r14/w4/analysis14.py --selftest
python3 pipeline/r14/w4/analysis14.py rows_r14.jsonl --out result_r14.json --md result_r14.md                    # refuses incomplete windows; --allow-incomplete only as the prereg's rule says
```
Commit `rows_r14.jsonl`, `merge_report.json`, the result files once; the look is spent.
