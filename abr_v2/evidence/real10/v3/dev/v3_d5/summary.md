# v3 development run v3_d5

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
| ref | 14.590 | **3.825** | 1.156 | **3.367** |
| st0 | 14.591 | 3.819 | 1.150 | 3.361 |
| uh2 | 14.556 | 3.819 | 1.102 | 3.344 |
| uh4 | 14.512 | 3.749 | 1.036 | 3.276 |
| sw3 | 14.585 | 3.759 | 1.147 | 3.322 |
| sw4 | 14.538 | 3.714 | 1.054 | 3.261 |
| sw3_uh3 | 14.585 | 3.709 | 1.091 | 3.271 |
| mu24 | 14.514 | 3.811 | 1.103 | 3.338 |
| a02 | 14.590 | 3.825 | 1.156 | 3.367 |
| ms1 | **14.596** | 3.816 | 1.107 | 3.345 |
| tw1 | 14.565 | 3.794 | **1.212** | 3.364 |
| sw3_uh3_tw1_st0 | 14.538 | 3.678 | 1.179 | 3.279 |
| sw3_uh3_mu24_st0 | 14.471 | 3.774 | 1.150 | 3.328 |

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
| ref | 14.660 | 14.505 | 12.041 | 12.181 | 0.619 | -1.552 | 6.995 | -1.898 | -5.910 | 0.661 | 11.973 | 13.005 | 9.275 | -0.890 |
| st0 | 14.699 | 14.461 | 12.006 | 12.171 | 0.619 | -1.552 | 6.980 | -1.898 | -5.910 | 0.661 | 11.901 | 12.967 | 9.305 | -0.890 |
| uh2 | 14.599 | 14.505 | 12.031 | 12.296 | 0.419 | -1.511 | 6.835 | -1.863 | -5.953 | 0.627 | 11.710 | 12.953 | 8.960 | -0.892 |
| uh4 | 14.517 | 14.505 | 11.988 | 12.169 | 0.375 | -1.411 | 6.599 | -1.898 | -5.852 | 0.606 | 11.439 | 12.833 | 8.304 | -0.900 |
| sw3 | 14.733 | 14.408 | 12.003 | 12.139 | 0.259 | -1.368 | 6.901 | -1.944 | -5.902 | 0.640 | 11.720 | 12.823 | 9.032 | -0.910 |
| sw4 | 14.706 | 14.337 | 12.021 | 12.032 | 0.251 | -1.395 | 6.690 | -1.940 | -5.932 | 0.630 | 11.123 | 12.548 | 8.776 | -0.887 |
| sw3_uh3 | 14.733 | 14.408 | 11.976 | 12.066 | 0.219 | -1.367 | 6.724 | -1.917 | -5.848 | 0.621 | 11.486 | 12.695 | 8.300 | -0.902 |
| mu24 | 14.603 | 14.406 | 11.833 | 12.252 | 0.588 | -1.474 | 6.869 | -1.946 | -5.960 | 0.637 | 11.684 | 12.803 | 8.884 | -0.878 |
| a02 | 14.660 | 14.505 | 12.041 | 12.181 | 0.619 | -1.552 | 6.995 | -1.898 | -5.910 | 0.661 | 11.973 | 13.005 | 9.275 | -0.890 |
| ms1 | 14.671 | 14.505 | 12.107 | 12.137 | 0.748 | -1.485 | 6.883 | -1.974 | -5.916 | 0.609 | 11.765 | 12.928 | 9.300 | -0.894 |
| tw1 | 14.653 | 14.460 | 11.926 | 12.305 | 0.495 | -1.218 | 6.957 | -1.942 | -5.785 | 0.464 | 11.871 | 12.913 | 9.221 | -0.957 |
| sw3_uh3_tw1_st0 | 14.706 | 14.337 | 11.892 | 12.154 | 0.369 | -1.282 | 6.740 | -1.714 | -5.661 | 0.355 | 11.470 | 12.700 | 8.451 | -1.008 |
| sw3_uh3_mu24_st0 | 14.583 | 14.337 | 11.768 | 12.332 | 0.362 | -1.416 | 6.891 | -1.946 | -5.775 | 0.576 | 11.395 | 12.625 | 8.154 | -0.877 |

ref: above the best competitor in 14/14 scenarios
st0: above the best competitor in 14/14 scenarios
uh2: above the best competitor in 14/14 scenarios
uh4: above the best competitor in 14/14 scenarios
sw3: above the best competitor in 14/14 scenarios
sw4: above the best competitor in 13/14 scenarios (not in: belgium_4g:bicycle)
sw3_uh3: above the best competitor in 14/14 scenarios
mu24: above the best competitor in 14/14 scenarios
a02: above the best competitor in 14/14 scenarios
ms1: above the best competitor in 14/14 scenarios
tw1: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
sw3_uh3_tw1_st0: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
sw3_uh3_mu24_st0: above the best competitor in 13/14 scenarios (not in: norway_3g:car)

