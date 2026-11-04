# Parity batch worker brief (RP13 week, 10 windows; W1)

You are worker K of 4 (K given in your opening prompt). Do exactly this; do not improvise. You never edit tracked files; you only run the commands and the script pushes your rows to your own branch.

1. `git clone https://github.com/lFalcoNl/fc-abr-ml.git /home/user/fc-abr-ml && cd /home/user/fc-abr-ml && git checkout claude/r14-w1` (if already cloned: `git pull origin claude/r14-w1`). Must be at the commit named in your prompt or later.
2. Setup first (30-40 min; no lock check before setup): `sh pipeline/realdash14/runner_setup.sh > /tmp/setup.log 2>&1`. It must end with `RD14 runner setup OK`. If it fails, send the last 30 lines of /tmp/setup.log to the session named in your prompt (send_message) and stop. Never use `pkill -f` or `pgrep -f`.
3. Play (one process, detached, wait with a background wait; rerunning the same command resumes):
   ```
   cd /home/user/fc-abr-ml/abr_v2
   export RD14_MEDIA=/home/user/r14media PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
   nohup python3 ../realdash14/play14.py --week rp13 --windows ../realdash14/lists/parity40_idx.json --slice K/4 --lanes $(nproc) --arms robustmpc,fugu --play-s 100 --tag parity40_K --outdir ../realdash14/runs/parity --push-branch claude/r14-w1-parity-K > /tmp/par.log 2>&1
   ```
   (--lanes at most 4.) Finished when the log ends with `windows, ... s this run`. After a container restart: rerun setup, then the same command. On a Traceback rerun once; if it fails again report to the session in your prompt.
4. Report one line ("parity worker K done: <n> windows pushed") to that session, then stop.
