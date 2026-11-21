# v1 TEST windows replayed with the extended benchmark (post hoc, descriptive)

Sessions: 90 (easy 4, medium 37, hard 49), 10 scenarios. Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean session QoE (bold = best)

| controller | easy | medium | hard | pooled |
|---|---|---|---|---|
| dashjs_throughput | 13.700 | 8.854 | -0.758 | 3.836 |
| bola | 13.160 | 8.043 | 0.007 | 3.896 |
| dashjs_dynamic | 13.069 | 7.493 | -1.032 | 3.099 |
| bba0 | 14.055 | 7.911 | -13.647 | -3.553 |
| hlsjs | 14.093 | 7.628 | -2.067 | 2.637 |
| festive | 0.071 | -0.911 | -1.808 | -1.356 |
| robustmpc | 12.865 | 8.645 | -0.194 | 4.020 |
| riskctl_ml | **14.653** | **10.059** | **0.986** | **5.323** |
| riskctl_seed1 | 14.622 | 10.042 | 0.951 | 5.296 |
| riskctl_seed2 | 14.622 | 9.995 | 0.909 | 5.254 |
| riskctl_fixed_level | 14.653 | 10.059 | 0.986 | 5.323 |
| riskctl_quantile_mpc | 14.475 | 9.817 | 0.799 | 5.114 |
| riskctl_classical_forecast | 13.096 | 8.958 | 0.086 | 4.312 |

## Mean QoE per scenario

| controller | belgium_4g:car (easy, n=3) | belgium_4g:bus (easy, n=1) | belgium_4g:tram (medium, n=3) | ireland_5g:static (medium, n=29) | norway_3g:bus (medium, n=5) | norway_3g:train (hard, n=12) | ireland_5g:driving (hard, n=20) | norway_3g:ferry (hard, n=9) | norway_3g:metro (hard, n=6) | norway_3g:car (hard, n=2) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 13.829 | 13.315 | 8.741 | 10.468 | -0.442 | -2.645 | 4.885 | -5.100 | -9.161 | -1.115 |
| bola | 13.163 | 13.149 | 7.697 | 9.309 | 0.910 | -1.468 | 4.767 | -3.454 | -7.937 | 0.666 |
| dashjs_dynamic | 13.051 | 13.123 | 7.302 | 8.882 | -0.447 | -2.645 | 4.212 | -5.099 | -9.161 | -1.115 |
| bba0 | 13.979 | 14.282 | 9.219 | 10.072 | -5.404 | -22.903 | 4.879 | -23.292 | -43.759 | -9.634 |
| hlsjs | 14.158 | 13.899 | 3.240 | 9.340 | 0.336 | -4.628 | 3.336 | -6.368 | -9.147 | -0.122 |
| festive | 0.087 | 0.025 | 0.392 | -1.330 | 0.737 | -1.912 | 0.737 | -3.692 | -8.053 | 0.577 |
| robustmpc | 13.102 | 12.156 | 7.225 | 10.232 | 0.293 | -1.489 | 4.553 | -3.890 | -8.162 | 0.630 |
| riskctl_ml | 14.647 | 14.670 | 9.469 | 11.755 | 0.576 | -1.008 | 6.473 | -2.459 | -7.921 | 0.293 |
| riskctl_seed1 | 14.647 | 14.547 | 9.508 | 11.729 | 0.583 | -0.999 | 6.431 | -2.721 | -7.710 | 0.349 |
| riskctl_seed2 | 14.647 | 14.547 | 9.576 | 11.654 | 0.624 | -0.995 | 6.261 | -2.436 | -7.915 | 0.343 |
| riskctl_fixed_level | 14.647 | 14.670 | 9.469 | 11.755 | 0.576 | -1.008 | 6.473 | -2.459 | -7.921 | 0.293 |
| riskctl_quantile_mpc | 14.451 | 14.547 | 9.542 | 11.411 | 0.740 | -1.095 | 6.309 | -3.127 | -7.818 | 0.590 |
| riskctl_classical_forecast | 13.295 | 12.498 | 8.067 | 10.473 | 0.701 | -1.272 | 4.566 | -2.931 | -7.801 | 0.687 |

riskctl_ml: above the best competitor in 8/10 scenarios (not in: norway_3g:bus, norway_3g:car)
riskctl_seed1: above the best competitor in 8/10 scenarios (not in: norway_3g:bus, norway_3g:car)
riskctl_seed2: above the best competitor in 8/10 scenarios (not in: norway_3g:bus, norway_3g:car)
riskctl_fixed_level: above the best competitor in 8/10 scenarios (not in: norway_3g:bus, norway_3g:car)
riskctl_quantile_mpc: above the best competitor in 8/10 scenarios (not in: norway_3g:bus, norway_3g:car)
riskctl_classical_forecast: above the best competitor in 5/10 scenarios (not in: belgium_4g:car, belgium_4g:bus, belgium_4g:tram, norway_3g:bus, ireland_5g:driving)

