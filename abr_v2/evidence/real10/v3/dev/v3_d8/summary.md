# v3 development run v3_d8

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
| B | 14.530 | **3.824** | **1.143** | **3.359** |
| hr01 | 14.507 | 3.771 | 1.115 | 3.316 |
| hr02 | 14.541 | 3.757 | 1.082 | 3.297 |
| hr03 | 14.531 | 3.720 | 1.047 | 3.262 |
| hr05 | 11.442 | 2.699 | 0.767 | 2.404 |
| hr02_calm | 14.530 | 3.802 | 1.055 | 3.317 |
| hr03_calm | 14.530 | 3.782 | 0.971 | 3.277 |
| hr05_calm | 14.136 | 3.659 | 0.862 | 3.148 |
| hr03_nouh | 14.531 | 3.727 | 1.016 | 3.256 |
| hr03_tr01 | **14.547** | 3.708 | 1.030 | 3.250 |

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
| B | 14.624 | 14.417 | 11.974 | 12.430 | 0.391 | -1.413 | 6.885 | -1.922 | -5.847 | 0.589 | 11.618 | 12.785 | 8.453 | -0.882 |
| hr01 | 14.624 | 14.368 | 11.933 | 12.200 | 0.387 | -1.373 | 6.792 | -1.923 | -5.844 | 0.589 | 11.577 | 12.772 | 8.487 | -0.882 |
| hr02 | 14.726 | 14.319 | 12.025 | 12.110 | 0.465 | -1.461 | 6.769 | -1.957 | -5.823 | 0.536 | 11.519 | 12.915 | 8.416 | -0.891 |
| hr03 | 14.726 | 14.296 | 11.887 | 12.135 | 0.319 | -1.443 | 6.688 | -1.934 | -5.869 | 0.379 | 11.386 | 12.738 | 8.270 | -0.913 |
| hr05 | 12.740 | 9.886 | 7.794 | 9.163 | 0.294 | -1.248 | 5.793 | -1.876 | -5.760 | 0.499 | 10.024 | 9.627 | 7.458 | -0.939 |
| hr02_calm | 14.624 | 14.417 | 12.025 | 12.372 | 0.471 | -1.430 | 6.712 | -1.955 | -5.895 | 0.536 | 11.571 | 12.654 | 8.195 | -0.882 |
| hr03_calm | 14.624 | 14.417 | 11.887 | 12.383 | 0.322 | -1.516 | 6.615 | -2.054 | -5.912 | 0.411 | 11.500 | 12.522 | 8.195 | -0.883 |
| hr05_calm | 13.964 | 14.343 | 10.440 | 12.264 | 0.295 | -1.271 | 6.220 | -2.073 | -5.927 | 0.532 | 11.117 | 12.208 | 7.888 | -0.908 |
| hr03_nouh | 14.726 | 14.296 | 11.855 | 12.168 | 0.391 | -1.449 | 6.655 | -1.958 | -5.947 | 0.379 | 11.415 | 12.649 | 8.564 | -0.929 |
| hr03_tr01 | 14.757 | 14.296 | 11.923 | 12.185 | 0.318 | -1.451 | 6.576 | -1.948 | -5.656 | 0.379 | 11.417 | 12.305 | 8.501 | -0.932 |

B: above the best competitor in 14/14 scenarios
hr01: above the best competitor in 14/14 scenarios
hr02: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
hr03: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
hr05: above the best competitor in 6/14 scenarios (not in: belgium_4g:car, belgium_4g:bus, belgium_4g:tram, ireland_5g:static, norway_3g:car, belgium_4g:bicycle, belgium_4g:foot, belgium_4g:train)
hr02_calm: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
hr03_calm: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
hr05_calm: above the best competitor in 10/14 scenarios (not in: belgium_4g:tram, norway_3g:car, belgium_4g:bicycle, belgium_4g:foot)
hr03_nouh: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
hr03_tr01: above the best competitor in 12/14 scenarios (not in: norway_3g:car, belgium_4g:foot)

