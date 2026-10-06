# v2 development run v2_d3 (VALIDATION windows only)

Sessions: 73 (easy 7, medium 21, hard 45), 10 scenarios. Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean session QoE (bold = best)

| controller | easy | medium | hard | pooled |
|---|---|---|---|---|
| dashjs_throughput | 13.451 | 8.507 | -0.500 | 3.428 |
| bola | 11.987 | 7.574 | 0.140 | 3.415 |
| dashjs_dynamic | 12.155 | 6.931 | -0.936 | 2.583 |
| bba0 | 13.292 | 4.283 | -13.127 | -5.585 |
| hlsjs | 12.179 | 6.609 | -3.833 | 0.706 |
| festive | 0.186 | 0.237 | -1.425 | -0.792 |
| robustmpc | 12.916 | 7.884 | 0.017 | 3.517 |
| r05 | 14.286 | 9.623 | 0.830 | 4.650 |
| r02 | 14.339 | 9.840 | 0.986 | 4.813 |
| r00 | 14.409 | 9.969 | **1.098** | **4.926** |
| x2_r00 | **14.757** | 9.268 | -1.991 | 2.854 |
| x2_r02 | 14.757 | 10.262 | -0.112 | 4.298 |
| x2_r05 | 14.634 | **10.334** | 0.553 | 4.717 |
| x05_r00 | 10.146 | 6.922 | -0.229 | 2.823 |
| x05_r05 | 10.804 | 6.695 | -0.409 | 2.710 |
| emp_r05 | 13.274 | 8.413 | 0.227 | 3.833 |

## Mean QoE per scenario

| controller | belgium_4g:car (easy, n=3) | belgium_4g:bus (easy, n=4) | belgium_4g:tram (medium, n=3) | ireland_5g:static (medium, n=12) | norway_3g:bus (medium, n=6) | norway_3g:train (hard, n=7) | ireland_5g:driving (hard, n=17) | norway_3g:ferry (hard, n=12) | norway_3g:metro (hard, n=8) | norway_3g:car (hard, n=1) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 12.943 | 13.832 | 12.814 | 12.901 | -2.435 | -3.612 | 5.427 | -3.270 | -6.020 | -2.094 |
| bola | 11.150 | 12.615 | 11.397 | 10.720 | -0.628 | -2.018 | 4.469 | -1.641 | -4.532 | 0.433 |
| dashjs_dynamic | 11.249 | 12.835 | 11.301 | 10.526 | -2.444 | -3.264 | 4.132 | -3.270 | -6.021 | -2.094 |
| bba0 | 12.500 | 13.886 | 12.495 | 12.470 | -16.197 | -29.640 | 5.589 | -20.572 | -27.418 | -12.044 |
| hlsjs | 11.244 | 12.881 | 11.269 | 11.004 | -4.511 | -3.127 | -1.847 | -5.438 | -6.669 | -0.589 |
| festive | 0.137 | 0.224 | 0.072 | 0.663 | -0.531 | -2.908 | 0.972 | -1.627 | -5.146 | 0.423 |
| robustmpc | 12.778 | 13.020 | 12.019 | 11.232 | -0.878 | -2.106 | 4.550 | -1.726 | -5.200 | 0.476 |
| r05 | 14.208 | 14.345 | 13.822 | 13.331 | 0.108 | -1.184 | 5.750 | -1.282 | -4.607 | 0.149 |
| r02 | 14.371 | 14.314 | 14.067 | 13.649 | 0.108 | -1.177 | 6.142 | -1.267 | -4.596 | 0.157 |
| r00 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 |
| x2_r00 | 14.900 | 14.649 | 14.679 | 14.451 | -3.804 | -3.747 | 1.209 | -3.234 | -5.589 | -0.407 |
| x2_r02 | 14.900 | 14.649 | 14.679 | 14.434 | -0.290 | -3.431 | 4.278 | -1.525 | -4.371 | -0.454 |
| x2_r05 | 14.655 | 14.618 | 14.679 | 14.308 | 0.213 | -2.568 | 5.621 | -1.530 | -4.352 | 0.506 |
| x05_r00 | 9.694 | 10.484 | 10.279 | 9.594 | -0.100 | -1.195 | 2.965 | -1.493 | -4.280 | -0.192 |
| x05_r05 | 10.102 | 11.331 | 10.463 | 9.149 | -0.098 | -1.188 | 2.483 | -1.487 | -4.284 | -0.188 |
| emp_r05 | 13.488 | 13.113 | 12.465 | 11.843 | -0.472 | -1.738 | 4.562 | -1.357 | -4.918 | 0.461 |