## ref minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.427 | [+1.268, +1.588] | 251/289 | 7.1e-46 | 4.8e-40 | BETTER |
| pooled | bola | +1.060 | [+0.875, +1.251] | 216/289 | 1.6e-23 | 1.3e-24 | BETTER |
| pooled | dashjs_dynamic | +1.971 | [+1.769, +2.181] | 269/289 | 2.4e-51 | 8.3e-44 | BETTER |
| pooled | bba0 | +17.490 | [+15.578, +19.423] | 273/289 | 1.4e-48 | 3.2e-45 | BETTER |
| pooled | hlsjs | +2.898 | [+2.264, +3.645] | 243/289 | 1.1e-14 | 3.6e-33 | BETTER |
| pooled | festive | +4.449 | [+3.771, +5.135] | 247/289 | 1.5e-29 | 5.2e-34 | BETTER |
| pooled | robustmpc | +1.046 | [+0.855, +1.240] | 246/289 | 4.2e-22 | 4.1e-31 | BETTER |
| easy | dashjs_throughput | +1.048 | [+0.527, +1.589] | 9/11 | 0.0045 | 0.0068 | BETTER |
| easy | bola | +2.176 | [+1.385, +3.089] | 11/11 | 0.0009 | 0.001 | BETTER |
| easy | dashjs_dynamic | +2.102 | [+1.270, +3.065] | 11/11 | 0.0016 | 0.001 | BETTER |
| easy | bba0 | +1.020 | [+0.496, +1.674] | 11/11 | 0.009 | 0.001 | BETTER |
| easy | hlsjs | +1.714 | [+0.492, +3.100] | 11/11 | 0.031 | 0.001 | BETTER |
| easy | festive | +14.445 | [+14.145, +14.682] | 11/11 | 6e-16 | 0.001 | BETTER |
| easy | robustmpc | +1.692 | [+1.289, +2.078] | 11/11 | 1.4e-05 | 0.001 | BETTER |
| medium | dashjs_throughput | +1.263 | [+1.066, +1.475] | 155/184 | 2.5e-24 | 8.6e-24 | BETTER |
| medium | bola | +0.981 | [+0.768, +1.203] | 132/184 | 2.8e-15 | 4.7e-15 | BETTER |
| medium | dashjs_dynamic | +1.875 | [+1.629, +2.140] | 171/184 | 9.3e-31 | 1.2e-28 | BETTER |
| medium | bba0 | +19.974 | [+17.540, +22.373] | 176/184 | 9.6e-37 | 2.5e-30 | BETTER |
| medium | hlsjs | +2.370 | [+1.797, +3.001] | 151/184 | 8.1e-13 | 1.8e-20 | BETTER |
| medium | festive | +4.704 | [+3.831, +5.589] | 159/184 | 1.3e-19 | 4.1e-23 | BETTER |
| medium | robustmpc | +0.903 | [+0.687, +1.122] | 155/184 | 8.7e-14 | 3.6e-20 | BETTER |
| hard | dashjs_throughput | +1.791 | [+1.534, +2.059] | 87/94 | 1.3e-22 | 4.7e-16 | BETTER |
| hard | bola | +1.085 | [+0.738, +1.455] | 73/94 | 8.9e-08 | 1.3e-08 | BETTER |
| hard | dashjs_dynamic | +2.143 | [+1.807, +2.490] | 87/94 | 4.4e-20 | 2.6e-15 | BETTER |
| hard | bba0 | +14.555 | [+11.624, +17.699] | 86/94 | 1.5e-14 | 1.1e-15 | BETTER |
| hard | hlsjs | +4.069 | [+2.579, +6.043] | 81/94 | 1.7e-05 | 1.1e-12 | BETTER |
| hard | festive | +2.781 | [+1.968, +3.626] | 77/94 | 5.1e-09 | 2.1e-10 | BETTER |
| hard | robustmpc | +1.250 | [+0.850, +1.648] | 80/94 | 4.2e-08 | 1.3e-10 | BETTER |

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
| ref | 3.367 | 0.216 | -2.087 | -7.899 |
| st0 | 3.361 | 0.216 | -2.087 | -7.921 |
| uh2 | 3.344 | 0.184 | -2.102 | -7.793 |
| uh4 | 3.276 | 0.165 | -2.153 | -7.814 |
| sw3 | 3.322 | 0.157 | -2.064 | -7.880 |
| sw4 | 3.261 | 0.217 | -2.070 | -7.948 |
| sw3_uh3 | 3.271 | 0.128 | -2.064 | -7.929 |
| mu24 | 3.338 | 0.176 | -2.084 | -7.738 |
| a02 | 3.367 | 0.216 | -2.087 | -7.899 |
| ms1 | 3.345 | 0.165 | -2.201 | -7.981 |
| tw1 | 3.364 | 0.016 | -1.883 | -7.485 |
| sw3_uh3_tw1_st0 | 3.279 | -0.046 | -1.951 | -7.316 |
| sw3_uh3_mu24_st0 | 3.328 | 0.192 | -1.930 | -7.406 |

ref CVaR10 minus each competitor's: dashjs_throughput +2.408, bola +0.709, dashjs_dynamic +2.668, bba0 +44.325, hlsjs +9.709, festive +1.644, robustmpc +0.283