## B minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.419 | [+1.245, +1.600] | 254/289 | 1.5e-39 | 3.1e-39 | BETTER |
| pooled | bola | +1.053 | [+0.860, +1.254] | 201/289 | 5.9e-22 | 1e-21 | BETTER |
| pooled | dashjs_dynamic | +1.964 | [+1.751, +2.183] | 268/289 | 2.1e-48 | 9.1e-45 | BETTER |
| pooled | bba0 | +17.483 | [+15.570, +19.419] | 275/289 | 2.1e-48 | 4.1e-45 | BETTER |
| pooled | hlsjs | +2.890 | [+2.253, +3.637] | 245/289 | 1.4e-14 | 8.1e-33 | BETTER |
| pooled | festive | +4.442 | [+3.769, +5.123] | 233/289 | 1.2e-29 | 7e-32 | BETTER |
| pooled | robustmpc | +1.039 | [+0.867, +1.218] | 238/289 | 1.8e-25 | 5.1e-31 | BETTER |
| easy | dashjs_throughput | +0.988 | [+0.453, +1.566] | 9/11 | 0.0081 | 0.0098 | BETTER |
| easy | bola | +2.116 | [+1.319, +3.046] | 11/11 | 0.0012 | 0.0011 | BETTER |
| easy | dashjs_dynamic | +2.043 | [+1.208, +3.016] | 11/11 | 0.0021 | 0.0011 | BETTER |
| easy | bba0 | +0.960 | [+0.425, +1.642] | 11/11 | 0.014 | 0.0011 | BETTER |
| easy | hlsjs | +1.654 | [+0.421, +3.040] | 10/11 | 0.037 | 0.003 | BETTER |
| easy | festive | +14.385 | [+14.082, +14.610] | 11/11 | 5.6e-16 | 0.0011 | BETTER |
| easy | robustmpc | +1.632 | [+1.213, +2.039] | 11/11 | 3e-05 | 0.0011 | BETTER |
| medium | dashjs_throughput | +1.262 | [+1.037, +1.512] | 154/184 | 1.2e-19 | 1.3e-22 | BETTER |
| medium | bola | +0.980 | [+0.752, +1.237] | 123/184 | 5.7e-13 | 1.8e-12 | BETTER |
| medium | dashjs_dynamic | +1.874 | [+1.614, +2.167] | 168/184 | 4.5e-27 | 8.9e-29 | BETTER |
| medium | bba0 | +19.973 | [+17.512, +22.358] | 178/184 | 1.1e-36 | 3.4e-30 | BETTER |
| medium | hlsjs | +2.369 | [+1.796, +3.003] | 149/184 | 1.4e-12 | 4.4e-19 | BETTER |
| medium | festive | +4.703 | [+3.837, +5.590] | 146/184 | 1.2e-19 | 2.9e-20 | BETTER |
| medium | robustmpc | +0.902 | [+0.720, +1.095] | 147/184 | 7.4e-17 | 3.3e-19 | BETTER |
| hard | dashjs_throughput | +1.778 | [+1.528, +2.040] | 91/94 | 4e-23 | 2.6e-16 | BETTER |
| hard | bola | +1.072 | [+0.750, +1.415] | 67/94 | 1.8e-08 | 2.4e-08 | BETTER |
| hard | dashjs_dynamic | +2.129 | [+1.821, +2.456] | 89/94 | 5.9e-22 | 3.8e-16 | BETTER |
| hard | bba0 | +14.541 | [+11.613, +17.711] | 86/94 | 1.9e-14 | 1.2e-15 | BETTER |
| hard | hlsjs | +4.055 | [+2.569, +6.025] | 86/94 | 1.9e-05 | 3.1e-13 | BETTER |
| hard | festive | +2.768 | [+1.973, +3.600] | 76/94 | 3.4e-09 | 7.2e-11 | BETTER |
| hard | robustmpc | +1.236 | [+0.863, +1.613] | 80/94 | 9e-09 | 3.8e-11 | BETTER |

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
| B | 3.359 | 0.196 | -1.998 | -7.500 |
| hr01 | 3.316 | 0.176 | -2.020 | -7.732 |
| hr02 | 3.297 | 0.164 | -2.122 | -7.764 |
| hr03 | 3.262 | 0.123 | -1.893 | -7.619 |
| hr05 | 2.404 | 0.002 | -1.947 | -7.526 |
| hr02_calm | 3.317 | 0.155 | -1.998 | -7.523 |
| hr03_calm | 3.277 | 0.126 | -1.998 | -7.552 |
| hr05_calm | 3.148 | 0.089 | -1.998 | -7.441 |
| hr03_nouh | 3.256 | 0.115 | -2.070 | -7.740 |
| hr03_tr01 | 3.250 | 0.070 | -1.909 | -7.678 |

