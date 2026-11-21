# Pre-registered rule for the real-scenario TEST (committed before the test split is scored)

The test split of the 10 real scenarios (evidence/real10/scenarios.json; 90 test windows of 240 s from
recordings that are in neither training nor validation) has not been played by any controller. It is
scored ONCE, by `scripts_real10.py test evidence/real10/lock.json`, with the controllers, settings and
files fixed in lock.json and their sha256 digests checked before scoring. The script refuses a second
run. Whatever the outcome, the report is committed as produced; a hypothesis that fails is reported as
failed. No setting is changed after this commit.

## Locked ML (chosen on validation only, see DEVELOPMENT.md)

`riskctl_ml`: the risk-controlled ABR.
* Learned forecaster `evidence/real10/models/rc_s0.pt`: QuantileCapacityNet, 15 quantiles x 10 horizons,
  trained on the train recordings of the 10 scenarios (run d2). Seed 0 was fixed in advance as the
  primary seed; seeds 1 and 2 are scored as robustness rows.
* Chance-constrained MPC (horizon 5, mu 16), stall budget alpha = 0.03, start level z0 = 14 from offline
  conformal risk control on validation, online update step eta = 0.5.
* Regime-conditional budgets on (low level, volatile, after a stall, low buffer), regime step 1.0.

Selection, all on validation: alpha 0.015 was infeasible (d1); alpha 0.03 beat the best competitor in
8/10 scenarios in all three seeds (d2); the regime step 1.0 had the same per-session QoE as 0.5 and 2.0,
the highest stream QoE without stress and tighter per-regime bounds (d4).

## Competitors (real-world algorithms, parameters in BASELINES.md, none learned)

dash.js ThroughputRule, BOLA, dash.js DYNAMIC, BBA-0, hls.js default ABR, FESTIVE, RobustMPC.

## Ablations (scored on the same windows)

`riskctl_seed1`, `riskctl_seed2` (other forecaster seeds), `riskctl_fixed_level` (online control off),
`riskctl_quantile_mpc` (plan on one quantile instead of the chance constraint), and
`riskctl_classical_forecast` (empirical forecaster instead of the learned one).

## Hypotheses and how each is judged

Metric: faithful linear QoE per session, mu = 16, startup priced. Sessions are the 90 test windows.

* **H1 (primary).** Pooled over all test windows, riskctl_ml has a higher mean QoE than each of the 7
  competitors. Test: paired two-sided t-test per competitor, Benjamini-Hochberg over all tests in the
  report at 0.05, with the Wilcoxon signed-rank test as a check. Confirmed if it is BETTER against all 7.
* **H2.** Within each difficulty level (easy: 4 windows, medium: 37, hard: 49), the same comparison.
  Easy has only 4 windows, so a "tie" there is expected from sample size and is reported as such.
* **H3 (descriptive).** riskctl_ml's mean QoE is above the best competitor's in at least 8 of the 10
  scenarios. Per-scenario test windows are 1 to 29, so no per-scenario significance is claimed.
* **H4 (guarantee, per regime).** Each scenario's test windows, and all 90 together, are played as one
  client's stream with the levels carried across sessions. For every stream and regime, the realised
  stall share of played segments is at most alpha + (z0 - Z_MIN) / (eta T) + (floor stalls) / T. This
  holds by construction for any loss sequence; the report shows how tight it is and the residual term.
* **H5 (what the risk control buys).** With the forecast multiplied by 2 (an over-optimistic deployed
  model), on the 90-window stream: (a) online control with regime budgets keeps the realised stall share
  within its bound, and (b) the fixed level exceeds alpha + its start slack, as it did on validation.
  (c) Descriptive: regime budgets lower the stall share in the after-stall and low-buffer regimes
  compared with the global level only.

## What may be claimed from the outcome

Only what the report shows. If H1 fails against a competitor, the paper says so. Session-level wins are
attributed by the ablations (forecaster, planner), not to the online control, which does not change
decisions within a 4-minute session at alpha 0.03 (DEVELOPMENT.md, d2 and d3); the online control is
credited only with the H4/H5 stream results.
