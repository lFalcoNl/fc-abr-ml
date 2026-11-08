# R18 browser job for worker/slice K (registered launch line: DECISIONS 2026-11-07 09:35Z). Owner-approved. Never-read windows; BLIND: do not read logs, rows or scores.
Run as ONE Bash call, run_in_background true, timeout 7200000 (2 h, the tool maximum; a larger value is cut at 2 h), and wait for the completion notification (do not poll). Replace K by your slice number (also used in the file names):

cd /home/user/fc-abr-ml && git fetch -q origin claude/r18-kit && git checkout -q --detach 948001a9 && git rev-parse --short HEAD && R18_DRAW18_JSON_SHA256=3539befe64f5bbe5236bc8738f7c2f2b35d31ddcc9b5563bc40cec5b43a8ac7d R18_DRAW18_NPZ_SHA256=eca30c088e1182883a6591ba1c617ab079dfa731e120aa0194929c7773081cbb RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r18_run.sh K 40 pipeline/r18/draw > /tmp/r18run_K.out 2>&1; grep -h "R18_" /tmp/r18run_K.out

Then send the coordinator ONE line: `R18-K run <the R18_ lines>`. If it says R18_RUN_FAILED, rerun the same line once (it resumes from pushed rows). If it says R18_FAILED <reason>, report that reason at once and stop.
If your earlier setup did not finish (slice 23 only), first run `sh pipeline/realdash14/runner_setup.sh > /tmp/setup.log 2>&1` (background, wait) and `sh pipeline/realdash14/fcabr_setup.sh | tail -1`.
Rules: never print or read outcome values; never commit or push yourself; no git -f, stash, reset, clean, rm; do not change permissions; if a command is refused send `R18-K BLOCKED <command>` and stop.

## Update 11:40Z: the tool kills a background command at 2 h, so the run needs several 2-hour pieces
The run resumes from the rows already pushed (rows are pushed every 4 windows), so a rerun of the SAME line is safe. When the background command ends:
- if the output contains `R18_RUN_DONE`, send the coordinator ONE line `R18-K run R18_RUN_DONE ...` and stop;
- if it contains no `R18_RUN_DONE` (killed at 2 h, or `R18_RUN_FAILED`), rerun the same line again with timeout 7200000. Do this up to 4 more times without messaging the coordinator; report only when `R18_RUN_DONE` appears, or after the 4th rerun still has no `R18_RUN_DONE`, or immediately on `R18_FAILED <reason>`.

## RERUN (11:50Z): do NOT run `git checkout --detach` again
After the first piece, your working tree is on branch claude/r18-K with the pushed row files modified, so `git checkout --detach 948001a9` refuses and the whole `&&` line stops before it starts (that is why the reruns ended in seconds). The code in your tree is already the kit 948001a9. Rerun with THIS line (K = your slice number; ONE Bash call, run_in_background true, timeout 7200000):

cd /home/user/fc-abr-ml && git merge-base --is-ancestor 948001a9 HEAD && R18_DRAW18_JSON_SHA256=3539befe64f5bbe5236bc8738f7c2f2b35d31ddcc9b5563bc40cec5b43a8ac7d R18_DRAW18_NPZ_SHA256=eca30c088e1182883a6591ba1c617ab079dfa731e120aa0194929c7773081cbb RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r18_run.sh K 40 pipeline/r18/draw > /tmp/r18run_K.out 2>&1; grep -h "R18_" /tmp/r18run_K.out; echo "exit-of-chain=$?"

It resumes from the pushed rows. If the first part (`merge-base`) fails, send the coordinator `R18-K BLOCKED merge-base` and stop. A real run takes up to 2 h; if it was cut by the 2 h cap (no R18_ line) rerun this same line again (at most 3 more times). Report only on R18_RUN_DONE or R18_FAILED.

## REPLAY (14:55Z): re-play the windows the report lists as MISSING (never played / torn logs)
Per slice K the list is pipeline/r18/ops/replay/K.json (window ids, whole windows, all arms). ONE Bash call, run_in_background true, timeout 7200000 (if cut at 2 h, rerun the same line):

cd /home/user/fc-abr-ml && git fetch -q origin claude/r18-kit main && git checkout -q origin/claude/r18-kit -- pipeline/realdash14/r18_run.sh && git show origin/main:pipeline/r18/ops/replay/K.json > /tmp/replay_K.json && R18_BR=r18H R18_TAGX=H R18_REPLAY_LIST=/tmp/replay_K.json R18_DRAW18_JSON_SHA256=3539befe64f5bbe5236bc8738f7c2f2b35d31ddcc9b5563bc40cec5b43a8ac7d R18_DRAW18_NPZ_SHA256=eca30c088e1182883a6591ba1c617ab079dfa731e120aa0194929c7773081cbb RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r18_run.sh K 40 pipeline/r18/draw > /tmp/r18runH_K.out 2>&1; grep -h "R18_" /tmp/r18runH_K.out

Report ONE line `R18-K replay <R18_ lines>` when it prints R18_RUN_DONE (K = your slice number everywhere). The rows go to claude/r18H-K.
