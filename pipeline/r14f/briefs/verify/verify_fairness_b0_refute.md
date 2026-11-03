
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

You are an independent verifier for area "fairness". A finder produced the findings below. LENS: REFUTE. For each finding, try to show it is wrong, overstated, already fixed on this branch, or mislabelled. Default
to holds=false when you cannot find supporting evidence yourself. Check the cited file:line really says what is claimed.
Do not trust the finder's evidence string; verify it. Also judge whether its status label is right (status_ok) and give your
own severity for R14. Keep each verdict's evidence to the commands you ran and their actual output (short). Write nothing
except scratch files under /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/verify_fairness_refute/.
FINDINGS (JSON):
[
 {
  "id": "fairness-1",
  "title": "Comparator settings are QoE-max and sit at the stall-worst end of their grids",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "high",
  "evidence": "comparators8.json rule 'max pooled linear QoE on dev-select-6'. I re-derived the dev6 grid: robustmpc h3 mu16 lowest QoE 11.412, stalled 2.73% -> h8 mu16 own 10.818, 1.20%; mpc 11.93% -> h8 mu24 4.60%; bola 2.40% -> bt12 2.00%. Nothing registers the conservative settings yet: claim14.py:46 EXTRA_COMPARATORS=(), gate_r14.py:225-229 TODO, control.py:42 TODO. In D1 (my re-run of claim13.one on 1500 rp9 rows) the ML loses 5 stall tests to cons_robustmpc_h8: rebuffer_s +0.0115 p0.051, longest p0.050, stall_count p0.260, stalled p0.243. It also loses stalled to cons_bola_bt12 (p0.120).",
  "recommendation": "Register RobustMPC h8 mu16 own, MPC h8 mu24 lowest and BOLA bt12 lowest as fixed specs. Against them, test the stall metrics as non-inferiority with a margin fixed before the draw, or state a Pareto claim. The 'beats both' default in PREREG_R14 D3 already fails on dev data."
 },
 {
  "id": "fairness-2",
  "title": "The comparators' A1 rule is not dash.js's AbandonRequestsRule",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "high",
  "evidence": "The wrong label is still in abandon.py:1 and FINAL_REPORT_2026.md:71,107. It was also copied into the R14 page: realplayer14/player.html:17,51 'A1 (dash.js AbandonRequestsRule at its defaults)'. make_fetch_dashjs exists in the simulator only and its property test PASS ('A1 keeps it, dash.js abandons to rung 4'). The page has no dash.js rule. D1: the ML loses all 5 stall tests vs dj_robustmpc and dj_bola (p 0.10-0.63). The refetch edge case where dash.js would not abandon but the transcription would cannot occur on this ladder: it needs a chunk at least 2x its nominal size, and the largest real/nominal ratio is 1.204.",
  "recommendation": "Relabel A1 as the study's own rule in player.html, abandon.py and the report. Register the dash.js-rule arms as secondary in the simulator. The claim should say 'stall superiority under rule A1'. Play these arms in the browser only if a page variant and a parity test are built before the freeze."
 },
 {
  "id": "fairness-3",
  "title": "Fugu's TTP runs beyond its training chunk sizes and is optimistic on large chunks",
  "kind": "existing",
  "status": "still_true",
  "severity": "low",
  "evidence": "tcp_stats.json size_pkts q99 = 2163.3, while the top rungs are 3.2-5.8k packets. D1 fugu_bias.json, pred/actual per size bin before -> after correction: bins 2-5 go 0.81-0.83 -> 0.99-1.02. Bins 0-1 stay at 0.651 and 0.820 because they are left uncorrected by design, so acceptance rule R4 fails. The correction is fitted on odd windows of the same week (exp_from_findings.py:51-56). It changes Fugu's QoE from 4.7231 to 4.7123; rebuffer goes from 0.191 to 0.145. The ML loses 0 of 12 tests against either version. SimTCP delivery_rate is the trace capacity (fugu13.py:134-135) and in_flight is 0.",
  "recommendation": "Disclose the bias and keep a1_fugu_bc as a descriptive arm. The bias does not explain Fugu's deficit (its SSIM objective does), so retraining the TTP is not needed for the claim."
 },
 {
  "id": "fairness-4",
  "title": "Dropping TTP-MPC removed the closest linear-QoE competitor",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "medium",
  "evidence": "R13_DESIGN.md:14 removes TTP-MPC from the pool. claim14.py:46 EXTRA_COMPARATORS=() and :52 NI_OVERRIDES={}. In the browser, TTP-MPC exists only as the ablation arm a1:ttp_mpc (control.py:59,71). D1: the ML wins QoE (13.698 vs 13.619) but loses P.1203 against a1_ttp_mpc: +0.0056 p0.080 on the 5-seed mean, +0.0067 p0.054 on the seed i%5 unit.",
  "recommendation": "Put TTP-MPC (ttp_mpc_p4|h5|mu16|lowest) in the primary pool. Test P.1203 against it as non-inferiority, with the margin in section 3 and in NI_OVERRIDES."
 },
 {
  "id": "fairness-5",
  "title": "The comparator + ML trigger arm is not registered and the title omits the asymmetry",
  "kind": "existing",
  "status": "needs_registration",
  "severity": "low",
  "evidence": "FINAL_REPORT_2026.md:1 title is unchanged. The browser leg is now built, so AUDIT_R14 1.5's 'not built' is stale: control.ablation_spec (control.py:77-104) resolves trig:/a1: arms, and test_control14_arms.py gives 20 passed.",
  "recommendation": "Add the descriptive arms under PREREG_R14 D6. Add 'as they run in the study's player (rule A1)' to the title."
 }
]