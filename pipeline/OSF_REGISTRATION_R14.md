# OSF preregistration of R14 (the next pre-registered test of FC-ABR): template filled from PREREG_R13.md, with placeholders

Prepared 2026-11-02 for the owner. It follows the question list of the OSF "Preregistration" template (Study
Information, Design Plan, Sampling Plan, Variables, Analysis Plan, Other) as recalled; the template could not be
opened in this session (osf.io and help.osf.io were outside the session's allowed network domains), so **check every
question title against the live form** and move text where the form differs. Everything in angle brackets is a
placeholder for a value R14 has not frozen yet; everything else is R13's registered design (`pipeline/PREREG_R13.md`,
`R13_DESIGN.md`, `claim13.py`, `gate_r13.py`, `draw_r13.py`), which R14 inherits unless `PREREG_R14.md` says
otherwise. Nothing here is a result. The R14 audit (`pipeline/AUDIT_PROMPT_R14.md`) was running on this worktree when
this file was written and had produced no `PREREG_R14.md` yet.

## 0. Procedure: register on OSF before the draw (binding order)

1. **Freeze.** Write `pipeline/PREREG_R14.md` (final text), the candidate spec, `claim14.py` (or the statement that
   `claim13.py` is reused unchanged), `gate_r14.py`, `draw_r14.py`, `lock_r14.py`; run
   `python pipeline/lock_r14.py write "<reason>"`; commit and push. Record the commit hash and `R14.lock`'s sha256
   (`sha256sum pipeline/R14.lock`); they go into the OSF form (section 7 below).
2. **Register on OSF** (web interface only; no API): on `https://osf.io`, in the project for FC-ABR (create it if
   needed), open the "Registrations" tab, "New registration", choose the "OSF Preregistration" template, paste the
   answers below with the placeholders resolved, attach or link `PREREG_R14.md`, `R14.lock` and the LEDGER freeze
   entry, review, and submit ("Register"). Choose "make the registration public immediately" unless the owner
   wants an embargo (OSF allows a timed embargo); a public registration gets a persistent URL (`https://osf.io/<id>`)
   and a DOI. OSF registrations are frozen snapshots and cannot be edited; a short withdrawal window exists after
   submission (recalled as 48 hours; verify on the site) and must not be used. If a correction is needed, make a
   new registration that links the old one, and write an amendment in the repository as for R13.
3. **Record the registration in the LEDGER before anything else happens:** append to `pipeline/LEDGER.jsonl`
   `{"event": "osf_registration", "prereg": "PREREG_R14", "utc": "<now, UTC>", "osf_url": "https://osf.io/<id>",
   "osf_registered_utc": "<the timestamp OSF shows>", "lock_sha256": "<R14.lock sha256>", "commit": "<hash of step 1>"}`;
   commit and push. Also write the OSF URL into `PREREG_R14.md`'s header only if the lock is then re-written and the
   re-lock is logged (simpler: leave `PREREG_R14.md` unchanged and keep the URL in the LEDGER and the final report).
4. **Draw.** Only now `python pipeline/draw_r14.py` (seed written in `PREREG_R14.md`, file metadata only);
   commit `p14_runs/draw_r14.json`.
5. **Log and run** each look with the R14 gate exactly as R13: `log-sim confirm14` -> commit, push -> `sim confirm14`;
   `log-sim test14` only after a committed `confirm14` PASS; `log-rp` -> commit, push -> workers `shard`, coordinator
   `final`. Every look is committed before it runs and scored once.
6. **After the result,** whatever it is, link the OSF registration from the final report and from the Zenodo deposit
   (`pipeline/zenodo.json`, related identifier placeholder).

---

## Study Information

### 1. Title

Pre-registered test R14 of the FC-ABR machine-learning ABR controller against a professional comparator pool
(Fugu, BBA, MPC, RobustMPC, BOLA, Pensieve-Puffer) in a trace-driven simulator and in a real Chromium browser on
never-read Puffer weeks. `<Adjust if the R14 pool differs.>`

