# Pre-registered rule for the RC-ABR v2 TEST (committed before the v2 test is scored)

The v2 test is scored ONCE, by `scripts_real10_v2.py test evidence/real10/v2/lock.json`, with the
controllers, settings and files fixed in lock.json and their sha256 digests checked before scoring. The
script refuses a second run. Whatever the outcome, the report is committed as produced; a hypothesis
that fails is reported as failed. No setting is changed after this commit.

## Test data

* **Primary: external scenarios** (pool.json). 126 windows of 240 s from 4 scenarios that v1 did not
  choose: belgium_4g:bicycle (4), belgium_4g:foot (9), belgium_4g:train (6), norway_3g:tram (107). No
  recording of these scenarios was used for training, allocation, calibration or development. All four
  are level "medium" by the v1 difficulty index, so the primary test has one level. norway_3g:tram holds
  85% of the windows, so per-scenario means are reported next to the pooled result.
* **Secondary: the 90 v1 test windows** of the 10 scenarios (easy 4, medium 37, hard 49). Their v1
  results are already known, so they are reported only as secondary.

## Locked ML (chosen on validation only, DEVELOPMENT.md d1 to d9)

`rcabr_v2`: the cell-wise risk-controlled ABR with a gated online recalibration.
* Forecaster `evidence/real10/models/onpbig3_s3.pt`: QuantileCapacityNet (15 quantiles x 10 horizons),
  hidden 256, 24 epochs, seed 3, trained on the TRAIN windows of the 10 scenarios with one round of
  on-policy data aggregation (the training situations also include those visited by the v1 controller
  rc_s0.pt).
* Chance-constrained MPC (horizon 5, mu 16), stall budget alpha = 0.03, online level control eta 0.5,
  five state cells with start level 14 each (CRC on validation keeps 14), cell step 1.0.
* Online recalibration of the forecast quantiles (step 0.05), switched on per session only when a
  betting martingale on the PIT of the forecast exceeds 2 / 0.05 (Ville's inequality: a calibrated
  forecaster triggers it with probability at most 0.05).

Selection (PROTOCOL.md rule): highest pooled validation QoE (5.028, d8) among variants with a feasible
CRC certificate and every validation stream bound kept (d9). The forecaster was retrained during
development, which departs from PROTOCOL.md; the v1 forecaster is scored as the ablation
`v2_v1_forecaster` so the effect of that change is measured on the test.

## Competitors (real-world algorithms, parameters in ../BASELINES.md, none learned)

dash.js ThroughputRule, BOLA, dash.js DYNAMIC, BBA-0, hls.js default ABR, FESTIVE, RobustMPC. Same code
and parameters as in v1 (sha256 in lock.json).

## Ablations (scored on the same windows)

* `v2_seed0`, `v2_seed1`, `v2_seed2`, `v2_seed4`: the same recipe with forecaster seeds 0, 1, 2, 4.
* `v1_locked`: v1 exactly as locked in ../lock.json.
* `v2_v1_forecaster`: v2 with the v1 forecaster rc_s0.pt.
* `v2_no_recal`: recalibration off. `v2_recal_always`: recalibration on from the first segment, no gate.
* `v2_cells_off`: one level for every cell.
* `x2_v2`, `x2_v2_no_recal`, `x15_v2`, `x15_v2_no_recal`: the forecast multiplied by 2 or 1.5 (an
  over-optimistic deployed model), with and without the gated recalibration.

## Hypotheses and how each is judged

Metric: faithful linear QoE per session, mu = 16, startup priced. Every other metric in the report is
secondary. Statistics: paired two-sided t-test, Benjamini-Hochberg at 0.05 over the tests of one table,
Wilcoxon signed-rank as a check, 95% bootstrap interval.

* **H1 (primary).** On the external windows, pooled, rcabr_v2 has a higher mean QoE than each of the 7
  competitors. Confirmed if BETTER against all 7.
* **H2 (seeds).** On the external windows, each of the 5 seeds of the recipe (rcabr_v2 and v2_seed0,
  1, 2, 4), tested alone with BH over its own tests, is BETTER than all 7 competitors pooled.
* **H3 (over v1).** On the external windows, rcabr_v2 minus v1_locked is positive and significant in the
  pre-registered pair table.
* **H4 (stress).** On the external windows, x2_v2 minus x2_v2_no_recal and x15_v2 minus x15_v2_no_recal
  are positive and significant.
* **H5 (guarantee).** On the external stream and on the v1 test stream (one client, levels carried
  across sessions), the realised stall share of rcabr_v2 and of x2_v2 is within its bound, globally and
  per cell. This holds by construction; the report shows how tight it is.
* **H6 (secondary).** On the 90 v1 test windows, rcabr_v2 is BETTER than all 7 competitors pooled, on
  medium and on hard. Easy has 4 windows, so a tie there is expected from sample size.
* **Descriptive.** Per scenario means, tail statistics (median, p10, CVaR10), the gate firing rate, the
  remaining pair tests (rcabr_v2 against v2_v1_forecaster, v2_no_recal, v2_recal_always, v2_cells_off)
  and every benchmark metric.

## What may be claimed from the outcome

Only what the report shows. A failed hypothesis is reported as failed, a loss to a competitor or to v1
as a loss. Gains are attributed by the ablations: the forecaster recipe by v2_v1_forecaster and the
seeds, the recalibration by the no-recal and stress pairs, the cells by v2_cells_off.
