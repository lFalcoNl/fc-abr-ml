# Real-scenario development log (VALIDATION windows only; the test split is untouched)

Every configuration tried is listed here with its validation result, including the ones that lost.
Win criterion (REAL_STUDY_PROMPT.md section 4): mean QoE above the best competitor in at least 8 of 10
scenarios on validation.

## Scenarios (CI run 37448556243, committed before any controller ran)

2 easy (belgium_4g car, bus), 3 medium (belgium_4g tram, ireland_5g static, norway_3g bus), 5 hard
(norway_3g train, ferry, metro, car; ireland_5g driving). See scenarios.md. Validation windows per
scenario: 3, 4, 3, 12, 6, 7, 17, 12, 8, 1 (norway_3g:car has a single validation window, so its
validation verdict is noise; this is a property of the committed split and is not changed).

## d1 (CI run 37449107433), spec real10_specs/dev_d1.json

Forecaster: QuantileCapacityNet, hidden 128, 12 epochs, seeds 0/1/2, trained on the decision situations
of the TRAIN recordings only (behaviours RobustMPC, BOLA, dash.js throughput). Offline CRC of the start
level on validation windows.

| variant | wins vs best competitor | pooled QoE | note |
|---|---|---|---|
| rc (chance, alpha 0.015) seeds 0/1/2 | 3/10, 3/10, 3/10 | 2.80 / 3.08 / 3.01 | CRC infeasible, z0 fell back to 0 (most cautious) |
| rc_reg (regime budgets, alpha 0.015) | 3/10 x3 | 2.75 / 3.02 / 2.96 | same fallback |
| rc_a03 (alpha 0.03) seed 0 | **8/10** | **4.93** | z0 = 14; loses metro (-4.586 vs BOLA -4.532) and car (1 window) |
| rc_fixed (online off, alpha 0.015) | 3/10 | 2.57 | |
| rc_quant (quantile MPC) | 3/10 | 2.90 | |
| rc_emp (classical forecast) | 4/10 | 3.79 | |
| best competitor pooled | | 3.52 (RobustMPC) | |

Finding: the CRC bound at the most cautious level is about 0.024 on validation, because some 3G stalls
(metro tunnels) cannot be avoided by any plan. alpha = 0.015 is therefore infeasible on real data and
the controller degenerates to maximum caution. alpha must be chosen at or above the attainable floor.
Weaknesses of rc_a03: many quality switches (11 on 3G bus, 13 on 5G driving) and low bitrate on 3G.

## d2 (CI run 37459647109), spec real10_specs/dev_d2.json

| variant | wins vs best competitor | pooled QoE |
|---|---|---|
| rc (chance, alpha 0.03) seeds 0/1/2 | **8/10, 8/10, 8/10** | 4.93 / 4.90 / 4.92 |
| rc_reg (regime budgets) seeds 0/1/2 | 8/10 x3 | identical to rc |
| rc_a05, rc_eta1 (eta 1.0), rc_fixed (online off) | 8/10 | identical to rc |
| rc_tw (terminal buffer value 0.5) | 8/10 | 4.90 |
| rc_quant (quantile MPC, z0 = 4) | 6/10 | 4.57 |
| rc_emp (classical empirical forecast) | 4/10 | 3.80 |
| best competitor pooled | | 3.52 (RobustMPC) |

Losses in every seed: norway_3g:metro (by 0.05 to 0.07 QoE against BOLA) and norway_3g:car (1 window).
Mean stall share of played segments rc#0: 1.3%; sessions with any stall: rc 26%, RobustMPC 33%, BOLA 36%.

Honest reading: offline CRC puts the start level at the top quantile (z0 = 14, tau 0.9), and within a
4-minute session the online level and the regime levels move too little to change any decision, so
online, fixed, regime and alpha 0.05 variants are identical per session. The per-session win comes from the
learned forecaster (classical forecast: 4/10) and the chance-constrained expected-QoE planner (quantile
planner: 6/10). What the risk control adds has to be shown where it acts: over a client's long stream and
when the deployed forecaster is miscalibrated. That is run d3.

