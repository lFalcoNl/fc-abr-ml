# v3 development run v3_d15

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
| E | **14.523** | **3.806** | **1.132** | **3.344** |
| E_g1 | 14.479 | 3.785 | 1.060 | 3.306 |
| E_g2 | 14.486 | 3.800 | 1.102 | 3.329 |
| E_g3 | 14.479 | 3.793 | 1.089 | 3.320 |
| E_g4 | 14.438 | 3.781 | 1.128 | 3.324 |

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
| E_g1 | 14.600 | 14.333 | 11.934 | 12.198 | 0.590 | -1.832 | 6.889 | -1.849 | -5.961 | 0.628 | 11.816 | 12.778 | 8.408 | -0.882 |
| E_g2 | 14.600 | 14.349 | 12.019 | 12.197 | 0.541 | -1.559 | 6.860 | -1.851 | -5.973 | 0.633 | 11.806 | 12.821 | 8.598 | -0.871 |
| E_g3 | 14.600 | 14.333 | 12.011 | 12.192 | 0.584 | -1.596 | 6.844 | -1.841 | -5.973 | 0.581 | 11.918 | 12.728 | 8.435 | -0.871 |
| E_g4 | 14.525 | 14.333 | 11.920 | 12.143 | 0.576 | -1.429 | 6.857 | -1.854 | -5.963 | 0.625 | 11.816 | 12.809 | 8.431 | -0.870 |

E: above the best competitor in 14/14 scenarios
E_g1: above the best competitor in 13/14 scenarios (not in: norway_3g:train)
E_g2: above the best competitor in 14/14 scenarios
E_g3: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
E_g4: above the best competitor in 14/14 scenarios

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
| E_g1 | 3.306 | 0.209 | -2.107 | -8.148 |
| E_g2 | 3.329 | 0.209 | -2.109 | -7.935 |
| E_g3 | 3.320 | 0.217 | -2.073 | -7.838 |
| E_g4 | 3.324 | 0.207 | -2.084 | -7.884 |

E CVaR10 minus each competitor's: dashjs_throughput +2.544, bola +0.845, dashjs_dynamic +2.805, bba0 +44.461, hlsjs +9.845, festive +1.780, robustmpc +0.419

