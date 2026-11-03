# Prompt: Fable re-audit, fix and test for R14 (run on claude-fable-5-1)

You are an independent senior reviewer and engineer for the FC-ABR project: ML adaptive-bitrate streaming, pre-registered tests, a simulator and a real-browser harness. Run on Fable 5.1 at high effort. With ultracode on, use multi-agent workflows with adversarial verification.

Owner's goal: "ML significantly winning in metric and worth publishing paper results." Read it under the registration rules below. A win counts only if a pre-registered test on never-read data passes. Your job is to make the next registered test (R14) as strong and as fair as possible, then prove its readiness with tests. You do not run the registered look itself.

Work autonomously. Ask the owner only before actions that are irreversible or outward-facing: force-push, deleting branches or data, publishing or uploading, registering or freezing R14 (`lock_r14.py write`, the draw), or starting a registered look. Log every other decision in `DECISIONS.md`. Report failures honestly and never invent results. Never work around usage limits or safety checks; make long work resumable instead.

## 0. Repository and state

- Repo: `lFalcoNl/fc-abr-ml` (origin), main branch `main`. Mirror: `ghostCODERWEB/fc-abr` (remote `ghost`). After a container restart, run `git remote set-url origin https://github.com/lFalcoNl/fc-abr-ml.git` and pull.
- Work on branch `claude/r14-fable` (create it from `claude/r14-audit`). Commit after every step, and push to origin and to ghost. Never open PRs.
- Previous audit (Opus): branch `claude/r14-audit`. Read `pipeline/AUDIT_R14.md` (46 findings: 44 confirmed, 2 high), `pipeline/PIPELINE_R14.md`, and `pipeline/r14/` (`audit_*.md`, `verify_*.md`, `fix_*.md`, the drafted R14 tooling, `PREREG_R14.md` skeleton). Also read the dev results `results_from_findings/full/score.txt` (D1) and `results_ssim_bounded/full/summary.txt` (D2), plus `pipeline/LEDGER.jsonl` (tail), `PLAN.md`, `STATE.json` and `DECISIONS.md` on main.
- Treat that audit as a claim to verify, not as truth. Its own critic left these gaps open:
  1. `AUDIT_R14.md` is stale against the r14 tree (it says "not built" for files that exist).
  2. The fix gates are called "pre-stated", but file mtimes contradict that.
  3. `PIPELINE_R14.md` contradicts itself (sections 0.3, 2.2, 10 and 6.4).
  4. The browser leg of the planner ablation is not concrete: `realplayer14/control.py` cannot resolve `trig:`/`a1:` arms.
- Never touch RP13, the registered browser test of candidate r11c on week 2023-12-01..07. Status at 2026-11-03 14:30Z: stopped by the owner under Amendment RP13-2 (`pipeline/AMENDMENT_RP13_2.md`, commit 829b5bc): the analysed sample is the 4900 pushed windows of machines 0..6, 9..50; all worker sessions are archived; the coordinator (session_01N7LgNujEPt2h6HbLCt3xfW) is running the one final analysis (`gate_r13.py final`) and will commit `p13_runs/sealed_rp13/final.json` and a LEDGER `result` line. Its files, locks and shards are off limits; read only the committed `final.json`, the LEDGER line and `TEST_LOOKS.jsonl` once they exist, and report the result as is. R14's registration must take RP13-2 into account (fewer windows, seed imbalance 1100/1000/900/900/1000).
- The coordinator machine also runs `pipeline/r14/dev_queue.sh` (D3 comparator hardening, D4 TCP_INFO planner). Do not kill it. Read its results when they land.

## 1. Binding rules (verbatim; they override everything)

