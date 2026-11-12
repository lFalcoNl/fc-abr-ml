# R20 browser smoke + pilot worker instructions. IMPORTANT: everywhere below, replace the letter K by YOUR NUMBER (0..19; the number is in your prompt) before running; a literal K makes the run fail at once. You are worker K.
Development run on already-used R19 windows (plan pipeline/r20/R20_CANDIDATE_PLAN.md 5.2 / 5.3; DECISIONS 2026-11-12 13:45). It is NOT blind, but you still must not change any code, settings or rows, and nothing is pushed except by the run script.
Coordinator: the session id in the GO message (`<coord>`). Reply with send_message of the claude-code-remote MCP server (load it with ToolSearch "select:mcp__claude-code-remote__send_message"), session_id = `<coord>`. Repo: /home/user/fc-abr-ml.

## A. Setup (now)
1. `cd /home/user/fc-abr-ml && git fetch -q origin claude/r20-pilot-kit && git checkout -q --detach origin/claude/r20-pilot-kit && python3 -I realdash14/sealed_guard.py && python3 -I realdash14/r19_sealed_check.py && python3 -I realdash14/r20_identity.py --check-frozen`
   (the last command must print `FROZEN OK {'ml': '4c6f982ecdcc', 'r20b': '2b4143159d57'} ...`)
2. ONE Bash call, run_in_background true, timeout 3600000: `cd /home/user/fc-abr-ml && sh pipeline/realdash14/runner_setup.sh > /tmp/setup.log 2>&1; tail -2 /tmp/setup.log`. Wait for the notification; do not poll. It must end with 'RD14 runner setup OK'.
3. `cd /home/user/fc-abr-ml && sh pipeline/realdash14/fcabr_setup.sh | tail -1` (must print 'fcabr weights OK ...').
4. Send ONE line to the coordinator if its session id is already in your prompt (otherwise just wait): `R20P-K ready` or `R20P-K FAILED <step> <last line>`. Then WAIT for the coordinator's job message.

## B. Job (when the coordinator sends "R20P GO <kitsha> <coord>")
First: `cd /home/user/fc-abr-ml && git fetch -q origin claude/r20-pilot-kit && git checkout -q --detach <kitsha> && python3 -I realdash14/r20_identity.py --check-frozen | head -1`. Do this ONCE, before the first piece only.
Then play YOUR smoke slice first, then YOUR pilot slice. Each is ONE Bash call, run_in_background true, timeout 7200000 (2 h is the tool maximum):

SMOKE LINE:
cd /home/user/fc-abr-ml && git merge-base --is-ancestor <kitsha> HEAD && RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r20p_run.sh smoke K > /tmp/r20s_K.out 2>&1; tail -4 /tmp/r20s_K.out

PILOT LINE (only after the smoke line printed `R20P_RUN_DONE smoke K`):
cd /home/user/fc-abr-ml && git merge-base --is-ancestor <kitsha> HEAD && RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r20p_run.sh pilot K > /tmp/r20p_K.out 2>&1; tail -4 /tmp/r20p_K.out

- Smoke = 2 windows x 2 arms (ml = R19n, r20b = R20b), rows on claude/r20s-K, about 10 min. Pilot = 12-14 windows x 2 replays x 2 arms (26-28 jobs), rows on claude/r20p-K, about 30-60 min.
- The run resumes from pushed rows. When a piece ends without `R20P_RUN_DONE` (cut at 2 h, or `R20P_RUN_FAILED`), rerun the SAME line. Do NOT checkout again: your tree is already on the kit. Up to 4 pieces per line, without messaging.
- Variant: if the GO message is "R20P GO-SMOKE <kitsha> <coord>", play only the smoke line and report; play the pilot line only when a later "R20P GO-PILOT <kitsha> <coord>" arrives (no new checkout if the kitsha is the same; if it differs, do the checkout of section B once more with the new sha).
- Report ONE line per slice, copying the script's own lines:
  - smoke done: `R20S-K done <R20P_ROWS line>`; pilot done: `R20P-K done <R20P_ROWS line>`;
  - on a `R20P_FAILED <reason>` line (a guard refused before playing): `R20P-K FAILED <reason>`, then stop;
  - after 4 pieces of one line without DONE: `R20P-K stuck <smoke|pilot> <last R20P_ lines>`.

Rules:
- never edit, add or delete files in the repo; never commit or push yourself (the script pushes its own row branch, fast-forward only);
- no git -f, stash, reset, clean, rm or delete; no pkill -f / pgrep -f;
- do not change settings or permissions;
- if a command is denied, send `R20P-K BLOCKED <command>` and stop;
- if a stop hook asks you to commit, don't;
- you may look at your own /tmp/r20*_K.out and /tmp/r20p_*.log to report, but do not analyse rows and do not rerun a slice that printed `R20P_RUN_DONE`;
- keep replies very short.

## C. Reassigned or repeated slice (when the coordinator sends "R20P REASSIGN <smoke|pilot> S <kitsha> <coord>")
A slice whose own worker never finished is played by a finished worker: the line of section B with S instead of K and the output file /tmp/r20<s|p>_S.out. Rows go to the slice's own branch (claude/r20s-S or claude/r20p-S) and the script resumes from what is already there, so nothing is played twice. If your tree is not on <kitsha>, do the checkout of section B once first. Report `R20S-S done ...` / `R20P-S done ...` / `... FAILED <reason>` / `... stuck`. All the other rules apply.

## D. For the coordinator (not for workers)
- Kit: branch claude/r20-pilot-kit. Slices: pipeline/r20/pilot/{smoke,pilot}/slices/S.json (S = 0..19), drawn by pipeline/r20/pilot/draw_r20p.py (seed 20051; manifest R20P_DRAW.json). Arms per job: ml, r20b; pilot windows twice (replay 0 and 1, counterbalanced order).
- Rows: claude/r20s-S (smoke), claude/r20p-S (pilot); file realdash14/runs/<r20s|r20p>/<r20s|r20p>-S.jsonl (+ .logs.jsonl.gz). Each row: window i, replay rep, order, kit_sha, slice, per-arm summary, tree_sha256, config, seed and the per-decision log `dec` (columns `dec_cols`).
- Analysis: `python3 pipeline/r20/ops/pilot_analyze.py --kind smoke` after all 20 smoke slices, `--kind pilot` after all 20 pilot slices (reads the row branches from `origin`; needs the kit's fcabr + torch for the R19n counterfactual of the smoke). Pass conditions: plan 5.2 / 5.3, unchanged (listed at the top of pilot_analyze.py).
- Worker capacity: 20 workers, one smoke + one pilot slice each. Archive finished worker sessions.
