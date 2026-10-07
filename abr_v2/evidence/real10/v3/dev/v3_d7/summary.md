# v3 development run v3_d7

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
| B | 14.530 | **3.824** | 1.143 | **3.359** |
| B_hb05 | 14.507 | 3.810 | 1.142 | 3.349 |
| B_hb1 | 14.507 | 3.695 | 1.196 | 3.294 |
| B_hb2 | 14.563 | 3.656 | 1.215 | 3.277 |
| B_tr01_hb1 | **14.602** | 3.697 | 1.165 | 3.289 |
| B_tr01_hb05 | 14.546 | 3.775 | 1.100 | 3.315 |
| B_sw15_hb1 | 14.491 | 3.697 | 1.186 | 3.291 |
| B_nouh_hb1 | 14.530 | 3.734 | **1.260** | 3.340 |
| B_tr01 | 14.546 | 3.786 | 1.083 | 3.316 |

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
| B_hb05 | 14.624 | 14.368 | 11.974 | 12.453 | 0.443 | -1.332 | 6.839 | -1.931 | -5.815 | 0.512 | 11.577 | 12.772 | 8.453 | -0.918 |
| B_hb1 | 14.624 | 14.368 | 11.974 | 12.213 | 0.318 | -1.259 | 6.834 | -1.884 | -5.585 | 0.436 | 11.577 | 12.772 | 8.521 | -1.016 |
| B_hb2 | 14.726 | 14.368 | 11.911 | 12.147 | 0.376 | -1.069 | 6.731 | -1.690 | -5.692 | 0.221 | 11.611 | 12.680 | 8.501 | -1.051 |
| B_tr01_hb1 | 14.757 | 14.417 | 11.996 | 12.196 | 0.325 | -1.229 | 6.705 | -1.860 | -5.535 | 0.436 | 11.680 | 12.852 | 8.684 | -1.026 |
| B_tr01_hb05 | 14.655 | 14.417 | 11.996 | 12.210 | 0.443 | -1.330 | 6.778 | -1.926 | -5.939 | 0.512 | 11.618 | 12.852 | 8.684 | -0.907 |
| B_sw15_hb1 | 14.553 | 14.417 | 11.970 | 12.203 | 0.358 | -1.242 | 6.873 | -1.895 | -5.758 | 0.381 | 11.598 | 12.808 | 8.454 | -1.011 |
| B_nouh_hb1 | 14.665 | 14.368 | 11.984 | 12.267 | 0.320 | -1.259 | 6.991 | -1.879 | -5.585 | 0.436 | 11.640 | 12.870 | 9.088 | -1.011 |
| B_tr01 | 14.655 | 14.417 | 11.996 | 12.190 | 0.401 | -1.405 | 6.767 | -1.912 | -5.972 | 0.610 | 11.649 | 12.852 | 8.678 | -0.877 |

B: above the best competitor in 14/14 scenarios
B_hb05: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
B_hb1: above the best competitor in 12/14 scenarios (not in: norway_3g:car, norway_3g:tram)
B_hb2: above the best competitor in 12/14 scenarios (not in: norway_3g:car, norway_3g:tram)
B_tr01_hb1: above the best competitor in 12/14 scenarios (not in: norway_3g:car, norway_3g:tram)
B_tr01_hb05: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
B_sw15_hb1: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
B_nouh_hb1: above the best competitor in 13/14 scenarios (not in: norway_3g:car)
B_tr01: above the best competitor in 14/14 scenarios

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
| B_hb05 | 3.349 | 0.123 | -1.973 | -7.366 |
| B_hb1 | 3.294 | 0.016 | -2.054 | -7.406 |
| B_hb2 | 3.277 | -0.186 | -2.003 | -7.178 |
| B_tr01_hb1 | 3.289 | 0.029 | -2.054 | -7.410 |
| B_tr01_hb05 | 3.315 | 0.140 | -2.092 | -7.707 |
| B_sw15_hb1 | 3.291 | 0.033 | -2.108 | -7.432 |
| B_nouh_hb1 | 3.340 | 0.029 | -1.991 | -7.343 |
| B_tr01 | 3.316 | 0.145 | -2.020 | -7.833 |

