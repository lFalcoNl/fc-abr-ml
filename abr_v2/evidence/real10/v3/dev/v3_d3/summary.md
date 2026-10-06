# v3 development run v3_d3

Sessions: 289 (easy 11, medium 184, hard 94), 14 scenarios. Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean session QoE (bold = best)

| controller | easy | medium | hard | pooled |
|---|---|---|---|---|
| dashjs_throughput | 13.541 | 2.562 | -0.635 | 1.940 |
| bola | 12.413 | 2.844 | 0.071 | 2.306 |
| dashjs_dynamic | 12.487 | 1.950 | -0.986 | 1.396 |
| bba0 | 13.570 | -16.149 | -13.398 | -14.123 |
| hlsjs | 12.875 | 1.455 | -2.912 | 0.469 |
| festive | 0.145 | -0.879 | -1.625 | -1.082 |
| robustmpc | 12.898 | 2.922 | -0.093 | 2.321 |
| base | 14.555 | 3.743 | 1.116 | 3.300 |
| g08 | 14.657 | 3.785 | 1.166 | 3.347 |
| g07 | 14.665 | 3.827 | **1.198** | **3.384** |
| g06 | 14.667 | **3.835** | 0.982 | 3.320 |
| h4 | 14.597 | 3.771 | 1.091 | 3.312 |
| h3 | 14.658 | 3.801 | 1.090 | 3.332 |
| rec15 | **14.674** | 3.736 | 0.831 | 3.208 |
| rec5 | 14.668 | 3.776 | 0.921 | 3.262 |
| rec3 | 14.645 | 3.787 | 1.010 | 3.297 |
| g07_tw1 | 14.658 | 3.817 | 1.118 | 3.352 |

## Mean QoE per scenario

| controller | belgium_4g:car (easy, n=6) | belgium_4g:bus (easy, n=5) | belgium_4g:tram (medium, n=6) | ireland_5g:static (medium, n=41) | norway_3g:bus (medium, n=11) | norway_3g:train (hard, n=19) | ireland_5g:driving (hard, n=37) | norway_3g:ferry (hard, n=21) | norway_3g:metro (hard, n=14) | norway_3g:car (hard, n=3) | belgium_4g:bicycle (medium, n=4) | belgium_4g:foot (medium, n=9) | belgium_4g:train (medium, n=6) | norway_3g:tram (medium, n=107) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 13.386 | 13.728 | 10.777 | 11.180 | -1.529 | -3.001 | 5.134 | -4.054 | -7.366 | -1.441 | 10.464 | 11.909 | 7.293 | -2.127 |
| bola | 12.156 | 12.722 | 9.547 | 9.722 | 0.071 | -1.670 | 4.630 | -2.418 | -5.991 | 0.588 | 10.224 | 11.171 | 5.642 | -1.015 |
| dashjs_dynamic | 12.150 | 12.892 | 9.301 | 9.363 | -1.536 | -2.873 | 4.175 | -4.054 | -7.367 | -1.441 | 9.649 | 10.883 | 4.493 | -2.127 |
| bba0 | 13.240 | 13.966 | 10.857 | 10.774 | -11.291 | -25.385 | 5.205 | -21.737 | -34.421 | -10.438 | 11.309 | 12.498 | 7.680 | -33.252 |
| hlsjs | 12.701 | 13.084 | 7.254 | 9.827 | -2.308 | -4.075 | 0.954 | -5.837 | -7.731 | -0.277 | 8.370 | 9.971 | 5.555 | -2.896 |
| festive | 0.112 | 0.184 | 0.232 | -0.746 | 0.045 | -2.279 | 0.845 | -2.512 | -6.392 | 0.525 | 0.319 | 0.220 | 0.097 | -1.278 |
| robustmpc | 12.940 | 12.847 | 9.622 | 10.525 | -0.346 | -1.716 | 4.552 | -2.654 | -6.470 | 0.579 | 10.140 | 11.391 | 5.906 | -1.181 |
| base | 14.575 | 14.531 | 11.893 | 12.223 | 0.335 | -1.044 | 6.673 | -1.820 | -6.031 | 0.157 | 11.664 | 12.770 | 8.985 | -0.962 |
| g08 | 14.722 | 14.579 | 12.212 | 12.240 | 0.447 | -0.997 | 6.720 | -1.740 | -6.017 | 0.242 | 12.014 | 12.677 | 9.196 | -0.942 |
| g07 | 14.740 | 14.575 | 12.252 | 12.308 | 0.514 | -1.174 | 6.868 | -1.716 | -6.002 | 0.274 | 11.901 | 12.716 | 9.612 | -0.929 |
| g06 | 14.724 | 14.600 | 12.232 | 12.275 | 0.568 | -1.338 | 6.362 | -1.677 | -5.964 | 0.363 | 11.929 | 12.746 | 9.614 | -0.910 |
| h4 | 14.615 | 14.575 | 12.080 | 12.226 | 0.373 | -1.154 | 6.581 | -1.728 | -5.946 | 0.174 | 11.652 | 12.961 | 9.153 | -0.954 |
| h3 | 14.729 | 14.573 | 12.279 | 12.223 | 0.484 | -1.237 | 6.637 | -1.736 | -5.996 | 0.266 | 11.891 | 12.799 | 9.273 | -0.927 |
| rec15 | 14.737 | 14.600 | 12.196 | 12.251 | 0.433 | -2.069 | 6.615 | -2.241 | -5.881 | 0.699 | 12.002 | 12.760 | 9.659 | -1.061 |
| rec5 | 14.740 | 14.581 | 12.095 | 12.250 | 0.578 | -1.932 | 6.682 | -2.074 | -5.881 | 0.657 | 12.002 | 12.667 | 9.486 | -0.984 |
| rec3 | 14.720 | 14.556 | 12.142 | 12.212 | 0.527 | -2.095 | 6.884 | -1.849 | -5.936 | 0.666 | 11.879 | 12.803 | 9.292 | -0.943 |
| g07_tw1 | 14.727 | 14.575 | 12.193 | 12.286 | 0.483 | -1.106 | 6.642 | -1.741 | -5.994 | 0.285 | 12.065 | 12.704 | 9.458 | -0.927 |

