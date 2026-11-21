# PREREG8 Part C: one confirmation look and one sealed test of RC-ABR 9 under claim8c

Written 2026-10-22, before any confirm8 or test8 window was read. This file, the frozen candidate, the frozen
comparators, every checkpoint they load and the scoring code are locked together (`pipeline/lock8.py`,
`PREREG8C.lock`) before the first look is logged.

## 1. History (disclosed in full)

- **The original plan.** PREREG8_PLAN (2026-10-20) planned Part C only if Part B reached full dominance on dev data:
  superiority over all six comparators on QoE and the five stall metrics, for the 5-seed mean and each seed (288
  tests a week).
- **Part B fell short.** It stopped by its rule at 216 of 288 (`pipeline/PARTB8_REPORT.md`). No variant had both
  TTP-MPC's QoE and BOLA's stall rate.
- **Narrower goals followed.** On the same dev weeks the user then asked to beat BOLA on QoE and stalls, then for
  every seed to do so, then for a cleaner controller and a larger stall classifier. On 2026-10-22 the user asked to
  run the 5-seed sealed test if the candidate succeeds, and otherwise to iterate on dev data until it does.
- **When the claim was fixed.** The claim below (claim8c) was fixed in the ledger (`P8-C-claim-rule`) after Part B
  and bcal, but before any result of the iterations it judged, and before any sealed window. It is narrower than the
  plan's Part C target, and that change is disclosed here.
- **The dev loop.** It took three iterations (`P8-C-it1` .. `P8-C-it3`), each logged before its result:
  1. a cautious session start: worse, reverted;
  2. a planner switching weight: failed its TRAIN-select gate, never run on dev;
  3. pricing the classified stall probability instead of vetoing on it: passed.
- **How much dev data was read.** dev6 (2022-02-15..21) and devcheck (2022-07-01..07) were read in 91 logged PREREG8
  iterations (`pipeline/LEDGER.jsonl`, entries P8-*). The dev numbers are therefore optimistic; only the looks below
  are evidence.

## 2. Sealed data

| look | days | windows | read |
|---|---|---|---|
| confirm8 | Puffer 2023-10-01..07 | the first 1500 in hash order | once, by `gate8.py run confirm8` |
| test8 | Puffer 2024-01-01..07 | the first 3000 in hash order | once, by `gate8.py run test8`, only after a confirm8 PASS |

Both weeks were chosen by file size alone on 2026-10-20 (PREREG8_PLAN) and no study here has ever read them. Windows
are built with PREREG4's trace rule (`puffer4`, `puffer6.build`, `puffer8`). Both weeks lie 21 and 24 months after
the training days (TRAIN: 2022-01-01..14), so the looks also test generalisation over time.

## 3. Controller (frozen: `pipeline/p8_specs/final8c.json`; dev name bsp9)

RC-ABR 9 (`abr_v2/src/abr/policy/rcabr9.py`): a quantile capacity forecaster and a transmission-time predictor feed
a stochastic DP over (buffer, last rung). A stall classifier prices risky rungs. There are 5 independently trained
seeds, each with its own three networks:

| seed | forecaster (g8c) | transmission-time predictor (parity, A1 labels) | stall classifier (stall9) | stall price |
|---|---|---|---|---|
| 0 | rc8_g8c_s0.pt | ttp8_parity_s5.npz | stall9_s0.pt | 7059.639 |
| 1 | rc8_g8c_s1.pt | ttp8_parity_s6.npz | stall9_s1.pt | 8911.196 |
| 2 | rc8_g8c_s2.pt | ttp8_parity_s7.npz | stall9_s2.pt | 7092.483 |
| 3 | rc8_g8c_s3.pt | ttp8_parity_s8.npz | stall9_s3.pt | 5140.45 |
| 4 | rc8_g8c_s4.pt | ttp8_parity_s9.npz | stall9_s4.pt | 5740.01 |

Settings common to every seed:
- horizon 12;
- chance constraint on the 10% capacity quantile;
- stall weight 96;
- predictor weight 0.75, open bin at its training mean 12.71 s;
- no-drain cap of 1 segment duration;
- no classifier cap (1.0) until the session stalls; after an observed stall, cap 0.0005 and stall weight 1000;
- switching priced at the metric's own weight;
- the lowest rung until playback starts.

