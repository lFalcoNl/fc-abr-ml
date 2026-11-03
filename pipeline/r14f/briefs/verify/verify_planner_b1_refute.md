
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
  "id": "F-planner-1",
  "title": "D2 stall guard F2 is below the resolution of its sample, but SSIM-level arms do stall more",
  "kind": "new",
  "status": "still_true",
  "severity": "medium",
  "evidence": "exp_ssim_bounded.py:25-26 and :341-349: the upper bound of (arm - r11c) must be <= 0.25 x the gap to the nearest pool comparator. selection.json gaps are rebuffer +0.00585, stalled +0.0030, stall_count +0.0055 (ctrl 0.1272/0.013/0.0675 vs bola 0.1331/0.016/0.073), so the thresholds are 0.00146 s / 0.00075 / 0.00137 on n=1000 trainsel windows x 2 seeds (less than 1 extra stalled seed-window in 2000). For b_s8_d1: stalled diff +0.0000, hi +0.0020, se 0.00122, so a zero-effect arm passes this metric with P=0.151 (rebuffer 0.088, stall_count 0.108). Yet all 20 SSIM-level/both arms have a positive rebuffer increase (+0.0014..+0.0217 s), monotone in weight, and 9 of 22 have lower bound > 0 (u_s16, u_b2..u_b12, b_b12_d2, b_s8_d4, b_s16_d2, b_s16_d4). 12 arms were blocked by F2 alone; their SSIM gain is +0.011..+0.026 dB. The rule was committed (eebdaf7f 05:21Z) before the run (LEDGER:399 05:24Z, result 13:37Z).",
  "recommendation": "Verdict: the guard is too strict to be informative for small delta (there the result is noise), and the stall cost is real at weights >= 2-4. Do not relax F2 post hoc. Keep r11c. Any future SSIM fix needs an absolute stall non-inferiority margin and a sample sized for it."
 },
 {
  "id": "F-planner-2",
  "title": "LEDGER:401 says 'all 22 arms fail F2'; it is 20 of 22",
  "kind": "new",
  "status": "still_true",
  "severity": "low",
  "evidence": "In selection.json per_arm, 20 of 22 fail F2. u_v2 and u_v4 pass F2 (u_v2 rebuffer diff -0.0044, hi -0.0006) and fail F1/F3 with SSIM -0.0871/-0.5783 dB. summary.txt: 'u_v2 F1 0 F2 1 F3 0', 'u_v4 F1 0 F2 1 F3 0'.",
  "recommendation": "Append a LEDGER correction. The verdict (none feasible, r11c stays) is unchanged."
 },
 {
  "id": "F-planner-3",
  "title": "The browser ablation has no analysis code",
  "kind": "new",
  "status": "still_true",
  "severity": "medium",
  "evidence": "AUDIT_R14.md:935-936 says the analysis is 'fixed' (paired clustered bootstrap of ml-a1, ml-ttpt, ttpt-ttpa, rmpct-rmpc). But grep -rln 'rmpct|ttpt' --include=*.py finds only realplayer14/pilot14.py (the slot names). No scorer reads runs/p14_ablation.jsonl, and play.py row 'i' is an index into pilot14's list (the mapping is in <tag>.indices.json).",
  "recommendation": "Commit a scorer (planner_ablation.contrast over the slots, claim13.recording_of clusters, fixed seed) and a LEDGER hypothesis before any browser row exists."
 },
 {
  "id": "F-planner-4",
  "title": "test_control14_arms.py assertions are weaker than its docstring",
  "kind": "new",
  "status": "still_true",
  "severity": "low",
  "evidence": "test_control14_arms.py:58 ends with '... or True' (always true). Docstring item 4 (:12) claims the A1 arms 'decide the same rungs as the simulator', but the test only checks 0 <= rung < n_rungs on fake downloads. The parity test never asserts that any abandonment happened (observed 2-11 per arm today).",
  "recommendation": "Remove 'or True', assert COUNT[name][1] > 0, and add an A1 rung-parity test (MeasuredSession.decide vs simulate) before the pilot."
 },
 {
  "id": "F-planner-5",
  "title": "pilot14.py defaults to a missing checkout and turns off the seal guard",
  "kind": "new",
  "status": "still_true",
  "severity": "low",
  "evidence": "pilot14.py:23 ROOT defaults to '/home/user/fc-abr', and 'ls -d /home/user/fc-abr' gives 'No such file or directory'. pilot14.py:57 sets puffer6.SEALED_OK = True, while puffer6.py:37 says it is 'set only by gate6.py, after its checks'. The script loads only rp9 (open data) today, so nothing sealed is reachable now.",
  "recommendation": "Require FCABR_REPO (fail if unset). Open rp9 through FIRST_DAY/KEEP6 only, without SEALED_OK."
 }
]