base: above the best competitor in 12/14 scenarios (not in: norway_3g:metro, norway_3g:car)
g08: above the best competitor in 12/14 scenarios (not in: norway_3g:metro, norway_3g:car)
g07: above the best competitor in 12/14 scenarios (not in: norway_3g:metro, norway_3g:car)
g06: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
h4: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
h3: above the best competitor in 12/14 scenarios (not in: norway_3g:metro, norway_3g:car)
rec15: above the best competitor in 12/14 scenarios (not in: norway_3g:train, norway_3g:tram)
rec5: above the best competitor in 13/14 scenarios (not in: norway_3g:train)
rec3: above the best competitor in 13/14 scenarios (not in: norway_3g:train)
g07_tw1: above the best competitor in 12/14 scenarios (not in: norway_3g:metro, norway_3g:car)

## base minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.360 | [+1.186, +1.542] | 243/289 | 3.2e-37 | 3.2e-39 | BETTER |
| pooled | bola | +0.994 | [+0.805, +1.184] | 152/289 | 4.5e-21 | 6.9e-12 | BETTER |
| pooled | dashjs_dynamic | +1.904 | [+1.696, +2.122] | 261/289 | 9.7e-47 | 6.4e-44 | BETTER |
| pooled | bba0 | +17.423 | [+15.503, +19.366] | 272/289 | 1.7e-47 | 2.2e-44 | BETTER |
| pooled | hlsjs | +2.831 | [+2.205, +3.574] | 232/289 | 4e-14 | 2.6e-31 | BETTER |
| pooled | festive | +4.382 | [+3.708, +5.065] | 172/289 | 6.4e-29 | 1.1e-18 | BETTER |
| pooled | robustmpc | +0.979 | [+0.791, +1.166] | 194/289 | 4.4e-21 | 1e-23 | BETTER |
| easy | dashjs_throughput | +1.013 | [+0.504, +1.549] | 9/11 | 0.0048 | 0.0068 | BETTER |
| easy | bola | +2.141 | [+1.377, +3.019] | 11/11 | 0.00079 | 0.001 | BETTER |
| easy | dashjs_dynamic | +2.068 | [+1.264, +2.997] | 11/11 | 0.0014 | 0.001 | BETTER |
| easy | bba0 | +0.985 | [+0.491, +1.605] | 11/11 | 0.0078 | 0.001 | BETTER |
| easy | hlsjs | +1.680 | [+0.477, +3.038] | 11/11 | 0.032 | 0.001 | BETTER |
| easy | festive | +14.410 | [+14.119, +14.641] | 11/11 | 4.6e-16 | 0.001 | BETTER |
| easy | robustmpc | +1.657 | [+1.255, +2.048] | 11/11 | 1.9e-05 | 0.001 | BETTER |
| medium | dashjs_throughput | +1.181 | [+0.973, +1.408] | 150/184 | 5.2e-20 | 3.7e-23 | BETTER |
| medium | bola | +0.899 | [+0.689, +1.116] | 94/184 | 1.5e-13 | 2.7e-07 | BETTER |
| medium | dashjs_dynamic | +1.793 | [+1.541, +2.069] | 166/184 | 1.7e-27 | 2.7e-28 | BETTER |
| medium | bba0 | +19.892 | [+17.440, +22.283] | 178/184 | 2e-36 | 4.7e-30 | BETTER |
| medium | hlsjs | +2.288 | [+1.708, +2.922] | 140/184 | 6.2e-12 | 8.5e-18 | BETTER |
| medium | festive | +4.622 | [+3.749, +5.508] | 105/184 | 5.3e-19 | 8.5e-11 | BETTER |
| medium | robustmpc | +0.821 | [+0.608, +1.039] | 117/184 | 3.4e-12 | 6.9e-14 | BETTER |
| hard | dashjs_throughput | +1.750 | [+1.452, +2.077] | 84/94 | 4.7e-18 | 9.2e-16 | BETTER |
| hard | bola | +1.045 | [+0.691, +1.423] | 47/94 | 3.5e-07 | 0.00059 | BETTER |
| hard | dashjs_dynamic | +2.102 | [+1.753, +2.472] | 84/94 | 1.3e-18 | 1.2e-15 | BETTER |
| hard | bba0 | +14.514 | [+11.518, +17.728] | 83/94 | 5.3e-14 | 8.8e-15 | BETTER |
| hard | hlsjs | +4.028 | [+2.555, +5.993] | 81/94 | 1.9e-05 | 6.1e-13 | BETTER |
| hard | festive | +2.740 | [+1.957, +3.575] | 56/94 | 4.6e-09 | 6.5e-07 | BETTER |
| hard | robustmpc | +1.209 | [+0.839, +1.581] | 66/94 | 1.3e-08 | 4.7e-09 | BETTER |

