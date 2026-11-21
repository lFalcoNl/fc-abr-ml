# Pre-registration 6: hybrid RC-ABR 6 against two Fugu approximations, MPC and Pensieve-Puffer, on fresh Puffer days

Frozen 2026-10-19. It is binding from the commit that writes `PREREG6.lock`, which comes before the first
`confirm6` look is logged. Development history:
- `PREREG6_PLAN.md`: goal, data, amendment A1;
- `PREREG6_REVIEW.md`: the code review;
- `LEDGER.jsonl`: iterations P6-*.

## 0. What is closed, what is known

- **PREREG5 is closed** with a pass of its tiered claim. Its days (2022-04 and 2022-09) and PREREG3/4's (2022-03
  and 2022-06) are spent.
- **The development loop's goal was strict dominance** (QoE and all five stall metrics superior to every
  comparator). It was not reached on fresh data:
  - On TRAIN-select a candidate passed every test seed by seed (P6-g4-mu32).
  - On dev-select-6 (2022-02-15..21, never used before PREREG6), the margin over the original Fugu approximation
    (TTP-MPC) shrank. QoE, rebuffer time and longest stall stayed positive but not significant (P6-dev6-g4,
    P6-dev6-g5s-h16, P6-dev6-hybrid-mu).
  - The owner then chose one last lever (the hybrid predictor) followed by a fall-back to a tiered claim. This
    file registers that claim.
- **Selection history (disclosed):**
  - TRAIN-select (8000..9999) was read in every iteration.
  - dev-select-6 was read for the g4, g5s and hybrid variants, and the claim below was set from its evidence.
  - Both are optimistic for the selected candidate.
  - The confirmation and test days have never been read.

## 1. Candidate `h1` (`candidates6/h1.json`)

RC-ABR 6 (`abr/policy/rcabr6.py`) with the hybrid DP planner:
- **Capacity forecaster:** the g4 quantile MLP (`p6_models/rc6_g4_s{0..4}.pt`; RTT-corrected goodputs, segment
  sizes and RTT as inputs; 15 quantiles to 0.99; horizons to 48 s; trained on 28,000 TRAIN windows plus one
  DAgger round).
- **Transmission-time predictor:** the ML's own size-conditioned predictor (`p6_models/ml_ttp_s{1..5}.npz`;
  same recipe and data as TTP-MPC6's, independent seeds).
- **Planner:** a stochastic DP over (buffer level, last rung) with a 12-segment horizon. Each segment's download
  time is an even mixture of the two models' distributions. The planning stall weight is 16 (the metric's own).
- **Safety filter:** the first rung must have a 5-segment plan that does not stall on the forecast's
  10%-quantile capacity curve.
- **Startup:** the lowest rung until playback starts.

ML seed k uses forecaster k and predictor k + 1. The candidate file holds every checkpoint's sha256, which
`gate6.py` verifies.

## 2. Comparators (settings frozen on dev-select-6, `p6_runs/comparators6.json`)

- **TTP-MPC:** the Fugu approximation with PREREG4's predictor (2,000 TRAIN windows); horizon 5; startup rule.
- **TTP-MPC6:** the same planner with its predictor retrained by the locked PREREG4 trainer on the forecaster's
  28,000 TRAIN windows (data parity); horizon 5; startup rule.
- **MPC:** horizon 3; startup rule.
- **Pensieve-Puffer:** unchanged.

TTP-MPC, TTP-MPC6 and MPC horizons were tuned once over {5, 3, 8} on dev-select-6 by pooled linear QoE.

## 3. Claim (`claim6.PREREG6_SPEC`)

For the ML's 5-seed per-window mean **and each of the 5 seeds alone**:

| comparator | linear QoE | stall count, stalled share | rebuffer time, rebuffer ratio, longest stall | startup |
|---|---|---|---|---|
| MPC | superior | superior | superior | non-inferior |
| Pensieve-Puffer | superior | superior | superior | non-inferior |
| TTP-MPC6 (data-parity Fugu approximation) | **superior** | superior | non-inferior | non-inferior |
| TTP-MPC (Fugu approximation) | non-inferior | superior | non-inferior | non-inferior |

**Non-inferiority margins** (ML no worse than the comparator by more than):
- QoE: 2% of |mean B|;
- rebuffer time and longest stall: max(10% of mean B, 0.05 s);
- rebuffer ratio: 10% of mean B;
- startup: max(10% of mean B, 0.25 s).

**Statistics:**
- One-sided recording-clustered paired bootstrap, 10,000 resamples, alpha 0.05.
- Intersection-union over 4 comparators x 7 tests x 6 units, so no multiplicity adjustment.
- A second bootstrap seed must also pass.

**What a pass means:** the ML is strictly better than MPC and Pensieve-Puffer on every metric. It has higher QoE
and fewer stalls than the data-parity Fugu approximation. It stalls in fewer sessions and less often than the
original Fugu approximation, at non-inferior QoE and stall duration.

**Explicitly not claimed:** QoE superiority, or shorter stalls, against the original TTP-MPC.

Reported but not part of the claim: bitrate, switches, P.1203, the QoE decomposition, BOLA.

## 4. Data

| split | days | windows | use |
|---|---|---|---|
| train6 | 2022-01-01 to 14 | positions 0..7999, 10000..29999 | forecasters, both transmission-time predictors |
| train-select | 2022-01-01 to 14 | positions 8000..9999 | development selection |
| dev-select-6 | 2022-02-15 to 21 | first 1500 | comparator tuning, candidate check, claim design |
| dev-confirm-6 | 2022-11-01 to 07 | first 1500 | one look per candidate (at most 2) |
| test-6 | 2023-01-01 to 07 | first 3000 | the single sealed run |

Trace rule, windowing and physics are PREREG4's (physics v4, abandonment rule A1). Only `gate6.py` can build or
read dev-confirm-6 and test-6.

## 5. Procedure and gates

1. This file, the code, the candidate and `PREREG6.lock` are committed and pushed.
2. **confirm6:** the look is logged in `TEST_LOOKS.jsonl` with the candidate's and the lock's hashes and pushed,
   then run once (bootstrap seeds 8000 and 8001).
3. **test6:** run only after a confirm6 PASS of the same candidate. It is one run (bootstrap seeds 9000 and 9001),
   logged before it runs.
4. Every result is reported whatever it says. A fail is not rescued: no re-tuning, no new candidate on these
   days.
5. Time cap: 2026-12-31.

## 6. Prohibitions

- No reading of dev-confirm-6 or test-6 outside `gate6.py`.
- No tuning, selection or re-tuning on them.
- No dropping of windows or seeds.
- The claim is not changed after a result.
- Every number comes from committed code and files.
- A pass is a claim about Puffer fixed-broadband web video, in simulation.