## Every benchmark metric, pooled (mean per session; last columns: ref vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | ref | st0 | uh2 | uh4 | sw3 | sw4 | sw3_uh3 | mu24 | a02 | ms1 | tw1 | sw3_uh3_tw1_st0 | sw3_uh3_mu24_st0 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.367 | 3.361 | 3.344 | 3.276 | 3.322 | 3.261 | 3.271 | 3.338 | 3.367 | 3.345 | 3.364 | 3.279 | 3.328 | +1.046 | 3.4e-31 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.672 | 4.659 | 4.621 | 4.530 | 4.642 | 4.587 | 4.566 | 4.588 | 4.672 | 4.667 | 4.588 | 4.438 | 4.502 | +1.007 | 2.9e-34 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.427 | -0.411 | -0.368 | -0.367 | -0.514 | -0.594 | -0.491 | -0.297 | -0.427 | -0.499 | -0.192 | -0.092 | -0.085 | +1.161 | 2.7e-22 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.659 | 1.653 | 1.628 | 1.589 | 1.663 | 1.659 | 1.614 | 1.635 | 1.659 | 1.649 | 1.527 | 1.381 | 1.593 | +0.145 | 1.1e-18 | better |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.753 | 6.735 | 6.680 | 6.590 | 6.691 | 6.641 | 6.607 | 6.666 | 6.753 | 6.721 | 6.596 | 6.411 | 6.554 | +0.940 | 8.3e-35 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.667 | 2.661 | 2.654 | 2.634 | 2.649 | 2.639 | 2.634 | 2.663 | 2.667 | 2.671 | 2.660 | 2.624 | 2.627 | +0.136 | 2.6e-22 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.502 | 5.483 | 5.419 | 5.298 | 5.444 | 5.362 | 5.335 | 5.417 | 5.502 | 5.506 | 5.349 | 5.120 | 5.229 | +1.119 | 2.9e-41 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.562 | 0.562 | 0.540 | 0.513 | 0.546 | 0.537 | 0.516 | 0.550 | 0.562 | 0.550 | 0.440 | 0.360 | 0.501 | +0.097 | 2.9e-41 | better |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 37.6% | 37.4% | 37.0% | 36.5% | 36.9% | 36.5% | 36.3% | 37.1% | 37.6% | 37.5% | 36.6% | 35.3% | 35.6% | +0.044 | 3.5e-13 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.474 | 3.459 | 3.356 | 3.256 | 3.535 | 3.578 | 3.429 | 3.252 | 3.474 | 3.529 | 3.131 | 2.880 | 2.941 | +0.501 | 0.24 | tie |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.723 | 0.734 | 0.696 | 0.640 | 0.754 | 0.737 | 0.689 | 0.671 | 0.723 | 0.727 | 0.609 | 0.578 | 0.626 | +0.055 | 0.24 | tie |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 31.1% | 31.5% | 29.8% | 28.7% | 33.6% | 32.9% | 31.5% | 28.7% | 31.1% | 30.4% | 26.3% | 23.9% | 26.0% | +0.014 | 0.63 | tie |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.015 | 0.015 | 0.015 | 0.014 | 0.015 | 0.016 | 0.015 | 0.014 | 0.015 | 0.015 | 0.014 | 0.013 | 0.013 | +0.002 | 0.24 | tie |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.994 | 1.977 | 1.994 | 1.994 | 1.993 | 1.977 | 1.993 | 1.986 | 1.994 | 2.010 | 1.994 | 1.977 | 1.977 | -0.667 | 2.4e-30 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.630 | 9.536 | 8.512 | 7.495 | 8.439 | 7.696 | 7.149 | 10.256 | 9.630 | 9.865 | 5.997 | 3.367 | 7.491 | +3.453 | 2.6e-23 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.349 | 0.347 | 0.329 | 0.307 | 0.317 | 0.287 | 0.293 | 0.369 | 0.349 | 0.352 | 0.312 | 0.255 | 0.296 | +0.127 | 5.1e-24 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.502 | 5.483 | 5.419 | 5.298 | 5.444 | 5.362 | 5.335 | 5.417 | 5.502 | 5.506 | 5.349 | 5.120 | 5.229 | +1.119 | 2.9e-41 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.785 | 1.775 | 1.747 | 1.714 | 1.805 | 1.814 | 1.770 | 1.710 | 1.785 | 1.809 | 1.673 | 1.586 | 1.606 | -0.054 | 7e-08 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.349 | 0.347 | 0.329 | 0.307 | 0.317 | 0.287 | 0.293 | 0.369 | 0.349 | 0.352 | 0.312 | 0.255 | 0.296 | +0.127 | 5.1e-24 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.927 | 2.921 | 2.902 | 2.868 | 2.913 | 2.902 | 2.882 | 2.905 | 2.927 | 2.932 | 2.904 | 2.850 | 2.851 | +0.195 | 5.5e-23 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.299 | 4.297 | 4.310 | 4.324 | 4.287 | 4.290 | 4.306 | 4.320 | 4.299 | 4.301 | 4.339 | 4.356 | 4.341 | -0.021 | 0.011 | worse |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.221 | 0.224 | 0.213 | 0.196 | 0.231 | 0.225 | 0.211 | 0.205 | 0.221 | 0.222 | 0.186 | 0.177 | 0.192 | +0.017 | 0.22 | tie |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.655 | 3.643 | 3.552 | 3.588 | 3.706 | 3.742 | 3.703 | 3.500 | 3.655 | 3.680 | 3.564 | 3.380 | 3.263 | -0.177 | 4.2e-11 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.900 | 3.893 | 3.544 | 3.500 | 3.775 | 3.682 | 3.507 | 3.651 | 3.900 | 3.957 | 3.830 | 3.456 | 3.335 | +1.996 | 1.3e-15 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 20.0% | 20.4% | 22.9% | 26.0% | 19.2% | 19.1% | 23.4% | 20.9% | 20.0% | 18.9% | 31.7% | 45.7% | 25.5% | +0.014 | 0.0058 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.769 | 1.889 | 1.801 | 1.820 | 1.739 | 1.697 | 1.793 | 1.690 | 1.769 | 1.744 | 1.777 | 1.613 | 1.754 | +0.498 | 7.1e-30 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.754 | 3.740 | 2.958 | 1.159 | 3.021 | 2.412 | 1.045 | 4.211 | 3.754 | 4.003 | 1.574 | 0.242 | 1.194 | +2.644 | 2.7e-30 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 134.926 | 134.479 | 132.909 | 129.919 | 133.500 | 131.505 | 130.844 | 132.852 | 134.926 | 135.030 | 131.186 | 125.558 | 128.249 | +27.447 | 3e-41 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 11.137 | 11.141 | 11.279 | 11.447 | 11.234 | 11.297 | 11.426 | 11.259 | 11.137 | 11.222 | 11.785 | 12.174 | 11.534 | -0.548 | 5.4e-27 | worse |
| decision time ms | 0.020 | 0.025 | 0.028 | 0.019 | 0.022 | 0.024 | 1.986 | 20.997 | 20.959 | 20.928 | 20.927 | 20.922 | 20.934 | 20.906 | 20.928 | 20.965 | 11.477 | 20.923 | 20.864 | 20.916 | +19.011 | 1.2e-47 | worse |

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
| ref | 5.099 | 0.995 | 5.283 |
| st0 | 5.085 | 0.991 | 5.281 |
| uh2 | 5.039 | 0.966 | 5.298 |
| uh4 | 4.954 | 0.911 | 5.227 |
| sw3 | 5.015 | 0.946 | 5.275 |
| sw4 | 4.917 | 0.914 | 5.204 |
| sw3_uh3 | 5.004 | 0.901 | 5.185 |
| mu24 | 5.017 | 0.963 | 5.299 |
| a02 | 5.099 | 0.995 | 5.283 |
| ms1 | 5.077 | 0.981 | 5.249 |
| tw1 | 5.101 | 0.925 | 5.369 |
| sw3_uh3_tw1_st0 | 5.037 | 0.818 | 5.297 |
| sw3_uh3_mu24_st0 | 5.008 | 0.907 | 5.354 |