Significantly better than every competitor: pooled: YES, easy: YES, medium: YES, hard: YES

## Session QoE distribution (pooled): the worst sessions matter

| controller | mean | median | p10 | CVaR10 (mean of worst 10%) |
|---|---|---|---|---|
| dashjs_throughput | 1.940 | -0.979 | -4.451 | -10.307 |
| bola | 2.306 | 0.202 | -2.854 | -8.608 |
| dashjs_dynamic | 1.396 | -0.929 | -4.451 | -10.567 |
| bba0 | -14.123 | -17.068 | -40.825 | -52.224 |
| hlsjs | 0.469 | -0.553 | -8.027 | -17.608 |
| festive | -1.082 | 0.030 | -3.340 | -9.543 |
| robustmpc | 2.321 | -0.037 | -2.533 | -8.182 |
| base | 3.300 | -0.043 | -1.857 | -7.201 |
| g08 | 3.347 | -0.008 | -1.921 | -7.436 |
| g07 | 3.384 | 0.016 | -1.923 | -7.381 |
| g06 | 3.320 | 0.033 | -2.168 | -7.853 |
| h4 | 3.312 | -0.025 | -1.959 | -7.242 |
| h3 | 3.332 | 0.024 | -1.960 | -7.423 |
| rec15 | 3.208 | 0.155 | -3.083 | -8.878 |
| rec5 | 3.262 | 0.178 | -2.750 | -8.608 |
| rec3 | 3.297 | 0.176 | -2.309 | -8.384 |
| g07_tw1 | 3.352 | 0.024 | -1.895 | -7.479 |

base CVaR10 minus each competitor's: dashjs_throughput +3.107, bola +1.407, dashjs_dynamic +3.367, bba0 +45.023, hlsjs +10.407, festive +2.342, robustmpc +0.981

