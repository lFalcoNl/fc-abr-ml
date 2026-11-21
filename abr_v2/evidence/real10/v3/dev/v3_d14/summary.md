# v3 development run v3_d14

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
| E | 14.523 | **3.806** | 1.132 | **3.344** |
| E_nost0 | 14.563 | 3.785 | **1.137** | 3.334 |
| E_nost0_wo1 | **14.571** | 3.771 | 1.132 | 3.324 |
| E_nost0_wo2 | 14.562 | 3.781 | 1.123 | 3.327 |
| E_nost0_wo4 | 14.564 | 3.775 | 1.109 | 3.318 |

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
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 |
| E_nost0 | 14.629 | 14.483 | 12.092 | 12.192 | 0.591 | -1.478 | 6.866 | -1.868 | -5.850 | 0.668 | 11.903 | 12.862 | 8.778 | -0.921 |
| E_nost0_wo1 | 14.650 | 14.477 | 12.110 | 12.173 | 0.577 | -1.480 | 6.855 | -1.867 | -5.847 | 0.672 | 11.780 | 12.899 | 8.778 | -0.935 |
| E_nost0_wo2 | 14.632 | 14.477 | 12.097 | 12.173 | 0.585 | -1.481 | 6.879 | -1.868 | -5.972 | 0.672 | 11.760 | 12.862 | 8.757 | -0.914 |
| E_nost0_wo4 | 14.632 | 14.483 | 12.092 | 12.205 | 0.583 | -1.481 | 6.872 | -1.921 | -5.970 | 0.672 | 11.780 | 12.862 | 8.744 | -0.936 |

E: above the best competitor in 14/14 scenarios
E_nost0: above the best competitor in 14/14 scenarios
E_nost0_wo1: above the best competitor in 14/14 scenarios
E_nost0_wo2: above the best competitor in 14/14 scenarios
E_nost0_wo4: above the best competitor in 14/14 scenarios

## E minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.404 | [+1.237, +1.578] | 251/289 | 1.2e-41 | 1.7e-39 | BETTER |
| pooled | bola | +1.038 | [+0.859, +1.225] | 213/289 | 1.4e-23 | 5.1e-23 | BETTER |
| pooled | dashjs_dynamic | +1.948 | [+1.745, +2.160] | 266/289 | 1.7e-49 | 2.2e-44 | BETTER |
| pooled | bba0 | +17.467 | [+15.555, +19.397] | 279/289 | 1.7e-48 | 2.5e-45 | BETTER |
| pooled | hlsjs | +2.875 | [+2.235, +3.618] | 232/289 | 1.9e-14 | 1.5e-30 | BETTER |
| pooled | festive | +4.426 | [+3.756, +5.105] | 235/289 | 1.5e-29 | 6.2e-32 | BETTER |
| pooled | robustmpc | +1.023 | [+0.836, +1.213] | 239/289 | 3.9e-22 | 1.2e-29 | BETTER |
| easy | dashjs_throughput | +0.982 | [+0.481, +1.497] | 9/11 | 0.0052 | 0.0098 | BETTER |
| easy | bola | +2.110 | [+1.343, +3.007] | 11/11 | 0.00093 | 0.0011 | BETTER |
| easy | dashjs_dynamic | +2.036 | [+1.234, +2.967] | 11/11 | 0.0016 | 0.0011 | BETTER |
| easy | bba0 | +0.954 | [+0.455, +1.579] | 11/11 | 0.01 | 0.0011 | BETTER |
| easy | hlsjs | +1.648 | [+0.454, +3.000] | 10/11 | 0.034 | 0.003 | BETTER |
| easy | festive | +14.379 | [+14.055, +14.629] | 11/11 | 1.2e-15 | 0.0011 | BETTER |
| easy | robustmpc | +1.626 | [+1.222, +2.012] | 11/11 | 2e-05 | 0.0011 | BETTER |
| medium | dashjs_throughput | +1.244 | [+1.029, +1.478] | 153/184 | 6e-21 | 4.4e-23 | BETTER |
| medium | bola | +0.962 | [+0.754, +1.181] | 130/184 | 4.1e-15 | 1.9e-13 | BETTER |
| medium | dashjs_dynamic | +1.856 | [+1.603, +2.137] | 168/184 | 2.3e-28 | 7.6e-29 | BETTER |
| medium | bba0 | +19.955 | [+17.516, +22.343] | 178/184 | 9.6e-37 | 3.4e-30 | BETTER |
| medium | hlsjs | +2.351 | [+1.768, +2.988] | 140/184 | 2.4e-12 | 2e-17 | BETTER |
| medium | festive | +4.685 | [+3.825, +5.575] | 148/184 | 1.4e-19 | 1.3e-20 | BETTER |
| medium | robustmpc | +0.884 | [+0.665, +1.108] | 148/184 | 6.2e-13 | 2.4e-18 | BETTER |
| hard | dashjs_throughput | +1.766 | [+1.518, +2.024] | 89/94 | 2.5e-23 | 4.4e-16 | BETTER |
| hard | bola | +1.060 | [+0.727, +1.416] | 72/94 | 5.4e-08 | 2.5e-08 | BETTER |
| hard | dashjs_dynamic | +2.118 | [+1.796, +2.447] | 87/94 | 3e-21 | 9.2e-16 | BETTER |
| hard | bba0 | +14.530 | [+11.590, +17.684] | 90/94 | 1.9e-14 | 8.7e-16 | BETTER |
| hard | hlsjs | +4.044 | [+2.559, +6.018] | 82/94 | 2e-05 | 9.3e-13 | BETTER |
| hard | festive | +2.756 | [+1.968, +3.574] | 76/94 | 2.9e-09 | 1.3e-10 | BETTER |
| hard | robustmpc | +1.225 | [+0.860, +1.604] | 80/94 | 8.4e-09 | 1.3e-10 | BETTER |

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
| E | 3.344 | 0.213 | -2.141 | -7.763 |
| E_nost0 | 3.334 | 0.213 | -2.141 | -7.942 |
| E_nost0_wo1 | 3.324 | 0.221 | -2.335 | -7.958 |
| E_nost0_wo2 | 3.327 | 0.187 | -2.141 | -8.006 |
| E_nost0_wo4 | 3.318 | 0.191 | -2.439 | -7.990 |