## Weak-spot check per variant on v1_val, external, v1_test (n=289): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| ref | 3.367 | 14.590 | 3.825 | 1.156 | 14/14 | 0 |
| st0 | 3.361 | 14.591 | 3.819 | 1.150 | 14/14 | 1 |
| uh2 | 3.344 | 14.556 | 3.819 | 1.102 | 14/14 | 0 |
| uh4 | 3.276 | 14.512 | 3.749 | 1.036 | 14/14 | 2 |
| sw3 | 3.322 | 14.585 | 3.759 | 1.147 | 14/14 | 1 |
| sw4 | 3.261 | 14.538 | 3.714 | 1.054 | 13/14 | 3 |
| sw3_uh3 | 3.271 | 14.585 | 3.709 | 1.091 | 14/14 | 2 |
| mu24 | 3.338 | 14.514 | 3.811 | 1.103 | 14/14 | 1 |
| a02 | 3.367 | 14.590 | 3.825 | 1.156 | 14/14 | 0 |
| ms1 | 3.345 | 14.596 | 3.816 | 1.107 | 14/14 | 2 |
| tw1 | 3.364 | 14.565 | 3.794 | 1.212 | 13/14 | 6 |
| sw3_uh3_tw1_st0 | 3.279 | 14.538 | 3.678 | 1.179 | 13/14 | 10 |
| sw3_uh3_mu24_st0 | 3.328 | 14.471 | 3.774 | 1.150 | 13/14 | 4 |

