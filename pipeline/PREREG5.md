# Pre-registration 5: the frozen c2 controller against equal-startup comparators, on fresh Puffer days

Written 2026-10-17 on the PREREG3 branch after merging the PREREG4 line (`claude/nistall-analysis`). The project owner delegated the loop ("Do what's best", "Do whatever but in the end I should have clean ml code that is dominating others 3 competitors and 5 domination seed test that can be written as publishing", recorded in `LEDGER.jsonl`); the claim below was chosen by the rule written before the sweeps (`LEDGER.jsonl`, 2026-10-17, "claim_rule"). This file is committed and `PREREG5.lock` is written before any comparator is tuned or any candidate scored under it.

## 0. What is closed, what is known

* PREREG3 is closed without a test look (owner's decision, PREREG4 section 0). PREREG4 is closed with a pass of what it registered: c2, QoE non-inferior, five stall metrics superior, startup non-inferior, against TTP-MPC, Pensieve-Puffer and MPC (`SEALED_AUDIT_c2.md`). Its test days (2022-06-01 to 07) are spent.
* The independent review (`REVIEW_PREREG4.md`) found that c2's startup and QoE leads over MPC and TTP-MPC come from a startup rule (the lowest rung until playback starts) that those two comparators did not have. Here every comparator that lacks the rule gets it.
* Loop iteration 3 (TRAIN only, positions 8000 to 8799, which PREREG4 never used) tried to make c2 strictly better than the Fugu approximation (TTP-MPC) on QoE as well as on stalls: the stall-safety quantile (no QoE superiority at any value; best weakest t -1.9), the planning horizon, terminal value and stall-onset cost (all on one quality-versus-stalls curve that meets the Fugu approximation's point and does not pass it), and a re-trained forecaster f2 (train positions 0 to 7999, hidden 384, two DAgger rounds; held-out pinball loss 1.5% lower): weakest t +0.9, still below 1.645. A bound check (the forecast blended with the true future capacity) shows strict dominance needs about 10 to 20% of the oracle's information. By the rule fixed before the sweeps, strict QoE superiority over the Fugu approximation is therefore NOT claimed; it is reported as an exploratory secondary result.
* Not claimed because it is not reachable: fewer stalls than BOLA (bound checks in `FINAL_REPORT.md`, DOM1). BOLA is a secondary result.

## 1. Candidate

c2 of PREREG4, unchanged: the same five forecaster checkpoints (`rc5_f1_s0..s4`, sha256 in `candidates5/c2r.json`), the same settings, run through `abr.policy.rcabr5.RCABR5` at z0 = 5 (a unit test shows it reproduces `abr.policy.rcabr.RCABR` exactly). Nothing is tuned for PREREG5. The candidate file is hashed and the hash goes into every look.

## 2. Comparators

* **TTP-MPC** (the Fugu approximation, `analysis_nistall/AMENDMENT_FUGU.md`) and **MPC**, each wrapped with the ML's startup rule (`startup_fairness.StartupLowest`: the lowest rung while the player has not started playback, otherwise the unchanged controller). Horizon tuned once over the PREREG4 grid {5, 3, 8} on dev-select, by pooled linear QoE, with the rule applied, under the confirmatory physics; then frozen (`pipeline/p4_runs/p5/comparators.json`).
* **Pensieve-Puffer** as trained for PREREG4 (it already plays the lowest rung until playback starts), unchanged.
* The roster and the three-comparator choice follow PREREG4 amendment P4-1. All other baselines, BOLA included, are scored on dev-select and reported in an appendix; they are not part of the claim.

## 3. Claim

For the ML's 5-seed per-window mean (the unit of PREREG3 and PREREG4) **and for each of the 5 training seeds on its own**, against every comparator:

| comparator | linear QoE | five stall metrics | startup |
|---|---|---|---|
| MPC with the startup rule | **superior**: mean(ML - B) > 0 | superior | non-inferior |
| Pensieve-Puffer | **superior** | superior | non-inferior |
| TTP-MPC with the startup rule | **non-inferior**: mean(ML - B) > -0.02 x abs(mean B) | superior | non-inferior |

* Stall metrics: rebuffer time excluding startup, rebuffer ratio, stall count, longest stall, stalled-session share (mean(B - ML) > 0).
* Startup non-inferior: margin max(10% of mean B, 0.25 s).
* Tests: `pipeline/claim5.py`. One-sided recording-clustered paired bootstrap of the window differences, 10,000 resamples, p = (1 + #{bootstrap means <= boundary}) / 10,001, alpha 0.05, intersection-union over all tests, comparators and units (no multiplicity adjustment). The claim holds only if every one of the 3 comparators x 7 tests x 6 units (the mean and 5 seeds) passes.
* Reported and not part of the claim: every other metric, QoE superiority over TTP-MPC with the rule (exploratory), BOLA, the other baselines, scenario breakdowns, the QoE decomposition into quality, rebuffering, smoothness and startup.

## 4. Data

| split | days | windows | use |
|---|---|---|---|
| train | 2022-01-01 to 14 | as PREREG4 | every learned component (unchanged for c2) |
| dev-select | 2022-03-01 to 07 | hash positions 0 to 1499 (PREREG4's) | comparator tuning with the rule; scoring c2 (already seen by PREREG4; it selected c2) |
| dev-confirm-5 | 2022-04-01 to 07 | first 1500 in hash order | one look |
| test-5 | 2022-09-01 to 07 | first 3000 in hash order | the single sealed run |

The trace rule, windowing and physics are PREREG4's (physics v4 plus abandonment rule A1), built by `puffer5.py`, which only `gate5.py` runs, after its checks. The days are disjoint from train, dev-select and PREREG4's test by date; session overlap is checked and logged before each look.

## 5. Procedure and gates

1. `PREREG5.lock` is written (this file plus the code it names, PREREG4's locked set included) and pushed.
2. Comparators are tuned on dev-select with the rule and frozen (`ml5.py tune_comparators`).
3. c2 is scored on dev-select under section 3 (`ml5.py score c2r`). The result is reported whatever it is. If section 3 fails there, the claim is reported as not reached on development data and the fresh days stay unread.
4. dev-confirm-5: one look, logged in `TEST_LOOKS.jsonl` (candidate hash, lock hash) and pushed before it runs; at most 2 candidates may ever be sent (only c2r is planned).
5. test-5, only after a dev-confirm-5 PASS of the same candidate: one run with bootstrap seed 6000 and a confirm with 6001, logged before it runs.
6. Time cap 2026-11-30: if the gates are not passed by then, report and stop.

## 6. Prohibitions

As PREREG4 section 9 and PREREG3 section 5: no reading of dev-confirm-5 or test-5 outside `gate5.py`; no tuning, selection, re-tuning of a comparator or a setting on dev-confirm-5 or test-5; no dropping windows or seeds; the claim is not weakened or strengthened after a result; every number comes from committed code and files. A pass is a claim about Puffer fixed-broadband web video, in simulation.