B CVaR10 minus each competitor's: dashjs_throughput +2.807, bola +1.108, dashjs_dynamic +3.067, bba0 +44.724, hlsjs +10.108, festive +2.043, robustmpc +0.682

## Every benchmark metric, pooled (mean per session; last columns: B vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | B | B_hb05 | B_hb1 | B_hb2 | B_tr01_hb1 | B_tr01_hb05 | B_sw15_hb1 | B_nouh_hb1 | B_tr01 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.359 | 3.349 | 3.294 | 3.277 | 3.289 | 3.315 | 3.291 | 3.340 | 3.316 | +1.039 | 1.1e-30 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.562 | 4.536 | 4.484 | 4.424 | 4.503 | 4.552 | 4.492 | 4.532 | 4.576 | +0.896 | 1.9e-29 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.136 | -0.099 | -0.166 | -0.054 | -0.239 | -0.280 | -0.198 | -0.123 | -0.345 | +1.452 | 3.5e-25 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.618 | 1.562 | 1.447 | 1.331 | 1.457 | 1.567 | 1.457 | 1.460 | 1.616 | +0.104 | 4.2e-09 | better |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.620 | 6.578 | 6.476 | 6.380 | 6.491 | 6.573 | 6.492 | 6.541 | 6.618 | +0.807 | 6.3e-30 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.641 | 2.637 | 2.636 | 2.630 | 2.634 | 2.641 | 2.639 | 2.648 | 2.645 | +0.109 | 1.9e-16 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.322 | 5.269 | 5.197 | 5.095 | 5.230 | 5.305 | 5.223 | 5.250 | 5.360 | +0.939 | 3.7e-26 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.519 | 0.466 | 0.398 | 0.335 | 0.406 | 0.475 | 0.407 | 0.403 | 0.528 | +0.054 | 9.5e-20 | better |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 36.1% | 36.0% | 35.5% | 34.9% | 35.7% | 36.1% | 35.8% | 35.9% | 36.4% | +0.030 | 8.5e-07 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.060 | 2.992 | 3.008 | 2.824 | 3.107 | 3.204 | 3.052 | 3.014 | 3.299 | +0.087 | 0.47 | tie |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.664 | 0.637 | 0.602 | 0.550 | 0.633 | 0.640 | 0.606 | 0.606 | 0.675 | -0.003 | 0.94 | tie |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 27.7% | 27.0% | 26.6% | 23.9% | 28.4% | 27.0% | 26.6% | 27.3% | 28.4% | -0.021 | 0.47 | tie |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.013 | 0.013 | 0.013 | 0.012 | 0.014 | 0.014 | 0.013 | 0.013 | 0.014 | +0.000 | 0.47 | tie |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | -0.683 | 1.5e-30 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 7.972 | 5.052 | 3.533 | 2.343 | 3.619 | 5.218 | 3.713 | 3.633 | 8.083 | +1.796 | 4.4e-12 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.317 | 0.297 | 0.276 | 0.250 | 0.281 | 0.298 | 0.290 | 0.280 | 0.320 | +0.095 | 5.7e-16 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.322 | 5.269 | 5.197 | 5.095 | 5.230 | 5.305 | 5.223 | 5.250 | 5.360 | +0.939 | 3.7e-26 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.645 | 1.623 | 1.628 | 1.568 | 1.660 | 1.692 | 1.642 | 1.630 | 1.723 | -0.195 | 6.4e-14 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.317 | 0.297 | 0.276 | 0.250 | 0.281 | 0.298 | 0.290 | 0.280 | 0.320 | +0.095 | 5.7e-16 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.876 | 2.868 | 2.865 | 2.855 | 2.871 | 2.877 | 2.867 | 2.883 | 2.886 | +0.144 | 1.9e-12 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.326 | 4.335 | 4.344 | 4.363 | 4.330 | 4.332 | 4.343 | 4.342 | 4.320 | +0.007 | 2.1e-06 | better |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.203 | 0.195 | 0.184 | 0.168 | 0.194 | 0.196 | 0.185 | 0.185 | 0.206 | -0.001 | 1 | tie |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.313 | 3.297 | 3.427 | 3.348 | 3.489 | 3.546 | 3.466 | 3.429 | 3.569 | -0.519 | 3.3e-15 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.443 | 3.435 | 3.445 | 3.444 | 3.478 | 3.470 | 3.445 | 3.725 | 3.466 | +1.539 | 4.8e-09 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 23.5% | 30.8% | 41.8% | 52.4% | 40.2% | 29.2% | 40.0% | 41.4% | 23.4% | +0.049 | 1.9e-13 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.849 | 2.043 | 1.993 | 1.493 | 2.055 | 2.087 | 2.041 | 1.980 | 1.906 | +0.577 | 3.3e-33 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 2.768 | 1.131 | 0.630 | 0.370 | 0.657 | 1.225 | 0.685 | 0.678 | 2.782 | +1.657 | 1.8e-21 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 130.508 | 129.209 | 127.465 | 124.955 | 128.263 | 130.098 | 128.088 | 128.749 | 131.448 | +23.030 | 3.7e-26 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 11.423 | 11.668 | 11.968 | 12.271 | 11.920 | 11.630 | 11.929 | 11.938 | 11.380 | -0.262 | 5.1e-08 | worse |
| decision time ms | 0.010 | 0.013 | 0.014 | 0.010 | 0.011 | 0.013 | 1.054 | 12.138 | 12.270 | 12.313 | 12.258 | 12.252 | 12.288 | 12.243 | 12.258 | 12.103 | +11.083 | 1.2e-47 | worse |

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
| B_hb05 | 5.004 | 0.903 | 5.432 |
| B_hb1 | 5.056 | 0.823 | 5.323 |
| B_hb2 | 5.096 | 0.786 | 5.289 |
| B_tr01_hb1 | 5.072 | 0.831 | 5.283 |
| B_tr01_hb05 | 5.012 | 0.930 | 5.279 |
| B_sw15_hb1 | 5.041 | 0.827 | 5.321 |
| B_nouh_hb1 | 5.128 | 0.863 | 5.359 |
| B_tr01 | 4.993 | 0.956 | 5.261 |