r05: above the best competitor in 8/10 scenarios (not in: norway_3g:metro, norway_3g:car)
r02: above the best competitor in 8/10 scenarios (not in: norway_3g:metro, norway_3g:car)
r00: above the best competitor in 8/10 scenarios (not in: norway_3g:metro, norway_3g:car)
x2_r00: above the best competitor in 4/10 scenarios (not in: norway_3g:bus, norway_3g:train, ireland_5g:driving, norway_3g:ferry, norway_3g:metro, norway_3g:car)
x2_r02: above the best competitor in 7/10 scenarios (not in: norway_3g:train, ireland_5g:driving, norway_3g:car)
x2_r05: above the best competitor in 9/10 scenarios (not in: norway_3g:train)
x05_r00: above the best competitor in 4/10 scenarios (not in: belgium_4g:car, belgium_4g:bus, belgium_4g:tram, ireland_5g:static, ireland_5g:driving, norway_3g:car)
x05_r05: above the best competitor in 4/10 scenarios (not in: belgium_4g:car, belgium_4g:bus, belgium_4g:tram, ireland_5g:static, ireland_5g:driving, norway_3g:car)
emp_r05: above the best competitor in 4/10 scenarios (not in: belgium_4g:bus, belgium_4g:tram, ireland_5g:static, ireland_5g:driving, norway_3g:metro, norway_3g:car)

## r05 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.221 | [+0.851, +1.601] | 51/73 | 7.3e-08 | 6.3e-07 | BETTER |
| pooled | bola | +1.235 | [+0.897, +1.574] | 49/73 | 5.9e-09 | 6.3e-07 | BETTER |
| pooled | dashjs_dynamic | +2.067 | [+1.694, +2.425] | 64/73 | 1.3e-15 | 1.4e-10 | BETTER |
| pooled | bba0 | +10.235 | [+7.316, +13.444] | 62/73 | 3.8e-08 | 2.5e-09 | BETTER |
| pooled | hlsjs | +3.944 | [+2.241, +6.314] | 58/73 | 0.0008 | 2e-07 | BETTER |
| pooled | festive | +5.442 | [+4.082, +6.837] | 51/73 | 6.4e-10 | 2.4e-08 | BETTER |
| pooled | robustmpc | +1.133 | [+0.760, +1.474] | 56/73 | 1.4e-07 | 2.4e-08 | BETTER |
| easy | dashjs_throughput | +0.835 | [+0.135, +1.602] | 5/7 | 0.09 | 0.16 | tie |
| easy | bola | +2.299 | [+1.194, +3.457] | 7/7 | 0.013 | 0.018 | BETTER |
| easy | dashjs_dynamic | +2.131 | [+0.913, +3.418] | 7/7 | 0.026 | 0.018 | BETTER |
| easy | bba0 | +0.994 | [+0.267, +1.815] | 6/7 | 0.064 | 0.034 | tie |
| easy | hlsjs | +2.107 | [+0.596, +3.928] | 6/7 | 0.08 | 0.081 | tie |
| easy | festive | +14.100 | [+13.665, +14.515] | 7/7 | 1.1e-08 | 0.018 | BETTER |
| easy | robustmpc | +1.370 | [+0.939, +1.805] | 7/7 | 0.0021 | 0.018 | BETTER |
| medium | dashjs_throughput | +1.116 | [+0.540, +1.705] | 15/21 | 0.0024 | 0.0024 | BETTER |
| medium | bola | +2.049 | [+1.506, +2.569] | 18/21 | 1.1e-06 | 2.5e-05 | BETTER |
| medium | dashjs_dynamic | +2.692 | [+2.177, +3.178] | 21/21 | 1.1e-08 | 2.7e-06 | BETTER |
| medium | bba0 | +5.340 | [+2.475, +8.474] | 20/21 | 0.0039 | 4.5e-06 | BETTER |
| medium | hlsjs | +3.014 | [+1.272, +4.971] | 16/21 | 0.0068 | 0.0099 | BETTER |
| medium | festive | +9.386 | [+6.848, +11.721] | 19/21 | 1.1e-06 | 9.5e-06 | BETTER |
| medium | robustmpc | +1.739 | [+1.223, +2.285] | 20/21 | 9.7e-06 | 6.2e-06 | BETTER |
| hard | dashjs_throughput | +1.331 | [+0.820, +1.869] | 31/45 | 3.1e-05 | 4.1e-05 | BETTER |
| hard | bola | +0.690 | [+0.335, +1.067] | 24/45 | 0.0013 | 0.023 | BETTER |
| hard | dashjs_dynamic | +1.766 | [+1.285, +2.256] | 36/45 | 3.8e-08 | 8.5e-08 | BETTER |
| hard | bba0 | +13.957 | [+9.749, +18.445] | 36/45 | 5.9e-07 | 1.4e-07 | BETTER |
| hard | hlsjs | +4.663 | [+2.111, +8.501] | 36/45 | 0.0096 | 3.7e-06 | BETTER |
| hard | festive | +2.255 | [+1.254, +3.353] | 25/45 | 0.00029 | 0.00097 | BETTER |
| hard | robustmpc | +0.813 | [+0.288, +1.282] | 29/45 | 0.0039 | 0.00041 | BETTER |

