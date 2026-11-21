# v2 development run v2_d2 (VALIDATION windows only)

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
| r05 | 14.286 | 9.600 | 0.813 | 4.632 |
| r02 | 14.339 | 9.811 | 0.973 | 4.797 |
| r10 | 14.099 | 9.093 | 0.464 | 4.254 |
| r00 | 14.409 | 9.969 | **1.098** | **4.926** |
| x2_r00 | **14.757** | 9.268 | -1.991 | 2.854 |
| x2_r02 | 14.757 | 10.353 | -0.104 | 4.329 |
| x2_r05 | 14.634 | **10.365** | 0.703 | 4.818 |
| x2_r10 | 14.529 | 9.906 | 0.883 | 4.787 |
| x05_r00 | 10.146 | 6.922 | -0.229 | 2.823 |
| x05_r05 | 10.772 | 6.695 | -0.410 | 2.706 |
| emp_r00 | 13.151 | 8.602 | 0.178 | 3.845 |
| emp_r05 | 13.252 | 8.376 | 0.254 | 3.837 |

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
| r05 | 14.208 | 14.345 | 13.781 | 13.300 | 0.108 | -1.182 | 5.705 | -1.285 | -4.609 | 0.149 |
| r02 | 14.371 | 14.314 | 13.944 | 13.629 | 0.108 | -1.177 | 6.111 | -1.270 | -4.596 | 0.157 |
| r10 | 13.814 | 14.314 | 13.577 | 12.474 | 0.090 | -1.194 | 4.803 | -1.296 | -4.626 | 0.149 |
| r00 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 |
| x2_r00 | 14.900 | 14.649 | 14.679 | 14.451 | -3.804 | -3.747 | 1.209 | -3.234 | -5.589 | -0.407 |
| x2_r02 | 14.900 | 14.649 | 14.679 | 14.434 | 0.026 | -3.433 | 4.260 | -1.534 | -4.392 | 0.483 |
| x2_r05 | 14.655 | 14.618 | 14.679 | 14.266 | 0.405 | -2.582 | 5.964 | -1.435 | -4.369 | 0.506 |
| x2_r10 | 14.573 | 14.496 | 14.271 | 13.655 | 0.224 | -1.562 | 5.845 | -1.108 | -4.467 | 0.318 |
| x05_r00 | 9.694 | 10.484 | 10.279 | 9.594 | -0.100 | -1.195 | 2.965 | -1.493 | -4.280 | -0.192 |
| x05_r05 | 10.102 | 11.275 | 10.463 | 9.149 | -0.098 | -1.188 | 2.480 | -1.489 | -4.284 | -0.188 |
| emp_r00 | 13.202 | 13.113 | 12.343 | 12.075 | -0.213 | -2.123 | 4.633 | -1.572 | -4.697 | 0.518 |
| emp_r05 | 13.447 | 13.106 | 12.292 | 11.832 | -0.496 | -1.554 | 4.393 | -1.221 | -4.762 | 0.361 |

r05: above the best competitor in 8/10 scenarios (not in: norway_3g:metro, norway_3g:car)
r02: above the best competitor in 8/10 scenarios (not in: norway_3g:metro, norway_3g:car)
r10: above the best competitor in 6/10 scenarios (not in: ireland_5g:static, ireland_5g:driving, norway_3g:metro, norway_3g:car)
r00: above the best competitor in 8/10 scenarios (not in: norway_3g:metro, norway_3g:car)
x2_r00: above the best competitor in 4/10 scenarios (not in: norway_3g:bus, norway_3g:train, ireland_5g:driving, norway_3g:ferry, norway_3g:metro, norway_3g:car)
x2_r02: above the best competitor in 8/10 scenarios (not in: norway_3g:train, ireland_5g:driving)
x2_r05: above the best competitor in 9/10 scenarios (not in: norway_3g:train)
x2_r10: above the best competitor in 9/10 scenarios (not in: norway_3g:car)
x05_r00: above the best competitor in 4/10 scenarios (not in: belgium_4g:car, belgium_4g:bus, belgium_4g:tram, ireland_5g:static, ireland_5g:driving, norway_3g:car)
x05_r05: above the best competitor in 4/10 scenarios (not in: belgium_4g:car, belgium_4g:bus, belgium_4g:tram, ireland_5g:static, ireland_5g:driving, norway_3g:car)
emp_r00: above the best competitor in 4/10 scenarios (not in: belgium_4g:bus, belgium_4g:tram, ireland_5g:static, norway_3g:train, ireland_5g:driving, norway_3g:metro)
emp_r05: above the best competitor in 4/10 scenarios (not in: belgium_4g:bus, belgium_4g:tram, ireland_5g:static, ireland_5g:driving, norway_3g:metro, norway_3g:car)

