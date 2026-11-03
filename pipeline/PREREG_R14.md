# PREREG_R14: DRAFT, not frozen (registers nothing; stage 0 must settle every decision marked `[[Dn ...]]` before the freeze)

**Status: DRAFT SKELETON, written 2026-11-03 under `pipeline/r14/`. It registers nothing.** It becomes `pipeline/PREREG_R14.md`
in the freeze commit (PIPELINE_R14.md section 0.3) and is binding only from the commit that writes `R14.lock`
(PIPELINE_R14.md section 2.3), which comes before any R14 week is drawn. Structure and numbering follow `PREREG_R13.md`
(sections 0-6) and the decision list D1-D12 of `PIPELINE_R14.md` section 2.1. Source of every proposal below: the sections
of `AUDIT_R14.md` and `PIPELINE_R14.md` named in the "Source" column; those were read for this skeleton, **the numbers in
them were not re-derived here** ("not verified" unless a command is given).

How to read the markers. `[[Dn: ...]]` is an **open decision**: a sentence that must be replaced by the decision, with
the stage-0 evidence behind it. `(default: ...)` is what the skeleton proposes if stage 0 produces nothing better; a
default is a proposal, not a decision. The freeze is refused (checklist item 15a) while
`python3 pipeline/r14/prereg14_check.py pipeline/r14/PREREG_R14.md` reports any `[[D` marker, a missing D1-D12, or a
constant in section 8 that differs from `gate_r14.py` / `claim14.py`.

## Decision register: what stage 0 must settle (D1-D12)

| # | decision | stage-0 evidence that settles it | default if no evidence | source |
|---|---|---|---|---|
| D1 | the candidate: spec path, sha256, every model file | the brief's acceptance rule on development data: a successor must not lose any primary test r11c wins and must improve the weakest margins (`AUDIT_PROMPT_R14.md:99-100`) | r11c (`p11_specs/cand_r11c.json`, sha256 `12e335a706aa8abc...` = `R13.lock:158`), because `AUDIT_R14.md` section 8 accepts no fix | `AUDIT_R14.md` 8 |
| D2 | the pool: R13's six plus TTP-MPC; is P.1203 vs TTP-MPC superiority or non-inferiority (and with what margin)? | the full-pool run on RP9-week rows: ML minus TTP-MPC on P.1203 (the audit quotes +0.0039, p 0.062, a simulator tie: not re-derived here) | TTP-MPC in the pool; P.1203 against it **non-inferiority** with the margin written in section 3 | fairness-4, `fix_comparator_hardening.md` 0.1 |
| D3 | comparator settings: QoE-max setting **and** the pre-stated stall-conservative setting, or a Pareto claim | `exp_from_findings.py --run --stage arms` and `exp_comparator_hardening.py --full --go` (ML vs `from_findings14.CONSERVATIVE` settings under physics v5) | register both settings per planning comparator; claim = beats both, else state Pareto dominance | fairness-1 |
| D4 | the comparators' abandonment rule: A1 labelled as the study's rule; optional dash.js-faithful arm | the dash.js arm (`from_findings14.make_fetch_dashjs`) in the simulator | A1, labelled "the study's rule (not dash.js's)"; dash.js arm = disclosed secondary | fairness-2 |
| D5 | the primary list per comparator, margins | none new (R13: 7 superiority + 3 non-inferiority per comparator, `claim13.py:27-30`) | R13's list unchanged; margins unchanged | `PREREG_R13.md` section 3 |
| D6 | secondary tests and descriptive arms | planner ablation (`planner_ablation.py play --split rp9 --arms all`) | SSIM-QoE and SSIM variation (secondary, as R13) plus the descriptive arms "comparator + ML trigger" and "ML planner + A1" (not superiority tests) | fairness-5, planner-1 |
| D7 | the P.1203 input: one input on the study's own ladder, display, audio | the full-pool browser pilot on RP9-week windows (`realplayer13/pilot13.py --windows step10`, committed rows); `from_findings14.p1203_variants` | 1080p display, study ladder resolutions, explicit constant audio; the 4K input as a sensitivity | metrics-1, metrics-2 |
| D8 | the statistic and the seeds | none new | recording-clustered paired bootstrap, 10,000 resamples, one-sided, intersection-union, alpha 0.05; decide seed 14050, report seed 14051 | `PREREG_R13.md:46-51` |
| D9 | the looks | none new | `confirm14` 1500 -> `test14` 3000 (only after a committed confirm PASS) -> `rp14` 6000; one fixed-size look each; no interim | brief stages 3-4, statistics-1 |
| D10 | execution constants: M, owner rule, segments, lanes, ORDER_SEED, Chromium, harness | the wall-time table (PIPELINE_R14 0.2) against account capacity (launch checklist A3) | M = 12 (must divide 120; 10-12 recommended); owner `(i // 5) % M`; `PUSH_EVERY = 50 M`; 8 lanes; ORDER_SEED 14052 | PIPELINE_R14 0.2 |
| D11 | the rule for a window that fails N times | the lane-retry wiring of `realplayer14` and the failure count in the pilot | the window leaves all slots and is disclosed; at most `MAX_EXCLUDED` windows; worst-case-ML imputation reported as a sensitivity | statistics-8 |
| D12 | the standing rules | none new | `PREREG_R13.md` section 6, plus: gates refuse an abandoned look; a changed gate constant needs a committed amendment first | leakage-5 |

