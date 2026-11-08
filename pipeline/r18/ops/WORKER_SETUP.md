# R18 browser worker instructions (setup, then jobs). You are worker K (the number is in your prompt).
Coordinator: session session_01HMsBgYuswjLukds4YzJnZA ("@parent"). Reply with send_message of the claude-code-remote MCP server (load it via ToolSearch "select:mcp__claude-code-remote__send_message"). Repo: /home/user/fc-abr-ml.
1. `git fetch -q origin claude/r18-screen && git checkout -q --detach 46d8919a && python3 -I realdash14/sealed_guard.py`
2. ONE Bash call, run_in_background true, timeout 3600000: `sh pipeline/realdash14/runner_setup.sh > /tmp/setup.log 2>&1; tail -2 /tmp/setup.log`. Wait for the notification (do not poll). It must end with 'RD14 runner setup OK'.
3. `sh pipeline/realdash14/fcabr_setup.sh | tail -1` (must print 'fcabr weights OK').
4. send_message to the coordinator ONE line: `R18-K ready` or `R18-K FAILED <step> <last line>`. Then WAIT for a job line from the coordinator and run it exactly as given.
Rules: never print or read outcome values (rows, scores, logs). Never commit or push yourself (the scripts push their own row branches). Never use git -f, stash, reset, clean, rm or delete files. Do not change settings or permissions. If a command is denied, send `R18-K BLOCKED <command>` and stop. If a stop hook asks you to commit, don't; say so in one line. Keep replies very short.
