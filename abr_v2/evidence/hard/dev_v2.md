# Hard-scenario comparison (dev)

Sessions: 200 (40 per type x 5 hard types). Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean QoE per type (bold = best)

| controller | fourg_commute | starlink | wifi_roaming | lte_congested | cellular_tunnel | all hard |
|---|---|---|---|---|---|---|
| ewma | -3.469 | -4.678 | -4.129 | -4.838 | -5.908 | -4.604 |
| bola | 0.322 | -0.385 | -0.660 | -0.712 | -1.604 | -0.608 |
| robustmpc | -0.105 | -0.154 | -0.328 | -0.649 | -0.934 | -0.434 |
| fcabr_safe | -3.436 | -4.423 | -4.634 | -4.131 | -5.013 | -4.327 |
| riskctl_ml | **1.102** | **0.946** | 0.796 | **0.619** | **0.150** | **0.723** |
| riskctl_fixed_level | 1.102 | 0.946 | 0.796 | 0.619 | 0.150 | 0.723 |
| riskctl_quantile_mpc | 1.053 | 0.865 | **0.833** | 0.567 | 0.036 | 0.671 |
| riskctl_classical_forecast | -0.326 | -0.384 | -0.626 | -0.662 | -1.204 | -0.640 |
| pensieve_rtt | 1.019 | 0.854 | 0.818 | 0.617 | 0.066 | 0.675 |

## riskctl_ml minus each baseline (paired over sessions; t-test, BH-FDR over all 24 tests; Wilcoxon signed-rank as a check)

| scope | baseline | diff | % of baseline | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| all hard | ewma | +5.327 | +116% | 197/200 | 2.6e-60 | 2e-33 | BETTER |
| all hard | bola | +1.330 | +219% | 165/200 | 5.2e-25 | 1.1e-24 | BETTER |
| all hard | robustmpc | +1.157 | +266% | 186/200 | 8.6e-32 | 1e-29 | BETTER |
| all hard | fcabr_safe | +5.050 | +117% | 200/200 | 4e-65 | 2e-33 | BETTER |
| fourg_commute | ewma | +4.572 | +132% | 39/40 | 5.8e-11 | 6.7e-12 | BETTER |
| fourg_commute | bola | +0.780 | +242% | 32/40 | 6.8e-05 | 4.4e-05 | BETTER |
| fourg_commute | robustmpc | +1.207 | +1152% | 37/40 | 3.8e-09 | 3.8e-11 | BETTER |
| fourg_commute | fcabr_safe | +4.539 | +132% | 40/40 | 5.2e-13 | 4e-12 | BETTER |
| starlink | ewma | +5.624 | +120% | 39/40 | 2.2e-12 | 6.7e-12 | BETTER |
| starlink | bola | +1.332 | +346% | 28/40 | 5.9e-05 | 1.7e-05 | BETTER |
| starlink | robustmpc | +1.101 | +714% | 37/40 | 1.1e-07 | 2.7e-08 | BETTER |
| starlink | fcabr_safe | +5.369 | +121% | 40/40 | 7.7e-14 | 4e-12 | BETTER |
| wifi_roaming | ewma | +4.925 | +119% | 39/40 | 1.3e-12 | 9.4e-12 | BETTER |
| wifi_roaming | bola | +1.456 | +221% | 35/40 | 3.2e-08 | 3.6e-09 | BETTER |
| wifi_roaming | robustmpc | +1.124 | +343% | 37/40 | 2.6e-08 | 6.4e-09 | BETTER |
| wifi_roaming | fcabr_safe | +5.430 | +117% | 40/40 | 8.1e-14 | 4e-12 | BETTER |
| lte_congested | ewma | +5.457 | +113% | 40/40 | 1.3e-13 | 4e-12 | BETTER |
| lte_congested | bola | +1.330 | +187% | 34/40 | 1.1e-06 | 6.2e-08 | BETTER |
| lte_congested | robustmpc | +1.268 | +195% | 39/40 | 1.7e-06 | 2.9e-11 | BETTER |
| lte_congested | fcabr_safe | +4.750 | +115% | 40/40 | 5.5e-15 | 4e-12 | BETTER |
| cellular_tunnel | ewma | +6.057 | +103% | 40/40 | 6.4e-16 | 4e-12 | BETTER |
| cellular_tunnel | bola | +1.753 | +109% | 36/40 | 3.3e-07 | 2.8e-10 | BETTER |
| cellular_tunnel | robustmpc | +1.083 | +116% | 36/40 | 1.3e-06 | 2.7e-08 | BETTER |
| cellular_tunnel | fcabr_safe | +5.163 | +103% | 40/40 | 5.6e-14 | 4e-12 | BETTER |

