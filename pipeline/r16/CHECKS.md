# R16 independent checks (R16-V)

Checker: R16-V. Read-only towards other branches. Data read: calib300 browser logs (claude/r14-w1-calib-0..21), W3's committed sim twin rows, and code and LEDGERs from W3, W1 and C2. No CONF, reserve_fresh, holdout500 or stageB500 rows were read. Tools are in `pipeline/r16/v/` on this branch.

Verdicts are CONFIRMED, NOT REPRODUCED or CONCERN. In each section the newest entry is at the bottom.

## 1. Evaluator (W3 browser-faithful sim15)

### 1a. calib300 split by recording, seeded: CONFIRMED
- Re-running `r16/split_calib300.py` (claude/r14-w3) gives a byte-identical `calib300_split.json` (sha256 e223cef51acb2106).
- 263 recordings. No recording is in both halves. A has 150 windows (101 slow); B has 150 (99 slow).
- Each `r16/lists/calib{A,B}_{slow,normal}.json` is a subset of its half and has the right strata.
- The seed, Random(16100), is in the prereg line at 10:35:56Z, in the same commit as the split file.

### 1b. Knobs selected on half A only: CONFIRMED in the code, with CONCERNs on provenance and noise
- `measure_a.py` and `fit16.py` read only the A ids, and the loss uses only the A slow list.
- CONCERN (minor, disclosed by W3 at 11:49:38Z): the 'overhead' knob group was added after W1's STALL_DIAG, which used all 200 slow windows, B included. Its value (35.1 ms) was measured on A only.
- CONCERN (noise, fit log as of 11:35Z): single-run step-1 screens were not monotone in the multiplier.
  - Stall floor at x0.5 / x1 / x1.5 gave loss .414 / .493 / .389, and ML r 1.66 / 1.72 / 1.67. A stall floor can only add sim stalls, so ML r should fall as the floor grows. One run's noise was at least as large as the knob's effect.
  - The overhead pick, x1.5 (53 ms), sat at the edge of the grid. It is 1.5 times the measured 35 ms, so it is a fitted factor rather than a measurement.
  - W3 responded at 11:49:38Z, before any step-1 ensemble result: screening on 3 members, a gain that must exceed the members' sd before a knob enters, a preference for the measured x1 value when within noise, and the grid extended to x2. Accepted. Note that the grid was extended after the single-run screens (A only) had been seen.
- CONCERN (reproducibility, 11:35Z): the fit rows were not committed. W3 committed all r16fit rows in 2f651354 (their V1). I will re-check this at the B look.

### 1c. Reproduction from committed rows (no fidelity knobs, member 0)
- I rebuilt W3's `browser.pkl` with W3's `extract_browser.py`, over W1's calib logs and W1's dff65713 scorer: 1497 sessions (300 x 5, minus 3 Fugu).
- Half A with the committed plain sim twin rows: browser, sim and r per arm match `p_none` in FIT16.json exactly. CONFIRMED.
  - ML .00519 / .00307 / 1.69; Thr .01084 / .00627 / 1.73; BOLA r 1.01; RMPC r 1.10; Fugu r 1.00.
- Half B with the plain sim (no knobs), slow windows, recording-clustered bootstrap (B=4000, seed 14), `v/halves.py`:

| arm | n | browser | sim | r [95% CI] | browser - sim, 95% CI |
|---|---|---|---|---|---|
| ML | 99 | .01217 | .00858 | 1.42 [1.11, 3.41] | [+.00086, +.00732] |
| Thr | 99 | .01523 | .01272 | 1.20 [1.00, 1.66] | [+.00004, +.00537] |
| BOLA | 99 | .01336 | .01075 | 1.24 [0.99, 1.87] | [-.00008, +.00547] |
| RMPC | 99 | .05177 | .04273 | 1.21 [1.02, 1.44] | [+.00111, +.01688] |
| Fugu | 97 | .07024 | .06239 | 1.13 [0.99, 1.26] | [-.00040, +.01606] |

- CONCERN (the halves disagree): the quantity the Thr rebuffer gate depends on is the ML's browser penalty relative to Thr, r_ml / r_thr.
  - With no knobs, A gives r_ml 1.69 and r_thr 1.73. The ratio is 0.98, so the ML has no extra browser penalty over Thr.
  - B gives r_ml 1.42 and r_thr 1.20. The ratio is 1.18.
  - Knobs fitted on A to match Thr's x1.73 may overcorrect Thr on B. That would understate the ML's relative penalty.
- CONCERN (power of the registered B test): PASS means every arm's 95% CI of (browser - sim) covers 0.
  - With about 99 windows the CIs are wide. The plain sim already covers 0 for BOLA and Fugu, and misses for Thr by only .00004.
  - "Covers 0" is a failure to reject a difference. It does not show equivalence.
  - Recommendation: also report, as a non-gating number, the relative ratio r_ml / r_thr on B with its CI, under the final profile.

### 1d. Noise floor (jitter ensemble)
- p_none on A, 5 members. CV of the per-member sim mean: ML 5.4%, Thr 9.7%, BOLA 5.0%, RMPC 5.4%, Fugu 1.9%. Over the members, ML r ranges 1.52-1.75 and Thr r 1.47-1.88.
- Sim ML - Thr slow rebuffer per member on A: -.0032, -.0030, -.0026, -.0038, -.0039 (mean -.0033, sd .00055).
- A candidate's gain on the ML - Thr margin that is smaller than about 2 sd (.0011 on A) is within timing noise.

Still to do: the B look with the final profile; the SEL margin vs Thr against the ensemble spread; the direction of R15's reserve_fresh result predicted from calib300 and SEL only.

## 2. Candidates

### C2 browser-aware risk calibration (claude/r16-c2)
- Registered before running, with at most 2 parameters: CONFIRMED.
  - The registration 9b6d3bf8 (11:25:37Z) comes before the code (bb2565b5, 11:40Z) and the result (a833db8c, 11:43Z).
  - The parameters are o and c, each with a fixed fit rule.
- Off by default and bit-identical when off: CONFIRMED.
  - `tests/test_browser_risk.py`: 5 passed here, with real torch 2.15.0 and numpy 2.5.3 (cbeea939).
  - `frozen.verify(R15) == []`; tree b92fedba.
  - The top-level `fcabr/*.py` files are unchanged against ba7aae4c. The edits are only in `fcabr/pipeline/{screen,manifest}.py` and the new `fcabr/variants/`, and the manifest hashes none of these.
- CONCERN (gain size): o = 19 ms and c = 0.96 are small next to the members' noise (1d). The stall gain has not yet been shown under the ensemble.
- CONCERN (circularity): C2 adds a request overhead in the planner, and the evaluator adds a request overhead in the sim for the same mechanism, so the evaluator may reward C2 by construction. W3's V4 handles this: c11/c12 are also scored without the overhead group. I will check when those rows land.
- Reproduction of C2's coverage numbers: pending.

## 3. Data hygiene
- W3's R16 diffs (df682c6b^..) and C2 (origin/main..claude/r16-c2) contain no reads of CONF, reserve_fresh, holdout500 or stageB500 rows or lists. CONFIRMED as of 11:50Z.
- Note: claude/r14-w1 holds `realdash14/results/stage/reserve_fresh/rows.jsonl` and `realdash14/stagedata/stageB500*.npz`. Any session that checks out or copies the whole W1 tree must not read them. C2's cbeea939 copied only the W1 fcabr subtree, which is fine.
