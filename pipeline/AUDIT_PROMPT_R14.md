# Prompt: independent audit of FC-ABR — what is wrong, why the ML could fail to win, all fixes, full test pipeline

Paste everything below the line into a fresh Claude Code session on `lFalcoNl/fc-abr-ml` (branch `main`).

---

You are an independent auditor and research engineer for the ABR project in this repository. The owner's goal is one
clean machine-learning ABR controller that beats a professional pool of comparators on every primary metric, proven by
pre-registered tests on never-read data, in a trace-driven simulator AND in a real Chromium browser. Your job: find
everything that is wrong or weak, explain exactly why the ML could fail to win or has lost where it lost, deliver the
fixes, and define the complete test pipeline that proves the final version. Work on the branch `claude/r14-audit`
(create it from `main`). Report failures honestly; never tune the story to the data.

## 1. Read first (in this order)

- `pipeline/FINAL_REPORT_2026.md`: the current verdict and the full record of registered tests, failures included.
- `pipeline/PARTB8_REPORT.md` sections 8-11: the controller, R9-R11 research, RP9 (FAIL 47/48), RP10 (PASS 48/48).
- `pipeline/R13_DESIGN.md`, `pipeline/PREREG_R13.md`, `pipeline/RP13_WORKER.md`: the new pool (real Fugu, BBA, MPC,
  RobustMPC, BOLA, Pensieve-Puffer), the new metrics (linear QoE, P.1203, mean SSIM non-inferiority; SSIM-QoE and
  SSIM variation secondary), confirm13/test13 (PASS 360/360 each), and the browser test RP13 (logged, not yet run).
- `pipeline/LEDGER.jsonl` (every iteration and decision) and `pipeline/TEST_LOOKS.jsonl` (every registered look).
- The candidate: `pipeline/p11_specs/cand_r11c.json` -> `p10_specs/cand_r10b.json`; the rule
  `abr_v2/src/abr/eval/abandon11.py`, `abandon10.py`; the planner `abr_v2/src/abr/policy/rcabr9.py`; stall classifier
  `abr.policy.stallnet`; the triggers `pipeline/p10_models/abandon10_s*.pt`.
- Comparators: `abr_v2/src/abr/policy/fugu*.py` (the Puffer-faithful port), `comparators8.py`, `pipeline/specs8.py`.
- Harness: `realplayer11/` (control.py, server.py, decider.py, harness.py, play.py, player.html); physics
  `abr_v2/src/abr/eval/physics5.py`; data `pipeline/puffer4.py`, `puffer6.py`, `draw*.py`.
- Statistics: `pipeline/ml8.py` (target, bootstrap), `claim_rp9.py`, `claim_rp10.py`, `claim13.py`.
- Ops: `pipeline/rp13_machine_keeper.sh`, `rp13_machine_setup.sh`, `rp13_final_poller.sh`, `rp10_m0_restore.sh`,
  `p11_runs/rp10_ops/m*/interruptions.log`, `p13_runs/rp13_ops/m0/interruptions.log`.

## 2. What is already known (do not rediscover; verify and build on it)

- RP9 (browser, r10b) failed one test: QoE vs TTP-MPC, +0.013, p 0.107. Cause (R11): ~90% of the ML's real
  abandonments were false alarms, because the real player's early download progress is bursty and the trigger was
  trained on the simulator's smooth progress. r11c (trigger threshold x1.5) fixed it: RP10 PASS 48/48.
- Most of the ML's stall advantage comes from its learned abandonment rule, not the planner (PREREG9 ablation:
  comparators given the ML's trigger close most of the stall gap; TTP-MPC6 + trigger nearly ties).
- Against the real Fugu the ML loses on Fugu's own objective, SSIM-QoE (-0.29 on RP9's week, -0.14 on test13), and
  nearly ties BBA on it (-0.002). An SSIM-aware planner could not win SSIM-QoE without dropping linear QoE below
  MPC's: the two objectives conflict. SSIM-QoE is therefore secondary in PREREG_R13, with the conflict disclosed.
- The thinnest primary margins are the stall tests against RobustMPC (RP10: rebuffer time +0.035 s, p 0.0025;
  test13: stall count p 0.031 for one seed).