## r05 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.204 | [+0.834, +1.584] | 51/73 | 1.2e-07 | 1.1e-06 | BETTER |
| pooled | bola | +1.217 | [+0.882, +1.553] | 49/73 | 7.4e-09 | 7.5e-07 | BETTER |
| pooled | dashjs_dynamic | +2.050 | [+1.678, +2.407] | 64/73 | 1.7e-15 | 1.5e-10 | BETTER |
| pooled | bba0 | +10.218 | [+7.298, +13.430] | 62/73 | 4.4e-08 | 3.1e-09 | BETTER |
| pooled | hlsjs | +3.926 | [+2.220, +6.303] | 58/73 | 0.00085 | 2.6e-07 | BETTER |
| pooled | festive | +5.424 | [+4.067, +6.817] | 51/73 | 6.8e-10 | 2.7e-08 | BETTER |
| pooled | robustmpc | +1.115 | [+0.744, +1.453] | 56/73 | 1.6e-07 | 2.7e-08 | BETTER |
| easy | dashjs_throughput | +0.835 | [+0.135, +1.602] | 5/7 | 0.09 | 0.16 | tie |
| easy | bola | +2.299 | [+1.194, +3.457] | 7/7 | 0.013 | 0.018 | BETTER |
| easy | dashjs_dynamic | +2.131 | [+0.913, +3.418] | 7/7 | 0.026 | 0.018 | BETTER |
| easy | bba0 | +0.994 | [+0.267, +1.815] | 6/7 | 0.064 | 0.034 | tie |
| easy | hlsjs | +2.107 | [+0.596, +3.928] | 6/7 | 0.08 | 0.081 | tie |
| easy | festive | +14.100 | [+13.665, +14.515] | 7/7 | 8.7e-09 | 0.018 | BETTER |
| easy | robustmpc | +1.370 | [+0.939, +1.805] | 7/7 | 0.0021 | 0.018 | BETTER |
| medium | dashjs_throughput | +1.093 | [+0.522, +1.676] | 15/21 | 0.0027 | 0.0024 | BETTER |
| medium | bola | +2.025 | [+1.490, +2.533] | 18/21 | 1.1e-06 | 2.5e-05 | BETTER |
| medium | dashjs_dynamic | +2.669 | [+2.167, +3.138] | 21/21 | 8.7e-09 | 2.7e-06 | BETTER |
| medium | bba0 | +5.316 | [+2.447, +8.456] | 20/21 | 0.0043 | 4.9e-06 | BETTER |
| medium | hlsjs | +2.990 | [+1.257, +4.937] | 16/21 | 0.007 | 0.0099 | BETTER |
| medium | festive | +9.362 | [+6.829, +11.704] | 19/21 | 1.1e-06 | 9.5e-06 | BETTER |
| medium | robustmpc | +1.715 | [+1.211, +2.252] | 20/21 | 8.9e-06 | 6.2e-06 | BETTER |
| hard | dashjs_throughput | +1.313 | [+0.795, +1.853] | 31/45 | 4.3e-05 | 8e-05 | BETTER |
| hard | bola | +0.672 | [+0.320, +1.047] | 24/45 | 0.0016 | 0.025 | BETTER |
| hard | dashjs_dynamic | +1.748 | [+1.269, +2.240] | 36/45 | 5.1e-08 | 1.2e-07 | BETTER |
| hard | bba0 | +13.940 | [+9.730, +18.432] | 36/45 | 6.2e-07 | 1.9e-07 | BETTER |
| hard | hlsjs | +4.646 | [+2.090, +8.482] | 36/45 | 0.0099 | 5.3e-06 | BETTER |
| hard | festive | +2.237 | [+1.239, +3.333] | 25/45 | 0.0003 | 0.00097 | BETTER |
| hard | robustmpc | +0.795 | [+0.273, +1.256] | 29/45 | 0.0044 | 0.00043 | BETTER |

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
| r05 | 4.632 | 0.909 | -1.652 | -7.594 |
| r02 | 4.797 | 0.980 | -1.650 | -7.482 |
| r10 | 4.254 | 0.780 | -1.658 | -7.670 |
| r00 | 4.926 | 0.980 | -1.746 | -7.537 |
| x2_r00 | 2.854 | -0.335 | -10.049 | -14.740 |
| x2_r02 | 4.329 | 0.781 | -4.615 | -11.039 |
| x2_r05 | 4.818 | 0.785 | -2.731 | -8.965 |
| x2_r10 | 4.787 | 0.969 | -2.581 | -7.974 |
| x05_r00 | 2.823 | 0.037 | -1.364 | -7.177 |
| x05_r05 | 2.706 | 0.055 | -1.368 | -7.177 |
| emp_r00 | 3.845 | 1.049 | -2.744 | -8.253 |
| emp_r05 | 3.837 | 1.008 | -1.869 | -7.894 |

