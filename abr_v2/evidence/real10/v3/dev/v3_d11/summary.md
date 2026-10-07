# v3 development run v3_d11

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
| C | 14.541 | **3.852** | **1.160** | **3.383** |
| C_ens5 | 14.485 | 3.770 | 1.102 | 3.310 |
| C_br15_ens5 | 14.557 | 3.746 | 1.103 | 3.298 |
| C_sw15_ens5 | 14.523 | 3.806 | 1.132 | 3.344 |
| C_br15 | **14.558** | 3.820 | 1.146 | 3.359 |
| C_br15_seed0 | 14.452 | 3.761 | 1.055 | 3.288 |
| C_br15_seed4 | 14.476 | 3.740 | 1.053 | 3.275 |
| C_sw15_seed0 | 14.509 | 3.772 | 1.088 | 3.308 |
| C_sw15_seed4 | 14.484 | 3.761 | 1.077 | 3.296 |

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
| C | 14.645 | 14.417 | 11.938 | 12.412 | 0.578 | -1.405 | 6.956 | -1.912 | -5.952 | 0.610 | 11.681 | 12.878 | 8.918 | -0.881 |
| C_ens5 | 14.542 | 14.417 | 11.982 | 12.195 | 0.409 | -1.331 | 6.797 | -1.931 | -6.003 | 0.642 | 11.648 | 12.807 | 8.644 | -0.902 |
| C_br15_ens5 | 14.655 | 14.439 | 11.982 | 12.208 | 0.154 | -1.442 | 6.853 | -1.942 | -5.981 | 0.689 | 11.730 | 12.807 | 8.672 | -0.925 |
| C_sw15_ens5 | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 |
| C_br15 | 14.675 | 14.417 | 12.009 | 12.413 | 0.261 | -1.471 | 6.968 | -1.919 | -5.980 | 0.627 | 11.758 | 12.878 | 8.939 | -0.912 |
| C_br15_seed0 | 14.542 | 14.343 | 11.971 | 12.420 | 0.243 | -1.540 | 6.811 | -1.929 | -6.077 | 0.684 | 11.566 | 12.789 | 8.507 | -0.973 |
| C_br15_seed4 | 14.573 | 14.359 | 12.029 | 12.172 | 0.122 | -1.459 | 6.765 | -1.997 | -5.976 | 0.679 | 11.722 | 12.807 | 8.730 | -0.925 |
| C_sw15_seed0 | 14.573 | 14.433 | 12.049 | 12.428 | 0.566 | -1.617 | 6.832 | -1.913 | -5.833 | 0.682 | 11.536 | 12.809 | 8.632 | -1.002 |
| C_sw15_seed4 | 14.573 | 14.378 | 12.135 | 12.228 | 0.104 | -1.535 | 6.750 | -1.878 | -5.853 | 0.672 | 11.671 | 12.814 | 8.688 | -0.911 |

C: above the best competitor in 14/14 scenarios
C_ens5: above the best competitor in 13/14 scenarios (not in: norway_3g:metro)
C_br15_ens5: above the best competitor in 14/14 scenarios
C_sw15_ens5: above the best competitor in 14/14 scenarios
C_br15: above the best competitor in 14/14 scenarios
C_br15_seed0: above the best competitor in 13/14 scenarios (not in: norway_3g:metro)
C_br15_seed4: above the best competitor in 14/14 scenarios
C_sw15_seed0: above the best competitor in 14/14 scenarios
C_sw15_seed4: above the best competitor in 14/14 scenarios