Significantly better than every competitor: pooled: YES, easy: no, medium: YES, hard: YES

## Session QoE distribution (pooled): the worst sessions matter

| controller | mean | median | p10 | CVaR10 (mean of worst 10%) |
|---|---|---|---|---|
| dashjs_throughput | 3.428 | 0.349 | -4.630 | -10.807 |
| bola | 3.415 | 1.431 | -2.753 | -8.874 |
| dashjs_dynamic | 2.583 | 0.357 | -4.351 | -10.546 |
| bba0 | -5.585 | -0.386 | -30.018 | -44.327 |
| hlsjs | 0.706 | 0.082 | -7.349 | -24.043 |
| festive | -0.792 | 0.132 | -2.765 | -9.455 |
| robustmpc | 3.517 | 1.107 | -2.605 | -8.470 |
| r05 | 4.650 | 0.909 | -1.652 | -7.594 |
| r02 | 4.813 | 0.980 | -1.650 | -7.482 |
| r00 | 4.926 | 0.980 | -1.746 | -7.537 |
| x2_r00 | 2.854 | -0.335 | -10.049 | -14.740 |
| x2_r02 | 4.298 | 0.881 | -4.613 | -11.037 |
| x2_r05 | 4.717 | 0.785 | -2.768 | -8.787 |
| x05_r00 | 2.823 | 0.037 | -1.364 | -7.177 |
| x05_r05 | 2.710 | 0.053 | -1.368 | -7.177 |
| emp_r05 | 3.833 | 0.994 | -1.918 | -8.052 |

r05 CVaR10 minus each competitor's: dashjs_throughput +3.213, bola +1.279, dashjs_dynamic +2.951, bba0 +36.732, hlsjs +16.449, festive +1.860, robustmpc +0.876