## riskctl_ml minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.487 | [+1.066, +1.958] | 72/90 | 3.2e-08 | 3.8e-11 | BETTER |
| pooled | bola | +1.428 | [+1.025, +1.898] | 57/90 | 2.9e-08 | 3e-08 | BETTER |
| pooled | dashjs_dynamic | +2.224 | [+1.762, +2.742] | 85/90 | 1e-12 | 2.2e-14 | BETTER |
| pooled | bba0 | +8.876 | [+6.184, +11.805] | 78/90 | 8.3e-08 | 1.3e-12 | BETTER |
| pooled | hlsjs | +2.686 | [+1.740, +3.735] | 68/90 | 1.4e-06 | 3.8e-09 | BETTER |
| pooled | festive | +6.679 | [+5.387, +7.953] | 64/90 | 7.4e-15 | 1.4e-10 | BETTER |
| pooled | robustmpc | +1.303 | [+1.026, +1.587] | 73/90 | 3.5e-13 | 1.1e-11 | BETTER |
| easy | dashjs_throughput | +0.952 | [+0.498, +1.355] | 4/4 | 0.042 | 0.12 | BETTER |
| easy | bola | +1.493 | [+1.251, +1.664] | 4/4 | 0.0018 | 0.12 | BETTER |
| easy | dashjs_dynamic | +1.584 | [+1.186, +2.111] | 4/4 | 0.015 | 0.12 | BETTER |
| easy | bba0 | +0.597 | [+0.388, +0.933] | 4/4 | 0.043 | 0.12 | BETTER |
| easy | hlsjs | +0.560 | [+0.224, +0.750] | 4/4 | 0.045 | 0.12 | BETTER |
| easy | festive | +14.581 | [+14.411, +14.688] | 4/4 | 9.8e-07 | 0.12 | BETTER |
| easy | robustmpc | +1.787 | [+1.064, +2.511] | 4/4 | 0.026 | 0.12 | BETTER |
| medium | dashjs_throughput | +1.205 | [+0.367, +2.215] | 22/37 | 0.021 | 0.037 | BETTER |
| medium | bola | +2.015 | [+1.333, +2.890] | 31/37 | 4.5e-05 | 6e-08 | BETTER |
| medium | dashjs_dynamic | +2.565 | [+1.633, +3.660] | 35/37 | 4.5e-05 | 3.6e-09 | BETTER |
| medium | bba0 | +2.147 | [+1.264, +3.203] | 33/37 | 0.0002 | 3.4e-08 | BETTER |
| medium | hlsjs | +2.430 | [+0.964, +4.093] | 20/37 | 0.0063 | 0.12 | BETTER |
| medium | festive | +10.970 | [+9.233, +12.559] | 32/37 | 2e-13 | 4.7e-09 | BETTER |
| medium | robustmpc | +1.413 | [+1.028, +1.821] | 34/37 | 1.6e-07 | 2.8e-08 | BETTER |
| hard | dashjs_throughput | +1.744 | [+1.350, +2.208] | 46/49 | 1.5e-09 | 8.3e-13 | BETTER |
| hard | bola | +0.978 | [+0.519, +1.472] | 22/49 | 0.00034 | 0.04 | BETTER |
| hard | dashjs_dynamic | +2.018 | [+1.588, +2.505] | 46/49 | 2.2e-10 | 8.3e-13 | BETTER |
| hard | bba0 | +14.633 | [+10.277, +19.351] | 41/49 | 3e-07 | 1.3e-09 | BETTER |
| hard | hlsjs | +3.052 | [+1.828, +4.512] | 44/49 | 7.9e-05 | 1.7e-09 | BETTER |
| hard | festive | +2.794 | [+1.705, +3.974] | 28/49 | 4.2e-05 | 0.00081 | BETTER |
| hard | robustmpc | +1.180 | [+0.780, +1.603] | 35/49 | 2.5e-06 | 1.3e-06 | BETTER |

Significantly better than every competitor: pooled: YES, easy: YES, medium: YES, hard: YES

## Session QoE distribution (pooled): the worst sessions matter