## C minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.443 | [+1.273, +1.618] | 255/289 | 4.8e-42 | 3.6e-40 | BETTER |
| pooled | bola | +1.077 | [+0.884, +1.280] | 212/289 | 3e-22 | 1.7e-23 | BETTER |
| pooled | dashjs_dynamic | +1.987 | [+1.780, +2.205] | 270/289 | 1.5e-49 | 4.4e-45 | BETTER |
| pooled | bba0 | +17.507 | [+15.588, +19.441] | 276/289 | 1.3e-48 | 1.3e-45 | BETTER |
| pooled | hlsjs | +2.914 | [+2.279, +3.665] | 244/289 | 9e-15 | 5.1e-33 | BETTER |
| pooled | festive | +4.466 | [+3.791, +5.152] | 237/289 | 9e-30 | 8.9e-34 | BETTER |
| pooled | robustmpc | +1.062 | [+0.891, +1.241] | 241/289 | 3.7e-26 | 1.5e-32 | BETTER |
| easy | dashjs_throughput | +0.999 | [+0.455, +1.591] | 9/11 | 0.0087 | 0.0098 | BETTER |
| easy | bola | +2.127 | [+1.319, +3.071] | 11/11 | 0.0013 | 0.0011 | BETTER |
| easy | dashjs_dynamic | +2.054 | [+1.208, +3.040] | 11/11 | 0.0022 | 0.0011 | BETTER |
| easy | bba0 | +0.971 | [+0.425, +1.668] | 11/11 | 0.015 | 0.0011 | BETTER |
| easy | hlsjs | +1.666 | [+0.421, +3.052] | 10/11 | 0.037 | 0.003 | BETTER |
| easy | festive | +14.396 | [+14.096, +14.613] | 11/11 | 4.9e-16 | 0.0011 | BETTER |
| easy | robustmpc | +1.643 | [+1.217, +2.060] | 11/11 | 3.3e-05 | 0.0011 | BETTER |
| medium | dashjs_throughput | +1.290 | [+1.071, +1.532] | 156/184 | 3e-21 | 1.7e-23 | BETTER |
| medium | bola | +1.008 | [+0.778, +1.263] | 129/184 | 2.1e-13 | 6.5e-14 | BETTER |
| medium | dashjs_dynamic | +1.902 | [+1.645, +2.188] | 170/184 | 3.4e-28 | 5.8e-29 | BETTER |
| medium | bba0 | +20.001 | [+17.548, +22.385] | 177/184 | 8e-37 | 3.1e-30 | BETTER |
| medium | hlsjs | +2.397 | [+1.822, +3.031] | 149/184 | 7.9e-13 | 1.2e-19 | BETTER |
| medium | festive | +4.731 | [+3.863, +5.621] | 148/184 | 8.7e-20 | 5.1e-22 | BETTER |
| medium | robustmpc | +0.930 | [+0.746, +1.126] | 149/184 | 2.3e-17 | 1.4e-20 | BETTER |
| hard | dashjs_throughput | +1.794 | [+1.544, +2.054] | 90/94 | 1.1e-23 | 2.3e-16 | BETTER |
| hard | bola | +1.089 | [+0.757, +1.439] | 72/94 | 2.3e-08 | 1.1e-08 | BETTER |
| hard | dashjs_dynamic | +2.146 | [+1.834, +2.471] | 89/94 | 7.5e-22 | 3.1e-16 | BETTER |
| hard | bba0 | +14.558 | [+11.633, +17.721] | 88/94 | 1.7e-14 | 4.1e-16 | BETTER |
| hard | hlsjs | +4.072 | [+2.588, +6.045] | 85/94 | 1.8e-05 | 5.3e-13 | BETTER |
| hard | festive | +2.784 | [+1.983, +3.618] | 78/94 | 3.5e-09 | 3e-11 | BETTER |
| hard | robustmpc | +1.253 | [+0.875, +1.633] | 81/94 | 6.3e-09 | 2.2e-11 | BETTER |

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
| C | 3.383 | 0.209 | -1.998 | -7.575 |
| C_ens5 | 3.310 | 0.176 | -2.181 | -7.828 |
| C_br15_ens5 | 3.298 | 0.160 | -2.197 | -7.902 |
| C_sw15_ens5 | 3.344 | 0.213 | -2.141 | -7.763 |
| C_br15 | 3.359 | 0.164 | -2.090 | -7.633 |
| C_br15_seed0 | 3.288 | 0.154 | -2.315 | -7.695 |
| C_br15_seed4 | 3.275 | 0.145 | -2.328 | -7.901 |
| C_sw15_seed0 | 3.308 | 0.163 | -2.567 | -7.702 |
| C_sw15_seed4 | 3.296 | 0.146 | -2.148 | -7.906 |