## Every benchmark metric, pooled (mean per session; last columns: E vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | E_g1 | E_g2 | E_g3 | E_g4 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.344 | 3.306 | 3.329 | 3.320 | 3.324 | +1.023 | 7.6e-30 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.610 | 4.600 | 4.604 | 4.596 | 4.594 | +0.944 | 1.3e-32 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.334 | -0.453 | -0.377 | -0.387 | -0.368 | +1.253 | 1.9e-21 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.647 | 1.624 | 1.628 | 1.622 | 1.619 | +0.132 | 8e-15 | better |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.693 | 6.659 | 6.664 | 6.666 | 6.651 | +0.880 | 1.2e-32 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.657 | 2.654 | 2.652 | 2.651 | 2.653 | +0.126 | 3.6e-20 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 5.416 | 5.410 | 5.401 | 5.401 | +1.049 | 9.3e-42 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.564 | 0.548 | 0.546 | 0.545 | 0.542 | +0.099 | 5.1e-42 | better |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 37.3% | 37.1% | 37.0% | 37.2% | 37.0% | +0.041 | 1.1e-11 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.324 | 3.440 | 3.363 | 3.365 | 3.342 | +0.351 | 0.46 | tie |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.751 | 0.678 | 0.702 | 0.696 | 0.675 | +0.083 | 0.084 | tie |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 32.2% | 30.8% | 30.1% | 29.4% | 29.1% | +0.024 | 0.4 | tie |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.014 | 0.015 | 0.015 | 0.015 | 0.014 | +0.001 | 0.46 | tie |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | -0.683 | 6.5e-31 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.253 | 9.142 | 8.810 | 9.031 | 8.990 | +3.076 | 1.8e-21 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.341 | 0.337 | 0.336 | 0.340 | +0.135 | 1.7e-24 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 5.416 | 5.410 | 5.401 | 5.401 | +1.049 | 9.3e-42 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.731 | 1.769 | 1.744 | 1.744 | 1.737 | -0.108 | 1.8e-09 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.341 | 0.337 | 0.336 | 0.340 | +0.135 | 1.7e-24 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.907 | 2.902 | 2.900 | 2.899 | 2.899 | +0.175 | 2.2e-21 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.291 | 4.308 | 4.308 | 4.310 | 4.315 | -0.029 | 0.011 | worse |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.230 | 0.207 | 0.215 | 0.213 | 0.206 | +0.025 | 0.065 | tie |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.464 | 3.656 | 3.602 | 3.541 | 3.598 | -0.369 | 1.3e-14 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.672 | 3.572 | 3.591 | 3.605 | 3.554 | +1.768 | 1.1e-13 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 21.7% | 22.9% | 23.3% | 23.3% | 23.8% | +0.031 | 9.5e-08 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.940 | 1.999 | 2.002 | 1.994 | 1.989 | +0.668 | 2.1e-38 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.675 | 3.505 | 3.381 | 3.391 | 3.401 | +2.564 | 2e-30 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 133.216 | 132.830 | 132.677 | 132.465 | 132.459 | +25.737 | 9.9e-42 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 11.124 | 11.287 | 11.301 | 11.299 | 11.329 | -0.561 | 1.5e-30 | worse |
| decision time ms | 0.012 | 0.014 | 0.016 | 0.011 | 0.013 | 0.014 | 1.288 | 15.561 | 15.478 | 15.444 | 15.467 | 15.477 | +14.273 | 1.2e-47 | worse |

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
| E_g1 | 4.942 | 0.939 | 5.293 |
| E_g2 | 5.004 | 0.961 | 5.286 |
| E_g3 | 5.003 | 0.949 | 5.275 |
| E_g4 | 5.040 | 0.953 | 5.251 |

## Weak-spot check per variant on v1_val, external, v1_test (n=289): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 14/14 | 0 |
| E_g1 | 3.306 | 14.479 | 3.785 | 1.060 | 13/14 | 1 |
| E_g2 | 3.329 | 14.486 | 3.800 | 1.102 | 14/14 | 1 |
| E_g3 | 3.320 | 14.479 | 3.793 | 1.089 | 13/14 | 3 |
| E_g4 | 3.324 | 14.438 | 3.781 | 1.128 | 14/14 | 2 |

## Secondary metrics, pooled means (QoE with switch weight k counts the smoothness penalty k times)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | E_g1 | E_g2 | E_g3 | E_g4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.324 | 3.440 | 3.363 | 3.365 | 3.342 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.751 | 0.678 | 0.702 | 0.696 | 0.675 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.322 | 0.308 | 0.301 | 0.294 | 0.291 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.464 | 3.656 | 3.602 | 3.541 | 3.598 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.253 | 9.142 | 8.810 | 9.031 | 8.990 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.341 | 0.337 | 0.336 | 0.340 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.675 | 3.505 | 3.381 | 3.391 | 3.401 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 5.416 | 5.410 | 5.401 | 5.401 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.657 | 2.654 | 2.652 | 2.651 | 2.653 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.334 | -0.453 | -0.377 | -0.387 | -0.368 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.647 | 1.624 | 1.628 | 1.622 | 1.619 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.987 | 2.965 | 2.992 | 2.984 | 2.983 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.273 | 2.282 | 2.319 | 2.311 | 2.303 |

## Secondary weak spots per variant (pooled Wilcoxon, BH over metrics x competitors)

| variant | QoE fails | significantly worse | worse mean, not significant |
|---|---|---|---|
| E | 0 | 14 | 12 |
| E_g1 | 1 | 14 | 11 |
| E_g2 | 1 | 14 | 7 |
| E_g3 | 3 | 14 | 7 |
| E_g4 | 2 | 14 | 7 |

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

### E_g1: failed checks