| controller | mean | median | p10 | CVaR10 (mean of worst 10%) |
|---|---|---|---|---|
| dashjs_throughput | 3.836 | 1.991 | -5.945 | -14.939 |
| bola | 3.896 | 3.047 | -4.299 | -13.286 |
| dashjs_dynamic | 3.099 | 2.430 | -6.631 | -15.708 |
| bba0 | -3.553 | 4.194 | -33.206 | -50.222 |
| hlsjs | 2.637 | 0.684 | -9.159 | -17.965 |
| festive | -1.356 | 0.166 | -5.340 | -14.571 |
| robustmpc | 4.020 | 2.625 | -3.047 | -12.508 |
| riskctl_ml | 5.323 | 4.751 | -1.694 | -10.253 |
| riskctl_seed1 | 5.296 | 4.666 | -1.758 | -10.389 |
| riskctl_seed2 | 5.254 | 4.554 | -2.383 | -10.684 |
| riskctl_fixed_level | 5.323 | 4.751 | -1.694 | -10.253 |
| riskctl_quantile_mpc | 5.114 | 4.597 | -2.009 | -11.854 |
| riskctl_classical_forecast | 4.312 | 3.118 | -4.975 | -12.778 |

riskctl_ml CVaR10 minus each competitor's: dashjs_throughput +4.686, bola +3.033, dashjs_dynamic +5.455, bba0 +39.970, hlsjs +7.713, festive +4.318, robustmpc +2.255

