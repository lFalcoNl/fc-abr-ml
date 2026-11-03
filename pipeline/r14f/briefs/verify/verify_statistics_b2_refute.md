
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

You are an independent verifier for area "statistics". A finder produced the findings below. LENS: REFUTE. For each finding, try to show it is wrong, overstated, already fixed on this branch, or mislabelled. Default
to holds=false when you cannot find supporting evidence yourself. Check the cited file:line really says what is claimed.
Do not trust the finder's evidence string; verify it. Also judge whether its status label is right (status_ok) and give your
own severity for R14. Keep each verdict's evidence to the commands you ran and their actual output (short). Write nothing
except scratch files under /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/verify_statistics_refute/.
FINDINGS (JSON):
[
 {
  "id": "F-statistics-3",
  "title": "D11 worst-case sensitivity is degenerate",
  "kind": "new",
  "status": "still_true",
  "severity": "low",
  "evidence": "failure_row (from_findings14.py:437-446) rebuffer=longest=1200 s, qoe_lin 0.2-16*1200/49; impute_ml_worst on 600 synthetic rows -> rebuffer 1200.0, qoe -391.637; ML mean shift per failed window at n 6000: rebuffer +0.1999 s, QoE -0.0669, vs RP10 browser margin +0.0348 s (look2.json): one failure flips every rebuffer/longest-stall sensitivity test. 1200 s exceeds the 240-s window (puffer.py:29).",
  "recommendation": "Use a tipping-point report (number of ML-worst imputations that flips each test) or impute the ML's worst played value."
 },
 {
  "id": "F-statistics-4",
  "title": "Excluding a failed window from all slots favours the failing slot",
  "kind": "new",
  "status": "needs_registration",
  "severity": "medium",
  "evidence": "claim14.py:101-107, PREREG D11 default (line 30): failed window leaves every slot. Replays are deterministic (same trace, lane, order; from_findings14.py:479-484), so policy-induced failures (init_fetch/timeout/no_result, :467-470) recur and remove that policy's worst windows. Quiet watchdog not outcome-driven (session.py:5-7, 5-s ping); hard 1200-s timeout and fetch errors can be. Failed row keeps no per-attempt slot (play.py:72-73).",
  "recommendation": "Register per-attempt slot logging, a failure-by-slot disclosure table, and a rule that ML-slot-concentrated failures (> its share and >=3) put the tipping-point result next to the decision; keep MAX_EXCLUDED small."
 },
 {
  "id": "F-statistics-5",
  "title": "D3/D7 defaults make the registered R14 claim fail on development evidence",
  "kind": "new",
  "status": "needs_registration",
  "severity": "high",
  "evidence": "D1 score.txt (rp9 1500, sim): with D7 input ML loses p1203_1080 vs a1_bba -0.066 p1.000, a1_bola -0.015 p1.000, a1_pensieve -0.013 p0.965, a1_mpc -0.004 p0.783, a1_ttp_mpc -0.017 p1.000, cons_robustmpc_h8 -0.027 p1.000, cons_mpc_h8 -0.019 p1.000; registered R13 input wins vs BBA (4.2461 vs 4.2075). D3 'beats both': cons_robustmpc_h8 rebuffer +0.011 p0.051, stall_count p0.260, stalled p0.243 for the 5-seed mean, and per-seed IU units tie: stall_count cons 0.0167 = ml_s0 = ml_s3; stalled cons 0.0113 = ml_s3 -> superiority p~0.5, confirm14 fails near-certainly. Browser not verified.",
  "recommendation": "Before the lock, choose the claim structure with D1 on the table: R13 P.1203 input primary + D7 input secondary, or D7 P.1203 as NI/secondary; stall-conservative settings as Pareto/descriptive, not superiority; state in PREREG that the choice followed D1."
 },
 {
  "id": "F-statistics-6",
  "title": "Power of the single 6000-window look and the 3-look chain",
  "kind": "new",
  "status": "needs_registration",
  "severity": "medium",
  "evidence": "Plug-in power from D1 p (SE scaled sqrt(1500/n)) at 4900/6000/12000: dj_robustmpc rebuffer 0.48/0.55/0.80, stall_count 0.75/0.82/0.98, longest 0.40/0.45/0.70, stalled 0.58/0.66/0.89; dj_bola rebuffer 0.33/0.38/0.60; cons_robustmpc_h8 rebuffer 0.91/0.95/1.00, stall_count 0.31/0.36/0.57; cons_bola_bt12 stalled 0.68/0.76/0.95. Joint vs dj_robustmpc between ~0.13 (product) and 0.45 (min). IU chain confirm14->test14->rp14 multiplies (3 x 0.8 = 0.51). Lost tests have power ~0 at any n.",
  "recommendation": "PREREG power table per primary test from dev rows; keep dash.js-rule arms secondary at 6000 (D4 default); if a near-tie comparator must be primary, 12000 windows or a narrower primary family."
 },
 {
  "id": "F-statistics-7",
  "title": "RP13-2 reweights the ML-slot estimand; per-seed browser numbers stay machine-confounded",
  "kind": "new",
  "status": "needs_registration",
  "severity": "low",
  "evidence": "Index rule reproduces n 4900, seeds 1100/1000/900/900/1000, machines per seed 11/10/9/9/10 (AMENDMENT_RP13_2.md:16; claim13.py:34). Weights .2245/.2041/.1837/.1837/.2041 (half-L1 0.0327). Estimand shift with D1 seed means as proxy: rebuffer +9.1e-05 (bound 2.3e-4), stall_count +4.6e-05, p1203 -6.9e-05: negligible. SE x1.107. Machine x policy interaction aliased with seed.",
  "recommendation": "Report realised seed weights and machine confounding of per-seed browser numbers; word the claim as 'a uniform mixture of 5 trained seeds'."
 }
]