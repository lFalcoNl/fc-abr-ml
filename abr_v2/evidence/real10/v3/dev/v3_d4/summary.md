# v3 development run v3_d4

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
| rec5 | 14.668 | 3.776 | 0.921 | 3.262 |
| rec5_cc | 14.618 | 3.794 | 0.974 | 3.289 |
| rec5_c | 14.618 | 3.802 | 1.089 | 3.331 |
| rec5_ccv | **14.674** | 3.802 | 1.001 | 3.305 |
| rec5_cc_sw15 | 14.617 | 3.798 | 1.126 | 3.341 |
| rec5_cc_sw2 | 14.590 | 3.825 | **1.156** | **3.367** |
| rec5_sw2 | 14.642 | 3.791 | 0.947 | 3.279 |
| rec3_cc | 14.604 | 3.791 | 1.023 | 3.302 |
| rec5_cc_g07 | 14.671 | **3.834** | 0.951 | 3.309 |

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
| rec5 | 14.740 | 14.581 | 12.095 | 12.250 | 0.578 | -1.932 | 6.682 | -2.074 | -5.881 | 0.657 | 12.002 | 12.667 | 9.486 | -0.984 |
| rec5_cc | 14.691 | 14.531 | 12.035 | 12.177 | 0.562 | -1.714 | 6.705 | -2.075 | -5.882 | 0.657 | 12.067 | 13.003 | 9.291 | -0.940 |
| rec5_c | 14.691 | 14.531 | 12.035 | 12.177 | 0.557 | -1.333 | 6.705 | -1.863 | -5.944 | 0.649 | 12.067 | 13.003 | 9.291 | -0.926 |
| rec5_ccv | 14.752 | 14.580 | 12.221 | 12.269 | 0.577 | -1.933 | 6.869 | -2.045 | -5.881 | 0.657 | 12.200 | 12.990 | 9.433 | -0.985 |
| rec5_cc_sw15 | 14.691 | 14.530 | 11.961 | 12.202 | 0.595 | -1.657 | 6.911 | -1.854 | -5.819 | 0.684 | 11.950 | 12.982 | 9.248 | -0.934 |
| rec5_cc_sw2 | 14.660 | 14.505 | 12.041 | 12.181 | 0.619 | -1.552 | 6.995 | -1.898 | -5.910 | 0.661 | 11.973 | 13.005 | 9.275 | -0.890 |
| rec5_sw2 | 14.699 | 14.573 | 12.017 | 12.142 | 0.639 | -1.935 | 6.661 | -1.911 | -5.896 | 0.666 | 11.787 | 12.946 | 9.523 | -0.937 |
| rec3_cc | 14.680 | 14.511 | 11.881 | 12.202 | 0.503 | -1.759 | 6.757 | -1.870 | -5.940 | 0.666 | 12.001 | 12.828 | 9.227 | -0.920 |
| rec5_cc_g07 | 14.751 | 14.575 | 12.302 | 12.252 | 0.589 | -1.749 | 6.647 | -2.067 | -5.849 | 0.652 | 12.000 | 12.760 | 9.727 | -0.920 |

base: above the best competitor in 12/14 scenarios (not in: norway_3g:metro, norway_3g:car)
rec5: above the best competitor in 13/14 scenarios (not in: norway_3g:train)
rec5_cc: above the best competitor in 13/14 scenarios (not in: norway_3g:train)
rec5_c: above the best competitor in 14/14 scenarios
rec5_ccv: above the best competitor in 13/14 scenarios (not in: norway_3g:train)
rec5_cc_sw15: above the best competitor in 14/14 scenarios
rec5_cc_sw2: above the best competitor in 14/14 scenarios
rec5_sw2: above the best competitor in 13/14 scenarios (not in: norway_3g:train)
rec3_cc: above the best competitor in 13/14 scenarios (not in: norway_3g:train)
rec5_cc_g07: above the best competitor in 13/14 scenarios (not in: norway_3g:train)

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
| rec5 | 3.262 | 0.178 | -2.750 | -8.608 |
| rec5_cc | 3.289 | 0.206 | -2.302 | -8.339 |
| rec5_c | 3.331 | 0.116 | -2.127 | -7.945 |
| rec5_ccv | 3.305 | 0.211 | -2.750 | -8.521 |
| rec5_cc_sw15 | 3.341 | 0.221 | -2.495 | -8.022 |
| rec5_cc_sw2 | 3.367 | 0.216 | -2.087 | -7.899 |
| rec5_sw2 | 3.279 | 0.169 | -2.232 | -8.543 |
| rec3_cc | 3.302 | 0.167 | -2.320 | -8.035 |
| rec5_cc_g07 | 3.309 | 0.211 | -2.275 | -8.436 |