C CVaR10 minus each competitor's: dashjs_throughput +2.732, bola +1.033, dashjs_dynamic +2.992, bba0 +44.649, hlsjs +10.033, festive +1.968, robustmpc +0.606

## Every benchmark metric, pooled (mean per session; last columns: C vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | C | C_ens5 | C_br15_ens5 | C_sw15_ens5 | C_br15 | C_br15_seed0 | C_br15_seed4 | C_sw15_seed0 | C_sw15_seed4 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.383 | 3.310 | 3.298 | 3.344 | 3.359 | 3.288 | 3.275 | 3.308 | 3.296 | +1.062 | 2.5e-32 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.598 | 4.579 | 4.595 | 4.610 | 4.606 | 4.570 | 4.586 | 4.582 | 4.588 | +0.932 | 8.2e-32 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.145 | -0.379 | -0.470 | -0.334 | -0.264 | -0.439 | -0.537 | -0.394 | -0.460 | +1.442 | 4.9e-26 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.637 | 1.633 | 1.639 | 1.647 | 1.640 | 1.646 | 1.636 | 1.648 | 1.634 | +0.122 | 5.3e-13 | better |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.658 | 6.634 | 6.658 | 6.693 | 6.671 | 6.661 | 6.651 | 6.670 | 6.673 | +0.845 | 2.5e-32 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.648 | 2.650 | 2.652 | 2.657 | 2.649 | 2.642 | 2.651 | 2.648 | 2.654 | +0.116 | 1.8e-18 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.369 | 5.377 | 5.414 | 5.432 | 5.404 | 5.385 | 5.413 | 5.412 | 5.423 | +0.986 | 1.3e-31 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.531 | 0.536 | 0.556 | 0.564 | 0.551 | 0.560 | 0.554 | 0.568 | 0.559 | +0.066 | 3.8e-27 | better |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 36.4% | 36.4% | 36.9% | 37.3% | 36.8% | 36.9% | 36.9% | 37.2% | 37.4% | +0.032 | 2e-07 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.108 | 3.339 | 3.453 | 3.324 | 3.244 | 3.393 | 3.516 | 3.358 | 3.436 | +0.136 | 0.65 | tie |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.668 | 0.682 | 0.727 | 0.751 | 0.723 | 0.782 | 0.737 | 0.806 | 0.751 | +0.000 | 0.95 | tie |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 28.0% | 30.1% | 33.6% | 32.2% | 32.2% | 35.6% | 33.9% | 35.3% | 34.6% | -0.017 | 0.61 | tie |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.014 | 0.014 | 0.015 | 0.014 | 0.014 | 0.015 | 0.015 | 0.015 | 0.015 | +0.001 | 0.65 | tie |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | -0.683 | 6.5e-31 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.419 | 8.311 | 8.761 | 9.253 | 8.907 | 8.903 | 8.588 | 9.522 | 9.284 | +2.242 | 1.8e-14 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.325 | 0.331 | 0.343 | 0.357 | 0.340 | 0.344 | 0.345 | 0.362 | 0.360 | +0.103 | 2.6e-17 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.369 | 5.377 | 5.414 | 5.432 | 5.404 | 5.385 | 5.413 | 5.412 | 5.423 | +0.986 | 1.3e-31 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.661 | 1.736 | 1.773 | 1.731 | 1.705 | 1.754 | 1.794 | 1.742 | 1.768 | -0.179 | 3.9e-13 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.325 | 0.331 | 0.343 | 0.357 | 0.340 | 0.344 | 0.345 | 0.362 | 0.360 | +0.103 | 2.6e-17 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.887 | 2.893 | 2.903 | 2.907 | 2.896 | 2.896 | 2.903 | 2.902 | 2.907 | +0.155 | 8.9e-14 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.325 | 4.313 | 4.293 | 4.291 | 4.301 | 4.276 | 4.290 | 4.272 | 4.285 | +0.005 | 1.5e-05 | better |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.204 | 0.208 | 0.222 | 0.230 | 0.221 | 0.239 | 0.225 | 0.247 | 0.230 | -0.000 | 0.95 | tie |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.335 | 3.580 | 3.635 | 3.464 | 3.403 | 3.469 | 3.704 | 3.420 | 3.632 | -0.497 | 1e-14 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.577 | 3.616 | 3.626 | 3.672 | 3.560 | 3.505 | 3.555 | 3.510 | 3.618 | +1.674 | 3.9e-13 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 21.9% | 21.6% | 21.5% | 21.7% | 21.8% | 20.6% | 21.8% | 20.8% | 22.2% | +0.033 | 1.7e-08 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.841 | 1.872 | 1.903 | 1.940 | 1.887 | 1.796 | 1.899 | 1.799 | 1.918 | +0.569 | 7.8e-33 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.194 | 3.093 | 3.363 | 3.675 | 3.484 | 3.453 | 3.180 | 3.817 | 3.619 | +2.083 | 1.8e-25 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 131.672 | 131.859 | 132.776 | 133.216 | 132.540 | 132.075 | 132.743 | 132.724 | 132.996 | +24.193 | 1.3e-31 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 11.358 | 11.314 | 11.161 | 11.124 | 11.199 | 11.125 | 11.172 | 11.092 | 11.150 | -0.327 | 4.5e-12 | worse |
| decision time ms | 0.020 | 0.025 | 0.028 | 0.020 | 0.023 | 0.025 | 2.014 | 21.451 | 22.342 | 23.080 | 22.359 | 22.178 | 22.206 | 22.184 | 21.419 | 21.410 | +19.437 | 1.2e-47 | worse |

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
| C | 5.060 | 0.968 | 5.405 |
| C_ens5 | 5.039 | 0.931 | 5.238 |
| C_br15_ens5 | 5.038 | 0.914 | 5.224 |
| C_sw15_ens5 | 5.072 | 0.924 | 5.331 |
| C_br15 | 5.020 | 0.944 | 5.392 |
| C_br15_seed0 | 4.942 | 0.860 | 5.346 |
| C_br15_seed4 | 4.951 | 0.917 | 5.215 |
| C_sw15_seed0 | 5.012 | 0.842 | 5.379 |
| C_sw15_seed4 | 4.988 | 0.926 | 5.242 |

