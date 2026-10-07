# v3 development run v3_d9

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
| B | 14.530 | 3.824 | 1.143 | 3.359 |
| B_tr015 | 14.546 | 3.830 | 1.101 | 3.350 |
| B_uh1 | 14.541 | 3.852 | **1.160** | **3.383** |
| B_tr015_uh1 | **14.558** | **3.859** | 1.119 | 3.375 |
| B_tr025 | 14.441 | 3.811 | 1.112 | 3.338 |
| B_seed0 | 14.419 | 3.753 | 1.065 | 3.285 |
| B_seed1 | 14.489 | 3.776 | 1.084 | 3.308 |
| B_seed2 | 14.543 | 3.702 | 1.123 | 3.276 |
| B_seed4 | 14.427 | 3.704 | 1.051 | 3.250 |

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
| B_tr015 | 14.655 | 14.417 | 11.974 | 12.433 | 0.391 | -1.411 | 6.775 | -1.914 | -5.851 | 0.589 | 11.618 | 12.799 | 8.541 | -0.880 |
| B_uh1 | 14.645 | 14.417 | 11.938 | 12.412 | 0.578 | -1.405 | 6.956 | -1.912 | -5.952 | 0.610 | 11.681 | 12.878 | 8.918 | -0.881 |
| B_tr015_uh1 | 14.675 | 14.417 | 11.938 | 12.416 | 0.578 | -1.400 | 6.841 | -1.903 | -5.948 | 0.610 | 11.763 | 12.878 | 8.884 | -0.871 |
| B_tr025 | 14.502 | 14.368 | 11.974 | 12.400 | 0.384 | -1.512 | 6.861 | -1.926 | -5.849 | 0.589 | 11.557 | 12.763 | 8.354 | -0.883 |
| B_seed0 | 14.502 | 14.321 | 11.930 | 12.336 | 0.395 | -1.432 | 6.834 | -1.998 | -6.103 | 0.625 | 11.523 | 12.657 | 8.086 | -0.931 |
| B_seed1 | 14.536 | 14.433 | 12.011 | 12.357 | 0.407 | -1.462 | 6.836 | -1.936 | -6.027 | 0.578 | 11.672 | 12.741 | 8.152 | -0.923 |
| B_seed2 | 14.624 | 14.445 | 11.930 | 11.977 | 0.385 | -1.357 | 6.820 | -1.919 | -5.892 | 0.602 | 11.613 | 12.743 | 8.213 | -0.898 |
| B_seed4 | 14.502 | 14.337 | 11.954 | 12.050 | 0.265 | -1.391 | 6.759 | -2.015 | -6.020 | 0.602 | 11.539 | 12.726 | 8.374 | -0.916 |

B: above the best competitor in 14/14 scenarios
B_tr015: above the best competitor in 14/14 scenarios
B_uh1: above the best competitor in 14/14 scenarios
B_tr015_uh1: above the best competitor in 14/14 scenarios
B_tr025: above the best competitor in 14/14 scenarios
B_seed0: above the best competitor in 13/14 scenarios (not in: norway_3g:metro)
B_seed1: above the best competitor in 12/14 scenarios (not in: norway_3g:metro, norway_3g:car)
B_seed2: above the best competitor in 14/14 scenarios
B_seed4: above the best competitor in 13/14 scenarios (not in: norway_3g:metro)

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
| B_tr015 | 3.350 | 0.176 | -1.998 | -7.524 |
| B_uh1 | 3.383 | 0.209 | -1.998 | -7.575 |
| B_tr015_uh1 | 3.375 | 0.221 | -1.998 | -7.568 |
| B_tr025 | 3.338 | 0.196 | -1.998 | -7.574 |
| B_seed0 | 3.285 | 0.143 | -2.198 | -7.680 |
| B_seed1 | 3.308 | 0.176 | -2.494 | -7.739 |
| B_seed2 | 3.276 | 0.137 | -2.098 | -7.877 |
| B_seed4 | 3.250 | 0.126 | -2.201 | -7.882 |

B CVaR10 minus each competitor's: dashjs_throughput +2.807, bola +1.108, dashjs_dynamic +3.067, bba0 +44.724, hlsjs +10.108, festive +2.043, robustmpc +0.682

