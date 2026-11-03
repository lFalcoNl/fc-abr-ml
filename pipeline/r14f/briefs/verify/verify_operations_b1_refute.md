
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

You are an independent verifier for area "operations". A finder produced the findings below. LENS: REFUTE. For each finding, try to show it is wrong, overstated, already fixed on this branch, or mislabelled. Default
to holds=false when you cannot find supporting evidence yourself. Check the cited file:line really says what is claimed.
Do not trust the finder's evidence string; verify it. Also judge whether its status label is right (status_ok) and give your
own severity for R14. Keep each verdict's evidence to the commands you ran and their actual output (short). Write nothing
except scratch files under /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/verify_operations_refute/.
FINDINGS (JSON):
[
 {
  "id": "operations-6",
  "title": "No Chromium/mahimahi/rp-user check before restart",
  "kind": "existing",
  "status": "still_true",
  "severity": "medium",
  "evidence": "Partly fixed: keeper_r14.sh:141-176 runs preflight/quick_check before every start. But it hashes /opt/pw-browsers/chromium-1194 (:53), while the harness plays /dev/shm/rp/chromium (harness.py:65,115-116). stage() copies sorted(glob('/opt/pw-browsers/chromium-*'))[-1], i.e. the newest install, not the pinned one, only if no copy exists yet, and never hashes it (harness.py:126-127). rp14_m0_restore.sh has no check at all (:3-4).",
  "recommendation": "stage() copies only the pinned path and sha256-checks the RAM binary (refuse on mismatch); record the hash in the shard commit; add the check to the m0 restore."
 },
 {
  "id": "operations-7",
  "title": "m0 path shared by worker 0 and poller; coordinator.log hand-committed",
  "kind": "existing",
  "status": "still_true",
  "severity": "low",
  "evidence": "Half fixed: rp14_final_poller.sh:7-9,33,53-66 writes only coordinator.log and logs the pull/gate exit codes. Open: nothing commits coordinator.log; launch_checklist_r14.md:85 relies on hand commits by the coordinator. Under M=50 the coordinator also plays m0 (see F-operations-6).",
  "recommendation": "The poller commits coordinator.log itself, under the gate's r14_git.lock."
 },
 {
  "id": "F-operations-1",
  "title": "Gate protocol check and self-test reject the owner's M=50 layout",
  "kind": "new",
  "status": "still_true",
  "severity": "medium",
  "evidence": "gate_r14.py:83-84 MACHINES=12, PUSH_EVERY=50*M; :93 SEGMENT=50; :124-127 require 120%M==0. protocol_problems(50,3000,6000) -> ['MACHINES 50 does not divide 120...', 'PUSH_EVERY 3000 != 50 x MACHINES (2500)...']. owner14 at M=50: 120 windows per machine, 60 in the first segment, all 5 seeds (computed). gate_r14_selftest.py:60-63,75-76 assert segment 50. PREREG_R14.md:29 and PIPELINE_R14.md:44-45,771 still say M=12.",
  "recommendation": "Rule: RP_WINDOWS%M==0, (RP_WINDOWS//M)%SEG==0, PUSH_EVERY==SEG*M, plus seed coverage. Register SEG (60 or 40). Update the self-test and the D10 text before the freeze."
 },
 {
  "id": "F-operations-2",
  "title": "Coordinator plays m0 under owner layout, but all R14 tooling assumes it plays nothing",
  "kind": "new",
  "status": "still_true",
  "severity": "high",
  "evidence": "rp14_m0_restore.sh:3-4 says 'no keeper, no shard and no Chromium to restore'; it restarts only the poller (:89-97); its self-test asserts 'no m0 directory' (:123). The same assumption is in RP14_WORKER.md:15, launch_checklist_r14.md:36-37,89, PREREG_R14.md:100 and PIPELINE_R14.md:43,331,773. DECISIONS.md 06:27Z: the coordinator container was reclaimed 3 times in 1.5 h while idle, killing every detached process. If m0 is missing, gate_r14.py:488-490 scores nothing. No checklist guard against CPU-heavy jobs (grep cpu/nice/dev queue: none), although D1-D4 and R14F-dev-1 ran on the coordinator.",
  "recommendation": "The m0 restore runs keeper_r14.sh check and restarts 'keeper_r14.sh 0'. The coordinator keeps a run_in_background wait armed at all times. Add a launch step that refuses if dev jobs are running (/proc scan). Alternatively keep the coordinator a non-player."
 },
 {
  "id": "F-operations-3",
  "title": "Whole-window retries turn transient machine-level faults into permanent exclusions",
  "kind": "new",
  "status": "still_true",
  "severity": "high",
  "evidence": "play.py:52,72-73: after RETRIES+1=4 failures a {failed:true} row is written (:149) and never replayed, because done includes it (:121-123). from_findings14.py:486-503 retries immediately, without backoff. RP10's class-B hang hit all lanes for 36-38 min after a restart; under R13 those windows replayed unseen. Derived (assumes the 180 s watchdog catches the hang): about 3 windows per lane, about 24 per machine per event. claim14.py:60 MAX_EXCLUDED=None and :112-113 refuse to score while it is unset.",
  "recommendation": "Code: machine-level failures (quiet_hang, timeout or conn_refused, or failures on at least 2 lanes) stop the shard so the windows replay unseen; add backoff between attempts. D11: register N, MAX_EXCLUDED and this split."
 }
]