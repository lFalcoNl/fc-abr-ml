# R20 simulator shard job (launch line in DECISIONS: `R20 SIM GO <kitsha> <jsonsha> <npzsha>`). BLIND: produce rows only; never compute, print or read a score or metric value.
You are simulator shard S (0..7; the number is in your prompt). Coordinator: session_01N7LgNujEPt2h6HbLCt3xfW (reply with send_message of the claude-code-remote MCP server).
The prompt carries the job line `R20 SIM GO <kitsha> <jsonsha> <npzsha>`: kit commit, sha256 of pipeline/r20/draw/draw20.json and of pipeline/r20/draw/draw20_windows.npz.
1. `cd /home/user/fc-abr-ml && git fetch -q origin <kit branch named in the prompt> && git checkout -q --detach <kitsha>` (if the clone is partial and a file is missing, `git checkout -- <that file>`; never edit code).
2. Check `sha256sum pipeline/r20/draw/draw20.json pipeline/r20/draw/draw20_windows.npz` = `<jsonsha>` / `<npzsha>`, and that `pipeline/r20/draw/draw20_windows.sha256` names `<npzsha>`. If not equal, STOP and report.
3. Environment: torch (CPU), itu-p1203, the simulator stack and the puffer_adapter build as `sh pipeline/realdash14/runner_setup.sh` and `sh pipeline/realdash14/fcabr_setup.sh` install them.
   Then `sh pipeline/r20/ops/sim_env.sh` (a venv over the system packages with a .pth of the kit paths, so `python3 -I` imports abr; prints `/home/user/r20venv/bin/python3`). Use THAT interpreter, written PY below, for every conf_r20 call. Run
   `cd pipeline/r14/w3 && FCABR_PATH=$PWD/../fcabr R15_MAIN=/home/user/fc-abr-ml /home/user/r20venv/bin/python3 -I r20/conf_r20.py lists` then `... r20/conf_r20.py preflight`
   (must print TREES_OK, PREFLIGHT_OK and PREFLIGHT_DEV_OK; the r20b dev-row check is skipped by design, no committed r20b dev rows exist).
   Do NOT set R20_DRAW_DIR, R20_LIST, R20_NPZ, R20_N, R20_OUT or R20_SIM_ALLOW_PENDING (test-only overrides).
4. Rows: ONE Bash call per piece, run_in_background true, timeout 7200000:
   `cd /home/user/fc-abr-ml/pipeline/r14/w3 && FCABR_PATH=$PWD/../fcabr R15_MAIN=/home/user/fc-abr-ml nice /home/user/r20venv/bin/python3 -I r20/conf_r20.py rows none_j0 S/8 <part> > /tmp/conf_r20_S.out 2>&1; tail -3 /tmp/conf_r20_S.out`
   with `<part>` = `all` once the identity table's pensieve slot is frozen; while it reads "pending" the prompt says `ml` then `comps` (two calls), and `all` refuses.
   If cut at 2 h without ROWS_DONE, rerun the same line (rows already written are resumed or regenerated identically; if the script refuses because files exist, report it).
5. When ROWS_DONE: run `/home/user/r20venv/bin/python3 -I r20/conf_r20.py count` (distinct window counts only). Then commit ONLY pipeline/r14/w3/cand15/runs/m/conf_r20_none_j0/*.s<S>of8.jsonl (and their manifests) to a new branch claude/r20-sim-s<S> and push it (`git push -u origin claude/r20-sim-s<S>`).
   Trailers exactly: "Co-Authored-By: Claude <noreply@anthropic.com>" and "Claude-Session: https://claude.ai/code/session_01N7LgNujEPt2h6HbLCt3xfW".
6. Send ONE line: `R20-SIM-S done <commit> <row counts>` or `R20-SIM-S FAILED <step> <last line>`.
Rules: never read sealed data or any reserved/holdout/stage path; never print values from rows (counts only); no score; no force-push; do not work around refusals (a pensieve refusal is reported, not bypassed); keep replies short.
