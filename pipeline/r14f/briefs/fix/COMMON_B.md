# Phase B common brief (read first; every implementer follows it)

Repository: /home/user/fc-abr-ml, branch claude/r14-fable (the Fable R14 re-audit branch). Python 3.13 with torch 2.14.1, numpy 2.5.3,
scipy, pandas, pytest, itu_p1203 installed. 4 CPUs; a planner-ablation dev run (3 workers, nice 19) may be running: never start a
simulation above 40 windows, no training, no browser, nothing CPU-heavy. Keep commands short.

BINDING RULES (any violation invalidates the work):
- Never open the rows of any registered look: pipeline/p13_runs/sealed_rp13/** (final.json summary excepted), any rows.jsonl /
  *.logs.jsonl.gz / rows_final.jsonl / shards/* under pipeline/p11_runs/sealed_rp10, sealed_s11, pipeline/p13_runs/sealed_confirm13,
  sealed_test13, pipeline/p9_runs/sealed9; datasets/puffer/windows6_{rp13,rp10,s11,confirm13,test13}.*; raw Puffer files of 2023-02,
  2023-11, 2023-12, 2024-04, 2024-08. Development data only: rp9 (datasets/puffer/windows6_rp9.*), trainsel (train6 positions 8000-8999,
  datasets/puffer/windows6_train6.npz exists), realplayer11/runs, pipeline/p10_runs, pipeline/p11_runs/t15_rp9, pipeline/r14/results_*.
- Never edit a locked file. Before and after your work run: python3 pipeline/lock_rp10.py check; python3 pipeline/lock_s11.py check;
  python3 pipeline/lock_r13.py check (all must print OK). Locked files include pipeline/common.py, metrics3.py, claim13.py, gate_r13.py,
  specs13.py, r13.py, puffer6.py, abr_v2/src/abr/**, realplayer13/**, realplayer/media/** and more: if a change seems to need one of
  them, do it in the R14 file instead (a wrapper, a subclass, a new module) and say so.
- Never git add/commit/checkout/stash/reset/pull/push. The coordinator commits. Never pkill -f / pgrep -f. Never signal a process you did
  not start. Write only the files your work package names (plus new test files next to them) and scratch files under
  /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/<your package>/.
- No hard-coded absolute checkout paths. Every R14 script resolves the repository from its own location (an ancestor holding
  pipeline/lock_r13.py) or FCABR_REPO. /home/user/fc-abr and /home/user/fc-abr-r14 do not exist here.
- Every change gets a test (pytest or a --self-test) that fails before and passes after. Record every command you ran and its exact
  output in your report file (named in your package) so that pipeline/r14f/TESTS.md can cite it. Never claim a test passed without
  its output. Report failures honestly.
- Protocol constants are DRAFT values (DRAFT = True stays True; nothing is frozen, no lock is written, no look is logged or drawn).

LAYOUT (already moved by the coordinator before you start; check with ls): the R14 runtime files live at their final places:
pipeline/gate_r14.py, pipeline/gate_r14_selftest.py, pipeline/claim14.py, pipeline/lock_r14.py, pipeline/import_graph.py,
pipeline/draw_r14.py, pipeline/from_findings14.py, pipeline/dry_compare_r14.py, pipeline/prereg14_check.py, pipeline/keeper_r14.sh,
pipeline/rp14_machine_setup.sh, pipeline/rp14_final_poller.sh, pipeline/rp14_status.sh, pipeline/rp14_m0_restore.sh, pipeline/rp14_kill.py,
pipeline/RP14_WORKER.md, pipeline/launch_checklist_r14.md, pipeline/PREREG_R14.md (DRAFT), realplayer14/ (repository root).
The audit material and the experiments stay under pipeline/r14/ (exp_*.py, comparator14.py, planner_ablation.py, results_*, notes).

THE OWNER'S R14 BROWSER LAYOUT (2026-11-03, binding for the drafts): M = 50 machines; the coordinator plays machine 0 itself and 49
Haiku worker sessions play K = 1..49; 120 windows per machine in 2 segments of 60 (PUSH_EVERY = 3000); owner(i) = (i // 5) % 50 so
every machine plays all 5 ML seeds (24 windows per machine-seed cell, 12 per segment); 8 lanes; the coordinator runs nothing
CPU-heavy while it plays and keeps a run_in_background wait armed; all other sessions are archived before launch; workers are
created in batches of 10 and any session still pending or classifier-blocked after 15 minutes is archived and recreated; peer
messages are only one-line status (the opening prompt must hold the whole brief); each worker is archived as it finishes.

THE AUDIT: pipeline/r14f/findings_index.md (final statuses), pipeline/r14f/json/find_<area>.json and verdict_*.json (evidence and the
verifiers' corrections), pipeline/r14f/reaudit_<area>.md (full notes). Read the ones your package cites before you change code.
RP13 (registered, never touched) FAILED 58/60 on 4900 windows: p1203 vs BBA (+0.0032, p 0.209) and stall_count vs RobustMPC
(+0.0033 against the ML, p 0.074). Dev evidence D1: pipeline/r14/results_from_findings/full/score.txt.
