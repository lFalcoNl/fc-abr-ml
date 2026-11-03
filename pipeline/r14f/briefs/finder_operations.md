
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

YOUR AREA: operations (Opus findings operations-1..7; its section in pipeline/AUDIT_R14.md, its draft pipeline/r14/audit_operations.md,
its verifier notes pipeline/r14/verify_operations_{refute,reproduce}.md).
FOCUS: Operations: the usage limit (5-hour, weekly), lane failures (one failed session kills 8 lanes; Failed to fetch; 1200 s hang), browser profile leaks and disk, logs (per-window metrics on stdout / gate_run.log), restart checks (Chromium sha, mahimahi, rp user), the worker classifier blocks (peer messages blocked by the auto-mode classifier; opening prompt must contain everything), the coordinator-reclaim issue (DECISIONS.md 2026-11-03 06:27Z: container reclaimed while idle; keep a run_in_background wait), and the owner's M=50 layout: check pipeline/r14/gate_r14.py constants (MACHINES, PUSH_EVERY, owner), gate_r14_selftest.py, RP14_WORKER.md, launch_checklist_r14.md (does it still list final_poller.log?), rp14_m0_restore.sh (does it restart a keeper for machine 0 with the Chromium/mahimahi/rp-user checks?), keeper_r14.sh (does the worker wait only on new log lines? setup before any lock check?), operations_count_interruptions.py (p14 glob?), realplayer14 failure class on interruptions lines. Count what is missing for the M=50 plan.

TASK.
1. For EVERY existing Opus finding of your area (including the refuted ones), decide exactly one status with fresh
   evidence from the current tree: still_true (the problem is there and unaddressed), fixed (a committed file on this branch
   addresses it; name it and check it does), refuted (the finding is wrong or overstated; say why), needs_registration (true,
   and the remedy is a PREREG_R14 text / protocol decision rather than code). Re-derive at least one number or command per
   finding yourself; do not copy the Opus text. Re-rate severity for R14 (what it means for the next registered test, not for
   RP13's record).
2. Hunt for NEW findings in your area that the Opus audit missed (read the actual code and the drafted R14 tooling, not only
   the audit prose). Each new finding needs the same evidence standard.
3. Write your full note to /home/user/fc-abr-ml/pipeline/r14f/reaudit_operations.md (markdown: header with date 2026-11-03 and
   the commands you ran; one subsection per finding with status, severity, evidence, recommendation; a "not verified" list; a
   "decision proposals for PREREG_R14" list). That file is the only file you may write (plus scratch files under
   /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/operations/).
4. Return the structured result (findings list with the same content as the note, compact evidence strings).
Be concrete and terse in evidence: one command + its output beats a paragraph. Severity: high = can make R14 unregistrable,
invalid, or lose the claim; medium = changes the protocol or claim wording; low = hygiene/disclosure.