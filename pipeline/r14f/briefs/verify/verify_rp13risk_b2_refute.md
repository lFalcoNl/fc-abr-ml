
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

You are an independent verifier for area "rp13risk". A finder produced the findings below. LENS: REFUTE. For each finding, try to show it is wrong, overstated, already fixed on this branch, or mislabelled. Default
to holds=false when you cannot find supporting evidence yourself. Check the cited file:line really says what is claimed.
Do not trust the finder's evidence string; verify it. Also judge whether its status label is right (status_ok) and give your
own severity for R14. Keep each verdict's evidence to the commands you ran and their actual output (short). Write nothing
except scratch files under /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/verify_rp13risk_refute/.
FINDINGS (JSON):
[
 {
  "id": "F-rp13risk-5",
  "title": "gate_r14 constants and PREREG/worker docs contradict the owner's M=50 layout",
  "kind": "new",
  "status": "still_true",
  "severity": "high",
  "evidence": "gate_r14.py:83 MACHINES=12, :93 SEGMENT=50, :124-127; protocol_problems(50,3000,6000) -> ['MACHINES 50 does not divide 120: ...','PUSH_EVERY 3000 != 50 x MACHINES (2500): ...']; with 2500 -> 'RP_WINDOWS 6000 is not a multiple of PUSH_EVERY 2500'. PREREG_R14.md:28,100, RP14_WORKER.md:15, launch_checklist_r14.md:37, PIPELINE_R14.md:43,331: coordinator plays nothing (owner: coordinator plays machine 0). owner14 at M=50: every machine 5 seeds, every (machine,seed) cell 24 windows; RP13's i%60 with seed i%5 tied each machine to one seed (gate_r13.py:252-253,279), causing RP13-2's 1100/900 imbalance.",
  "recommendation": "Amend the constants check (SEGMENT 60 or derived) and the four documents for coordinator-plays-machine-0 before the lock; add the coordinator no-CPU-heavy rule."
 },
 {
  "id": "F-rp13risk-6",
  "title": "Session-capacity edge: M=50 equals RP13's observed concurrency",
  "kind": "new",
  "status": "needs_registration",
  "severity": "medium",
  "evidence": "LEDGER.jsonl:398 R13-ops-1: 11 of 60 workers (K=49..59) never started (platform concurrency) while K=0..48 + coordinator ran (50 sessions); RP13-2 then cut the look to 4900 ad hoc. R14 = coordinator + 49 workers = 50; D3/D4 runner sessions still live elsewhere.",
  "recommendation": "Pre-register a lost/never-started machine rule (take-over first, whole-machine exclusion only, minimum analysed n); archive all other sessions including D3/D4 runners and confirm 49 workers running before the first window."
 },
 {
  "id": "F-rp13risk-7",
  "title": "rp13risk scripts and pilot14 not reproducible from this checkout",
  "kind": "new",
  "status": "still_true",
  "severity": "low",
  "evidence": "hard-coded paths per script: gap_v5 4, risk 3, pilots 2, rp9_gap 1 (/home/user/fc-abr/, /home/user/fc-abr-r14/); ls -d /home/user/fc-abr -> not found; pipeline/p11_runs/t15_rp9/rp9.jsonl tracked but missing from working tree; pilot14.py:22 ROOT default /home/user/fc-abr. After rewrite + git show all four outputs byte-identical.",
  "recommendation": "Repo-relative paths in R14 analysis/pilot scripts; restore rp9.jsonl in the checkout."
 }
]