## Every benchmark metric, pooled (mean per session; last columns: B vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | B | B_tr015 | B_uh1 | B_tr015_uh1 | B_tr025 | B_seed0 | B_seed1 | B_seed2 | B_seed4 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 1.940 | 2.306 | 1.396 | -14.123 | 0.469 | -1.082 | 2.321 | 3.359 | 3.350 | 3.383 | 3.375 | 3.338 | 3.285 | 3.308 | 3.276 | 3.250 | +1.039 | 1.1e-30 | better |
| QoE mu 4.3 | 4.178 | 3.571 | 3.555 | -0.915 | 3.246 | 0.210 | 3.666 | 4.562 | 4.568 | 4.598 | 4.601 | 4.542 | 4.523 | 4.549 | 4.544 | 4.533 | +0.896 | 1.9e-29 | better |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.136 | -0.189 | -0.145 | -0.188 | -0.163 | -0.312 | -0.300 | -0.410 | -0.481 | +1.452 | 3.5e-25 | better |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.618 | 1.618 | 1.637 | 1.638 | 1.615 | 1.622 | 1.613 | 1.611 | 1.607 | +0.104 | 4.2e-09 | better |
| HD QoE | 6.101 | 5.852 | 5.730 | -3.739 | 4.950 | 1.009 | 5.812 | 6.620 | 6.619 | 6.658 | 6.658 | 6.607 | 6.593 | 6.595 | 6.588 | 6.571 | +0.807 | 6.3e-30 | better |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.641 | 2.639 | 2.648 | 2.645 | 2.641 | 2.634 | 2.640 | 2.642 | 2.641 | +0.109 | 1.9e-16 | better |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.322 | 5.334 | 5.369 | 5.384 | 5.302 | 5.297 | 5.334 | 5.338 | 5.329 | +0.939 | 3.7e-26 | better |
| bandwidth utilization | 0.526 | 0.496 | 0.518 | 0.951 | 0.431 | 0.346 | 0.465 | 0.519 | 0.522 | 0.531 | 0.534 | 0.517 | 0.528 | 0.525 | 0.525 | 0.524 | +0.054 | 9.5e-20 | better |
| HD share (>= 3 Mb/s) | 36.6% | 34.1% | 36.3% | 55.0% | 33.3% | 4.3% | 33.2% | 36.1% | 36.2% | 36.4% | 36.4% | 36.1% | 36.1% | 36.1% | 36.2% | 36.2% | +0.030 | 8.5e-07 | better |
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.060 | 3.123 | 3.108 | 3.158 | 3.067 | 3.207 | 3.222 | 3.335 | 3.399 | +0.087 | 0.47 | tie |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.664 | 0.678 | 0.668 | 0.675 | 0.657 | 0.723 | 0.692 | 0.685 | 0.689 | -0.003 | 0.94 | tie |
| sessions with a stall | 33.2% | 30.1% | 30.8% | 70.2% | 37.0% | 28.7% | 29.8% | 27.7% | 27.7% | 28.0% | 28.4% | 27.3% | 32.2% | 29.8% | 30.8% | 31.1% | -0.021 | 0.47 | tie |
| rebuffer ratio | 0.019 | 0.014 | 0.017 | 0.181 | 0.035 | 0.015 | 0.013 | 0.013 | 0.014 | 0.014 | 0.014 | 0.013 | 0.014 | 0.014 | 0.014 | 0.015 | +0.000 | 0.47 | tie |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | -0.683 | 1.5e-30 | better |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 7.972 | 7.997 | 8.419 | 8.516 | 7.945 | 7.931 | 8.010 | 8.048 | 7.782 | +1.796 | 4.4e-12 | worse |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.317 | 0.318 | 0.325 | 0.333 | 0.317 | 0.319 | 0.329 | 0.328 | 0.324 | +0.095 | 5.7e-16 | worse |
| QoE part: utility (Mb/s) | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.322 | 5.334 | 5.369 | 5.384 | 5.302 | 5.297 | 5.334 | 5.338 | 5.329 | +0.939 | 3.7e-26 | better |
| QoE part: stall penalty | 3.060 | 1.729 | 2.952 | 18.063 | 3.797 | 1.767 | 1.839 | 1.645 | 1.666 | 1.661 | 1.677 | 1.647 | 1.693 | 1.698 | 1.735 | 1.756 | -0.195 | 6.4e-14 | better |
| QoE part: smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.317 | 0.318 | 0.325 | 0.333 | 0.317 | 0.319 | 0.329 | 0.328 | 0.324 | +0.095 | 5.7e-16 | worse |
| P.1203 O35 audiovisual quality | 2.912 | 2.750 | 2.854 | 2.687 | 2.822 | 2.021 | 2.732 | 2.876 | 2.878 | 2.887 | 2.889 | 2.874 | 2.872 | 2.877 | 2.880 | 2.878 | +0.144 | 1.9e-12 | better |
| P.1203 O23 stalling quality | 4.188 | 4.298 | 4.222 | 2.690 | 4.036 | 4.267 | 4.320 | 4.326 | 4.322 | 4.325 | 4.320 | 4.329 | 4.301 | 4.314 | 4.312 | 4.311 | +0.007 | 2.1e-06 | better |
| stalls per minute | 0.314 | 0.230 | 0.284 | 3.069 | 0.560 | 0.268 | 0.204 | 0.203 | 0.207 | 0.204 | 0.206 | 0.201 | 0.221 | 0.212 | 0.210 | 0.211 | -0.001 | 1 | tie |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.313 | 3.353 | 3.335 | 3.373 | 3.310 | 3.359 | 3.436 | 3.556 | 3.618 | -0.519 | 3.3e-15 | better |
| p10 segment bitrate Mb/s | 2.807 | 1.740 | 2.515 | 2.883 | 3.688 | 0.299 | 1.903 | 3.443 | 3.479 | 3.577 | 3.611 | 3.419 | 3.346 | 3.467 | 3.394 | 3.343 | +1.539 | 4.8e-09 | better |
| lowest-rung share | 10.4% | 13.7% | 9.9% | 32.5% | 17.0% | 32.2% | 18.6% | 23.5% | 23.4% | 21.9% | 21.8% | 23.6% | 22.3% | 23.2% | 22.8% | 23.5% | +0.049 | 1.9e-13 | worse |
| mean switch size (rungs) | 1.044 | 1.406 | 1.183 | 2.896 | 1.615 | 0.848 | 1.272 | 1.849 | 1.851 | 1.841 | 1.842 | 1.807 | 1.802 | 1.957 | 1.903 | 1.902 | +0.577 | 3.3e-33 | worse |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 2.768 | 2.747 | 3.194 | 3.194 | 2.751 | 2.630 | 2.841 | 2.761 | 2.585 | +1.657 | 1.8e-21 | worse |
| data downloaded MB | 128.163 | 114.701 | 121.801 | 136.401 | 107.299 | 17.752 | 107.479 | 130.508 | 130.802 | 131.672 | 132.042 | 130.028 | 129.904 | 130.825 | 130.920 | 130.686 | +23.030 | 3.7e-26 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.375 | 11.548 | 11.493 | 8.155 | 11.727 | 12.324 | 11.685 | 11.423 | 11.405 | 11.358 | 11.332 | 11.441 | 11.335 | 11.358 | 11.375 | 11.379 | -0.262 | 5.1e-08 | worse |
| decision time ms | 0.020 | 0.025 | 0.027 | 0.019 | 0.022 | 0.024 | 1.953 | 21.387 | 21.391 | 21.377 | 21.398 | 21.333 | 21.322 | 21.321 | 21.299 | 21.322 | +19.434 | 1.2e-47 | worse |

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
| B_tr015 | 5.008 | 0.943 | 5.376 |
| B_uh1 | 5.060 | 0.968 | 5.405 |
| B_tr015_uh1 | 5.058 | 0.976 | 5.367 |
| B_tr025 | 4.945 | 0.926 | 5.410 |
| B_seed0 | 4.911 | 0.864 | 5.355 |
| B_seed1 | 4.954 | 0.885 | 5.364 |
| B_seed2 | 5.012 | 0.907 | 5.184 |
| B_seed4 | 4.925 | 0.896 | 5.186 |