## Every benchmark metric, pooled (mean per session; last columns: r05 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | r05 | r02 | r00 | x2_r00 | x2_r02 | x2_r05 | x05_r00 | x05_r05 | emp_r05 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 3.428 | 3.415 | 2.583 | -5.585 | 0.706 | -0.792 | 3.517 | 4.650 | 4.813 | 4.926 | 2.854 | 4.298 | 4.717 | 2.823 | 2.710 | 3.833 | +1.133 | 2.7e-08 | better |
| QoE mu 4.3 | 5.651 | 4.641 | 4.720 | 2.433 | 3.934 | 0.467 | 4.799 | 5.659 | 5.869 | 5.996 | 6.292 | 6.531 | 6.384 | 3.710 | 3.597 | 4.961 | +0.860 | 6.6e-06 | better |
| QoE mu 50 | -3.029 | -0.147 | -3.629 | -28.887 | -8.673 | -4.452 | -0.208 | 1.718 | 1.746 | 1.816 | -7.137 | -2.189 | -0.127 | 0.244 | 0.131 | 0.554 | +1.926 | 1.6e-08 | better |
| log QoE | 2.051 | 1.992 | 1.967 | -0.241 | 1.514 | 0.697 | 1.931 | 1.961 | 1.987 | 2.011 | 1.903 | 2.110 | 2.146 | 1.442 | 1.423 | 1.943 | +0.029 | 0.47 | tie |
| HD QoE | 8.349 | 7.792 | 7.834 | 2.187 | 6.302 | 1.638 | 7.613 | 8.259 | 8.400 | 8.513 | 8.526 | 9.030 | 9.018 | 6.475 | 6.346 | 7.724 | +0.645 | 0.00035 | better |
| P.1203 O46 MOS | 2.950 | 2.824 | 2.910 | 2.698 | 2.716 | 1.971 | 2.785 | 2.893 | 2.912 | 2.915 | 2.774 | 2.885 | 2.932 | 2.650 | 2.627 | 2.787 | +0.108 | 0.00035 | better |
| bitrate Mb/s | 6.787 | 6.048 | 6.406 | 7.037 | 5.250 | 0.988 | 5.571 | 6.503 | 6.704 | 6.818 | 8.051 | 7.812 | 7.475 | 4.620 | 4.566 | 5.634 | +0.932 | 0.00082 | better |
| bandwidth utilization | 0.479 | 0.447 | 0.468 | 0.777 | 0.379 | 0.269 | 0.398 | 0.363 | 0.377 | 0.385 | 0.663 | 0.600 | 0.532 | 0.210 | 0.212 | 0.383 | -0.035 | 0.09 | tie |
| HD share (>= 3 Mb/s) | 50.3% | 47.0% | 50.0% | 68.3% | 44.3% | 8.4% | 44.5% | 46.4% | 47.1% | 47.6% | 58.1% | 55.5% | 53.3% | 40.1% | 39.8% | 44.2% | +0.019 | 0.48 | tie |
| rebuffer s | 4.548 | 3.478 | 4.194 | 31.926 | 10.982 | 3.619 | 3.056 | 2.562 | 2.757 | 2.818 | 12.666 | 7.616 | 5.249 | 2.060 | 2.060 | 3.009 | -0.494 | 0.0056 | better |
| stall events | 0.986 | 0.836 | 1.014 | 6.575 | 1.849 | 0.932 | 0.849 | 0.548 | 0.562 | 0.616 | 4.370 | 2.192 | 1.260 | 0.438 | 0.438 | 0.808 | -0.301 | 0.0088 | better |
| sessions with a stall | 32.9% | 35.6% | 32.9% | 60.3% | 32.9% | 28.8% | 32.9% | 21.9% | 23.3% | 26.0% | 65.8% | 61.6% | 46.6% | 12.3% | 12.3% | 30.1% | -0.110 | 0.074 | tie |
| rebuffer ratio | 0.020 | 0.015 | 0.019 | 0.114 | 0.039 | 0.016 | 0.014 | 0.011 | 0.012 | 0.013 | 0.055 | 0.034 | 0.024 | 0.009 | 0.009 | 0.013 | -0.002 | 0.0058 | better |
| startup s | 4.758 | 1.656 | 4.758 | 1.656 | 2.535 | 1.656 | 2.313 | 1.664 | 1.664 | 1.664 | 1.733 | 1.733 | 1.733 | 1.656 | 1.656 | 1.716 | -0.650 | 2.5e-08 | better |
| switches | 6.137 | 11.425 | 10.082 | 24.671 | 2.658 | 3.726 | 6.671 | 8.781 | 8.685 | 8.466 | 9.260 | 8.945 | 8.767 | 9.233 | 9.712 | 5.110 | +2.110 | 0.00034 | worse |
| smoothness penalty | 0.320 | 0.956 | 0.901 | 1.657 | 0.130 | 0.058 | 0.301 | 0.473 | 0.447 | 0.428 | 0.496 | 0.461 | 0.478 | 0.584 | 0.642 | 0.258 | +0.173 | 0.0056 | worse |
| QoE part: utility (Mb/s) | 6.787 | 6.048 | 6.406 | 7.037 | 5.250 | 0.988 | 5.571 | 6.503 | 6.704 | 6.818 | 8.051 | 7.812 | 7.475 | 4.620 | 4.566 | 5.634 | +0.932 | 0.00082 | better |
| QoE part: stall penalty | 3.039 | 1.676 | 2.923 | 10.966 | 4.414 | 1.722 | 1.753 | 1.380 | 1.444 | 1.463 | 4.702 | 3.053 | 2.280 | 1.213 | 1.213 | 1.543 | -0.373 | 2.7e-06 | better |
| QoE part: smoothness penalty | 0.320 | 0.956 | 0.901 | 1.657 | 0.130 | 0.058 | 0.301 | 0.473 | 0.447 | 0.428 | 0.496 | 0.461 | 0.478 | 0.584 | 0.642 | 0.258 | +0.173 | 0.0056 | worse |
| P.1203 O35 audiovisual quality | 3.269 | 3.060 | 3.216 | 2.915 | 3.089 | 2.107 | 3.013 | 3.120 | 3.150 | 3.169 | 3.455 | 3.375 | 3.318 | 2.801 | 2.777 | 3.009 | +0.107 | 0.17 | tie |
| P.1203 O23 stalling quality | 4.206 | 4.275 | 4.203 | 3.212 | 4.061 | 4.260 | 4.274 | 4.383 | 4.373 | 4.350 | 3.472 | 3.891 | 4.132 | 4.437 | 4.437 | 4.305 | +0.109 | 5.4e-05 | better |
| stalls per minute | 0.302 | 0.256 | 0.310 | 2.011 | 0.566 | 0.285 | 0.260 | 0.168 | 0.172 | 0.189 | 1.336 | 0.670 | 0.385 | 0.134 | 0.134 | 0.247 | -0.092 | 0.012 | better |
| longest stall s | 5.860 | 3.028 | 5.615 | 9.404 | 4.720 | 2.745 | 3.003 | 2.524 | 2.700 | 2.716 | 5.516 | 4.619 | 3.971 | 2.229 | 2.229 | 2.725 | -0.479 | 6e-07 | better |
| p10 segment bitrate Mb/s | 3.629 | 2.216 | 3.263 | 3.660 | 4.415 | 0.315 | 2.362 | 3.845 | 4.067 | 4.270 | 6.715 | 6.281 | 5.858 | 1.630 | 1.653 | 3.077 | +1.484 | 0.0018 | better |
| lowest-rung share | 6.5% | 9.5% | 5.7% | 24.3% | 11.1% | 31.9% | 13.3% | 17.9% | 17.5% | 17.2% | 9.3% | 10.0% | 11.0% | 36.8% | 36.6% | 14.7% | +0.046 | 0.00013 | worse |
| mean switch size (rungs) | 1.053 | 1.486 | 1.235 | 2.707 | 1.727 | 0.795 | 1.363 | 1.583 | 1.606 | 1.646 | 2.200 | 2.157 | 1.957 | 1.139 | 1.149 | 1.688 | +0.220 | 0.14 | tie |
| oscillations | 1.507 | 5.123 | 4.644 | 19.945 | 0.123 | 0.288 | 1.014 | 2.644 | 2.712 | 2.452 | 3.233 | 2.849 | 2.849 | 3.205 | 3.562 | 0.589 | +1.630 | 1.5e-05 | worse |
| data downloaded MB | 166.442 | 148.317 | 157.111 | 172.579 | 128.749 | 24.234 | 136.627 | 159.482 | 164.401 | 167.196 | 197.447 | 191.593 | 183.317 | 113.300 | 111.970 | 138.179 | +22.855 | 0.00082 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.528 | 11.729 | 11.660 | 9.075 | 12.015 | 12.708 | 11.957 | 12.220 | 12.124 | 12.063 | 9.616 | 10.274 | 10.963 | 13.084 | 13.090 | 12.026 | +0.263 | 0.046 | better |
| decision time ms | 0.020 | 0.024 | 0.028 | 0.019 | 0.022 | 0.024 | 2.249 | 20.177 | 20.087 | 19.971 | 20.286 | 20.203 | 20.218 | 19.784 | 19.855 | 19.840 | +17.927 | 3.5e-12 | worse |