base CVaR10 minus each competitor's: dashjs_throughput +3.107, bola +1.407, dashjs_dynamic +3.367, bba0 +45.023, hlsjs +10.407, festive +2.342, robustmpc +0.981

## Every benchmark metric, pooled (mean per session; last columns: base vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | base | rec5 | rec5_cc | rec5_c | rec5_ccv | rec5_cc_sw15 | rec5_cc_sw2 | rec5_sw2 | rec3_cc | rec5_cc_g07 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.300 | 3.262 | 3.289 | 3.331 | 3.305 | 3.341 | 3.367 | 3.279 | 3.302 | 3.309 | +0.979 | 2e-23 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.455 | 4.766 | 4.665 | 4.651 | 4.728 | 4.673 | 4.672 | 4.789 | 4.645 | 4.768 | +0.789 | 4.5e-09 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.057 | -1.109 | -0.709 | -0.505 | -0.830 | -0.531 | -0.427 | -1.110 | -0.600 | -0.933 | +1.531 | 7.1e-25 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.450 | 1.640 | 1.628 | 1.572 | 1.636 | 1.650 | 1.659 | 1.665 | 1.624 | 1.662 | -0.065 | 0.00057 | worse |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.348 | 6.773 | 6.703 | 6.676 | 6.738 | 6.741 | 6.753 | 6.800 | 6.693 | 6.776 | +0.535 | 8.6e-07 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.634 | 2.668 | 2.657 | 2.661 | 2.669 | 2.667 | 2.667 | 2.652 | 2.667 | 2.658 | +0.102 | 1.4e-09 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.206 | 5.711 | 5.588 | 5.535 | 5.658 | 5.541 | 5.502 | 5.653 | 5.538 | 5.688 | +0.824 | 0.0078 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.389 | 0.601 | 0.585 | 0.521 | 0.597 | 0.578 | 0.562 | 0.580 | 0.576 | 0.605 | -0.077 | 1.9e-12 | worse |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 35.1% | 39.1% | 38.4% | 38.4% | 38.7% | 38.0% | 37.6% | 38.2% | 38.4% | 38.9% | +0.019 | 0.0098 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 2.847 | 4.261 | 3.772 | 3.539 | 3.969 | 3.588 | 3.474 | 4.293 | 3.633 | 4.110 | -0.125 | 0.0015 | better |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.519 | 0.913 | 0.799 | 0.709 | 0.810 | 0.768 | 0.723 | 0.931 | 0.734 | 0.910 | -0.149 | 0.0087 | better |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 21.5% | 36.0% | 33.6% | 30.4% | 35.3% | 34.3% | 31.1% | 37.0% | 33.9% | 37.0% | -0.083 | 0.0026 | better |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.012 | 0.019 | 0.016 | 0.015 | 0.017 | 0.016 | 0.015 | 0.019 | 0.016 | 0.018 | -0.001 | 0.0017 | better |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.990 | 2.039 | 1.990 | 1.990 | 1.990 | 1.992 | 1.994 | 2.032 | 1.990 | 2.003 | -0.670 | 5.6e-30 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 7.744 | 11.609 | 11.696 | 9.554 | 11.640 | 10.626 | 9.630 | 9.301 | 11.654 | 11.208 | +1.567 | 3.3e-09 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.327 | 0.391 | 0.418 | 0.398 | 0.407 | 0.378 | 0.349 | 0.309 | 0.400 | 0.384 | +0.104 | 0.00024 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.206 | 5.711 | 5.588 | 5.535 | 5.658 | 5.541 | 5.502 | 5.653 | 5.538 | 5.688 | +0.824 | 0.0078 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.580 | 2.057 | 1.882 | 1.805 | 1.946 | 1.822 | 1.785 | 2.065 | 1.836 | 1.996 | -0.260 | 7.8e-19 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.327 | 0.391 | 0.418 | 0.398 | 0.407 | 0.378 | 0.349 | 0.309 | 0.400 | 0.384 | +0.104 | 0.00024 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.859 | 2.968 | 2.928 | 2.927 | 2.948 | 2.932 | 2.927 | 2.961 | 2.932 | 2.952 | +0.126 | 0.0062 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.375 | 4.236 | 4.272 | 4.300 | 4.263 | 4.279 | 4.299 | 4.231 | 4.285 | 4.237 | +0.055 | 2.5e-11 | better |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.159 | 0.279 | 0.244 | 0.217 | 0.248 | 0.235 | 0.221 | 0.285 | 0.224 | 0.278 | -0.046 | 0.0084 | better |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.383 | 4.126 | 3.850 | 3.763 | 4.025 | 3.723 | 3.655 | 4.051 | 3.737 | 4.075 | -0.450 | 1.3e-18 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.641 | 4.270 | 3.910 | 3.903 | 4.100 | 3.913 | 3.900 | 4.314 | 3.878 | 4.192 | +1.737 | 1e-09 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 28.2% | 19.5% | 20.7% | 26.7% | 20.0% | 20.4% | 20.0% | 18.8% | 20.9% | 18.3% | +0.096 | 9.1e-23 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.575 | 1.839 | 1.788 | 1.751 | 1.883 | 1.787 | 1.769 | 1.845 | 1.744 | 1.843 | +0.303 | 0.00078 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 2.779 | 5.336 | 5.298 | 3.869 | 5.374 | 4.453 | 3.754 | 3.644 | 5.187 | 4.993 | +1.668 | 7.8e-22 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 127.683 | 140.049 | 137.046 | 135.731 | 138.748 | 135.890 | 134.926 | 138.645 | 135.813 | 139.505 | +20.205 | 0.0076 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 12.119 | 10.853 | 10.999 | 11.355 | 10.904 | 11.036 | 11.137 | 10.995 | 11.090 | 10.830 | +0.434 | 1.9e-10 | better |
| decision time ms | 0.020 | 0.025 | 0.027 | 0.019 | 0.022 | 0.024 | 1.981 | 20.279 | 20.950 | 20.782 | 20.570 | 20.880 | 20.776 | 20.776 | 20.970 | 20.644 | 20.759 | +18.298 | 1.2e-47 | worse |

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
| rec5 | 4.865 | 0.902 | 5.267 |
| rec5_cc | 4.972 | 0.956 | 5.190 |
| rec5_c | 5.035 | 0.968 | 5.258 |
| rec5_ccv | 4.980 | 0.928 | 5.274 |
| rec5_cc_sw15 | 5.076 | 0.954 | 5.275 |
| rec5_cc_sw2 | 5.099 | 0.995 | 5.283 |
| rec5_sw2 | 4.972 | 0.956 | 5.156 |
| rec3_cc | 4.954 | 0.955 | 5.248 |
| rec5_cc_g07 | 4.955 | 0.975 | 5.241 |

