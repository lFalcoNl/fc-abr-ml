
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

You are an independent verifier for area "planner". A finder produced the findings below. LENS: REFUTE. For each finding, try to show it is wrong, overstated, already fixed on this branch, or mislabelled. Default
to holds=false when you cannot find supporting evidence yourself. Check the cited file:line really says what is claimed.
Do not trust the finder's evidence string; verify it. Also judge whether its status label is right (status_ok) and give your
own severity for R14. Keep each verdict's evidence to the commands you ran and their actual output (short). Write nothing
except scratch files under /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/verify_planner_refute/.
FINDINGS (JSON):
[
 {
  "id": "planner-1",
  "title": "Planner share never measured for r11c / physics v5 / R13 pool",
  "kind": "existing",
  "status": "still_true",
  "severity": "medium",
  "evidence": "No committed full-run rows: git ls-files pipeline/r14 shows only planner_runs_dry (20 windows). The full run R14F-dev-1 is running now (LEDGER.jsonl:404, hypothesis 14:32:58Z, before the run); timing.jsonl had 68/3000 windows at 14:39Z and 111 a few minutes later. Re-derived from planner_runs_dry/rp9/timing.jsonl: 34 arms at 12.11 s/window gives 3.36 h wall at 3 workers. Smoke score_all.json (n=20): qoe_lin total +0.1710, trigger-first +0.1588, planner-first -0.0081, Shapley share 0.012; stall shares 0.0 (one stalled window). PREREG_R14.md:25 (D6) cites this run as its evidence.",
  "recommendation": "Finish R14F-dev-1, run score --split rp9 --arms all, and commit the rows tgz, score_all.json and a LEDGER dev_result before the freeze. Quote it only as descriptive."
 },
 {
  "id": "planner-2",
  "title": "'Paper must claim the system, not the planner'",
  "kind": "existing",
  "status": "refuted",
  "severity": "low",
  "evidence": "FINAL_REPORT_2026.md:103-106 already says 'The ML is a system: planner plus its own abandonment rule ... not from the planner alone'. The tiebreak residual is not applied: sed -n 106p still shows the unqualified 'The ML keeps the highest QoE with or without the trigger on the comparators.' The smoke run has 1 stalled window in 20, so its shares are noise.",
  "recommendation": "In the R14 report, qualify line 106 ('not significantly above TTP-MPC under A1 or TTP-MPC6+trigger') or replace it with the R14F-dev-1 numbers."
 },
 {
  "id": "planner-3",
  "title": "No browser ablation exists; realplayer13 cannot run one",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "medium",
  "evidence": "The code is built: realplayer14/control.py:77-103 ablation_spec resolves trig:<comp>:s<k> (pool, ttp_mpc, ttp_mpc6), a1:<cand>:ml_s<k> and a1:ttp_mpc|ttp_mpc6. make_policy (:145-161) wraps fugu13/bba13 in Tracked13; other comparators get r9.Tracked via r11->r10->r9.build (r9.py:101-132). 'FCABR_REPO=/home/user/fc-abr-ml python3 -m pytest -q pipeline/r14/realplayer14/tests/test_control14_arms.py -x' gives '20 passed in 13.48s'. In the parity test COUNT = {ml_s0:[294,2], trig:ttp_mpc:s1:[294,4], trig:robustmpc:s2:[294,2], trig:bba:s3:[294,3], trig:fugu:s4:[294,11]}. The pilot has never run (PIPELINE_R14.md:115, :785-790). Power: 163 of pilot14's 238 windows were in realplayer11 r11c_pilot, where r11c stalled in 9 real (4 sim). Whole pilot: real stalled 0.0341 vs sim 0.0171; abandons 1.031 vs 0.471 (re-derived).",
  "recommendation": "Decide in PREREG_R14 D6 / limits: either play pilot14 on a non-coordinator 8-lane dev machine before the freeze (~12.4 h) and commit the rows, or register 'no browser ablation; simulator decomposition only'. Never quote the simulator share as the browser share."
 },
 {
  "id": "planner-4",
  "title": "Audit brief named the wrong trigger files (= leakage-6)",
  "kind": "existing",
  "status": "fixed",
  "severity": "low",
  "evidence": "cand13.specs('r11c') prints abandon_net pipeline/p9_models/abandon9c_s0..s4.pt (thresholds 0.24/0.20/0.19/0.22/0.19, stall nets stall10_s0..4). The R14 drafts name the right files: PIPELINE_R14.md:19 and PREREG_R14.md:45 ('trigger p9_models/abandon9c_s0-4.pt, stall classifier p10_models/stall10_s0-4.pt').",
  "recommendation": "None. Keep the D1 model list with sha256s as drafted."
 },
 {
  "id": "planner-5",
  "title": "R13 dev and browser pilot rows cited in LEDGER are not in the repo",
  "kind": "existing",
  "status": "still_true",
  "severity": "low",
  "evidence": "git ls-files pipeline/p13_runs (names only) shows draw_r13.json, rp13_ops/m*, s13_dry/rows.jsonl, sealed_confirm13 (2), sealed_test13 (2), sealed_rp13/shards (98, not opened). There are no R13-dev1 rows. 'git ls-files | grep realplayer13/runs' returns nothing. So LEDGER:385 ('384 of 396') and :387/:389/:391 (pilots 1-3) cannot be re-derived.",
  "recommendation": "Disclose in PREREG_R14 section 0 that these figures exist only in the ledger. R14's own dev runs must commit rows (D1 and D2 do: rows.tgz)."
 }
]