## Weak-spot check per variant on v1_val, external, v1_test (n=289): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| B | 3.359 | 14.530 | 3.824 | 1.143 | 14/14 | 2 |
| B_hb05 | 3.349 | 14.507 | 3.810 | 1.142 | 13/14 | 4 |
| B_hb1 | 3.294 | 14.507 | 3.695 | 1.196 | 12/14 | 11 |
| B_hb2 | 3.277 | 14.563 | 3.656 | 1.215 | 12/14 | 9 |
| B_tr01_hb1 | 3.289 | 14.602 | 3.697 | 1.165 | 12/14 | 10 |
| B_tr01_hb05 | 3.315 | 14.546 | 3.775 | 1.100 | 13/14 | 5 |
| B_sw15_hb1 | 3.291 | 14.491 | 3.697 | 1.186 | 13/14 | 9 |
| B_nouh_hb1 | 3.340 | 14.530 | 3.734 | 1.260 | 13/14 | 10 |
| B_tr01 | 3.316 | 14.546 | 3.786 | 1.083 | 14/14 | 3 |

## Secondary metrics, pooled means (QoE with switch weight k counts the smoothness penalty k times)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | B | B_hb05 | B_hb1 | B_hb2 | B_tr01_hb1 | B_tr01_hb05 | B_sw15_hb1 | B_nouh_hb1 | B_tr01 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.060 | 2.992 | 3.008 | 2.824 | 3.107 | 3.204 | 3.052 | 3.014 | 3.299 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.664 | 0.637 | 0.602 | 0.550 | 0.633 | 0.640 | 0.606 | 0.606 | 0.675 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.277 | 0.270 | 0.266 | 0.239 | 0.284 | 0.270 | 0.266 | 0.273 | 0.284 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.313 | 3.297 | 3.427 | 3.348 | 3.489 | 3.546 | 3.466 | 3.429 | 3.569 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 7.972 | 5.052 | 3.533 | 2.343 | 3.619 | 5.218 | 3.713 | 3.633 | 8.083 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.317 | 0.297 | 0.276 | 0.250 | 0.281 | 0.298 | 0.290 | 0.280 | 0.320 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 2.768 | 1.131 | 0.630 | 0.370 | 0.657 | 1.225 | 0.685 | 0.678 | 2.782 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.322 | 5.269 | 5.197 | 5.095 | 5.230 | 5.305 | 5.223 | 5.250 | 5.360 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.641 | 2.637 | 2.636 | 2.630 | 2.634 | 2.641 | 2.639 | 2.648 | 2.645 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.136 | -0.099 | -0.166 | -0.054 | -0.239 | -0.280 | -0.198 | -0.123 | -0.345 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.618 | 1.562 | 1.447 | 1.331 | 1.457 | 1.567 | 1.457 | 1.460 | 1.616 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 3.042 | 3.052 | 3.018 | 3.027 | 3.007 | 3.017 | 3.002 | 3.060 | 2.996 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.407 | 2.459 | 2.466 | 2.527 | 2.445 | 2.422 | 2.423 | 2.501 | 2.355 |

