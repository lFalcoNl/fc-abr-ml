# sw15 browser pre-check worker brief (RP13 week, burned; W1)

You are worker K of 14 (K in your prompt). Do exactly this; do not improvise; never edit tracked files; the script pushes your rows to your own branch.

1. `git clone https://github.com/lFalcoNl/fc-abr-ml.git /home/user/fc-abr-ml && cd /home/user/fc-abr-ml && git checkout claude/r14-w1` (or `git pull origin claude/r14-w1`); you must be at the commit named in your prompt or later.
2. Setup (30-40 min; no lock check before setup): `sh pipeline/realdash14/runner_setup.sh > /tmp/setup.log 2>&1`. Must end with `RD14 runner setup OK`. If it fails twice, send the last 30 lines to the session in your prompt and stop. Never `pkill -f` / `pgrep -f`.
3. Play (one process, detached; wait with a background wait; rerun the same command to resume, also after a container restart: rerun setup first):
   ```
   cd /home/user/fc-abr-ml/abr_v2
   export RD14_MEDIA=/home/user/r14media PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
   nohup python3 ../realdash14/play14.py --week rp13 --windows ../realdash14/lists/precheck240_idx.json --slice K/14 --lanes $(nproc) --play-s 100 --tag precheck_K --outdir ../realdash14/runs/precheck --push-branch claude/r14-w1-precheck-K > /tmp/pre.log 2>&1
   ```
   (--lanes at most 4.) Done when the log ends with `windows, ... s this run`. On a Traceback rerun once; if it fails again report.
4. Report one line ("precheck worker K done: <n> windows") to the session in your prompt and stop.
