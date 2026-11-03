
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
  "id": "operations-1",
  "title": "Usage limit; worker sessions burn the capacity the keepers depend on",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "high",
  "evidence": "resetsAt 1793664000 decodes to 2026-11-03 00:00:00 UTC (re-derived). RP14_WORKER.md:71-85: after a container restart, only the worker session restarts the keeper. from_findings14.py:452 launch_decision(ceiling=12, batch=4), CLI :721-722; the owner's M=50 (49 Haiku workers plus the coordinator) overrides fix item 4 ('10-12 workers'). AMENDMENT_RP13_2.md: RP13 cut to 4900 of 6000 windows (machines 7, 8, 51..59 excluded, 18% fewer windows).",
  "recommendation": "Register a capacity budget for M=50 (turns per worker, model pinned, coordinator cadence) and the action if a usage limit hits mid-run. Set launch_decision to batch 10 and ceiling 50."
 },
 {
  "id": "operations-2",
  "title": "One failed session kills 8 lanes; Failed to fetch; 1200 s hang",
  "kind": "existing",
  "status": "fixed",
  "severity": "low",
  "evidence": "In-lane whole-window retry: realplayer14/play.py:55-86 via from_findings14.py:479-503. harness.py:68 QUIET_S=180; session.py:95-149. pytest test_play14 + test_session14: 12 passed. run_all: test_retry_keeps_lane_alive and test_quiet_watchdog True. Residuals: a dead decider still kills the lane (play.py:70-71) and then the shard (:109, :159). The outer SESSION_TIMEOUT_S=1200 (harness.py:67, :217) still applies if the hang happens before session.py starts. Drafted, not run live.",
  "recommendation": "In the dev pilot, inject a pre-session hang (e.g. a stalled mm-link) to show which limit fires. Fix the side effect described in F-operations-3."
 },
 {
  "id": "operations-3",
  "title": "Segment barrier idles lanes at each segment's tail",
  "kind": "existing",
  "status": "still_true",
  "severity": "low",
  "evidence": "gate_r14.py:462-466 calls play() once per segment; play.py:154-155 joins every lane. M=50: 60 windows / 8 lanes = 8 rounds per segment, 16 per machine instead of 15. python3 -c 'print(120*25/8/60,16*25/60)' -> 6.25, 6.67 h. Idle time: 200 lane-minutes per machine.",
  "recommendation": "Use segments that are a multiple of 8, e.g. 3 x 40 (PUSH_EVERY=2000; (i//5)%50 gives exactly 40 windows per machine per segment), or disclose the cost."
 },
 {
  "id": "operations-4",
  "title": "Browser profiles leak on kill; disk",
  "kind": "existing",
  "status": "fixed",
  "severity": "low",
  "evidence": "session.py:139 puts the profile inside the work dir; SIGTERM handler at session.py:127-129; harness.py:203,222 removes the work dir. keeper_r14.sh:115-129 cleans rp_* older than 180 min; :158-167 refuses below 10 GB. run_all test_profile_cleanup_and_disk True. df -h / here: 15G free (62%). Drafted, not run live.",
  "recommendation": "If the coordinator plays m0, free well over 10 GB on it before launch."
 },
 {
  "id": "operations-5",
  "title": "Committed logs cannot distinguish lane-failure classes",
  "kind": "existing",
  "status": "still_true",
  "severity": "low",
  "evidence": "Rows now carry tries[].class (from_findings14.py:502), but rows are sealed until the final. The committed interruptions line is still class-less: keeper_r14.sh:105 echo 'lane failure', :177. operations_count_interruptions.py:2 hard-codes /home/user/fc-abr/pipeline (ls: No such file); :12 has no p14 glob; :3-11 has no 'restart refused' or 'giving up' class.",
  "recommendation": "The keeper appends class + sid to the line. The counter gets a p14 glob, a repo-relative root and the R14 classes."
 }
]