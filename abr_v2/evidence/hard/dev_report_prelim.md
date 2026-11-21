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
| pensieve_rtt | 0.964 | 0.829 | 0.735 | 0.601 | 0.216 | 0.669 |
| lookahead_ml | **1.041** | **0.948** | **0.790** | **0.635** | **0.265** | **0.736** |
| lookahead_rules_only | 0.846 | 0.740 | 0.648 | 0.489 | 0.180 | 0.581 |

## lookahead_ml minus each baseline (paired over sessions; t-test, BH-FDR over all 36 tests; Wilcoxon signed-rank as a check)

| scope | baseline | diff | % of baseline | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| all hard | ewma | +5.340 | +116% | 198/200 | 7.2e-60 | 2.8e-33 | BETTER |
| all hard | bola | +1.343 | +221% | 159/200 | 7.4e-24 | 9.6e-24 | BETTER |
| all hard | robustmpc | +1.170 | +270% | 191/200 | 2.4e-33 | 6.3e-32 | BETTER |
| all hard | fcabr_safe | +5.063 | +117% | 200/200 | 6.7e-65 | 2.8e-33 | BETTER |
| all hard | pensieve_all | +0.241 | +49% | 181/200 | 1.1e-19 | 1.5e-27 | BETTER |
| all hard | pensieve_rtt | +0.067 | +10% | 145/200 | 1.1e-06 | 4.6e-12 | BETTER |
| fourg_commute | ewma | +4.510 | +130% | 39/40 | 1.3e-10 | 8.2e-12 | BETTER |
| fourg_commute | bola | +0.718 | +223% | 26/40 | 0.00034 | 0.00074 | BETTER |
| fourg_commute | robustmpc | +1.146 | +1093% | 37/40 | 1.8e-08 | 1.5e-09 | BETTER |
| fourg_commute | fcabr_safe | +4.477 | +130% | 40/40 | 1.5e-12 | 4.7e-12 | BETTER |
| fourg_commute | pensieve_all | +0.247 | +31% | 40/40 | 7.3e-18 | 4.8e-08 | BETTER |
| fourg_commute | pensieve_rtt | +0.077 | +8% | 28/40 | 0.021 | 0.0014 | BETTER |
| starlink | ewma | +5.626 | +120% | 40/40 | 1.8e-12 | 4.7e-12 | BETTER |
| starlink | bola | +1.333 | +346% | 31/40 | 5.6e-05 | 9.8e-06 | BETTER |
| starlink | robustmpc | +1.102 | +715% | 38/40 | 2.1e-08 | 2.4e-11 | BETTER |
| starlink | fcabr_safe | +5.370 | +121% | 40/40 | 5.7e-14 | 4.7e-12 | BETTER |
| starlink | pensieve_all | +0.168 | +22% | 39/40 | 2.9e-07 | 2.4e-08 | BETTER |
| starlink | pensieve_rtt | +0.119 | +14% | 34/40 | 0.00018 | 1.4e-06 | BETTER |
| wifi_roaming | ewma | +4.919 | +119% | 39/40 | 4.3e-12 | 1.2e-11 | BETTER |
| wifi_roaming | bola | +1.450 | +220% | 33/40 | 1e-06 | 2.6e-08 | BETTER |
| wifi_roaming | robustmpc | +1.118 | +341% | 38/40 | 1.7e-08 | 1.3e-09 | BETTER |
| wifi_roaming | fcabr_safe | +5.424 | +117% | 40/40 | 8.2e-14 | 4.7e-12 | BETTER |
| wifi_roaming | pensieve_all | +0.160 | +25% | 36/40 | 0.01 | 7.9e-06 | BETTER |
| wifi_roaming | pensieve_rtt | +0.055 | +8% | 25/40 | 0.029 | 0.011 | BETTER |
| lte_congested | ewma | +5.474 | +113% | 40/40 | 1.1e-13 | 4.7e-12 | BETTER |
| lte_congested | bola | +1.347 | +189% | 33/40 | 8e-07 | 3.7e-08 | BETTER |
| lte_congested | robustmpc | +1.285 | +198% | 39/40 | 1.3e-06 | 1.8e-11 | BETTER |
| lte_congested | fcabr_safe | +4.767 | +115% | 40/40 | 1.1e-14 | 4.7e-12 | BETTER |
| lte_congested | pensieve_all | +0.327 | +106% | 38/40 | 6.6e-06 | 1.8e-10 | BETTER |
| lte_congested | pensieve_rtt | +0.034 | +6% | 27/40 | 0.37 | 0.068 | tie |
| cellular_tunnel | ewma | +6.172 | +104% | 40/40 | 6e-16 | 4.7e-12 | BETTER |
| cellular_tunnel | bola | +1.868 | +117% | 36/40 | 2.3e-07 | 5.3e-10 | BETTER |
| cellular_tunnel | robustmpc | +1.198 | +128% | 39/40 | 2.3e-07 | 8.2e-12 | BETTER |
| cellular_tunnel | fcabr_safe | +5.278 | +105% | 40/40 | 4.2e-14 | 4.7e-12 | BETTER |
| cellular_tunnel | pensieve_all | +0.303 | n/a (base near 0) | 28/40 | 0.00013 | 6.8e-05 | BETTER |
| cellular_tunnel | pensieve_rtt | +0.049 | +22% | 31/40 | 0.024 | 0.00064 | BETTER |

