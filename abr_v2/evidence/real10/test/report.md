# Real-scenario TEST (scored once)

Sessions: 90 over 3 groups (easy 4, medium 37, hard 49). Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean QoE per type (bold = best)

| controller | easy | medium | hard | pooled |
|---|---|---|---|---|
| dashjs_throughput | 13.700 | 8.854 | -0.758 | 7.265 |
| bola | 13.160 | 8.043 | 0.007 | 7.070 |
| dashjs_dynamic | 13.069 | 7.493 | -1.032 | 6.510 |
| bba0 | 14.055 | 7.911 | -13.647 | 2.773 |
| hlsjs | 14.093 | 7.628 | -2.067 | 6.552 |
| festive | 0.071 | -0.911 | -1.808 | -0.883 |
| robustmpc | 12.865 | 8.645 | -0.194 | 7.105 |
| riskctl_ml | **14.653** | **10.059** | **0.986** | **8.566** |
| riskctl_seed1 | 14.622 | 10.042 | 0.951 | 8.538 |
| riskctl_seed2 | 14.622 | 9.995 | 0.909 | 8.509 |
| riskctl_fixed_level | 14.653 | 10.059 | 0.986 | 8.566 |
| riskctl_quantile_mpc | 14.475 | 9.817 | 0.799 | 8.364 |
| riskctl_classical_forecast | 13.096 | 8.958 | 0.086 | 7.380 |

## riskctl_ml minus each baseline (paired over sessions; t-test, BH-FDR over all 28 tests; Wilcoxon signed-rank as a check)

| scope | baseline | diff | % of baseline | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.487 | +20% | 72/90 | 3.2e-08 | 3.8e-11 | BETTER |
| pooled | bola | +1.428 | +20% | 57/90 | 2.9e-08 | 3e-08 | BETTER |
| pooled | dashjs_dynamic | +2.224 | +34% | 85/90 | 1e-12 | 2.2e-14 | BETTER |
| pooled | bba0 | +8.876 | +320% | 78/90 | 8.3e-08 | 1.3e-12 | BETTER |
| pooled | hlsjs | +2.686 | +41% | 68/90 | 1.4e-06 | 3.8e-09 | BETTER |
| pooled | festive | +6.679 | +757% | 64/90 | 7.4e-15 | 1.4e-10 | BETTER |
| pooled | robustmpc | +1.303 | +18% | 73/90 | 3.5e-13 | 1.1e-11 | BETTER |
| easy | dashjs_throughput | +0.952 | +7% | 4/4 | 0.042 | 0.12 | BETTER |
| easy | bola | +1.493 | +11% | 4/4 | 0.0018 | 0.12 | BETTER |
| easy | dashjs_dynamic | +1.584 | +12% | 4/4 | 0.015 | 0.12 | BETTER |
| easy | bba0 | +0.597 | +4% | 4/4 | 0.043 | 0.12 | BETTER |
| easy | hlsjs | +0.560 | +4% | 4/4 | 0.045 | 0.12 | BETTER |
| easy | festive | +14.581 | +20407% | 4/4 | 9.8e-07 | 0.12 | BETTER |
| easy | robustmpc | +1.787 | +14% | 4/4 | 0.026 | 0.12 | BETTER |
| medium | dashjs_throughput | +1.205 | +14% | 22/37 | 0.021 | 0.037 | BETTER |
| medium | bola | +2.015 | +25% | 31/37 | 4.5e-05 | 6e-08 | BETTER |
| medium | dashjs_dynamic | +2.565 | +34% | 35/37 | 4.5e-05 | 3.6e-09 | BETTER |
| medium | bba0 | +2.147 | +27% | 33/37 | 0.0002 | 3.4e-08 | BETTER |
| medium | hlsjs | +2.430 | +32% | 20/37 | 0.0063 | 0.12 | BETTER |
| medium | festive | +10.970 | +1204% | 32/37 | 2e-13 | 4.7e-09 | BETTER |
| medium | robustmpc | +1.413 | +16% | 34/37 | 1.6e-07 | 2.8e-08 | BETTER |
| hard | dashjs_throughput | +1.744 | +230% | 46/49 | 1.5e-09 | 8.3e-13 | BETTER |
| hard | bola | +0.978 | n/a (base near 0) | 22/49 | 0.00034 | 0.04 | BETTER |
| hard | dashjs_dynamic | +2.018 | +195% | 46/49 | 2.2e-10 | 8.3e-13 | BETTER |
| hard | bba0 | +14.633 | +107% | 41/49 | 3e-07 | 1.3e-09 | BETTER |
| hard | hlsjs | +3.052 | +148% | 44/49 | 7.9e-05 | 1.7e-09 | BETTER |
| hard | festive | +2.794 | +155% | 28/49 | 4.2e-05 | 0.00081 | BETTER |
| hard | robustmpc | +1.180 | +607% | 35/49 | 2.5e-06 | 1.3e-06 | BETTER |