### 2. Authors

`<Owner>` `<affiliation, ORCID>`. Software and runs: the repository `https://github.com/lFalcoNl/fc-abr-ml`
(private at the time of writing). The pre-registration text is `pipeline/PREREG_R14.md` at commit `<hash>`, locked
by `pipeline/R14.lock` (sha256 `<R14.lock sha256>`).

### 3. Description

FC-ABR is a learned adaptive-bitrate controller for DASH video: a dynamic-programming planner with neural
transmission-time prediction, a stall classifier with learned prices, and a learned rule that abandons a segment
download from its in-download progress and refetches a lower rung. The candidate under test is `<r11c unchanged
(pipeline/p11_specs/cand_r11c.json, sha256 12e335a706aa8abc43acd984cded33955889279af8a42e1b901a6625244d8868), or
the R14 successor accepted by the audit on development data: name, file, sha256>`, with five trained seeds
`ml_s0..ml_s4`. The study asks whether this one frozen controller beats every comparator of the pool on every
primary metric, in two environments: a trace-driven simulator (physics v5) and a real Chromium 141.0.7390.37
browser whose network is emulated by mahimahi from the same Puffer traces. The registered record of the earlier
tests (PREREG9 PASS, RP9 FAIL, RP10 PASS, PREREG_R13 simulator looks PASS, RP13 `<pending or its result>`) is in
`pipeline/TEST_LOOKS.jsonl` and `pipeline/FINAL_REPORT_2026.md`; R14 is a new test on new weeks, not a re-run.

### 4. Hypotheses

All hypotheses are directional and are tested per comparator and per metric; the registered claim is the
intersection of every test (intersection-union: PASS only if all pass). Comparators: `<Fugu, BBA, MPC, RobustMPC,
BOLA, Pensieve-Puffer, as R13; adjust if R14 changes the pool>`.