* scenario norway_3g:train: -1.832 vs best competitor -1.670
* secondary, significantly worse: switches vs dashjs_throughput: +3.602 (p 3.3e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.021 (p 0.0045)
* secondary, significantly worse: switches vs hlsjs: +6.948 (p 5.2e-40)
* secondary, significantly worse: switches vs festive: +5.675 (p 1.8e-42)
* secondary, significantly worse: switches vs robustmpc: +2.965 (p 9.9e-20)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.115 (p 8.2e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.232 (p 9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.302 (p 1.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.119 (p 2.4e-21)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.235 (p 1.1e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.408 (p 1e-37)
* secondary, significantly worse: oscillations vs festive: +3.284 (p 2.7e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.394 (p 2.8e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.146 (p 7.3e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.122 (p 0.86)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.006 (p 0.46)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.468 (p 0.48)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.010 (p 0.73)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.007 (p 0.82)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.021 (p 0.47)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.010 (p 0.75)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.193 (p 0.15)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.388 (p 0.42)
* secondary, worse mean (n.s.): switches vs bola: +0.107 (p 0.44)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.121 (p 0.25)

### E_g2: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.009
* secondary, significantly worse: switches vs dashjs_throughput: +3.270 (p 1.2e-26)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.689 (p 0.026)
* secondary, significantly worse: switches vs hlsjs: +6.616 (p 1.5e-39)
* secondary, significantly worse: switches vs festive: +5.343 (p 9.2e-42)
* secondary, significantly worse: switches vs robustmpc: +2.633 (p 2e-17)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.111 (p 2.1e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.228 (p 8.9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.298 (p 2.8e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.115 (p 1.6e-20)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.111 (p 2.2e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.284 (p 1.4e-37)
* secondary, significantly worse: oscillations vs festive: +3.159 (p 5.5e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.270 (p 2.1e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.152 (p 1.9e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.045 (p 0.69)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.391 (p 0.68)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.035 (p 0.44)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.014 (p 0.67)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.003 (p 0.93)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.138 (p 0.26)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.334 (p 0.59)

### E_g3: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.007
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.004
* scenario norway_3g:car: 0.581 vs best competitor 0.588
* secondary, significantly worse: switches vs dashjs_throughput: +3.491 (p 4.5e-28)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.910 (p 0.0097)
* secondary, significantly worse: switches vs hlsjs: +6.837 (p 4.4e-40)
* secondary, significantly worse: switches vs festive: +5.564 (p 1.2e-42)
* secondary, significantly worse: switches vs robustmpc: +2.855 (p 4.2e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.111 (p 4.8e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.227 (p 7.7e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.297 (p 1.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.114 (p 1e-21)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.121 (p 2e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.294 (p 7e-38)
* secondary, significantly worse: oscillations vs festive: +3.170 (p 5e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.280 (p 3.2e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.161 (p 1.7e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.047 (p 0.8)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.393 (p 0.86)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.028 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.007 (p 0.84)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.077 (p 0.22)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.273 (p 0.62)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.007 (p 0.44)

### E_g4: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.003
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.012
* secondary, significantly worse: switches vs dashjs_throughput: +3.450 (p 3.5e-28)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.869 (p 0.0095)
* secondary, significantly worse: switches vs hlsjs: +6.796 (p 6.2e-40)
* secondary, significantly worse: switches vs festive: +5.522 (p 2.2e-42)
* secondary, significantly worse: switches vs robustmpc: +2.813 (p 1.9e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.114 (p 2.5e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.231 (p 7.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.301 (p 1.4e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.118 (p 6.2e-21)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.131 (p 2.8e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.304 (p 6.4e-38)
* secondary, significantly worse: oscillations vs festive: +3.180 (p 1.9e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.291 (p 1.3e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.161 (p 1.2e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.024 (p 0.5)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.370 (p 0.84)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.007 (p 0.78)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.003 (p 0.92)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.135 (p 0.29)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.330 (p 0.67)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.017 (p 0.36)