## 0. Why

[[D12: one paragraph. What R13 left open (RP13 browser test: state in one sentence whether its final analysis was on `main`
at the freeze, PIPELINE_R14 section 2.4 item 4 says RP13 must have its final analysis or be closed by a LEDGER event), what
the audit found (`AUDIT_R14.md` summary), and that R14 changes the protocol, not the claim's direction.]]

The owner's requirement is unchanged from `PREREG_R13.md` section 0: one clean winning algorithm, approved by long tests
against a professional pool that includes the real Fugu, in a trace-driven simulator and in a real browser.

## 1. Candidate [[D1]]

[[D1: candidate name, `p11_specs/cand_r11c.json` or `p14_specs/cand_<name>.json`, its sha256, and the sha256 of every
model file it loads (trigger `p9_models/abandon9c_s0-4.pt`, stall classifier `p10_models/stall10_s0-4.pt`, planner
`p8_models/rc8_g8c_s0-4.pt`, TTP `p8_models/ttp8_parity_s5-9.npz`, per `PIPELINE_R14.md` header). The same frozen candidate
plays the simulator looks and the browser test. If a successor was accepted, the stage-0 LEDGER `dev_result` lines that show
the acceptance rule was met; if not, the sentence "r11c stays the candidate because no fix was accepted".]]

## 2. Pool, comparators and players

- **Pool [[D2]]:** R13's six (`specs13.POOL`: Fugu, BBA, MPC, RobustMPC, BOLA, Pensieve-Puffer) plus TTP-MPC
  (frozen PREREG9 setting; roster label: [[D2: label as `claim14.EXTRA_COMPARATORS` and the harness `COMPARATORS` carry it]]).
- **Settings [[D3]]:** [[D3: for MPC, RobustMPC and BOLA the QoE-max setting and the stall-conservative setting chosen by the
  pre-stated rule (lowest development stalled share within 1.0 QoE of the QoE-max point), both registered; and whether the
  claim is "beats both" or "Pareto dominance".]]
- **Abandonment [[D4]]:** the comparators play with rule A1, described as the study's rule. [[D4: whether the dash.js-faithful
  arm is played, and as what (secondary, descriptive).]]
