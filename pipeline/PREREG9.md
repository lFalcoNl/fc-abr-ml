# PREREG9: one confirmation look and one sealed test of RC-ABR 10 with its own abandonment rule, under Part B's full target

Written 2026-10-22/23 (UTC), before the two sealed weeks were drawn and before any of their windows was read. This
file, the gate, the frozen candidate, every checkpoint it loads, the abandonment code and everything PREREG8D locked
are locked together (`pipeline/lock9.py`, `PREREG9.lock`) before the first look is logged.

## 1. History (disclosed in full)

- **PREREG8C** (claim8c, 192 tests) **FAILED on confirm8: 165 of 192**. **PREREG8D** (narrower claim8d, 137 tests)
  **FAILED on test8: 133 of 137** (`TEST_LOOKS.jsonl`, `PARTB8_REPORT.md` sections 8e-8f). Both results stand.
- **Why a research step.** The frontier map (`P8-E-frontier`) showed that no setting of RC-ABR 9's planner has both
  TTP-MPC's QoE and BOLA's stall rate: once a download is under way the controller cannot react to a collapse of the
  link, and the player's own rule A1 (dash.js AbandonRequestsRule) abandons late and refetches high.
- **The research step R9** (`R9-plan`, logged before any of its results; requested by the user on 2026-10-22, then
  "continue until it wins all"). The controller gets its own in-download abandonment rule. It watches the download's
  progress at each whole second, as dash.js's rule does, and when it abandons it refetches the lowest rung. The
  comparators keep A1, their standard player.
- **Data used for development.** Every R9 iteration used TRAIN (train6 0..7999 and 10000..29999) for training,
  TRAIN-select (train6 8000..8999) for calibration, and four weeks for scoring: dev6 (2022-02-15..21), devcheck
  (2022-07-01..07), confirm8 (2023-10-01..07) and test8 (2024-01-01..07). confirm8 and test8 had each been read once by
  their sealed looks. After those looks they were reused as development data (r9 opens them only after checking the
  committed looks), so **they are no longer evidence for anything**.
- **The R9 iterations** (`pipeline/LEDGER.jsonl`, entries R9-*, each rule logged before its result):
  1. a clairvoyant abandonment bound (48 of 48 Part B tests on dev6, seed 0, against 31 of 48 under A1);
  2. hand-written rules (lowest-rung refetch, recent-rate and fit triggers: 39-45 of 48);
  3. a learned trigger, P(continuing this download stalls), trained on TRAIN downloads with exact counterfactual
     labels (`abandonnet9.py`; v2 per-check AUC 0.962-0.965 held out);
  4. **r9a**, 5 seeds: dev6 283/288, devcheck 288/288, confirm8 232/288, test8 241/288. The confirm8/test8 misses
     were stall ties against BOLA and RobustMPC: ~1 s stalls from top-rung downloads on steady slow links, which the
     trigger did not catch;
  5. **r9b**: a steady-rate check, plus a per-seed stall price calibrated on TRAIN-select only (`R9-calfit-rule`).
     dev6 288/288, devcheck 288/288, confirm8 266/288, test8 286/288. The misses were stall tests against RobustMPC
     and BOLA (a few stalled windows each) and one outage window;
  6. **g4-g7**: fixes to the rule's faults, found by replaying the stalled windows. Every abandonment must be useful:
     bytes have arrived, and the rest takes longer than the lowest-rung refetch, at the rate measured since the first
     byte. Higher refetches were tried and rejected because they stall more;
  7. **r9c** (g5, prices recalibrated): devcheck 288/288, dev6 284/288 (QoE ties with TTP-MPC). Needless abandonments
     cost the QoE margin;
  8. **r9d**: the trigger retrained on the candidate's own downloads (on-policy bank c, AUC 0.953-0.955 against
     0.944-0.948), prices recalibrated. dev6 285/288 (QoE ties), devcheck 288/288, confirm8 288/288, test8 286/288.
     test8's two misses were one outage window: seed 3's planner took rung 1 on a ~0.4 Mb/s link, draining its buffer
     before the link fell back;
  9. **r9e**: r9d with the calibration margin raised to +0.08. dev6 288/288 (its other weeks were stopped, superseded);
  10. **r9f**: RC-ABR 10, a no-drain cap on the low rungs (at most 1.5 Mb/s; ratio 1.0), margin +0.08. dev6 288,
      devcheck 288, confirm8 277, test8 288. The confirm8 misses were stall tests: an outage window in which a rung-1
      download that just fit the cap drained the buffer, and seeds 2 and 4 stalled more at their lower prices;
  11. **r9g**: the cap at ratio 0.75 (headroom), margin +0.065. dev6 287, devcheck 288, confirm8 288, test8 288. The
      one miss was seed 0's dev6 QoE against TTP-MPC (p 0.052);
  12. **r9h**: a per-seed trigger threshold: each seed's threshold is the one whose false alarms on TRAIN's held-out
      windows equal the median at 0.2. dev6 287 (seed 0's QoE, p 0.053), devcheck 288, confirm8 288 (largest p
      0.011); its test8 run was stopped, superseded;
  13. **r9i**, this candidate: r9h with the margin raised to +0.075, prices from r9h's own TRAIN-select table.
