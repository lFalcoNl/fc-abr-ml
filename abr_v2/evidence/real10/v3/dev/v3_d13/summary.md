# v3 development run v3_d13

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
| E | **14.523** | 3.806 | 1.132 | 3.344 |
| E_mu20 | 14.497 | 3.818 | **1.134** | 3.352 |
| E_wo0 | 14.523 | 3.807 | 1.119 | 3.341 |
| E_wo1 | 14.520 | 3.776 | 1.128 | 3.324 |
| E_wo2 | 14.520 | **3.860** | 1.118 | **3.374** |
| E_wo3 | 14.520 | 3.801 | 1.113 | 3.335 |
| E_wo4 | 14.523 | 3.818 | 1.104 | 3.343 |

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
| E_mu20 | 14.573 | 14.406 | 12.183 | 12.400 | 0.577 | -1.484 | 6.853 | -1.842 | -5.859 | 0.649 | 11.587 | 12.807 | 8.548 | -0.918 |
| E_wo0 | 14.594 | 14.439 | 12.022 | 12.322 | 0.586 | -1.478 | 6.845 | -1.824 | -5.972 | 0.653 | 11.684 | 12.850 | 8.810 | -0.921 |
| E_wo1 | 14.594 | 14.433 | 12.062 | 12.230 | 0.577 | -1.480 | 6.843 | -1.867 | -5.847 | 0.672 | 11.668 | 12.841 | 8.753 | -0.935 |
| E_wo2 | 14.594 | 14.433 | 12.062 | 12.547 | 0.585 | -1.481 | 6.866 | -1.868 | -5.972 | 0.672 | 11.648 | 12.850 | 8.742 | -0.914 |
| E_wo3 | 14.594 | 14.433 | 12.044 | 12.303 | 0.576 | -1.509 | 6.881 | -1.894 | -5.968 | 0.668 | 11.676 | 12.843 | 8.762 | -0.920 |
| E_wo4 | 14.594 | 14.439 | 12.044 | 12.420 | 0.583 | -1.481 | 6.859 | -1.921 | -5.970 | 0.672 | 11.668 | 12.850 | 8.742 | -0.936 |

E: above the best competitor in 14/14 scenarios
E_mu20: above the best competitor in 14/14 scenarios
E_wo0: above the best competitor in 14/14 scenarios
E_wo1: above the best competitor in 14/14 scenarios
E_wo2: above the best competitor in 14/14 scenarios
E_wo3: above the best competitor in 14/14 scenarios
E_wo4: above the best competitor in 14/14 scenarios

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
| E_mu20 | 3.352 | 0.191 | -2.099 | -7.597 |
| E_wo0 | 3.341 | 0.213 | -2.151 | -7.820 |
| E_wo1 | 3.324 | 0.221 | -2.335 | -7.887 |
| E_wo2 | 3.374 | 0.187 | -2.073 | -7.540 |
| E_wo3 | 3.335 | 0.229 | -2.138 | -7.841 |
| E_wo4 | 3.343 | 0.191 | -2.318 | -7.742 |

E CVaR10 minus each competitor's: dashjs_throughput +2.544, bola +0.845, dashjs_dynamic +2.805, bba0 +44.461, hlsjs +9.845, festive +1.780, robustmpc +0.419