E CVaR10 minus each competitor's: dashjs_throughput +2.544, bola +0.845, dashjs_dynamic +2.805, bba0 +44.461, hlsjs +9.845, festive +1.780, robustmpc +0.419

## Every benchmark metric, pooled (mean per session; last columns: E vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | E_nost0 | E_nost0_wo1 | E_nost0_wo2 | E_nost0_wo4 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.344 | 3.334 | 3.324 | 3.327 | 3.318 | +1.023 | 7.6e-30 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.610 | 4.625 | 4.619 | 4.619 | 4.617 | +0.944 | 1.3e-32 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.334 | -0.418 | -0.438 | -0.430 | -0.457 | +1.253 | 1.9e-21 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.647 | 1.650 | 1.648 | 1.647 | 1.648 | +0.132 | 8e-15 | better |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.693 | 6.704 | 6.701 | 6.698 | 6.694 | +0.880 | 1.2e-32 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.657 | 2.665 | 2.663 | 2.665 | 2.665 | +0.126 | 3.6e-20 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 5.458 | 5.453 | 5.453 | 5.453 | +1.049 | 9.3e-42 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.564 | 0.565 | 0.563 | 0.563 | 0.565 | +0.099 | 5.1e-42 | better |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 37.3% | 37.4% | 37.4% | 37.4% | 37.4% | +0.041 | 1.1e-11 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.324 | 3.415 | 3.429 | 3.421 | 3.448 | +0.351 | 0.46 | tie |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.751 | 0.734 | 0.744 | 0.727 | 0.727 | +0.083 | 0.084 | tie |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 32.2% | 32.2% | 32.9% | 31.8% | 31.8% | +0.024 | 0.4 | tie |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.014 | 0.015 | 0.015 | 0.015 | 0.015 | +0.001 | 0.46 | tie |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.992 | 1.993 | 1.992 | 1.992 | -0.683 | 6.5e-31 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.253 | 9.332 | 9.353 | 9.374 | 9.408 | +3.076 | 1.8e-21 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.359 | 0.358 | 0.359 | 0.358 | +0.135 | 1.7e-24 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 5.458 | 5.453 | 5.453 | 5.453 | +1.049 | 9.3e-42 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.731 | 1.766 | 1.770 | 1.768 | 1.777 | -0.108 | 1.8e-09 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.359 | 0.358 | 0.359 | 0.358 | +0.135 | 1.7e-24 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.907 | 2.916 | 2.915 | 2.916 | 2.916 | +0.175 | 2.2e-21 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.291 | 4.294 | 4.290 | 4.297 | 4.296 | -0.029 | 0.011 | worse |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.230 | 0.224 | 0.228 | 0.222 | 0.222 | +0.025 | 0.065 | tie |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.464 | 3.608 | 3.608 | 3.614 | 3.634 | -0.369 | 1.3e-14 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.672 | 3.731 | 3.723 | 3.688 | 3.695 | +1.768 | 1.1e-13 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 21.7% | 21.3% | 21.3% | 21.4% | 21.1% | +0.031 | 9.5e-08 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.940 | 1.804 | 1.794 | 1.803 | 1.804 | +0.668 | 2.1e-38 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.675 | 3.678 | 3.702 | 3.723 | 3.782 | +2.564 | 2e-30 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 133.216 | 133.854 | 133.723 | 133.744 | 133.737 | +25.737 | 9.9e-42 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 11.124 | 11.126 | 11.145 | 11.137 | 11.130 | -0.561 | 1.5e-30 | worse |
| decision time ms | 0.020 | 0.025 | 0.028 | 0.019 | 0.022 | 0.024 | 1.989 | 22.361 | 22.357 | 22.158 | 22.157 | 22.148 | +20.372 | 1.2e-47 | worse |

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
| E | 5.072 | 0.924 | 5.331 |
| E_nost0 | 5.078 | 0.933 | 5.281 |
| E_nost0_wo1 | 5.079 | 0.919 | 5.268 |
| E_nost0_wo2 | 5.052 | 0.933 | 5.278 |
| E_nost0_wo4 | 5.052 | 0.914 | 5.277 |