B CVaR10 minus each competitor's: dashjs_throughput +2.807, bola +1.108, dashjs_dynamic +3.067, bba0 +44.724, hlsjs +10.108, festive +2.043, robustmpc +0.682

## Every benchmark metric, pooled (mean per session; last columns: B vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | B | hr01 | hr02 | hr03 | hr05 | hr02_calm | hr03_calm | hr05_calm | hr03_nouh | hr03_tr01 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.359 | 3.316 | 3.297 | 3.262 | 2.404 | 3.317 | 3.277 | 3.148 | 3.256 | 3.250 | +1.039 | 1.1e-30 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.562 | 4.555 | 4.521 | 4.456 | 3.554 | 4.515 | 4.466 | 4.312 | 4.477 | 4.479 | +0.896 | 1.9e-29 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.136 | -0.285 | -0.258 | -0.209 | -0.939 | -0.165 | -0.179 | -0.235 | -0.290 | -0.323 | +1.452 | 3.5e-25 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.618 | 1.612 | 1.589 | 1.539 | 1.418 | 1.608 | 1.578 | 1.548 | 1.549 | 1.539 | +0.104 | 4.2e-09 | better |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.620 | 6.606 | 6.558 | 6.456 | 6.095 | 6.581 | 6.485 | 6.393 | 6.486 | 6.465 | +0.807 | 6.3e-30 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.641 | 2.643 | 2.634 | 2.622 | 2.600 | 2.635 | 2.622 | 2.611 | 2.628 | 2.623 | +0.109 | 1.9e-16 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.322 | 5.321 | 5.254 | 5.152 | 4.169 | 5.248 | 5.182 | 5.002 | 5.188 | 5.193 | +0.939 | 3.7e-26 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.519 | 0.517 | 0.492 | 0.452 | 0.398 | 0.504 | 0.478 | 0.461 | 0.458 | 0.456 | +0.054 | 9.5e-20 | better |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 36.1% | 36.2% | 35.8% | 35.1% | 34.4% | 35.8% | 35.1% | 34.8% | 35.5% | 35.3% | +0.030 | 8.5e-07 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.060 | 3.212 | 3.146 | 3.024 | 2.840 | 3.041 | 3.003 | 2.898 | 3.134 | 3.171 | +0.087 | 0.47 | tie |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.664 | 0.654 | 0.644 | 0.612 | 0.567 | 0.657 | 0.637 | 0.592 | 0.630 | 0.637 | -0.003 | 0.94 | tie |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 27.7% | 28.4% | 28.0% | 26.0% | 23.9% | 27.3% | 26.3% | 26.3% | 27.0% | 26.6% | -0.021 | 0.47 | tie |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.013 | 0.014 | 0.014 | 0.013 | 0.012 | 0.013 | 0.013 | 0.013 | 0.014 | 0.014 | +0.000 | 0.47 | tie |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | -0.683 | 1.5e-30 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 7.972 | 7.602 | 6.408 | 4.623 | 3.048 | 7.318 | 6.740 | 6.474 | 4.841 | 4.844 | +1.796 | 4.4e-12 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.317 | 0.310 | 0.284 | 0.257 | 0.192 | 0.293 | 0.278 | 0.262 | 0.263 | 0.263 | +0.095 | 5.7e-16 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.322 | 5.321 | 5.254 | 5.152 | 4.169 | 5.248 | 5.182 | 5.002 | 5.188 | 5.193 | +0.939 | 3.7e-26 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.645 | 1.695 | 1.673 | 1.633 | 1.573 | 1.639 | 1.626 | 1.592 | 1.669 | 1.681 | -0.195 | 6.4e-14 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.317 | 0.310 | 0.284 | 0.257 | 0.192 | 0.293 | 0.278 | 0.262 | 0.263 | 0.263 | +0.095 | 5.7e-16 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.876 | 2.879 | 2.868 | 2.846 | 2.814 | 2.868 | 2.850 | 2.831 | 2.859 | 2.854 | +0.144 | 1.9e-12 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.326 | 4.326 | 4.330 | 4.343 | 4.358 | 4.329 | 4.338 | 4.348 | 4.336 | 4.334 | +0.007 | 2.1e-06 | better |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.203 | 0.200 | 0.197 | 0.187 | 0.174 | 0.201 | 0.195 | 0.181 | 0.193 | 0.195 | -0.001 | 1 | tie |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.313 | 3.543 | 3.497 | 3.386 | 3.350 | 3.299 | 3.291 | 3.291 | 3.454 | 3.490 | -0.519 | 3.3e-15 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.443 | 3.447 | 3.473 | 3.438 | 2.762 | 3.442 | 3.439 | 3.213 | 3.585 | 3.461 | +1.539 | 4.8e-09 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 23.5% | 23.7% | 25.0% | 28.9% | 36.1% | 23.5% | 23.6% | 24.9% | 27.4% | 27.9% | +0.049 | 1.9e-13 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.849 | 1.885 | 1.991 | 2.198 | 2.676 | 1.892 | 1.948 | 1.987 | 2.173 | 2.217 | +0.577 | 3.3e-33 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 2.768 | 2.564 | 1.945 | 1.035 | 0.464 | 2.391 | 2.149 | 1.979 | 1.218 | 1.149 | +1.657 | 1.8e-21 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 130.508 | 130.485 | 128.854 | 126.347 | 102.235 | 128.702 | 127.078 | 122.666 | 127.232 | 127.362 | +23.030 | 3.7e-26 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 11.423 | 11.439 | 11.571 | 11.778 | 12.084 | 11.512 | 11.638 | 11.740 | 11.737 | 11.735 | -0.262 | 5.1e-08 | worse |
| decision time ms | 0.012 | 0.014 | 0.016 | 0.011 | 0.013 | 0.014 | 1.299 | 14.869 | 15.053 | 15.083 | 15.012 | 15.051 | 14.991 | 14.970 | 14.957 | 15.036 | 15.046 | +13.570 | 1.2e-47 | worse |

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
| B | 5.005 | 0.935 | 5.418 |
| hr01 | 5.000 | 0.935 | 5.282 |
| hr02 | 4.979 | 0.932 | 5.244 |
| hr03 | 4.912 | 0.889 | 5.245 |
| hr05 | 3.727 | 0.564 | 3.907 |
| hr02_calm | 4.959 | 0.912 | 5.351 |
| hr03_calm | 4.858 | 0.900 | 5.323 |
| hr05_calm | 4.599 | 0.829 | 5.217 |
| hr03_nouh | 4.945 | 0.885 | 5.207 |
| hr03_tr01 | 4.929 | 0.855 | 5.240 |