## Weak-spot check per variant on v1_val, external, v1_test (n=289): mean AND per-session significance, every level; scenarios

| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |
|---|---|---|---|---|---|---|
| B | 3.359 | 14.530 | 3.824 | 1.143 | 14/14 | 2 |
| B_tr015 | 3.350 | 14.546 | 3.830 | 1.101 | 14/14 | 2 |
| B_uh1 | 3.383 | 14.541 | 3.852 | 1.160 | 14/14 | 1 |
| B_tr015_uh1 | 3.375 | 14.558 | 3.859 | 1.119 | 14/14 | 1 |
| B_tr025 | 3.338 | 14.441 | 3.811 | 1.112 | 14/14 | 2 |
| B_seed0 | 3.285 | 14.419 | 3.753 | 1.065 | 13/14 | 3 |
| B_seed1 | 3.308 | 14.489 | 3.776 | 1.084 | 12/14 | 5 |
| B_seed2 | 3.276 | 14.543 | 3.702 | 1.123 | 14/14 | 3 |
| B_seed4 | 3.250 | 14.427 | 3.704 | 1.051 | 13/14 | 4 |

## Secondary metrics, pooled means (QoE with switch weight k counts the smoothness penalty k times)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | B | B_tr015 | B_uh1 | B_tr015_uh1 | B_tr025 | B_seed0 | B_seed1 | B_seed2 | B_seed4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.060 | 3.123 | 3.108 | 3.158 | 3.067 | 3.207 | 3.222 | 3.335 | 3.399 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.664 | 0.678 | 0.668 | 0.675 | 0.657 | 0.723 | 0.692 | 0.685 | 0.689 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.277 | 0.277 | 0.280 | 0.284 | 0.273 | 0.322 | 0.298 | 0.308 | 0.311 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.313 | 3.353 | 3.335 | 3.373 | 3.310 | 3.359 | 3.436 | 3.556 | 3.618 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 7.972 | 7.997 | 8.419 | 8.516 | 7.945 | 7.931 | 8.010 | 8.048 | 7.782 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.317 | 0.318 | 0.325 | 0.333 | 0.317 | 0.319 | 0.329 | 0.328 | 0.324 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 2.768 | 2.747 | 3.194 | 3.194 | 2.751 | 2.630 | 2.841 | 2.761 | 2.585 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.322 | 5.334 | 5.369 | 5.384 | 5.302 | 5.297 | 5.334 | 5.338 | 5.329 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.641 | 2.639 | 2.648 | 2.645 | 2.641 | 2.634 | 2.640 | 2.642 | 2.641 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.136 | -0.189 | -0.145 | -0.188 | -0.163 | -0.312 | -0.300 | -0.410 | -0.481 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.618 | 1.618 | 1.637 | 1.638 | 1.615 | 1.622 | 1.613 | 1.611 | 1.607 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 3.042 | 3.032 | 3.058 | 3.042 | 3.020 | 2.966 | 2.979 | 2.948 | 2.926 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.407 | 2.397 | 2.408 | 2.377 | 2.386 | 2.327 | 2.321 | 2.293 | 2.279 |

