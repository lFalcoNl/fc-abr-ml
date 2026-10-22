# PREREG8D: one sealed test8 look of the same frozen RC-ABR 9 under a narrower claim (claim8d)

Written 2026-10-22, after PREREG8C's confirm8 FAIL and before any test8 window was read. This file, the claim, the
gate and everything PREREG8C locked are locked together (`pipeline/lock8d.py`, `PREREG8D.lock`) before the look is
logged.

## 1. History (disclosed in full)

- **PREREG8C** (`pipeline/PREREG8C.md`) tested the frozen candidate final8c under claim8c on confirm8 (Puffer
  2023-10-01..07, 1500 windows). The look ran once and **FAILED: 165 of 192 tests** (`TEST_LOOKS.jsonl`,
  `pipeline/PARTB8_REPORT.md` section 8e). Under PREREG8C's rule, its test8 look was never run.
- **What failed on confirm8:**
  - every RobustMPC stall test of every unit; the ML was better on average for seeds 0-3 and the 5-seed mean, but not
    significantly (p 0.06-0.23), and seed 4 was 6-8% worse on rebuffer time;
  - one BOLA test, seed 4's longest stall (p 0.19).
  Everything else passed.
- **The user's decision.** After that result the user chose (2026-10-22) to run test8, the last unread week, under a
  new pre-registration with a narrower claim. The claim below was written **after seeing confirm8**. It keeps the
  tests that the candidate's design targets and that held on dev6, devcheck and confirm8. It drops the two families
  that did not hold on confirm8:
  - stalls against RobustMPC (for every unit, including the 5-seed mean);
  - stalls against BOLA for single seeds.
  Confirm8 is therefore no longer a confirmation: it served as a third development week. **test8 is the only
  evidence.**
- **The candidate is unchanged.** It is PREREG8C's frozen `pipeline/p8_specs/final8c.json` (sha256 48b44dc5...),
  with its own 5 seeds.

## 2. Sealed data

test8: Puffer 2024-01-01..07, the first 3000 windows in hash order, built with PREREG4's trace rule (`puffer4`,
`puffer6.build`, `puffer8`).
- It was chosen by file size alone on 2026-10-20 (PREREG8_PLAN), and no study here has read it.
- It lies 24 months after the training days (TRAIN: 2022-01-01..14).
- It is read once, by `gate8d.py run test8`.

## 3. Controller and comparators

Exactly as in PREREG8C sections 3-5, with the same locked files:
- **Controller:** RC-ABR 9, 5 seeds (forecasters rc8_g8c_s0-4, transmission-time predictors ttp8_parity_s5-9, stall
  classifiers stall9_s0-4, per-seed stall prices 7059.639 / 8911.196 / 7092.483 / 5140.45 / 5740.01).
- **Comparators:** the frozen roster `p8_runs/comparators8.json`: TTP-MPC, TTP-MPC6, MPC, RobustMPC, BOLA,
  Pensieve-Puffer.
- **Simulation:** physics v4, rule A1, linear QoE with stall weight 16, startup priced.

## 4. Claim (`pipeline/claim8d.py`)

**For the ML's 5-seed mean and for each of its 5 seeds alone:**
1. superior on each of the five stall metrics (rebuffer time, rebuffer ratio, stall count, longest stall, share of
   windows with a stall) to each of the four comparators with higher QoE: TTP-MPC, TTP-MPC6, MPC and
   Pensieve-Puffer;
2. superior on linear QoE to the two comparators that stall least: BOLA and RobustMPC.

**For the 5-seed mean only:**
3. superior on each of the five stall metrics to BOLA.

That is 22 tests per unit plus 5 for the mean, 137 in all.
- **Statistic:** recording-clustered paired bootstrap, 10,000 resamples, one-sided, alpha 0.05, bootstrap seed 8810.
- **Decision:** the claim PASSES only if all 137 pass (an intersection-union test: no multiplicity correction).
- **Second seed:** bootstrap seed 8811 is reported alongside.

**Already-read weeks under this claim:** dev6 137/137, devcheck 137/137, confirm8 137/137. Under each, no test's p
exceeds 0.002.

**Not claimed (reported descriptively):**
- stalls against RobustMPC;
- stalls against BOLA for single seeds;
- QoE against TTP-MPC, TTP-MPC6, MPC and Pensieve-Puffer. The ML gives up 1.5-6% QoE to them in exchange for
  stalling less.

In words, the claim is: the ML stalls significantly less than every comparator with higher QoE, and has
significantly higher QoE than every comparator that stalls less or about as little. It also stalls less than BOLA on
average across seeds.

## 5. Procedure

1. Lock (`lock8d.py write`). The gate also checks PREREG6.lock, PREREG7.lock and PREREG8C.lock.
2. Run `gate8d.py log test8`, commit and push, then `gate8d.py run test8`. The result is appended to
   `TEST_LOOKS.jsonl`, committed and reported whatever it is.
3. The look is not rerun, and neither the claim nor the candidate changes after it. If the run crashes, it resumes
   from its own rows file, which nobody inspects before the result.
4. After test8 no unread PREREG8 week remains. A FAIL is final for this candidate.
