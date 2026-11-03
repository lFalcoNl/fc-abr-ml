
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

You are an independent verifier for area "leakage". A finder produced the findings below. LENS: REFUTE. For each finding, try to show it is wrong, overstated, already fixed on this branch, or mislabelled. Default
to holds=false when you cannot find supporting evidence yourself. Check the cited file:line really says what is claimed.
Do not trust the finder's evidence string; verify it. Also judge whether its status label is right (status_ok) and give your
own severity for R14. Keep each verdict's evidence to the commands you ran and their actual output (short). Write nothing
except scratch files under /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/verify_leakage_refute/.
FINDINGS (JSON):
[
 {
  "id": "leakage-1",
  "title": "Stale clone can play under an old gate; nothing scripted forces the pull",
  "kind": "existing",
  "status": "still_true",
  "severity": "medium",
  "evidence": "grep -c pull pipeline/r14/keeper_r14.sh -> 0 (only git fetch, keeper_r14.sh:197); pull + HEAD==LAUNCH is a manual step (RP14_WORKER.md:25-27). gate_r14.py:83-84 MACHINES/PUSH_EVERY are read at import; cmd_shard calls _pull() only afterwards (:460), so a pulled amendment does not change the running owner rule; _verify_look does not catch it (F-leakage-1). The merge-time _foreign refusal (:428-431, merged_rows) still makes it loud at final, not a bias.",
  "recommendation": "The keeper pulls and checks git rev-parse HEAD == LAUNCH before every shard start. The gate records sha256(__file__) at import and re-execs (or refuses) if the file changed after _pull()."
 },
 {
  "id": "leakage-2",
  "title": "Lock chain misses runtime modules and the segment-size table",
  "kind": "existing",
  "status": "still_true",
  "severity": "medium",
  "evidence": "lock_r14.py status -> 'open TODO markers: 5', 'files to lock: 207; listed but missing: 1 [pipeline/PREREG_R14.md]', 'import-graph test ... FAIL (24 problems)'. 23 files not covered: abr __init__s, data/chunk_sizes.py, traces.py, real_traces.py, scenarios.py, eval/abandon13.py, features/*, policy/{conformal,lcb,lookahead,rcabr13,rcabr8,riskctl}.py, and R14's own from_findings14.py, dry_compare_r14.py, gate_r14_selftest.py, realplayer14/control.py. The 24th problem is one dynamic import (F-leakage-3). gate_r14.py:69 says from_findings14 is 'locked with the gate: lock_r14 NEW', but NEW (lock_r14.py:55-63) does not list it. _work/scopus/pensieve/video_sizes.json (<- chunk_sizes.py:29) is reported as 'information only'; grep -c video_sizes in every *.lock and in lock_r14.py -> 0. The browser manifest is fine: realplayer/media/manifest.json is gitignored (.gitignore:192) but covered by media_digest (lock_rp9.py:45-50); I recomputed 80af4d2a..., equal in RP9/RP10/S11/R13.lock. lock_r14 write already refuses while modules are uncovered (self-test OK).",
  "recommendation": "Add the 23 files (or the whole abr_v2/src/abr closure) and video_sizes.json to NEW/CANDIDATE_FILES. Count data references in graph_test. Fix the gate_r14.py:69 comment. lock_r14 status must report 0 problems at freeze."
 },
 {
  "id": "leakage-3",
  "title": "Gate does not bind the look's lock hash or protocol constants",
  "kind": "existing",
  "status": "fixed",
  "severity": "low",
  "evidence": "Draft fix on the branch: gate_r14.py:191-204 _verify_look -> ff.check_gate_vs_look (from_findings14.py:395-408), run before every segment (:461). _log records lock/machines/push_every/order_seed/windows (:275-279). The gate self-test passes ('gate_r14 self-test OK'). RP13 record, unchanged: TEST_LOOKS.jsonl:40 has lock 26778c77..., machines 10; sha256sum R13.lock -> 5906ef80... after RP13-2 (829b5bc). gate_r13 never compares the two. The fix has a hole: F-leakage-1.",
  "recommendation": "Keep the binding and fix F-leakage-1."
 },
 {
  "id": "leakage-4",
  "title": "One ML seed per machine",
  "kind": "existing",
  "status": "fixed",
  "severity": "low",
  "evidence": "Draft fix: gate_r14.py:378-379 owner = ff.owner14 = (i//5)%M. I computed it for M=50, 6000 windows: every machine sees all 5 seeds, and each 3000-window segment gives every machine 60 windows and every (machine, seed) cell 12 (min = max).",
  "recommendation": "Register owner14. Fix F-leakage-2 so that M=50 is accepted."
 },
 {
  "id": "leakage-5",
  "title": "Abandoned S11 look still executable",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "low",
  "evidence": "gate_s11.py:66-70 refuses only when no look is logged or an S11 'result' exists. TEST_LOOKS.jsonl has 40 lines, and only :35 (logged) mentions S11. ff.open_looks(TEST_LOOKS) -> ['s11','rp13']. lock_s11 check -> OK, so the gate cannot be edited. R14 closes its own abandoned looks (gate_r14.py:157-172, check_looks14). draw_r14 --list-excluded keeps 2024-08 excluded (LEDGER.jsonl:382 abandoned PREREG_S11).",
  "recommendation": "PREREG_R14 declares S11 closed: burned week, gate_s11 is never run. The coordinator appends an S11 'abandoned' line to TEST_LOOKS and discloses that gate_s11 ignores that line."
 }
]