## Every benchmark metric, pooled (mean per session; last columns: riskctl_ml vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | riskctl_ml | riskctl_seed1 | riskctl_seed2 | riskctl_fixed_level | riskctl_quantile_mpc | riskctl_classical_forecast | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 3.836 | 3.896 | 3.099 | -3.553 | 2.637 | -1.356 | 4.020 | 5.323 | 5.296 | 5.254 | 5.323 | 5.114 | 4.312 | +1.303 | 1.5e-11 | better |
| QoE mu 4.3 | 6.559 | 5.519 | 5.673 | 3.864 | 5.592 | 0.231 | 5.719 | 6.668 | 6.681 | 6.675 | 6.668 | 6.667 | 5.899 | +0.949 | 2.6e-07 | better |
| QoE mu 50 | -4.075 | -0.823 | -4.381 | -25.108 | -5.950 | -5.967 | -0.916 | 1.416 | 1.272 | 1.123 | 1.416 | 0.602 | -0.300 | +2.331 | 1.5e-11 | better |
| log QoE | 2.205 | 2.150 | 2.132 | 0.282 | 1.916 | 0.577 | 2.142 | 2.184 | 2.189 | 2.182 | 2.184 | 2.314 | 2.143 | +0.042 | 0.39 | tie |
| HD QoE | 9.182 | 8.593 | 8.678 | 4.221 | 8.026 | 1.134 | 8.674 | 9.286 | 9.332 | 9.316 | 9.286 | 9.483 | 8.704 | +0.612 | 0.0011 | better |
| P.1203 O46 MOS | 3.047 | 2.941 | 3.024 | 2.884 | 2.915 | 1.930 | 2.918 | 3.022 | 3.028 | 3.036 | 3.022 | 3.070 | 2.936 | +0.104 | 0.11 | tie |
| bitrate Mb/s | 7.859 | 7.025 | 7.499 | 8.125 | 6.847 | 0.859 | 6.635 | 7.638 | 7.657 | 7.672 | 7.638 | 7.682 | 6.764 | +1.004 | 3e-05 | better |
| bandwidth utilization | 0.437 | 0.403 | 0.426 | 0.686 | 0.355 | 0.241 | 0.379 | 0.350 | 0.352 | 0.356 | 0.350 | 0.425 | 0.377 | -0.029 | 0.38 | tie |
| HD share (>= 3 Mb/s) | 55.8% | 51.9% | 55.4% | 73.6% | 51.6% | 5.9% | 51.4% | 52.4% | 52.9% | 52.9% | 52.4% | 54.1% | 50.5% | +0.010 | 0.55 | tie |
| rebuffer s | 7.126 | 5.483 | 6.505 | 29.747 | 10.225 | 5.328 | 4.975 | 4.303 | 4.470 | 4.622 | 4.303 | 5.168 | 5.275 | -0.671 | 0.033 | better |
| stall events | 1.078 | 0.656 | 0.822 | 5.189 | 1.389 | 0.767 | 0.578 | 0.578 | 0.644 | 0.622 | 0.578 | 0.667 | 0.611 | +0.000 | 1 | tie |
| sessions with a stall | 30.0% | 24.4% | 24.4% | 53.3% | 33.3% | 25.6% | 24.4% | 21.1% | 24.4% | 23.3% | 21.1% | 23.3% | 27.8% | -0.033 | 0.47 | tie |
| rebuffer ratio | 0.029 | 0.023 | 0.026 | 0.102 | 0.041 | 0.022 | 0.021 | 0.018 | 0.019 | 0.020 | 0.018 | 0.022 | 0.022 | -0.003 | 0.033 | better |
| startup s | 4.275 | 1.317 | 4.275 | 1.317 | 2.151 | 1.317 | 2.139 | 1.328 | 1.330 | 1.331 | 1.328 | 1.334 | 1.371 | -0.810 | 1.5e-11 | better |
| switches | 5.333 | 9.789 | 9.022 | 21.789 | 2.522 | 3.356 | 5.989 | 8.411 | 8.200 | 8.389 | 8.411 | 7.311 | 4.844 | +2.422 | 3e-05 | worse |
| smoothness penalty | 0.300 | 0.909 | 0.880 | 1.535 | 0.169 | 0.045 | 0.292 | 0.476 | 0.467 | 0.475 | 0.476 | 0.444 | 0.283 | +0.184 | 5.1e-05 | worse |
| QoE part: utility (Mb/s) | 7.859 | 7.025 | 7.499 | 8.125 | 6.847 | 0.859 | 6.635 | 7.638 | 7.657 | 7.672 | 7.638 | 7.682 | 6.764 | +1.004 | 3e-05 | better |
| QoE part: stall penalty | 3.723 | 2.220 | 3.520 | 10.143 | 4.041 | 2.170 | 2.323 | 1.839 | 1.894 | 1.944 | 1.839 | 2.123 | 2.170 | -0.484 | 2.9e-09 | better |
| QoE part: smoothness penalty | 0.300 | 0.909 | 0.880 | 1.535 | 0.169 | 0.045 | 0.292 | 0.476 | 0.467 | 0.475 | 0.476 | 0.444 | 0.283 | +0.184 | 5.1e-05 | worse |
| P.1203 O35 audiovisual quality | 3.435 | 3.190 | 3.330 | 3.128 | 3.314 | 2.070 | 3.176 | 3.283 | 3.310 | 3.318 | 3.283 | 3.360 | 3.178 | +0.107 | 0.43 | tie |
| P.1203 O23 stalling quality | 4.180 | 4.322 | 4.259 | 3.409 | 4.116 | 4.288 | 4.346 | 4.362 | 4.334 | 4.342 | 4.362 | 4.324 | 4.326 | +0.016 | 6.1e-05 | better |
| stalls per minute | 0.330 | 0.200 | 0.251 | 1.587 | 0.425 | 0.234 | 0.177 | 0.177 | 0.197 | 0.190 | 0.177 | 0.204 | 0.187 | +0.000 | 1 | tie |
| longest stall s | 7.227 | 4.278 | 7.016 | 9.855 | 6.890 | 3.942 | 4.820 | 3.321 | 3.525 | 3.562 | 3.321 | 3.847 | 4.206 | -1.500 | 1.3e-08 | better |
| p10 segment bitrate Mb/s | 4.269 | 2.674 | 3.804 | 4.650 | 5.828 | 0.304 | 2.911 | 5.437 | 5.531 | 5.610 | 5.437 | 5.428 | 3.818 | +2.526 | 2.8e-05 | better |
| lowest-rung share | 4.5% | 8.0% | 3.9% | 20.0% | 7.6% | 33.9% | 10.4% | 13.4% | 13.6% | 13.6% | 13.4% | 8.3% | 11.3% | +0.030 | 0.00022 | worse |
| mean switch size (rungs) | 1.055 | 1.622 | 1.276 | 2.645 | 2.060 | 0.789 | 1.280 | 1.943 | 1.824 | 1.862 | 1.943 | 1.811 | 1.967 | +0.663 | 0.00026 | worse |
| oscillations | 1.300 | 4.333 | 4.367 | 16.978 | 0.111 | 0.156 | 0.922 | 2.856 | 2.711 | 2.722 | 2.856 | 2.067 | 0.578 | +1.933 | 5.5e-07 | worse |
| data downloaded MB | 192.737 | 172.273 | 183.916 | 199.260 | 167.927 | 21.071 | 162.711 | 187.323 | 187.791 | 188.158 | 187.323 | 188.393 | 165.891 | +24.612 | 3e-05 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.799 | 12.038 | 11.980 | 9.689 | 12.189 | 12.979 | 12.169 | 12.294 | 12.266 | 12.262 | 12.294 | 11.884 | 12.107 | +0.126 | 0.47 | tie |
| decision time ms | 0.019 | 0.023 | 0.026 | 0.017 | 0.020 | 0.024 | 2.203 | 20.099 | 19.981 | 19.967 | 20.014 | 1.604 | 19.911 | +17.896 | 5.4e-15 | worse |

Replay check: the primary QoE of every controller on every window equals the committed v1 test rows (max abs difference 0.0e+00). The added metrics were defined after the v1 test; they describe the locked v1 result and select nothing.