- **H1 (simulator, per look):** for the 5-seed mean and for each seed alone, against each comparator, the ML is
  superior on linear QoE, rebuffer time, rebuffer ratio, stall count, longest stall, stalled share and ITU-T P.1203,
  and non-inferior on startup (margin max(10% of the comparator's mean, 0.25 s)), bitrate (2% of its mean) and mean
  SSIM (0.2 dB): 10 tests x 6 comparators x 6 units = 360 tests per look, on `confirm14` and then on `test14`.
- **H2 (real browser):** the ML slot (window i plays seed i mod 5) against each comparator, the same 10 tests:
  60 tests, one analysis of all windows.
- **Secondary (reported in full, not decisive):** Puffer's SSIM-QoE (Fugu's own objective, which the ML is expected
  to lose to Fugu, as disclosed in `R13_DESIGN.md` section 4) and SSIM variation; the second bootstrap seed; the
  simulator's score of the browser windows; `<any secondary arm the R14 audit registers, e.g. "comparator + ML
  trigger" or a Fugu-linear variant>`.

`<If PREREG_R14.md changes the primary list, margins or alpha, replace H1/H2 with its section 3 verbatim.>`

## Design Plan

### 5. Study type

Other: a computational experiment. Every controller plays every sampled network window (trace-driven simulation;
emulated-network replay in a real browser). No human participants.

### 6. Blinding

No blinding in the template's sense (no human subjects). The functional equivalent, enforced by code: the test
weeks are drawn after the protocol, candidate and code are frozen and hashed; no person or program reads a test
week before its own look; the gate refuses to run unless the look was logged in the committed record for the
frozen candidate's sha256; rows are written but not read until the one analysis; a stopped look burns its week.

### 7. Is there any additional blinding in this study?

The investigators do not see any per-window number of a sealed week before the analysis; the pre-registered
analysis is computed and committed by the gate in one step with its inputs (`gate_r14.py`, as `gate_r13.py`).

### 8. Study design

Within-window, fully paired. Unit: one 240 s network window (PREREG4's trace rule, `pipeline/puffer6.py`,
hash order). Arms: the ML (five seeds) and the comparators; every arm plays every window. Simulator: the five seeds
and the pool on every window of the week. Browser: on window i the ML slot plays seed i mod 5; every comparator plays
the same window on the same lane of the same machine, back to back, in a per-window order drawn from a fixed seed
(`<order seed>`, 13052 in R13). Comparators run with the player's standard abandonment rule A1; the ML runs its own
rule. Fugu reads the segment server's real TCP_INFO in the browser and a trace-based estimate in the simulator
(disclosed limit, `R13_DESIGN.md` 2d). Weeks: `confirm14` (`<1500>` windows) then `test14` (`<3000>`) in the
simulator, `rp14` (`<6000>`) in the browser; three different weeks, so that no week is read before its own look.

### 9. Randomization

- The weeks: `draw_r14.py` shuffles the never-read months of 2022-2024 with `random.Random(<SEED, written in
  PREREG_R14.md before the draw>)` and takes the first months whose days 1-7 all have non-empty `video_sent` and
  `video_acked` files (checked by HTTP HEAD only). Candidates at the time of writing, from `p13_runs/draw_r13.json`
  minus R13's three weeks: 2022-05, 2022-08, 2022-10, 2022-12, 2023-04, 2023-06, 2023-07, 2024-02, 2024-03, 2024-05,
  2024-09, 2024-10, 2024-11, 2024-12, minus any month the R14 audit reads before the freeze `<list them>`.
- The windows: the first N in the trace rule's hash order.
- The per-window play order of the arms on a lane: seeded (`<order seed>`).
- The machine of window i: i mod M (`<M = 10 or 60>`), fixed before play, independent of the trace.
- The ML seed of window i in the browser: i mod 5.
- The bootstrap: seeds `<decide / report, e.g. 14050 / 14051>`, written before the draw.

## Sampling Plan

### 10. Existing data

Registration prior to accessing the data. The Puffer data release exists publicly; the drawn weeks have not been
downloaded or read by anyone on the study; only file sizes (HTTP HEAD) are read by the draw, after this
registration.

### 11. Explanation of existing data

Puffer (Stanford) publishes daily `video_sent` and `video_acked` logs; the study uses 2022-2024. Months
already read by this study (training, development, earlier registrations) are excluded from the draw: 2022-01,
2022-02, 2022-03, 2022-04, 2022-06, 2022-07, 2022-09, 2022-11, 2023-01, 2023-02, 2023-03, 2023-05, 2023-08, 2023-09,
2023-10, 2023-11, 2023-12, 2024-01, 2024-04, 2024-06, 2024-07, 2024-08 (`pipeline/ARTIFACT.md` section 6 lists what
read each). The candidate was trained on TRAIN (2022-01-01..14) and selected on development weeks only
(`pipeline/LEDGER.jsonl`). The investigators have aggregate knowledge of the earlier sealed weeks' results (they are
published in the record) but no knowledge of the R14 weeks.

### 12. Data collection procedures

Only `gate_r14.py` builds or reads the drawn weeks: it streams the seven day files of each week from
`https://storage.googleapis.com/puffer-data-release/<day>/video_sent_<day>.csv` and `video_acked_<day>.csv`
(`<day>` = `YYYY-MM-DDT11_YYYY-MM-DDT11`), applies PREREG4's trace rule (per-second capacity from chunk logs,
240 s windows, hash order), and plays: in the simulator, the five seeds and the pool under physics v5 (fill 0.5)
with Fugu on the trace-estimated TCP_INFO; in the browser, each window's arms on one lane of one machine
(Chromium 141.0.7390.37 headless, mahimahi `mm-delay` at half the window's median RTT and `mm-link` at the trace's
capacity, 200 Mbit/s uplink, drop-tail queue of half a second at the median capacity; the controllers in a
long-lived decision worker per lane). Machines are set up by `rp14_machine_setup.sh` (`<or rp13's>`): mahimahi
f1346c38c415abfc98626dd82450f49a57033603, the pinned Python packages (torch 2.14.1, numpy 2.5.3, scipy 1.18.1,
pandas 3.0.5, itu-p1203 1.11.0), the locked media and Chromium build (binary sha256
85918a9937192b78da8edb51c38a7af4920ac6bd9ba19939ecb0bb724d5a1a95). Rows are appended as windows finish, pushed as
per-machine shards, and merged by the coordinator for the one analysis.