## Weak-spot check per variant on v1_val, external, v1_test (n=289): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| B | 3.359 | 14.530 | 3.824 | 1.143 | 14/14 | 2 |
| hr01 | 3.316 | 14.507 | 3.771 | 1.115 | 14/14 | 3 |
| hr02 | 3.297 | 14.541 | 3.757 | 1.082 | 13/14 | 5 |
| hr03 | 3.262 | 14.531 | 3.720 | 1.047 | 13/14 | 7 |
| hr05 | 2.404 | 11.442 | 2.699 | 0.767 | 6/14 | 40 |
| hr02_calm | 3.317 | 14.530 | 3.802 | 1.055 | 13/14 | 5 |
| hr03_calm | 3.277 | 14.530 | 3.782 | 0.971 | 13/14 | 6 |
| hr05_calm | 3.148 | 14.136 | 3.659 | 0.862 | 10/14 | 11 |
| hr03_nouh | 3.256 | 14.531 | 3.727 | 1.016 | 13/14 | 7 |
| hr03_tr01 | 3.250 | 14.547 | 3.708 | 1.030 | 12/14 | 8 |

## Secondary metrics, pooled means (QoE with switch weight k counts the smoothness penalty k times)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | B | hr01 | hr02 | hr03 | hr05 | hr02_calm | hr03_calm | hr05_calm | hr03_nouh | hr03_tr01 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.060 | 3.212 | 3.146 | 3.024 | 2.840 | 3.041 | 3.003 | 2.898 | 3.134 | 3.171 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.664 | 0.654 | 0.644 | 0.612 | 0.567 | 0.657 | 0.637 | 0.592 | 0.630 | 0.637 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.277 | 0.284 | 0.280 | 0.260 | 0.239 | 0.273 | 0.263 | 0.263 | 0.270 | 0.266 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.313 | 3.543 | 3.497 | 3.386 | 3.350 | 3.299 | 3.291 | 3.291 | 3.454 | 3.490 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 7.972 | 7.602 | 6.408 | 4.623 | 3.048 | 7.318 | 6.740 | 6.474 | 4.841 | 4.844 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.317 | 0.310 | 0.284 | 0.257 | 0.192 | 0.293 | 0.278 | 0.262 | 0.263 | 0.263 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 2.768 | 2.564 | 1.945 | 1.035 | 0.464 | 2.391 | 2.149 | 1.979 | 1.218 | 1.149 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.322 | 5.321 | 5.254 | 5.152 | 4.169 | 5.248 | 5.182 | 5.002 | 5.188 | 5.193 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.641 | 2.643 | 2.634 | 2.622 | 2.600 | 2.635 | 2.622 | 2.611 | 2.628 | 2.623 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.136 | -0.285 | -0.258 | -0.209 | -0.939 | -0.165 | -0.179 | -0.235 | -0.290 | -0.323 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.618 | 1.612 | 1.589 | 1.539 | 1.418 | 1.608 | 1.578 | 1.548 | 1.549 | 1.539 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 3.042 | 3.005 | 3.013 | 3.005 | 2.212 | 3.024 | 2.999 | 2.886 | 2.994 | 2.987 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.407 | 2.384 | 2.445 | 2.491 | 1.828 | 2.439 | 2.442 | 2.362 | 2.469 | 2.462 |

