# v3 development run v3_d10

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
| C | 14.541 | 3.852 | 1.160 | 3.383 |
| C_br7 | **14.558** | 3.858 | **1.167** | **3.390** |
| C_br15 | 14.558 | 3.820 | 1.146 | 3.359 |
| C_tr015 | 14.558 | **3.859** | 1.119 | 3.375 |
| C_sw15 | 14.513 | 3.853 | 1.080 | 3.357 |
| C_br7_tr025 | 14.463 | 3.843 | 1.159 | 3.374 |
| C_seed0 | 14.442 | 3.793 | 1.073 | 3.314 |
| C_seed1 | 14.511 | 3.799 | 1.153 | 3.346 |
| C_seed2 | 14.554 | 3.783 | 1.161 | 3.340 |
| C_seed4 | 14.449 | 3.753 | 1.061 | 3.285 |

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
| C_br7 | 14.675 | 14.417 | 12.009 | 12.418 | 0.590 | -1.390 | 6.962 | -1.885 | -5.989 | 0.637 | 11.758 | 12.887 | 8.939 | -0.882 |
| C_br15 | 14.675 | 14.417 | 12.009 | 12.413 | 0.261 | -1.471 | 6.968 | -1.919 | -5.980 | 0.627 | 11.758 | 12.878 | 8.939 | -0.912 |
| C_tr015 | 14.675 | 14.417 | 11.938 | 12.416 | 0.578 | -1.400 | 6.841 | -1.903 | -5.948 | 0.610 | 11.763 | 12.878 | 8.884 | -0.871 |
| C_sw15 | 14.594 | 14.417 | 12.011 | 12.420 | 0.573 | -1.503 | 6.786 | -1.863 | -5.984 | 0.633 | 11.699 | 12.887 | 8.844 | -0.882 |
| C_br7_tr025 | 14.542 | 14.368 | 12.043 | 12.392 | 0.591 | -1.390 | 6.943 | -1.885 | -5.990 | 0.642 | 11.656 | 12.868 | 8.633 | -0.879 |
| C_seed0 | 14.542 | 14.321 | 11.943 | 12.380 | 0.583 | -1.418 | 6.833 | -1.985 | -6.088 | 0.642 | 11.566 | 12.735 | 8.486 | -0.930 |
| C_seed1 | 14.577 | 14.433 | 12.012 | 12.340 | 0.590 | -1.450 | 6.971 | -1.928 | -5.960 | 0.628 | 11.684 | 12.853 | 8.579 | -0.929 |
| C_seed2 | 14.645 | 14.445 | 11.991 | 12.196 | 0.569 | -1.422 | 6.936 | -1.908 | -5.879 | 0.623 | 11.661 | 12.809 | 8.631 | -0.896 |
| C_seed4 | 14.542 | 14.337 | 12.009 | 12.172 | 0.278 | -1.384 | 6.750 | -2.003 | -5.962 | 0.618 | 11.640 | 12.807 | 8.725 | -0.914 |

C: above the best competitor in 14/14 scenarios
C_br7: above the best competitor in 14/14 scenarios
C_br15: above the best competitor in 14/14 scenarios
C_tr015: above the best competitor in 14/14 scenarios
C_sw15: above the best competitor in 14/14 scenarios
C_br7_tr025: above the best competitor in 14/14 scenarios
C_seed0: above the best competitor in 13/14 scenarios (not in: norway_3g:metro)
C_seed1: above the best competitor in 14/14 scenarios
C_seed2: above the best competitor in 14/14 scenarios
C_seed4: above the best competitor in 14/14 scenarios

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
| C_br7 | 3.390 | 0.205 | -1.987 | -7.578 |
| C_br15 | 3.359 | 0.164 | -2.090 | -7.633 |
| C_tr015 | 3.375 | 0.221 | -1.998 | -7.568 |
| C_sw15 | 3.357 | 0.209 | -2.084 | -7.619 |
| C_br7_tr025 | 3.374 | 0.205 | -1.987 | -7.588 |
| C_seed0 | 3.314 | 0.171 | -2.189 | -7.619 |
| C_seed1 | 3.346 | 0.194 | -2.452 | -7.789 |
| C_seed2 | 3.340 | 0.169 | -2.089 | -7.834 |
| C_seed4 | 3.285 | 0.148 | -2.191 | -7.857 |

C CVaR10 minus each competitor's: dashjs_throughput +2.732, bola +1.033, dashjs_dynamic +2.992, bba0 +44.649, hlsjs +10.033, festive +1.968, robustmpc +0.606

