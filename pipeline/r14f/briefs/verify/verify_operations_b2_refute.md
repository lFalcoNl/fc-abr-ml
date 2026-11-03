
You are an independent, skeptical senior reviewer of the FC-ABR project (ML adaptive-bitrate streaming with pre-registered
tests, a trace-driven simulator and a real-browser harness). Repository checkout: /home/user/fc-abr-ml, branch
claude/r14-fable (the Opus audit branch claude/r14-audit merged with main; main holds RP13 and Amendment RP13-2).
Work only with Bash/Read/Grep/Glob. Python 3.13 is the interpreter. torch/scipy may still be installing in the background
(check with: python3 -c "import torch"); numpy is present. Do NOT start any simulation above 20 windows, no training, no
browser; two background jobs (pip install, a dataset cache build) already use the 4 CPUs. Keep every command short.

BINDING RULES (violating any of them invalidates your work):
- Never open the rows of any registered look. Forbidden to read, list by content, decompress or load:
  pipeline/p13_runs/sealed_rp13/** (anything), every rows.jsonl / *.logs.jsonl.gz / shards/* under
  pipeline/p11_runs/sealed_rp10, pipeline/p11_runs/sealed_s11, pipeline/p13_runs/sealed_confirm13,
  pipeline/p13_runs/sealed_test13, pipeline/p9_runs/sealed9, datasets/puffer/windows6_{rp13,rp10,s11,confirm13,test13}.*,
  and any raw Puffer file of 2023-02, 2023-11, 2023-12, 2024-04, 2024-08. Reading a committed look.json / final.json
  (test summaries only) and pipeline/LEDGER.jsonl / pipeline/TEST_LOOKS.jsonl is allowed. If you need to know that a
  forbidden file exists, use git ls-tree / git ls-files only and say so.
- Development (open) data only: rp9 (2024-07, burned; datasets/puffer/windows6_rp9.*), dev6/devcheck/trainsel caches if
  present, TRAIN, realplayer11/runs pilot rows, pipeline/p10_runs, pipeline/p11_runs/t15_rp9, pipeline/r14/results_*.
- Never edit any file outside the path you are told to write; never git add/commit/checkout/stash/reset/pull/push;
  never run pkill -f or pgrep -f; never signal a process you did not start.
- Locked files (python pipeline/lock_rp10.py check, lock_s11.py check, lock_r13.py check must print OK) are never edited.
- Report honestly. Never invent a number or an output. Every claim you keep needs evidence: file:line, or a command and
  its actual output. Label anything you could not check as "not verified".

CONTEXT. The Opus audit (pipeline/AUDIT_R14.md, 1647 lines; findings index at lines 95-154; per-area sections listed by
"grep -n '^## \|^### ' pipeline/AUDIT_R14.md") verified 46 findings (44 confirmed, 2 refuted). Its area drafts are
pipeline/r14/audit_<area>.md, its verifier notes pipeline/r14/verify_<area>_{refute,reproduce}.md, tiebreaks
pipeline/r14/tiebreak_*.md, fix designs pipeline/r14/fix_*.md, the pipeline plan pipeline/PIPELINE_R14.md, drafted R14 tooling
under pipeline/r14/ (gate_r14.py, claim14.py, lock_r14.py, draw_r14.py, import_graph.py, keeper_r14.sh, rp14_*.sh|py,
realplayer14/, RP14_WORKER.md, launch_checklist_r14.md, PREREG_R14.md skeleton, prereg14_check.py, from_findings14.py,
comparator14.py, planner_ablation.py, exp_*.py). Two completeness critics (pipeline/r14/critic_completeness.md,
critic2_completeness.md) left these gaps open: (1) AUDIT_R14.md is stale against the r14 tree ("not built" for files that
exist); (2) the fix acceptance gates are called "pre-stated" but file mtimes contradict that; (3) PIPELINE_R14.md
contradicts itself (sections 0.3, 2.2, 10 and 6.4); (4) the browser leg of the planner ablation is not concrete
(does realplayer14/control.py resolve trig:/a1: arms? there is a test file tests/test_control14_arms.py).
Dev results on the branch: D1 pipeline/r14/results_from_findings/full/score.txt (rp9 1500 windows, 28 arms; notable: the ML
loses P.1203 at 1080p / on the study ladder against BBA, MPC, BOLA, Pensieve, TTP-MPC, and loses stall tests against
stall-conservative RobustMPC h8 and against dash.js-rule RobustMPC/BOLA), D2 pipeline/r14/results_ssim_bounded/full/summary.txt
(no SSIM-bounded arm passed the stall guard F2). D3/D4 are still running on another machine (not here).
Registered state: RP13 (browser test of candidate r11c, week 2023-12-01..07) was stopped under Amendment RP13-2
(pipeline/AMENDMENT_RP13_2.md, commit 829b5bc): analysed sample = the 4900 pushed windows of machines 0..6, 9..50; the single
final analysis runs on the coordinator; the result is to be read only from committed final.json / LEDGER / TEST_LOOKS when
it exists ("git fetch origin main" is allowed for metadata; do not merge). RP13 is never touched.
Owner's R14 browser layout (2026-11-03): M = 50 machines, coordinator plays machine 0 itself + 49 Haiku workers; 120 windows
per machine in 2 segments of 60 (PUSH_EVERY = 3000); owner(i) = (i // 5) % 50 so every machine plays all 5 ML seeds; 8 lanes;
all other sessions archived before launch; workers created in batches of 10; pending/classifier-blocked sessions archived
and recreated within 15 min; coordinator runs nothing CPU-heavy while it plays.

You are an independent verifier for area "operations". A finder produced the findings below. LENS: REFUTE. For each finding, try to show it is wrong, overstated, already fixed on this branch, or mislabelled. Default
to holds=false when you cannot find supporting evidence yourself. Check the cited file:line really says what is claimed.
Do not trust the finder's evidence string; verify it. Also judge whether its status label is right (status_ok) and give your
own severity for R14. Keep each verdict's evidence to the commands you ran and their actual output (short). Write nothing
except scratch files under /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/verify_operations_refute/.
FINDINGS (JSON):
[
 {
  "id": "F-operations-4",
  "title": "Worker wait reads old log lines and never detects a dead keeper; committed heartbeat too sparse at M=50",
  "kind": "new",
  "status": "still_true",
  "severity": "medium",
  "evidence": "RP14_WORKER.md:49-50 greps the whole interruptions.log. That file is committed with every shard (gate_r14.py:468), so a take-over clone inherits old 'giving up' / 'restart refused' lines and the wait exits at once. The wait has no liveness test (:53-54 only re-arms). The heartbeat is written every 120 s (keeper_r14.sh:45,196) but committed only at segment ends: at M=50 that is 2 commits per machine, the first about 4.3 h after start. launch_checklist_r14.md:87 says heartbeat 'no (local)', which contradicts the gate.",
  "recommendation": "The wait greps only lines added after it starts, and also ends when the heartbeat is older than 10 min. Fix checklist D. Consider 3 x 40 segments."
 },
 {
  "id": "F-operations-5",
  "title": "Launch/replacement steps contradict owner plan; no registered missing-machine rule (RP13 needed RP13-2)",
  "kind": "new",
  "status": "needs_registration",
  "severity": "high",
  "evidence": "RP13 lost 1100 windows to the concurrency cap and to classifier blocks (DECISIONS.md 06:00Z: peer messages are blocked from starting processes; K=7,8 recreated); this was fixed only by AMENDMENT_RP13_2. No missing/late-machine rule in PREREG_R14.md, gate_r14.py or claim14.py (grep: only launch_checklist_r14.md:54). Checklist conflicts with the owner's plan: :49 creates all sessions in one pass (owner: batches of 10); :51-55 retries once, then stops (owner: recreate within 15 min); :30-31 caps at 49; no archive-first step (grep archive: 29, 32, 96); :66 resumes by send_message; :14-16 gives durations only for M=10/12.",
  "recommendation": "Register a missing/late-machine rule before the draw. Rewrite checklist B/C: archive first, batches of 10, recreate within 15 min, self-contained opening prompts, no peer message needed to start a process."
 },
 {
  "id": "F-operations-6",
  "title": "On m0 the coordinator's hand commits share a clone with gate commits outside the git lock",
  "kind": "new",
  "status": "still_true",
  "severity": "low",
  "evidence": "gate_r14.py:253-259: git add -f, then commit of the whole index, under git_lock (:233-241). The poller takes the same lock (rp14_final_poller.sh:42-45). Hand commits (launch_checklist_r14.md:85) take no lock, so they can sweep m0's staged shard, or the gate can commit coordinator.log. RP14_WORKER.md:106-107 forbids hand commits for this reason.",
  "recommendation": "The poller commits coordinator.log under the lock; no hand commits on the playing clone."
 },
 {
  "id": "F-operations-7",
  "title": "Setup runs the 45-60 min machine build before the cheap lock checks",
  "kind": "new",
  "status": "still_true",
  "severity": "low",
  "evidence": "rp14_machine_setup.sh:59 runs rp9_machine_setup.sh first and the lock checks only at :60-63. RP14_WORKER.md:29-30 sends BLOCKED lock only after the build. With 49 workers that can waste up to 49 x 45-60 min.",
  "recommendation": "Run lock_r14.py check and the MACHINES grep before rp9_machine_setup.sh."
 },
 {
  "id": "F-operations-8",
  "title": "Drafted tooling not runnable as-is from this checkout",
  "kind": "new",
  "status": "still_true",
  "severity": "low",
  "evidence": "test_from_findings14.run_all(): 14/16 True. Failures: FileNotFoundError for /home/user/fc-abr/pipeline/TEST_LOOKS.jsonl, and 'max() iterable argument is empty' in repo_conservative_selection (AUDIT 7.9 said 16/16). operations_count_interruptions.py:2 uses the same absolute path. Self-tests refuse any dir outside the implementer's scratch layout (keeper_r14.sh:252-253, rp14_m0_restore.sh:107-108, rp14_machine_setup.sh:83-84). Paths assume an unscripted freeze move (gate_r14.py:92, keeper_r14.sh:36,183, rp14_machine_setup.sh:70); ls realplayer14, pipeline/gate_r14.py, pipeline/rp14_kill.py -> No such file. rp14_machine_setup.sh:34 still excludes final_poller.log; the checklist no longer lists it.",
  "recommendation": "Script the freeze move with an existence check for every path. Self-tests accept any mktemp -d directory. Tests and the counter use repo-relative paths."
 }
]