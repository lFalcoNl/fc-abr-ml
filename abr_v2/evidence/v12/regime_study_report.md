# Regime study: where is the ML significantly better? (fresh synthetic, 40 sessions per type)

Mean QoE per type (faithful, mu = 16). Bold = best controller in that type.

| type | ewma | bola | robustmpc | fcabr_safe | pensieve_v12 | pensieve_v11 | comyco_v12 | arbiter | verdict |
|---|---|---|---|---|---|---|---|---|---|
| fiber | **14.86** | 14.45 | 13.36 | 14.86 | 14.58 | 14.71 | 14.45 | 14.71 | ML significantly WORSE than ewma, fcabr_safe |
| cable | 8.36 | 8.55 | 8.62 | 9.01 | 9.69 | 10.20 | **11.04** | 10.17 | ML significantly WORSE than comyco_v12 |
| lte_good | 2.21 | **3.54** | 2.54 | 1.01 | 1.22 | 2.40 | -6.41 | 2.45 | ML significantly WORSE than bola |
| wifi_home | 0.58 | **2.40** | 1.52 | -0.12 | 0.85 | 1.72 | -2.43 | 1.89 | ML significantly WORSE than bola |
| throttled | -0.57 | **0.77** | 0.26 | -0.70 | 0.38 | 0.46 | -0.10 | 0.66 | ML significantly WORSE than bola |
| fourg_commute | -3.47 | 0.32 | -0.10 | -3.44 | 0.57 | **0.71** | -7.32 | 0.57 | better than 4/7; ties the rest |
| starlink | -4.68 | -0.39 | -0.15 | -4.42 | **0.39** | 0.02 | -11.52 | 0.24 | better than 5/7; ties the rest |
| wifi_roaming | -4.13 | -0.66 | -0.33 | -4.63 | **0.41** | 0.19 | -12.24 | 0.23 | better than 5/7; ties the rest |
| lte_congested | -4.84 | -0.71 | -0.65 | -4.13 | **0.41** | 0.14 | -10.33 | -0.04 | ML significantly WORSE than pensieve_v12, pensieve_v11 |
| cellular_tunnel | -5.91 | -1.60 | -0.93 | -5.01 | **0.12** | -0.73 | -7.36 | -0.43 | ML significantly WORSE than pensieve_v12 |

ML minus each baseline per type (sessions won of 40, BH-adjusted p over all 70 tests):

| type | ewma | bola | robustmpc | fcabr_safe | pensieve_v12 | pensieve_v11 | comyco_v12 |
|---|---|---|---|---|---|---|---|
| fiber | -0.15 (1/40, p 0.000)* | +0.26 (40/40, p 0.000)* | +1.35 (40/40, p 0.000)* | -0.15 (1/40, p 0.000)* | +0.13 (40/40, p 0.000)* | +0.00 (0/40, p 1.000) | +0.26 (40/40, p 0.000)* |
| cable | +1.81 (35/40, p 0.000)* | +1.62 (34/40, p 0.000)* | +1.55 (36/40, p 0.000)* | +1.16 (32/40, p 0.000)* | +0.48 (31/40, p 0.002)* | -0.03 (8/40, p 0.704) | -0.87 (7/40, p 0.000)* |
| lte_good | +0.24 (19/40, p 0.477) | -1.09 (9/40, p 0.000)* | -0.09 (19/40, p 0.749) | +1.44 (31/40, p 0.000)* | +1.24 (33/40, p 0.001)* | +0.06 (19/40, p 0.616) | +8.86 (39/40, p 0.000)* |
| wifi_home | +1.31 (35/40, p 0.000)* | -0.51 (7/40, p 0.000)* | +0.37 (26/40, p 0.004)* | +2.01 (37/40, p 0.000)* | +1.04 (38/40, p 0.000)* | +0.17 (26/40, p 0.072) | +4.32 (37/40, p 0.000)* |
| throttled | +1.22 (40/40, p 0.000)* | -0.11 (5/40, p 0.000)* | +0.40 (29/40, p 0.000)* | +1.36 (40/40, p 0.000)* | +0.28 (32/40, p 0.000)* | +0.19 (34/40, p 0.001)* | +0.76 (36/40, p 0.000)* |
| fourg_commute | +4.03 (39/40, p 0.000)* | +0.24 (21/40, p 0.127) | +0.67 (32/40, p 0.000)* | +4.00 (40/40, p 0.000)* | -0.00 (25/40, p 0.988) | -0.15 (12/40, p 0.212) | +7.89 (40/40, p 0.000)* |
| starlink | +4.92 (38/40, p 0.000)* | +0.63 (22/40, p 0.018)* | +0.40 (30/40, p 0.024)* | +4.67 (40/40, p 0.000)* | -0.15 (21/40, p 0.427) | +0.23 (15/40, p 0.324) | +11.76 (40/40, p 0.000)* |
| wifi_roaming | +4.36 (39/40, p 0.000)* | +0.89 (29/40, p 0.000)* | +0.56 (30/40, p 0.001)* | +4.87 (40/40, p 0.000)* | -0.18 (17/40, p 0.100) | +0.05 (12/40, p 0.836) | +12.47 (40/40, p 0.000)* |
| lte_congested | +4.79 (40/40, p 0.000)* | +0.67 (23/40, p 0.008)* | +0.60 (34/40, p 0.000)* | +4.09 (40/40, p 0.000)* | -0.45 (13/40, p 0.005)* | -0.19 (7/40, p 0.039)* | +10.28 (40/40, p 0.000)* |
| cellular_tunnel | +5.48 (40/40, p 0.000)* | +1.17 (31/40, p 0.000)* | +0.50 (26/40, p 0.023)* | +4.58 (40/40, p 0.000)* | -0.55 (1/40, p 0.000)* | +0.30 (18/40, p 0.038)* | +6.92 (26/40, p 0.000)* |

`*` = significant after BH correction.

## Reading (written after scoring; the rule e.g. thresholds was fixed before, 7bbc4f3)

* In NO type is the ML significantly better than all 7 baselines.
* Volatile / fading types (fourg_commute, starlink, wifi_roaming, lte_congested, cellular_tunnel):
  the ML is significantly better than EWMA, RobustMPC, fcabr_safe and Comyco in all five, and
  than BOLA in four (fourg_commute ties); it ties or loses to the RL-trained Pensieve (worse than
  pensieve_v12 in lte_congested and cellular_tunnel).
* Stable or moderate types (lte_good, wifi_home, throttled): BOLA is best and significantly
  better than the ML.
* fiber: EWMA and fcabr_safe best by 0.15 (everyone near the ceiling). cable: Comyco best.
* Against the strongest learned baseline overall (pensieve_v11) the ML is significantly better in
  throttled (+0.19) and cellular_tunnel (+0.30), worse in lte_congested (-0.19), tied elsewhere.
Real-trace breakdown (descriptive, post hoc): evidence/v12/real_situations_descriptive.md.