All networks were trained on TRAIN only: train6 positions 0..7999 and 10000..29999. Each seed's stall price was
calibrated on TRAIN-select (train6 8000..8999) so that its pooled QoE there equals 11.7993 (`seedcal8.py --key
stall_price`).

On dev data the candidate passed claim8c on both weeks, 192 of 192 tests each.
- **Its weakest margins** are dev6 rebuffer time and longest stall against BOLA: rebuffer +2.5% to +3.3% better
  (p 0.000-0.031) and longest stall +16.5% to +22.5% better (p 0.000-0.049) across seeds.
- **devcheck:** every test against BOLA has p <= 0.002.

## 4. Comparators (frozen in Part B: `pipeline/p8_runs/comparators8.json`)

Audit-corrected planners (`abr_v2/src/abr/policy/comparators8.py`), tuned on dev6 with an equal budget. Every one
plays the lowest rung until playback starts, as the ML does:
- **TTP-MPC:** the Fugu approximation with PREREG4's predictor (`p4_models/ttp4_s0.npz`), horizon 5, stall weight 16;
- **TTP-MPC6:** the same with PREREG6's predictor trained on the ML's windows (`p6_models/ttp6_s0.npz`), horizon 5,
  stall weight 24;
- **MPC:** horizon 3, stall weight 32;
- **RobustMPC:** horizon 3, stall weight 16;
- **BOLA** (dash.js): buffer target 6 s;
- **Pensieve** retrained on Puffer: PREREG4's checkpoint (`p4_models/pensieve_puffer_s42.pt`).

Each is a single configuration, so every ML seed is tested against the same comparator rows.

## 5. Simulation and metrics

- **Simulator:** physics v4 with real-time playback and the player's abandonment rule A1 (dash.js
  AbandonRequestsRule) for every controller.
- **Media:** ladder 0.2-16 Mb/s, 4.004 s segments, 15 s buffer cap.
- **QoE:** linear, per segment = mean bitrate - 16 x (rebuffer + startup seconds) / segments - mean |bitrate change|
  (`pipeline/p4.py`, `metrics4`).
- **Stall metrics:** rebuffer time, rebuffer ratio, stall count, longest stall, and the share of windows with a
  stall.

## 6. Claim (`pipeline/claim8c.py`)

For the ML's 5-seed mean and for each of its 5 seeds alone:
1. superior on each of the five stall metrics to each of the six comparators;
2. superior on linear QoE to BOLA and to RobustMPC.

That is 32 one-sided tests per unit and 192 in all.
- **Statistic:** recording-clustered paired bootstrap (the windows of one recording are resampled together), 10,000
  resamples, alpha 0.05, bootstrap seed 8800.
- **Decision:** the claim PASSES only if all 192 tests pass. This is an intersection-union test, so no multiplicity
  correction applies.
- **Second seed:** bootstrap seed 8801 is reported alongside.

**Not claimed:** QoE against TTP-MPC, TTP-MPC6, MPC or Pensieve. On dev data the ML gives up 2-6% QoE to them for its
stall rate. That comparison is reported descriptively, with bitrate and startup.

## 7. Procedure

1. Lock this file, the candidate, the comparators, every checkpoint and the scoring code (`lock8.py write`). The
   gate also checks PREREG6.lock and PREREG7.lock.
2. Run `gate8.py log confirm8`, commit and push, then `gate8.py run confirm8`. The result is appended to
   `TEST_LOOKS.jsonl`, committed and reported whatever it is.
3. Only if confirm8 PASSES: run `gate8.py log test8`, commit and push, then `gate8.py run test8`; commit and report.
4. If confirm8 fails, test8 stays sealed and Part C ends with FAIL.

No look is rerun, and neither the claim nor the candidate changes after any look. If a run crashes, it resumes from
its own rows file, which nobody inspects before the result.

The headline result is test8. confirm8 is a gate that protects test8 from a candidate that does not replicate.