## Every benchmark metric, pooled (mean per session; last columns: E vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | E_mu20 | E_wo0 | E_wo1 | E_wo2 | E_wo3 | E_wo4 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.344 | 3.352 | 3.341 | 3.324 | 3.374 | 3.335 | 3.343 | +1.023 | 7.6e-30 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.610 | 4.579 | 4.608 | 4.606 | 4.610 | 4.607 | 4.604 | +0.944 | 1.3e-32 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.334 | -0.215 | -0.341 | -0.403 | -0.219 | -0.361 | -0.323 | +1.253 | 1.9e-21 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.647 | 1.640 | 1.642 | 1.643 | 1.649 | 1.648 | 1.647 | +0.132 | 8e-15 | better |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.693 | 6.675 | 6.686 | 6.690 | 6.700 | 6.687 | 6.688 | +0.880 | 1.2e-32 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.657 | 2.653 | 2.658 | 2.658 | 2.653 | 2.656 | 2.656 | +0.126 | 3.6e-20 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 5.391 | 5.430 | 5.433 | 5.420 | 5.433 | 5.427 | +1.049 | 9.3e-42 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.564 | 0.558 | 0.561 | 0.563 | 0.562 | 0.565 | 0.565 | +0.099 | 5.1e-42 | better |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 37.3% | 37.1% | 37.2% | 37.3% | 37.2% | 37.2% | 37.2% | +0.041 | 1.1e-11 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.324 | 3.163 | 3.329 | 3.393 | 3.200 | 3.350 | 3.306 | +0.351 | 0.46 | tie |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.751 | 0.723 | 0.734 | 0.751 | 0.761 | 0.754 | 0.754 | +0.083 | 0.084 | tie |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 32.2% | 30.4% | 31.8% | 33.2% | 31.8% | 33.2% | 31.8% | +0.024 | 0.4 | tie |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.014 | 0.014 | 0.014 | 0.015 | 0.014 | 0.015 | 0.015 | +0.001 | 0.46 | tie |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | -0.683 | 6.5e-31 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.253 | 9.512 | 9.263 | 9.270 | 9.298 | 9.308 | 9.356 | +3.076 | 1.8e-21 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.361 | 0.357 | 0.355 | 0.356 | 0.359 | 0.359 | +0.135 | 1.7e-24 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 5.391 | 5.430 | 5.433 | 5.420 | 5.433 | 5.427 | +1.049 | 9.3e-42 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.731 | 1.678 | 1.733 | 1.754 | 1.691 | 1.739 | 1.725 | -0.108 | 1.8e-09 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.361 | 0.357 | 0.355 | 0.356 | 0.359 | 0.359 | +0.135 | 1.7e-24 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.907 | 2.896 | 2.906 | 2.910 | 2.902 | 2.907 | 2.905 | +0.175 | 2.2e-21 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.291 | 4.303 | 4.297 | 4.288 | 4.291 | 4.287 | 4.291 | -0.029 | 0.011 | worse |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.230 | 0.221 | 0.224 | 0.230 | 0.233 | 0.231 | 0.231 | +0.025 | 0.065 | tie |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.464 | 3.334 | 3.472 | 3.578 | 3.267 | 3.484 | 3.393 | -0.369 | 1.3e-14 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.672 | 3.583 | 3.681 | 3.640 | 3.639 | 3.665 | 3.630 | +1.768 | 1.1e-13 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 21.7% | 22.1% | 21.9% | 21.7% | 21.8% | 21.5% | 21.5% | +0.031 | 9.5e-08 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.940 | 1.868 | 1.945 | 1.903 | 1.910 | 1.919 | 1.906 | +0.668 | 2.1e-38 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.675 | 3.827 | 3.706 | 3.682 | 3.720 | 3.696 | 3.789 | +2.564 | 2e-30 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 133.216 | 132.203 | 133.169 | 133.236 | 132.925 | 133.245 | 133.093 | +25.737 | 9.9e-42 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 11.124 | 11.189 | 11.151 | 11.143 | 11.127 | 11.115 | 11.123 | -0.561 | 1.5e-30 | worse |
| decision time ms | 0.017 | 0.022 | 0.024 | 0.017 | 0.019 | 0.021 | 1.927 | 22.720 | 22.749 | 22.546 | 22.577 | 22.606 | 22.496 | 22.477 | +20.793 | 1.2e-47 | worse |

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
| E_mu20 | 5.047 | 0.910 | 5.394 |
| E_wo0 | 5.062 | 0.927 | 5.324 |
| E_wo1 | 5.072 | 0.910 | 5.285 |
| E_wo2 | 5.044 | 0.928 | 5.442 |
| E_wo3 | 5.053 | 0.924 | 5.316 |
| E_wo4 | 5.038 | 0.910 | 5.374 |

## Weak-spot check per variant on v1_val, external, v1_test (n=289): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 14/14 | 0 |
| E_mu20 | 3.352 | 14.497 | 3.818 | 1.134 | 14/14 | 2 |
| E_wo0 | 3.341 | 14.523 | 3.807 | 1.119 | 14/14 | 1 |
| E_wo1 | 3.324 | 14.520 | 3.776 | 1.128 | 14/14 | 1 |
| E_wo2 | 3.374 | 14.520 | 3.860 | 1.118 | 14/14 | 1 |
| E_wo3 | 3.335 | 14.520 | 3.801 | 1.113 | 14/14 | 0 |
| E_wo4 | 3.343 | 14.523 | 3.818 | 1.104 | 14/14 | 1 |