## Secondary metrics, pooled means (QoE with switch weight k counts the smoothness penalty k times)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | ref | st0 | uh2 | uh4 | sw3 | sw4 | sw3_uh3 | mu24 | a02 | ms1 | tw1 | sw3_uh3_tw1_st0 | sw3_uh3_mu24_st0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.474 | 3.459 | 3.356 | 3.256 | 3.535 | 3.578 | 3.429 | 3.252 | 3.474 | 3.529 | 3.131 | 2.880 | 2.941 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.723 | 0.734 | 0.696 | 0.640 | 0.754 | 0.737 | 0.689 | 0.671 | 0.723 | 0.727 | 0.609 | 0.578 | 0.626 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.311 | 0.315 | 0.298 | 0.287 | 0.336 | 0.329 | 0.315 | 0.287 | 0.311 | 0.304 | 0.263 | 0.239 | 0.260 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.655 | 3.643 | 3.552 | 3.588 | 3.706 | 3.742 | 3.703 | 3.500 | 3.655 | 3.680 | 3.564 | 3.380 | 3.263 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.994 | 1.977 | 1.994 | 1.994 | 1.993 | 1.977 | 1.993 | 1.986 | 1.994 | 2.010 | 1.994 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.630 | 9.536 | 8.512 | 7.495 | 8.439 | 7.696 | 7.149 | 10.256 | 9.630 | 9.865 | 5.997 | 3.367 | 7.491 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.349 | 0.347 | 0.329 | 0.307 | 0.317 | 0.287 | 0.293 | 0.369 | 0.349 | 0.352 | 0.312 | 0.255 | 0.296 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.754 | 3.740 | 2.958 | 1.159 | 3.021 | 2.412 | 1.045 | 4.211 | 3.754 | 4.003 | 1.574 | 0.242 | 1.194 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.502 | 5.483 | 5.419 | 5.298 | 5.444 | 5.362 | 5.335 | 5.417 | 5.502 | 5.506 | 5.349 | 5.120 | 5.229 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.667 | 2.661 | 2.654 | 2.634 | 2.649 | 2.639 | 2.634 | 2.663 | 2.667 | 2.671 | 2.660 | 2.624 | 2.627 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.427 | -0.411 | -0.368 | -0.367 | -0.514 | -0.594 | -0.491 | -0.297 | -0.427 | -0.499 | -0.192 | -0.092 | -0.085 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.659 | 1.653 | 1.628 | 1.589 | 1.663 | 1.659 | 1.614 | 1.635 | 1.659 | 1.649 | 1.527 | 1.381 | 1.593 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 3.017 | 3.014 | 3.015 | 2.969 | 3.005 | 2.974 | 2.978 | 2.968 | 3.017 | 2.992 | 3.052 | 3.024 | 3.032 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.319 | 2.320 | 2.357 | 2.355 | 2.371 | 2.399 | 2.391 | 2.230 | 2.319 | 2.288 | 2.429 | 2.514 | 2.441 |

## Secondary weak spots per variant (pooled Wilcoxon, BH over metrics x competitors)

| variant | QoE fails | significantly worse | worse mean, not significant |
|---|---|---|---|
| ref | 0 | 19 | 11 |
| st0 | 1 | 14 | 13 |
| uh2 | 0 | 17 | 6 |
| uh4 | 2 | 15 | 3 |
| sw3 | 1 | 18 | 11 |
| sw4 | 3 | 14 | 9 |
| sw3_uh3 | 2 | 16 | 7 |
| mu24 | 1 | 21 | 3 |
| a02 | 0 | 19 | 11 |
| ms1 | 2 | 22 | 7 |
| tw1 | 6 | 17 | 3 |
| sw3_uh3_tw1_st0 | 10 | 11 | 3 |
| sw3_uh3_mu24_st0 | 4 | 11 | 1 |

### ref: failed checks

