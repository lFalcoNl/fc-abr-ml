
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
  "id": "fairness-6",
  "title": "BBA and BOLA decide on the decision-time buffer",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "low",
  "evidence": "D1: a1_bba QoE 12.4956 and p1203 4.2075 vs sb_bba 8.4712 and 4.1973. Rebuffer 0.318 vs 0.305 s. The decision-time BBA is the stronger opponent, so this choice is conservative for the ML. For BOLA the send-time wrapper changes nothing (see F-fairness-5).",
  "recommendation": "Keep decision-time BBA/BOLA as primary and disclose it. Report sb_bba only."
 },
 {
  "id": "fairness-7",
  "title": "Pensieve-Puffer is this study's A2C re-implementation, trained without A1",
  "kind": "existing",
  "status": "still_true",
  "severity": "low",
  "evidence": "grep -c abandon pensieve_rl.py -> 0. pensieve_puffer.json: physics v4, train_positions 0..8999. R13_DESIGN.md:21 still says 'the one Puffer itself deployed'. D1: stall_count 0.210 vs MPC's 0.125; stalled share 0.0593 vs MPC's 0.0653.",
  "recommendation": "Rename it as an A2C re-implementation, drop that clause, and state the stall comparison metric by metric."
 },
 {
  "id": "fairness-8",
  "title": "BOLA's throughput safeguard and parameters differ from dash.js",
  "kind": "existing",
  "status": "still_true",
  "severity": "low",
  "evidence": "classics.py:151-154 applies min(best_r, throughput_cap) unconditionally. The buffer target is bt6. R13_DESIGN.md:16 still says 'as dash.js runs it'. There is no dash.js-faithful BOLA arm; dj_bola changes only the abandonment rule.",
  "recommendation": "Reword the description, or add a dash.js-faithful BOLA as a disclosed arm."
 },
 {
  "id": "fairness-9",
  "title": "tcpinfo.py cites a test that does not exist",
  "kind": "existing",
  "status": "still_true",
  "severity": "low",
  "evidence": "realplayer14/tcpinfo.py:4 cites tests/test_tcpinfo.py, but find for test_tcpinfo* returns nothing. rp14_machine_setup.sh:69 only asserts cwnd > 0.",
  "recommendation": "Add a bytes_acked == bytes-sent check to the machine setup, or fix the docstring."
 },
 {
  "id": "fairness-10",
  "title": "Fugu's startup rule and the TCP_INFO effect sign were settled on 30-60 windows",
  "kind": "existing",
  "status": "still_true",
  "severity": "low",
  "evidence": "The fugu_own arm exists (comparator14.py:263) but was only run in the 20-window pilot: pilot.out:71,78 gives pool_fugu 4.4881 vs fugu_own 4.2865. It is not in D1.",
  "recommendation": "Immaterial to any test (Fugu ~4.5 vs ML 13.7). Restate 'can only flatter' as a limit of unknown sign."
 }
]