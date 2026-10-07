# v3 development run v3_d6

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
| ref | 14.590 | 3.825 | 1.156 | 3.367 |
| tr01 | 14.571 | 3.806 | 1.141 | 3.349 |
| tr02 | 14.548 | 3.819 | **1.202** | 3.376 |
| tr03 | 14.498 | **3.861** | 1.159 | **3.387** |
| uh2_tr02 | 14.515 | 3.823 | 1.148 | 3.360 |
| uh2_tr03 | 14.464 | 3.804 | 1.102 | 3.331 |
| sw3_uh2_tr02 | 14.453 | 3.756 | 1.028 | 3.276 |
| uh2_tr02_st0 | 14.530 | 3.824 | 1.143 | 3.359 |
| tr02_allcells | **14.625** | 3.795 | 1.020 | 3.304 |
| tr02_mu24 | 14.475 | 3.791 | 1.087 | 3.318 |
| uh3_tr02 | 14.493 | 3.795 | 1.125 | 3.334 |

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
| tr01 | 14.666 | 14.457 | 11.921 | 12.172 | 0.421 | -1.448 | 6.921 | -1.918 | -5.922 | 0.639 | 11.848 | 12.908 | 9.149 | -0.873 |
| tr02 | 14.625 | 14.457 | 12.039 | 12.210 | 0.583 | -1.457 | 7.044 | -1.935 | -5.797 | 0.625 | 11.733 | 12.848 | 9.103 | -0.876 |
| tr03 | 14.593 | 14.383 | 11.853 | 12.477 | 0.565 | -1.492 | 6.976 | -1.953 | -5.834 | 0.625 | 11.637 | 12.819 | 8.828 | -0.873 |
| uh2_tr02 | 14.563 | 14.457 | 11.998 | 12.411 | 0.391 | -1.413 | 6.897 | -1.922 | -5.847 | 0.589 | 11.649 | 12.784 | 8.519 | -0.882 |
| uh2_tr03 | 14.531 | 14.383 | 11.957 | 12.403 | 0.365 | -1.516 | 6.847 | -1.943 | -5.849 | 0.589 | 11.553 | 12.782 | 8.156 | -0.884 |
| sw3_uh2_tr02 | 14.604 | 14.272 | 11.909 | 12.163 | 0.365 | -1.551 | 6.687 | -1.937 | -5.882 | 0.583 | 11.531 | 12.653 | 8.371 | -0.871 |
| uh2_tr02_st0 | 14.624 | 14.417 | 11.974 | 12.430 | 0.391 | -1.413 | 6.885 | -1.922 | -5.847 | 0.589 | 11.618 | 12.785 | 8.453 | -0.882 |
| tr02_allcells | 14.710 | 14.524 | 11.807 | 12.105 | 0.602 | -1.862 | 6.790 | -1.944 | -5.789 | 0.625 | 11.664 | 12.928 | 9.577 | -0.897 |
| tr02_mu24 | 14.572 | 14.358 | 11.829 | 12.223 | 0.547 | -1.501 | 6.846 | -1.969 | -5.930 | 0.592 | 11.550 | 12.720 | 8.626 | -0.869 |
| uh3_tr02 | 14.523 | 14.457 | 11.995 | 12.335 | 0.375 | -1.407 | 6.816 | -1.936 | -5.771 | 0.576 | 11.629 | 12.710 | 8.322 | -0.883 |

ref: above the best competitor in 14/14 scenarios
tr01: above the best competitor in 14/14 scenarios
tr02: above the best competitor in 14/14 scenarios
tr03: above the best competitor in 14/14 scenarios
uh2_tr02: above the best competitor in 14/14 scenarios
uh2_tr03: above the best competitor in 14/14 scenarios
sw3_uh2_tr02: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
uh2_tr02_st0: above the best competitor in 14/14 scenarios
tr02_allcells: above the best competitor in 13/14 scenarios (not in: norway_3g:train)
tr02_mu24: above the best competitor in 14/14 scenarios
uh3_tr02: above the best competitor in 13/14 scenarios (not in: norway_3g:car)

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
| tr01 | 3.349 | 0.204 | -2.011 | -7.790 |
| tr02 | 3.376 | 0.229 | -2.086 | -7.768 |
| tr03 | 3.387 | 0.215 | -2.011 | -7.512 |
| uh2_tr02 | 3.360 | 0.196 | -1.998 | -7.520 |
| uh2_tr03 | 3.331 | 0.188 | -1.998 | -7.592 |
| sw3_uh2_tr02 | 3.276 | 0.193 | -2.028 | -7.777 |
| uh2_tr02_st0 | 3.359 | 0.196 | -1.998 | -7.500 |
| tr02_allcells | 3.304 | 0.212 | -2.197 | -8.446 |
| tr02_mu24 | 3.318 | 0.196 | -2.011 | -7.840 |
| uh3_tr02 | 3.334 | 0.163 | -2.016 | -7.562 |

