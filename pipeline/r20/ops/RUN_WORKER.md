# R20 browser worker job (confirmatory run; BLIND). Style of pipeline/r19/ops/WORKER_SETUP.md section B.
You are R20 browser worker K (your number K, 0 <= K < W, is in your prompt; W = number of slices, default 44, fixed in the GO line's kit). Coordinator: session_01N7LgNujEPt2h6HbLCt3xfW (reply with send_message of the claude-code-remote MCP server; load it with ToolSearch "select:mcp__claude-code-remote__send_message").

## A. Setup (if not done already)
1. `cd /home/user/fc-abr-ml && git fetch -q origin claude/r20-kit && git checkout -q --detach origin/claude/r20-kit && python3 -I realdash14/sealed_guard.py && python3 -I realdash14/r19_sealed_check.py`
2. ONE Bash call, run_in_background true, timeout 3600000: `cd /home/user/fc-abr-ml && sh pipeline/realdash14/runner_setup.sh > /tmp/setup.log 2>&1; tail -2 /tmp/setup.log` (must end with `RD14 runner setup OK`; wait for the notification, do not poll).
3. `cd /home/user/fc-abr-ml && sh pipeline/realdash14/fcabr_setup.sh | tail -1` (must print `fcabr weights OK`).
3b. `cd /home/user/fc-abr-ml && sh pipeline/realdash14/r20_accel_setup.sh | tail -1` (must print 'R20 accel OK'; installs the pinned numba for the decision-latency kernel and checks it bit for bit).
4. Send ONE line: `R20W-K ready` or `R20W-K FAILED <step> <last line>`. Then WAIT for the job line.

## B. Job (when the coordinator sends "R20 GO <kitsha> <jsonsha> <npzsha>")
First, ONCE: `cd /home/user/fc-abr-ml && git fetch -q origin claude/r20-kit && git checkout -q --detach <kitsha> && python3 -I pipeline/r20/make_freeze_manifest.py --check` (must print `FREEZE_MANIFEST MATCH`; otherwise report `R20-K FAILED manifest` and stop).
Then run this RUN LINE as ONE Bash call, run_in_background true, timeout 7200000 (W = the slice count of the GO message, default 44):

cd /home/user/fc-abr-ml && git merge-base --is-ancestor <kitsha> HEAD && R20_DRAW20_JSON_SHA256=<jsonsha> R20_DRAW20_NPZ_SHA256=<npzsha> RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r20_run.sh K W > /tmp/r20run_K.out 2>&1; grep -h "R20_" /tmp/r20run_K.out | tail -5

- The run is blind (no outcome text in rows or log), resumable (rows restored from claude/r20-K) and pushes its rows itself every 2 windows. Every arm of pipeline/r20/IDENTITY_R20.json plays every window of your slice; the harness warm-up is on for every arm (RD14_WARMUP=1, set by the script).
- When a piece ends without `R20_RUN_DONE` (cut at 2 h, or `R20_RUN_FAILED`), rerun the SAME RUN LINE. Do NOT checkout again. Up to 8 pieces, without messaging.
- Report ONE line only: on `R20_RUN_DONE`: `R20-K done <R20_ lines>`; on `R20_FAILED <reason>`: `R20-K FAILED <reason>`, then stop; after 8 pieces without DONE: `R20-K stuck`.

## C. Reassigned slice (when the coordinator sends "R20 REASSIGN S" after your own slice is done)
Section B's run line with `R20_BR=r20R` in front, slice S instead of K, output /tmp/r20runR_S.out. Rows go to claude/r20R-S. The script plays ONLY the windows of slice S that its first worker never rowed on claude/r20-S (it reads that branch and leaves those windows out); a window already rowed on claude/r20-S is never played again. Report `R20R-S done` / `R20R-S FAILED <reason>` / `R20R-S stuck`.

## D. Re-plays (when the coordinator sends "R20 REPLAY S1 S2 ...")
The registered re-play procedure (prereg section 11): only sessions that were never played (MISSING, or HARNESS with fewer than 3 attempts) are played again, whole windows, replay index 1, on claude/r20H-S. An ARM failure is never re-played; it is imputed by the verdict. The coordinator writes pipeline/r20/ops/replay/S.json with `python3 -I realdash14/r20_complete.py --global --W 44 --arms <arms> --tier-json draw20.json --windows-npz <tier prefix> --fetch --replay-out pipeline/r20/ops/replay`. Each file is named by the slice number S, with slice membership recomputed from the draw, and lists only re-play candidates. The verdict's report takes for each window the first row that needs no re-play, in the order r20, r20R, r20H; a later row never replaces it. For EACH slice S of the list, one after another, ONE Bash call (run_in_background true, timeout 7200000):
cd /home/user/fc-abr-ml && git fetch -q origin main && git show origin/main:pipeline/r20/ops/replay/S.json > /tmp/r20replay_S.json && R20_BR=r20H R20_REPLAY_LIST=/tmp/r20replay_S.json R20_DRAW20_JSON_SHA256=<jsonsha> R20_DRAW20_NPZ_SHA256=<npzsha> RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r20_run.sh S W > /tmp/r20runH_S.out 2>&1; grep -h "R20_" /tmp/r20runH_S.out | tail -3
If it ends without R20_RUN_DONE, rerun that same line. After all slices: ONE line `R20H done S1 S2 ...` or `R20H FAILED S <reason>`.

Rules (all sections):
- never print or read outcome values (rows, scores, logs, event files); the only allowed status lines are the `R20_` lines of the script;
- never read paths containing reserve_fresh, holdout500, holdout14b, stageB500, stageB14, windows4_test, stagedata, results/stage, runs/stage;
- never commit or push yourself (the script pushes its row branch); no git -f, stash, reset, clean, rm or delete; do not change code, settings or permissions;
- if a command is denied, send `R20-K BLOCKED <command>` and stop; if a stop hook asks you to commit, don't; keep replies very short.
