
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
  "id": "statistics-1",
  "title": "RP10 margins carry early-stopping bias",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "low",
  "evidence": "look1.json robustmpc rebuffer_s diff +0.01805 p 0.09239 (43/48); look2.json +0.03481 p 0.00250 ci [0.00582,0.06912]. Own MC (200k runs/theta, OBF looks 2000/4000/6000): E[est|stop2]=0.0308 at theta 0, 0.0347 at theta 0.0235, 0.0384 at 0.0348; fixed-6000 power 0.751 (0.0235) vs 0.964 (0.0348). grep -ci 'early stop|bias' = 0 in FINAL_REPORT_2026.md, PARTB8_REPORT.md, abr_v2/FINAL_REPORT.md; FINAL_REPORT_2026.md:88 still quotes +0.035 s p 0.0025. PREREG_R14 D9 (line 28) already one fixed-size look; caveat only a [[D12]] placeholder (line 125).",
  "recommendation": "Fill D12 limits with the caveat and corrected ~0.0235 s; never size R14 from RP10 margins."
 },
 {
  "id": "statistics-2",
  "title": "Percentile bootstrap p most favourable on thin stall tests",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "low",
  "evidence": "common.py:242 unchanged; claim14.py:43 imports it; PREREG_R14 D8 (lines 27,78) names no co-reported reference; no sign-flip/t co-report in gate_r14/claim14 (grep). Synthetic re-derivation (zero-inflated stall diffs, n 1500, B 1e4, 10 near-boundary reps): median basic/pct 1.18, flip/pct 1.05, 1/10 pass pct-only. Direction confirmed; 2.4-2.6x magnitude needs RP9 registered rows (not opened).",
  "recommendation": "Register a non-decisive robustness table (cluster sign-flip, cluster-robust t via statistics_sensitivity.py) and add it to gate_r14 final output."
 },
 {
  "id": "statistics-3",
  "title": "Abandoned S11 missing from record of registered tests",
  "kind": "existing",
  "status": "still_true",
  "severity": "low",
  "evidence": "open_looks(TEST_LOOKS.jsonl) -> ['s11','rp13'] (40 lines, s11 only 'logged' at line 35); LEDGER.jsonl:382 abandoned PREREG_S11; TEST_LOOKS_append_s11.jsonl not appended; grep -c S11 = 0 in 3 reports. R14 not blocked: gate_r14._ledger_abandoned (157-185) matches prereg==PREREG_R14 only.",
  "recommendation": "Coordinator appends the abandoned line; R14 report lists S11 and the burned 2024-08 week."
 },
 {
  "id": "statistics-4",
  "title": "NI tests add almost no evidence; counts overstate",
  "kind": "existing",
  "status": "still_true",
  "severity": "low",
  "evidence": "test13 look.json (360/360): NI margin/SE 6.3-102; startup vs fugu/mpc/robustmpc/bola diff -0.0000 ci [-0,0]; closest ssim_db vs bba -0.1455 ci [-0.1557,-0.1355] margin 0.2. RP10 look2 bitrate vs ttp_mpc -0.0467 ci [-0.0606,-0.0318] margin 0.2762; all NI p at floor 0.00010. claim14.final (117-120) reports a single passed/of.",
  "recommendation": "Count superiority and NI separately in claim14/report; state SSIM-vs-BBA loss within margin. Becomes medium if D2's P.1203 NI override is adopted (binding NI test)."
 },
 {
  "id": "statistics-5",
  "title": "Bootstrap resolution and interval labels",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "low",
  "evidence": "common.py:36 BOOT=10000, common.py in 15 *.lock files so it cannot change; PREREG_R14 D8 keeps 10,000 (contradicts audit fix 100,000). format_p fixed (claim14.py:179-181, self-test 'p < 0.00010' ok); report_lines (claim14.py:189) prints 'CI' without level; PARTB8 still 3x '95% CI'. MC SE at p 0.05: 0.0022 (1e4) vs 0.00069 (1e5). Measured: clustered_bootstrap on 6000 windows/3192 clusters 2.7 s, maxrss 0.53 GB at 1e4 -> ~5 GB per call at 1e5 unless chunked; row-chunked default_rng.integers stream identical: True.",
  "recommendation": "Decide B in D8. If 1e5: new chunked bootstrap in claim14 (not common.py), self-test equality with common at 1e4, run final only after coordinator's machine 0 stops playing; print CI level per line."
 }
]