ref CVaR10 minus each competitor's: dashjs_throughput +2.408, bola +0.709, dashjs_dynamic +2.668, bba0 +44.325, hlsjs +9.709, festive +1.644, robustmpc +0.283

## Every benchmark metric, pooled (mean per session; last columns: ref vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | ref | tr01 | tr02 | tr03 | uh2_tr02 | uh2_tr03 | sw3_uh2_tr02 | uh2_tr02_st0 | tr02_allcells | tr02_mu24 | uh3_tr02 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.367 | 3.349 | 3.376 | 3.387 | 3.360 | 3.331 | 3.276 | 3.359 | 3.304 | 3.318 | 3.334 | +1.046 | 3.4e-31 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.672 | 4.641 | 4.630 | 4.606 | 4.573 | 4.545 | 4.535 | 4.562 | 4.760 | 4.549 | 4.541 | +1.007 | 2.9e-34 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.427 | -0.408 | -0.267 | -0.157 | -0.165 | -0.197 | -0.383 | -0.136 | -0.925 | -0.260 | -0.177 | +1.161 | 2.7e-22 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.659 | 1.654 | 1.653 | 1.651 | 1.624 | 1.616 | 1.627 | 1.618 | 1.658 | 1.622 | 1.604 | +0.145 | 1.1e-18 | better |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.753 | 6.714 | 6.704 | 6.682 | 6.637 | 6.603 | 6.597 | 6.620 | 6.769 | 6.611 | 6.600 | +0.940 | 8.3e-35 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.667 | 2.664 | 2.665 | 2.657 | 2.648 | 2.643 | 2.639 | 2.641 | 2.654 | 2.657 | 2.640 | +0.136 | 2.6e-22 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.502 | 5.465 | 5.423 | 5.380 | 5.337 | 5.307 | 5.281 | 5.322 | 5.595 | 5.356 | 5.295 | +1.119 | 2.9e-41 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.562 | 0.550 | 0.540 | 0.536 | 0.519 | 0.515 | 0.514 | 0.519 | 0.557 | 0.527 | 0.507 | +0.097 | 2.9e-41 | better |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 37.6% | 37.1% | 36.8% | 36.5% | 36.3% | 36.1% | 36.0% | 36.1% | 37.5% | 36.3% | 36.1% | +0.044 | 3.5e-13 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.474 | 3.418 | 3.256 | 3.113 | 3.085 | 3.090 | 3.292 | 3.060 | 4.085 | 3.171 | 3.064 | +0.501 | 0.24 | tie |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.723 | 0.702 | 0.664 | 0.654 | 0.651 | 0.644 | 0.651 | 0.664 | 0.865 | 0.623 | 0.626 | +0.055 | 0.24 | tie |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 31.1% | 30.1% | 28.4% | 27.7% | 27.3% | 27.0% | 28.4% | 27.7% | 33.9% | 26.3% | 26.3% | +0.014 | 0.63 | tie |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.015 | 0.015 | 0.014 | 0.014 | 0.013 | 0.014 | 0.014 | 0.013 | 0.018 | 0.014 | 0.013 | +0.002 | 0.24 | tie |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.994 | 1.996 | 1.995 | 1.994 | 1.995 | 1.994 | 1.981 | 1.977 | 2.011 | 1.985 | 1.995 | -0.667 | 2.4e-30 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.630 | 9.287 | 9.038 | 8.972 | 8.038 | 7.969 | 7.353 | 7.972 | 8.796 | 9.561 | 7.529 | +3.453 | 2.6e-23 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.349 | 0.349 | 0.332 | 0.326 | 0.318 | 0.316 | 0.284 | 0.317 | 0.300 | 0.354 | 0.310 | +0.127 | 5.1e-24 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.502 | 5.465 | 5.423 | 5.380 | 5.337 | 5.307 | 5.281 | 5.322 | 5.595 | 5.356 | 5.295 | +1.119 | 2.9e-41 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.785 | 1.768 | 1.714 | 1.667 | 1.659 | 1.660 | 1.722 | 1.645 | 1.990 | 1.684 | 1.652 | -0.054 | 7e-08 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.349 | 0.349 | 0.332 | 0.326 | 0.318 | 0.316 | 0.284 | 0.317 | 0.300 | 0.354 | 0.310 | +0.127 | 5.1e-24 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.927 | 2.921 | 2.911 | 2.897 | 2.884 | 2.876 | 2.881 | 2.876 | 2.953 | 2.891 | 2.869 | +0.195 | 5.5e-23 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.299 | 4.306 | 4.323 | 4.328 | 4.330 | 4.332 | 4.324 | 4.326 | 4.254 | 4.338 | 4.339 | -0.021 | 0.011 | worse |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.221 | 0.215 | 0.203 | 0.200 | 0.199 | 0.197 | 0.199 | 0.203 | 0.265 | 0.190 | 0.192 | +0.017 | 0.22 | tie |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.655 | 3.650 | 3.506 | 3.369 | 3.345 | 3.340 | 3.539 | 3.313 | 3.995 | 3.435 | 3.376 | -0.177 | 4.2e-11 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.900 | 3.839 | 3.713 | 3.642 | 3.436 | 3.381 | 3.409 | 3.443 | 4.188 | 3.591 | 3.420 | +1.996 | 1.3e-15 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 20.0% | 20.2% | 20.3% | 20.5% | 23.2% | 23.4% | 22.1% | 23.5% | 19.0% | 21.3% | 24.8% | +0.014 | 0.0058 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.769 | 1.773 | 1.743 | 1.742 | 1.785 | 1.783 | 1.734 | 1.849 | 1.835 | 1.686 | 1.801 | +0.498 | 7.1e-30 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.754 | 3.599 | 3.498 | 3.471 | 2.768 | 2.754 | 2.232 | 2.768 | 3.478 | 3.903 | 1.204 | +2.644 | 2.7e-30 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 134.926 | 134.029 | 132.994 | 131.952 | 130.888 | 130.158 | 129.525 | 130.508 | 137.205 | 131.357 | 129.863 | +27.447 | 3e-41 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 11.137 | 11.238 | 11.310 | 11.346 | 11.426 | 11.459 | 11.480 | 11.423 | 11.153 | 11.411 | 11.494 | -0.548 | 5.4e-27 | worse |
| decision time ms | 0.020 | 0.024 | 0.027 | 0.019 | 0.022 | 0.024 | 1.969 | 20.949 | 21.085 | 21.071 | 21.097 | 21.047 | 21.051 | 21.041 | 21.062 | 21.193 | 21.063 | 21.060 | +18.980 | 1.2e-47 | worse |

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
| tr01 | 5.066 | 0.992 | 5.255 |
| tr02 | 5.092 | 0.979 | 5.339 |
| tr03 | 5.038 | 0.964 | 5.440 |
| uh2_tr02 | 5.002 | 0.939 | 5.417 |
| uh2_tr03 | 4.927 | 0.917 | 5.415 |
| sw3_uh2_tr02 | 4.911 | 0.928 | 5.237 |
| uh2_tr02_st0 | 5.005 | 0.935 | 5.418 |
| tr02_allcells | 4.966 | 0.988 | 5.199 |
| tr02_mu24 | 4.962 | 0.948 | 5.303 |
| uh3_tr02 | 4.984 | 0.924 | 5.369 |