* none
* secondary, significantly worse: longest stall s vs bola: +0.192 (p 0.00084)
* secondary, significantly worse: longest stall s vs festive: +0.387 (p 0.033)
* secondary, significantly worse: startup s vs bola: +0.017 (p 1.1e-09)
* secondary, significantly worse: startup s vs bba0: +0.017 (p 1.1e-09)
* secondary, significantly worse: startup s vs festive: +0.017 (p 1.1e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +4.090 (p 6.1e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.509 (p 0.00026)
* secondary, significantly worse: switches vs hlsjs: +7.436 (p 4.6e-40)
* secondary, significantly worse: switches vs festive: +6.163 (p 2.5e-43)
* secondary, significantly worse: switches vs robustmpc: +3.453 (p 2.6e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.124 (p 3.5e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.240 (p 2.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.310 (p 8.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.127 (p 5.1e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.484 (p 6.5e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.657 (p 8.1e-39)
* secondary, significantly worse: oscillations vs festive: +3.533 (p 4.2e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.644 (p 2.4e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.060 (p 0.021)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.156 (p 0.64)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.039 (p 0.53)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.501 (p 0.25)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.055 (p 0.25)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.010 (p 0.68)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.89)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.024 (p 0.39)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.64)
* secondary, worse mean (n.s.): switches vs bola: +0.595 (p 0.076)
* secondary, worse mean (n.s.): oscillations vs bola: +0.183 (p 0.18)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.370 (p 0.077)

### st0: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.082
* secondary, significantly worse: switches vs dashjs_throughput: +3.997 (p 2.7e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.415 (p 0.00065)
* secondary, significantly worse: switches vs hlsjs: +7.343 (p 5.7e-40)
* secondary, significantly worse: switches vs festive: +6.069 (p 8.6e-43)
* secondary, significantly worse: switches vs robustmpc: +3.360 (p 1e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.121 (p 1.3e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.238 (p 7.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.308 (p 8.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.125 (p 1.6e-22)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.471 (p 1.2e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.644 (p 8.1e-39)
* secondary, significantly worse: oscillations vs festive: +3.519 (p 4.3e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.630 (p 3e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.078 (p 0.0047)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.141 (p 0.77)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.024 (p 0.51)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.486 (p 0.24)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.066 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.014 (p 0.62)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.007 (p 0.82)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.028 (p 0.34)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.57)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.180 (p 0.13)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.375 (p 0.51)
* secondary, worse mean (n.s.): switches vs bola: +0.502 (p 0.13)
* secondary, worse mean (n.s.): oscillations vs bola: +0.170 (p 0.21)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.356 (p 0.09)

### uh2: failed checks

* none
* secondary, significantly worse: longest stall s vs bola: +0.088 (p 0.0021)
* secondary, significantly worse: startup s vs bola: +0.017 (p 1.1e-09)
* secondary, significantly worse: startup s vs bba0: +0.017 (p 1.1e-09)
* secondary, significantly worse: startup s vs festive: +0.017 (p 1.1e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +2.972 (p 5.4e-27)
* secondary, significantly worse: switches vs hlsjs: +6.318 (p 1.5e-39)
* secondary, significantly worse: switches vs festive: +5.045 (p 1.9e-42)
* secondary, significantly worse: switches vs robustmpc: +2.336 (p 9.2e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.103 (p 1.2e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.220 (p 3.7e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.290 (p 9.5e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.106 (p 4.6e-22)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.689 (p 2e-22)
* secondary, significantly worse: oscillations vs hlsjs: +2.862 (p 4.3e-38)
* secondary, significantly worse: oscillations vs festive: +2.737 (p 1.1e-37)
* secondary, significantly worse: oscillations vs robustmpc: +1.848 (p 6e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.142 (p 0.00024)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.038 (p 0.84)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.383 (p 0.63)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.028 (p 0.56)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.010 (p 0.73)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.284 (p 0.053)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.391 (p 0.069)

### uh4: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.004
* scenario norway_3g:tram per-session vs bola: won 43/107, median -0.029
* secondary, significantly worse: longest stall s vs bola: +0.124 (p 0.0073)
* secondary, significantly worse: startup s vs bola: +0.017 (p 1.2e-09)
* secondary, significantly worse: startup s vs bba0: +0.017 (p 1.2e-09)
* secondary, significantly worse: startup s vs festive: +0.017 (p 1.2e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +1.955 (p 2.5e-19)
* secondary, significantly worse: switches vs hlsjs: +5.301 (p 1e-38)
* secondary, significantly worse: switches vs festive: +4.028 (p 1e-40)
* secondary, significantly worse: switches vs robustmpc: +1.318 (p 1.5e-10)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.081 (p 3.3e-26)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.198 (p 5.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.268 (p 1.4e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.085 (p 8.1e-18)
* secondary, significantly worse: oscillations vs hlsjs: +1.062 (p 1.2e-28)
* secondary, significantly worse: oscillations vs festive: +0.938 (p 1.5e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.264 (p 4.1e-09)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.283 (p 0.88)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.320 (p 0.089)
* secondary, worse mean (n.s.): oscillations vs robustmpc: +0.048 (p 0.34)

### sw3: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.023
* secondary, significantly worse: longest stall s vs bola: +0.243 (p 5.4e-05)
* secondary, significantly worse: longest stall s vs festive: +0.438 (p 0.006)
* secondary, significantly worse: startup s vs bola: +0.015 (p 1.6e-08)
* secondary, significantly worse: startup s vs bba0: +0.015 (p 1.6e-08)
* secondary, significantly worse: startup s vs festive: +0.015 (p 1.6e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +2.900 (p 1.6e-23)
* secondary, significantly worse: switches vs hlsjs: +6.246 (p 8e-39)
* secondary, significantly worse: switches vs festive: +4.972 (p 2e-40)
* secondary, significantly worse: switches vs robustmpc: +2.263 (p 1.4e-14)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.091 (p 1.2e-26)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.208 (p 6.5e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.278 (p 5.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.094 (p 2.2e-15)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.751 (p 1e-18)
* secondary, significantly worse: oscillations vs hlsjs: +2.924 (p 6.7e-37)
* secondary, significantly worse: oscillations vs festive: +2.799 (p 7.6e-36)
* secondary, significantly worse: oscillations vs robustmpc: +1.910 (p 1.4e-22)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.118 (p 0.00039)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.217 (p 0.41)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.100 (p 0.76)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.563 (p 0.094)
* secondary, worse mean (n.s.): stall events vs bola: +0.003 (p 0.89)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.087 (p 0.06)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.003 (p 0.89)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.035 (p 0.18)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.028 (p 0.31)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.048 (p 0.073)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.038 (p 0.18)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.318 (p 0.14)

### sw4: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.002
* scenario belgium_4g:bicycle: 11.123 vs best competitor 11.309
* secondary, significantly worse: longest stall s vs bola: +0.279 (p 0.0029)
* secondary, significantly worse: switches vs dashjs_throughput: +2.156 (p 4.1e-19)
* secondary, significantly worse: switches vs hlsjs: +5.502 (p 9.4e-39)
* secondary, significantly worse: switches vs festive: +4.228 (p 2.9e-39)
* secondary, significantly worse: switches vs robustmpc: +1.519 (p 1e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.061 (p 5e-21)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.178 (p 2.7e-39)
* secondary, significantly worse: smoothness penalty vs festive: +0.248 (p 1.4e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.065 (p 7.9e-10)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.142 (p 3.8e-12)
* secondary, significantly worse: oscillations vs hlsjs: +2.315 (p 8.5e-35)
* secondary, significantly worse: oscillations vs festive: +2.190 (p 1.7e-33)
* secondary, significantly worse: oscillations vs robustmpc: +1.301 (p 5e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.200 (p 1.2e-07)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.260 (p 0.39)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.143 (p 0.77)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.605 (p 0.055)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.069 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.028 (p 0.28)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.021 (p 0.44)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.042 (p 0.13)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.031 (p 0.26)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.474 (p 0.093)

### sw3_uh3: failed checks

* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.032
* scenario norway_3g:tram per-session vs bola: won 45/107, median -0.008
* secondary, significantly worse: longest stall s vs bola: +0.240 (p 0.00019)
* secondary, significantly worse: longest stall s vs festive: +0.435 (p 0.014)
* secondary, significantly worse: startup s vs bola: +0.015 (p 1.7e-08)
* secondary, significantly worse: startup s vs bba0: +0.015 (p 1.7e-08)
* secondary, significantly worse: startup s vs festive: +0.015 (p 1.7e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +1.609 (p 3.2e-15)
* secondary, significantly worse: switches vs hlsjs: +4.955 (p 9e-38)
* secondary, significantly worse: switches vs festive: +3.682 (p 9.8e-38)
* secondary, significantly worse: switches vs robustmpc: +0.972 (p 4.5e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.067 (p 2.8e-23)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.184 (p 1.1e-39)
* secondary, significantly worse: smoothness penalty vs festive: +0.254 (p 1.6e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.071 (p 2.4e-11)
* secondary, significantly worse: oscillations vs hlsjs: +0.948 (p 1.1e-26)
* secondary, significantly worse: oscillations vs festive: +0.824 (p 1.5e-23)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.227 (p 6.3e-08)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.111 (p 0.95)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.457 (p 0.39)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.021 (p 0.47)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.014 (p 0.59)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.007 (p 0.8)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.028 (p 0.32)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.54)

### mu24: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.005
* secondary, significantly worse: longest stall s vs bola: +0.037 (p 0.01)
* secondary, significantly worse: startup s vs bola: +0.009 (p 2.4e-09)
* secondary, significantly worse: startup s vs bba0: +0.009 (p 2.4e-09)
* secondary, significantly worse: startup s vs festive: +0.009 (p 2.4e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +4.716 (p 7.1e-36)
* secondary, significantly worse: switches vs bola: +1.221 (p 0.0025)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.135 (p 1.3e-06)
* secondary, significantly worse: switches vs hlsjs: +8.062 (p 5e-41)
* secondary, significantly worse: switches vs festive: +6.789 (p 7.8e-45)
* secondary, significantly worse: switches vs robustmpc: +4.080 (p 6.3e-28)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.143 (p 5.9e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.260 (p 2e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.330 (p 9e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.147 (p 2.4e-27)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.941 (p 1.3e-29)
* secondary, significantly worse: oscillations vs bola: +0.640 (p 0.013)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.827 (p 0.004)
* secondary, significantly worse: oscillations vs hlsjs: +4.114 (p 3.3e-39)
* secondary, significantly worse: oscillations vs festive: +3.990 (p 4.6e-39)
* secondary, significantly worse: oscillations vs robustmpc: +3.100 (p 4.9e-33)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.145 (p 5.5e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.280 (p 0.87)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.003 (p 0.78)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.232 (p 0.11)

### a02: failed checks

* none
* secondary, significantly worse: longest stall s vs bola: +0.192 (p 0.00084)
* secondary, significantly worse: longest stall s vs festive: +0.387 (p 0.033)
* secondary, significantly worse: startup s vs bola: +0.017 (p 1.1e-09)
* secondary, significantly worse: startup s vs bba0: +0.017 (p 1.1e-09)
* secondary, significantly worse: startup s vs festive: +0.017 (p 1.1e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +4.090 (p 6.1e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.509 (p 0.00026)
* secondary, significantly worse: switches vs hlsjs: +7.436 (p 4.6e-40)
* secondary, significantly worse: switches vs festive: +6.163 (p 2.5e-43)
* secondary, significantly worse: switches vs robustmpc: +3.453 (p 2.6e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.124 (p 3.5e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.240 (p 2.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.310 (p 8.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.127 (p 5.1e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.484 (p 6.5e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.657 (p 8.1e-39)
* secondary, significantly worse: oscillations vs festive: +3.533 (p 4.2e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.644 (p 2.4e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.060 (p 0.021)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.156 (p 0.64)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.039 (p 0.53)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.501 (p 0.25)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.055 (p 0.25)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.010 (p 0.68)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.89)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.024 (p 0.39)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.64)
* secondary, worse mean (n.s.): switches vs bola: +0.595 (p 0.076)
* secondary, worse mean (n.s.): oscillations vs bola: +0.183 (p 0.18)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.370 (p 0.077)

### ms1: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.028
* scenario norway_3g:tram per-session vs bola: won 46/107, median -0.010
* secondary, significantly worse: longest stall s vs bola: +0.216 (p 0.0015)
* secondary, significantly worse: longest stall s vs festive: +0.412 (p 0.04)
* secondary, significantly worse: startup s vs bola: +0.032 (p 1.1e-09)
* secondary, significantly worse: startup s vs bba0: +0.032 (p 1.1e-09)
* secondary, significantly worse: startup s vs festive: +0.032 (p 1.1e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +4.325 (p 3.4e-33)
* secondary, significantly worse: switches vs bola: +0.830 (p 0.027)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.744 (p 3.7e-05)
* secondary, significantly worse: switches vs hlsjs: +7.671 (p 2.3e-40)
* secondary, significantly worse: switches vs festive: +6.398 (p 6e-44)
* secondary, significantly worse: switches vs robustmpc: +3.689 (p 1e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.127 (p 1.3e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.243 (p 3.6e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.313 (p 1.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.130 (p 6.7e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.734 (p 1.5e-28)
* secondary, significantly worse: oscillations vs bola: +0.433 (p 0.05)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.619 (p 0.021)
* secondary, significantly worse: oscillations vs hlsjs: +3.907 (p 3.6e-39)
* secondary, significantly worse: oscillations vs festive: +3.782 (p 1.7e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.893 (p 1.5e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.056 (p 0.014)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.211 (p 0.55)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.095 (p 0.66)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.557 (p 0.27)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.059 (p 0.21)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.003 (p 0.89)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.017 (p 0.55)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.007 (p 0.81)

### tw1: failed checks

* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.161
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.033
* scenario norway_3g:tram per-session vs bola: won 29/107, median -0.118
* scenario norway_3g:tram per-session vs festive: won 40/107, median -0.078
* scenario norway_3g:tram per-session vs robustmpc: won 51/107, median -0.020
* scenario norway_3g:car: 0.464 vs best competitor 0.588
* secondary, significantly worse: longest stall s vs bola: +0.100 (p 0.021)
* secondary, significantly worse: startup s vs bola: +0.017 (p 2.7e-09)
* secondary, significantly worse: startup s vs bba0: +0.017 (p 2.7e-09)
* secondary, significantly worse: startup s vs festive: +0.017 (p 2.7e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +0.457 (p 0.035)
* secondary, significantly worse: switches vs hlsjs: +3.803 (p 1.3e-32)
* secondary, significantly worse: switches vs festive: +2.529 (p 1.4e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.086 (p 4.3e-12)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.203 (p 4e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.273 (p 1.9e-39)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.090 (p 0.0045)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.304 (p 0.0074)
* secondary, significantly worse: oscillations vs hlsjs: +1.478 (p 5.1e-29)
* secondary, significantly worse: oscillations vs festive: +1.353 (p 7.9e-26)
* secondary, significantly worse: oscillations vs robustmpc: +0.464 (p 0.00099)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.213 (p 1.2e-05)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.037 (p 0.027)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.158 (p 0.22)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.296 (p 0.11)
* secondary, worse mean (n.s.): log QoE vs bola: -0.038 (p 0.094)

### sw3_uh3_tw1_st0: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.110
* scenario norway_3g:bus per-session vs bola: won 5/11, median -0.096
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.086
* scenario norway_3g:train per-session vs festive: won 9/19, median -0.033
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.310
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.137
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.143
* scenario norway_3g:tram per-session vs festive: won 29/107, median -0.098
* scenario norway_3g:tram per-session vs robustmpc: won 48/107, median -0.043
* scenario norway_3g:car: 0.355 vs best competitor 0.588
* secondary, significantly worse: switches vs hlsjs: +1.173 (p 3.6e-10)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.146 (p 1e-25)
* secondary, significantly worse: smoothness penalty vs festive: +0.216 (p 1.1e-10)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.033 (p 0.0002)
* secondary, significantly worse: oscillations vs hlsjs: +0.145 (p 1.2e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.106 (p 1.7e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.442 (p 3.4e-15)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.183 (p 1.2e-12)
* secondary, significantly worse: log QoE vs bola: -0.185 (p 4.8e-09)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.127 (p 9.5e-06)
* secondary, significantly worse: log QoE vs robustmpc: -0.133 (p 1.5e-06)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.112 (p 0.73)
* secondary, worse mean (n.s.): smoothness penalty vs dashjs_throughput: +0.029 (p 0.68)
* secondary, worse mean (n.s.): oscillations vs festive: +0.021 (p 0.78)

### sw3_uh3_mu24_st0: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.100
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.035
* scenario norway_3g:tram per-session vs bola: won 42/107, median -0.033
* scenario norway_3g:car: 0.576 vs best competitor 0.588
* secondary, significantly worse: switches vs dashjs_throughput: +1.952 (p 3.5e-19)
* secondary, significantly worse: switches vs hlsjs: +5.298 (p 3e-39)
* secondary, significantly worse: switches vs festive: +4.024 (p 4e-40)
* secondary, significantly worse: switches vs robustmpc: +1.315 (p 1.6e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.070 (p 5.3e-23)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.187 (p 1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.257 (p 6.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.073 (p 4.7e-14)
* secondary, significantly worse: oscillations vs hlsjs: +1.097 (p 6.5e-28)
* secondary, significantly worse: oscillations vs festive: +0.972 (p 6.9e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.332 (p 3.3e-14)
* secondary, worse mean (n.s.): oscillations vs robustmpc: +0.083 (p 0.22)