- **r9i on the four development weeks** (Part B's target, 288 tests a week): dev6 288/288 (largest p 0.009), confirm8
  288/288 (largest p 0.034), test8 288/288 (largest p 0.009), devcheck 288/288 (largest p 0.001). Every number on these weeks is optimistic: they
  were read in many logged iterations.
- **The gate builds the candidate as the development runs did.** `test_gate9.py` checks the spec, and replaying
  dev6's first 10 windows through `gate9.candidate_specs` reproduces r9i's development rows exactly.
- **The claim below is Part B's original target**, unchanged since PREREG8_PLAN (2026-10-20) and fixed before R9
  began. It is not fitted to any R9 result.

## 2. Sealed data: two never-read weeks drawn at random

`pipeline/draw9.py` (committed before it was run) draws the two weeks:
- **Candidate months:** every month of 2022-2024 that no study here has read or reserved. The excluded months are
  2022-01, 02, 03, 04, 06, 07, 09 and 11; 2023-01, 03, 08, 09 and 10; and 2024-01.
- **The draw:** the candidate months are shuffled with `random.Random(20261022)`. confirm9 is the first month in that
  order whose days 1-7 all have non-empty `video_sent` and `video_acked` files; test9 is the next such month.
- **What the draw reads:** file sizes only (HTTP HEAD), never data.

| look | days | windows | read |
|---|---|---|---|
| confirm9 | Puffer 2023-05-01..07 | the first 1500 in hash order | once, by `gate9.py run confirm9` |
| test9 | Puffer 2024-06-01..07 | the first 3000 in hash order | once, by `gate9.py run test9`, only after a confirm9 PASS |

The draw (run after this protocol and the frozen candidate were committed) gave confirm9 = 2023-05 and test9 = 2024-06,
the first two months of its shuffled order; no month was skipped as incomplete.

The windows are built with PREREG4's trace rule (`puffer4`, `puffer6.build`, `puffer8`), exactly as every earlier
sealed week. `pipeline/p9_runs/draw9.json` records the shuffled order and any month skipped as incomplete.

## 3. Candidate (frozen: `pipeline/p9_specs/final9.json`; dev name r9i)

RC-ABR 10 (`abr_v2/src/abr/policy/rcabr10.py`) is RC-ABR 9 (`abr_v2/src/abr/policy/rcabr9.py`) plus one filter.
- **RC-ABR 9:** a quantile capacity forecaster and a transmission-time predictor feed a stochastic DP over (buffer,
  last rung). A stall classifier prices each rung's stall probability.
- **The filter:** a rung of at most 1.5 Mb/s (other than the lowest) is allowed only if its median forecast download
  time is at most 0.75 segment durations.

There are 5 independently trained seeds, each with its own four networks:

| seed | forecaster | transmission-time predictor | stall classifier | abandonment trigger (threshold) | stall price |
|---|---|---|---|---|---|
| 0 | rc8_g8c_s0.pt | ttp8_parity_s5.npz | stall9_s0.pt | abandon9c_s0.pt (0.24) | 90.5 |
| 1 | rc8_g8c_s1.pt | ttp8_parity_s6.npz | stall9_s1.pt | abandon9c_s1.pt (0.20) | 95.0 |
| 2 | rc8_g8c_s2.pt | ttp8_parity_s7.npz | stall9_s2.pt | abandon9c_s2.pt (0.19) | 129.4 |
| 3 | rc8_g8c_s3.pt | ttp8_parity_s8.npz | stall9_s3.pt | abandon9c_s3.pt (0.22) | 7.9 |
| 4 | rc8_g8c_s4.pt | ttp8_parity_s9.npz | stall9_s4.pt | abandon9c_s4.pt (0.19) | 111.0 |

**Planner settings common to every seed:**
- horizon 12, chance constraint on the 10% capacity quantile;
- stall weight 24 before and after a stall;
- predictor weight 0.75;
- no classifier cap (1.0); no no-drain cap on the rungs above 1.5 Mb/s (100 segment durations), 0.75 segment
  durations on the low rungs (RC-ABR 10);
- switching priced at the metric's own weight;
- the lowest rung until playback starts.

**Abandonment rule** (`abr_v2/src/abr/eval/abandon9.py`, `fetch_learned` with the seed's threshold, fallback 5,
margin 0).
At each whole second of a download above the lowest rung, while playing:
1. **No abandonment unless it can help.** Bytes must have arrived, and the rest of the download must take longer than
   refetching the lowest rung after the request's RTT. Both are measured at the last second's rate, counted from the
   first byte.
2. **Trigger.** The seed's trigger network (`abandon9c_s{k}.pt`: a 128-128 MLP on 47 progress and session features)
   gives P(continuing this download stalls). The download is abandoned if that exceeds the seed's threshold.
3. **Steady-rate check.** The download is also abandoned when the last two seconds' rates agree within 20% and, at the
   latest rate, continuing would stall longer than refetching the lowest rung would.
4. **Refetch.** An abandoned download is refetched at the lowest rung, after the time already spent.

**Training and calibration:**
- Every network was trained on TRAIN only.
- **The trigger networks** (`abandonnet9.py --tag c`) were trained on an on-policy bank: every TRAIN window outside
  TRAIN-select, played by candidate r9c's seed p % 5 with its own rule. At every second of every download above the
  lowest rung the bank records the progress features and the exact counterfactual label, whether continuing stalls.
  Seeds 3000+k, 8 epochs.
- **Trigger thresholds:** each seed's threshold is the point of a 0.01 grid (0.10-0.40) whose false alarms a window on
  bank c's held-out TRAIN windows (p % 10 == 0) are closest to the median of the five seeds' false alarms at 0.2
  (0.135). Every seed then catches 66-71% of the held-out downloads that would stall.
- **Stall prices:** each seed's price was calibrated on TRAIN-select 0..999 so that its pooled QoE there equals
  TTP-MPC's TRAIN-select QoE (12.4786) + 0.075. It was interpolated in log price over {1, 25, 50, 100, 250, 500, 1000}
  (`p9_runs/calfit_r9h.json`, the table of the same candidate at its earlier margin).

## 4. Comparators (frozen in Part B: `pipeline/p8_runs/comparators8.json`)

The comparators are unchanged from PREREG8C section 4: TTP-MPC (h5, stall weight 16), TTP-MPC6 (h5, 24), MPC (h3,
32), RobustMPC (h3, 16), BOLA (dash.js, buffer target 6 s) and Pensieve-Puffer (`pensieve_puffer_s42.pt`). Every
one plays the lowest rung until playback starts, runs under the player's rule A1, and is a single configuration.

## 5. Simulation and metrics

The simulation is as in PREREG8C section 5 (physics v4, real-time playback, ladder 0.2-16 Mb/s, 4.004 s segments,
15 s buffer cap, linear QoE with stall weight 16 and startup priced), with one difference: **the ML's downloads use
its own abandonment rule above instead of A1**. `abandon9.use` swaps the player's fetch function for the ML's
sessions only, and the comparators' sessions run the locked A1 code unchanged.

## 6. Claim: Part B's full target (`pipeline/ml8.py`, `target`)

**For the ML's 5-seed mean and for each of its 5 seeds alone, against each of the six comparators:**
1. superior on linear QoE and on each of the five stall metrics (rebuffer time, rebuffer ratio, stall count,
   longest stall, share of windows with a stall);
2. non-inferior on startup time (margin: the larger of 10% of the comparator's mean and 0.25 s);
3. non-inferior on mean bitrate (margin: 2% of the comparator's mean).

That is 8 tests x 6 comparators x 6 units = **288 one-sided tests per look**.
- **Statistic:** recording-clustered paired bootstrap, 10,000 resamples, alpha 0.05, bootstrap seed 9900.
- **Decision:** the claim PASSES only if all 288 tests pass (an intersection-union test: no multiplicity
  correction).
- **Second seed:** bootstrap seed 9901 is reported alongside.

**Known risk, stated before the draw:** the claim needs strict superiority on stalls over BOLA and RobustMPC. In a
week with almost no avoidable stalls those tests can tie, and the claim then FAILS. confirm8 and test8 were such weeks
for r9a.

## 7. What the claim does and does not say

- **What it covers:** the ML as a whole system, its planner together with its own abandonment rule, against the
  comparators as they run in dash.js's player (rule A1).
- **What it does not cover:** whether the planner alone, under A1, beats them. It does not (PREREG8C/8D). Nor does it
  say whether the comparators would match the ML if given the same trigger.
- **Disclosed ablation:** an ablation on development data gives the comparators the ML's trigger (seed 0's
  network). It is reported in `PARTB8_REPORT.md` with the result.

## 8. Procedure

1. Commit this file and `draw9.py`. Then run `draw9.py`, write the drawn weeks into section 2 and `gate9.WEEKS`, and
   lock (`lock9.py write`). The gate also checks PREREG6.lock, PREREG7.lock, PREREG8C.lock and PREREG8D.lock.
2. Run `gate9.py log confirm9`, commit and push, then `gate9.py run confirm9`. The result is appended to
   `TEST_LOOKS.jsonl`, committed and reported whatever it is.
3. Only if confirm9 PASSES: run `gate9.py log test9`, commit and push, then `gate9.py run test9`; commit and report.
4. If confirm9 fails, test9 stays sealed and PREREG9 ends with FAIL.

No look is rerun, and neither the claim nor the candidate changes after any look. If a run crashes, it resumes from
its own rows file, which nobody inspects before the result.

The headline result is test9. confirm9 is a gate that protects test9 from a candidate that does not replicate.