## Weak-spot check per variant on v1_val, external, v1_test (n=289): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| ref | 3.367 | 14.590 | 3.825 | 1.156 | 14/14 | 0 |
| tr01 | 3.349 | 14.571 | 3.806 | 1.141 | 14/14 | 0 |
| tr02 | 3.376 | 14.548 | 3.819 | 1.202 | 14/14 | 1 |
| tr03 | 3.387 | 14.498 | 3.861 | 1.159 | 14/14 | 1 |
| uh2_tr02 | 3.360 | 14.515 | 3.823 | 1.148 | 14/14 | 2 |
| uh2_tr03 | 3.331 | 14.464 | 3.804 | 1.102 | 14/14 | 2 |
| sw3_uh2_tr02 | 3.276 | 14.453 | 3.756 | 1.028 | 13/14 | 3 |
| uh2_tr02_st0 | 3.359 | 14.530 | 3.824 | 1.143 | 14/14 | 2 |
| tr02_allcells | 3.304 | 14.625 | 3.795 | 1.020 | 13/14 | 2 |
| tr02_mu24 | 3.318 | 14.475 | 3.791 | 1.087 | 14/14 | 2 |
| uh3_tr02 | 3.334 | 14.493 | 3.795 | 1.125 | 13/14 | 3 |