### 13. Sample size

`confirm14`: `<1500>` windows (one week); `test14`: `<3000>` windows (a second week); `rp14`: `<6000>` windows (a
third week), every one played, in the browser by `<10 or 60>` machines with 8 lanes each. Each window pairs the ML
with all `<6>` comparators.

### 14. Sample size rationale

Continuity with the registered design: PREREG9/R13 used 1500 then 3000 simulator windows; RP10 chose 6000 browser
windows from RP9's observed real margins (PREREG_RP10.md section 0: the weakest QoE and stall tests near z = 2.9 on
3000 windows, about z = 4.0 on 6000 for a week like RP9's). R13 kept 6000 with a single analysis. `<Owner: add the
R14-specific statement, e.g. the thinnest expected margins from the audit's development-data risk analysis (the
stall tests against RobustMPC and BBA, P.1203 against Fugu/BBA, mean SSIM against Fugu) and the implied power at
6000 windows; state that the projection assumes a week like the development weeks and is not a guarantee.>`

### 15. Stopping rule

Simulator: `test14` runs only after a committed `confirm14` PASS; each look is played once in full and scored once.
Browser: no interim look and no early stopping; the one analysis runs only when all `<6000>` windows are present
(`claim.final` refuses fewer). A look stopped before its result (by failure or by the owner) is recorded in the
LEDGER, is never resumed into an analysis unless the gate's resumable play finishes it unseen, and otherwise burns
its week. Operational restarts replay a window in flight from scratch, unseen.

## Variables

### 16. Manipulated variables

The controller playing the window (the ML with its own abandonment rule; each comparator with rule A1) and the
environment (simulator; real browser). Nothing about the network window is manipulated: the same trace drives every
arm.

### 17. Measured variables

Per window and arm, as produced by the locked metrics code (`abr.eval.metrics`, `extra_metrics`, `pipeline/metrics13.py`):
linear QoE (`qoe_lin`), rebuffer time (`rebuffer_s`), rebuffer ratio, stall count, longest stall, stalled (1 if the
window had a stall), startup time, mean bitrate, ITU-T P.1203 mode 0 MOS (`p1203`, reference implementation
itu-p1203 1.11.0), mean SSIM in dB (`ssim_db`, from the per-segment SSIM table `p13/ssim_ladder.json`), SSIM-QoE
(`ssim_qoe`) and SSIM variation (`ssim_var_db`). Also recorded, not tested: abandonments, switches, browser hiccups,
the simulator's metrics of the same browser window, machine and lane, interruptions (ops logs).

### 18. Indices

Linear QoE per the study's locked definition (Yin et al.'s linear form with the study's weights; see
`abr_v2/src/abr/eval/metrics.py`). SSIM-QoE per chunk = SSIM dB - |SSIM change| - 20 x rebuffer s, averaged over
chunks (Puffer's and Fugu's objective; `metrics13.py`). The paired per-window difference ML minus comparator (or
comparator minus ML for lower-is-better metrics) is the quantity tested. Simulator units: the per-window mean of the
five seeds ("mean") and each seed alone ("s0".."s4").

## Analysis Plan

### 19. Statistical models

For each (unit, comparator, metric): the one-sided recording-clustered paired bootstrap of the mean per-window
difference (`pipeline/common.clustered_bootstrap`: clusters = Puffer recordings via `recording_of(name)`;
10,000 cluster resamples with `numpy.random.default_rng(seed)`; p = (1 + number of resampled means at or below the
boundary) / 10,001). Superiority boundary 0; non-inferiority boundary -margin with margin = max(10% of the
comparator's mean, 0.25 s) for startup, 2% of the comparator's mean for bitrate, 0.2 dB for mean SSIM. A test
passes when p < alpha and the observed mean is on the right side of the boundary. Seed `<14050>` decides; seed
`<14051>` is reported.

### 20. Transformations

None beyond the metric definitions above. No winsorizing, no log transform, no outlier removal.

### 21. Inference criteria

One-sided alpha 0.05 for every test, no multiplicity correction: the claim is the intersection of all tests
(an intersection-union test, which controls the familywise error of the joint claim at alpha). Simulator: PASS
only if all 360 tests of a look pass; `test14` runs only after `confirm14` PASS. Browser: PASS only if all 60 tests
pass in the one analysis. Anything else is FAIL and is reported as such; the claim is not changed after a result.

### 22. Data exclusion

None at analysis time: every drawn window is played and analysed. Windows are defined before play by the fixed
trace rule (sessions cut into 240 s windows, the first N in hash order); that rule, not the outcome, decides what
enters. The gate refuses a row whose window identity does not match the week (`check_identity`) and a shard that
holds another machine's window; such rows are not analysed and the condition is reported.

### 23. Missing data

The analysis does not run while any window is missing (the gate reports the count and changes nothing). A window
lost to an operational failure (lane crash, container restart) is replayed from scratch, unseen; a session that the
player could not complete is retried by the harness and, if it still fails, reported as an interruption and the
window replayed. There is therefore no imputation.

### 24. Exploratory analysis

Reported but not decisive: the secondary metrics (SSIM-QoE, SSIM variation), the second bootstrap seed, the
simulator's score of the browser windows, per-machine descriptive checks (real minus simulated QoE, hiccups, CPU
load), every interruption from the ops logs, and the development-data ablations the R14 audit defines (planner +
A1 vs TTP-MPC/Fugu + ML trigger vs full ML). Exploratory results are labelled as such in the report.

## Other

### 25. Other

- **Frozen artefacts (fill at step 1):** `PREREG_R14.md` at commit `<hash>`; `R14.lock` sha256 `<...>`; candidate
  file and sha256 `<...>`; `claim14.py`/`claim13.py` sha256 `<...>`; the comparator pool spec (`specs13.py` or
  `specs14.py`) sha256 `<...>`; draw seed `<...>`; bootstrap seeds `<decide/report>`; order seed `<...>`; machines
  `<M>`, lanes 8, segment size `<50 windows per machine>`.
- **Integrity chain:** as R13 (`pipeline/ARTIFACT.md` section 7): lock -> OSF registration -> LEDGER entry -> draw ->
  look logged and committed -> gate checks (all locks, committed look for the candidate's sha256 and the draw's
  sha256, no final result) -> play once -> score once -> result and rows committed together. Any deviation is an
  amendment written before it takes effect, logged in the LEDGER with the changed files, and disclosed in the report.
- **Known conflicts disclosed in advance:** the ML is expected to lose Puffer's SSIM-QoE to Fugu (secondary); the
  simulator's Fugu uses an estimated TCP_INFO; the comparators run under rule A1 while the ML runs its own rule; the
  browser media is a decode-light stand-in with a measured SSIM table; one week per test; emulated network.
- **Data terms:** `<Owner: the Puffer terms of use and requested citation, verbatim, with retrieval date>`.
- **Reporting commitment:** the decision, every primary and secondary test with difference, CI and p, the second
  seed, per-controller means in both environments, every interruption and deviation, and the limits, whatever the
  result (`FINAL_REPORT_2026.md` will be updated; failures stay in the record as for RP1, PREREG8C/8D and RP9).
