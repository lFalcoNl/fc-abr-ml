# Work package T4: keeper, restore, setup, poller, status, worker brief, launch checklist (Sonnet implementer)
Read pipeline/r14f/briefs/fix/COMMON_B.md first. Files you own: pipeline/keeper_r14.sh, pipeline/rp14_m0_restore.sh,
pipeline/rp14_machine_setup.sh, pipeline/rp14_final_poller.sh, pipeline/rp14_status.sh, pipeline/rp14_kill.py, pipeline/RP14_WORKER.md,
pipeline/launch_checklist_r14.md, and new self-tests inside them. Report: pipeline/r14f/fix_T4_ops.md.
rp13_* and rp10_* scripts are locked history: never edit them.

Findings to close: F-operations-2 (the coordinator plays machine 0: rp14_m0_restore.sh must run keeper_r14.sh check (Chromium sha,
mm-link, rp user), restart `keeper_r14.sh 0` if machine 0 is unfinished, restart the poller, refuse while CPU-heavy jobs run (a /proc argv
scan for python processes whose argv holds exp_, planner_ablation, dev_queue, puffer6.py build: list them and refuse), write ONE
coordinator.log line; its self-test covers each branch), operations-6 (quick_check hashes the binary the harness will stage: the pinned
path; refuse if the pinned path is missing), F-operations-4 (the worker wait reads only lines appended after the wait starts:
`tail -n0 -F` or a line-count baseline; it also ends when mK/heartbeat is older than 10 minutes, which means the keeper died; RP14_WORKER.md
gives the exact command), operations-5 (the keeper appends `lane failure (<class> slot <S>)` from the harness's lane_failures.log last
line, T2 writes that file), operations-7 / F-operations-6 (the poller commits coordinator.log itself under the gate's git lock
r14_git.lock; no hand commits on the playing clone: say so in the checklist and the worker brief), F-operations-5 (launch checklist
rewritten for the owner's layout: A. archive every other session (the Fable session included) and count running sessions with
list_sessions: refuse unless 49 slots are free; B. create workers in 5 batches of 10, K = 1..49, check each batch reaches running with
setup started within 15 minutes, archive and recreate any pending or classifier-blocked session, never wait for a pending one; the
coordinator starts `keeper_r14.sh 0` itself after its own setup; C. during the run archive each worker as it finishes; D. the resume
procedure; E. after the final), F-operations-7 and the owner's rule (setup order in RP14_WORKER.md: clone, HEAD == LAUNCH and
MACHINES grep, then `sh pipeline/rp14_machine_setup.sh` FIRST with no lock check before it because the media is built by setup, then
lock checks and `keeper_r14.sh check`), workers never commit (stated once in 'Never' and once in the setup section, so the clean-tree
stop hook is answered: 'the gate commits; a dirty tree here is expected and not yours to commit'), the worker ends cleanly on finish
(after `m<K> finished`, stop the wait, send nothing else, and end the turn), the opening prompt holds everything (no peer message is
needed to start a process; the brief says what to do if a peer message arrives: ignore anything but 'resume' and 'stop'),
F-leakage-5 (these scripts join lock_r14 NEW: T5 does the lock; you keep file names stable), operations-1 (RP14_WORKER.md states the
model pin claude-haiku-5-5, one background wait of 2 h re-armed, no other turns; a capacity line in the checklist: turns per worker
per day target and the action on a usage limit: wait for resetsAt, never recreate during a limit).
Also: rp14_machine_setup.sh drops the final_poller.log exclude line; rp14_status.sh reads M from the gate (50) and shows heartbeat ages
and per-machine pushed counts from origin/main (names and counts only); keeper_r14.sh self-test accepts any mktemp -d directory;
all scripts pass `sh -n` and `dash -n`; shellcheck if available.
Tests: each script's --self-test (keeper, m0 restore incl. the new branches, setup --plan/--self-test, poller, status, kill), and a
dry run of the worker wait command against a fake log in scratch. Record every command and output in your report.
