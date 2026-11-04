# Pilot worker brief (development pilot, burned weeks; W1)

You are worker K of N (given in your opening prompt). Do exactly this; do not improvise, do not read or change anything else.
You never edit tracked code. You only run the commands below and push your two result files to your own branch.

1. `git clone https://github.com/lFalcoNl/fc-abr-ml.git /home/user/fc-abr-ml && cd /home/user/fc-abr-ml && git checkout claude/r14-w1`
   (if the repo is already cloned: `git fetch origin claude/r14-w1 && git checkout claude/r14-w1 && git pull`).
2. Setup (about 30-40 min, no lock check, no other step first): `sh pipeline/realdash14/runner_setup.sh > /tmp/setup.log 2>&1`;
   it must end with `RD14 runner setup OK` and the selfcheck must print `DISAGREEMENTS 0`. If it fails, send the last 30 lines of
   /tmp/setup.log to the coordinator session (message) and stop. Never use `pkill -f` or `pgrep -f`.
3. Play (ONE process at a time; run detached and wait with a background wait that wakes you when it ends):
   ```
   cd /home/user/fc-abr-ml/abr_v2
   export RD14_MEDIA=/home/user/r14media PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
   nohup python3 ../realdash14/play14.py --week rp9  --windows step25 --slice K/N --lanes L --tag pilot_rp9_K  --outdir ../realdash14/runs/pilot --push-branch claude/r14-w1-pilot-K > /tmp/p9.log 2>&1
   nohup python3 ../realdash14/play14.py --week rp13 --windows step50 --slice K/N --lanes L --tag pilot_rp13_K --outdir ../realdash14/runs/pilot --push-branch claude/r14-w1-pilot-K > /tmp/p13.log 2>&1
   ```
   (run the second after the first ends; L = number of CPUs (`nproc`), at most 4.) Rerunning the same command resumes (rows are restored from your branch and pushed to it every 4 windows by the script itself, also after a container restart; play14.py re-asserts ip_forward and frees its own leftover server on :8800). After a container restart rerun setup first (`runner_setup.sh`), then the same play command.
   A run is finished when its log ends with `windows, ... s this run`. If a log shows `lane failure` or a Traceback, rerun the same command once; if it fails again report to the coordinator.
4. Push (after each finished run): `git checkout -b claude/r14-w1-pilot-K` (once), `git add -f realdash14/runs/pilot/pilot_*_K.jsonl realdash14/runs/pilot/pilot_*_K.jsonl.logs.jsonl.gz`,
   commit "pilot rows K", `git push -u origin claude/r14-w1-pilot-K`. Nothing else is committed.
5. Message the coordinator one line ("worker K done: <n> windows rp9, <n> rp13, pushed"), then stop.
