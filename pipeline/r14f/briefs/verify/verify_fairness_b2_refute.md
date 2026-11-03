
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

You are an independent verifier for area "fairness". A finder produced the findings below. LENS: REFUTE. For each finding, try to show it is wrong, overstated, already fixed on this branch, or mislabelled. Default
to holds=false when you cannot find supporting evidence yourself. Check the cited file:line really says what is claimed.
Do not trust the finder's evidence string; verify it. Also judge whether its status label is right (status_ok) and give your
own severity for R14. Keep each verdict's evidence to the commands you ran and their actual output (short). Write nothing
except scratch files under /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/verify_fairness_refute/.
FINDINGS (JSON):
[
 {
  "id": "F-fairness-1",
  "title": "The PREREG_R14 D7 default P.1203 input makes the ML lose P.1203 superiority to five comparators",
  "kind": "new",
  "status": "needs_registration",
  "severity": "high",
  "evidence": "from_findings14.py:362 defines p1203_14 as 1080p display, study-ladder resolutions, audio 5.0, which is the D7 default. ML minus arm (mean5; same in the seed unit, p 0.86-1.00): bba -0.0759, bola -0.0208, pensieve -0.0231, mpc -0.0072, ttp_mpc -0.0196, cons_robustmpc_h8 -0.0370.",
  "recommendation": "Decide D7 and D5 together before the freeze. With this input as primary, P.1203 must become non-inferiority (against BBA the margin would have to exceed 0.076 MOS) or be dropped from the superiority list."
 },
 {
  "id": "F-fairness-2",
  "title": "The stall-conservative 'pre-stated rule' is post hoc and picks other points under physics v5",
  "kind": "new",
  "status": "needs_registration",
  "severity": "medium",
  "evidence": "audit_fairness.md:50,68 chose h8 mu16 own and computed r9i against it before the rule appeared (:94 'e.g.'). The comment at from_findings14.py:113 'frozen BEFORE any ML number' holds for r11c only. Re-applied to the v5 trainsel grid (1000 windows) the rule picks robustmpc h8|mu24|lowest (stalled 0.008) instead of h8|mu16|own (0.009), and mpc h8|mu32|lowest (0.044) instead of h8|mu24 (0.046). h8 is the edge of the grid. AUDIT 1.1's 'tune14 not written' is stale: exp_from_findings.py:124-152 --stage grid already did this replay.",
  "recommendation": "Register the conservative arms as fixed specs. Disclose that they were chosen after r9i numbers were seen, and report the v5 replay."
 },
 {
  "id": "F-fairness-3",
  "title": "The R14 browser harness and claim cannot play the arms the fairness fixes add",
  "kind": "new",
  "status": "still_true",
  "severity": "high",
  "evidence": "control.py:42 COMPARATORS = R13's six (TODO D2). gate_r14.py:225-229 pool_specs = specs13.pool() (TODO). claim14.py:46,52 are empty. player.html only has the rules a1 and ml (:51). There is no dash.js page rule and no parity test.",
  "recommendation": "Before the freeze, either wire the chosen arms into control.py, gate_r14, claim14 and the page with a sim-vs-page parity test, or register them as simulator-only."
 },
 {
  "id": "F-fairness-4",
  "title": "D1's ML unit (5-seed mean) is stronger than the registered units, so D1's loss counts are lower bounds",
  "kind": "new",
  "status": "needs_registration",
  "severity": "medium",
  "evidence": "exp_from_findings.py:187 takes mlcol as the mean over seeds. With the browser unit (seed i%5) I get an extra loss vs cons_bola_bt12 (stall_count +0.0047 p0.087), and a1_ttp_mpc P.1203 moves to p0.054. Per-seed units were not run.",
  "recommendation": "Compute any dev evidence used for margins or pool choice in the registered units."
 },
 {
  "id": "F-fairness-5",
  "title": "The send-time BOLA arm does nothing at bt6, and send-time BOLA bt12 can never reach the top rung",
  "kind": "new",
  "status": "still_true",
  "severity": "low",
  "evidence": "BOLA reaches the top rung at a buffer of 5.89 s (bt6) and 11.54 s (bt12). The send-time limit is 10.996 s. D1: sb_bola is identical to a1_bola in every printed column. SendTimeBuffer is only tested with an Echo policy (test_from_findings14.py:328-340).",
  "recommendation": "Drop sb_bola from reports or say it equals BOLA. Do not wrap bt12."
 }
]