## Every benchmark metric, pooled (mean per session; last columns: C vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | C | C_br7 | C_br15 | C_tr015 | C_sw15 | C_br7_tr025 | C_seed0 | C_seed1 | C_seed2 | C_seed4 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.383 | 3.390 | 3.359 | 3.375 | 3.357 | 3.374 | 3.314 | 3.346 | 3.340 | 3.285 | +1.062 | 2.5e-32 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.598 | 4.612 | 4.606 | 4.601 | 4.601 | 4.590 | 4.559 | 4.589 | 4.591 | 4.574 | +0.932 | 8.2e-32 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.145 | -0.159 | -0.264 | -0.188 | -0.259 | -0.159 | -0.305 | -0.267 | -0.294 | -0.463 | +1.442 | 4.9e-26 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.637 | 1.642 | 1.640 | 1.638 | 1.631 | 1.640 | 1.641 | 1.637 | 1.636 | 1.627 | +0.122 | 5.3e-13 | better |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.658 | 6.674 | 6.671 | 6.658 | 6.672 | 6.669 | 6.638 | 6.647 | 6.647 | 6.623 | +0.845 | 2.5e-32 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.648 | 2.650 | 2.649 | 2.645 | 2.652 | 2.650 | 2.641 | 2.650 | 2.653 | 2.648 | +0.116 | 1.8e-18 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.369 | 5.396 | 5.404 | 5.384 | 5.419 | 5.370 | 5.344 | 5.381 | 5.383 | 5.380 | +0.986 | 1.3e-31 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.531 | 0.545 | 0.551 | 0.534 | 0.554 | 0.543 | 0.539 | 0.536 | 0.536 | 0.533 | +0.066 | 3.8e-27 | better |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 36.4% | 36.6% | 36.8% | 36.4% | 37.0% | 36.5% | 36.4% | 36.4% | 36.4% | 36.5% | +0.032 | 2e-07 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.108 | 3.138 | 3.244 | 3.158 | 3.234 | 3.114 | 3.237 | 3.229 | 3.260 | 3.423 | +0.136 | 0.65 | tie |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.668 | 0.685 | 0.723 | 0.675 | 0.685 | 0.682 | 0.730 | 0.702 | 0.689 | 0.706 | +0.000 | 0.95 | tie |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 28.0% | 29.8% | 32.2% | 28.4% | 29.8% | 29.1% | 32.2% | 29.4% | 30.8% | 31.5% | -0.017 | 0.61 | tie |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.014 | 0.014 | 0.014 | 0.014 | 0.014 | 0.014 | 0.014 | 0.014 | 0.014 | 0.015 | +0.001 | 0.65 | tie |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | -0.683 | 6.5e-31 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.419 | 8.810 | 8.907 | 8.516 | 9.540 | 8.799 | 8.453 | 8.415 | 8.498 | 8.194 | +2.242 | 1.8e-14 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.325 | 0.335 | 0.340 | 0.333 | 0.360 | 0.333 | 0.328 | 0.335 | 0.333 | 0.332 | +0.103 | 2.6e-17 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.369 | 5.396 | 5.404 | 5.384 | 5.419 | 5.370 | 5.344 | 5.381 | 5.383 | 5.380 | +0.986 | 1.3e-31 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.661 | 1.670 | 1.705 | 1.677 | 1.702 | 1.663 | 1.703 | 1.700 | 1.710 | 1.763 | -0.179 | 3.9e-13 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.325 | 0.335 | 0.340 | 0.333 | 0.360 | 0.333 | 0.328 | 0.335 | 0.333 | 0.332 | +0.103 | 2.6e-17 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.887 | 2.893 | 2.896 | 2.889 | 2.899 | 2.892 | 2.886 | 2.891 | 2.894 | 2.893 | +0.155 | 8.9e-14 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.325 | 4.317 | 4.301 | 4.320 | 4.314 | 4.319 | 4.298 | 4.314 | 4.313 | 4.304 | +0.005 | 1.5e-05 | better |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.204 | 0.210 | 0.221 | 0.206 | 0.210 | 0.208 | 0.223 | 0.215 | 0.211 | 0.216 | -0.000 | 0.95 | tie |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.335 | 3.348 | 3.403 | 3.373 | 3.429 | 3.329 | 3.378 | 3.436 | 3.506 | 3.642 | -0.497 | 1e-14 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.577 | 3.570 | 3.560 | 3.611 | 3.542 | 3.548 | 3.480 | 3.676 | 3.604 | 3.573 | +1.674 | 3.9e-13 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 21.9% | 21.9% | 21.8% | 21.8% | 22.3% | 22.0% | 20.7% | 21.5% | 21.2% | 22.0% | +0.033 | 1.7e-08 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.841 | 1.867 | 1.887 | 1.842 | 1.893 | 1.806 | 1.775 | 1.933 | 1.886 | 1.877 | +0.569 | 7.8e-33 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.194 | 3.426 | 3.484 | 3.194 | 3.913 | 3.408 | 3.125 | 3.183 | 3.142 | 2.927 | +2.083 | 1.8e-25 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 131.672 | 132.330 | 132.540 | 132.042 | 132.896 | 131.685 | 131.063 | 131.973 | 132.013 | 131.938 | +24.193 | 1.3e-31 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 11.358 | 11.251 | 11.199 | 11.332 | 11.216 | 11.281 | 11.278 | 11.301 | 11.309 | 11.320 | -0.327 | 4.5e-12 | worse |
| decision time ms | 0.008 | 0.010 | 0.011 | 0.008 | 0.009 | 0.010 | 0.932 | 9.676 | 9.745 | 9.965 | 9.676 | 9.685 | 9.755 | 9.681 | 9.661 | 9.671 | 9.680 | +8.743 | 1.2e-47 | worse |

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
| C_br7 | 5.076 | 0.970 | 5.411 |
| C_br15 | 5.020 | 0.944 | 5.392 |
| C_tr015 | 5.058 | 0.976 | 5.367 |
| C_sw15 | 5.010 | 0.964 | 5.367 |
| C_br7_tr025 | 5.039 | 0.954 | 5.412 |
| C_seed0 | 4.979 | 0.891 | 5.354 |
| C_seed1 | 5.051 | 0.908 | 5.375 |
| C_seed2 | 5.068 | 0.935 | 5.306 |
| C_seed4 | 4.968 | 0.924 | 5.224 |

