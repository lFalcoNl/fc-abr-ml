# PREREG8 Part C: one confirmation look and one sealed test of RC-ABR 9 under claim8c

Status: DRAFT, not locked. No confirm8 or test8 window has been read. This file is locked (``pipeline/lock8.py``)
together with the frozen candidate, before the first look is logged.

## 1. History (disclosed in full)

- PREREG8_PLAN (2026-10-20) planned Part C only if Part B reached full dominance on dev data: superiority over all six
  comparators on QoE and the five stall metrics, for the 5-seed mean and each seed (288 tests a week). Part B stopped
  by its rule at 216 of 288 (`pipeline/PARTB8_REPORT.md`): no variant had both TTP-MPC's QoE and BOLA's stall rate.
- The user then set narrower goals on the same dev weeks: beat BOLA on QoE and stalls (bk1), with every seed (bcal),
  then a cleaner controller (RC-ABR 9, decision-identical to RC-ABR 8 on 15,000 dev runs) and a stall classifier
  trained on all 28,000 TRAIN windows. On 2026-10-22 the user asked to run the 5-seed sealed test if the candidate
  succeeds, and otherwise to iterate on dev data until it does.
- The claim below (claim8c) was fixed in the ledger (`P8-C-claim-rule`) after Part B and bcal but before any result
  of the candidates it selects among, and before any sealed window. It is narrower than the plan's Part C target.
- The dev weeks dev6 (2022-02-15..21) and devcheck (2022-07-01..07) were read in more than 70 logged iterations
  (`pipeline/LEDGER.jsonl`, entries P8-*). Dev numbers are therefore optimistic; only the looks below are evidence.

## 2. Sealed data

| look | days | windows | read |
|---|---|---|---|
| confirm8 | Puffer 2023-10-01..07 | the first 1500 in hash order | once, by `gate8.py run confirm8` |
| test8 | Puffer 2024-01-01..07 | the first 3000 in hash order | once, by `gate8.py run test8`, only after a confirm8 PASS |

Both weeks were chosen by file size alone on 2026-10-20 (PREREG8_PLAN) and have never been read by any study here.
Windows are built with PREREG4's trace rule (`puffer4`, `puffer6.build`, `puffer8`). Both lie 21 and 24 months after
the training days (TRAIN: 2022-01-01..14), so the looks also test generalisation over time.

## 3. Controller (frozen: `pipeline/p8_specs/final8c.json`)

RC-ABR 9 (`abr_v2/src/abr/policy/rcabr9.py`), 5 independently trained seeds, each with its own forecaster,
transmission-time predictor and stall classifier:

CANDIDATE_DETAILS

## 4. Comparators (frozen in Part B: `pipeline/p8_runs/comparators8.json`)

Audit-corrected planners (`abr_v2/src/abr/policy/comparators8.py`) tuned on dev6 with an equal budget, every one with
the lowest rung until playback starts (as the ML):
- TTP-MPC: the Fugu approximation with PREREG4's predictor (`p4_models/ttp4_s0.npz`), horizon 5, stall weight 16;
- TTP-MPC6: the same with PREREG6's predictor trained on the ML's windows (`p6_models/ttp6_s0.npz`), horizon 5, 24;
- MPC: horizon 3, stall weight 32; RobustMPC: horizon 3, stall weight 16;
- BOLA (dash.js), buffer target 6 s;
- Pensieve retrained on Puffer (PREREG4's checkpoint `p4_models/pensieve_puffer_s42.pt`).
Each is a single configuration, so every ML seed is tested against the same comparator rows.

## 5. Simulation and metrics

Physics v4 with real-time playback, the player's abandonment rule A1 (dash.js AbandonRequestsRule) for every
controller, ladder 0.2-16 Mb/s, 4.004 s segments, 15 s buffer cap; linear QoE with stall weight 16 and the
startup delay priced (`pipeline/p4.py`, `metrics4`); the five stall metrics are rebuffer time, rebuffer ratio, stall
count, longest stall and the share of windows with a stall.

## 6. Claim (`pipeline/claim8c.py`)

For the ML's 5-seed mean and for each of its 5 seeds alone:
1. superior on each of the five stall metrics to each of the six comparators;
2. superior on linear QoE to BOLA and to RobustMPC.

That is 32 one-sided tests per unit and 192 in all. Statistic: recording-clustered paired bootstrap (windows of one
recording resampled together), 10,000 resamples, alpha 0.05, bootstrap seed 8800. The claim PASSES only if all 192
pass (an intersection-union test, so no multiplicity correction). A second bootstrap seed (8801) is reported.

Not claimed: QoE against TTP-MPC, TTP-MPC6, MPC or Pensieve (on dev data the ML gives up 4-6% QoE to them for its
stall rate); it is reported descriptively, with bitrate and startup.

## 7. Procedure

1. Lock this file, the candidate, the comparators, every checkpoint and the scoring code (`lock8.py write`); the
   gate also checks PREREG6.lock and PREREG7.lock.
2. `gate8.py log confirm8`, commit and push; then `gate8.py run confirm8`. The result is appended to
   `TEST_LOOKS.jsonl`, committed and reported whatever it is.
3. Only if confirm8 PASSES: `gate8.py log test8`, commit and push; `gate8.py run test8`; commit and report.
4. If confirm8 fails, test8 stays sealed and Part C ends with FAIL. No look is rerun, and neither the claim nor the
   candidate changes after any look.

The headline result is test8. confirm8 is a gate that protects test8 from a candidate that does not replicate.
