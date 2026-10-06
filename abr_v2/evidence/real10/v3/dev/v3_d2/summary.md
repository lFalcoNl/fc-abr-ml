# v3 development run v3_d2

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
| base | 14.555 | 3.743 | **1.116** | 3.300 |
| xf_t | **14.608** | **3.781** | 1.035 | 3.300 |
| xf_te | 14.588 | 3.774 | 1.090 | **3.313** |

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
| xf_t | 14.673 | 14.530 | 11.904 | 12.387 | 0.275 | -1.145 | 6.512 | -1.813 | -6.018 | 0.146 | 11.730 | 12.743 | 8.942 | -0.952 |
| xf_te | 14.720 | 14.430 | 11.895 | 12.277 | 0.429 | -1.151 | 6.578 | -1.750 | -5.926 | 0.214 | 11.930 | 12.720 | 8.947 | -0.943 |

base: above the best competitor in 12/14 scenarios (not in: norway_3g:metro, norway_3g:car)
xf_t: above the best competitor in 12/14 scenarios (not in: norway_3g:metro, norway_3g:car)
xf_te: above the best competitor in 13/14 scenarios (not in: norway_3g:car)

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
| xf_t | 3.300 | -0.026 | -1.962 | -7.199 |
| xf_te | 3.313 | 0.020 | -1.859 | -7.213 |

base CVaR10 minus each competitor's: dashjs_throughput +3.107, bola +1.407, dashjs_dynamic +3.367, bba0 +45.023, hlsjs +10.407, festive +2.342, robustmpc +0.981

## Every benchmark metric, pooled (mean per session; last columns: base vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | base | xf_t | xf_te | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.300 | 3.300 | 3.313 | +0.979 | 2e-23 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.455 | 4.454 | 4.476 | +0.789 | 4.5e-09 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.057 | -0.054 | -0.069 | +1.531 | 7.1e-25 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.450 | 1.460 | 1.483 | -0.065 | 0.00057 | worse |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.348 | 6.330 | 6.379 | +0.535 | 8.6e-07 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.634 | 2.634 | 2.640 | +0.102 | 1.4e-09 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.206 | 5.210 | 5.242 | +0.824 | 0.0078 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.389 | 0.396 | 0.403 | -0.077 | 1.9e-12 | worse |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 35.1% | 34.9% | 35.3% | +0.019 | 0.0098 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 2.847 | 2.840 | 2.874 | -0.125 | 0.0015 | better |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.519 | 0.536 | 0.540 | -0.149 | 0.0087 | better |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 21.5% | 21.1% | 21.5% | -0.083 | 0.0026 | better |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.012 | 0.012 | 0.012 | -0.001 | 0.0017 | better |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.990 | 1.995 | 1.999 | -0.670 | 5.6e-30 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 7.744 | 7.799 | 7.266 | +1.567 | 3.3e-09 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.327 | 0.332 | 0.338 | +0.104 | 0.00024 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.206 | 5.210 | 5.242 | +0.824 | 0.0078 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.580 | 1.579 | 1.591 | -0.260 | 7.8e-19 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.327 | 0.332 | 0.338 | +0.104 | 0.00024 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.859 | 2.854 | 2.866 | +0.126 | 0.0062 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.375 | 4.374 | 4.372 | +0.055 | 2.5e-11 | better |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.159 | 0.164 | 0.165 | -0.046 | 0.0084 | better |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.383 | 3.313 | 3.375 | -0.450 | 1.3e-18 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.641 | 3.656 | 3.678 | +1.737 | 1e-09 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 28.2% | 26.7% | 26.9% | +0.096 | 9.1e-23 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.575 | 1.625 | 1.604 | +0.303 | 0.00078 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 2.779 | 2.706 | 2.294 | +1.668 | 7.8e-22 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 127.683 | 127.776 | 128.552 | +20.205 | 0.0076 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 12.119 | 12.092 | 12.061 | +0.434 | 1.9e-10 | better |
| decision time ms | 0.019 | 0.023 | 0.026 | 0.018 | 0.021 | 0.022 | 1.937 | 20.222 | 20.187 | 20.243 | +18.285 | 1.2e-47 | worse |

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
| xf_t | 4.951 | 0.900 | 5.321 |
| xf_te | 4.977 | 0.913 | 5.323 |

## Weak-spot check per variant on v1_val, external (n=199): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| base | 2.410 | 14.485 | 2.209 | 1.188 | 12/14 | 8 |
| xf_t | 2.386 | 14.571 | 2.209 | 1.070 | 12/14 | 8 |

### base: failed checks

* per-session pooled vs bola: won 95/199, median -0.057, p 4e-05
* mean easy vs dashjs_throughput: tie (+1.035, p 0.055)
* per-session easy vs dashjs_throughput: won 5/7, median +0.725, p 0.11
* mean easy vs hlsjs: tie (+2.306, p 0.061)
* per-session medium vs bola: won 63/147, median -0.094, p 0.014
* per-session medium vs festive: won 72/147, median -0.008, p 9e-05
* scenario norway_3g:metro: -4.602 vs best competitor -4.532
* scenario norway_3g:car: 0.010 vs best competitor 0.476

### xf_t: failed checks

* per-session pooled vs bola: won 94/199, median -0.069, p 7.2e-05
* mean easy vs dashjs_throughput: tie (+1.121, p 0.06)
* per-session easy vs dashjs_throughput: won 5/7, median +0.725, p 0.11
* mean easy vs hlsjs: tie (+2.392, p 0.061)
* per-session medium vs bola: won 63/147, median -0.094, p 0.011
* per-session medium vs festive: won 73/147, median -0.008, p 0.00015
* scenario norway_3g:metro: -4.597 vs best competitor -4.532
* scenario norway_3g:car: 0.000 vs best competitor 0.476