## Secondary weak spots per variant (pooled Wilcoxon, BH over metrics x competitors)

| variant | QoE fails | significantly worse | worse mean, not significant |
|---|---|---|---|
| B | 2 | 13 | 2 |
| B_hb05 | 4 | 9 | 5 |
| B_hb1 | 11 | 11 | 5 |
| B_hb2 | 9 | 11 | 3 |
| B_tr01_hb1 | 10 | 11 | 5 |
| B_tr01_hb05 | 5 | 9 | 4 |
| B_sw15_hb1 | 9 | 12 | 5 |
| B_nouh_hb1 | 10 | 10 | 5 |
| B_tr01 | 3 | 13 | 4 |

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

### B_hb05: failed checks

* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.057
* scenario norway_3g:tram per-session vs bola: won 32/107, median -0.073
* scenario norway_3g:tram per-session vs festive: won 49/107, median -0.008
* scenario norway_3g:car: 0.512 vs best competitor 0.588
* secondary, significantly worse: switches vs hlsjs: +2.858 (p 4.9e-30)
* secondary, significantly worse: switches vs festive: +1.585 (p 1.6e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.071 (p 1.3e-12)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.188 (p 2.3e-39)
* secondary, significantly worse: smoothness penalty vs festive: +0.258 (p 1.1e-42)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.074 (p 0.00079)
* secondary, significantly worse: oscillations vs hlsjs: +1.035 (p 9.9e-26)
* secondary, significantly worse: oscillations vs festive: +0.910 (p 2.2e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.293 (p 4.9e-10)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.019 (p 0.18)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.029 (p 0.75)
* secondary, worse mean (n.s.): oscillations vs robustmpc: +0.021 (p 0.88)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.002 (p 0.36)
* secondary, worse mean (n.s.): log QoE vs bola: -0.004 (p 0.53)

### B_hb1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.028
* scenario norway_3g:bus per-session vs bola: won 4/11, median -0.114
* scenario norway_3g:bus per-session vs festive: won 5/11, median -0.033
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.020
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.241
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.058
* scenario norway_3g:tram per-session vs bola: won 29/107, median -0.139
* scenario norway_3g:tram per-session vs festive: won 34/107, median -0.051
* scenario norway_3g:tram per-session vs robustmpc: won 45/107, median -0.045
* scenario norway_3g:car: 0.436 vs best competitor 0.588
* scenario norway_3g:tram: -1.016 vs best competitor -1.015
* secondary, significantly worse: switches vs hlsjs: +1.339 (p 1.2e-13)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.167 (p 7.3e-35)
* secondary, significantly worse: smoothness penalty vs festive: +0.237 (p 7.8e-23)
* secondary, significantly worse: oscillations vs hlsjs: +0.533 (p 4.4e-15)
* secondary, significantly worse: oscillations vs festive: +0.408 (p 4e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.028 (p 1.1e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.364 (p 9.2e-12)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.117 (p 6.7e-07)
* secondary, significantly worse: log QoE vs bola: -0.118 (p 5.9e-05)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.061 (p 0.027)
* secondary, significantly worse: log QoE vs robustmpc: -0.067 (p 0.01)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.036 (p 0.1)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.159 (p 0.73)
* secondary, worse mean (n.s.): switches vs festive: +0.066 (p 0.39)
* secondary, worse mean (n.s.): smoothness penalty vs dashjs_throughput: +0.050 (p 0.056)
* secondary, worse mean (n.s.): smoothness penalty vs robustmpc: +0.054 (p 0.13)

### B_hb2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.051
* scenario norway_3g:bus per-session vs bola: won 5/11, median -0.014
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.345
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.161
* scenario norway_3g:tram per-session vs bola: won 30/107, median -0.196
* scenario norway_3g:tram per-session vs festive: won 30/107, median -0.127
* scenario norway_3g:tram per-session vs robustmpc: won 44/107, median -0.057
* scenario norway_3g:car: 0.221 vs best competitor 0.588
* scenario norway_3g:tram: -1.051 vs best competitor -1.015
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.141 (p 1e-11)
* secondary, significantly worse: smoothness penalty vs festive: +0.211 (p 7.2e-08)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.028 (p 4e-05)
* secondary, significantly worse: oscillations vs hlsjs: +0.273 (p 1.1e-07)
* secondary, significantly worse: oscillations vs festive: +0.149 (p 0.042)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.131 (p 7.4e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.467 (p 3.4e-15)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.233 (p 9.3e-14)
* secondary, significantly worse: log QoE vs bola: -0.235 (p 8.4e-10)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.177 (p 3.4e-07)
* secondary, significantly worse: log QoE vs robustmpc: -0.184 (p 2e-07)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.080 (p 0.44)
* secondary, worse mean (n.s.): switches vs hlsjs: +0.149 (p 0.47)
* secondary, worse mean (n.s.): smoothness penalty vs dashjs_throughput: +0.024 (p 0.19)

### B_tr01_hb1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.028
* scenario norway_3g:bus per-session vs bola: won 4/11, median -0.114
* scenario norway_3g:bus per-session vs festive: won 5/11, median -0.033
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.139
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.029
* scenario norway_3g:tram per-session vs bola: won 28/107, median -0.147
* scenario norway_3g:tram per-session vs festive: won 33/107, median -0.061
* scenario norway_3g:tram per-session vs robustmpc: won 46/107, median -0.045
* scenario norway_3g:car: 0.436 vs best competitor 0.588
* scenario norway_3g:tram: -1.026 vs best competitor -1.015
* secondary, significantly worse: switches vs hlsjs: +1.426 (p 4.1e-15)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.055 (p 0.016)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.172 (p 9.2e-34)
* secondary, significantly worse: smoothness penalty vs festive: +0.242 (p 7.1e-24)
* secondary, significantly worse: oscillations vs hlsjs: +0.561 (p 5.4e-15)
* secondary, significantly worse: oscillations vs festive: +0.436 (p 3.1e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.332 (p 2.1e-10)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.107 (p 1.7e-06)
* secondary, significantly worse: log QoE vs bola: -0.108 (p 0.00016)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.050 (p 0.05)
* secondary, significantly worse: log QoE vs robustmpc: -0.057 (p 0.035)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.134 (p 0.38)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.025 (p 0.98)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.221 (p 1)
* secondary, worse mean (n.s.): switches vs festive: +0.152 (p 0.53)
* secondary, worse mean (n.s.): smoothness penalty vs robustmpc: +0.059 (p 0.25)

### B_tr01_hb05: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.028
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.051
* scenario norway_3g:tram per-session vs bola: won 37/107, median -0.069
* scenario norway_3g:tram per-session vs festive: won 48/107, median -0.004
* scenario norway_3g:car: 0.512 vs best competitor 0.588
* secondary, significantly worse: switches vs hlsjs: +3.024 (p 3.6e-31)
* secondary, significantly worse: switches vs festive: +1.751 (p 1.1e-16)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.072 (p 9.3e-15)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.189 (p 1.2e-39)
* secondary, significantly worse: smoothness penalty vs festive: +0.259 (p 2.2e-43)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.075 (p 6.1e-05)
* secondary, significantly worse: oscillations vs hlsjs: +1.128 (p 1.6e-27)
* secondary, significantly worse: oscillations vs festive: +1.003 (p 6.6e-22)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.257 (p 4.3e-08)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.231 (p 0.56)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.082 (p 0.78)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.278 (p 0.84)
* secondary, worse mean (n.s.): oscillations vs robustmpc: +0.114 (p 0.3)

### B_sw15_hb1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.028
* scenario norway_3g:bus per-session vs bola: won 4/11, median -0.129
* scenario norway_3g:bus per-session vs festive: won 5/11, median -0.047
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.158
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.029
* scenario norway_3g:tram per-session vs bola: won 28/107, median -0.131
* scenario norway_3g:tram per-session vs festive: won 35/107, median -0.051
* scenario norway_3g:tram per-session vs robustmpc: won 45/107, median -0.045
* scenario norway_3g:car: 0.381 vs best competitor 0.588
* secondary, significantly worse: switches vs hlsjs: +1.519 (p 1.7e-16)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.064 (p 0.0018)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.180 (p 7.4e-35)
* secondary, significantly worse: smoothness penalty vs festive: +0.250 (p 6.7e-25)
* secondary, significantly worse: oscillations vs hlsjs: +0.588 (p 1.2e-14)
* secondary, significantly worse: oscillations vs festive: +0.464 (p 1.7e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.003 (p 8e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.339 (p 1.2e-10)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.107 (p 1.2e-06)
* secondary, significantly worse: log QoE vs bola: -0.108 (p 0.00014)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.051 (p 0.041)
* secondary, significantly worse: log QoE vs robustmpc: -0.057 (p 0.021)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.079 (p 0.098)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.002 (p 0.73)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.198 (p 0.73)
* secondary, worse mean (n.s.): switches vs festive: +0.246 (p 0.94)
* secondary, worse mean (n.s.): smoothness penalty vs robustmpc: +0.067 (p 0.61)

### B_nouh_hb1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:bus per-session vs bola: won 4/11, median -0.114
* scenario norway_3g:bus per-session vs festive: won 5/11, median -0.033
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.020
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.241
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.058
* scenario norway_3g:tram per-session vs bola: won 30/107, median -0.131
* scenario norway_3g:tram per-session vs festive: won 35/107, median -0.041
* scenario norway_3g:tram per-session vs robustmpc: won 45/107, median -0.045
* scenario norway_3g:car: 0.436 vs best competitor 0.588
* secondary, significantly worse: switches vs hlsjs: +1.439 (p 4.2e-14)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.054 (p 0.037)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.171 (p 6.4e-35)
* secondary, significantly worse: smoothness penalty vs festive: +0.241 (p 4.4e-23)
* secondary, significantly worse: oscillations vs hlsjs: +0.581 (p 8.2e-16)
* secondary, significantly worse: oscillations vs festive: +0.457 (p 4.7e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.312 (p 2.2e-09)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.104 (p 1.5e-05)
* secondary, significantly worse: log QoE vs bola: -0.105 (p 0.00043)
* secondary, significantly worse: log QoE vs robustmpc: -0.054 (p 0.037)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.042 (p 0.12)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.161 (p 0.73)
* secondary, worse mean (n.s.): switches vs festive: +0.166 (p 0.58)
* secondary, worse mean (n.s.): smoothness penalty vs robustmpc: +0.057 (p 0.19)
* secondary, worse mean (n.s.): log QoE vs dashjs_dynamic: -0.047 (p 0.11)

### B_tr01: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.028
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.021
* scenario norway_3g:tram per-session vs bola: won 53/107, median +0.000
* secondary, significantly worse: switches vs dashjs_throughput: +2.543 (p 6.6e-23)
* secondary, significantly worse: switches vs hlsjs: +5.889 (p 4.1e-39)
* secondary, significantly worse: switches vs festive: +4.616 (p 4.3e-41)
* secondary, significantly worse: switches vs robustmpc: +1.907 (p 9.6e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.095 (p 1.1e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.211 (p 8.7e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.281 (p 2.5e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.098 (p 4.4e-17)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.512 (p 2.9e-19)
* secondary, significantly worse: oscillations vs hlsjs: +2.685 (p 2e-37)
* secondary, significantly worse: oscillations vs festive: +2.561 (p 6.5e-37)
* secondary, significantly worse: oscillations vs robustmpc: +1.671 (p 2.3e-22)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.202 (p 9e-07)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.327 (p 0.94)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.007 (p 0.78)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.105 (p 0.62)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.301 (p 0.73)