Significantly better than every baseline: pooled: YES, easy: YES, medium: YES, hard: YES

## All metrics, pooled over the hard set (means per session; last columns: riskctl_ml vs the strongest baseline dashjs_throughput, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | riskctl_ml | riskctl_seed1 | riskctl_seed2 | riskctl_fixed_level | riskctl_quantile_mpc | riskctl_classical_forecast | diff vs dashjs_throughput | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 3.836 | 3.896 | 3.099 | -3.553 | 2.637 | -1.356 | 4.020 | 5.323 | 5.296 | 5.254 | 5.323 | 5.114 | 4.312 | +1.487 | 4.4e-11 | better |
| QoE mu 4.3 | 6.559 | 5.519 | 5.673 | 3.864 | 5.592 | 0.231 | 5.719 | 6.668 | 6.681 | 6.675 | 6.668 | 6.667 | 5.899 | +0.109 | 0.45 | tie |
| QoE mu 50 | -4.075 | -0.823 | -4.381 | -25.108 | -5.950 | -5.967 | -0.916 | 1.416 | 1.272 | 1.123 | 1.416 | 0.602 | -0.300 | +5.491 | 1.7e-13 | better |
| log QoE | 2.205 | 2.150 | 2.132 | 0.282 | 1.916 | 0.577 | 2.142 | 2.184 | 2.189 | 2.182 | 2.184 | 2.314 | 2.143 | -0.022 | 0.12 | tie |
| HD QoE | 9.182 | 8.593 | 8.678 | 4.221 | 8.026 | 1.134 | 8.674 | 9.286 | 9.332 | 9.316 | 9.286 | 9.483 | 8.704 | +0.103 | 0.5 | tie |
| P.1203 O46 MOS | 3.047 | 2.941 | 3.024 | 2.884 | 2.915 | 1.930 | 2.918 | 3.022 | 3.028 | 3.036 | 3.022 | 3.070 | 2.936 | -0.025 | 0.095 | tie |
| bitrate Mb/s | 7.859 | 7.025 | 7.499 | 8.125 | 6.847 | 0.859 | 6.635 | 7.638 | 7.657 | 7.672 | 7.638 | 7.682 | 6.764 | -0.221 | 0.00022 | worse |
| bandwidth utilization | 0.437 | 0.403 | 0.426 | 0.686 | 0.355 | 0.241 | 0.379 | 0.350 | 0.352 | 0.356 | 0.350 | 0.425 | 0.377 | -0.087 | 4.5e-09 | worse |
| HD share (>= 3 Mb/s) | 55.8% | 51.9% | 55.4% | 73.6% | 51.6% | 5.9% | 51.4% | 52.4% | 52.9% | 52.9% | 52.4% | 54.1% | 50.5% | -0.034 | 0.00062 | worse |
| rebuffer s | 7.126 | 5.483 | 6.505 | 29.747 | 10.225 | 5.328 | 4.975 | 4.303 | 4.470 | 4.622 | 4.303 | 5.168 | 5.275 | -2.823 | 0.00013 | better |
| stall events | 1.078 | 0.656 | 0.822 | 5.189 | 1.389 | 0.767 | 0.578 | 0.578 | 0.644 | 0.622 | 0.578 | 0.667 | 0.611 | -0.500 | 0.013 | better |
| sessions with a stall | 30.0% | 24.4% | 24.4% | 53.3% | 33.3% | 25.6% | 24.4% | 21.1% | 24.4% | 23.3% | 21.1% | 23.3% | 27.8% | -0.089 | 0.061 | tie |
| rebuffer ratio | 0.029 | 0.023 | 0.026 | 0.102 | 0.041 | 0.022 | 0.021 | 0.018 | 0.019 | 0.020 | 0.018 | 0.022 | 0.022 | -0.011 | 0.00014 | better |
| startup s | 4.275 | 1.317 | 4.275 | 1.317 | 2.151 | 1.317 | 2.139 | 1.328 | 1.330 | 1.331 | 1.328 | 1.334 | 1.371 | -2.947 | 4.2e-13 | better |
| switches | 5.333 | 9.789 | 9.022 | 21.789 | 2.522 | 3.356 | 5.989 | 8.411 | 8.200 | 8.389 | 8.411 | 7.311 | 4.844 | +3.078 | 4.8e-11 | worse |
| smoothness penalty | 0.300 | 0.909 | 0.880 | 1.535 | 0.169 | 0.045 | 0.292 | 0.476 | 0.467 | 0.475 | 0.476 | 0.444 | 0.283 | +0.176 | 1.3e-08 | worse |

## Pooled effect sizes