Significantly better than every baseline: all hard: YES, fourg_commute: YES, starlink: YES, wifi_roaming: YES, lte_congested: YES, cellular_tunnel: YES

## All metrics, pooled over the hard set (means per session; last columns: riskctl_ml vs the strongest baseline robustmpc, Wilcoxon, BH over metrics)

| metric | ewma | bola | robustmpc | fcabr_safe | riskctl_ml | riskctl_fixed_level | riskctl_quantile_mpc | riskctl_classical_forecast | pensieve_rtt | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | -4.604 | -0.608 | -0.434 | -4.327 | 0.723 | 0.723 | 0.671 | -0.640 | 0.675 | +1.157 | 5.1e-30 | better |
| QoE mu 4.3 | 0.154 | 0.762 | 0.454 | -0.412 | 1.026 | 1.026 | 0.958 | 0.706 | 0.891 | +0.572 | 7.9e-32 | better |
| QoE mu 50 | -18.433 | -4.589 | -3.014 | -15.705 | -0.158 | -0.158 | -0.163 | -4.552 | 0.045 | +2.856 | 7.7e-27 | better |
| log QoE | 0.987 | 1.123 | 0.796 | 0.284 | 1.473 | 1.473 | 1.432 | 1.113 | 1.336 | +0.677 | 2.3e-33 | better |
| HD QoE | 2.505 | 2.875 | 1.605 | 0.399 | 2.576 | 2.576 | 2.277 | 2.492 | 1.985 | +0.971 | 7.6e-22 | better |
| P.1203 O46 MOS | 1.952 | 2.005 | 1.907 | 1.902 | 1.989 | 1.989 | 1.987 | 1.912 | 1.924 | +0.082 | 1.4e-14 | better |
| bitrate Mb/s | 2.327 | 1.890 | 1.012 | 1.921 | 1.328 | 1.328 | 1.332 | 1.478 | 1.128 | +0.316 | 1.1e-23 | better |
| bandwidth utilization | 0.600 | 0.488 | 0.260 | 0.489 | 0.355 | 0.355 | 0.361 | 0.370 | 0.307 | +0.094 | 3.8e-26 | better |
| HD share (>= 3 Mb/s) | 44.2% | 34.0% | 11.9% | 31.8% | 9.7% | 9.7% | 8.8% | 20.9% | 0.0% | -0.023 | 0.0067 | worse |
| rebuffer s | 11.939 | 5.171 | 1.956 | 8.102 | 0.702 | 0.702 | 0.634 | 5.026 | 0.340 | -1.255 | 3.1e-08 | better |
| stall events | 3.980 | 1.960 | 0.650 | 2.395 | 0.475 | 0.475 | 0.435 | 1.760 | 0.325 | -0.175 | 0.003 | better |
| sessions with a stall | 99.0% | 88.5% | 55.0% | 93.5% | 38.0% | 38.0% | 36.0% | 87.0% | 27.5% | -0.170 | 0.00015 | better |
| rebuffer ratio | 0.056 | 0.025 | 0.010 | 0.038 | 0.004 | 0.004 | 0.003 | 0.025 | 0.002 | -0.006 | 3.1e-08 | better |
| startup s | 7.991 | 0.567 | 1.762 | 8.296 | 0.567 | 0.567 | 0.567 | 0.611 | 0.567 | -1.195 | 4.5e-30 | better |
| switches | 12.640 | 17.745 | 10.230 | 25.025 | 11.235 | 11.235 | 15.105 | 8.205 | 12.525 | +1.005 | 0.005 | worse |
| smoothness penalty | 0.423 | 0.624 | 0.233 | 0.894 | 0.191 | 0.191 | 0.269 | 0.278 | 0.157 | -0.041 | 3.2e-05 | better |