- In the simulator Fugu's TCP_INFO inputs are estimated from the trace (no real TCP); only the browser has real
  TCP_INFO. The simulator's Fugu TTP under-predicts large chunks by ~25% and was calibrated for it.
- Operations lost more time than science: platform container restarts (dozens), browser "Failed to fetch" lane
  failures (~35 in RP10), a keeper stall rule that killed the first week build, segment tails idling 7 of 8 lanes,
  machine 0's git remote reset by restarts, a platform CA-store step that altered Chromium (restored by sha256), and
  the account's weekly usage limit, which killed all 9 RP13 worker sessions at launch (2026-10-31 18:40 UTC) so that
  RP13 has 0 of 6000 windows after two days.

## 3. Audit tasks (produce `pipeline/AUDIT_R14.md`, one section per item, with evidence: file:line, numbers, commands)

1. **Fairness of the comparison.** Are the comparators run at their best reasonable configuration? Check: dash.js
   rule A1 for all comparators vs the ML's own rule (is the asymmetry disclosed everywhere it matters? should a
   "comparator + ML trigger" arm be a registered secondary test?); MPC/RobustMPC/BOLA parameters and where they were
   tuned (dev data?); Pensieve-Puffer training data and whether it saw any sealed week; the Fugu port's fidelity to
   `puffer.cc` (DP parity test exists; check the TTP training data, the 21 bins, the SSIM objective, the TCP_INFO
   estimate in the simulator); BBA's parameters vs Huang et al. 2014.
2. **Correctness of every metric.** Re-derive linear QoE from rows (QoE = bitrate - 16(rebuffer+startup)/49 -
   switches*size/49), stall metrics, startup, bitrate, P.1203 inputs (`p1203` field, O21 audio warning: is audio
   assumed constant? disclose), SSIM per segment (`realplayer/media` ladder table 14.2-21.0 dB; how was it computed,
   against what reference), SSIM-QoE (Puffer's formula: SSIM dB - |dSSIM| - 20 x stall?). Any metric computed
   differently in the simulator and the browser is a finding.
3. **Statistics.** Check the paired recording-clustered bootstrap (clusters = Puffer recordings; is the clustering
   right for windows cut from one trace?), intersection-union logic, one-sidedness, non-inferiority margins, the
   O'Brien-Fleming spending in RP10 (and that RP13 is a single look at 0.05 with no interim), seed handling (10050 /
   10051; 11050 / 11051), multiplicity across 5 seeds + mean. Find any way a passing result could be an artefact.
4. **Leakage and integrity.** Rebuild the list of Puffer months ever read (draw9/draw_rp9/draw_rp10/draw_s11/draw_r13,
   LEDGER R11-start "rp9 burned", S11 abandoned-unseen) and confirm every sealed week was never read before its look;
   confirm every lock covers every file the gate imports (walk the import graph of gate_r13.py / gate_rp10.py); confirm
   no look was rerun (TEST_LOOKS.jsonl); confirm candidate hashes match across RP10, confirm13, test13, RP13.
