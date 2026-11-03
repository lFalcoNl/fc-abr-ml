# RP13 worker instructions (worker K of 60; PREREG_R13.md section 5 as amended by AMENDMENT_RP13_1.md)

You are worker K (K = 0..59) of the R13 real-browser test. The coordinating session ("machine 0" in PREREG_R13) plays
no windows itself (Amendment RP13-1); it only runs the final poller. Worker K = 0 is an ordinary worker. Work autonomously, report only failures you cannot fix, and never inspect rows.

1. **Repository.** `git clone` lfalconl/fc-abr-ml, `git checkout main`, `git pull`. Work on `main`.
2. **Setup** (45-60 minutes, idempotent): `sh pipeline/rp13_machine_setup.sh` from the repository root. It must end with
   `RP13 machine setup OK`. If a lock check fails, stop and tell machine 0; do not edit any file.
3. **Start** your keeper, detached:
   `setsid nohup sh pipeline/rp13_machine_keeper.sh K > /dev/null 2>&1 < /dev/null &`.
   It runs `gate_r13.py shard --machine K --lanes 8`, which builds the drawn week (about an hour the first time), plays
   windows i with i mod 60 = K (100) in two segments of 50 (ending at 3000 and 6000 windows), and pushes `p13_runs/sealed_rp13/shards/mK.*` after each
   segment. It restarts the shard after a stop, a lane failure or 45 minutes without a new window.
4. **Keep the session alive** with background waits (e.g. a `run_in_background` loop that sleeps until
   `p13_runs/rp13_ops/mK/interruptions.log` says `finished` or `stopped`, with a long timeout, re-armed when it ends).
5. **After a container restart**: `cd` to the repository, `git pull`, and start the keeper again (step 3). The gate
   first gets back the rows it already pushed; windows in flight replay.
6. **A machine lost for good** is taken over by a new session under the same number K: steps 1-3.
7. **Coordinating session only** (no worker does this): start `setsid nohup sh pipeline/rp13_final_poller.sh > /dev/null 2>&1 < /dev/null &`. It
   runs `gate_r13.py final` every 20 minutes and scores the one analysis when all 6000 windows are pushed.

Never: run anything else on the machine while it plays (CPU load distorts the player), edit a locked file
(`python pipeline/lock_r13.py check` must stay OK), open or read the rows, rerun the analysis, use `pkill -f` or
`pgrep -f` (use `python3 pipeline/rp13_kill.py`), or change which windows a machine plays.
