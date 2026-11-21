# PREREG_S11: pre-registered simulator test of r11c, the candidate that passed RP10 in the real browser

Written 2026-10-31. It is binding from the commit that writes `S11.lock`, which comes before the look is logged. The
owner asked to describe and test only the best version. r11c passed RP10 (real browser, 48 of 48, `PARTB8_REPORT.md`
section 11), but its simulator evidence so far is on development data, and on RP10's week, where it is descriptive.
This registration tests r11c in the simulator on a week no part of the study has read.

## 1. Candidate

**r11c** (`p11_specs/cand_r11c.json`), unchanged:
- r10b's planner, stall classifier, prices and learned triggers;
- the abandonment rule `learned11` at 1.5 times each seed's threshold;
- five seeds, `ml_s0` to `ml_s4`.

`gate_s11.py` builds the seeds from the candidate file through `r11.ml_specs`. On 40 windows of RP9's week (development
data), the gate reproduced the rows of the earlier development run (`p11_runs/t15_rp9`) exactly: 3,400 values, 0
differences.

## 2. Comparators and simulator

- **Comparators:** PREREG9's six (TTP-MPC, TTP-MPC6, MPC, RobustMPC, BOLA, Pensieve-Puffer, `specs8.comparators()`),
  each with the player's rule A1.
- **Simulator:** the trace-driven simulator under physics v5 (`abr.eval.physics5`, fill 0.5), as in R10/R11 (the refetch
  after an abandonment pays the queued bytes and two round trips).

## 3. Claim

Part B's full target (`ml8.target`), unchanged:
- **Superiority:** linear QoE, rebuffer time, rebuffer ratio, stall count, longest stall, stalled share.
- **Non-inferiority:** startup and bitrate.
- **Coverage:** each test against each comparator, for the 5-seed mean and for each seed: 288 tests.
- **Statistic:** one-sided recording-clustered paired bootstrap with 10,000 resamples, alpha 0.05.
- **Rule:** PASS only if all 288 pass (intersection-union). Bootstrap seed 11050 decides; 11051 is reported.

## 4. Data

- **Week:** drawn by `draw_s11.py` (seed 20261031) after this file and the gate are committed. It takes the
  never-read months of 2022-2024 (draw_rp10's set minus 2024-04, which RP10 read) and reads file metadata only. The
  draw is recorded in `p11_runs/draw_s11.json`.
- **Windows:** the first 3000 in hash order, with PREREG4's trace rule (`puffer6`). Only `gate_s11.py run` builds or
  reads the week.

## 5. One look

`gate_s11.py run` makes one look:
- It refuses unless every lock matches, the look is logged for the candidate (by sha256) in the committed
  `TEST_LOOKS.jsonl`, and no S11 result exists.
- It plays the week, scores the target, appends the result to `TEST_LOOKS.jsonl` and commits it at once.
- No row is inspected before the score, and the look is not rerun.

## 6. Reporting

Report the decision, the 288 tests, the second seed, and per-controller means. Whatever the result, `PARTB8_REPORT.md`
and `FINAL_REPORT_2026.md` will describe r11c only through its registered results.