## Every benchmark metric, pooled (mean per session; last columns: base vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | base | g08 | g07 | g06 | h4 | h3 | rec15 | rec5 | rec3 | g07_tw1 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.300 | 3.347 | 3.384 | 3.320 | 3.312 | 3.332 | 3.208 | 3.262 | 3.297 | 3.352 | +0.979 | 2e-23 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.455 | 4.583 | 4.660 | 4.676 | 4.492 | 4.552 | 4.766 | 4.766 | 4.742 | 4.623 | +0.789 | 4.5e-09 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.057 | -0.243 | -0.325 | -0.622 | -0.120 | -0.214 | -1.320 | -1.109 | -0.899 | -0.342 | +1.531 | 7.1e-25 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.450 | 1.490 | 1.512 | 1.529 | 1.468 | 1.514 | 1.638 | 1.640 | 1.636 | 1.509 | -0.065 | 0.00057 | worse |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.348 | 6.466 | 6.523 | 6.538 | 6.392 | 6.469 | 6.772 | 6.773 | 6.763 | 6.500 | +0.535 | 8.6e-07 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.634 | 2.632 | 2.639 | 2.630 | 2.637 | 2.648 | 2.664 | 2.668 | 2.669 | 2.634 | +0.102 | 1.4e-09 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.206 | 5.364 | 5.445 | 5.503 | 5.261 | 5.344 | 5.740 | 5.711 | 5.653 | 5.411 | +0.824 | 0.0078 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.389 | 0.417 | 0.435 | 0.458 | 0.397 | 0.426 | 0.613 | 0.601 | 0.591 | 0.429 | -0.077 | 1.9e-12 | worse |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 35.1% | 35.9% | 36.2% | 36.5% | 35.4% | 35.9% | 39.4% | 39.1% | 38.9% | 36.0% | +0.019 | 0.0098 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 2.847 | 3.179 | 3.342 | 3.670 | 2.949 | 3.110 | 4.483 | 4.261 | 4.027 | 3.325 | -0.125 | 0.0015 | better |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.519 | 0.609 | 0.664 | 0.768 | 0.561 | 0.578 | 1.010 | 0.913 | 0.844 | 0.657 | -0.149 | 0.0087 | better |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 21.5% | 24.9% | 25.6% | 26.6% | 22.5% | 23.5% | 41.5% | 36.0% | 36.3% | 25.6% | -0.083 | 0.0026 | better |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.012 | 0.014 | 0.015 | 0.016 | 0.013 | 0.013 | 0.020 | 0.019 | 0.018 | 0.015 | -0.001 | 0.0017 | better |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.990 | 1.995 | 2.003 | 2.010 | 1.996 | 2.001 | 2.043 | 2.039 | 2.021 | 1.999 | -0.670 | 5.6e-30 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 7.744 | 7.855 | 8.087 | 8.484 | 7.522 | 8.194 | 11.830 | 11.609 | 11.651 | 7.536 | +1.567 | 3.3e-09 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.327 | 0.327 | 0.316 | 0.328 | 0.335 | 0.343 | 0.402 | 0.391 | 0.380 | 0.321 | +0.104 | 0.00024 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.206 | 5.364 | 5.445 | 5.503 | 5.261 | 5.344 | 5.740 | 5.711 | 5.653 | 5.411 | +0.824 | 0.0078 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.580 | 1.689 | 1.745 | 1.855 | 1.615 | 1.669 | 2.131 | 2.057 | 1.975 | 1.738 | -0.260 | 7.8e-19 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.327 | 0.327 | 0.316 | 0.328 | 0.335 | 0.343 | 0.402 | 0.391 | 0.380 | 0.321 | +0.104 | 0.00024 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.859 | 2.879 | 2.901 | 2.908 | 2.868 | 2.892 | 2.978 | 2.968 | 2.962 | 2.892 | +0.126 | 0.0062 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.375 | 4.341 | 4.327 | 4.299 | 4.362 | 4.354 | 4.198 | 4.236 | 4.252 | 4.328 | +0.055 | 2.5e-11 | better |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.159 | 0.186 | 0.203 | 0.235 | 0.171 | 0.177 | 0.309 | 0.279 | 0.258 | 0.201 | -0.046 | 0.0084 | better |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.383 | 3.595 | 3.669 | 3.789 | 3.469 | 3.541 | 4.224 | 4.126 | 3.944 | 3.675 | -0.450 | 1.3e-18 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.641 | 3.975 | 4.065 | 4.018 | 3.743 | 3.873 | 4.302 | 4.270 | 4.152 | 4.022 | +1.737 | 1e-09 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 28.2% | 26.1% | 25.0% | 23.3% | 27.3% | 23.5% | 19.3% | 19.5% | 19.9% | 25.5% | +0.096 | 9.1e-23 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.575 | 1.680 | 1.729 | 1.762 | 1.586 | 1.634 | 1.857 | 1.839 | 1.800 | 1.709 | +0.303 | 0.00078 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 2.779 | 2.872 | 2.945 | 3.121 | 2.571 | 2.983 | 5.526 | 5.336 | 5.266 | 2.578 | +1.668 | 7.8e-22 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 127.683 | 131.542 | 133.537 | 134.959 | 129.027 | 131.060 | 140.779 | 140.049 | 138.626 | 132.714 | +20.205 | 0.0076 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 12.119 | 11.947 | 11.851 | 11.721 | 12.070 | 11.919 | 10.710 | 10.853 | 10.979 | 11.883 | +0.434 | 1.9e-10 | better |
| decision time ms | 0.020 | 0.025 | 0.028 | 0.019 | 0.022 | 0.025 | 1.979 | 20.339 | 20.341 | 20.294 | 20.313 | 9.714 | 6.168 | 21.977 | 20.964 | 20.834 | 20.291 | +18.360 | 1.2e-47 | worse |

