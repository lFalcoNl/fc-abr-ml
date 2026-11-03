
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
  "id": "leakage-6",
  "title": "Brief names abandon10_s*.pt as the trigger",
  "kind": "existing",
  "status": "fixed",
  "severity": "low",
  "evidence": "cand13.specs('r11c') loads p9_models/abandon9c_s0-4.pt, p10_models/stall10_s0-4.pt, p8_models/rc8_g8c_s0-4.pt and p8_models/ttp8_parity_s5-9.npz; abandon9c and stall10 are in R13.lock. PREREG_R14.md:45 and PIPELINE_R14.md:19 name abandon9c correctly. Only the historical AUDIT_PROMPT_R14.md:24 still says abandon10.",
  "recommendation": "At freeze, derive CANDIDATE_FILES from the spec, not from the brief."
 },
 {
  "id": "F-leakage-1",
  "title": "check_gate_vs_look accepts a gate whose in-memory constants are still the old ones after a constant amendment",
  "kind": "new",
  "status": "still_true",
  "severity": "medium",
  "evidence": "Synthetic call: look {lock OLD, machines 12, push_every 600}, amendment {lock NEW, machines 50, push_every 3000}, gate passes lock NEW with consts {machines 12, ...} -> 'stale old-constant process ACCEPTED'. Cause: from_findings14.py:399-406 builds 'bad' only from differences against the look. With the old constants it is empty, so all() is true and any amendment naming the current lock passes. gate_r14_selftest.py:146-147 asserts this as intended ('back at the logged constants the earlier lock amendment suffices'). Also, a look missing a constant key passes: {lock L} with consts {machines 99} -> ACCEPTED ('if k in look'). This is exactly the leakage-1 state: old module constants, new lock on disk after _pull().",
  "recommendation": "Take the effective constants from the latest committed amendment (for each key it names), else from the look, and refuse unless the gate's constants equal them. Refuse a look that lacks any key of _consts(kind). Replace self-test line 147."
 },
 {
  "id": "F-leakage-2",
  "title": "R14 gate refuses the owner's browser layout (M=50, 60-window segments, PUSH_EVERY 3000)",
  "kind": "new",
  "status": "still_true",
  "severity": "high",
  "evidence": "gate_r14.py protocol -> {machines 12, push_every 600, problems []} (the TODO(D10) values). protocol_problems(50,3000,6000) -> ['MACHINES 50 does not divide 120 ...', 'PUSH_EVERY 3000 != 50 x MACHINES (2500) ...']. (50,2500,6000) is refused too ('RP_WINDOWS 6000 is not a multiple of PUSH_EVERY 2500'). Cause: SEGMENT=50 is hard-coded (gate_r14.py:93) and the '120 % m' rule (:111) is not needed. With owner14 a segment is balanced whenever PUSH_EVERY % (5M) == 0; for M=50, 3000 gives 60 windows per machine and 12 per machine-seed (computed). log-rp (:534) and every sealed command (_checks :183) refuse. RP14_WORKER.md and launch_checklist_r14.md:15 assume M=10/12.",
  "recommendation": "Before the freeze set MACHINES=50, PUSH_EVERY=3000 and SEGMENT=PUSH_EVERY/M (60). Replace the 'M divides 120' rule with 'PUSH_EVERY % (5M) == 0 and RP_WINDOWS % PUSH_EVERY == 0'. Register this as D10. Never edit it after the lock."
 },
 {
  "id": "F-leakage-3",
  "title": "R14.lock can never be written as designed: the walk's own dynamic import cannot be pruned",
  "kind": "new",
  "status": "still_true",
  "severity": "medium",
  "evidence": "lock_r14 status problem 24: 'unresolved dynamic import: pipeline/r14/import_graph.py:401: importlib.import_module(name)'. import_graph.py is reachable from the gate (import_graph <- lock_r14.py:40; lock_r14 is reached through the LOCKS string at gate_r14.py:87-88). graph_test runs with strict_dynamic=True (lock_r14.py:134). Dynamic calls are appended to g.dynamic (import_graph.py:315-322) before the prune test (:324), and check_graph adds every g.dynamic entry to bad (:482-483), so no PRUNE entry can clear it.",
  "recommendation": "Allow a declared, justified dynamic-import exemption (file:line) in lock_r14, or make that import constant. lock_r14 status must reach 0 problems before the freeze."
 },
 {
  "id": "F-leakage-4",
  "title": "Import walk resolves the gate's harness imports to realplayer9, not realplayer14",
  "kind": "new",
  "status": "still_true",
  "severity": "medium",
  "evidence": "gate_r14.py:92 HARNESS = REPO/'realplayer14', but 'ls realplayer14' -> No such file; the harness lives in pipeline/r14/realplayer14/, and lock_r14 has HARNESS='TODO:realplayer14'. The 6 search roots include realplayer9 (from gate_rp9.py:142) and no realplayer14 root. The graph json lists realplayer9/play.py, control.py, session.py, server.py, harness.py and decider.py as reachable (all RP9-locked). So 'from play import play' (:456) and 'from control import COMPARATORS' (:408) look covered, but by the wrong files. Only realplayer14/control.py is found, through gate_r14_selftest.py:257-263. pilot14.py:24 defaults ROOT to /home/user/fc-abr.",
  "recommendation": "At freeze, make one harness path agree across the gate HARNESS, the lock HARNESS and the real directory. Add it as an explicit search root, require 'ambiguous' (two play.py) to be empty, and rglob-lock the whole harness directory."
 }
]