## Secondary metrics, pooled means (QoE with switch weight k counts the smoothness penalty k times)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | E_mu20 | E_wo0 | E_wo1 | E_wo2 | E_wo3 | E_wo4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.324 | 3.163 | 3.329 | 3.393 | 3.200 | 3.350 | 3.306 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.751 | 0.723 | 0.734 | 0.751 | 0.761 | 0.754 | 0.754 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.322 | 0.304 | 0.318 | 0.332 | 0.318 | 0.332 | 0.318 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.464 | 3.334 | 3.472 | 3.578 | 3.267 | 3.484 | 3.393 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.253 | 9.512 | 9.263 | 9.270 | 9.298 | 9.308 | 9.356 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.361 | 0.357 | 0.355 | 0.356 | 0.359 | 0.359 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.675 | 3.827 | 3.706 | 3.682 | 3.720 | 3.696 | 3.789 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 5.391 | 5.430 | 5.433 | 5.420 | 5.433 | 5.427 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.657 | 2.653 | 2.658 | 2.658 | 2.653 | 2.656 | 2.656 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.334 | -0.215 | -0.341 | -0.403 | -0.219 | -0.361 | -0.323 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.647 | 1.640 | 1.642 | 1.643 | 1.649 | 1.648 | 1.647 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.987 | 2.991 | 2.984 | 2.969 | 3.018 | 2.976 | 2.983 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.273 | 2.269 | 2.271 | 2.259 | 2.306 | 2.259 | 2.265 |

## Secondary weak spots per variant (pooled Wilcoxon, BH over metrics x competitors)

| variant | QoE fails | significantly worse | worse mean, not significant |
|---|---|---|---|
| E | 0 | 14 | 12 |
| E_mu20 | 2 | 14 | 9 |
| E_wo0 | 1 | 14 | 12 |
| E_wo1 | 1 | 14 | 12 |
| E_wo2 | 1 | 14 | 10 |
| E_wo3 | 0 | 14 | 13 |
| E_wo4 | 1 | 14 | 11 |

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

