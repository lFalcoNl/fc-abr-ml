# Hard-scenario comparison (confirm)

Sessions: 200 (40 per type x 5 hard types). Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean QoE per type (bold = best)

| controller | fourg_commute | starlink | wifi_roaming | lte_congested | cellular_tunnel | all hard |
|---|---|---|---|---|---|---|
| ewma | -3.241 | -5.107 | -4.525 | -3.854 | -6.597 | -4.665 |
| bola | 0.040 | -0.503 | -1.149 | -0.765 | -1.876 | -0.851 |
| robustmpc | -0.335 | -0.279 | -0.414 | -0.269 | -0.770 | -0.414 |
| fcabr_safe | -3.570 | -5.648 | -4.700 | -3.958 | -5.844 | -4.744 |
| riskctl_ml | **1.010** | **0.985** | 0.277 | **0.669** | **-0.012** | **0.586** |
| riskctl_fixed_level | 1.010 | 0.985 | 0.277 | 0.669 | -0.012 | 0.586 |
| riskctl_quantile_mpc | 0.967 | 0.871 | 0.414 | 0.602 | -0.053 | 0.560 |
| riskctl_classical_forecast | -0.433 | -0.705 | -1.032 | -0.372 | -1.249 | -0.758 |
| pensieve_rtt | 0.835 | 0.873 | **0.522** | 0.407 | -0.126 | 0.502 |
| clairvoyant ceiling (beam 64) | 3.550 | 3.271 | 2.979 | 2.356 | 1.098 | 2.651 |

## riskctl_ml minus each baseline (paired over sessions; t-test, BH-FDR over all 24 tests; Wilcoxon signed-rank as a check)

| scope | baseline | diff | % of baseline | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| all hard | ewma | +5.251 | +113% | 199/200 | 2.5e-68 | 1.8e-33 | BETTER |
| all hard | bola | +1.437 | +169% | 164/200 | 3.5e-27 | 3.7e-24 | BETTER |
| all hard | robustmpc | +1.000 | +242% | 181/200 | 2.7e-26 | 7.6e-26 | BETTER |
| all hard | fcabr_safe | +5.330 | +112% | 199/200 | 5.6e-68 | 1.8e-33 | BETTER |
| fourg_commute | ewma | +4.251 | +131% | 39/40 | 1.7e-15 | 6.2e-12 | BETTER |
| fourg_commute | bola | +0.970 | n/a (base near 0) | 28/40 | 0.00015 | 0.00019 | BETTER |
| fourg_commute | robustmpc | +1.346 | +401% | 37/40 | 8e-07 | 4.1e-08 | BETTER |
| fourg_commute | fcabr_safe | +4.580 | +128% | 39/40 | 2.3e-15 | 6.2e-12 | BETTER |
| starlink | ewma | +6.092 | +119% | 40/40 | 1.6e-17 | 3.6e-12 | BETTER |
| starlink | bola | +1.489 | +296% | 33/40 | 3e-06 | 1.7e-07 | BETTER |
| starlink | robustmpc | +1.264 | +453% | 39/40 | 1.3e-10 | 4.1e-11 | BETTER |
| starlink | fcabr_safe | +6.633 | +117% | 40/40 | 1.8e-16 | 3.6e-12 | BETTER |
| wifi_roaming | ewma | +4.802 | +106% | 40/40 | 4.8e-15 | 3.6e-12 | BETTER |
| wifi_roaming | bola | +1.426 | +124% | 32/40 | 2.2e-07 | 1.2e-06 | BETTER |
| wifi_roaming | robustmpc | +0.692 | +167% | 35/40 | 0.0023 | 4.9e-05 | BETTER |
| wifi_roaming | fcabr_safe | +4.977 | +106% | 40/40 | 1.8e-13 | 3.6e-12 | BETTER |
| lte_congested | ewma | +4.523 | +117% | 40/40 | 1.5e-13 | 3.6e-12 | BETTER |
| lte_congested | bola | +1.435 | +187% | 33/40 | 9.3e-07 | 1.2e-07 | BETTER |
| lte_congested | robustmpc | +0.939 | +349% | 35/40 | 3.9e-07 | 7.2e-08 | BETTER |
| lte_congested | fcabr_safe | +4.628 | +117% | 40/40 | 5.1e-15 | 3.6e-12 | BETTER |
| cellular_tunnel | ewma | +6.585 | +100% | 40/40 | 2.9e-15 | 3.6e-12 | BETTER |
| cellular_tunnel | bola | +1.864 | +99% | 38/40 | 2.2e-08 | 1.5e-09 | BETTER |
| cellular_tunnel | robustmpc | +0.758 | +98% | 35/40 | 3.2e-08 | 2.9e-08 | BETTER |
| cellular_tunnel | fcabr_safe | +5.832 | +100% | 40/40 | 1e-14 | 3.6e-12 | BETTER |