## Secondary metrics, pooled means (QoE with switch weight k counts the smoothness penalty k times)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | ref | tr01 | tr02 | tr03 | uh2_tr02 | uh2_tr03 | sw3_uh2_tr02 | uh2_tr02_st0 | tr02_allcells | tr02_mu24 | uh3_tr02 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.474 | 3.418 | 3.256 | 3.113 | 3.085 | 3.090 | 3.292 | 3.060 | 4.085 | 3.171 | 3.064 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.723 | 0.702 | 0.664 | 0.654 | 0.651 | 0.644 | 0.651 | 0.664 | 0.865 | 0.623 | 0.626 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.311 | 0.301 | 0.284 | 0.277 | 0.273 | 0.270 | 0.284 | 0.277 | 0.339 | 0.263 | 0.263 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.655 | 3.650 | 3.506 | 3.369 | 3.345 | 3.340 | 3.539 | 3.313 | 3.995 | 3.435 | 3.376 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.994 | 1.996 | 1.995 | 1.994 | 1.995 | 1.994 | 1.981 | 1.977 | 2.011 | 1.985 | 1.995 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.630 | 9.287 | 9.038 | 8.972 | 8.038 | 7.969 | 7.353 | 7.972 | 8.796 | 9.561 | 7.529 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.349 | 0.349 | 0.332 | 0.326 | 0.318 | 0.316 | 0.284 | 0.317 | 0.300 | 0.354 | 0.310 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.754 | 3.599 | 3.498 | 3.471 | 2.768 | 2.754 | 2.232 | 2.768 | 3.478 | 3.903 | 1.204 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.502 | 5.465 | 5.423 | 5.380 | 5.337 | 5.307 | 5.281 | 5.322 | 5.595 | 5.356 | 5.295 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.667 | 2.664 | 2.665 | 2.657 | 2.648 | 2.643 | 2.639 | 2.641 | 2.654 | 2.657 | 2.640 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.427 | -0.408 | -0.267 | -0.157 | -0.165 | -0.197 | -0.383 | -0.136 | -0.925 | -0.260 | -0.177 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.659 | 1.654 | 1.653 | 1.651 | 1.624 | 1.616 | 1.627 | 1.618 | 1.658 | 1.622 | 1.604 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 3.017 | 3.000 | 3.044 | 3.061 | 3.042 | 3.014 | 2.993 | 3.042 | 3.005 | 2.964 | 3.024 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.319 | 2.303 | 2.379 | 2.408 | 2.405 | 2.382 | 2.426 | 2.407 | 2.405 | 2.255 | 2.404 |

## Secondary weak spots per variant (pooled Wilcoxon, BH over metrics x competitors)

| variant | QoE fails | significantly worse | worse mean, not significant |
|---|---|---|---|
| ref | 0 | 19 | 11 |
| tr01 | 0 | 18 | 9 |
| tr02 | 1 | 18 | 4 |
| tr03 | 1 | 17 | 3 |
| uh2_tr02 | 2 | 16 | 2 |
| uh2_tr03 | 2 | 16 | 2 |
| sw3_uh2_tr02 | 3 | 16 | 3 |
| uh2_tr02_st0 | 2 | 13 | 2 |
| tr02_allcells | 2 | 22 | 9 |
| tr02_mu24 | 2 | 18 | 4 |
| uh3_tr02 | 3 | 14 | 3 |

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

### tr01: failed checks

