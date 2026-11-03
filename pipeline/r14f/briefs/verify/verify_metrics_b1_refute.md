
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

You are an independent verifier for area "metrics". A finder produced the findings below. LENS: REFUTE. For each finding, try to show it is wrong, overstated, already fixed on this branch, or mislabelled. Default
to holds=false when you cannot find supporting evidence yourself. Check the cited file:line really says what is claimed.
Do not trust the finder's evidence string; verify it. Also judge whether its status label is right (status_ok) and give your
own severity for R14. Keep each verdict's evidence to the commands you ran and their actual output (short). Write nothing
except scratch files under /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/verify_metrics_refute/.
FINDINGS (JSON):
[
 {
  "id": "F-metrics-2",
  "title": "R14 browser rows and claim14 still test the registered 4K P.1203 input",
  "kind": "new",
  "status": "still_true",
  "severity": "medium",
  "evidence": "realplayer14/play.py:45-49 _real_metrics = metrics4(s)+session_ssim(s) -> 'p1203' = extra_metrics 4K input; claim14.py:48 SUPERIOR and :53 HIGHER use key 'p1203'; p1203_14/p1203_variants used only in exp_from_findings.py:165-181 (sim dev) and PREREG_R14.md:26 (D7). D7 is not wired.",
  "recommendation": "play.py stores p1203_variants for real and sim sessions (or claim14 recomputes from logged player logs); claim14/prereg14_check assert the registered P.1203 key."
 },
 {
  "id": "F-metrics-3",
  "title": "PREREG_R14 D7's named evidence is absent; P.1203 input choice is now outcome-informed",
  "kind": "new",
  "status": "needs_registration",
  "severity": "medium",
  "evidence": "PREREG_R14.md:26 cites 'realplayer13/pilot13.py --windows step10, committed rows'; git ls-files | grep -i pilot | grep -i 'jsonl|rows' lists no realplayer13 pilot rows (only abr_v2 pilot10 summaries, r14 comparator-hardening sim rows). D1 (simulator) is the only evidence and shows which input makes the ML win.",
  "recommendation": "State in PREREG_R14 that the P.1203 decision was taken after D1 (rp9, burned), justified by F-metrics-1; correct the D7 evidence column."
 },
 {
  "id": "F-metrics-4",
  "title": "P.1203 recency makes the artificial 49-segment window end decisive",
  "kind": "new",
  "status": "needs_registration",
  "severity": "low",
  "evidence": "first.py p1203_14: 7x49 4.5947; rung0 first 4.4993; middle 4.4505; last '7x48+0' 4.1629 (-0.43 MOS). 1 s stall 4.5947->4.2154, 3 s 4.1783; startup 0.5->2.0 s costs 0.01.",
  "recommendation": "Disclose that P.1203 treats the window cut as session end; supports secondary status."
 },
 {
  "id": "F-metrics-5",
  "title": "P.1203 parity repo test does not run on this checkout",
  "kind": "new",
  "status": "still_true",
  "severity": "low",
  "evidence": "from_findings14.py:45 MAIN=Path('/home/user/fc-abr') (ls -> No such file); 'pytest -q test_from_findings14.py -k p1203' -> 'FAILED test_repo_p1203 - ModuleNotFoundError' (also with FINDINGS_REPO set; test calls ff.use_repo() default). fix_from_findings.md:206 'parity exact' not reproducible as committed; reproduced separately (max|diff| 0).",
  "recommendation": "Default MAIN to the file's own checkout or honour FINDINGS_REPO in use_repo."
 },
 {
  "id": "F-metrics-6",
  "title": "Two different QoE_hd utility tables",
  "kind": "new",
  "status": "still_true",
  "severity": "low",
  "evidence": "metrics3.py:12 HD_Q=(1,1,2,3,12,15,20,20) (10 Mb/s->20) vs extra_metrics.py:44 _HD_UTIL 10000:18.0 used by hd_qoe (:182). qoe_hd not an R14 primary test (claim14.py:48).",
  "recommendation": "Report only metrics3 qoe_hd; never quote hd_qoe; one-line note."
 }
]