Significantly better than every baseline: all hard: YES, fourg_commute: YES, starlink: YES, wifi_roaming: YES, lte_congested: no, cellular_tunnel: YES

## All metrics, pooled over the hard set (means per session; last columns: lookahead_ml vs the strongest baseline pensieve_rtt, Wilcoxon, BH over metrics)

| metric | ewma | bola | robustmpc | fcabr_safe | pensieve_all | pensieve_rtt | lookahead_ml | lookahead_rules_only | diff vs pensieve_rtt | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | -4.604 | -0.608 | -0.434 | -4.327 | 0.495 | 0.669 | 0.736 | 0.581 | +0.067 | 3e-12 | better |
| QoE mu 4.3 | 0.154 | 0.762 | 0.454 | -0.412 | 0.745 | 0.880 | 0.928 | 0.774 | +0.048 | 4e-12 | better |
| QoE mu 50 | -18.433 | -4.589 | -3.014 | -15.705 | -0.233 | 0.055 | 0.178 | 0.019 | +0.122 | 1.3e-10 | better |
| log QoE | 0.987 | 1.123 | 0.796 | 0.284 | 1.233 | 1.346 | 1.390 | 1.217 | +0.044 | 3e-09 | better |
| HD QoE | 2.505 | 2.875 | 1.605 | 0.399 | 1.835 | 1.985 | 2.081 | 1.873 | +0.096 | 5.4e-15 | better |
| P.1203 O46 MOS | 1.952 | 2.005 | 1.907 | 1.902 | 1.884 | 1.917 | 1.923 | 1.907 | +0.005 | 0.0017 | better |
| bitrate Mb/s | 2.327 | 1.890 | 1.012 | 1.921 | 1.001 | 1.112 | 1.148 | 0.969 | +0.036 | 4.4e-15 | better |
| bandwidth utilization | 0.600 | 0.488 | 0.260 | 0.489 | 0.275 | 0.302 | 0.313 | 0.256 | +0.011 | 4.4e-15 | better |
| HD share (>= 3 Mb/s) | 44.2% | 34.0% | 11.9% | 31.8% | 0.0% | 0.0% | 0.0% | 1.7% | +0.000 | 1 | tie |
| rebuffer s | 11.939 | 5.171 | 1.956 | 8.102 | 0.481 | 0.318 | 0.237 | 0.241 | -0.080 | 0.14 | tie |
| stall events | 3.980 | 1.960 | 0.650 | 2.395 | 0.385 | 0.295 | 0.260 | 0.170 | -0.035 | 0.35 | tie |
| sessions with a stall | 99.0% | 88.5% | 55.0% | 93.5% | 30.5% | 24.5% | 22.5% | 15.5% | -0.020 | 0.45 | tie |
| rebuffer ratio | 0.056 | 0.025 | 0.010 | 0.038 | 0.002 | 0.002 | 0.001 | 0.001 | -0.000 | 0.15 | tie |
| startup s | 7.991 | 0.567 | 1.762 | 8.296 | 0.567 | 0.567 | 0.567 | 0.568 | +0.000 | 1 | tie |
| switches | 12.640 | 17.745 | 10.230 | 25.025 | 12.710 | 12.435 | 11.025 | 8.915 | -1.410 | 3.6e-08 | better |
| smoothness penalty | 0.423 | 0.624 | 0.233 | 0.894 | 0.164 | 0.154 | 0.149 | 0.124 | -0.005 | 0.14 | tie |