## Weak-spot check per variant on v1_val, external, v1_test (n=289): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| base | 3.300 | 14.555 | 3.743 | 1.116 | 12/14 | 12 |
| rec5 | 3.262 | 14.668 | 3.776 | 0.921 | 13/14 | 1 |
| rec5_cc | 3.289 | 14.618 | 3.794 | 0.974 | 13/14 | 2 |
| rec5_c | 3.331 | 14.618 | 3.802 | 1.089 | 14/14 | 3 |
| rec5_ccv | 3.305 | 14.674 | 3.802 | 1.001 | 13/14 | 1 |
| rec5_cc_sw15 | 3.341 | 14.617 | 3.798 | 1.126 | 14/14 | 0 |
| rec5_cc_sw2 | 3.367 | 14.590 | 3.825 | 1.156 | 14/14 | 0 |
| rec5_sw2 | 3.279 | 14.642 | 3.791 | 0.947 | 13/14 | 1 |
| rec3_cc | 3.302 | 14.604 | 3.791 | 1.023 | 13/14 | 4 |
| rec5_cc_g07 | 3.309 | 14.671 | 3.834 | 0.951 | 13/14 | 1 |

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

### rec5: failed checks

* scenario norway_3g:train: -1.932 vs best competitor -1.670

### rec5_cc: failed checks

* scenario norway_3g:train per-session vs bola: won 9/19, median -0.012
* scenario norway_3g:train: -1.714 vs best competitor -1.670

### rec5_c: failed checks

* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.050
* scenario norway_3g:tram per-session vs bola: won 36/107, median -0.078
* scenario norway_3g:tram per-session vs festive: won 45/107, median -0.018

### rec5_ccv: failed checks

* scenario norway_3g:train: -1.933 vs best competitor -1.670

### rec5_cc_sw15: failed checks

* none

### rec5_cc_sw2: failed checks

* none

### rec5_sw2: failed checks

* scenario norway_3g:train: -1.935 vs best competitor -1.670

### rec3_cc: failed checks

* scenario norway_3g:train per-session vs bola: won 9/19, median -0.006
* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.005
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.000
* scenario norway_3g:train: -1.759 vs best competitor -1.670

### rec5_cc_g07: failed checks

* scenario norway_3g:train: -1.749 vs best competitor -1.670
