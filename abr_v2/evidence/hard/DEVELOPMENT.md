# Hard-scenario study: development log (seeds 300..339 only)

Everything below was measured on the DEVELOPMENT seeds (5 hard types x seeds 300..339, or the first
10 or 20 seeds of them where marked). None of it is a result: the confirmation seeds 400..439 decide.
Mean faithful QoE (mu 16) over the hard types, equal weight per type.

## Reference points

| controller | dev QoE | source |
|---|---|---|
| pensieve_v12 (repo, all types + real data, not rerunnable here) | 0.381 | evidence/v12/regime_study.json |
| arbiter (the repo's previous ML) | 0.113 | same |
| pensieve_all (retrained here, all ten types) | 0.495 | pensieve_all_s1.log |
| pensieve_hard seed 1 / seed 2 (hard types) | 0.557 / 0.538 | pensieve_hard_s*.log |
| pensieve_rtt seed 1 (hard types + RTT inputs) | 0.669 | pensieve_rtt_s1.log |
| clairvoyant planner with the true future (seeds 300..309) | 2.44 | scratch check of the planner |
| planner with the TRUE generator and TRUE hidden channel state (300..309) | 0.73 to 0.80 | non-causal bound for this planner family |

The last row matters: even knowing the generator's exact hidden state (more than any player can
observe) the expected-value planner only reaches about 0.8 on these seeds. The causal headroom above
the best baseline is therefore small; the 2.4 clairvoyant ceiling is mostly unreachable foresight.

## What was tried for the ML

| design | dev QoE | note |
|---|---|---|
| analog-ensemble channel model + rollouts with a rate rule (all-type bank, 46k situations) | 0.38 to 0.44 (300..309) | |
| same, open-loop sequence MPC | 0.27 to 0.35 | over-conservative without recourse |
| same, best continuation from a family of rate rules ("policy" mode), hard-type bank 115k | 0.52 (300..319) | random search over 20 settings |
| same, without RTT features | 0.41 (300..319) | RTT carries the fade precursor |
| same, bank 345k (variants 0..119) | 0.56 (300..319) | more data helps |
| regression-learned value network instead of neighbours (training/qplan.py, 1.15M samples) | 0.38 (300..319) | noisy targets; dropped |
| planner over pensieve_all as the continuation policy, bank 864k | 0.59 to 0.635 vs 0.508 base (300..319) | rollout improvement works |
| **planner over pensieve_rtt, H 6, k 96, terminal 0.25, net-only continuation** | **0.736 vs 0.669 base (300..339)** | chosen |
| same with H 3 / H 4 / H 4 net-only | 0.679 / 0.718 / 0.729 | |
| expert iteration: planner distilled into pensieve_rtt (58.8k decisions on held-apart training variants 300..359) | network alone 0.703, planner over it 0.727 | no gain over the chosen planner; not used |

Preliminary paired report of the chosen design on development: dev_report_prelim.md (significantly
better than every baseline pooled, p_adj 1e-6 vs pensieve_rtt; better in 4 of 5 types, tie in
lte_congested). Being development data that the design was selected on, it is optimistic by
construction.

## Amendment 1: the risk-controlled rebuild (riskctl_ml), development only

The project owner asked that only the proposed controller be learned and that it carry real novelty.
The lookahead planner above was dropped: it gained about +0.02 over its base network, and world-model
ABR is published. Its replacement is described in HARD_SCENARIO_RULE.md, Amendment 1.

| design (seeds 300..339) | dev QoE | stall share of played segments |
|---|---|---|
| quantile MPC, level 6 (default) | 0.45 | 2.8% |
| quantile MPC, best level 3, eta 1 | 0.66 | 1.1% |
| quantile MPC, empirical (classical) forecast | -1.23 | 5.8% |
| chance-constrained MPC, level 4 or above | 0.72 | 1.0% |
| chance-constrained, horizon 4 / horizon 6 with step 1 / terminal buffer value 0.05 / planner mu 24 | 0.69 / 0.70 / 0.71 / 0.66 | |

Offline conformal risk control on 400 training sessions (crc_calibration.json): the mean stall share
rises from 0.30% at level 0 to 1.15% at level 6 and above. alpha 0.015 gives z0 = 14 and alpha 0.01
gives z0 = 1.

Stress test (guarantee_dev.jsonl): the 200 development sessions are played as one client's stream, and
the forecast is scaled by s to make it over-optimistic.

| s | fixed level: stall share / QoE | online control, alpha .005 / .01 / .015: stall share | QoE |
|---|---|---|---|
| 1 | 1.03% / 0.72 | 0.76% / 1.03% / 1.03% | 0.70 to 0.72 |
| 1.5 | 5.93% / -0.25 | 0.84% / 1.34% / 1.83% | 0.62 to 0.68 |
| 2 | 15.99% / -4.89 | 0.87% / 1.37% / 1.86% | 0.46 to 0.53 |

Every online row is within its deterministic bound alpha + (z0 - Z_MIN) / (eta T) = alpha + 0.0057
(T = 9200 played segments).
