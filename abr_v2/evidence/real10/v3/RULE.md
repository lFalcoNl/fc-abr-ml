# Pre-registered rule for the RC-ABR v3 TEST (committed before the v3 test is scored)

The v3 test is scored ONCE, by `scripts_real10_v3.py test evidence/real10/v3/lock.json`, with the
controllers, settings and files fixed in lock.json and their sha256 digests checked before scoring.
The script refuses a second run. Whatever the outcome, the report is committed as produced; a
hypothesis that fails is reported as failed. No setting is changed after this commit.

## Test data: the fresh Irish 4G LTE set

Raca et al., MMSys 2018 (Zenodo 1219679, CC BY 4.0), zip sha256 45e95f8a...e6bd. 10 scenarios (mobility
mode x operator) and their levels were fixed from bandwidth alone by the v1 rule before any controller
ran on this dataset (fresh/scenarios.md): easy 2 (26 windows), medium 3 (323), hard 5 (241); 590
windows of 240 s. No recording of this dataset was used for training, development, selection or
calibration. RTT 45 ms as for the other LTE sets.

## Locked ML (chosen on the development pool only, DEVELOPMENT.md d1 to d15)

`rcabr_v3`: the v2 cell-wise risk control with gated online recalibration, and the v3 planner
(src/abr/policy/riskctl3.py):
* scenario-tree recourse with 5 groups of forecast quantile scenarios, in the calm and low-level cells
  only (open loop after a stall, at low buffer, on a volatile link);
* switch weight 1.5 in planning, no up-switch right after a down-switch (hold 1);
* end-of-horizon buffer valued at 0.2 x the forecast link rate (capped at the top rung) per second;
* lowest rung until playback starts;
* forecaster: quantile average of 5 QuantileCapacityNets (onpbig seeds 0 to 4, the v2 recipe: TRAIN
  windows of the 10 v1 scenarios, on-policy data aggregation with rc_s0, hidden 256, 24 epochs).

Seeds: `rcabr_v3_g1` to `rcabr_v3_g4`, the same controller with 4 more ensembles of 5 independently
trained forecasters each (seeds 5 to 24, same recipe and data, v3/models.json). Development check of
all 5 ensembles: d15.

## Competitors (real-world algorithms, parameters in ../BASELINES.md, none learned)

dash.js ThroughputRule, BOLA, dash.js DYNAMIC, BBA-0, hls.js default ABR, FESTIVE, RobustMPC. Same code
and parameters as in v1 and v2.

## Ablations (same windows)

* `rcabr_v2`: v2 exactly as locked in ../v2/lock.json. `v1_locked`: v1 exactly as locked.
* `v3_single`: rcabr_v3 with the single forecaster onpbig3_s3 (the ensemble's effect).
* `v3_open_loop`: rcabr_v3 without recourse (the recourse's effect).
* `v3_v2_planner`: the v2 planner settings with the v3 ensemble (all planner changes together).
* `x2_v3`, `x2_v3_no_recal`: rcabr_v3 with the forecast multiplied by 2 (an over-optimistic deployed
  model), with and without the gated recalibration.

## Hypotheses and how each is judged

Metric: faithful linear QoE per session, mu = 16, startup priced. Statistics as in v2: paired
two-sided t-test with Benjamini-Hochberg at 0.05 over the tests of one table, Wilcoxon signed rank
(BH) for per-session dominance, 95% bootstrap intervals.

* **H1 (primary).** Pooled over the 590 fresh windows, rcabr_v3 has a higher mean QoE than each of the
  7 competitors: BETTER against all 7.
* **H2 (every level).** The same on easy, medium and hard separately. Easy has 26 windows.
* **H3 (per session).** rcabr_v3 wins per session against each of the 7, pooled and at every level:
  median session difference above 0 and Wilcoxon p_adj < 0.05.
* **H4 (seeds).** Each of the 5 ensembles (rcabr_v3, g1 to g4), tested alone with BH over its own
  tests, is BETTER than all 7 pooled and at every level.
* **H5 (over v2).** rcabr_v3 minus rcabr_v2 is positive and significant in the pair table.
* **H6 (no stall or startup weak spot).** For rcabr_v3, no stall or startup metric (rebuffer seconds,
  stall events, sessions with a stall, longest stall, startup) is significantly worse than any
  competitor (pooled Wilcoxon, BH over metrics x competitors), and the QoE with the switch term
  counted 2 and 4 times and the QoE with mu 50 are not significantly worse than any competitor.
* **H7 (guarantee).** On the fresh stream (one client, levels carried across sessions) the realised
  stall share of rcabr_v3 and of x2_v3 is within its bound, globally and per cell.
* **Reported, not hypotheses.** Raw switch count, smoothness penalty and oscillations: on the
  development pool rcabr_v3 switches more often than hls.js, FESTIVE, dash.js Throughput and
  RobustMPC; every way found of reducing this lost QoE on 3G links (DEVELOPMENT.md d7, d8). The test
  reports them in full. Also reported: per-scenario means and per-session medians for every scenario,
  the tails (median, p10, CVaR10), every benchmark metric, the ablation pairs and the gate firing rate.

## What may be claimed from the outcome

Only what the report shows. A failed hypothesis is reported as failed, a loss as a loss. The ensemble,
recourse and planner contributions are attributed by v3_single, v3_open_loop and v3_v2_planner; the
recalibration by the x2 pair.
