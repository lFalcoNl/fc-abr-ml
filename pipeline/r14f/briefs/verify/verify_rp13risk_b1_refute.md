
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
  "id": "rp13risk-6",
  "title": "'Simulator on the same windows' was physics v4",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "low",
  "evidence": "ML stalled share v4 0.0037, v5 0.0083, real 0.0090 (re-run). realplayer14/play.py:10,34 label v5; PREREG_R14.md:124 physics label only inside a [[...]] placeholder.",
  "recommendation": "Fill PREREG_R14 limits text; label each simulator column with its physics."
 },
 {
  "id": "F-rp13risk-1",
  "title": "D7's proposed P.1203 input (1080p, study ladder, audio 5.0) makes the ML lose P.1203 to BBA already in the simulator",
  "kind": "new",
  "status": "needs_registration",
  "severity": "high",
  "evidence": "from_findings14.py:362 p1203_14 = D7's recommended input (PREREG_R14.md:26). D1 score.txt:34 'vs a1_bba lost 2 of 12: p1203_14 -0.076 p1.000, p1203_1080 -0.066 p1.000'; also bola -0.021 p1.000, pensieve -0.023 p0.999, cons_robustmpc_h8 -0.037 p1.000. With browser shift -0.035+-0.020 closed-form P about 0.0000; registered 4K input on an RP9-like week: mu 0.0036 -> P 0.43.",
  "recommendation": "Decide D7 jointly with the test form before any R14 draw: keep registered input as primary (study-ladder as disclosed secondary) or register P.1203 vs BBA/others as NI with a stated margin, citing D1."
 },
 {
  "id": "F-rp13risk-2",
  "title": "Browser P.1203-vs-BBA risk is not a power problem; RP13-2's 4900 and seed imbalance change little",
  "kind": "new",
  "status": "needs_registration",
  "severity": "high",
  "evidence": "closed form (tau 0.0179, se_shift 0.020): n 4900 0.626, 6000 0.639, 9000 0.661, 12000 0.674, infinite 0.752; margin 0.045 needed for P>=0.9; NI 0.02 -> 0.862, 0.05 -> 0.986. RP13-2 seed counts {0:1100,1:1000,4:1000,2:900,3:900}; seed-weighted test13 margins bba p1203 0.0532 vs 0.0533, ssim -0.1454 vs -0.1455, rmpc stall_count 0.0126 vs 0.0126. All-60 product about 0.314 -> about 0.30 (scaled, not rerun).",
  "recommendation": "6000 windows at M=50 does not make this test robust; only a larger true browser margin or a different registered test form does. State pre-run P(pass) per thin test in PREREG_R14."
 },
 {
  "id": "F-rp13risk-3",
  "title": "R14 browser harness and gate compute only the registered P.1203 input",
  "kind": "new",
  "status": "still_true",
  "severity": "medium",
  "evidence": "realplayer14/play.py:43-48 _real_metrics = p4.metrics4 + session_ssim; _sim_metrics = r13.play_one (r13.py:115 key 'p1203' only); grep p1203 realplayer14/*.py gate_r14.py -> no hits; claim14.py:48 scores 'p1203'. p1203_input14/p1203_variants used only by dev scripts.",
  "recommendation": "Wire the D7-chosen input into realplayer14 real/sim rows, gate_r14 sim looks and claim14 under one key with a self-test before the lock."
 },
 {
  "id": "F-rp13risk-4",
  "title": "No drafted pilot measures the R14 pool in the R14 harness; ablation pilot is outcome-selected and lacks BBA/Fugu",
  "kind": "new",
  "status": "still_true",
  "severity": "high",
  "evidence": "realplayer13/pilot13.py:42 slots fugu,bba,mpc,robustmpc,bola,pensieve_puffer (no TTP-MPC, R13 harness). realplayer14/pilot14.py:38-44 slots ml,a1,ttpt,ttpa,rmpct,rmpc only; 160 of 238 windows from realplayer11/pilot11.py:31-33 (r10b real abandons > sim abandons). PIPELINE_R14.md:88 realplayer14 never run in a real browser. control.py resolves trig:/a1: arms: pytest test_control14_arms.py -> 20 passed; trig:bba|fugu supported (control.py:149) but unused. AUDIT 5.1 acceptance (ML-minus-BBA browser shift within 0.02 on a committed pilot) not evaluable with any R14 tool.",
  "recommendation": "Before freeze: one committed full-pool pilot (R14 pool incl. TTP-MPC, BBA, Fugu) in realplayer14 on unselected RP9 windows (step5, 600); report ablation contrasts on the 160 selected and 78 ordinary windows separately or reweighted."
 }
]