| competitor | competitor QoE | diff | 95% CI | % of competitor | sessions won | p (t) | p (Wilcoxon) |
|---|---|---|---|---|---|---|---|
| dashjs_throughput | 3.836 | +1.487 | [+1.066, +1.958] | +39% | 72/90 | 9e-09 | 8.2e-12 |
| bola | 3.896 | +1.428 | [+1.025, +1.898] | +37% | 57/90 | 7.2e-09 | 1.5e-08 |
| dashjs_dynamic | 3.099 | +2.224 | [+1.762, +2.742] | +72% | 85/90 | 1.5e-13 | 7.8e-16 |
| bba0 | -3.553 | +8.876 | [+6.184, +11.805] | +250% | 78/90 | 2.7e-08 | 1.9e-13 |
| hlsjs | 2.637 | +2.686 | [+1.740, +3.735] | +102% | 68/90 | 6.5e-07 | 1.5e-09 |
| festive | -1.356 | +6.679 | [+5.387, +7.953] | +493% | 64/90 | 2.6e-16 | 3.5e-11 |
| robustmpc | 4.020 | +1.303 | [+1.026, +1.587] | +32% | 73/90 | 3.8e-14 | 1.9e-12 |

## Summary

| controller | belgium_4g:car (easy) | belgium_4g:bus (easy) | belgium_4g:tram (medium) | ireland_5g:static (medium) | norway_3g:bus (medium) | norway_3g:train (hard) | ireland_5g:driving (hard) | norway_3g:ferry (hard) | norway_3g:metro (hard) | norway_3g:car (hard) | pooled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 13.829 | 13.315 | 8.741 | 10.468 | -0.442 | -2.645 | 4.885 | -5.100 | -9.161 | -1.115 | 3.836 |
| bola | 13.163 | 13.149 | 7.697 | 9.309 | 0.910 | -1.468 | 4.767 | -3.454 | -7.937 | 0.666 | 3.896 |
| dashjs_dynamic | 13.051 | 13.123 | 7.302 | 8.882 | -0.447 | -2.645 | 4.212 | -5.099 | -9.161 | -1.115 | 3.099 |
| bba0 | 13.979 | 14.282 | 9.219 | 10.072 | -5.404 | -22.903 | 4.879 | -23.292 | -43.759 | -9.634 | -3.553 |
| hlsjs | 14.158 | 13.899 | 3.240 | 9.340 | 0.336 | -4.628 | 3.336 | -6.368 | -9.147 | -0.122 | 2.637 |
| festive | 0.087 | 0.025 | 0.392 | -1.330 | 0.737 | -1.912 | 0.737 | -3.692 | -8.053 | 0.577 | -1.356 |
| robustmpc | 13.102 | 12.156 | 7.225 | 10.232 | 0.293 | -1.489 | 4.553 | -3.890 | -8.162 | 0.630 | 4.020 |
| riskctl_ml | 14.647 | 14.670 | 9.469 | 11.755 | 0.576 | -1.008 | 6.473 | -2.459 | -7.921 | 0.293 | 5.323 |
| riskctl_seed1 | 14.647 | 14.547 | 9.508 | 11.729 | 0.583 | -0.999 | 6.431 | -2.721 | -7.710 | 0.349 | 5.296 |
| riskctl_seed2 | 14.647 | 14.547 | 9.576 | 11.654 | 0.624 | -0.995 | 6.261 | -2.436 | -7.915 | 0.343 | 5.254 |
| riskctl_fixed_level | 14.647 | 14.670 | 9.469 | 11.755 | 0.576 | -1.008 | 6.473 | -2.459 | -7.921 | 0.293 | 5.323 |
| riskctl_quantile_mpc | 14.451 | 14.547 | 9.542 | 11.411 | 0.740 | -1.095 | 6.309 | -3.127 | -7.818 | 0.590 | 5.114 |
| riskctl_classical_forecast | 13.295 | 12.498 | 8.067 | 10.473 | 0.701 | -1.272 | 4.566 | -2.931 | -7.801 | 0.687 | 4.312 |

riskctl_ml: beats the best competitor in 8/10 scenarios
riskctl_seed1: beats the best competitor in 8/10 scenarios
riskctl_seed2: beats the best competitor in 8/10 scenarios
riskctl_fixed_level: beats the best competitor in 8/10 scenarios
riskctl_quantile_mpc: beats the best competitor in 8/10 scenarios
riskctl_classical_forecast: beats the best competitor in 5/10 scenarios

