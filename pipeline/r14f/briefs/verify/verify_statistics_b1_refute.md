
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
  "id": "statistics-6",
  "title": "ML seed confounded with machine",
  "kind": "existing",
  "status": "fixed",
  "severity": "low",
  "evidence": "gate_r14.py:378-379 owner = ff.owner14 = (i//5)%M (from_findings14.py:411-414). Computed M=50, 6000, PUSH_EVERY 3000: loads 120..120; machine x seed 24..24 (250 cells); each segment load 60..60, machine x seed 12..12. Old i%50: 1 seed/machine. Window order = sha256 hash order (puffer6.py:49,75; puffer._order_key), so 5-blocks are not one recording.",
  "recommendation": "None beyond F-statistics-1 (gate check rejects the owner's M)."
 },
 {
  "id": "statistics-7",
  "title": "Per-window metrics in worker logs",
  "kind": "existing",
  "status": "fixed",
  "severity": "low",
  "evidence": "realplayer14/play.py:152-153 prints only 'played (n retries)'/'FAILED after retries'; tests/test_play14.py:110-115 asserts no qoe/rebuf; pytest -q -> 7 passed; RP14_WORKER.md:110-112 forbids inspecting sealed_rp14, allows only interruptions.log/cleanup.log/heartbeat.",
  "recommendation": "None."
 },
 {
  "id": "statistics-8",
  "title": "No rule for repeated window failure",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "medium",
  "evidence": "play.py:52 RETRIES=3 TODO(D11); failed row {failed:true, failure:{error}, retries:4} (play.py:72-73); claim14.py:60 MAX_EXCLUDED=None and :112-113 raise on any failure -> gate_r14.py:496-499 'nothing scored' exit 3; PREREG_R14:106 placeholder. play.py:68 calls run_window_with_retry without log=; failed rows drop earlier attempts' (slot,class).",
  "recommendation": "D11 states N, MAX_EXCLUDED, primary rule and sensitivity; store every attempt's slot/class in the failed row."
 },
 {
  "id": "F-statistics-1",
  "title": "Drafted gate rejects the owner's layout M=50/PUSH_EVERY=3000; PREREG D10 stale",
  "kind": "new",
  "status": "still_true",
  "severity": "medium",
  "evidence": "gate_r14.protocol_problems(50,3000,6000) -> ['MACHINES 50 does not divide 120 ...','PUSH_EVERY 3000 != 50 x MACHINES (2500) ...']; (50,2500) also fails; (12,600),(60,3000) -> []. gate_r14.py:93 SEGMENT=50, :124-127; PIPELINE_R14.md:42,45 and PREREG_R14 D10 line 29 / sec.5 lines 100-104 say M=12, PUSH_EVERY=50M, coordinator plays nothing.",
  "recommendation": "D10: M=50, SEGMENT=60, PUSH_EVERY=3000, coordinator=machine 0; change check to RP_WINDOWS % (M*SEGMENT)==0 and SEGMENT%5==0 plus seed coverage, before lock."
 },
 {
  "id": "F-statistics-2",
  "title": "No pre-registered rule for machines that never finish",
  "kind": "new",
  "status": "needs_registration",
  "severity": "medium",
  "evidence": "gate_r14.py:488-491 scores nothing until all 6000 exist; RP13 needed AMENDMENT_RP13_2 (4900/6000). Under owner14 machine-level loss keeps exact seed balance: drop {7} -> 5880 (1176x5); {7,8} -> 5760 (1152x5); 10 machines -> 4800 (960x5); 10 machines lose seg 2 -> 1080x5. RP13's i%60 gave 1100/1000/900/900/1000.",
  "recommendation": "Register an outcome-blind drop-out rule (count-based deadline/capacity trigger; whole machines or segments excluded; minimum analysed n, e.g. >=4800; same tests)."
 }
]