* none
* secondary, significantly worse: longest stall s vs bola: +0.187 (p 0.0022)
* secondary, significantly worse: startup s vs bola: +0.018 (p 1.1e-09)
* secondary, significantly worse: startup s vs bba0: +0.018 (p 1.1e-09)
* secondary, significantly worse: startup s vs festive: +0.018 (p 1.1e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +3.747 (p 4.3e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.166 (p 0.0019)
* secondary, significantly worse: switches vs hlsjs: +7.093 (p 6.8e-40)
* secondary, significantly worse: switches vs festive: +5.820 (p 9.5e-43)
* secondary, significantly worse: switches vs robustmpc: +3.111 (p 1.1e-20)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.123 (p 2.6e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.239 (p 4.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.310 (p 1.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.126 (p 1.7e-21)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.329 (p 2.7e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.502 (p 1.7e-38)
* secondary, significantly worse: oscillations vs festive: +3.377 (p 6.6e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.488 (p 2.7e-28)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.097 (p 0.0037)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.100 (p 0.95)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.446 (p 0.47)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.035 (p 0.43)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.014 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.003 (p 0.92)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.382 (p 0.05)
* secondary, worse mean (n.s.): switches vs bola: +0.253 (p 0.24)
* secondary, worse mean (n.s.): oscillations vs bola: +0.028 (p 0.37)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.215 (p 0.18)

### tr02: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.002
* secondary, significantly worse: longest stall s vs bola: +0.042 (p 0.019)
* secondary, significantly worse: startup s vs bola: +0.017 (p 3.5e-09)
* secondary, significantly worse: startup s vs bba0: +0.017 (p 3.5e-09)
* secondary, significantly worse: startup s vs festive: +0.017 (p 3.5e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +3.498 (p 6.9e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.917 (p 0.007)
* secondary, significantly worse: switches vs hlsjs: +6.844 (p 7.4e-40)
* secondary, significantly worse: switches vs festive: +5.571 (p 9.1e-43)
* secondary, significantly worse: switches vs robustmpc: +2.862 (p 3.7e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.106 (p 1.8e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.223 (p 2.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.293 (p 1.5e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.110 (p 2.9e-19)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.228 (p 8e-24)
* secondary, significantly worse: oscillations vs hlsjs: +3.401 (p 7.2e-38)
* secondary, significantly worse: oscillations vs festive: +3.277 (p 1.4e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.388 (p 1.2e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.139 (p 0.00023)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.283 (p 0.88)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.238 (p 0.091)
* secondary, worse mean (n.s.): switches vs bola: +0.003 (p 0.51)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.114 (p 0.28)

### tr03: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.002
* secondary, significantly worse: startup s vs bola: +0.016 (p 1.6e-08)
* secondary, significantly worse: startup s vs bba0: +0.016 (p 1.6e-08)
* secondary, significantly worse: startup s vs festive: +0.016 (p 1.6e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +3.433 (p 1.6e-28)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.851 (p 0.011)
* secondary, significantly worse: switches vs hlsjs: +6.779 (p 7e-40)
* secondary, significantly worse: switches vs festive: +5.505 (p 1.1e-42)
* secondary, significantly worse: switches vs robustmpc: +2.796 (p 1.9e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.100 (p 8.9e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.217 (p 3.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.287 (p 2.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.104 (p 2.3e-18)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.201 (p 3.8e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.374 (p 7.6e-38)
* secondary, significantly worse: oscillations vs festive: +3.249 (p 2.6e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.360 (p 6.7e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.181 (p 1e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.140 (p 0.59)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.101 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.087 (p 0.29)

### uh2_tr02: failed checks

* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.035
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.008
* secondary, significantly worse: startup s vs bola: +0.017 (p 3.6e-09)
* secondary, significantly worse: startup s vs bba0: +0.017 (p 3.6e-09)
* secondary, significantly worse: startup s vs festive: +0.017 (p 3.6e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +2.498 (p 2.8e-24)
* secondary, significantly worse: switches vs hlsjs: +5.844 (p 2.7e-39)
* secondary, significantly worse: switches vs festive: +4.571 (p 3.2e-41)
* secondary, significantly worse: switches vs robustmpc: +1.862 (p 3.3e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.092 (p 7.1e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.209 (p 2.9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.279 (p 3.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.096 (p 1.2e-17)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.498 (p 1.9e-18)
* secondary, significantly worse: oscillations vs hlsjs: +2.671 (p 1.3e-36)
* secondary, significantly worse: oscillations vs festive: +2.547 (p 3.8e-36)
* secondary, significantly worse: oscillations vs robustmpc: +1.657 (p 1.2e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.225 (p 6e-07)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.112 (p 0.46)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.077 (p 0.18)

### uh2_tr03: failed checks

* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.035
* scenario norway_3g:tram per-session vs bola: won 46/107, median -0.020
* secondary, significantly worse: startup s vs bola: +0.016 (p 1.6e-08)
* secondary, significantly worse: startup s vs bba0: +0.016 (p 1.6e-08)
* secondary, significantly worse: startup s vs festive: +0.016 (p 1.6e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +2.429 (p 5.2e-24)
* secondary, significantly worse: switches vs hlsjs: +5.775 (p 2.2e-39)
* secondary, significantly worse: switches vs festive: +4.502 (p 3.3e-41)
* secondary, significantly worse: switches vs robustmpc: +1.792 (p 6.9e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.091 (p 5.2e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.207 (p 3.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.277 (p 3.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.094 (p 3.4e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.484 (p 2.9e-18)
* secondary, significantly worse: oscillations vs hlsjs: +2.657 (p 9.4e-37)
* secondary, significantly worse: oscillations vs festive: +2.533 (p 6.6e-36)
* secondary, significantly worse: oscillations vs robustmpc: +1.644 (p 2.1e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.255 (p 7.7e-09)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.118 (p 0.37)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.072 (p 0.21)

### sw3_uh2_tr02: failed checks

* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.033
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.000
* scenario norway_3g:car: 0.583 vs best competitor 0.588
* secondary, significantly worse: startup s vs bola: +0.004 (p 2.5e-05)
* secondary, significantly worse: startup s vs bba0: +0.004 (p 2.5e-05)
* secondary, significantly worse: startup s vs festive: +0.004 (p 2.5e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +1.813 (p 3e-16)
* secondary, significantly worse: switches vs hlsjs: +5.159 (p 1.5e-38)
* secondary, significantly worse: switches vs festive: +3.886 (p 1.1e-38)
* secondary, significantly worse: switches vs robustmpc: +1.176 (p 5.7e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.058 (p 9.1e-20)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.174 (p 2.1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.244 (p 1.1e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.061 (p 1.2e-09)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.962 (p 4.9e-11)
* secondary, significantly worse: oscillations vs hlsjs: +2.135 (p 1.9e-34)
* secondary, significantly worse: oscillations vs festive: +2.010 (p 5.7e-33)
* secondary, significantly worse: oscillations vs robustmpc: +1.121 (p 2.5e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.280 (p 1.2e-10)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.319 (p 0.84)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.075 (p 0.057)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.271 (p 0.3)

### uh2_tr02_st0: failed checks

* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.035
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.008
* secondary, significantly worse: switches vs dashjs_throughput: +2.433 (p 3.5e-23)
* secondary, significantly worse: switches vs hlsjs: +5.779 (p 3.1e-39)
* secondary, significantly worse: switches vs festive: +4.505 (p 8.9e-41)
* secondary, significantly worse: switches vs robustmpc: +1.796 (p 4.7e-12)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.091 (p 2e-26)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.208 (p 7.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.278 (p 2.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.095 (p 5.2e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.498 (p 2.7e-18)
* secondary, significantly worse: oscillations vs hlsjs: +2.671 (p 9.2e-37)
* secondary, significantly worse: oscillations vs festive: +2.547 (p 2.8e-36)
* secondary, significantly worse: oscillations vs robustmpc: +1.657 (p 1.4e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.240 (p 2.6e-08)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.087 (p 0.45)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.045 (p 0.86)

### tr02_allcells: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.002
* scenario norway_3g:train: -1.862 vs best competitor -1.670
* secondary, significantly worse: rebuffer s vs bola: +0.767 (p 0.024)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.113 (p 0.0059)
* secondary, significantly worse: stall events vs robustmpc: +0.197 (p 0.01)
* secondary, significantly worse: longest stall s vs bola: +0.531 (p 3.5e-07)
* secondary, significantly worse: longest stall s vs festive: +0.727 (p 0.00046)
* secondary, significantly worse: longest stall s vs robustmpc: +0.162 (p 0.00016)
* secondary, significantly worse: startup s vs bola: +0.033 (p 7.9e-11)
* secondary, significantly worse: startup s vs bba0: +0.033 (p 7.9e-11)
* secondary, significantly worse: startup s vs festive: +0.033 (p 7.9e-11)
* secondary, significantly worse: switches vs dashjs_throughput: +3.256 (p 3.1e-23)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.675 (p 0.044)
* secondary, significantly worse: switches vs hlsjs: +6.602 (p 5.3e-38)
* secondary, significantly worse: switches vs festive: +5.329 (p 2.3e-41)
* secondary, significantly worse: switches vs robustmpc: +2.619 (p 4.8e-15)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.074 (p 7.7e-24)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.191 (p 1.3e-39)
* secondary, significantly worse: smoothness penalty vs festive: +0.261 (p 2e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.078 (p 1.4e-13)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.208 (p 7.3e-21)
* secondary, significantly worse: oscillations vs hlsjs: +3.381 (p 5e-36)
* secondary, significantly worse: oscillations vs festive: +3.256 (p 1.6e-35)
* secondary, significantly worse: oscillations vs robustmpc: +2.367 (p 3e-25)
* secondary, worse mean (n.s.): rebuffer s vs dashjs_dynamic: +0.059 (p 0.79)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.650 (p 0.22)
* secondary, worse mean (n.s.): stall events vs bola: +0.114 (p 0.17)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.007 (p 0.81)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.038 (p 0.18)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.031 (p 0.29)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.052 (p 0.095)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.042 (p 0.18)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.093 (p 0.33)

### tr02_mu24: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.050
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.008
* secondary, significantly worse: startup s vs bola: +0.008 (p 2.4e-08)
* secondary, significantly worse: startup s vs bba0: +0.008 (p 2.4e-08)
* secondary, significantly worse: startup s vs festive: +0.008 (p 2.4e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +4.021 (p 9.4e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.439 (p 0.00013)
* secondary, significantly worse: switches vs hlsjs: +7.367 (p 5.5e-41)
* secondary, significantly worse: switches vs festive: +6.093 (p 1.8e-44)
* secondary, significantly worse: switches vs robustmpc: +3.384 (p 6e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.128 (p 2.6e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.245 (p 5.3e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.315 (p 2.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.132 (p 3.9e-21)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.633 (p 4.9e-27)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.519 (p 0.038)
* secondary, significantly worse: oscillations vs hlsjs: +3.806 (p 1.2e-38)
* secondary, significantly worse: oscillations vs festive: +3.682 (p 9.5e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.792 (p 4.2e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.206 (p 2.3e-07)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.199 (p 0.4)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.167 (p 0.43)
* secondary, worse mean (n.s.): switches vs bola: +0.526 (p 0.08)
* secondary, worse mean (n.s.): oscillations vs bola: +0.332 (p 0.1)

### uh3_tr02: failed checks

* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.035
* scenario norway_3g:tram per-session vs bola: won 43/107, median -0.020
* scenario norway_3g:car: 0.576 vs best competitor 0.588
* secondary, significantly worse: startup s vs bola: +0.017 (p 3.6e-09)
* secondary, significantly worse: startup s vs bba0: +0.017 (p 3.6e-09)
* secondary, significantly worse: startup s vs festive: +0.017 (p 3.6e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +1.990 (p 9.3e-20)
* secondary, significantly worse: switches vs hlsjs: +5.336 (p 1e-38)
* secondary, significantly worse: switches vs festive: +4.062 (p 5.5e-40)
* secondary, significantly worse: switches vs robustmpc: +1.353 (p 2.6e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.084 (p 1.3e-25)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.201 (p 3.6e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.271 (p 4.5e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.087 (p 1e-15)
* secondary, significantly worse: oscillations vs hlsjs: +1.107 (p 9.1e-28)
* secondary, significantly worse: oscillations vs festive: +0.983 (p 3e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.267 (p 2.3e-09)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.092 (p 0.26)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.108 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs robustmpc: +0.093 (p 0.16)