## Weak-spot check per variant on v1_val, external, v1_test (n=289): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| C | 3.383 | 14.541 | 3.852 | 1.160 | 14/14 | 1 |
| C_br7 | 3.390 | 14.558 | 3.858 | 1.167 | 14/14 | 1 |
| C_br15 | 3.359 | 14.558 | 3.820 | 1.146 | 14/14 | 0 |
| C_tr015 | 3.375 | 14.558 | 3.859 | 1.119 | 14/14 | 1 |
| C_sw15 | 3.357 | 14.513 | 3.853 | 1.080 | 14/14 | 0 |
| C_br7_tr025 | 3.374 | 14.463 | 3.843 | 1.159 | 14/14 | 1 |
| C_seed0 | 3.314 | 14.442 | 3.793 | 1.073 | 13/14 | 3 |
| C_seed1 | 3.346 | 14.511 | 3.799 | 1.153 | 14/14 | 2 |
| C_seed2 | 3.340 | 14.554 | 3.783 | 1.161 | 14/14 | 3 |
| C_seed4 | 3.285 | 14.449 | 3.753 | 1.061 | 14/14 | 3 |

## Secondary metrics, pooled means (QoE with switch weight k counts the smoothness penalty k times)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | C | C_br7 | C_br15 | C_tr015 | C_sw15 | C_br7_tr025 | C_seed0 | C_seed1 | C_seed2 | C_seed4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.108 | 3.138 | 3.244 | 3.158 | 3.234 | 3.114 | 3.237 | 3.229 | 3.260 | 3.423 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.668 | 0.685 | 0.723 | 0.675 | 0.685 | 0.682 | 0.730 | 0.702 | 0.689 | 0.706 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.280 | 0.298 | 0.322 | 0.284 | 0.298 | 0.291 | 0.322 | 0.294 | 0.308 | 0.315 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.335 | 3.348 | 3.403 | 3.373 | 3.429 | 3.329 | 3.378 | 3.436 | 3.506 | 3.642 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.419 | 8.810 | 8.907 | 8.516 | 9.540 | 8.799 | 8.453 | 8.415 | 8.498 | 8.194 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.325 | 0.335 | 0.340 | 0.333 | 0.360 | 0.333 | 0.328 | 0.335 | 0.333 | 0.332 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.194 | 3.426 | 3.484 | 3.194 | 3.913 | 3.408 | 3.125 | 3.183 | 3.142 | 2.927 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.369 | 5.396 | 5.404 | 5.384 | 5.419 | 5.370 | 5.344 | 5.381 | 5.383 | 5.380 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.648 | 2.650 | 2.649 | 2.645 | 2.652 | 2.650 | 2.641 | 2.650 | 2.653 | 2.648 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.145 | -0.159 | -0.264 | -0.188 | -0.259 | -0.159 | -0.305 | -0.267 | -0.294 | -0.463 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.637 | 1.642 | 1.640 | 1.638 | 1.631 | 1.640 | 1.641 | 1.637 | 1.636 | 1.627 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 3.058 | 3.055 | 3.018 | 3.042 | 2.997 | 3.041 | 2.986 | 3.011 | 3.007 | 2.953 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.408 | 2.384 | 2.338 | 2.377 | 2.276 | 2.375 | 2.330 | 2.340 | 2.342 | 2.289 |

