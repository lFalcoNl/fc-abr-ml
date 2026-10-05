# Hard-scenario comparison (dev)

Sessions: 200 (40 per type x 5 hard types). Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean QoE per type (bold = best)

| controller | fourg_commute | starlink | wifi_roaming | lte_congested | cellular_tunnel | all hard |
|---|---|---|---|---|---|---|
| ewma | -3.469 | -4.678 | -4.129 | -4.838 | -5.908 | -4.604 |
| bola | 0.322 | -0.385 | -0.660 | -0.712 | -1.604 | -0.608 |
| robustmpc | -0.105 | -0.154 | -0.328 | -0.649 | -0.934 | -0.434 |
| fcabr_safe | -3.436 | -4.423 | -4.634 | -4.131 | -5.013 | -4.327 |
| pensieve_all | 0.794 | 0.780 | 0.630 | 0.308 | -0.039 | 0.495 |
| pensieve_hard | 0.855 | 0.796 | 0.689 | 0.406 | 0.038 | 0.557 |
| pensieve_rtt | 1.019 | 0.854 | **0.818** | 0.617 | 0.066 | 0.675 |
| lookahead_ml | **1.020** | **0.950** | 0.736 | **0.623** | 0.152 | **0.696** |
| lookahead_rules_only | 0.846 | 0.740 | 0.648 | 0.489 | **0.180** | 0.581 |

## lookahead_ml minus each baseline (paired over sessions; t-test, BH-FDR over all 42 tests; Wilcoxon signed-rank as a check)

| scope | baseline | diff | % of baseline | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| all hard | ewma | +5.301 | +115% | 198/200 | 1.2e-59 | 3.3e-33 | BETTER |
| all hard | bola | +1.304 | +215% | 156/200 | 1.4e-22 | 1.7e-22 | BETTER |
| all hard | robustmpc | +1.130 | +260% | 190/200 | 1.4e-31 | 2.8e-31 | BETTER |
| all hard | fcabr_safe | +5.024 | +116% | 200/200 | 8.4e-65 | 3.3e-33 | BETTER |
| all hard | pensieve_all | +0.202 | +41% | 166/200 | 3.4e-13 | 9e-22 | BETTER |
| all hard | pensieve_hard | +0.139 | +25% | 158/200 | 1e-08 | 2.4e-15 | BETTER |
| all hard | pensieve_rtt | +0.021 | +3% | 116/200 | 0.37 | 0.026 | tie |
| fourg_commute | ewma | +4.489 | +129% | 39/40 | 1.2e-10 | 9.5e-12 | BETTER |
| fourg_commute | bola | +0.698 | +216% | 26/40 | 0.00047 | 0.00099 | BETTER |
| fourg_commute | robustmpc | +1.125 | +1073% | 37/40 | 1.7e-08 | 1.6e-09 | BETTER |
| fourg_commute | fcabr_safe | +4.456 | +130% | 40/40 | 1.3e-12 | 5.1e-12 | BETTER |
| fourg_commute | pensieve_all | +0.226 | +29% | 39/40 | 6.8e-15 | 8.5e-08 | BETTER |
| fourg_commute | pensieve_hard | +0.165 | +19% | 35/40 | 7.2e-08 | 8.5e-08 | BETTER |
| fourg_commute | pensieve_rtt | +0.001 | +0% | 18/40 | 0.93 | 0.98 | tie |
| starlink | ewma | +5.628 | +120% | 40/40 | 2.1e-12 | 5.1e-12 | BETTER |
| starlink | bola | +1.335 | +347% | 31/40 | 6.4e-05 | 9.4e-06 | BETTER |
| starlink | robustmpc | +1.104 | +716% | 38/40 | 2.5e-08 | 8.1e-11 | BETTER |
| starlink | fcabr_safe | +5.373 | +121% | 40/40 | 6.5e-14 | 5.1e-12 | BETTER |
| starlink | pensieve_all | +0.171 | +22% | 37/40 | 1e-06 | 1.3e-07 | BETTER |
| starlink | pensieve_hard | +0.154 | +19% | 33/40 | 0.0017 | 4.5e-06 | BETTER |
| starlink | pensieve_rtt | +0.096 | +11% | 31/40 | 0.0063 | 0.00094 | BETTER |
| wifi_roaming | ewma | +4.864 | +118% | 39/40 | 2.2e-12 | 1.3e-11 | BETTER |
| wifi_roaming | bola | +1.395 | +212% | 31/40 | 2.8e-06 | 1.4e-07 | BETTER |
| wifi_roaming | robustmpc | +1.064 | +324% | 38/40 | 1.4e-08 | 1.4e-09 | BETTER |
| wifi_roaming | fcabr_safe | +5.370 | +116% | 40/40 | 4.5e-14 | 5.1e-12 | BETTER |
| wifi_roaming | pensieve_all | +0.105 | +17% | 34/40 | 0.17 | 0.00018 | tie |
| wifi_roaming | pensieve_hard | +0.047 | +7% | 29/40 | 0.44 | 0.0095 | tie |
| wifi_roaming | pensieve_rtt | -0.082 | -10% | 19/40 | 0.23 | 0.39 | tie |
| lte_congested | ewma | +5.461 | +113% | 40/40 | 3e-13 | 5.1e-12 | BETTER |
| lte_congested | bola | +1.334 | +187% | 34/40 | 1.7e-06 | 1e-07 | BETTER |
| lte_congested | robustmpc | +1.272 | +196% | 40/40 | 3.8e-06 | 5.1e-12 | BETTER |
| lte_congested | fcabr_safe | +4.754 | +115% | 40/40 | 6.5e-14 | 5.1e-12 | BETTER |
| lte_congested | pensieve_all | +0.314 | +102% | 36/40 | 1.6e-05 | 4.4e-10 | BETTER |
| lte_congested | pensieve_hard | +0.217 | +53% | 37/40 | 0.0017 | 4.1e-07 | BETTER |
| lte_congested | pensieve_rtt | +0.006 | +1% | 20/40 | 0.93 | 0.53 | tie |
| cellular_tunnel | ewma | +6.060 | +103% | 40/40 | 2.4e-15 | 5.1e-12 | BETTER |
| cellular_tunnel | bola | +1.756 | +110% | 34/40 | 1e-06 | 6.8e-09 | BETTER |
| cellular_tunnel | robustmpc | +1.086 | +116% | 37/40 | 1.7e-06 | 3.7e-09 | BETTER |
| cellular_tunnel | fcabr_safe | +5.166 | +103% | 40/40 | 6.5e-14 | 5.1e-12 | BETTER |
| cellular_tunnel | pensieve_all | +0.191 | n/a (base near 0) | 20/40 | 0.017 | 0.17 | BETTER |
| cellular_tunnel | pensieve_hard | +0.114 | n/a (base near 0) | 24/40 | 0.054 | 0.13 | tie |
| cellular_tunnel | pensieve_rtt | +0.086 | +130% | 28/40 | 0.13 | 0.077 | tie |