## Stall budget per client stream and per regime (risk levels carried across sessions)

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.647 |
| belgium_4g:car | volatile | 8 | 0.0000 | 0.030 | 3.2500 | 0 | 3.2800 | yes |  |
| belgium_4g:bus | global | 46 | 0.0000 | 0.030 | 1.1304 | 0 | 1.1604 | yes | 14.670 |
| belgium_4g:bus | volatile | 6 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |  |
| belgium_4g:tram | global | 138 | 0.0072 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 9.469 |
| belgium_4g:tram | volatile | 21 | 0.0000 | 0.030 | 1.2381 | 0 | 1.2681 | yes |  |
| belgium_4g:tram | after_stall | 3 | 0.0000 | 0.030 | 8.6667 | 0 | 8.6967 | yes |  |
| belgium_4g:tram | low_buffer | 1 | 0.0000 | 0.030 | 26.0000 | 0 | 26.0300 | yes |  |
| ireland_5g:static | global | 1334 | 0.0097 | 0.030 | 0.0390 | 0 | 0.0690 | yes | 11.755 |
| ireland_5g:static | low_level | 25 | 0.2000 | 0.030 | 1.0400 | 0 | 1.0700 | yes |  |
| ireland_5g:static | volatile | 699 | 0.0157 | 0.030 | 0.0372 | 0 | 0.0672 | yes |  |
| ireland_5g:static | after_stall | 26 | 0.1923 | 0.030 | 1.0000 | 0 | 1.0300 | yes |  |
| ireland_5g:static | low_buffer | 22 | 0.2273 | 0.030 | 1.1818 | 0 | 1.2118 | yes |  |
| norway_3g:bus | global | 230 | 0.0000 | 0.030 | 0.2261 | 0 | 0.2561 | yes | 0.576 |
| norway_3g:bus | volatile | 5 | 0.0000 | 0.030 | 5.2000 | 0 | 5.2300 | yes |  |
| norway_3g:bus | low_buffer | 1 | 0.0000 | 0.030 | 26.0000 | 0 | 26.0300 | yes |  |
| norway_3g:train | global | 552 | 0.0109 | 0.030 | 0.0942 | 0 | 0.1242 | yes | -1.008 |
| norway_3g:train | low_level | 178 | 0.0337 | 0.030 | 0.1461 | 0 | 0.1761 | yes |  |
| norway_3g:train | volatile | 67 | 0.0448 | 0.030 | 0.3881 | 0 | 0.4181 | yes |  |
| norway_3g:train | after_stall | 12 | 0.2500 | 0.030 | 2.1667 | 0 | 2.1967 | yes |  |
| norway_3g:train | low_buffer | 11 | 0.3636 | 0.030 | 2.3636 | 0 | 2.3936 | yes |  |
| ireland_5g:driving | global | 920 | 0.0076 | 0.030 | 0.0565 | 0 | 0.0865 | yes | 6.473 |
| ireland_5g:driving | low_level | 10 | 0.0000 | 0.030 | 2.6000 | 0 | 2.6300 | yes |  |
| ireland_5g:driving | volatile | 379 | 0.0106 | 0.030 | 0.0686 | 0 | 0.0986 | yes |  |
| ireland_5g:driving | after_stall | 18 | 0.1111 | 0.030 | 1.4444 | 0 | 1.4744 | yes |  |
| ireland_5g:driving | low_buffer | 17 | 0.1176 | 0.030 | 1.5294 | 0 | 1.5594 | yes |  |
| norway_3g:ferry | global | 414 | 0.0145 | 0.030 | 0.1256 | 0 | 0.1556 | yes | -2.459 |
| norway_3g:ferry | low_level | 101 | 0.0198 | 0.030 | 0.2574 | 0 | 0.2874 | yes |  |
| norway_3g:ferry | volatile | 69 | 0.0725 | 0.030 | 0.3768 | 0 | 0.4068 | yes |  |
| norway_3g:ferry | after_stall | 10 | 0.4000 | 0.030 | 2.6000 | 0 | 2.6300 | yes |  |
| norway_3g:ferry | low_buffer | 6 | 0.6667 | 0.030 | 4.3333 | 0 | 4.3633 | yes |  |
| norway_3g:metro | global | 276 | 0.0652 | 0.030 | 0.1884 | 0 | 0.2184 | yes | -7.921 |
| norway_3g:metro | low_level | 184 | 0.0978 | 0.030 | 0.1413 | 0 | 0.1713 | yes |  |
| norway_3g:metro | volatile | 21 | 0.3810 | 0.030 | 1.2381 | 0 | 1.2681 | yes |  |
| norway_3g:metro | after_stall | 22 | 0.7273 | 0.030 | 1.1818 | 0 | 1.2118 | yes |  |
| norway_3g:metro | low_buffer | 18 | 0.8889 | 0.030 | 1.4444 | 0 | 1.4744 | yes |  |
| norway_3g:car | global | 92 | 0.0000 | 0.030 | 0.5652 | 0 | 0.5952 | yes | 0.293 |
| all scenarios, one client | global | 4140 | 0.0123 | 0.030 | 0.0126 | 0 | 0.0426 | yes | 5.322 |
| all scenarios, one client | low_level | 500 | 0.0620 | 0.030 | 0.0520 | 0 | 0.0820 | yes |  |
| all scenarios, one client | volatile | 1275 | 0.0243 | 0.030 | 0.0204 | 0 | 0.0504 | yes |  |
| all scenarios, one client | after_stall | 91 | 0.3297 | 0.030 | 0.2857 | 2 | 0.3377 | yes |  |
| all scenarios, one client | low_buffer | 76 | 0.4079 | 0.030 | 0.3421 | 3 | 0.4116 | yes |  |