## Weak-spot check per variant on v1_val, external, v1_test (n=289): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 14/14 | 0 |
| E_nost0 | 3.334 | 14.563 | 3.785 | 1.137 | 14/14 | 0 |
| E_nost0_wo1 | 3.324 | 14.571 | 3.771 | 1.132 | 14/14 | 0 |
| E_nost0_wo2 | 3.327 | 14.562 | 3.781 | 1.123 | 14/14 | 1 |
| E_nost0_wo4 | 3.318 | 14.564 | 3.775 | 1.109 | 14/14 | 1 |

## Secondary metrics, pooled means (QoE with switch weight k counts the smoothness penalty k times)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | E_nost0 | E_nost0_wo1 | E_nost0_wo2 | E_nost0_wo4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.324 | 3.415 | 3.429 | 3.421 | 3.448 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.751 | 0.734 | 0.744 | 0.727 | 0.727 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.322 | 0.322 | 0.329 | 0.318 | 0.318 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.464 | 3.608 | 3.608 | 3.614 | 3.634 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.992 | 1.993 | 1.992 | 1.992 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.253 | 9.332 | 9.353 | 9.374 | 9.408 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.359 | 0.358 | 0.359 | 0.358 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.675 | 3.678 | 3.702 | 3.723 | 3.782 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 5.458 | 5.453 | 5.453 | 5.453 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.657 | 2.665 | 2.663 | 2.665 | 2.665 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.334 | -0.418 | -0.438 | -0.430 | -0.457 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.647 | 1.650 | 1.648 | 1.647 | 1.648 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.987 | 2.975 | 2.966 | 2.968 | 2.960 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.273 | 2.258 | 2.249 | 2.250 | 2.243 |

## Secondary weak spots per variant (pooled Wilcoxon, BH over metrics x competitors)

| variant | QoE fails | significantly worse | worse mean, not significant |
|---|---|---|---|
| E | 0 | 14 | 12 |
| E_nost0 | 0 | 18 | 11 |
| E_nost0_wo1 | 0 | 18 | 11 |
| E_nost0_wo2 | 1 | 18 | 11 |
| E_nost0_wo4 | 1 | 19 | 11 |

### E: failed checks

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

### E_nost0: failed checks