## Weak-spot check per variant on v1_val, external, v1_test (n=289): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| C | 3.383 | 14.541 | 3.852 | 1.160 | 14/14 | 1 |
| C_ens5 | 3.310 | 14.485 | 3.770 | 1.102 | 13/14 | 4 |
| C_br15_ens5 | 3.298 | 14.557 | 3.746 | 1.103 | 14/14 | 2 |
| C_sw15_ens5 | 3.344 | 14.523 | 3.806 | 1.132 | 14/14 | 0 |
| C_br15 | 3.359 | 14.558 | 3.820 | 1.146 | 14/14 | 0 |
| C_br15_seed0 | 3.288 | 14.452 | 3.761 | 1.055 | 13/14 | 2 |
| C_br15_seed4 | 3.275 | 14.476 | 3.740 | 1.053 | 14/14 | 2 |
| C_sw15_seed0 | 3.308 | 14.509 | 3.772 | 1.088 | 14/14 | 0 |
| C_sw15_seed4 | 3.296 | 14.484 | 3.761 | 1.077 | 14/14 | 0 |

## Secondary metrics, pooled means (QoE with switch weight k counts the smoothness penalty k times)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | C | C_ens5 | C_br15_ens5 | C_sw15_ens5 | C_br15 | C_br15_seed0 | C_br15_seed4 | C_sw15_seed0 | C_sw15_seed4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.108 | 3.339 | 3.453 | 3.324 | 3.244 | 3.393 | 3.516 | 3.358 | 3.436 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.668 | 0.682 | 0.727 | 0.751 | 0.723 | 0.782 | 0.737 | 0.806 | 0.751 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.280 | 0.301 | 0.336 | 0.322 | 0.322 | 0.356 | 0.339 | 0.353 | 0.346 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.335 | 3.580 | 3.635 | 3.464 | 3.403 | 3.469 | 3.704 | 3.420 | 3.632 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.419 | 8.311 | 8.761 | 9.253 | 8.907 | 8.903 | 8.588 | 9.522 | 9.284 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.325 | 0.331 | 0.343 | 0.357 | 0.340 | 0.344 | 0.345 | 0.362 | 0.360 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.194 | 3.093 | 3.363 | 3.675 | 3.484 | 3.453 | 3.180 | 3.817 | 3.619 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.369 | 5.377 | 5.414 | 5.432 | 5.404 | 5.385 | 5.413 | 5.412 | 5.423 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.648 | 2.650 | 2.652 | 2.657 | 2.649 | 2.642 | 2.651 | 2.648 | 2.654 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.145 | -0.379 | -0.470 | -0.334 | -0.264 | -0.439 | -0.537 | -0.394 | -0.460 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.637 | 1.633 | 1.639 | 1.647 | 1.640 | 1.646 | 1.636 | 1.648 | 1.634 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 3.058 | 2.979 | 2.955 | 2.987 | 3.018 | 2.944 | 2.930 | 2.946 | 2.936 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.408 | 2.317 | 2.269 | 2.273 | 2.338 | 2.256 | 2.241 | 2.223 | 2.217 |

