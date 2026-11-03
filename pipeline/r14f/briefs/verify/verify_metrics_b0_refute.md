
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
  "id": "metrics-1",
  "title": "P.1203 rests on 4K display / 144p-2160p ladder; the input alone flips the ML-vs-BBA sign",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "high",
  "evidence": "extra_metrics.py:45-46,86,94 unchanged (4K, h264/30fps); metrics3.py:38 stores it; lock_r13 check -> 'R13.lock OK'. Parity of from_findings14 p1203_reg vs extra_metrics.p1203_o46: 'parity 6 random sessions max|diff| 0'. D1 paired ML_s0-a1_bba (1500 rp9 windows, my recompute): p1203 +0.0381 (stall-free n=1411 +0.0243), p1203_14 -0.0763 (stall-free -0.0965), p1203_1080 -0.0666, bitrate +0.52, switches -7.31; vs a1_mpc p1203 +0.0309, p1203_14 -0.0076. score.txt: p1203_14 lost vs a1_bba -0.076 p1.000, a1_bola -0.021, a1_pensieve -0.023, cons_robustmpc_h8 -0.037, sb_bba -0.075; 4K p1203 lost vs none of A1. SSIM agrees with 1080p input: ssim_db ML 20.788-20.791 vs a1_bba 20.893.",
  "recommendation": "Registration decision: drop P.1203 from primary superiority; p1203_14 secondary with p1203_reg as sensitivity; disclose the choice follows D1 and rests on the outcome-independent validity analysis (F-metrics-1)."
 },
 {
  "id": "metrics-2",
  "title": "Audio fixed at O21=5; 'explicit audio' is cosmetic; warning still leaks on registered path",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "medium",
  "evidence": "from_findings14.py:336-339 sets O21=[5.0]*ceil(T): p1203_14 equals implicit-O21 score at every rung (rung3 3.9414 vs 3.9414). o22.py (R14 input): 3000 kbit/s O22 3.8726 O35 5.0000; 6000 O22 4.4361 O35 5.0000; 16000 O22 4.5445 O35 5.0000 -> O35 ceiling from 3 Mb/s. With AAC128 declared (o35.py): 3000 O35 4.896, 6000/10000/16000 O35 5.000. parity.py printed 1 WARNING on registered path before ff.p1203_o46 silenced logger (from_findings14.py:348); extra_metrics.py:106-110 unchanged.",
  "recommendation": "Name metric 'P.1203 mode 0, video-only, audio fixed at MOS 5'; report AAC-128 variant as sensitivity; do not describe explicit O21 as modelling audio."
 },
 {
  "id": "metrics-3",
  "title": "SSIM table not regenerable; 60- vs 49-segment means",
  "kind": "existing",
  "status": "still_true",
  "severity": "low",
  "evidence": "ssim_ladder.json keys ['ssim','db','mean_db','kbps','res','encoded_kbps','clips','ffmpeg','segment_frames'], no checksums; no provenance file in pipeline/r14. Recomputed 60-seg means 14.19..21.04, 49-seg [14.66,15.8,16.81,18.32,19.12,20.46,21.0,21.51]; rung2<rung1 in segs [34,40,42,43]; dB identity max diff 0.0; pinned by lock_r13.py:25 (R13.lock OK).",
  "recommendation": "Add sha256 provenance of clips/encodes before R14 lock; quote 49-segment means."
 },
 {
  "id": "metrics-4",
  "title": "Nominal bitrates; P.1203 told h264 30 fps for VP9 29.97 fps",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "low",
  "evidence": "extra_metrics.py:86 h264/30.0; grep -i 'nominal|h264|vp9|29.97' PREREG_R14.md -> no hit. o22.py: 29.97 vs 30 fps O22 4.4362 vs 4.4361, O46 equal to 4 decimals. SSIM-ladder encoded kbps within 1.3% of nominal (202.6..16001.4).",
  "recommendation": "One sentence in PREREG_R14 section 2 metric definitions; immaterial effect, identical for all arms."
 },
 {
  "id": "F-metrics-1",
  "title": "On R14 input P.1203 is blind to top three rungs and ranks 6 Mb/s above 10/16 Mb/s",
  "kind": "new",
  "status": "needs_registration",
  "severity": "high",
  "evidence": "rungs.py constant 49-seg sessions, p1203_14: 3000 4.5181, 6000 4.6077, 10000 4.5947, 16000 4.5947; with AAC128: 6000 4.5482, 10000/16000 4.5348; '7x25+5x24' = 4.5947 = '7x49'. Cause: O35 clipped at 5.000; residual O46 non-monotone. ssim13.py:36 gives 6/10/16 Mb/s the same 1920x1080. The ML's main lever (time at 10/16 Mb/s) is invisible or penalised; outcome-independent.",
  "recommendation": "Cite as the reason in PREREG_R14 D7 for removing P.1203 from primary; keep mean SSIM dB NI as the primary quality guard."
 }
]