Significantly better than every baseline: all hard: YES, fourg_commute: YES, starlink: YES, wifi_roaming: YES, lte_congested: YES, cellular_tunnel: YES

## All metrics, pooled over the hard set (means per session; last columns: riskctl_ml vs the strongest baseline robustmpc, Wilcoxon, BH over metrics)

| metric | ewma | bola | robustmpc | fcabr_safe | riskctl_ml | riskctl_fixed_level | riskctl_quantile_mpc | riskctl_classical_forecast | pensieve_rtt | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | -4.665 | -0.851 | -0.414 | -4.744 | 0.586 | 0.586 | 0.560 | -0.758 | 0.502 | +1.000 | 3e-26 | better |
| QoE mu 4.3 | 0.128 | 0.685 | 0.448 | -0.520 | 0.966 | 0.966 | 0.909 | 0.651 | 0.821 | +0.518 | 1.5e-29 | better |
| QoE mu 50 | -18.592 | -5.315 | -2.918 | -17.020 | -0.518 | -0.518 | -0.453 | -4.852 | -0.424 | +2.399 | 8.6e-24 | better |
| log QoE | 0.964 | 1.064 | 0.767 | 0.210 | 1.428 | 1.428 | 1.394 | 1.068 | 1.275 | +0.662 | 7.7e-33 | better |
| HD QoE | 2.332 | 2.688 | 1.635 | 0.270 | 2.447 | 2.447 | 2.157 | 2.265 | 1.863 | +0.812 | 7.5e-19 | better |
| P.1203 O46 MOS | 1.936 | 2.001 | 1.904 | 1.911 | 1.969 | 1.969 | 1.967 | 1.895 | 1.910 | +0.065 | 1.1e-11 | better |
| bitrate Mb/s | 2.297 | 1.862 | 0.987 | 1.934 | 1.300 | 1.300 | 1.299 | 1.434 | 1.106 | +0.313 | 3.1e-25 | better |
| bandwidth utilization | 0.597 | 0.486 | 0.253 | 0.495 | 0.349 | 0.349 | 0.355 | 0.362 | 0.302 | +0.096 | 2.2e-26 | better |
| HD share (>= 3 Mb/s) | 42.7% | 33.3% | 11.8% | 32.3% | 8.9% | 8.9% | 7.3% | 18.8% | 0.0% | -0.029 | 0.00045 | worse |
| rebuffer s | 12.262 | 5.847 | 1.806 | 9.612 | 1.005 | 1.005 | 0.873 | 5.266 | 0.749 | -0.800 | 5.6e-05 | better |
| stall events | 4.020 | 2.125 | 0.655 | 2.425 | 0.525 | 0.525 | 0.480 | 1.760 | 0.435 | -0.130 | 0.058 | tie |
| sessions with a stall | 99.0% | 89.0% | 54.0% | 91.0% | 39.5% | 39.5% | 38.0% | 89.5% | 32.5% | -0.145 | 0.0019 | better |
| rebuffer ratio | 0.057 | 0.028 | 0.009 | 0.045 | 0.005 | 0.005 | 0.004 | 0.026 | 0.004 | -0.004 | 5.6e-05 | better |
| startup s | 7.809 | 0.587 | 1.804 | 8.080 | 0.587 | 0.587 | 0.587 | 0.634 | 0.587 | -1.217 | 4.8e-31 | better |
| switches | 12.635 | 17.680 | 9.940 | 25.000 | 11.590 | 11.590 | 15.065 | 8.020 | 13.175 | +1.650 | 2.8e-06 | worse |
| smoothness penalty | 0.408 | 0.612 | 0.222 | 0.901 | 0.194 | 0.194 | 0.262 | 0.266 | 0.168 | -0.028 | 0.0086 | better |
