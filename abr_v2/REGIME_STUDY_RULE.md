# Regime study rule: where is the ML significantly better? (committed before scoring)

Question: in which kinds of network environment does the frozen ML controller beat the
competitors significantly, and in which does it tie or lose? Every type is reported; nothing is
dropped or re-selected after scoring.

## ML (frozen, no retuning)
The v12 candidate of V12_SELECTION_RULE.md (e51e0a2): artifacts/arbiter_v12c_h15_fc/arbiter_r2.pt
(sha256 661ec74a...), forecaster v12, experts bola (11 s), robustmpc, ewma, pensieve_v12,
pensieve_v11, fcabr_v11.

## Baselines
ewma, bola (11 s), robustmpc, fcabr_safe, pensieve_v12, pensieve_v11, comyco_v12.

## Confirmatory data: the representative set
The ten synthetic environment types of abr.data.scenarios (fiber, cable, lte_good, wifi_home,
starlink, fourg_commute, wifi_roaming, lte_congested, cellular_tunnel, throttled), each realized
on 40 FRESH seeds 300..339 (400 sessions, 240 s traces, 200 s video, real-time physics 32d6758).
These seeds were used for nothing else (train 7,42,123,999 and their *1000+k variants; val
5,19,31,53; eval 8..91; fresh check 101..137).

## Analysis (scripts_regime_report.py)
* Faithful linear QoE, mu = 16, startup priced.
* Per type and per baseline: ML minus baseline over the 40 independent sessions, one-sample t-test;
  BH-FDR over all 70 type x baseline tests.
* "ML significantly better than all" in a type = all 7 adjusted p < 0.05 with positive difference.
* The table reports every type: significantly better than all / better than some, ties the rest /
  significantly worse than a named baseline.

## Real traces (descriptive only)
The real GPS test pool was already scored once (test_scoring_1.json). Any breakdown of it by
environment or situation is POST HOC and is reported as descriptive, never as a confirmed result.
Ceiling scenarios (where nobody can do better) are the next study, under their own rule.