- **Simulator:** physics v5 (fill 0.5), Fugu on the trace-estimated TCP_INFO (`fugu13.SimTCP`), as R13.
- **Browser:** `realplayer14` (R13's harness plus the operations fixes of `PIPELINE_R14.md` 6.3), Chromium 141.0.7390.37
  (sha256 `85918a99...a1a95`, `keeper_r14.sh` `CHROME_SHA`), mahimahi f1346c3, the locked media.

## 3. Claim (`claim14.py`)

Primary tests per comparator [[D5]] (R13's list, unchanged unless D2/D3 say otherwise):
- **superiority:** linear QoE, rebuffer time, rebuffer ratio, stall count, longest stall, stalled share, ITU-T P.1203
  (mode 0) [[D2: except the (comparator, metric) pairs in `claim14.NI_OVERRIDES`, tested as non-inferiority with the margin
  written here]];
- **non-inferiority:** startup (margin max(10% of the comparator's mean, 0.25 s)), bitrate (2% of its mean), mean SSIM
  (0.2 dB).

**Secondary [[D6]]** (reported in full, not decisive): Puffer's SSIM-QoE and SSIM variation; [[D6: the descriptive arms
"comparator + ML trigger" and "ML planner + A1": which rows, which metrics, reported as differences with CI and no pass/fail]].

**P.1203 input [[D7]]:** [[D7: the exact input: display, per-rung resolution on the study's ladder, audio assumption, and
which variant is primary; the 4K variant as sensitivity.]]

**Statistic [[D8]]:** one-sided recording-clustered paired bootstrap (`common.clustered_bootstrap`, 10,000 resamples),
intersection-union, alpha 0.05. Bootstrap seeds: decide `claim14.SEED_DECIDE`, report `claim14.SEED_REPORT` (section 8).
A p at the bootstrap floor is shown as "p < 1/10001" (`claim14.format_p`).
- **Simulator:** units = the 5-seed mean and each seed, each against each comparator, alpha 0.05:
  6 units x [[D2: number of comparators]] x 10 tests per look.
- **Browser:** the ML slot (window i plays seed `i % 5`) against each comparator, alpha 0.05, one analysis of all 6000
  windows: [[D2: number of comparators]] x 10 tests.

## 4. Data (`draw_r14.py`)

Three weeks drawn after the lock, from the never-read months only; file metadata only. `draw_r14.py` rebuilds the
excluded list from the repository on every run (`PIPELINE_R14.md` section 3). The first three complete months in the
shuffled order give `confirm14` (1500 windows), `test14` (3000) and `rp14` (6000). Draw seed: `draw_r14.SEED`, committed
before the draw (section 8). Windows in hash order (PREREG4's trace rule, `puffer6`). Only `gate_r14.py` builds or reads them.
[[D12: the sha256 of the excluded list and the number of never-read months, printed by `draw_r14.py --list-excluded` at the
freeze (PIPELINE_R14 section 3 gives 14 never-read months and sha256 starting 63757e788cffd372 on main at 36ea42a, as of
2026-11-03; re-run and paste).]]

## 5. Execution (`gate_r14.py`)

- **Simulator:** `sim confirm14`, then `sim test14` only after a committed confirm14 PASS. Each look is logged (once) and
  committed before it runs, played once, scored and committed at once. The look is bound to the lock hash and constants.
- **Browser [[D10]]:** M worker sessions, the coordinating session plays nothing and runs only `rp14_final_poller.sh`
  (writes only `coordinator.log`). Window i is played by worker `owner(i) = (i // 5) % M`, 8 lanes per machine, in segments
  of 50 windows per machine (`PUSH_EVERY = 50 M`), each segment's rows, player logs, `interruptions.log` and `heartbeat`
  pushed to `p14_runs/sealed_rp14/shards/mK.*`. Every window is played; no early stopping; the one final analysis runs when
  all windows are accounted for. Every slot of a window is played back to back on one machine, so every paired difference is
  within-machine. A window in flight at an interruption replays from scratch.
- **Failed windows [[D11]]:** [[D11: N, the number of whole-window retries; MAX_EXCLUDED; the primary rule (the failed window
  leaves ML and every comparator slot, and is listed); the sensitivity (ML slot worst-case, `claim14.final_sensitivity`).]]
- **Operations:** machine setup `rp14_machine_setup.sh`, keeper `keeper_r14.sh K` (3-hour build allowance, 45-minute stall
  rule counted from when the week appears, profile cleanup, pre-start checks), kill `rp14_kill.py`, coordinator restore
  `rp14_m0_restore.sh`, status `rp14_status.sh`, worker instructions `RP14_WORKER.md`, launch checklist
  `launch_checklist_r14.md` (capacity before sessions). None changes a registered quantity.

## 6. Rules [[D12]]

No row is inspected before its analysis; no look is rerun; the claim is not changed after any result; locked files are not
edited (`python pipeline/lock_r14.py check`, which includes the import-graph test). Any deviation is an amendment
(`AMENDMENT_RP14_n.md` plus a LEDGER `amendment` event, and for a gate constant a committed `amendment` line in
`TEST_LOOKS.jsonl` naming the new values and lock hash) written before it takes effect. A gate refuses an abandoned look.
Failures are reported honestly in the LEDGER and in the report.

## 7. What this registration does not claim

[[D12: the limits list the report must carry, from `PIPELINE_R14.md` section 7: A1 vs dash.js; QoE-tuned comparator
settings; the P.1203 input and audio; Pensieve as an A2C re-implementation; the physics label of each simulator column;
the early-stop caveat on RP10; superiority and non-inferiority counted separately; the comparators' unexplained
simulator-to-browser gap.]]

## 8. Constants (checked against the code by `prereg14_check.py`)

```
PREREG_CONSTANTS
machines = [[D10]]
push_every = [[D10]]
order_seed = [[D10]]
lanes = 8
rp_windows = 6000
confirm_windows = 1500
test_windows = 3000
bootstrap_seed_decide = [[D8]]
bootstrap_seed_report = [[D8]]
alpha = 0.05
candidate = [[D1]]
```