## Mean QoE per part of the development pool

| controller | v1_val (n=73) | external (n=126) | v1_test (n=90) |
|---|---|---|---|
| dashjs_throughput | 3.428 | -0.276 | 3.836 |
| bola | 3.415 | 0.529 | 3.896 |
| dashjs_dynamic | 2.583 | -0.508 | 3.099 |
| bba0 | -5.585 | -26.620 | -3.553 |
| hlsjs | 0.706 | -1.217 | 2.637 |
| festive | -0.792 | -1.055 | -1.356 |
| robustmpc | 3.517 | 0.414 | 4.020 |
| base | 5.028 | 0.893 | 5.268 |
| g08 | 5.123 | 0.925 | 5.299 |
| g07 | 5.068 | 0.954 | 5.419 |
| g06 | 5.004 | 0.974 | 5.237 |
| h4 | 5.038 | 0.921 | 5.258 |
| h3 | 5.028 | 0.946 | 5.297 |
| rec15 | 4.762 | 0.851 | 5.246 |
| rec5 | 4.865 | 0.902 | 5.267 |
| rec3 | 4.849 | 0.933 | 5.349 |
| g07_tw1 | 5.057 | 0.953 | 5.327 |

## Weak-spot check per variant on v1_val, external, v1_test (n=289): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| base | 3.300 | 14.555 | 3.743 | 1.116 | 12/14 | 12 |
| g08 | 3.347 | 14.657 | 3.785 | 1.166 | 12/14 | 11 |
| g07 | 3.384 | 14.665 | 3.827 | 1.198 | 12/14 | 11 |
| g06 | 3.320 | 14.667 | 3.835 | 0.982 | 13/14 | 7 |
| h4 | 3.312 | 14.597 | 3.771 | 1.091 | 13/14 | 12 |
| h3 | 3.332 | 14.658 | 3.801 | 1.090 | 12/14 | 11 |
| rec15 | 3.208 | 14.674 | 3.736 | 0.831 | 12/14 | 5 |
| rec5 | 3.262 | 14.668 | 3.776 | 0.921 | 13/14 | 1 |
| rec3 | 3.297 | 14.645 | 3.787 | 1.010 | 13/14 | 2 |
| g07_tw1 | 3.352 | 14.658 | 3.817 | 1.118 | 12/14 | 11 |

### base: failed checks

* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.263
* scenario norway_3g:bus per-session vs festive: won 5/11, median -0.200
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.088
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.165
* scenario norway_3g:ferry per-session vs festive: won 9/21, median -0.057
* scenario norway_3g:metro per-session vs bola: won 2/14, median -0.251
* scenario norway_3g:metro per-session vs festive: won 5/14, median -0.129
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.171
* scenario norway_3g:tram per-session vs festive: won 34/107, median -0.098
* scenario norway_3g:tram per-session vs robustmpc: won 48/107, median -0.039
* scenario norway_3g:metro: -6.031 vs best competitor -5.991
* scenario norway_3g:car: 0.157 vs best competitor 0.588

### g08: failed checks