## d3 (CI run 37476842461), spec real10_specs/dev_d3.json: what the risk control buys

Forecaster rc_s0 from d2, z0 = 14. Per session (levels restart at z0 every 4-minute session) the online,
regime and fixed variants are again identical, also at alpha 0.01 and 0.05. Played as ONE client's stream
(all validation windows back to back, levels carried across sessions; 3358 played segments):

| variant | global stall share (bound) | low level | volatile | after stall | low buffer |
|---|---|---|---|---|---|
| ml (regimes, forecast as trained) | 1.28% (4.55%) | 5.2% | 2.4% | 26.8% | 33.3% |
| forecast x1.5, regimes | 2.65% (4.55%) | 6.2% | 3.9% | 19.4% | 25.0% |
| forecast x1.5, global level only | 2.65% | 6.0% | 3.8% | 21.6% | 27.3% |
| forecast x1.5, fixed level | 3.25% | 6.0% | 3.9% | 22.4% | 31.1% (above its bound 26.4%) |
| forecast x2, regimes | **3.10%** (4.55%) | 6.5% | 3.5% | 18.1% | 18.9% |
| forecast x2, global level only | 3.19% | 7.3% | 3.1% | 18.8% | 21.4% |
| forecast x2, fixed level | **9.86%** (bound violated) | 9.9% | 6.7% | 36.4% | 39.9% |

Reading: with a forecaster that overestimates capacity 2x, the online control holds the client's stall
share at 3.1% against the 3% target, while the same controller at a fixed level stalls on 9.9% of
segments. Regime budgets lower the stall share in the low-buffer regime (18.9% vs 21.4%) and after a
stall (18.1% vs 18.8%) only slightly, because each regime level starts at z0 = 14 and descends by
eta(1 - alpha) per stall, too slowly for the few hundred segments a regime gets. No stall happened at the
floor (residual term 0 everywhere). Next (d4): a larger step for the regime levels, and stream QoE.

## d4 (CI run 37479747571), spec real10_specs/dev_d4.json: regime step

Per session, the regime step 0.5, 1.0 and 2.0 are identical (8/10, pooled 4.926). On the one-client
validation stream (3358 segments):

| variant | stream QoE | global | low level | volatile | after stall | low buffer |
|---|---|---|---|---|---|---|
| regimes, step 0.5 | 4.884 | 1.28% | 5.2% (bound 13.3%) | 2.4% (8.5%) | 26.8% (66.4%) | 33.3% (75.2%) |
| regimes, step 1.0 | **4.912** | 1.31% | 5.3% (8.3%) | 2.9% (5.7%) | 27.7% (34.3%) | 33.8% (38.1%) |
| regimes, step 2.0 | 4.885 | 1.28% | 5.2% (6.2%) | 2.8% (4.4%) | 26.8% (27.4%) | 32.9% (34.5%) |
| x2 forecast, regimes step 1.0 | 4.446 | 3.07% | 7.7% | 3.4% | 16.5% | 18.8% |
| x2 forecast, regimes step 2.0 | 4.358 | 3.07% | 7.3% | 3.3% | 16.2% | 18.4% |
| x2 forecast, global level only | 4.522 | 3.19% | 7.3% | 3.1% | 18.8% | 21.4% |
| x2 forecast, fixed level | 2.659 | 9.86% | 9.9% | 6.7% | 36.4% | 39.9% |

Regime budgets trade a little stream QoE under stress (4.45 vs 4.52) for fewer stalls in the regimes
where stalls cluster (after a stall 16.5% vs 18.8%, low buffer 18.8% vs 21.4%), and their bounds tighten
with the step. Chosen for the test: regime step 1.0 (best unstressed stream QoE, bounds about twice as
tight as 0.5). This closes development; the rule and lock are RULE.md and lock.json.