## Secondary weak spots per variant (pooled Wilcoxon, BH over metrics x competitors)

| variant | QoE fails | significantly worse | worse mean, not significant |
|---|---|---|---|
| B | 2 | 13 | 2 |
| B_tr015 | 2 | 13 | 3 |
| B_uh1 | 1 | 13 | 3 |
| B_tr015_uh1 | 1 | 13 | 4 |
| B_tr025 | 2 | 13 | 2 |
| B_seed0 | 3 | 13 | 7 |
| B_seed1 | 5 | 13 | 4 |
| B_seed2 | 3 | 13 | 8 |
| B_seed4 | 4 | 13 | 9 |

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

### B_tr015: failed checks

* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.054
* scenario norway_3g:tram per-session vs bola: won 53/107, median +0.000
* secondary, significantly worse: switches vs dashjs_throughput: +2.457 (p 5e-23)
* secondary, significantly worse: switches vs hlsjs: +5.803 (p 4.1e-39)
* secondary, significantly worse: switches vs festive: +4.529 (p 1e-40)
* secondary, significantly worse: switches vs robustmpc: +1.820 (p 6.1e-12)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.092 (p 1.1e-26)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.209 (p 7e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.279 (p 3.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.095 (p 1.6e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.478 (p 1.1e-18)
* secondary, significantly worse: oscillations vs hlsjs: +2.651 (p 4.3e-37)
* secondary, significantly worse: oscillations vs festive: +2.526 (p 2.1e-36)
* secondary, significantly worse: oscillations vs robustmpc: +1.637 (p 1.1e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.228 (p 9.4e-08)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.151 (p 0.76)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.010 (p 0.89)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.085 (p 0.92)

### B_uh1: failed checks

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

### B_tr015_uh1: failed checks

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

### B_tr025: failed checks

* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.035
* scenario norway_3g:tram per-session vs bola: won 49/107, median -0.020
* secondary, significantly worse: switches vs dashjs_throughput: +2.405 (p 1.5e-23)
* secondary, significantly worse: switches vs hlsjs: +5.751 (p 2.8e-39)
* secondary, significantly worse: switches vs festive: +4.478 (p 7e-41)
* secondary, significantly worse: switches vs robustmpc: +1.768 (p 2e-12)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.091 (p 9.8e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.208 (p 7.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.278 (p 3.6e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.095 (p 4e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.481 (p 5.3e-18)
* secondary, significantly worse: oscillations vs hlsjs: +2.654 (p 2e-36)
* secondary, significantly worse: oscillations vs festive: +2.529 (p 8.5e-36)
* secondary, significantly worse: oscillations vs robustmpc: +1.640 (p 3.5e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.260 (p 9.5e-10)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.095 (p 0.37)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.042 (p 0.87)

### B_seed0: failed checks

* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.039
* scenario norway_3g:tram per-session vs bola: won 45/107, median -0.012
* scenario norway_3g:metro: -6.103 vs best competitor -5.991
* secondary, significantly worse: switches vs dashjs_throughput: +2.391 (p 4.3e-24)
* secondary, significantly worse: switches vs hlsjs: +5.737 (p 7.7e-40)
* secondary, significantly worse: switches vs festive: +4.464 (p 3.9e-41)
* secondary, significantly worse: switches vs robustmpc: +1.754 (p 4.2e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.093 (p 1.3e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.210 (p 1.1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.280 (p 3.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.097 (p 1e-17)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.360 (p 9.8e-18)
* secondary, significantly worse: oscillations vs hlsjs: +2.533 (p 5.9e-37)
* secondary, significantly worse: oscillations vs festive: +2.408 (p 2.4e-36)
* secondary, significantly worse: oscillations vs robustmpc: +1.519 (p 1.5e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.265 (p 2.4e-10)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.234 (p 0.68)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.055 (p 0.25)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.4)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.61)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.4)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.091 (p 1)

### B_seed1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.000
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.051
* scenario norway_3g:tram per-session vs bola: won 41/107, median -0.028
* scenario norway_3g:metro: -6.027 vs best competitor -5.991
* scenario norway_3g:car: 0.578 vs best competitor 0.588
* secondary, significantly worse: switches vs dashjs_throughput: +2.471 (p 3.4e-23)
* secondary, significantly worse: switches vs hlsjs: +5.817 (p 4.7e-39)
* secondary, significantly worse: switches vs festive: +4.543 (p 9.3e-41)
* secondary, significantly worse: switches vs robustmpc: +1.834 (p 7.6e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.103 (p 8.3e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.220 (p 1.2e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.290 (p 3.4e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.107 (p 1.7e-18)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.571 (p 2.8e-20)
* secondary, significantly worse: oscillations vs hlsjs: +2.744 (p 9.2e-38)
* secondary, significantly worse: oscillations vs festive: +2.619 (p 2.1e-37)
* secondary, significantly worse: oscillations vs robustmpc: +1.730 (p 6.8e-24)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.227 (p 3.2e-08)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.250 (p 0.83)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.024 (p 0.61)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.010 (p 0.76)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.168 (p 0.9)

### B_seed2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.040
* scenario norway_3g:tram per-session vs bola: won 45/107, median -0.029
* secondary, significantly worse: switches vs dashjs_throughput: +2.509 (p 5.5e-25)
* secondary, significantly worse: switches vs hlsjs: +5.855 (p 2.7e-39)
* secondary, significantly worse: switches vs festive: +4.581 (p 1.5e-40)
* secondary, significantly worse: switches vs robustmpc: +1.872 (p 7.1e-14)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.102 (p 2.2e-30)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.219 (p 8.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.289 (p 5.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.105 (p 3.5e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.491 (p 3.9e-20)
* secondary, significantly worse: oscillations vs hlsjs: +2.664 (p 2.9e-37)
* secondary, significantly worse: oscillations vs festive: +2.540 (p 1.4e-36)
* secondary, significantly worse: oscillations vs robustmpc: +1.651 (p 1.6e-23)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.224 (p 1.2e-08)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.017 (p 0.6)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.362 (p 0.83)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.017 (p 0.64)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.007 (p 0.81)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.021 (p 0.48)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.010 (p 0.75)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.093 (p 0.6)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.288 (p 0.75)

### B_seed4: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.062
* scenario norway_3g:tram per-session vs bola: won 47/107, median -0.012
* scenario norway_3g:metro: -6.020 vs best competitor -5.991
* secondary, significantly worse: switches vs dashjs_throughput: +2.242 (p 2.3e-21)
* secondary, significantly worse: switches vs hlsjs: +5.588 (p 2.6e-39)
* secondary, significantly worse: switches vs festive: +4.315 (p 6.8e-40)
* secondary, significantly worse: switches vs robustmpc: +1.606 (p 3.1e-11)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.098 (p 8e-28)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.215 (p 1.2e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.285 (p 6e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.101 (p 1.1e-17)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.315 (p 1.8e-16)
* secondary, significantly worse: oscillations vs hlsjs: +2.488 (p 2.7e-37)
* secondary, significantly worse: oscillations vs festive: +2.363 (p 1.7e-36)
* secondary, significantly worse: oscillations vs robustmpc: +1.474 (p 8.1e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.233 (p 4.3e-09)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.081 (p 0.78)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.427 (p 0.61)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.021 (p 0.55)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.010 (p 0.71)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.92)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.024 (p 0.38)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.64)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.155 (p 0.14)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.350 (p 0.43)