## Stall budget, one client's validation stream: r05

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0089 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 2.917 |
| all scenarios, one client | after_stall | 49 | 0.4286 | 0.030 | 0.5306 | 0 | 0.5606 | yes |  |
| all scenarios, one client | low_buffer | 14 | 0.2143 | 0.030 | 1.8571 | 0 | 1.8871 | yes |  |
| all scenarios, one client | volatile | 1036 | 0.0039 | 0.030 | 0.0251 | 0 | 0.0551 | yes |  |
| all scenarios, one client | low_level | 349 | 0.0000 | 0.030 | 0.0745 | 0 | 0.1045 | yes |  |
| all scenarios, one client | calm | 1910 | 0.0010 | 0.030 | 0.0136 | 0 | 0.0436 | yes |  |

## Stall budget, one client's validation stream: r02

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0089 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 3.428 |
| all scenarios, one client | after_stall | 49 | 0.4286 | 0.030 | 0.5306 | 0 | 0.5606 | yes |  |
| all scenarios, one client | low_buffer | 14 | 0.2143 | 0.030 | 1.8571 | 0 | 1.8871 | yes |  |
| all scenarios, one client | volatile | 1005 | 0.0040 | 0.030 | 0.0259 | 0 | 0.0559 | yes |  |
| all scenarios, one client | low_level | 350 | 0.0000 | 0.030 | 0.0743 | 0 | 0.1043 | yes |  |
| all scenarios, one client | calm | 1940 | 0.0010 | 0.030 | 0.0134 | 0 | 0.0434 | yes |  |