r05 CVaR10 minus each competitor's: dashjs_throughput +3.213, bola +1.279, dashjs_dynamic +2.951, bba0 +36.732, hlsjs +16.449, festive +1.860, robustmpc +0.876

## Every benchmark metric, pooled (mean per session; last columns: r05 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | r05 | r02 | r10 | r00 | x2_r00 | x2_r02 | x2_r05 | x2_r10 | x05_r00 | x05_r05 | emp_r00 | emp_r05 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 3.428 | 3.415 | 2.583 | -5.585 | 0.706 | -0.792 | 3.517 | 4.632 | 4.797 | 4.254 | 4.926 | 2.854 | 4.329 | 4.818 | 4.787 | 2.823 | 2.706 | 3.845 | 3.837 | +1.115 | 3e-08 | better |
| QoE mu 4.3 | 5.651 | 4.641 | 4.720 | 2.433 | 3.934 | 0.467 | 4.799 | 5.641 | 5.853 | 5.261 | 5.996 | 6.292 | 6.532 | 6.385 | 6.054 | 3.710 | 3.593 | 5.029 | 4.921 | +0.842 | 8e-06 | better |
| QoE mu 50 | -3.029 | -0.147 | -3.629 | -28.887 | -8.673 | -4.452 | -0.208 | 1.700 | 1.730 | 1.327 | 1.816 | -7.137 | -2.072 | 0.266 | 1.106 | 0.244 | 0.127 | 0.406 | 0.685 | +1.909 | 1.8e-08 | better |
| log QoE | 2.051 | 1.992 | 1.967 | -0.241 | 1.514 | 0.697 | 1.931 | 1.957 | 1.985 | 1.893 | 2.011 | 1.903 | 2.110 | 2.152 | 2.109 | 1.442 | 1.422 | 1.970 | 1.934 | +0.026 | 0.54 | tie |
| HD QoE | 8.349 | 7.792 | 7.834 | 2.187 | 6.302 | 1.638 | 7.613 | 8.252 | 8.390 | 7.972 | 8.513 | 8.526 | 9.041 | 9.032 | 8.753 | 6.475 | 6.338 | 7.763 | 7.712 | +0.638 | 0.00036 | better |
| P.1203 O46 MOS | 2.950 | 2.824 | 2.910 | 2.698 | 2.716 | 1.971 | 2.785 | 2.894 | 2.910 | 2.866 | 2.915 | 2.774 | 2.884 | 2.932 | 2.930 | 2.650 | 2.626 | 2.797 | 2.785 | +0.109 | 0.00035 | better |
| bitrate Mb/s | 6.787 | 6.048 | 6.406 | 7.037 | 5.250 | 0.988 | 5.571 | 6.491 | 6.684 | 6.168 | 6.818 | 8.051 | 7.802 | 7.432 | 7.024 | 4.620 | 4.561 | 5.721 | 5.584 | +0.920 | 0.0012 | better |
| bandwidth utilization | 0.479 | 0.447 | 0.468 | 0.777 | 0.379 | 0.269 | 0.398 | 0.362 | 0.375 | 0.346 | 0.385 | 0.663 | 0.596 | 0.523 | 0.462 | 0.210 | 0.211 | 0.402 | 0.377 | -0.036 | 0.083 | tie |
| HD share (>= 3 Mb/s) | 50.3% | 47.0% | 50.0% | 68.3% | 44.3% | 8.4% | 44.5% | 46.4% | 47.1% | 46.0% | 47.6% | 58.1% | 55.5% | 52.9% | 50.0% | 40.1% | 39.7% | 44.6% | 44.1% | +0.020 | 0.5 | tie |
| rebuffer s | 4.548 | 3.478 | 4.194 | 31.926 | 10.982 | 3.619 | 3.056 | 2.562 | 2.757 | 2.555 | 2.818 | 12.666 | 7.493 | 4.827 | 3.572 | 2.060 | 2.060 | 3.240 | 2.825 | -0.494 | 0.0056 | better |
| stall events | 0.986 | 0.836 | 1.014 | 6.575 | 1.849 | 0.932 | 0.849 | 0.548 | 0.562 | 0.534 | 0.616 | 4.370 | 2.178 | 1.151 | 0.904 | 0.438 | 0.438 | 0.877 | 0.781 | -0.301 | 0.0088 | better |
| sessions with a stall | 32.9% | 35.6% | 32.9% | 60.3% | 32.9% | 28.8% | 32.9% | 21.9% | 23.3% | 20.5% | 26.0% | 65.8% | 60.3% | 42.5% | 34.2% | 12.3% | 12.3% | 34.2% | 28.8% | -0.110 | 0.074 | tie |
| rebuffer ratio | 0.020 | 0.015 | 0.019 | 0.114 | 0.039 | 0.016 | 0.014 | 0.011 | 0.012 | 0.011 | 0.013 | 0.055 | 0.033 | 0.022 | 0.016 | 0.009 | 0.009 | 0.015 | 0.013 | -0.002 | 0.0058 | better |
| startup s | 4.758 | 1.656 | 4.758 | 1.656 | 2.535 | 1.656 | 2.313 | 1.664 | 1.664 | 1.664 | 1.664 | 1.733 | 1.733 | 1.733 | 1.733 | 1.656 | 1.656 | 1.716 | 1.716 | -0.650 | 2.5e-08 | better |
| switches | 6.137 | 11.425 | 10.082 | 24.671 | 2.658 | 3.726 | 6.671 | 8.877 | 8.644 | 9.288 | 8.466 | 9.260 | 8.945 | 8.699 | 8.685 | 9.233 | 9.685 | 5.466 | 5.260 | +2.205 | 0.00019 | worse |
| smoothness penalty | 0.320 | 0.956 | 0.901 | 1.657 | 0.130 | 0.058 | 0.301 | 0.479 | 0.444 | 0.536 | 0.428 | 0.496 | 0.461 | 0.472 | 0.505 | 0.584 | 0.642 | 0.257 | 0.265 | +0.179 | 0.0035 | worse |
| QoE part: utility (Mb/s) | 6.787 | 6.048 | 6.406 | 7.037 | 5.250 | 0.988 | 5.571 | 6.491 | 6.684 | 6.168 | 6.818 | 8.051 | 7.802 | 7.432 | 7.024 | 4.620 | 4.561 | 5.721 | 5.584 | +0.920 | 0.0012 | better |
| QoE part: stall penalty | 3.039 | 1.676 | 2.923 | 10.966 | 4.414 | 1.722 | 1.753 | 1.380 | 1.444 | 1.378 | 1.463 | 4.702 | 3.012 | 2.142 | 1.732 | 1.213 | 1.213 | 1.619 | 1.483 | -0.373 | 2.7e-06 | better |
| QoE part: smoothness penalty | 0.320 | 0.956 | 0.901 | 1.657 | 0.130 | 0.058 | 0.301 | 0.479 | 0.444 | 0.536 | 0.428 | 0.496 | 0.461 | 0.472 | 0.505 | 0.584 | 0.642 | 0.257 | 0.265 | +0.179 | 0.0035 | worse |
| P.1203 O35 audiovisual quality | 3.269 | 3.060 | 3.216 | 2.915 | 3.089 | 2.107 | 3.013 | 3.121 | 3.148 | 3.084 | 3.169 | 3.455 | 3.371 | 3.301 | 3.231 | 2.801 | 2.776 | 3.028 | 3.005 | +0.108 | 0.17 | tie |
| P.1203 O23 stalling quality | 4.206 | 4.275 | 4.203 | 3.212 | 4.061 | 4.260 | 4.274 | 4.383 | 4.373 | 4.390 | 4.350 | 3.472 | 3.899 | 4.171 | 4.266 | 4.437 | 4.437 | 4.271 | 4.318 | +0.109 | 5.4e-05 | better |
| stalls per minute | 0.302 | 0.256 | 0.310 | 2.011 | 0.566 | 0.285 | 0.260 | 0.168 | 0.172 | 0.163 | 0.189 | 1.336 | 0.666 | 0.352 | 0.276 | 0.134 | 0.134 | 0.268 | 0.239 | -0.092 | 0.012 | better |
| longest stall s | 5.860 | 3.028 | 5.615 | 9.404 | 4.720 | 2.745 | 3.003 | 2.524 | 2.700 | 2.524 | 2.716 | 5.516 | 4.535 | 3.824 | 3.097 | 2.229 | 2.229 | 2.873 | 2.668 | -0.479 | 6e-07 | better |
| p10 segment bitrate Mb/s | 3.629 | 2.216 | 3.263 | 3.660 | 4.415 | 0.315 | 2.362 | 3.848 | 4.026 | 3.441 | 4.270 | 6.715 | 6.275 | 5.808 | 4.582 | 1.630 | 1.653 | 3.052 | 3.051 | +1.486 | 0.0013 | better |
| lowest-rung share | 6.5% | 9.5% | 5.7% | 24.3% | 11.1% | 31.9% | 13.3% | 18.0% | 17.5% | 19.3% | 17.2% | 9.3% | 10.2% | 11.4% | 13.4% | 36.8% | 36.6% | 13.4% | 15.8% | +0.047 | 0.00018 | worse |
| mean switch size (rungs) | 1.053 | 1.486 | 1.235 | 2.707 | 1.727 | 0.795 | 1.363 | 1.578 | 1.605 | 1.489 | 1.646 | 2.200 | 2.142 | 1.925 | 1.764 | 1.139 | 1.149 | 1.647 | 1.668 | +0.215 | 0.18 | tie |
| oscillations | 1.507 | 5.123 | 4.644 | 19.945 | 0.123 | 0.288 | 1.014 | 2.685 | 2.671 | 2.945 | 2.452 | 3.233 | 2.822 | 2.822 | 2.849 | 3.205 | 3.548 | 0.726 | 0.726 | +1.671 | 1.4e-05 | worse |
| data downloaded MB | 166.442 | 148.317 | 157.111 | 172.579 | 128.749 | 24.234 | 136.627 | 159.194 | 163.930 | 151.259 | 167.196 | 197.447 | 191.350 | 182.270 | 172.252 | 113.300 | 111.858 | 140.304 | 136.954 | +22.567 | 0.0012 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.528 | 11.729 | 11.660 | 9.075 | 12.015 | 12.708 | 11.957 | 12.224 | 12.130 | 12.348 | 12.063 | 9.616 | 10.332 | 11.023 | 11.511 | 13.084 | 13.091 | 11.879 | 12.042 | +0.267 | 0.045 | better |
| decision time ms | 0.019 | 0.024 | 0.026 | 0.018 | 0.021 | 0.024 | 2.209 | 20.034 | 19.948 | 19.942 | 19.866 | 20.057 | 20.132 | 20.032 | 19.987 | 19.623 | 19.768 | 19.657 | 19.783 | +17.825 | 3.5e-12 | worse |