## Secondary weak spots per variant (pooled Wilcoxon, BH over metrics x competitors)

| variant | QoE fails | significantly worse | worse mean, not significant |
|---|---|---|---|
| B | 2 | 13 | 2 |
| hr01 | 3 | 13 | 3 |
| hr02 | 5 | 12 | 4 |
| hr03 | 7 | 10 | 5 |
| hr05 | 40 | 15 | 3 |
| hr02_calm | 5 | 13 | 2 |
| hr03_calm | 6 | 13 | 4 |
| hr05_calm | 11 | 14 | 4 |
| hr03_nouh | 7 | 10 | 5 |
| hr03_tr01 | 8 | 10 | 7 |

### B: failed checks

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

### hr01: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.032
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.012
* secondary, significantly worse: switches vs dashjs_throughput: +2.062 (p 2.2e-19)
* secondary, significantly worse: switches vs hlsjs: +5.408 (p 9.5e-39)
* secondary, significantly worse: switches vs festive: +4.135 (p 2.2e-39)
* secondary, significantly worse: switches vs robustmpc: +1.426 (p 7.1e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.085 (p 2.1e-26)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.201 (p 8.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.271 (p 1.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.088 (p 5.4e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.294 (p 7e-16)
* secondary, significantly worse: oscillations vs hlsjs: +2.467 (p 1.9e-36)
* secondary, significantly worse: oscillations vs festive: +2.343 (p 3.6e-35)
* secondary, significantly worse: oscillations vs robustmpc: +1.453 (p 2.7e-19)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.241 (p 3e-08)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.240 (p 0.78)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.079 (p 0.6)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.275 (p 0.74)

### hr02: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 5/11, median -0.010
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.061
* scenario norway_3g:tram per-session vs bola: won 37/107, median -0.037
* scenario norway_3g:car: 0.536 vs best competitor 0.588
* secondary, significantly worse: switches vs dashjs_throughput: +0.869 (p 2.1e-05)
* secondary, significantly worse: switches vs hlsjs: +4.215 (p 1.3e-35)
* secondary, significantly worse: switches vs festive: +2.941 (p 1.3e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.058 (p 5.3e-21)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.175 (p 1.9e-39)
* secondary, significantly worse: smoothness penalty vs festive: +0.245 (p 1.4e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.062 (p 1.2e-07)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.675 (p 1.6e-06)
* secondary, significantly worse: oscillations vs hlsjs: +1.848 (p 5.7e-32)
* secondary, significantly worse: oscillations vs festive: +1.723 (p 1.5e-30)
* secondary, significantly worse: oscillations vs robustmpc: +0.834 (p 6.7e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.308 (p 4.6e-11)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.174 (p 0.44)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.033 (p 0.77)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.229 (p 0.96)
* secondary, worse mean (n.s.): switches vs robustmpc: +0.232 (p 0.33)

### hr03: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 4/11, median -0.112
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.029
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.109
* scenario norway_3g:tram per-session vs bola: won 35/107, median -0.065
* scenario norway_3g:tram per-session vs festive: won 48/107, median -0.008
* scenario norway_3g:car: 0.379 vs best competitor 0.588
* secondary, significantly worse: switches vs hlsjs: +2.429 (p 4.5e-27)
* secondary, significantly worse: switches vs festive: +1.156 (p 1.1e-10)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.031 (p 2.7e-07)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.148 (p 4.7e-38)
* secondary, significantly worse: smoothness penalty vs festive: +0.218 (p 7.1e-41)
* secondary, significantly worse: oscillations vs hlsjs: +0.938 (p 9e-24)
* secondary, significantly worse: oscillations vs festive: +0.813 (p 8.3e-19)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.074 (p 1.6e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.410 (p 3.7e-14)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.025 (p 0.034)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.052 (p 0.11)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.118 (p 0.69)
* secondary, worse mean (n.s.): smoothness penalty vs robustmpc: +0.035 (p 0.1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.001 (p 0.96)
* secondary, worse mean (n.s.): log QoE vs bola: -0.026 (p 0.07)

### hr05: failed checks

* mean pooled vs bola: tie (+0.097, p 0.39)
* per-session pooled vs bola: won 123/289, median -0.061, p 0.94
* mean pooled vs robustmpc: tie (+0.083, p 0.52)
* mean easy vs dashjs_throughput: tie (-2.099, p 0.066)
* per-session easy vs dashjs_throughput: won 3/11, median -2.104, p 0.11
* mean easy vs bola: tie (-0.971, p 0.39)
* per-session easy vs bola: won 5/11, median -0.255, p 0.56
* mean easy vs dashjs_dynamic: tie (-1.045, p 0.39)
* per-session easy vs dashjs_dynamic: won 5/11, median -0.144, p 0.56
* mean easy vs bba0: tie (-2.127, p 0.057)
* per-session easy vs bba0: won 4/11, median -1.939, p 0.094
* mean easy vs hlsjs: tie (-1.433, p 0.33)
* per-session easy vs hlsjs: won 4/11, median -0.530, p 0.37
* mean easy vs robustmpc: tie (-1.455, p 0.17)
* per-session easy vs robustmpc: won 5/11, median -2.513, p 0.15
* mean medium vs dashjs_throughput: tie (+0.137, p 0.51)
* mean medium vs bola: tie (-0.145, p 0.32)
* per-session medium vs bola: won 67/184, median -0.098, p 0.13
* mean medium vs robustmpc: tie (-0.222, p 0.2)
* per-session medium vs robustmpc: won 88/184, median -0.010, p 0.6
* scenario ireland_5g:static per-session vs dashjs_throughput: won 12/41, median -2.845
* scenario ireland_5g:static per-session vs bola: won 18/41, median -0.273
* scenario ireland_5g:static per-session vs dashjs_dynamic: won 17/41, median -0.736
* scenario ireland_5g:static per-session vs bba0: won 13/41, median -2.205
* scenario ireland_5g:static per-session vs hlsjs: won 15/41, median -2.097
* scenario ireland_5g:static per-session vs robustmpc: won 14/41, median -1.490
* scenario norway_3g:bus per-session vs bola: won 5/11, median -0.061
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.420
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.116
* scenario norway_3g:tram per-session vs bola: won 31/107, median -0.094
* scenario norway_3g:tram per-session vs festive: won 40/107, median -0.037
* scenario norway_3g:tram per-session vs robustmpc: won 52/107, median -0.004
* scenario belgium_4g:car: 12.740 vs best competitor 13.386
* scenario belgium_4g:bus: 9.886 vs best competitor 13.966
* scenario belgium_4g:tram: 7.794 vs best competitor 10.857
* scenario ireland_5g:static: 9.163 vs best competitor 11.180
* scenario norway_3g:car: 0.499 vs best competitor 0.588
* scenario belgium_4g:bicycle: 10.024 vs best competitor 11.309
* scenario belgium_4g:foot: 9.627 vs best competitor 12.498
* scenario belgium_4g:train: 7.458 vs best competitor 7.680
* secondary, significantly worse: switches vs hlsjs: +0.855 (p 7.7e-09)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.083 (p 8.5e-14)
* secondary, significantly worse: smoothness penalty vs festive: +0.153 (p 9.6e-32)
* secondary, significantly worse: oscillations vs hlsjs: +0.367 (p 3e-13)
* secondary, significantly worse: oscillations vs festive: +0.242 (p 5e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -1.057 (p 1.2e-29)
* secondary, significantly worse: bitrate Mb/s vs bola: -0.508 (p 1.9e-13)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.798 (p 2.8e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.393 (p 2.2e-36)
* secondary, significantly worse: bitrate Mb/s vs hlsjs: -0.206 (p 0.023)
* secondary, significantly worse: bitrate Mb/s vs robustmpc: -0.214 (p 1.4e-06)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.146 (p 8.3e-14)
* secondary, significantly worse: log QoE vs bola: -0.148 (p 1.9e-14)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.090 (p 5e-07)
* secondary, significantly worse: log QoE vs robustmpc: -0.096 (p 9.2e-08)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.082 (p 0.64)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.024 (p 0.28)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.003 (p 1)

### hr02_calm: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:bus per-session vs bola: won 5/11, median -0.010
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.040
* scenario norway_3g:tram per-session vs bola: won 48/107, median -0.020
* scenario norway_3g:car: 0.536 vs best competitor 0.588
* secondary, significantly worse: switches vs dashjs_throughput: +1.779 (p 1.1e-14)
* secondary, significantly worse: switches vs hlsjs: +5.125 (p 8.1e-38)
* secondary, significantly worse: switches vs festive: +3.851 (p 1.3e-37)
* secondary, significantly worse: switches vs robustmpc: +1.142 (p 1.5e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.067 (p 9e-22)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.183 (p 1.1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.253 (p 7.2e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.070 (p 5.3e-10)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.121 (p 5.1e-12)
* secondary, significantly worse: oscillations vs hlsjs: +2.294 (p 1.7e-34)
* secondary, significantly worse: oscillations vs festive: +2.170 (p 3.3e-33)
* secondary, significantly worse: oscillations vs robustmpc: +1.280 (p 9.9e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.314 (p 8.7e-12)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.068 (p 0.33)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.031 (p 0.68)

### hr03_calm: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:bus per-session vs bola: won 4/11, median -0.112
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.029
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 46/107, median -0.027
* scenario norway_3g:car: 0.411 vs best competitor 0.588
* secondary, significantly worse: switches vs dashjs_throughput: +1.201 (p 1.1e-07)
* secondary, significantly worse: switches vs hlsjs: +4.547 (p 1.8e-35)
* secondary, significantly worse: switches vs festive: +3.273 (p 4.3e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.053 (p 4e-14)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.169 (p 8.9e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.239 (p 3.3e-44)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.056 (p 1.1e-05)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.879 (p 5.4e-09)
* secondary, significantly worse: oscillations vs hlsjs: +2.052 (p 5.1e-33)
* secondary, significantly worse: oscillations vs festive: +1.927 (p 9e-32)
* secondary, significantly worse: oscillations vs robustmpc: +1.038 (p 4.8e-12)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.044 (p 6.2e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.380 (p 6.2e-14)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.030 (p 0.21)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.023 (p 0.67)
* secondary, worse mean (n.s.): switches vs robustmpc: +0.564 (p 0.06)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.001 (p 0.77)

### hr05_calm: failed checks

* per-session easy vs dashjs_throughput: won 6/11, median +0.325, p 0.12
* mean easy vs hlsjs: tie (+1.261, p 0.078)
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.128
* scenario norway_3g:bus per-session vs bola: won 5/11, median -0.061
* scenario norway_3g:ferry per-session vs bola: won 10/21, median -0.024
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.067
* scenario norway_3g:tram per-session vs bola: won 42/107, median -0.037
* scenario belgium_4g:tram: 10.440 vs best competitor 10.857
* scenario norway_3g:car: 0.532 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.117 vs best competitor 11.309
* scenario belgium_4g:foot: 12.208 vs best competitor 12.498
* secondary, significantly worse: switches vs dashjs_throughput: +0.934 (p 5.4e-05)
* secondary, significantly worse: switches vs hlsjs: +4.280 (p 1.6e-34)
* secondary, significantly worse: switches vs festive: +3.007 (p 1.2e-29)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.036 (p 3.7e-11)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.153 (p 1.1e-38)
* secondary, significantly worse: smoothness penalty vs festive: +0.223 (p 8.5e-44)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.040 (p 0.00066)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.709 (p 6.3e-07)
* secondary, significantly worse: oscillations vs hlsjs: +1.882 (p 4.1e-31)
* secondary, significantly worse: oscillations vs festive: +1.758 (p 2.7e-30)
* secondary, significantly worse: oscillations vs robustmpc: +0.869 (p 4.1e-10)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.224 (p 1.1e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.560 (p 5.6e-22)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.016 (p 0.03)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.023 (p 0.76)
* secondary, worse mean (n.s.): switches vs robustmpc: +0.298 (p 0.41)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.012 (p 0.41)
* secondary, worse mean (n.s.): log QoE vs bola: -0.017 (p 0.11)

### hr03_nouh: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 4/11, median -0.090
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.020
* scenario norway_3g:metro per-session vs bola: won 2/14, median -0.098
* scenario norway_3g:tram per-session vs bola: won 36/107, median -0.061
* scenario norway_3g:tram per-session vs festive: won 51/107, median -0.004
* scenario norway_3g:car: 0.379 vs best competitor 0.588
* secondary, significantly worse: switches vs hlsjs: +2.647 (p 4.4e-28)
* secondary, significantly worse: switches vs festive: +1.374 (p 5.9e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.037 (p 1.1e-08)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.154 (p 4.7e-38)
* secondary, significantly worse: smoothness penalty vs festive: +0.224 (p 5.6e-41)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.040 (p 0.037)
* secondary, significantly worse: oscillations vs hlsjs: +1.121 (p 9e-27)
* secondary, significantly worse: oscillations vs festive: +0.997 (p 4.1e-22)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.038 (p 1.9e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.374 (p 1.9e-12)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.161 (p 0.37)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.186 (p 1)
* secondary, worse mean (n.s.): oscillations vs robustmpc: +0.107 (p 0.32)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.015 (p 0.12)
* secondary, worse mean (n.s.): log QoE vs bola: -0.016 (p 0.2)

### hr03_tr01: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.116
* scenario norway_3g:bus per-session vs bola: won 4/11, median -0.112
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.029
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.083
* scenario norway_3g:tram per-session vs bola: won 35/107, median -0.061
* scenario norway_3g:tram per-session vs festive: won 51/107, median -0.004
* scenario norway_3g:car: 0.379 vs best competitor 0.588
* scenario belgium_4g:foot: 12.305 vs best competitor 12.498
* secondary, significantly worse: switches vs hlsjs: +2.651 (p 8.9e-28)
* secondary, significantly worse: switches vs festive: +1.377 (p 2.9e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.037 (p 7.9e-09)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.154 (p 3e-38)
* secondary, significantly worse: smoothness penalty vs festive: +0.224 (p 3.2e-41)
* secondary, significantly worse: oscillations vs hlsjs: +1.052 (p 1.4e-25)
* secondary, significantly worse: oscillations vs festive: +0.927 (p 5.2e-21)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.033 (p 3.1e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.369 (p 1.9e-12)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.025 (p 0.039)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.198 (p 0.32)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.026 (p 0.91)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.222 (p 1)
* secondary, worse mean (n.s.): smoothness penalty vs robustmpc: +0.040 (p 0.064)
* secondary, worse mean (n.s.): oscillations vs robustmpc: +0.038 (p 0.56)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.000 (p 1)
* secondary, worse mean (n.s.): log QoE vs bola: -0.027 (p 0.068)