## Stream check: stress_x2_regime_budgets

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.789 |
| belgium_4g:car | volatile | 9 | 0.0000 | 0.030 | 2.8889 | 0 | 2.9189 | yes |  |
| belgium_4g:bus | global | 46 | 0.0000 | 0.030 | 1.1304 | 0 | 1.1604 | yes | 14.670 |
| belgium_4g:bus | volatile | 6 | 0.0000 | 0.030 | 4.3333 | 0 | 4.3633 | yes |  |
| belgium_4g:tram | global | 138 | 0.1304 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 7.485 |
| belgium_4g:tram | volatile | 14 | 0.2857 | 0.030 | 1.8571 | 0 | 1.8871 | yes |  |
| belgium_4g:tram | after_stall | 33 | 0.3939 | 0.030 | 0.7879 | 0 | 0.8179 | yes |  |
| belgium_4g:tram | low_buffer | 33 | 0.4242 | 0.030 | 0.7879 | 0 | 0.8179 | yes |  |
| ireland_5g:static | global | 1334 | 0.0217 | 0.030 | 0.0390 | 0 | 0.0690 | yes | 11.082 |
| ireland_5g:static | low_level | 23 | 0.2174 | 0.030 | 1.1304 | 0 | 1.1604 | yes |  |
| ireland_5g:static | volatile | 724 | 0.0180 | 0.030 | 0.0359 | 0 | 0.0659 | yes |  |
| ireland_5g:static | after_stall | 65 | 0.2000 | 0.030 | 0.4000 | 0 | 0.4300 | yes |  |
| ireland_5g:static | low_buffer | 47 | 0.3191 | 0.030 | 0.5532 | 0 | 0.5832 | yes |  |
| norway_3g:bus | global | 230 | 0.0957 | 0.030 | 0.2261 | 0 | 0.2561 | yes | -0.574 |
| norway_3g:bus | low_level | 3 | 0.0000 | 0.030 | 8.6667 | 0 | 8.6967 | yes |  |
| norway_3g:bus | volatile | 5 | 0.0000 | 0.030 | 5.2000 | 0 | 5.2300 | yes |  |
| norway_3g:bus | after_stall | 48 | 0.2083 | 0.030 | 0.5417 | 0 | 0.5717 | yes |  |
| norway_3g:bus | low_buffer | 59 | 0.2712 | 0.030 | 0.4407 | 0 | 0.4707 | yes |  |
| norway_3g:train | global | 552 | 0.0580 | 0.030 | 0.0942 | 0 | 0.1242 | yes | -2.083 |
| norway_3g:train | low_level | 167 | 0.0599 | 0.030 | 0.1557 | 0 | 0.1857 | yes |  |
| norway_3g:train | volatile | 41 | 0.0732 | 0.030 | 0.6341 | 0 | 0.6641 | yes |  |
| norway_3g:train | after_stall | 84 | 0.0714 | 0.030 | 0.3095 | 0 | 0.3395 | yes |  |
| norway_3g:train | low_buffer | 100 | 0.1700 | 0.030 | 0.2600 | 0 | 0.2900 | yes |  |
| ireland_5g:driving | global | 920 | 0.0565 | 0.030 | 0.0565 | 0 | 0.0865 | yes | 6.580 |
| ireland_5g:driving | low_level | 11 | 0.0000 | 0.030 | 2.3636 | 0 | 2.3936 | yes |  |
| ireland_5g:driving | volatile | 363 | 0.0331 | 0.030 | 0.0716 | 0 | 0.1016 | yes |  |
| ireland_5g:driving | after_stall | 127 | 0.1496 | 0.030 | 0.2047 | 0 | 0.2347 | yes |  |
| ireland_5g:driving | low_buffer | 123 | 0.1951 | 0.030 | 0.2114 | 0 | 0.2414 | yes |  |
| norway_3g:ferry | global | 414 | 0.0580 | 0.030 | 0.1256 | 0 | 0.1556 | yes | -4.521 |
| norway_3g:ferry | low_level | 76 | 0.0263 | 0.030 | 0.3421 | 0 | 0.3721 | yes |  |
| norway_3g:ferry | volatile | 43 | 0.0930 | 0.030 | 0.6047 | 0 | 0.6347 | yes |  |
| norway_3g:ferry | after_stall | 49 | 0.2449 | 0.030 | 0.5306 | 0 | 0.5606 | yes |  |
| norway_3g:ferry | low_buffer | 62 | 0.2581 | 0.030 | 0.4194 | 0 | 0.4494 | yes |  |
| norway_3g:metro | global | 276 | 0.0870 | 0.030 | 0.1884 | 0 | 0.2184 | yes | -8.647 |
| norway_3g:metro | low_level | 169 | 0.1065 | 0.030 | 0.1538 | 0 | 0.1838 | yes |  |
| norway_3g:metro | volatile | 19 | 0.4211 | 0.030 | 1.3684 | 0 | 1.3984 | yes |  |
| norway_3g:metro | after_stall | 42 | 0.3571 | 0.030 | 0.6190 | 0 | 0.6490 | yes |  |
| norway_3g:metro | low_buffer | 43 | 0.4186 | 0.030 | 0.6047 | 0 | 0.6347 | yes |  |
| norway_3g:car | global | 92 | 0.0652 | 0.030 | 0.5652 | 0 | 0.5952 | yes | -0.951 |
| norway_3g:car | after_stall | 14 | 0.0714 | 0.030 | 1.8571 | 0 | 1.8871 | yes |  |
| norway_3g:car | low_buffer | 18 | 0.2778 | 0.030 | 1.4444 | 0 | 1.4744 | yes |  |
| all scenarios, one client | global | 4140 | 0.0333 | 0.030 | 0.0126 | 0 | 0.0426 | yes | 4.362 |
| all scenarios, one client | low_level | 428 | 0.0724 | 0.030 | 0.0607 | 0 | 0.0907 | yes |  |
| all scenarios, one client | volatile | 1219 | 0.0295 | 0.030 | 0.0213 | 0 | 0.0513 | yes |  |
| all scenarios, one client | after_stall | 341 | 0.1114 | 0.030 | 0.0762 | 3 | 0.1150 | yes |  |
| all scenarios, one client | low_buffer | 323 | 0.1238 | 0.030 | 0.0805 | 5 | 0.1260 | yes |  |