## Stall budget, one client's validation stream: x2_r05

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0083 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 2.749 |
| all scenarios, one client | after_stall | 43 | 0.4884 | 0.030 | 0.6047 | 0 | 0.6347 | yes |  |
| all scenarios, one client | low_buffer | 14 | 0.2143 | 0.030 | 1.8571 | 0 | 1.8871 | yes |  |
| all scenarios, one client | volatile | 1024 | 0.0029 | 0.030 | 0.0254 | 0 | 0.0554 | yes |  |
| all scenarios, one client | low_level | 350 | 0.0000 | 0.030 | 0.0743 | 0 | 0.1043 | yes |  |
| all scenarios, one client | calm | 1927 | 0.0005 | 0.030 | 0.0135 | 0 | 0.0435 | yes |  |

## Allocation and certification

```
{
 "r05": {
  "crc": {
   "lams": [
    -14.0,
    -10.0,
    -8.0,
    -6.0,
    -4.0,
    -2.0,
    0.0
   ],
   "mean_qoe": [
    2.519530867064909,
    4.411685528155209,
    4.59695251166094,
    4.633079571199477,
    4.649947700835577,
    4.649947700835577,
    4.649947700835577
   ],
   "risk": [
    0.011316259678379986,
    0.011316259678379988,
    0.011316259678379988,
    0.011316259678379988,
    0.011316259678379988,
    0.011316259678379988,
    0.011316259678379988
   ],
   "bound": [
    0.024676850763807285,
    0.02467685076380729,
    0.02467685076380729,
    0.02467685076380729,
    0.02467685076380729,
    0.02467685076380729,
    0.02467685076380729
   ],
   "chosen": 0.0,
   "feasible": true
  },
  "z0_cells": [
   14.0,
   14.0,
   14.0,
   14.0,
   14.0
  ]
 },
 "emp_r05": {
  "z0_cells": [
   0.0,
   0.0,
   0.0,
   0.0,
   0.0
  ]
 }
}
```