* none
* secondary, significantly worse: longest stall s vs bola: +0.144 (p 0.0016)
* secondary, significantly worse: startup s vs bola: +0.015 (p 1.1e-09)
* secondary, significantly worse: startup s vs bba0: +0.015 (p 1.1e-09)
* secondary, significantly worse: startup s vs festive: +0.015 (p 1.1e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +3.792 (p 2.6e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.211 (p 0.0012)
* secondary, significantly worse: switches vs hlsjs: +7.138 (p 4.5e-40)
* secondary, significantly worse: switches vs festive: +5.865 (p 4e-43)
* secondary, significantly worse: switches vs robustmpc: +3.156 (p 7.7e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.133 (p 5.6e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.250 (p 1.4e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.320 (p 6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.136 (p 2.8e-25)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.408 (p 2.1e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.581 (p 1.5e-38)
* secondary, significantly worse: oscillations vs festive: +3.457 (p 2.5e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.567 (p 1.9e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.104 (p 0.0018)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.097 (p 0.79)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.442 (p 0.29)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.066 (p 0.11)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.4)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.59)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.39)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.340 (p 0.062)
* secondary, worse mean (n.s.): switches vs bola: +0.298 (p 0.22)
* secondary, worse mean (n.s.): oscillations vs bola: +0.107 (p 0.31)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.294 (p 0.14)

### E_nost0_wo1: failed checks

* none
* secondary, significantly worse: longest stall s vs bola: +0.145 (p 0.0015)
* secondary, significantly worse: startup s vs bola: +0.015 (p 1.1e-09)
* secondary, significantly worse: startup s vs bba0: +0.015 (p 1.1e-09)
* secondary, significantly worse: startup s vs festive: +0.015 (p 1.1e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +3.813 (p 1.5e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.232 (p 0.0012)
* secondary, significantly worse: switches vs hlsjs: +7.159 (p 2.9e-40)
* secondary, significantly worse: switches vs festive: +5.886 (p 2.6e-43)
* secondary, significantly worse: switches vs robustmpc: +3.176 (p 7.7e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.132 (p 7.7e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.249 (p 1.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.319 (p 5.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.136 (p 4.1e-25)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.433 (p 1.3e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.606 (p 1.5e-38)
* secondary, significantly worse: oscillations vs festive: +3.481 (p 2.5e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.592 (p 1.9e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.109 (p 0.0021)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.111 (p 0.67)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.456 (p 0.24)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.076 (p 0.07)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.028 (p 0.27)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.021 (p 0.42)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.042 (p 0.14)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.031 (p 0.25)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.340 (p 0.061)
* secondary, worse mean (n.s.): switches vs bola: +0.318 (p 0.21)
* secondary, worse mean (n.s.): oscillations vs bola: +0.131 (p 0.28)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.318 (p 0.13)

### E_nost0_wo2: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.012
* secondary, significantly worse: longest stall s vs bola: +0.150 (p 0.0022)
* secondary, significantly worse: startup s vs bola: +0.015 (p 1.1e-09)
* secondary, significantly worse: startup s vs bba0: +0.015 (p 1.1e-09)
* secondary, significantly worse: startup s vs festive: +0.015 (p 1.1e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +3.834 (p 2.1e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.253 (p 0.001)
* secondary, significantly worse: switches vs hlsjs: +7.180 (p 4.4e-40)
* secondary, significantly worse: switches vs festive: +5.907 (p 2.5e-43)
* secondary, significantly worse: switches vs robustmpc: +3.197 (p 8.6e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.133 (p 4.5e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.250 (p 1.4e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.320 (p 5.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.137 (p 2.9e-25)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.453 (p 5.5e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.626 (p 2.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.502 (p 3.9e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.612 (p 3e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.108 (p 0.0014)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.103 (p 0.73)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.449 (p 0.34)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.059 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.5)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.010 (p 0.69)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.031 (p 0.28)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.021 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.346 (p 0.056)
* secondary, worse mean (n.s.): switches vs bola: +0.339 (p 0.2)
* secondary, worse mean (n.s.): oscillations vs bola: +0.152 (p 0.27)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.339 (p 0.11)

### E_nost0_wo4: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.006
* secondary, significantly worse: longest stall s vs bola: +0.170 (p 0.0015)
* secondary, significantly worse: longest stall s vs festive: +0.366 (p 0.043)
* secondary, significantly worse: startup s vs bola: +0.015 (p 1.1e-09)
* secondary, significantly worse: startup s vs bba0: +0.015 (p 1.1e-09)
* secondary, significantly worse: startup s vs festive: +0.015 (p 1.1e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +3.869 (p 3.4e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.287 (p 0.00081)
* secondary, significantly worse: switches vs hlsjs: +7.215 (p 4.2e-40)
* secondary, significantly worse: switches vs festive: +5.941 (p 3.9e-43)
* secondary, significantly worse: switches vs robustmpc: +3.232 (p 3.7e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.133 (p 1.9e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.249 (p 1.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.319 (p 4.4e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.136 (p 1.6e-25)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.512 (p 1.1e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.685 (p 1.1e-38)
* secondary, significantly worse: oscillations vs festive: +3.561 (p 1.8e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.671 (p 3e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.109 (p 0.00095)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.130 (p 0.54)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.014 (p 0.69)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.476 (p 0.23)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.059 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.5)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.010 (p 0.69)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.031 (p 0.28)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.021 (p 0.47)
* secondary, worse mean (n.s.): switches vs bola: +0.374 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs bola: +0.211 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.398 (p 0.082)