## Stream check: stress_x2_global_level_only

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.789 |
| belgium_4g:car | volatile | 9 | 0.0000 | 0.030 | 5.7778 | 0 | 5.8078 | yes |  |
| belgium_4g:bus | global | 46 | 0.0000 | 0.030 | 1.1304 | 0 | 1.1604 | yes | 14.670 |
| belgium_4g:bus | volatile | 6 | 0.0000 | 0.030 | 8.6667 | 0 | 8.6967 | yes |  |
| belgium_4g:tram | global | 138 | 0.1739 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 7.190 |
| belgium_4g:tram | volatile | 14 | 0.2857 | 0.030 | 3.7143 | 0 | 3.7443 | yes |  |
| belgium_4g:tram | after_stall | 34 | 0.5588 | 0.030 | 1.5294 | 0 | 1.5594 | yes |  |
| belgium_4g:tram | low_buffer | 36 | 0.5556 | 0.030 | 1.4444 | 0 | 1.4744 | yes |  |
| ireland_5g:static | global | 1334 | 0.0247 | 0.030 | 0.0390 | 0 | 0.0690 | yes | 10.881 |
| ireland_5g:static | low_level | 17 | 0.2353 | 0.030 | 3.0588 | 0 | 3.0888 | yes |  |
| ireland_5g:static | volatile | 730 | 0.0205 | 0.030 | 0.0712 | 0 | 0.1012 | yes |  |
| ireland_5g:static | after_stall | 65 | 0.2769 | 0.030 | 0.8000 | 0 | 0.8300 | yes |  |
| ireland_5g:static | low_buffer | 52 | 0.4808 | 0.030 | 1.0000 | 0 | 1.0300 | yes |  |
| norway_3g:bus | global | 230 | 0.1348 | 0.030 | 0.2261 | 0 | 0.2561 | yes | -1.743 |
| norway_3g:bus | volatile | 5 | 0.0000 | 0.030 | 10.4000 | 0 | 10.4300 | yes |  |
| norway_3g:bus | after_stall | 64 | 0.2500 | 0.030 | 0.8125 | 0 | 0.8425 | yes |  |
| norway_3g:bus | low_buffer | 70 | 0.3714 | 0.030 | 0.7429 | 0 | 0.7729 | yes |  |
| norway_3g:train | global | 552 | 0.0779 | 0.030 | 0.0942 | 0 | 0.1242 | yes | -2.738 |
| norway_3g:train | low_level | 168 | 0.0655 | 0.030 | 0.3095 | 0 | 0.3395 | yes |  |
| norway_3g:train | volatile | 40 | 0.0750 | 0.030 | 1.3000 | 0 | 1.3300 | yes |  |
| norway_3g:train | after_stall | 98 | 0.1735 | 0.030 | 0.5306 | 0 | 0.5606 | yes |  |
| norway_3g:train | low_buffer | 114 | 0.2632 | 0.030 | 0.4561 | 0 | 0.4861 | yes |  |
| ireland_5g:driving | global | 920 | 0.0587 | 0.030 | 0.0565 | 0 | 0.0865 | yes | 5.641 |
| ireland_5g:driving | low_level | 1 | 0.0000 | 0.030 | 52.0000 | 0 | 52.0300 | yes |  |
| ireland_5g:driving | volatile | 347 | 0.0202 | 0.030 | 0.1499 | 0 | 0.1799 | yes |  |
| ireland_5g:driving | after_stall | 112 | 0.2411 | 0.030 | 0.4643 | 0 | 0.4943 | yes |  |
| ireland_5g:driving | low_buffer | 106 | 0.2736 | 0.030 | 0.4906 | 0 | 0.5206 | yes |  |
| norway_3g:ferry | global | 414 | 0.0821 | 0.030 | 0.1256 | 0 | 0.1556 | yes | -5.335 |
| norway_3g:ferry | low_level | 75 | 0.0267 | 0.030 | 0.6933 | 0 | 0.7233 | yes |  |
| norway_3g:ferry | volatile | 48 | 0.0833 | 0.030 | 1.0833 | 0 | 1.1133 | yes |  |
| norway_3g:ferry | after_stall | 64 | 0.2812 | 0.030 | 0.8125 | 0 | 0.8425 | yes |  |
| norway_3g:ferry | low_buffer | 98 | 0.2755 | 0.030 | 0.5306 | 0 | 0.5606 | yes |  |
| norway_3g:metro | global | 276 | 0.0870 | 0.030 | 0.1884 | 0 | 0.2184 | yes | -8.647 |
| norway_3g:metro | low_level | 169 | 0.1065 | 0.030 | 0.3077 | 0 | 0.3377 | yes |  |
| norway_3g:metro | volatile | 19 | 0.4211 | 0.030 | 2.7368 | 0 | 2.7668 | yes |  |
| norway_3g:metro | after_stall | 42 | 0.3571 | 0.030 | 1.2381 | 0 | 1.2681 | yes |  |
| norway_3g:metro | low_buffer | 43 | 0.4186 | 0.030 | 1.2093 | 0 | 1.2393 | yes |  |
| norway_3g:car | global | 92 | 0.0652 | 0.030 | 0.5652 | 0 | 0.5952 | yes | -0.951 |
| norway_3g:car | after_stall | 14 | 0.0714 | 0.030 | 3.7143 | 0 | 3.7443 | yes |  |
| norway_3g:car | low_buffer | 18 | 0.2778 | 0.030 | 2.8889 | 0 | 2.9189 | yes |  |
| all scenarios, one client | global | 4140 | 0.0372 | 0.030 | 0.0126 | 0 | 0.0426 | yes | 4.644 |
| all scenarios, one client | low_level | 454 | 0.0749 | 0.030 | 0.1145 | 0 | 0.1445 | yes |  |
| all scenarios, one client | volatile | 1234 | 0.0340 | 0.030 | 0.0421 | 0 | 0.0721 | yes |  |
| all scenarios, one client | after_stall | 325 | 0.2215 | 0.030 | 0.1600 | 0 | 0.1900 | NO |  |
| all scenarios, one client | low_buffer | 301 | 0.3056 | 0.030 | 0.1728 | 0 | 0.2028 | NO |  |

