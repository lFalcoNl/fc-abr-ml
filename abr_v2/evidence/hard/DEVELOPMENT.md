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