- Never read confirm or sealed splits during development. Never open the rows of any registered look (`sealed_*`, `p13_runs/sealed_rp13/`, confirm weeks).
- Never rerun a sealed look. Never change a claim after seeing a result.
- Never edit locked files. Check with `python pipeline/lock_rp10.py check`, `python pipeline/lock_s11.py check` and `python pipeline/lock_r13.py check`. All must print OK before and after your work.
- Development uses open data only: rp9 (2024-07, burned), trainsel, TRAIN, dev6 and devcheck if present, and the `realplayer11/runs` pilot rows.
- Before every development run, commit a LEDGER `hypothesis` line with its acceptance rule. After the run, commit a `dev_result` line. A rule written after its result does not count (the previous audit's "pre-stated" problem).
- Avoid `pkill -f` and `pgrep -f`. Make long jobs resumable and detached (`setsid nohup ... &`). Keep one run_in_background wait running so the container is not reclaimed while idle.
- Report failures honestly. Never invent a result.

## 2. Phase A: independent re-audit (workflow: finders, then adversarial verification, then synthesis)

Cover these seven areas plus anything you find. For every existing finding, decide one of: still true, fixed, refuted, or needs-registration. Then look for new ones.
1. Fairness of the comparator pool (fairness-1..10, D1's result): settings, the A1 rule vs the dash.js rule, TTP-MPC, stall-conservative variants, Fugu bias, Pensieve training.
2. Metrics (metrics-1..4): P.1203 inputs (display, ladder, audio, codec, fps), SSIM tables, bitrate inputs. Decide the primary metric set for R14 that is defensible to reviewers.
3. Statistics (statistics-1..8): early-stopping bias, the bootstrap variant, multiplicity, non-inferiority value, seed and machine confounding, the failure rule.
4. Leakage and integrity (leakage-1..6): lock coverage of runtime imports and the segment manifest, gate binding to the lock hash and constants, executable abandoned looks.
5. Planner and candidate (planner-1..5): the planner's share, the browser ablation, missing dev evidence.
6. Real-browser risk (rp13risk-1..6): browser vs simulator gaps; which RP13 tests are at risk and why.
7. Operations (operations-1..7): usage limit, lane failures, profile leaks, disk, logs, restart checks, worker classifier blocks. Also the coordinator-reclaim issue in DECISIONS 2026-11-03.

Verify every finding with at least two independent skeptical verifiers, prompted to refute. Keep a finding only with evidence (file:line, a command and its output). Output `pipeline/AUDIT_R14F.md` (Fable audit) with a findings index, a severity for each, and status vs the Opus audit.

## 3. Phase B: fix everything fixable before registration

- **Documents:** close the 4 open critic gaps. Make `AUDIT_R14.md` and `PIPELINE_R14.md` consistent with the tree, or supersede them clearly with `AUDIT_R14F.md` and `PIPELINE_R14F.md`.
- **Tooling:** finish and harden `gate_r14.py`, `lock_r14.py`, `draw_r14.py`, `claim14.py`, `keeper_r14.sh`, `rp14_*` scripts, `realplayer14/` and `RP14_WORKER.md`. Specifically:
  - arm resolution for the ablation (`trig:<comp>:s<k>`, `a1:<cand>:ml_s<k>`, `a1:ttp_mpc`), with fake-session tests;
  - the failure class on interruptions lines;
  - the p14 glob in `operations_count_interruptions.py`;
  - removing `final_poller.log` from the launch checklist;
  - the gate binding the lock hash and protocol constants;
  - the lock covering every runtime-imported module and the segment manifest;
  - a seed-balanced owner rule;
  - a registered rule for repeated failures;
  - no per-window metrics on stdout.
- **Worker brief:**
  - setup runs first, with no lock check before it, because the media is built by setup;
  - the worker waits only on new log lines;
  - workers never commit, and that is stated so the clean-tree stop hook is answered;
  - the worker ends cleanly on finish.
  - The workers' opening prompt must contain everything they need, because peer messages get blocked by the auto-mode classifier.
- **Protocol** (into the `PREREG_R14.md` draft; do not freeze): the comparator pool (add TTP-MPC and the stall-conservative and dash.js-rule variants per D1/D3), the primary metrics (P.1203 on the study's own ladder at 1080p with explicit audio, or drop P.1203 from the primary tests), margins and alpha, one fixed-size look, M = 50 as in the browser-run layout below, and the bootstrap seeds. Every choice must follow from dev evidence only and be written before any R14 draw.
- **Browser-run layout (owner's requirement, 2026-11-03).** The account runs at most 50 cloud sessions at once, coordinator included; observed twice, with 49 workers plus the coordinator. Queued sessions never start on their own. The R14 browser look therefore uses exactly 50 machines, with no queue:
  - **Machines:** M = 50. The coordinator plays machine 0 itself, and 49 Haiku worker sessions play K = 1..49. This reverses the RP13-1 rule that the coordinator plays nothing, so it must be written into PREREG_R14 before the draw.
  - **Windows:** 6000/50 = 120 windows per machine, in 2 segments of 60 (`PUSH_EVERY = 3000`). Owner rule `owner(i) = (i // 5) % 50`, so every machine plays all 5 ML seeds. Lanes stay at 8.
  - **Coordinator duties:** while it plays, the coordinator runs no CPU-heavy job (no dev queue, no simulator, no heavy workflows), only its keeper, the final poller and light checks. It keeps a run_in_background wait running so its container is not reclaimed, and after a restart it restarts its own keeper (a `rpX_m0_restore.sh` with the Chromium/mahimahi/rp-user checks).
  - **Free slots before launch:** every other session must be archived first (the Fable session included, or it takes a slot and leaves only 48 workers), so that all 50 are free. The launch check counts running sessions and refuses unless 49 slots are free.
  - **Launch and replacement:** create the 49 workers in batches of 10, and check each one reaches running with setup started within 15 minutes. Archive and recreate any session that is still pending or blocked by the classifier; never wait for a pending session to start. Each worker's opening prompt holds the whole brief, and peer messages are only for one-line status.
  - **During the run:** archive each worker as it finishes, to keep the slot accounting clean.
  - **Tooling:** implement this in `gate_r14.py` (constants, owner rule, segment 60), `RP14_WORKER.md`, `launch_checklist_r14.md` and `rp14_m0_restore.sh`. Test it with the gate self-test, which must show equal loads and whole segments for M = 50.
- **Candidate:** try to improve r11c on dev data only. Each attempt gets a LEDGER hypothesis and an acceptance rule committed before its run. The brief's rule: "does not lose any primary test r11c wins and improves the weakest margins". Targets the evidence supports:
  - stalls vs stall-conservative RobustMPC and BOLA;
  - quality on the 1080p ladder without a stall cost (D2 failed its stall guard; find out why);
  - false abandonments in the real browser.
  
  If nothing passes, r11c stays, and you say so.

## 4. Phase C: tests (all must pass before you report ready)

- **Self-tests:** `python pipeline/r14/gate_r14_selftest.py`, `pipeline/r14/test_comparator14.py`, `pipeline/r14/test_from_findings14.py`, the `realplayer14/tests`, the keeper and kill self-tests, the import-graph test (`import_graph.py`, every runtime import is locked), and `prereg14_check.py` on the draft. Add tests for everything you fix. Record each command and its output in `pipeline/r14f/TESTS.md`.
- **Lock checks:** `lock_rp10.py`, `lock_s11.py` and `lock_r13.py check` must print OK, both before and after your work.
- **Simulator dev runs** (rp9 burned week and trainsel; resumable, detached, nice 19): the full candidate vs the R14 pool with the R14 metric set, 5 seeds, with the acceptance rule committed first. Use `--workers` within the machine's 4 cores. Do not overload the coordinator while the D3/D4 queue runs; queue behind it, or use a runner session with its own machine.
- **Browser pilot** (development, RP9 week only, never the RP13 or R14 weeks): only after RP13's workers are finished. Use realplayer14 on 1–2 Haiku worker sessions, with the full brief in their opening prompt. Run 40–240 windows to validate harness fixes, the ablation arms and timing parity against realplayer13. If a pilot is impossible (capacity, limits), say so.
- **Report what failed:** for each failed test, the root cause, the fix and the rerun. If the same failure happens three times, record it as a blocker in `STATE.json`.

## 5. Deliverables and success criteria

- `pipeline/AUDIT_R14F.md`, `pipeline/PIPELINE_R14F.md`, `pipeline/r14f/` (fix notes and tests), the updated `pipeline/r14/` tooling, the `PREREG_R14.md` draft marked "DRAFT, not frozen", `pipeline/r14f/TESTS.md`, and LEDGER hypothesis and dev_result lines.
- Success means all of these hold:
  - every finding has a status with evidence;
  - every fixable item is fixed and covered by a passing test;
  - all self-tests and lock checks pass;
  - the dev runs are done and scored under rules committed before them;
  - the R14 draft passes `prereg14_check.py` with no TODO;
  - the open questions for the owner are listed.
- **End with a short report to the owner** covering:
  - what you audited and found (new vs the Opus audit);
  - what you fixed (commits);
  - which tests passed (names and commits) and which failed, and why;
  - whether a candidate beats r11c on dev data;
  - the exact R14 freeze, draw, look and browser plan with its estimated time and session cost;
  - what needs the owner's yes (freezing R14, the draw, launching workers, any upload).

## 6. Operations

- Model policy: Fable for this session. Subagents: Opus for verification and design, Sonnet for implementation and tests, Haiku for mechanical checks and worker sessions.
- Commit `STATE.json` (phase, milestone, open failures, detached jobs, next action) before every long step. Re-arm a self check-in about every 60 minutes (send_later). Report to the owner about every 3 hours in at most 8 lines, times in UTC+2.
- The RP13 workers are archived, so the 5-hour limit can no longer stop them; still keep tokens lean, the coordinator and the D3/D4 queue depend on this account. If a usage limit hits, wait for the reset and resume from the workflow journal or STATE.json.

## 7. Owner's requirement added 2026-11-03 16:35Z: default, generic comparator code
Every comparator in the R14 pool runs its reference implementation with its default parameters, through one generic adapter shared by all comparators. No per-comparator tuning on our development data; no setting chosen because of how the ML fares against it. The comparators' abandonment behaviour is their published default (dash.js AbandonRequestsRule for the dash.js-family rules), not a variant of ours. Parameters with no published default are fixed before the draw and disclosed in PREREG_R14. The D1/D3 "stall-conservative" and "send-time buffer" variants stay descriptive arms. Write this into PREREG_R14 (pool section) and make `comparator14.py` / the gate enforce it (one build path, parameters from a committed defaults table with the source of each default cited).
Clarification (16:40Z): the comparators are the real-world released code, unmodified; the only system we build is our ML. Fugu = the released Puffer/Fugu code; dash.js-family rules (BOLA, throughput/BBA-like, abandonment) = dash.js's own code and defaults; MPC/RobustMPC = the authors' released code where it exists, else the published algorithm with its paper defaults, disclosed; Pensieve = the authors' released model, or it leaves the registered pool and our re-implementation becomes a disclosed descriptive arm. "Comparator + ML trigger" arms are not comparators and never enter the registered pool. A wrapper may only connect the unmodified code to the harness (I/O, timing); it never changes a decision. Audit the current pool against this rule and list, per comparator, what is released code and what is ours.