### E_mu20: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.004
* secondary, significantly worse: switches vs dashjs_throughput: +3.972 (p 9.9e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.391 (p 0.00035)
* secondary, significantly worse: switches vs hlsjs: +7.318 (p 1.1e-40)
* secondary, significantly worse: switches vs festive: +6.045 (p 2.6e-43)
* secondary, significantly worse: switches vs robustmpc: +3.336 (p 4.8e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.135 (p 4.2e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.252 (p 2.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.322 (p 7.2e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.138 (p 3e-26)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.557 (p 2.6e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.730 (p 1.1e-38)
* secondary, significantly worse: oscillations vs festive: +3.606 (p 1.2e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.716 (p 1.7e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.171 (p 9.2e-07)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.190 (p 1)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.055 (p 0.29)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.003 (p 0.92)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.017 (p 0.58)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.007 (p 0.86)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.066 (p 0.85)
* secondary, worse mean (n.s.): switches vs bola: +0.478 (p 0.12)
* secondary, worse mean (n.s.): oscillations vs bola: +0.256 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.443 (p 0.051)

### E_wo0: failed checks

* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* secondary, significantly worse: switches vs dashjs_throughput: +3.723 (p 7e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.142 (p 0.0024)
* secondary, significantly worse: switches vs hlsjs: +7.069 (p 6.3e-40)
* secondary, significantly worse: switches vs festive: +5.796 (p 2.8e-42)
* secondary, significantly worse: switches vs robustmpc: +3.087 (p 4.5e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.131 (p 1.2e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.247 (p 3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.317 (p 7.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.134 (p 5e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.436 (p 1e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.609 (p 8.1e-39)
* secondary, significantly worse: oscillations vs festive: +3.484 (p 1.5e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.595 (p 7.4e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.132 (p 0.00011)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.011 (p 1)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.357 (p 0.54)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.066 (p 0.2)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.52)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.010 (p 0.72)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.031 (p 0.29)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.021 (p 0.49)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.008 (p 0.56)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.204 (p 0.99)
* secondary, worse mean (n.s.): switches vs bola: +0.228 (p 0.3)
* secondary, worse mean (n.s.): oscillations vs bola: +0.135 (p 0.29)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.322 (p 0.14)

### E_wo1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* secondary, significantly worse: switches vs dashjs_throughput: +3.730 (p 2.1e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.149 (p 0.002)
* secondary, significantly worse: switches vs hlsjs: +7.076 (p 3.8e-40)
* secondary, significantly worse: switches vs festive: +5.803 (p 6e-43)
* secondary, significantly worse: switches vs robustmpc: +3.093 (p 1.4e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.129 (p 9e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.246 (p 3.4e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.316 (p 5.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.133 (p 8.7e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.412 (p 2.3e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.585 (p 1.6e-38)
* secondary, significantly worse: oscillations vs festive: +3.460 (p 2.5e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.571 (p 2.9e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.129 (p 0.00022)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.076 (p 0.72)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.421 (p 0.26)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.083 (p 0.062)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.031 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.024 (p 0.37)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.045 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.035 (p 0.23)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.115 (p 0.31)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.310 (p 0.73)
* secondary, worse mean (n.s.): switches vs bola: +0.235 (p 0.29)
* secondary, worse mean (n.s.): oscillations vs bola: +0.111 (p 0.31)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.298 (p 0.15)

### E_wo2: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.012
* secondary, significantly worse: switches vs dashjs_throughput: +3.758 (p 1.7e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.176 (p 0.0019)
* secondary, significantly worse: switches vs hlsjs: +7.104 (p 3.8e-40)
* secondary, significantly worse: switches vs festive: +5.830 (p 4.1e-43)
* secondary, significantly worse: switches vs robustmpc: +3.121 (p 1.4e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.130 (p 2.7e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.247 (p 4.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.317 (p 5.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.134 (p 2.1e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.450 (p 8e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.623 (p 3.2e-38)
* secondary, significantly worse: oscillations vs festive: +3.498 (p 5.7e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.609 (p 3.4e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.142 (p 5.3e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.227 (p 0.74)
* secondary, worse mean (n.s.): stall events vs bola: +0.010 (p 0.89)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.093 (p 0.1)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.53)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.010 (p 0.74)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.031 (p 0.3)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.021 (p 0.5)
* secondary, worse mean (n.s.): switches vs bola: +0.263 (p 0.28)
* secondary, worse mean (n.s.): oscillations vs bola: +0.149 (p 0.28)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.336 (p 0.12)

### E_wo3: failed checks

* none
* secondary, significantly worse: switches vs dashjs_throughput: +3.768 (p 9.9e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.187 (p 0.0016)
* secondary, significantly worse: switches vs hlsjs: +7.114 (p 3.8e-40)
* secondary, significantly worse: switches vs festive: +5.841 (p 1e-42)
* secondary, significantly worse: switches vs robustmpc: +3.131 (p 6.6e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.133 (p 1.2e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.250 (p 2.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.320 (p 5.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.136 (p 4.2e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.426 (p 2.7e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.599 (p 8.1e-39)
* secondary, significantly worse: oscillations vs festive: +3.474 (p 1.4e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.585 (p 2.1e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.129 (p 0.00021)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.032 (p 0.88)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.377 (p 0.42)
* secondary, worse mean (n.s.): stall events vs bola: +0.003 (p 0.88)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.087 (p 0.062)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.031 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.024 (p 0.38)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.045 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.035 (p 0.24)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.020 (p 0.44)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.216 (p 0.88)
* secondary, worse mean (n.s.): switches vs bola: +0.273 (p 0.25)
* secondary, worse mean (n.s.): oscillations vs bola: +0.125 (p 0.26)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.311 (p 0.12)

### E_wo4: failed checks

* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.006
* secondary, significantly worse: switches vs dashjs_throughput: +3.817 (p 2.3e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.235 (p 0.0011)
* secondary, significantly worse: switches vs hlsjs: +7.163 (p 3e-40)
* secondary, significantly worse: switches vs festive: +5.889 (p 7.6e-43)
* secondary, significantly worse: switches vs robustmpc: +3.180 (p 4.7e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.133 (p 2.3e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.250 (p 2.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.320 (p 4.4e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.137 (p 1.1e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.519 (p 1.1e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.692 (p 1.1e-38)
* secondary, significantly worse: oscillations vs festive: +3.567 (p 1.8e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.678 (p 2.4e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.135 (p 7.1e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.333 (p 0.4)
* secondary, worse mean (n.s.): stall events vs bola: +0.003 (p 0.93)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.087 (p 0.087)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.52)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.010 (p 0.72)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.031 (p 0.3)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.021 (p 0.49)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.125 (p 0.88)
* secondary, worse mean (n.s.): switches vs bola: +0.322 (p 0.23)
* secondary, worse mean (n.s.): oscillations vs bola: +0.218 (p 0.21)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.405 (p 0.086)