## Stream check: stress_x2_fixed_level

| stream | regime | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| belgium_4g:car | global | 138 | 0.0000 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 14.789 |
| belgium_4g:car | volatile | 9 | 0.0000 | 0.030 | 5.7778 | 0 | 5.8078 | yes |  |
| belgium_4g:bus | global | 46 | 0.0000 | 0.030 | 1.1304 | 0 | 1.1604 | yes | 14.670 |
| belgium_4g:bus | volatile | 6 | 0.0000 | 0.030 | 8.6667 | 0 | 8.6967 | yes |  |
| belgium_4g:tram | global | 138 | 0.1957 | 0.030 | 0.3768 | 0 | 0.4068 | yes | 6.689 |
| belgium_4g:tram | volatile | 14 | 0.2857 | 0.030 | 3.7143 | 0 | 3.7443 | yes |  |
| belgium_4g:tram | after_stall | 38 | 0.5526 | 0.030 | 1.3684 | 0 | 1.3984 | yes |  |
| belgium_4g:tram | low_buffer | 44 | 0.5227 | 0.030 | 1.1818 | 0 | 1.2118 | yes |  |
| ireland_5g:static | global | 1334 | 0.0247 | 0.030 | 0.0390 | 0 | 0.0690 | yes | 10.881 |
| ireland_5g:static | low_level | 17 | 0.2353 | 0.030 | 3.0588 | 0 | 3.0888 | yes |  |
| ireland_5g:static | volatile | 730 | 0.0205 | 0.030 | 0.0712 | 0 | 0.1012 | yes |  |
| ireland_5g:static | after_stall | 65 | 0.2769 | 0.030 | 0.8000 | 0 | 0.8300 | yes |  |
| ireland_5g:static | low_buffer | 52 | 0.4808 | 0.030 | 1.0000 | 0 | 1.0300 | yes |  |
| norway_3g:bus | global | 230 | 0.2565 | 0.030 | 0.2261 | 0 | 0.2561 | NO | -4.874 |
| norway_3g:bus | volatile | 8 | 0.0000 | 0.030 | 6.5000 | 0 | 6.5300 | yes |  |
| norway_3g:bus | after_stall | 95 | 0.4737 | 0.030 | 0.5474 | 0 | 0.5774 | yes |  |
| norway_3g:bus | low_buffer | 99 | 0.5455 | 0.030 | 0.5253 | 0 | 0.5553 | yes |  |
| norway_3g:train | global | 552 | 0.0960 | 0.030 | 0.0942 | 0 | 0.1242 | yes | -2.985 |
| norway_3g:train | low_level | 177 | 0.0678 | 0.030 | 0.2938 | 0 | 0.3238 | yes |  |
| norway_3g:train | volatile | 42 | 0.0714 | 0.030 | 1.2381 | 0 | 1.2681 | yes |  |
| norway_3g:train | after_stall | 111 | 0.2432 | 0.030 | 0.4685 | 0 | 0.4985 | yes |  |
| norway_3g:train | low_buffer | 135 | 0.2889 | 0.030 | 0.3852 | 0 | 0.4152 | yes |  |
| ireland_5g:driving | global | 920 | 0.2033 | 0.030 | 0.0565 | 0 | 0.0865 | NO | 0.890 |
| ireland_5g:driving | low_level | 6 | 0.0000 | 0.030 | 8.6667 | 0 | 8.6967 | yes |  |
| ireland_5g:driving | volatile | 385 | 0.0961 | 0.030 | 0.1351 | 0 | 0.1651 | yes |  |
| ireland_5g:driving | after_stall | 283 | 0.5124 | 0.030 | 0.1837 | 0 | 0.2137 | NO |  |
| ireland_5g:driving | low_buffer | 276 | 0.5761 | 0.030 | 0.1884 | 0 | 0.2184 | NO |  |
| norway_3g:ferry | global | 414 | 0.1449 | 0.030 | 0.1256 | 0 | 0.1556 | yes | -6.465 |
| norway_3g:ferry | low_level | 75 | 0.0267 | 0.030 | 0.6933 | 0 | 0.7233 | yes |  |
| norway_3g:ferry | volatile | 48 | 0.0833 | 0.030 | 1.0833 | 0 | 1.1133 | yes |  |
| norway_3g:ferry | after_stall | 101 | 0.3960 | 0.030 | 0.5149 | 0 | 0.5449 | yes |  |
| norway_3g:ferry | low_buffer | 129 | 0.4031 | 0.030 | 0.4031 | 0 | 0.4331 | yes |  |
| norway_3g:metro | global | 276 | 0.0870 | 0.030 | 0.1884 | 0 | 0.2184 | yes | -8.647 |
| norway_3g:metro | low_level | 169 | 0.1065 | 0.030 | 0.3077 | 0 | 0.3377 | yes |  |
| norway_3g:metro | volatile | 19 | 0.4211 | 0.030 | 2.7368 | 0 | 2.7668 | yes |  |
| norway_3g:metro | after_stall | 42 | 0.3571 | 0.030 | 1.2381 | 0 | 1.2681 | yes |  |
| norway_3g:metro | low_buffer | 43 | 0.4186 | 0.030 | 1.2093 | 0 | 1.2393 | yes |  |
| norway_3g:car | global | 92 | 0.0652 | 0.030 | 0.5652 | 0 | 0.5952 | yes | -0.951 |
| norway_3g:car | after_stall | 14 | 0.0714 | 0.030 | 3.7143 | 0 | 3.7443 | yes |  |
| norway_3g:car | low_buffer | 18 | 0.2778 | 0.030 | 2.8889 | 0 | 2.9189 | yes |  |
| all scenarios, one client | global | 4140 | 0.1085 | 0.030 | 0.0126 | 0 | 0.0426 | NO | 2.670 |
| all scenarios, one client | low_level | 444 | 0.0811 | 0.030 | 0.1171 | 0 | 0.1471 | yes |  |
| all scenarios, one client | volatile | 1261 | 0.0563 | 0.030 | 0.0412 | 0 | 0.0712 | yes |  |
| all scenarios, one client | after_stall | 749 | 0.4166 | 0.030 | 0.0694 | 0 | 0.0994 | NO |  |
| all scenarios, one client | low_buffer | 796 | 0.4711 | 0.030 | 0.0653 | 0 | 0.0953 | NO |  |