## Secondary weak spots per variant (pooled Wilcoxon, BH over metrics x competitors)

| variant | QoE fails | significantly worse | worse mean, not significant |
|---|---|---|---|
| C | 1 | 13 | 3 |
| C_br7 | 1 | 14 | 5 |
| C_br15 | 0 | 14 | 8 |
| C_tr015 | 1 | 13 | 4 |
| C_sw15 | 0 | 15 | 6 |
| C_br7_tr025 | 1 | 14 | 5 |
| C_seed0 | 3 | 13 | 8 |
| C_seed1 | 2 | 13 | 5 |
| C_seed2 | 3 | 13 | 8 |
| C_seed4 | 3 | 13 | 10 |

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

### C_br7: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.029
* secondary, significantly worse: switches vs dashjs_throughput: +3.270 (p 6.6e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.689 (p 0.027)
* secondary, significantly worse: switches vs hlsjs: +6.616 (p 1e-39)
* secondary, significantly worse: switches vs festive: +5.343 (p 4.6e-42)
* secondary, significantly worse: switches vs robustmpc: +2.633 (p 1.7e-17)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.109 (p 2.4e-28)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.226 (p 5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.296 (p 1.5e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.113 (p 5.9e-20)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.156 (p 1.1e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.329 (p 1.2e-38)
* secondary, significantly worse: oscillations vs festive: +3.204 (p 5.3e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.315 (p 1e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.166 (p 1.1e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.166 (p 0.86)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.017 (p 0.85)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.010 (p 0.78)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.080 (p 0.9)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.042 (p 0.34)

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

### C_tr015: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.016
* secondary, significantly worse: switches vs dashjs_throughput: +2.976 (p 9.3e-26)
* secondary, significantly worse: switches vs hlsjs: +6.322 (p 2.3e-39)
* secondary, significantly worse: switches vs festive: +5.048 (p 3.3e-41)
* secondary, significantly worse: switches vs robustmpc: +2.339 (p 5.7e-15)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.107 (p 9.4e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.223 (p 6e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.294 (p 3.2e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.110 (p 2.7e-18)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.924 (p 3.5e-22)
* secondary, significantly worse: oscillations vs hlsjs: +3.097 (p 7.2e-38)
* secondary, significantly worse: oscillations vs festive: +2.972 (p 3.4e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.083 (p 1.4e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.178 (p 7.9e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.185 (p 0.96)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.007 (p 0.91)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.105 (p 0.98)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.394 (p 0.12)

### C_sw15: failed checks

* none
* secondary, significantly worse: switches vs dashjs_throughput: +4.000 (p 1.9e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.419 (p 0.0005)
* secondary, significantly worse: switches vs hlsjs: +7.346 (p 3.2e-40)
* secondary, significantly worse: switches vs festive: +6.073 (p 3.3e-43)
* secondary, significantly worse: switches vs robustmpc: +3.363 (p 4.2e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 2e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.251 (p 3.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.321 (p 1.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.138 (p 1.1e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.644 (p 4.1e-28)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.529 (p 0.047)
* secondary, significantly worse: oscillations vs hlsjs: +3.817 (p 6.3e-39)
* secondary, significantly worse: oscillations vs festive: +3.692 (p 1e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.803 (p 1.9e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.143 (p 3.5e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.262 (p 0.86)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.017 (p 0.75)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.010 (p 0.75)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.161 (p 0.9)
* secondary, worse mean (n.s.): switches vs bola: +0.505 (p 0.13)
* secondary, worse mean (n.s.): oscillations vs bola: +0.343 (p 0.12)

### C_br7_tr025: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.031
* secondary, significantly worse: switches vs dashjs_throughput: +3.260 (p 1.8e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.678 (p 0.026)
* secondary, significantly worse: switches vs hlsjs: +6.606 (p 7.6e-40)
* secondary, significantly worse: switches vs festive: +5.332 (p 1.4e-42)
* secondary, significantly worse: switches vs robustmpc: +2.623 (p 6.6e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.107 (p 7.7e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.224 (p 5.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.294 (p 1.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.111 (p 9.3e-20)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.138 (p 8.2e-24)
* secondary, significantly worse: oscillations vs hlsjs: +3.311 (p 5.1e-38)
* secondary, significantly worse: oscillations vs festive: +3.187 (p 1.1e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.298 (p 2e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.192 (p 5.9e-07)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.142 (p 0.69)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.014 (p 0.88)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.003 (p 0.93)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.061 (p 0.76)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.024 (p 0.32)

### C_seed0: failed checks

* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.014
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.012
* scenario norway_3g:metro: -6.088 vs best competitor -5.991
* secondary, significantly worse: switches vs dashjs_throughput: +2.913 (p 1.8e-27)
* secondary, significantly worse: switches vs hlsjs: +6.260 (p 4.5e-40)
* secondary, significantly worse: switches vs festive: +4.986 (p 9.7e-42)
* secondary, significantly worse: switches vs robustmpc: +2.277 (p 1.5e-16)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.102 (p 2.3e-28)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.219 (p 1.1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.289 (p 1.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.105 (p 6e-19)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.855 (p 1.3e-21)
* secondary, significantly worse: oscillations vs hlsjs: +3.028 (p 1.1e-37)
* secondary, significantly worse: oscillations vs festive: +2.903 (p 2.8e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.014 (p 3.7e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.218 (p 8.2e-08)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.265 (p 0.63)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.062 (p 0.19)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.42)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.64)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.42)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.110 (p 1)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.332 (p 0.11)

### C_seed1: failed checks

* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.048
* scenario norway_3g:tram per-session vs bola: won 48/107, median -0.010
* secondary, significantly worse: switches vs dashjs_throughput: +2.875 (p 1.1e-25)
* secondary, significantly worse: switches vs hlsjs: +6.221 (p 2.8e-39)
* secondary, significantly worse: switches vs festive: +4.948 (p 2.6e-41)
* secondary, significantly worse: switches vs robustmpc: +2.239 (p 3.2e-15)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.109 (p 3.7e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.226 (p 1.1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.296 (p 4.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.113 (p 5.5e-19)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.913 (p 1.3e-22)
* secondary, significantly worse: oscillations vs hlsjs: +3.087 (p 7.1e-38)
* secondary, significantly worse: oscillations vs festive: +2.962 (p 1.8e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.073 (p 2.1e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.181 (p 9.3e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.257 (p 0.9)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.035 (p 0.46)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.007 (p 0.86)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.168 (p 0.97)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.294 (p 0.11)

### C_seed2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.036
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.010
* secondary, significantly worse: switches vs dashjs_throughput: +2.958 (p 1e-26)
* secondary, significantly worse: switches vs hlsjs: +6.304 (p 1.9e-39)
* secondary, significantly worse: switches vs festive: +5.031 (p 4.3e-41)
* secondary, significantly worse: switches vs robustmpc: +2.322 (p 5.3e-16)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.107 (p 4e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.224 (p 6.7e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.294 (p 3.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.110 (p 5.8e-17)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.872 (p 1.3e-22)
* secondary, significantly worse: oscillations vs hlsjs: +3.045 (p 5e-38)
* secondary, significantly worse: oscillations vs festive: +2.920 (p 1.6e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.031 (p 2.4e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.179 (p 4.6e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.287 (p 0.91)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.021 (p 0.58)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.007 (p 0.84)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.021 (p 0.5)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.010 (p 0.79)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.042 (p 0.86)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.238 (p 1)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.377 (p 0.086)

### C_seed4: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.049
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.008
* secondary, significantly worse: switches vs dashjs_throughput: +2.654 (p 3.1e-24)
* secondary, significantly worse: switches vs hlsjs: +6.000 (p 1.1e-39)
* secondary, significantly worse: switches vs festive: +4.727 (p 3.9e-41)
* secondary, significantly worse: switches vs robustmpc: +2.017 (p 1.5e-14)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.106 (p 1.4e-28)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.223 (p 1.1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.293 (p 3.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.109 (p 1.6e-18)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.657 (p 1.5e-19)
* secondary, significantly worse: oscillations vs hlsjs: +2.830 (p 4.6e-38)
* secondary, significantly worse: oscillations vs festive: +2.706 (p 2.9e-37)
* secondary, significantly worse: oscillations vs robustmpc: +1.817 (p 9.3e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.182 (p 1.6e-06)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.105 (p 0.75)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.451 (p 0.42)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.038 (p 0.33)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.014 (p 0.59)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.007 (p 0.8)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.028 (p 0.32)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.54)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.178 (p 0.13)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.374 (p 0.44)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.073 (p 0.29)