* scenario norway_3g:bus per-session vs bola: won 4/11, median -0.198
* scenario norway_3g:bus per-session vs festive: won 5/11, median -0.057
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.052
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.076
* scenario norway_3g:metro per-session vs bola: won 2/14, median -0.247
* scenario norway_3g:metro per-session vs festive: won 5/14, median -0.118
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.151
* scenario norway_3g:tram per-session vs festive: won 36/107, median -0.082
* scenario norway_3g:tram per-session vs robustmpc: won 52/107, median -0.008
* scenario norway_3g:metro: -6.017 vs best competitor -5.991
* scenario norway_3g:car: 0.242 vs best competitor 0.588

### g07: failed checks

* scenario norway_3g:bus per-session vs bola: won 4/11, median -0.176
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.139
* scenario norway_3g:train per-session vs festive: won 9/19, median -0.006
* scenario norway_3g:ferry per-session vs bola: won 9/21, median -0.037
* scenario norway_3g:metro per-session vs bola: won 2/14, median -0.218
* scenario norway_3g:metro per-session vs festive: won 5/14, median -0.094
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.135
* scenario norway_3g:tram per-session vs festive: won 36/107, median -0.078
* scenario norway_3g:tram per-session vs robustmpc: won 53/107, median -0.008
* scenario norway_3g:metro: -6.002 vs best competitor -5.991
* scenario norway_3g:car: 0.274 vs best competitor 0.588

### g06: failed checks

* scenario norway_3g:bus per-session vs bola: won 5/11, median -0.157
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.110
* scenario norway_3g:metro per-session vs bola: won 2/14, median -0.163
* scenario norway_3g:metro per-session vs festive: won 5/14, median -0.054
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.112
* scenario norway_3g:tram per-session vs festive: won 38/107, median -0.061
* scenario norway_3g:car: 0.363 vs best competitor 0.588

### h4: failed checks

* per-session hard vs bola: won 46/94, median -0.030, p 0.001
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.251
* scenario norway_3g:bus per-session vs festive: won 5/11, median -0.174
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.139
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.153
* scenario norway_3g:ferry per-session vs festive: won 10/21, median -0.004
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.259
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.145
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.163
* scenario norway_3g:tram per-session vs festive: won 35/107, median -0.098
* scenario norway_3g:tram per-session vs robustmpc: won 50/107, median -0.018
* scenario norway_3g:car: 0.174 vs best competitor 0.588

### h3: failed checks

* per-session hard vs bola: won 45/94, median -0.042, p 0.0029
* scenario norway_3g:bus per-session vs bola: won 4/11, median -0.176
* scenario norway_3g:train per-session vs bola: won 6/19, median -0.139
* scenario norway_3g:train per-session vs festive: won 9/19, median -0.100
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.100
* scenario norway_3g:metro per-session vs bola: won 2/14, median -0.202
* scenario norway_3g:metro per-session vs festive: won 5/14, median -0.094
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.135
* scenario norway_3g:tram per-session vs festive: won 39/107, median -0.078
* scenario norway_3g:metro: -5.996 vs best competitor -5.991
* scenario norway_3g:car: 0.266 vs best competitor 0.588

### rec15: failed checks

* scenario norway_3g:train per-session vs robustmpc: won 9/19, median -0.032
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.009
* scenario norway_3g:tram per-session vs bola: won 49/107, median -0.018
* scenario norway_3g:train: -2.069 vs best competitor -1.670
* scenario norway_3g:tram: -1.061 vs best competitor -1.015

### rec5: failed checks

* scenario norway_3g:train: -1.932 vs best competitor -1.670

### rec3: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.004
* scenario norway_3g:train: -2.095 vs best competitor -1.670

### g07_tw1: failed checks

* per-session hard vs bola: won 47/94, median -0.011, p 0.001
* scenario norway_3g:bus per-session vs bola: won 4/11, median -0.176
* scenario norway_3g:bus per-session vs festive: won 5/11, median -0.027
* scenario norway_3g:train per-session vs bola: won 7/19, median -0.057
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.086
* scenario norway_3g:metro per-session vs bola: won 2/14, median -0.202
* scenario norway_3g:metro per-session vs festive: won 5/14, median -0.098
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.118
* scenario norway_3g:tram per-session vs festive: won 38/107, median -0.073
* scenario norway_3g:metro: -5.994 vs best competitor -5.991
* scenario norway_3g:car: 0.285 vs best competitor 0.588
