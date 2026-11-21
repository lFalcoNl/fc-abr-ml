# PREREG6 development plan: legitimate strict dominance (committed before any PREREG6 data is read)

Written 2026-10-18, after PREREG5 closed with a pass of its tiered claim (`pipeline/p4_runs/p5/test5_c2r/`). In
PREREG5, RC-ABR stalls less than all three comparators but its QoE is 0.063 below TTP-MPC (the Fugu
approximation). The owner asked for a clean-code development loop toward clear, legitimate dominance. This file
fixes the goal, the data and the rules before any development result. The frozen `PREREG6.md` (with its lock) is
written from it before the first confirmation look.

## 1. Goal: strict dominance

The claim is the same tests as PREREG5 (`claim5.py`, recording-clustered paired bootstrap, 10,000 resamples,
alpha 0.05, intersection-union over all comparators, tests and units), with **QoE superior against every
comparator**:
- **Comparators:** TTP-MPC and MPC (both with the startup rule) and Pensieve-Puffer.
- **QoE:** linear QoE (mu 16, startup priced), superior.
- **Stalls:** the five stall metrics, superior.
- **Startup:** non-inferior (margin max(10%, 0.25 s)).
- **Units:** the 5-seed mean and each seed alone.

## 2. Data (Puffer public data, 240 s windows, hash order, PREREG4 window rules)

| split | days | windows | use |
|---|---|---|---|
| train | 2022-01-01 to 14 | positions 0..7999 | every learned component (forecasters, DAgger) |
| train-select | 2022-01-01 to 14 | positions 8000..9999 | development decisions on TRAIN (any number of reads) |
| dev-select-6 | 2022-02-15 to 21 (never used by any study) | first 1500 | comparator tuning, candidate selection (any number of reads) |
| dev-confirm-6 | 2022-11-01 to 07 (never used) | first 1500 | one look per candidate, at most 2 candidates |
| test-6 | 2023-01-01 to 07 (never used) | first 3000 | the single sealed run |

Days already spent and never used again for decisions:
- PREREG3/4: 2022-03, 2022-06;
- PREREG5: 2022-04, 2022-09.

## 3. Rules

- Nothing reads dev-confirm-6 or test-6 except a gate script, after its look is logged and committed.
- Comparators keep equal information and the equal startup rule.
- Any input added to the ML that a comparator could use is given to it too. The fixes found by the code review
  (`pipeline/PREREG6_REVIEW.md`) only give the ML information TTP-MPC already has (segment sizes and RTT of past
  downloads).
- **Not allowed:** Puffer's logged TCP state (delivery_rate, cwnd, in-flight). The simulator replays a capacity
  trace built from the same logged transfers, so those fields would leak the trace into the input.
- TTP-MPC and MPC horizons are re-tuned on dev-select-6 with the same grid as PREREG5. If the ML's forecaster gets
  more training data than PREREG4's, TTP-MPC's predictor is retrained on the same data.
- Every iteration is logged in `LEDGER.jsonl` and pushed.
- Time cap: 2026-12-31. If dominance is not reached on dev-select-6 by then, report honestly and stop.

## Amendment A1 (2026-10-18, before any PREREG6 window was read)

dev-select-6 moved from 2022-02-01..07 to 2022-02-15..21. The first build found every day of the original week
empty: the Puffer files are 76 to 1337 bytes, an outage. No window existed, so nothing was read. The new week was
chosen by file size only (all seven days non-empty). The builder now refuses an empty day. dev-confirm-6
(2022-11-01..07) and test-6 (2023-01-01..07) were checked the same way (file sizes only) and are complete.
