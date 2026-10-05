# Hard-scenario comparison (dev), classical baselines only

Same sessions as dev_final.json, Pensieve rows dropped.

Sessions: 200 (40 per type x 5 hard types). Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean QoE per type (bold = best)

| controller | fourg_commute | starlink | wifi_roaming | lte_congested | cellular_tunnel | all hard |
|---|---|---|---|---|---|---|
| ewma | -3.469 | -4.678 | -4.129 | -4.838 | -5.908 | -4.604 |
| bola | 0.322 | -0.385 | -0.660 | -0.712 | -1.604 | -0.608 |
| robustmpc | -0.105 | -0.154 | -0.328 | -0.649 | -0.934 | -0.434 |
| fcabr_safe | -3.436 | -4.423 | -4.634 | -4.131 | -5.013 | -4.327 |
| lookahead_ml | **1.020** | **0.950** | **0.736** | **0.623** | 0.152 | **0.696** |
| lookahead_rules_only | 0.846 | 0.740 | 0.648 | 0.489 | **0.180** | 0.581 |

## lookahead_ml minus each baseline (paired over sessions; t-test, BH-FDR over all 24 tests; Wilcoxon signed-rank as a check)

| scope | baseline | diff | % of baseline | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| all hard | ewma | +5.301 | +115% | 198/200 | 7e-60 | 1.9e-33 | BETTER |
| all hard | bola | +1.304 | +215% | 156/200 | 8.1e-23 | 9.6e-23 | BETTER |
| all hard | robustmpc | +1.130 | +260% | 190/200 | 8.1e-32 | 1.6e-31 | BETTER |
| all hard | fcabr_safe | +5.024 | +116% | 200/200 | 4.8e-65 | 1.9e-33 | BETTER |
| fourg_commute | ewma | +4.489 | +129% | 39/40 | 8.2e-11 | 6.2e-12 | BETTER |
| fourg_commute | bola | +0.698 | +216% | 26/40 | 0.00034 | 0.0008 | BETTER |
| fourg_commute | robustmpc | +1.125 | +1073% | 37/40 | 1.2e-08 | 1.1e-09 | BETTER |
| fourg_commute | fcabr_safe | +4.456 | +130% | 40/40 | 8.8e-13 | 3.4e-12 | BETTER |
| starlink | ewma | +5.628 | +120% | 40/40 | 1.4e-12 | 3.4e-12 | BETTER |
| starlink | bola | +1.335 | +347% | 31/40 | 4.6e-05 | 7.2e-06 | BETTER |
| starlink | robustmpc | +1.104 | +716% | 38/40 | 1.7e-08 | 5.2e-11 | BETTER |
| starlink | fcabr_safe | +5.373 | +121% | 40/40 | 4.1e-14 | 3.4e-12 | BETTER |
| wifi_roaming | ewma | +4.864 | +118% | 39/40 | 1.5e-12 | 8.7e-12 | BETTER |
| wifi_roaming | bola | +1.395 | +212% | 31/40 | 2e-06 | 1e-07 | BETTER |
| wifi_roaming | robustmpc | +1.064 | +324% | 38/40 | 9.9e-09 | 9.5e-10 | BETTER |
| wifi_roaming | fcabr_safe | +5.370 | +116% | 40/40 | 3e-14 | 3.4e-12 | BETTER |
| lte_congested | ewma | +5.461 | +113% | 40/40 | 1.9e-13 | 3.4e-12 | BETTER |
| lte_congested | bola | +1.334 | +187% | 34/40 | 1.2e-06 | 7.4e-08 | BETTER |
| lte_congested | robustmpc | +1.272 | +196% | 40/40 | 2.7e-06 | 3.4e-12 | BETTER |
| lte_congested | fcabr_safe | +4.754 | +115% | 40/40 | 4.1e-14 | 3.4e-12 | BETTER |
| cellular_tunnel | ewma | +6.060 | +103% | 40/40 | 1.3e-15 | 3.4e-12 | BETTER |
| cellular_tunnel | bola | +1.756 | +110% | 34/40 | 7.3e-07 | 4.4e-09 | BETTER |
| cellular_tunnel | robustmpc | +1.086 | +116% | 37/40 | 1.2e-06 | 2.5e-09 | BETTER |
| cellular_tunnel | fcabr_safe | +5.166 | +103% | 40/40 | 4.1e-14 | 3.4e-12 | BETTER |

Significantly better than every baseline: all hard: YES, fourg_commute: YES, starlink: YES, wifi_roaming: YES, lte_congested: YES, cellular_tunnel: YES

## All metrics, pooled over the hard set (means per session; last columns: lookahead_ml vs the strongest baseline robustmpc, Wilcoxon, BH over metrics)

| metric | ewma | bola | robustmpc | fcabr_safe | lookahead_ml | lookahead_rules_only | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | -4.604 | -0.608 | -0.434 | -4.327 | 0.696 | 0.581 | +1.130 | 1.6e-31 | better |
| QoE mu 4.3 | 0.154 | 0.762 | 0.454 | -0.412 | 0.907 | 0.774 | +0.453 | 1.9e-29 | better |
| QoE mu 50 | -18.433 | -4.589 | -3.014 | -15.705 | 0.085 | 0.019 | +3.098 | 1.9e-31 | better |
| log QoE | 0.987 | 1.123 | 0.796 | 0.284 | 1.357 | 1.217 | +0.561 | 6.6e-33 | better |
| HD QoE | 2.505 | 2.875 | 1.605 | 0.399 | 2.033 | 1.873 | +0.427 | 9.3e-10 | better |
| P.1203 O46 MOS | 1.952 | 2.005 | 1.907 | 1.902 | 1.924 | 1.907 | +0.017 | 0.0025 | better |
| bitrate Mb/s | 2.327 | 1.890 | 1.012 | 1.921 | 1.141 | 0.969 | +0.129 | 7.3e-11 | better |
| bandwidth utilization | 0.600 | 0.488 | 0.260 | 0.489 | 0.310 | 0.256 | +0.050 | 8.6e-14 | better |
| HD share (>= 3 Mb/s) | 44.2% | 34.0% | 11.9% | 31.8% | 0.0% | 1.7% | -0.119 | 2.7e-30 | worse |
| rebuffer s | 11.939 | 5.171 | 1.956 | 8.102 | 0.314 | 0.241 | -1.642 | 2.9e-14 | better |
| stall events | 3.980 | 1.960 | 0.650 | 2.395 | 0.295 | 0.170 | -0.355 | 4.5e-09 | better |
| sessions with a stall | 99.0% | 88.5% | 55.0% | 93.5% | 24.5% | 15.5% | -0.305 | 3.1e-11 | better |
| rebuffer ratio | 0.056 | 0.025 | 0.010 | 0.038 | 0.002 | 0.001 | -0.008 | 2.9e-14 | better |
| startup s | 7.991 | 0.567 | 1.762 | 8.296 | 0.567 | 0.568 | -1.195 | 2.7e-30 | better |
| switches | 12.640 | 17.745 | 10.230 | 25.025 | 11.405 | 8.915 | +1.175 | 0.0047 | worse |
| smoothness penalty | 0.423 | 0.624 | 0.233 | 0.894 | 0.157 | 0.124 | -0.075 | 1.2e-11 | better |
