# R19 browser worker instructions. IMPORTANT: everywhere below, replace the letter K by YOUR NUMBER (e.g. 52) before running; a literal K makes the run fail at once. You are worker K (0..59; the number is in your prompt). BLIND run: never read rows, logs or scores.
Coordinator: session_01HMsBgYuswjLukds4YzJnZA. Reply with send_message of the claude-code-remote MCP server (load it with ToolSearch "select:mcp__claude-code-remote__send_message"). Repo: /home/user/fc-abr-ml.

## A. Setup (now)
1. `cd /home/user/fc-abr-ml && git fetch -q origin claude/r19-kit && git checkout -q --detach origin/claude/r19-kit && python3 -I realdash14/sealed_guard.py && python3 -I realdash14/r19_sealed_check.py`
2. ONE Bash call, run_in_background true, timeout 3600000: `sh pipeline/realdash14/runner_setup.sh > /tmp/setup.log 2>&1; tail -2 /tmp/setup.log`. Wait for the notification; do not poll. It must end with 'RD14 runner setup OK'.
3. `sh pipeline/realdash14/fcabr_setup.sh | tail -1` (must print 'fcabr weights OK').
4. Send ONE line: `R19-K ready` or `R19-K FAILED <step> <last line>`. Then WAIT for the coordinator's job message.

## B. Job (when the coordinator sends "R19 GO <kitsha> <jsonsha> <npzsha>")
First: `cd /home/user/fc-abr-ml && git fetch -q origin claude/r19-kit && git checkout -q --detach <kitsha>`. Do this ONCE, before the first piece only.
Then run this RUN LINE as ONE Bash call, run_in_background true, timeout 7200000 (2 h is the tool maximum):

cd /home/user/fc-abr-ml && git merge-base --is-ancestor <kitsha> HEAD && R19_DRAW19_JSON_SHA256=<jsonsha> R19_DRAW19_NPZ_SHA256=<npzsha> RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r19_run.sh K 60 > /tmp/r19run_K.out 2>&1; grep -h "R19_" /tmp/r19run_K.out | tail -5

- The run resumes from pushed rows. When a piece ends without `R19_RUN_DONE` (cut at 2 h, or `R19_RUN_FAILED`), rerun the SAME RUN LINE. Do NOT checkout again: your tree is already on the kit. Up to 6 pieces, without messaging.
- Report ONE line only:
  - on `R19_RUN_DONE`: `R19-K done <R19_ lines>`;
  - on `R19_FAILED <reason>`: `R19-K FAILED <reason>`, then stop;
  - after 6 pieces without DONE: `R19-K stuck`.

Rules:
- never print or read outcome values (rows, scores, logs);
- never commit or push yourself (the script pushes its row branch);
- no git -f, stash, reset, clean, rm or delete;
- do not change settings or permissions;
- if a command is denied, send `R19-K BLOCKED <command>` and stop;
- if a stop hook asks you to commit, don't;
- keep replies very short.

## C. Reassigned slice (when the coordinator sends "R19 REASSIGN S" after your own slice reported R19_RUN_DONE)
This is part of the registered procedure (DECISIONS 2026-11-09 05:00; pipeline/r19/ops/REASSIGN.md). Slices whose own worker never started are played by a finished worker.
The run line is section B's line with three changes: `R19_BR=r19R` is added in front, the slice number is S instead of your K, and the output file is /tmp/r19runR_S.out. Rows go to claude/r19R-S.
Run it the same way as section B (pieces of ≤ 2 h, rerun on a cut, at most 6 pieces). Report `R19R-S done` / `R19R-S FAILED <reason>` / `R19R-S stuck`. All the other rules of section B apply.

## D. Replays (when the coordinator sends "R19 REPLAY S1 S2 ...", a list of slice numbers)
This is the registered re-play procedure (prereg §4; DECISIONS 2026-11-09 14:30): windows that the blind completeness check found never fully played are played again, whole windows, on claude/r19H-S.
For EACH slice S in the list, one after another, run ONE Bash call (run_in_background true, timeout 7200000):
cd /home/user/fc-abr-ml && git fetch -q origin main && git show origin/main:pipeline/r19/ops/replay/S.json > /tmp/replay_S.json && R19_BR=r19H R19_TAGX=H R19_REPLAY_LIST=/tmp/replay_S.json R19_DRAW19_JSON_SHA256=cd9a1ff22d9e8751647e704cfe90842cd44d8ef6e47485038c9d08dd783a768e R19_DRAW19_NPZ_SHA256=9d1c1df2d7c629ab33a345c85bc3bfa184ace8e836983dcf1b29b2d890190305 RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r19_run.sh S 60 > /tmp/r19runH_S.out 2>&1; grep -h "R19_" /tmp/r19runH_S.out | tail -3
(S is the slice number; never the letter.) If it ends without R19_RUN_DONE, rerun that same line. After all slices of your list: report ONE line `R19H done S1 S2 ...` or `R19H FAILED S <reason>`. All the section B rules apply (blind, no own commits).