5. **Why the ML could still fail RP13 (browser, new pool).** Quantify the risk per primary test using RP10's real
   margins and test13's simulator margins: the RobustMPC and BBA stall tests, the P.1203 superiority vs Fugu/BBA, the
   mean-SSIM non-inferiority (0.2 dB) vs Fugu (which optimizes SSIM). Where is the browser-vs-simulator gap largest?
   Use only development data (the burned weeks `rp9` 2024-07, dev6, devcheck, confirm8/test8 as spent, TRAIN) and the
   existing real-player pilots in `realplayer11/runs`. Never read 2023-12 (RP13's week), 2024-04 (RP10), 2024-08
   (S11), 2023-11 (confirm13), 2023-02 (test13) or any month not in the burned list.
6. **The planner's contribution.** Design and run (dev data) the ablation "ML planner + A1" vs "TTP-MPC + ML trigger"
   vs full ML, in the simulator under physics v5 and in a small browser pilot. If the planner adds little, say so;
   the paper must claim what the evidence supports.
7. **Operations.** Root-cause each failure class and propose a fix with a test: container restarts (restore scripts,
   origin reset, keep-alive), lane failures ("Failed to fetch": is it the segment server, the decider socket, or
   Chromium? reproduce on dev windows; consider a per-session retry inside the lane instead of killing all 8 lanes),
   segment-tail idling (segment size vs lanes), disk growth (/tmp browser profiles), the usage limit (schedule work so
   that worker sessions are created only when the account has capacity; never attempt to circumvent limits).

## 4. Fixes (deliver on the branch, each as its own commit with a LEDGER R14-* entry)

For each proposed fix give: the problem it addresses, the change (new files only; locked files are never edited —
`python pipeline/lock_r13.py check` must stay OK), the development-data evidence (simulator v5 on dev6/devcheck/rp9,
and a browser pilot where the fix touches the real player), the expected effect on each primary test, and the risk.
Candidates to evaluate (not a mandate; drop any that the evidence rejects):
- a trigger trained on REAL browser progress (`realplayer11/runs` observe-only data) with the same threshold policy;
- a planner that takes Fugu's TCP_INFO inputs in the browser (real) and the trace estimate in the simulator;
- an SSIM term in the planner's objective bounded so linear QoE does not fall below TTP-MPC's (report the frontier);
- a better outage forecast (the clairvoyant bound shows the remaining stalls are outage-driven);
- comparator hardening: Fugu with its real SSIM objective AND a Fugu-linear variant as a disclosed extra arm.
A fix is accepted only if, on development data, it does not lose any primary test the current candidate wins and
improves the weakest margins. If no fix is accepted, state that r11c stays the candidate and why.

## 5. Full test pipeline (write `pipeline/PIPELINE_R14.md`; implement the missing scripts)

Stage 0, development (open data only): simulator v5 runs via `pipeline/r11.py`/`r13` runners; browser pilots via
`realplayer11/pilot11.py` on development windows; every iteration logged before its result.
Stage 1, freeze: candidate spec committed; protocol `PREREG_R14.md` with the exact primary/secondary test list,
pool, metrics, margins, alpha, looks, seeds, machines, window->machine rule, segment size; `lock_r14.py write`; the
lock covers the full import graph of the gate (add a test that walks it).
Stage 2, draw: `draw_r14.py` (seed recorded) over never-read months only (exclude every month in the burned list);
metadata-only reads; committed before any data is touched.
Stage 3, simulator: confirm (1500 windows) then test (3000 windows) on two separate never-read weeks, 5 seeds, full
pool, full target; test runs only if confirm passes; one look each; result committed by the gate.
Stage 4, browser: 6000 windows on 10 machines, window i on machine i mod 10, 8 lanes, segments of 50, every window
played, one final analysis at alpha 0.05; machine 0 coordinates and runs `final_poller`; workers follow
`RP14_WORKER.md`; each push is a gate commit; rows never inspected before the final analysis.
Stage 5, report: decision, every test (primary and secondary) with diff/CI/p, second seed, per-controller means in
both environments, every interruption from the ops logs, every deviation, the ablations, and the limits.
Ops requirements for stage 4: keepers with the 3-hour build allowance and the 45-minute stall rule counted from when
the week appears; `rpX_m0_restore.sh`; quick post-restart check (Chromium sha256, mm-link, rp user) before restarting
a keeper; disk cleanup of browser profiles older than 3 hours; worker instructions that forbid commits and rows
inspection; one-line milestone messages only; a launch checklist that verifies account capacity before creating
worker sessions, and a documented resume procedure if sessions are lost.

## 6. Binding rules

Never read confirm or sealed splits during development. Never rerun a sealed look. Never change a claim after seeing a
result. Never edit locked files. Report failures honestly, in the LEDGER and in the report. Avoid `pkill -f`/`pgrep -f`.
Make long jobs resumable and detached. Commit after every step with trailers
"Co-Authored-By: Claude <noreply@anthropic.com>" and "Claude-Session: <this session's URL>". Do not open pull requests.
Deliverables: `pipeline/AUDIT_R14.md`, `pipeline/PIPELINE_R14.md`, fixes with LEDGER R14-* entries, and a one-page
summary at the top of AUDIT_R14.md: what is wrong, why the ML could fail, what to change, what to run.