## Stall budget, one client's validation stream: r05

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0083 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 2.538 |
| all scenarios, one client | after_stall | 43 | 0.4884 | 0.030 | 0.6047 | 0 | 0.6347 | yes |  |
| all scenarios, one client | low_buffer | 13 | 0.2308 | 0.030 | 2.0000 | 0 | 2.0300 | yes |  |
| all scenarios, one client | volatile | 1054 | 0.0028 | 0.030 | 0.0247 | 0 | 0.0547 | yes |  |
| all scenarios, one client | low_level | 349 | 0.0000 | 0.030 | 0.0745 | 0 | 0.1045 | yes |  |
| all scenarios, one client | calm | 1899 | 0.0005 | 0.030 | 0.0137 | 0 | 0.0437 | yes |  |

## Stall budget, one client's validation stream: r00

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0128 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.926 |
| all scenarios, one client | after_stall | 82 | 0.2683 | 0.030 | 0.3171 | 0 | 0.3471 | yes |  |
| all scenarios, one client | low_buffer | 20 | 0.1500 | 0.030 | 1.3000 | 0 | 1.3300 | yes |  |
| all scenarios, one client | volatile | 875 | 0.0091 | 0.030 | 0.0297 | 0 | 0.0597 | yes |  |
| all scenarios, one client | low_level | 341 | 0.0059 | 0.030 | 0.0762 | 0 | 0.1062 | yes |  |
| all scenarios, one client | calm | 2040 | 0.0039 | 0.030 | 0.0127 | 0 | 0.0427 | yes |  |

