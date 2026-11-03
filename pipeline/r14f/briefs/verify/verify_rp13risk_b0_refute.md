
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
  "id": "rp13risk-1",
  "title": "P.1203 vs BBA near coin flip in the browser (ML false abandonments, rung-0 refetch)",
  "kind": "existing",
  "status": "still_true",
  "severity": "high",
  "evidence": "rp13risk_gap_v5.py re-run (paths rewritten, rp9.jsonl via git show) byte-identical: 'p1203 real 4.1900 | v4 4.2574 | v5 unit 4.2529'; 'ML P.1203 real-v5: all -0.0628; windows with extra real abandons -0.3322 (n 258)'; r10b abandons real 0.3023 vs v5 0.1763 (1.71x). Closed form P 0.639 at 6000, 0.626 at 4900. LEDGER:389 pooled browser ML-BBA about +0.006. No fix accepted (real trigger, outage forecast gates failed; D2 no SSIM arm feasible); PREREG_R14.md:44-48 keeps r11c by default. RP9 v5 margin 4.2461-4.2075=+0.0386 (score.txt:3-9); with pilot1 shift -0.045 -> about -0.006.",
  "recommendation": "Primary R14 browser risk: register the test form and P.1203 input deliberately (decision proposals 1-3); acceptance needs a committed full-pool browser pilot."
 },
 {
  "id": "rp13risk-2",
  "title": "Development browser evidence behind the freeze not in the repo",
  "kind": "existing",
  "status": "still_true",
  "severity": "medium",
  "evidence": "ls realplayer13/runs pipeline/p13_runs/rp9 -> no such directory; git ls-files | grep -c realplayer13/runs -> 0; git log --all on those paths -> empty. PIPELINE_R14.md:116 says rows 'committed' but no pilot run; D7 (PREREG_R14.md:26) depends on it.",
  "recommendation": "Run and commit a full-pool pilot in the R14 harness before the freeze (see F-rp13risk-4)."
 },
 {
  "id": "rp13risk-3",
  "title": "RobustMPC stall-count 'one in five' risk",
  "kind": "existing",
  "status": "refuted",
  "severity": "low",
  "evidence": "weeks [0.0126, 0.0212, 0.00967] (rp13risk_risk.json); SEs from look.json CIs 0.0053/0.0059 + rp9 0.0030 -> Q 3.05 (2 df), DL tau 0.0033; P(pass) 0.888 (6000) / 0.865 (4900); with draft tau 0.006: 0.805 / 0.785. Risk 11-14%.",
  "recommendation": "If D4 registers dash.js or stall-conservative comparators, stall tests become real losses (D1 score.txt: dj_robustmpc lost 5 of 12, cons_robustmpc_h8 lost 7 of 12): keep them secondary or NI."
 },
 {
  "id": "rp13risk-4",
  "title": "Mean-SSIM NI vs BBA headroom 0.05-0.09 dB",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "low",
  "evidence": "test13 seed units ssim_db -0.1439..-0.1478 (look.json), margin 0.2; P 0.803 (6000) / 0.797 (4900). D1 rp9: ML 20.789 vs a1_bba 20.893 = -0.104 dB. D2: no SSIM-bounded arm passed F2.",
  "recommendation": "Disclose as forecast risk in PREREG_R14 limits; no code fix exists."
 },
 {
  "id": "rp13risk-5",
  "title": "Comparators' browser-vs-simulator gap largest and unexplained",
  "kind": "existing",
  "status": "still_true",
  "severity": "low",
  "evidence": "re-run identical: robustmpc qoe_lin real 11.2704 | v5 12.7810; robustmpc p1203 real 3.9317 | v5 4.1583; ML QoE margin over RobustMPC +2.0471 browser vs +0.9148 v5. realplayer14/decider.py:90-96 logs /decide,/progress bodies and replies (offline replay possible) but no analysis script, planner estimate not logged.",
  "recommendation": "Disclosure (PREREG_R14.md:124-126); optionally log planner throughput estimate in the R14 pilot."
 }
]