## Secondary weak spots per variant (pooled Wilcoxon, BH over metrics x competitors)

| variant | QoE fails | significantly worse | worse mean, not significant |
|---|---|---|---|
| C | 1 | 13 | 3 |
| C_ens5 | 4 | 13 | 8 |
| C_br15_ens5 | 2 | 14 | 11 |
| C_sw15_ens5 | 0 | 14 | 12 |
| C_br15 | 0 | 14 | 8 |
| C_br15_seed0 | 2 | 18 | 8 |
| C_br15_seed4 | 2 | 14 | 11 |
| C_sw15_seed0 | 0 | 17 | 10 |
| C_sw15_seed4 | 0 | 15 | 13 |

### C: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.027
* secondary, significantly worse: switches vs dashjs_throughput: +2.879 (p 3.7e-25)
* secondary, significantly worse: switches vs hlsjs: +6.225 (p 1.9e-39)
* secondary, significantly worse: switches vs festive: +4.952 (p 3.1e-41)
* secondary, significantly worse: switches vs robustmpc: +2.242 (p 1.7e-14)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.099 (p 1.9e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.216 (p 6.4e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.286 (p 2.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.103 (p 2.3e-17)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.924 (p 2.1e-21)
* secondary, significantly worse: oscillations vs hlsjs: +3.097 (p 1.6e-37)
* secondary, significantly worse: oscillations vs festive: +2.972 (p 4.8e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.083 (p 1.7e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.193 (p 1.3e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.136 (p 0.63)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.067 (p 0.81)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.298 (p 0.15)

### C_ens5: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.050
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.008
* scenario norway_3g:metro: -6.003 vs best competitor -5.991
* secondary, significantly worse: switches vs dashjs_throughput: +2.772 (p 7.1e-26)
* secondary, significantly worse: switches vs hlsjs: +6.118 (p 2.2e-39)
* secondary, significantly worse: switches vs festive: +4.844 (p 4.7e-41)
* secondary, significantly worse: switches vs robustmpc: +2.135 (p 4.8e-15)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.105 (p 1e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.222 (p 1.1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.292 (p 4.2e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.109 (p 9.9e-18)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.824 (p 7.3e-22)
* secondary, significantly worse: oscillations vs hlsjs: +2.997 (p 3.3e-38)
* secondary, significantly worse: oscillations vs festive: +2.872 (p 1.3e-37)
* secondary, significantly worse: oscillations vs robustmpc: +1.983 (p 6.1e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.185 (p 1.1e-06)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.021 (p 0.73)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.366 (p 0.64)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.014 (p 0.65)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.014 (p 0.66)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.003 (p 0.94)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.117 (p 0.42)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.312 (p 0.66)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.190 (p 0.16)

### C_br15_ens5: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.009
* secondary, significantly worse: switches vs dashjs_throughput: +3.221 (p 4.7e-28)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.640 (p 0.019)
* secondary, significantly worse: switches vs hlsjs: +6.567 (p 1.3e-39)
* secondary, significantly worse: switches vs festive: +5.294 (p 4.4e-42)
* secondary, significantly worse: switches vs robustmpc: +2.585 (p 1.6e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.117 (p 1.8e-30)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.234 (p 7.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.304 (p 9.1e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.121 (p 2.7e-21)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.093 (p 2.8e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.266 (p 3.5e-39)
* secondary, significantly worse: oscillations vs festive: +3.142 (p 1.9e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.253 (p 6.8e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.148 (p 3.3e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.135 (p 0.47)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.018 (p 0.83)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.480 (p 0.18)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.059 (p 0.17)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.003 (p 0.92)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.035 (p 0.18)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.028 (p 0.32)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.048 (p 0.079)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.038 (p 0.19)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.171 (p 0.11)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.367 (p 0.35)

### C_sw15_ens5: failed checks

* none
* secondary, significantly worse: switches vs dashjs_throughput: +3.713 (p 3.4e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.131 (p 0.0022)
* secondary, significantly worse: switches vs hlsjs: +7.059 (p 4.5e-40)
* secondary, significantly worse: switches vs festive: +5.785 (p 1.5e-42)
* secondary, significantly worse: switches vs robustmpc: +3.076 (p 1.8e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.131 (p 5.7e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.248 (p 4.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.318 (p 6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.135 (p 1.8e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.405 (p 2.1e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.578 (p 1.5e-38)
* secondary, significantly worse: oscillations vs festive: +3.453 (p 2.6e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.564 (p 2.1e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.130 (p 0.0001)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.006 (p 0.99)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.351 (p 0.49)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.083 (p 0.093)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.43)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.62)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.42)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.000 (p 0.57)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.196 (p 1)
* secondary, worse mean (n.s.): switches vs bola: +0.218 (p 0.31)
* secondary, worse mean (n.s.): oscillations vs bola: +0.104 (p 0.33)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.291 (p 0.15)

### C_br15: failed checks

* none
* secondary, significantly worse: switches vs dashjs_throughput: +3.367 (p 5.8e-28)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.785 (p 0.015)
* secondary, significantly worse: switches vs hlsjs: +6.713 (p 6.5e-40)
* secondary, significantly worse: switches vs festive: +5.439 (p 3.9e-42)
* secondary, significantly worse: switches vs robustmpc: +2.730 (p 9.9e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.115 (p 2.3e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.231 (p 3.9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.301 (p 9.5e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.118 (p 5.6e-22)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.215 (p 6.2e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.388 (p 6e-39)
* secondary, significantly worse: oscillations vs festive: +3.263 (p 2.5e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.374 (p 5.1e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.157 (p 2e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.272 (p 0.56)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.055 (p 0.29)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.44)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.42)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.135 (p 0.78)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.100 (p 0.25)

### C_br15_seed0: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.012
* scenario norway_3g:metro: -6.077 vs best competitor -5.991
* secondary, significantly worse: stall events vs robustmpc: +0.114 (p 0.023)
* secondary, significantly worse: sessions with a stall vs bola: +0.055 (p 0.03)
* secondary, significantly worse: sessions with a stall vs festive: +0.069 (p 0.013)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.059 (p 0.034)
* secondary, significantly worse: switches vs dashjs_throughput: +3.363 (p 5.8e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.782 (p 0.0099)
* secondary, significantly worse: switches vs hlsjs: +6.709 (p 2.8e-40)
* secondary, significantly worse: switches vs festive: +5.436 (p 1.4e-42)
* secondary, significantly worse: switches vs robustmpc: +2.727 (p 6.9e-20)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.118 (p 1.3e-30)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.235 (p 7.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.305 (p 8.9e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.122 (p 5.4e-22)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.183 (p 7e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.356 (p 1.6e-38)
* secondary, significantly worse: oscillations vs festive: +3.232 (p 3.9e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.343 (p 4.7e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.176 (p 1.6e-06)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.075 (p 0.28)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.421 (p 0.1)
* secondary, worse mean (n.s.): stall events vs bola: +0.031 (p 0.62)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.024 (p 0.38)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.048 (p 0.074)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.005 (p 0.08)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.201 (p 0.38)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.069 (p 0.24)

### C_br15_seed4: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.001
* secondary, significantly worse: longest stall s vs bola: +0.240 (p 0.033)
* secondary, significantly worse: switches vs dashjs_throughput: +3.048 (p 9.1e-27)
* secondary, significantly worse: switches vs hlsjs: +6.394 (p 8.9e-40)
* secondary, significantly worse: switches vs festive: +5.121 (p 4.8e-42)
* secondary, significantly worse: switches vs robustmpc: +2.412 (p 4.7e-17)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.119 (p 3.6e-30)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.235 (p 8.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.305 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.122 (p 2.5e-21)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.910 (p 1.2e-22)
* secondary, significantly worse: oscillations vs hlsjs: +3.083 (p 4.7e-39)
* secondary, significantly worse: oscillations vs festive: +2.958 (p 2.8e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.069 (p 4.4e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.149 (p 1.6e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.198 (p 0.27)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.081 (p 0.96)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.543 (p 0.11)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.069 (p 0.1)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.007 (p 0.83)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.038 (p 0.13)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.031 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.052 (p 0.051)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.042 (p 0.14)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.436 (p 0.21)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.467 (p 0.051)

### C_sw15_seed0: failed checks

* none
* secondary, significantly worse: stall events vs robustmpc: +0.138 (p 0.0095)
* secondary, significantly worse: sessions with a stall vs bola: +0.052 (p 0.045)
* secondary, significantly worse: sessions with a stall vs festive: +0.066 (p 0.024)
* secondary, significantly worse: switches vs dashjs_throughput: +3.983 (p 2e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.401 (p 0.00037)
* secondary, significantly worse: switches vs hlsjs: +7.329 (p 1.3e-40)
* secondary, significantly worse: switches vs festive: +6.055 (p 3e-43)
* secondary, significantly worse: switches vs robustmpc: +3.346 (p 7.1e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.136 (p 1.2e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.253 (p 2.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.323 (p 4.2e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.139 (p 4.2e-25)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.547 (p 4.5e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.720 (p 8.5e-39)
* secondary, significantly worse: oscillations vs festive: +3.595 (p 1.4e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.706 (p 2.9e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.150 (p 1.6e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.040 (p 0.39)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.385 (p 0.12)
* secondary, worse mean (n.s.): stall events vs bola: +0.055 (p 0.34)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.021 (p 0.46)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.045 (p 0.1)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.055 (p 0.061)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.152 (p 0.62)
* secondary, worse mean (n.s.): switches vs bola: +0.488 (p 0.12)
* secondary, worse mean (n.s.): oscillations vs bola: +0.246 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.433 (p 0.062)

### C_sw15_seed4: failed checks

* none
* secondary, significantly worse: sessions with a stall vs festive: +0.059 (p 0.029)
* secondary, significantly worse: switches vs dashjs_throughput: +3.744 (p 4.6e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.163 (p 0.0013)
* secondary, significantly worse: switches vs hlsjs: +7.090 (p 2.6e-40)
* secondary, significantly worse: switches vs festive: +5.817 (p 4.7e-43)
* secondary, significantly worse: switches vs robustmpc: +3.107 (p 6.6e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 6.5e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.250 (p 5.9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.321 (p 1.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.137 (p 1.7e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.349 (p 2.1e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.522 (p 5.9e-39)
* secondary, significantly worse: oscillations vs festive: +3.398 (p 2.2e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.509 (p 6.6e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.139 (p 8e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.118 (p 0.46)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.001 (p 0.83)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.463 (p 0.15)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.083 (p 0.05)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.014 (p 0.61)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.045 (p 0.085)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.038 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.048 (p 0.077)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.169 (p 0.14)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.364 (p 0.43)
* secondary, worse mean (n.s.): switches vs bola: +0.249 (p 0.22)
* secondary, worse mean (n.s.): oscillations vs bola: +0.048 (p 0.25)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.235 (p 0.12)