Significantly better than every baseline: all hard: no, fourg_commute: no, starlink: YES, wifi_roaming: no, lte_congested: no, cellular_tunnel: no

## All metrics, pooled over the hard set (means per session; last columns: lookahead_ml vs the strongest baseline pensieve_rtt, Wilcoxon, BH over metrics)

| metric | ewma | bola | robustmpc | fcabr_safe | pensieve_all | pensieve_hard | pensieve_rtt | lookahead_ml | lookahead_rules_only | diff vs pensieve_rtt | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | -4.604 | -0.608 | -0.434 | -4.327 | 0.495 | 0.557 | 0.675 | 0.696 | 0.581 | +0.021 | 0.044 | better |
| QoE mu 4.3 | 0.154 | 0.762 | 0.454 | -0.412 | 0.745 | 0.799 | 0.891 | 0.907 | 0.774 | +0.015 | 0.035 | better |
| QoE mu 50 | -18.433 | -4.589 | -3.014 | -15.705 | -0.233 | -0.146 | 0.045 | 0.085 | 0.019 | +0.039 | 0.035 | better |
| log QoE | 0.987 | 1.123 | 0.796 | 0.284 | 1.233 | 1.258 | 1.336 | 1.357 | 1.217 | +0.021 | 0.025 | better |
| HD QoE | 2.505 | 2.875 | 1.605 | 0.399 | 1.835 | 1.919 | 1.985 | 2.033 | 1.873 | +0.048 | 0.00075 | better |
| P.1203 O46 MOS | 1.952 | 2.005 | 1.907 | 1.902 | 1.884 | 1.891 | 1.924 | 1.924 | 1.907 | -0.000 | 0.27 | tie |
| bitrate Mb/s | 2.327 | 1.890 | 1.012 | 1.921 | 1.001 | 1.010 | 1.128 | 1.141 | 0.969 | +0.014 | 0.023 | better |
| bandwidth utilization | 0.600 | 0.488 | 0.260 | 0.489 | 0.275 | 0.275 | 0.307 | 0.310 | 0.256 | +0.003 | 0.025 | better |
| HD share (>= 3 Mb/s) | 44.2% | 34.0% | 11.9% | 31.8% | 0.0% | 0.0% | 0.0% | 0.0% | 1.7% | +0.000 | 0.27 | tie |
| rebuffer s | 11.939 | 5.171 | 1.956 | 8.102 | 0.481 | 0.446 | 0.340 | 0.314 | 0.241 | -0.026 | 0.27 | tie |
| stall events | 3.980 | 1.960 | 0.650 | 2.395 | 0.385 | 0.345 | 0.325 | 0.295 | 0.170 | -0.030 | 0.39 | tie |
| sessions with a stall | 99.0% | 88.5% | 55.0% | 93.5% | 30.5% | 28.0% | 27.5% | 24.5% | 15.5% | -0.030 | 0.34 | tie |
| rebuffer ratio | 0.056 | 0.025 | 0.010 | 0.038 | 0.002 | 0.002 | 0.002 | 0.002 | 0.001 | -0.000 | 0.27 | tie |
| startup s | 7.991 | 0.567 | 1.762 | 8.296 | 0.567 | 0.567 | 0.567 | 0.567 | 0.568 | +0.000 | 1 | tie |
| switches | 12.640 | 17.745 | 10.230 | 25.025 | 12.710 | 9.745 | 12.525 | 11.405 | 8.915 | -1.120 | 8.8e-05 | better |
| smoothness penalty | 0.423 | 0.624 | 0.233 | 0.894 | 0.164 | 0.122 | 0.157 | 0.157 | 0.124 | +0.001 | 0.94 | tie |
