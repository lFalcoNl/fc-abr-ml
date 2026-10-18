# Pre-registration 6: RC-ABR 6 against TTP-MPC, MPC and Pensieve-Puffer, strict dominance, on fresh Puffer days

DRAFT, not frozen. It becomes binding when `PREREG6.lock` is written (`python pipeline/lock6.py write ...`) and
pushed, before the first `confirm6` look is logged. The development history is `PREREG6_PLAN.md` (goal, data,
amendment A1), `PREREG6_REVIEW.md` (code review), `LEDGER.jsonl` (iterations P6-*).

## 0. What is closed, what is known

- **PREREG5 is closed** with a pass of its tiered claim. Its sealed test days (2022-09) and confirmation days
  (2022-04) are spent, as are PREREG3/4's (2022-03, 2022-06).
- **The PREREG5 controller (RC-ABR 5) has 0.06 to 0.08 lower QoE than TTP-MPC** on every split (sealed test,
  dev-select-6). The code review traced this to:
  - an information gap: the forecaster had no segment sizes or RTT, which TTP-MPC has;
  - a truncated quantile grid that biased expected QoE low;
  - a planner that held one forecast quantile for its whole 5-segment horizon.
- **RC-ABR 6 replaces them:**
  - RTT-corrected goodputs, sizes and RTT as inputs (information parity);
  - quantiles to 0.99;
  - forecast horizons to 48 s;
  - a closed-loop stochastic DP over buffer level and last rung with a persistent link quantile, planning 12
    segments;
  - a planning stall weight;
  - a chance constraint on the first rung (no stall on the 10% quantile curve over 5 segments).
- **Every development decision used TRAIN and dev-select-6 only.**

## 1. Candidate

`pipeline/candidates6/<tag>.json` (written by the frozen selection below) holds:
- the controller settings: planner dp, horizon, persistence, risk_tau, stall_weight;
- the five forecaster checkpoints with their sha256;
- the comparator list.

Every gate run verifies the checkpoints.

## 2. Comparators

- **TTP-MPC (Fugu approximation)** with the startup rule, PREREG4's predictor (`ttp4_s0.npz`, 2000 TRAIN windows).
- **TTP-MPC6** with the startup rule: the same planner with its predictor retrained by the locked PREREG4 trainer
  on exactly the forecaster's TRAIN windows (`ttp6_train.py`). This gives data parity.
- **MPC** with the startup rule.
- **Pensieve-Puffer**, unchanged.

The planning horizons of TTP-MPC, TTP-MPC6 and MPC are tuned once on dev-select-6 (positions 0..1499) over the
PREREG4/5 grid {5, 3, 8} with the startup rule, by pooled linear QoE (`ml6.py tune`), then frozen
(`p6_runs/comparators6.json`).

## 3. Claim (strict dominance)

For the ML's 5-seed per-window mean **and for each of the 5 seeds alone**, against every comparator:
- **linear QoE** (mu 16, startup priced): superior, mean(ML - B) > 0;
- **five stall metrics** (rebuffer time excluding startup, rebuffer ratio, stall count, longest stall,
  stalled-session share): superior;
- **startup**: non-inferior, margin max(10% of mean B, 0.25 s).

**Statistics:**
- `claim5.py`: one-sided recording-clustered paired bootstrap, 10,000 resamples, alpha 0.05.
- Intersection-union over 4 comparators x 7 tests x 6 units, so no multiplicity adjustment.
- A second bootstrap seed must also pass.

Reported but not part of the claim: bitrate, switches, P.1203, the QoE decomposition, per-scenario results, BOLA
and the other baselines.

## 4. Data

| split | days | windows | use |
|---|---|---|---|
| train6 | 2022-01-01 to 14 | positions 0..7999, 10000..29999 | forecasters, TTP-MPC6 predictor |
| train-select | 2022-01-01 to 14 | positions 8000..9999 | development selection |
| dev-select-6 | 2022-02-15 to 21 | first 1500 | comparator tuning, candidate check |
| dev-confirm-6 | 2022-11-01 to 07 | first 1500 | one look per candidate (at most 2) |
| test-6 | 2023-01-01 to 07 | first 3000 | the single sealed run |

Trace rule, windowing and physics are PREREG4's (physics v4, abandonment rule A1). Only `gate6.py` can build or
read dev-confirm-6 and test-6 (`puffer6.SEALED_OK`).

## 5. Procedure and gates

1. This file, the code and `PREREG6.lock` are committed and pushed.
2. The candidate goes to `confirm6` only if it passes section 3 on dev-select-6 against the tuned comparators.
3. **confirm6:** the look is logged in `TEST_LOOKS.jsonl` with the candidate's and the lock's hashes, and pushed
   before it runs (bootstrap seeds 8000 and 8001).
4. **test6:** run only after a confirm6 PASS of the same candidate. It is one run (bootstrap seeds 9000 and 9001),
   logged before it runs.
5. Time cap: 2026-12-31.

## 6. Prohibitions

- No reading of dev-confirm-6 or test-6 outside `gate6.py`.
- No tuning, selection or re-tuning on them.
- No dropping of windows or seeds.
- The claim is not changed after a result.
- Every number comes from committed code and files.
- A pass is a claim about Puffer fixed-broadband web video, in simulation.
