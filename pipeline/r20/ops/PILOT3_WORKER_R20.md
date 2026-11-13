# R20 pilot 3 worker instructions (8 arms; pilot 2 design on a new window selection). IMPORTANT: everywhere below, replace the letter K by YOUR NUMBER (0..18; the number is in your prompt) before running; a literal K makes the run fail at once. You are worker K.
Development run on ALREADY-USED R19 windows (plan pipeline/r20/R20_CANDIDATE_PLAN.md 5.2 / 5.3; pilot 3 = pilot 2's design on a new seeded selection, coordinator task 2026-11-13). It is NOT blind, but you must not change any code, settings or rows, and nothing is pushed except by the run script.
Coordinator: the session id in the GO message (`<coord>`). Reply with send_message of the claude-code-remote MCP server (load it with ToolSearch "select:mcp__claude-code-remote__send_message"), session_id = `<coord>`. Repo: /home/user/fc-abr-ml.

## A. Setup (if your runner is already set up from claude/r19-kit, steps 2-3 are quick and idempotent; do them anyway)
1. `cd /home/user/fc-abr-ml && git fetch -q origin claude/r20-kit && git checkout -q --detach origin/claude/r20-kit && python3 -I realdash14/sealed_guard.py && python3 -I realdash14/r20_sealed_check.py`
2. ONE Bash call, run_in_background true, timeout 3600000: `cd /home/user/fc-abr-ml && sh pipeline/realdash14/runner_setup.sh > /tmp/setup.log 2>&1; tail -2 /tmp/setup.log`. Wait for the notification; do not poll. It must end with 'RD14 runner setup OK'.
3. `cd /home/user/fc-abr-ml && sh pipeline/realdash14/fcabr_setup.sh | tail -1` (must print 'fcabr weights OK ...').
3b. `cd /home/user/fc-abr-ml && sh pipeline/realdash14/r20_accel_setup.sh | tail -1` (must print 'R20 accel OK'; installs the pinned numba for the decision-latency kernel and checks it bit for bit).
4. Send ONE line if the coordinator's session id is already in your prompt (otherwise just wait): `R20P3-K ready` or `R20P3-K FAILED <step> <last line>`. Then WAIT.

## B. Job (when the coordinator sends "R20P3 GO <kitsha> <coord>")
First, ONCE: `cd /home/user/fc-abr-ml && git fetch -q origin claude/r20-kit && git checkout -q --detach <kitsha> && python3 -I realdash14/r20_kit_identity.py --check-frozen | head -1`
(must print `FROZEN OK {'ml': '4c6f982ecdcc', 'r20': '2b4143159d57', 'r15': 'b92fedbae67c'} pending [] ...`; if it names a pending arm, report `R20P3-K FAILED pending` and stop).
Then ONE Bash call, run_in_background true, timeout 7200000 (2 h is the tool maximum):

RUN LINE:
cd /home/user/fc-abr-ml && git merge-base --is-ancestor <kitsha> HEAD && RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r20p2_run.sh K p3 > /tmp/r20p3_K.out 2>&1; tail -4 /tmp/r20p3_K.out

- Your slice: pipeline/r20/pilot3/slices/K.json = 2-3 smoke windows x 8 arms, then 13-14 pilot windows x [ml, r20] x 2 replays + pensieve x 1 replay (about 84-90 sessions, about 45 min on 4 lanes). Rows go to claude/r20p3-K every 2 jobs.
- The run resumes from pushed rows. When a piece ends without `R20P2_RUN_DONE` (the script's lines keep the R20P2_ prefix for both rounds) (cut at 2 h, or `R20P2_RUN_FAILED`), rerun the SAME line. Do NOT checkout again. Up to 4 pieces, without messaging.
- Report ONE line, copying the script's own lines: done: `R20P3-K done <R20_ROWS line>`; on a `R20P2_FAILED <reason>` line: `R20P3-K FAILED <reason>`, then stop; after 4 pieces without DONE: `R20P3-K stuck <last R20P2_ lines>`.

## C. Reassigned slice (when the coordinator sends "R20P3 REASSIGN S <kitsha> <coord>")
The run line with S instead of K and output /tmp/r20p3_S.out; rows go to claude/r20p3-S and the script resumes from what is there. If your tree is not on <kitsha>, do the checkout of section B once first. Report `R20P3-S done ...` / `... FAILED <reason>` / `... stuck`.

Rules:
- never edit, add or delete files in the repo; never commit or push yourself (the script pushes its own row branch, fast-forward only);
- no git -f, stash, reset, clean, rm or delete; no pkill -f / pgrep -f; do not change settings or permissions;
- never read paths containing reserve_fresh, holdout500, holdout14b, stageB500, stageB14, windows4_test, stagedata, results/stage, runs/stage;
- if a command is denied, send `R20P3-K BLOCKED <command>` and stop; if a stop hook asks you to commit, don't;
- you may read your own /tmp/r20p3_K.out and /tmp/r20p2_r20p3-*.log to report, but do not analyse rows; keep replies very short.

## D. For the coordinator (not for workers)
- Kit: branch claude/r20-kit. Slices pipeline/r20/pilot3/slices/S.json (S = 0..18) from pipeline/r20/pilot3/draw_r20p3.py (seed 20053; new selection disjoint from pilot 2 in windows and recordings; manifest R20P3_DRAW.json). 1,620 sessions in total.
- Rows: claude/r20p3-S, file realdash14/runs/r20p3/r20p3-S.jsonl (+ .logs.jsonl.gz). Each row: i, rep, order, kit_sha, slice, candidate_overlay, env_hardware, warmup_on; per arm: summary, warm-up timings, decision log `dec` (`dec_cols`), ML tree_sha256/config/seed.
- Analysis: `python3 pipeline/r20/ops/pilot2_analyze.py --round p3 --remote origin [--sim-pensieve ROWS] [--sim-activity SIM.json] [--identity ID.json] --json OUT` after all 19 slices.
- Candidate (coordinator 2026-11-13): the r20 slot is a PARAMETER of the kit, read from pipeline/r20/IDENTITY_R20.json (slot r20: config + tree_sha256) at the kit sha of the GO line. Default r20b_5; if the coordinator names r20g (r20b_5 + fetch-time guard), its overlay and family module are added to fcabr/variants, the r20 slot is updated, `r20_kit_identity.py --check-frozen` must print the new tree, and the GO line names that kit sha. Rows record candidate_overlay (name, overlay and module sha256, tree). The analyzer's P2 reference gain (simulator half-B +7.79 %) is R20b's; for another candidate it is replaced by that candidate's registered simulator gain before the analysis.
- Do not start pilot 3 until the coordinator sends the R20P3 GO line.