## Stall budget, one client's validation stream: x2_r05

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0083 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 2.385 |
| all scenarios, one client | after_stall | 43 | 0.4884 | 0.030 | 0.6047 | 0 | 0.6347 | yes |  |
| all scenarios, one client | low_buffer | 13 | 0.2308 | 0.030 | 2.0000 | 0 | 2.0300 | yes |  |
| all scenarios, one client | volatile | 987 | 0.0030 | 0.030 | 0.0263 | 0 | 0.0563 | yes |  |
| all scenarios, one client | low_level | 349 | 0.0000 | 0.030 | 0.0745 | 0 | 0.1045 | yes |  |
| all scenarios, one client | calm | 1966 | 0.0005 | 0.030 | 0.0132 | 0 | 0.0432 | yes |  |

## Stall budget, one client's validation stream: x2_r00

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0319 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.380 |
| all scenarios, one client | after_stall | 233 | 0.1674 | 0.030 | 0.1116 | 7 | 0.1716 | yes |  |
| all scenarios, one client | low_buffer | 101 | 0.1683 | 0.030 | 0.2574 | 0 | 0.2874 | yes |  |
| all scenarios, one client | volatile | 770 | 0.0104 | 0.030 | 0.0338 | 0 | 0.0638 | yes |  |
| all scenarios, one client | low_level | 327 | 0.0245 | 0.030 | 0.0795 | 0 | 0.1095 | yes |  |
| all scenarios, one client | calm | 1927 | 0.0182 | 0.030 | 0.0135 | 0 | 0.0435 | yes |  |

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
    2.507761227702314,
    4.372015413534019,
    4.585071046746208,
    4.615467046737638,
    4.632335176373737,
    4.632335176373737,
    4.632335176373737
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
 "emp_r00": {
  "z0_cells": [
   0.0,
   0.0,
   0.0,
   0.0,
   0.0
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
