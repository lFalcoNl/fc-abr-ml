# v4 development run v4_d1

Sessions: 879 (easy 37, medium 507, hard 335), 24 scenarios. Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean session QoE (bold = best)

| controller | easy | medium | hard | pooled |
|---|---|---|---|---|
| dashjs_throughput | 10.924 | 3.089 | -0.539 | 2.036 |
| bola | 10.020 | 3.807 | 0.637 | 2.860 |
| dashjs_dynamic | 9.539 | 2.490 | -0.738 | 1.557 |
| bba0 | 11.503 | -4.783 | -8.451 | -5.496 |
| hlsjs | 9.815 | 0.822 | -2.804 | -0.182 |
| festive | 0.238 | -0.570 | -1.759 | -0.989 |
| robustmpc | 10.519 | 3.930 | 0.457 | 2.884 |
| cz7 | 12.577 | 4.900 | 1.131 | 3.787 |
| E | 12.546 | 4.905 | 1.122 | 3.785 |
| E_open | 12.169 | 4.868 | 1.004 | 3.703 |
| cz10 | 12.546 | 4.905 | 1.122 | 3.785 |
| cz5 | 12.557 | 4.901 | **1.188** | 3.808 |
| ev4 | **12.604** | **4.927** | 1.163 | **3.815** |
| ev16 | 12.558 | 4.900 | 1.175 | 3.803 |
| cz7_ev8 | 12.557 | 4.921 | 1.165 | 3.811 |
| rb10 | 12.365 | 4.912 | 0.974 | 3.725 |

## Mean QoE per scenario

| controller | belgium_4g:car (easy, n=6) | belgium_4g:bus (easy, n=5) | belgium_4g:tram (medium, n=6) | ireland_5g:static (medium, n=41) | norway_3g:bus (medium, n=11) | norway_3g:train (hard, n=19) | ireland_5g:driving (hard, n=37) | norway_3g:ferry (hard, n=21) | norway_3g:metro (hard, n=14) | norway_3g:car (hard, n=3) | belgium_4g:bicycle (medium, n=4) | belgium_4g:foot (medium, n=9) | belgium_4g:train (medium, n=6) | norway_3g:tram (medium, n=107) | ireland_4g:static_B (easy, n=8) | ireland_4g:pedestrian_B (easy, n=18) | ireland_4g:bus_B (medium, n=12) | ireland_4g:car_B (medium, n=75) | ireland_4g:car_A (medium, n=236) | ireland_4g:bus_A (hard, n=17) | ireland_4g:static_A (hard, n=50) | ireland_4g:train_B (hard, n=18) | ireland_4g:pedestrian_A (hard, n=114) | ireland_4g:train_A (hard, n=42) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 13.386 | 13.728 | 10.777 | 11.180 | -1.529 | -3.001 | 5.134 | -4.054 | -7.366 | -1.441 | 10.464 | 11.909 | 7.293 | -2.127 | 14.307 | 7.821 | 5.870 | 7.943 | 1.816 | 0.762 | 0.612 | -1.314 | 1.643 | -7.810 |
| bola | 12.156 | 12.722 | 9.547 | 9.722 | 0.071 | -1.670 | 4.630 | -2.418 | -5.991 | 0.588 | 10.224 | 11.171 | 5.642 | -1.015 | 13.407 | 7.052 | 5.475 | 7.254 | 3.378 | 2.701 | 1.853 | 0.091 | 2.551 | -5.340 |
| dashjs_dynamic | 12.150 | 12.892 | 9.301 | 9.363 | -1.536 | -2.873 | 4.175 | -4.054 | -7.367 | -1.441 | 9.649 | 10.883 | 4.493 | -2.127 | 12.922 | 6.234 | 4.535 | 6.571 | 1.511 | 0.909 | 0.546 | -0.866 | 1.242 | -7.697 |
| bba0 | 13.240 | 13.966 | 10.857 | 10.774 | -11.291 | -25.385 | 5.205 | -21.737 | -34.421 | -10.438 | 11.309 | 12.498 | 7.680 | -33.252 | 13.843 | 9.200 | 5.264 | 7.433 | -0.315 | -1.719 | -4.324 | -5.840 | -4.461 | -16.964 |
| hlsjs | 12.701 | 13.084 | 7.254 | 9.827 | -2.308 | -4.075 | 0.954 | -5.837 | -7.731 | -0.277 | 8.370 | 9.971 | 5.555 | -2.896 | 12.755 | 6.638 | -0.501 | 4.444 | -0.756 | 0.590 | -0.081 | -2.472 | -1.076 | -12.009 |
| festive | 0.112 | 0.184 | 0.232 | -0.746 | 0.045 | -2.279 | 0.845 | -2.512 | -6.392 | 0.525 | 0.319 | 0.220 | 0.097 | -1.278 | 0.148 | 0.335 | 0.686 | 0.079 | -0.599 | 0.593 | 0.661 | -1.177 | -1.073 | -8.002 |
| robustmpc | 12.940 | 12.847 | 9.622 | 10.525 | -0.346 | -1.716 | 4.552 | -2.654 | -6.470 | 0.579 | 10.140 | 11.391 | 5.906 | -1.181 | 13.745 | 7.632 | 6.030 | 7.594 | 3.445 | 1.888 | 1.573 | 0.596 | 2.646 | -6.221 |
| cz7 | 14.594 | 14.439 | 12.089 | 12.296 | 0.591 | -1.478 | 6.871 | -1.868 | -5.850 | 0.668 | 11.607 | 12.850 | 8.762 | -0.921 | 14.822 | 10.389 | 7.611 | 9.528 | 4.147 | 2.682 | 2.024 | -0.699 | 3.504 | -6.232 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| E_open | 14.563 | 14.319 | 11.666 | 12.200 | 0.303 | -1.046 | 6.325 | -1.821 | -5.945 | 0.183 | 11.490 | 12.902 | 8.131 | -0.958 | 14.648 | 9.673 | 7.044 | 9.280 | 4.261 | 2.454 | 1.498 | 0.872 | 2.959 | -5.395 |
| cz10 | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| cz5 | 14.594 | 14.414 | 12.120 | 12.425 | 0.591 | -1.478 | 6.872 | -1.868 | -5.850 | 0.668 | 11.607 | 13.078 | 8.633 | -0.921 | 14.822 | 10.355 | 7.461 | 9.486 | 4.142 | 2.623 | 2.119 | -0.613 | 3.543 | -6.016 |
| ev4 | 14.594 | 14.433 | 12.183 | 12.431 | 0.573 | -1.484 | 6.902 | -1.840 | -5.859 | 0.672 | 11.615 | 12.843 | 8.722 | -0.919 | 14.822 | 10.446 | 7.548 | 9.493 | 4.195 | 2.905 | 2.017 | -0.556 | 3.518 | -6.198 |
| ev16 | 14.553 | 14.359 | 12.144 | 12.242 | 0.548 | -1.473 | 6.738 | -1.866 | -5.785 | 0.647 | 11.592 | 12.851 | 8.303 | -0.917 | 14.822 | 10.387 | 7.517 | 9.466 | 4.193 | 2.986 | 2.080 | -0.645 | 3.538 | -6.089 |
| cz7_ev8 | 14.573 | 14.433 | 12.088 | 12.297 | 0.565 | -1.432 | 6.829 | -1.846 | -5.860 | 0.638 | 11.615 | 12.834 | 8.579 | -0.924 | 14.822 | 10.358 | 7.527 | 9.503 | 4.213 | 2.872 | 2.080 | -0.622 | 3.532 | -6.208 |
| rb10 | 14.563 | 14.319 | 11.804 | 12.077 | 0.454 | -1.556 | 6.505 | -1.880 | -5.841 | 0.549 | 11.587 | 13.027 | 8.465 | -0.880 | 14.704 | 10.050 | 7.377 | 9.414 | 4.257 | 2.660 | 1.951 | -0.471 | 2.900 | -5.479 |

cz7: above the best competitor in 21/24 scenarios (not in: ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
E: above the best competitor in 21/24 scenarios (not in: ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
E_open: above the best competitor in 20/24 scenarios (not in: norway_3g:car, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_A)
cz10: above the best competitor in 21/24 scenarios (not in: ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
cz5: above the best competitor in 21/24 scenarios (not in: ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
ev4: above the best competitor in 22/24 scenarios (not in: ireland_4g:train_B, ireland_4g:train_A)
ev16: above the best competitor in 22/24 scenarios (not in: ireland_4g:train_B, ireland_4g:train_A)
cz7_ev8: above the best competitor in 22/24 scenarios (not in: ireland_4g:train_B, ireland_4g:train_A)
rb10: above the best competitor in 20/24 scenarios (not in: norway_3g:car, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)

## cz7 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.750 | [+1.596, +1.912] | 761/879 | 1.1e-82 | 3e-110 | BETTER |
| pooled | bola | +0.926 | [+0.737, +1.104] | 659/879 | 4.3e-21 | 7.8e-54 | BETTER |
| pooled | dashjs_dynamic | +2.230 | [+2.046, +2.416] | 795/879 | 3.3e-93 | 2e-117 | BETTER |
| pooled | bba0 | +9.282 | [+8.392, +10.197] | 786/879 | 4.5e-74 | 2e-117 | BETTER |
| pooled | hlsjs | +3.968 | [+3.463, +4.496] | 712/879 | 1.6e-44 | 3e-93 | BETTER |
| pooled | festive | +4.775 | [+4.375, +5.171] | 740/879 | 3.7e-93 | 3.9e-99 | BETTER |
| pooled | robustmpc | +0.903 | [+0.722, +1.066] | 706/879 | 8.5e-23 | 7.5e-66 | BETTER |
| easy | dashjs_throughput | +1.653 | [+1.238, +2.075] | 33/37 | 3.9e-09 | 1.9e-09 | BETTER |
| easy | bola | +2.557 | [+2.072, +3.056] | 37/37 | 4.5e-12 | 1.2e-07 | BETTER |
| easy | dashjs_dynamic | +3.038 | [+2.468, +3.608] | 36/37 | 1.9e-12 | 5.3e-11 | BETTER |
| easy | bba0 | +1.074 | [+0.753, +1.426] | 34/37 | 4.5e-07 | 1.8e-06 | BETTER |
| easy | hlsjs | +2.762 | [+1.883, +3.707] | 29/37 | 1.5e-06 | 1.8e-06 | BETTER |
| easy | festive | +12.339 | [+11.387, +13.232] | 37/37 | 2.2e-24 | 1.2e-07 | BETTER |
| easy | robustmpc | +2.058 | [+1.662, +2.456] | 36/37 | 5.6e-12 | 3.7e-11 | BETTER |
| medium | dashjs_throughput | +1.810 | [+1.609, +2.025] | 437/507 | 3.5e-51 | 1e-63 | BETTER |
| medium | bola | +1.093 | [+0.824, +1.327] | 381/507 | 1.8e-16 | 9.6e-34 | BETTER |
| medium | dashjs_dynamic | +2.409 | [+2.144, +2.665] | 459/507 | 7e-57 | 1.7e-68 | BETTER |
| medium | bba0 | +9.683 | [+8.498, +10.923] | 454/507 | 6.1e-45 | 2.1e-68 | BETTER |
| medium | hlsjs | +4.078 | [+3.442, +4.752] | 405/507 | 7.9e-30 | 6.7e-52 | BETTER |
| medium | festive | +5.469 | [+4.930, +5.999] | 430/507 | 4.7e-67 | 7.2e-61 | BETTER |
| medium | robustmpc | +0.970 | [+0.735, +1.176] | 407/507 | 1.1e-16 | 5.7e-37 | BETTER |
| hard | dashjs_throughput | +1.670 | [+1.401, +1.933] | 291/335 | 2.1e-28 | 4.9e-43 | BETTER |
| hard | bola | +0.494 | [+0.189, +0.775] | 241/335 | 0.0012 | 6.7e-15 | BETTER |
| hard | dashjs_dynamic | +1.869 | [+1.581, +2.143] | 300/335 | 6.1e-31 | 6e-45 | BETTER |
| hard | bba0 | +9.582 | [+8.156, +11.071] | 298/335 | 1.5e-30 | 5.1e-47 | BETTER |
| hard | hlsjs | +3.935 | [+3.041, +4.950] | 278/335 | 6.2e-15 | 3.3e-39 | BETTER |
| hard | festive | +2.890 | [+2.302, +3.462] | 273/335 | 1.2e-19 | 2.6e-33 | BETTER |
| hard | robustmpc | +0.674 | [+0.349, +0.950] | 263/335 | 2.1e-05 | 9.6e-25 | BETTER |

Significantly better than every competitor: pooled: YES, easy: YES, medium: YES, hard: YES

## Session QoE distribution (pooled): the worst sessions matter

| controller | mean | median | p10 | CVaR10 (mean of worst 10%) |
|---|---|---|---|---|
| dashjs_throughput | 2.036 | 0.871 | -4.568 | -15.004 |
| bola | 2.860 | 2.437 | -1.864 | -10.959 |
| dashjs_dynamic | 1.557 | 0.942 | -4.388 | -14.306 |
| bba0 | -5.496 | 1.078 | -33.452 | -48.067 |
| hlsjs | -0.182 | 0.139 | -11.335 | -24.389 |
| festive | -0.989 | 0.152 | -3.074 | -12.244 |
| robustmpc | 2.884 | 1.599 | -2.074 | -10.379 |
| cz7 | 3.787 | 2.486 | -1.950 | -12.135 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| E_open | 3.703 | 2.233 | -1.358 | -10.871 |
| cz10 | 3.785 | 2.486 | -1.967 | -12.151 |
| cz5 | 3.808 | 2.493 | -1.884 | -11.974 |
| ev4 | 3.815 | 2.518 | -1.826 | -12.009 |
| ev16 | 3.803 | 2.503 | -1.884 | -11.882 |
| cz7_ev8 | 3.811 | 2.494 | -1.863 | -11.980 |
| rb10 | 3.725 | 2.512 | -1.615 | -12.169 |

cz7 CVaR10 minus each competitor's: dashjs_throughput +2.869, bola -1.176, dashjs_dynamic +2.171, bba0 +35.932, hlsjs +12.254, festive +0.109, robustmpc -1.756

## Every benchmark metric, pooled (mean per session; last columns: cz7 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | cz7 | E | E_open | cz10 | cz5 | ev4 | ev16 | cz7_ev8 | rb10 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 3.787 | 3.785 | 3.703 | 3.785 | 3.808 | 3.815 | 3.803 | 3.811 | 3.725 | +0.903 | 3.9e-66 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 5.486 | 5.497 | 5.062 | 5.497 | 5.466 | 5.477 | 5.411 | 5.449 | 5.286 | +1.198 | 1.7e-111 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -1.153 | -1.189 | -0.247 | -1.189 | -1.010 | -1.013 | -0.870 | -0.951 | -0.811 | +0.046 | 1e-22 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 2.074 | 2.073 | 1.935 | 2.073 | 2.082 | 2.072 | 2.057 | 2.067 | 2.036 | +0.125 | 1.2e-51 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 8.863 | 8.862 | 8.190 | 8.862 | 8.883 | 8.850 | 8.769 | 8.821 | 8.615 | +1.099 | 3.4e-101 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.919 | 2.916 | 2.845 | 2.916 | 2.929 | 2.916 | 2.916 | 2.917 | 2.916 | +0.145 | 8.9e-64 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.731 | 6.741 | 6.080 | 6.741 | 6.706 | 6.704 | 6.632 | 6.677 | 6.549 | +1.564 | 1.2e-139 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.640 | 0.641 | 0.489 | 0.641 | 0.638 | 0.635 | 0.625 | 0.632 | 0.610 | +0.164 | 1.8e-140 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 58.6% | 58.6% | 52.0% | 58.6% | 58.6% | 58.4% | 57.8% | 58.2% | 57.2% | +0.084 | 3e-69 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 5.449 | 5.499 | 4.023 | 5.499 | 5.273 | 5.289 | 5.065 | 5.192 | 4.868 | +1.913 | 2.1e-30 | worse |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.985 | 0.999 | 0.597 | 0.999 | 0.945 | 0.965 | 0.881 | 0.929 | 0.744 | +0.386 | 5.2e-29 | worse |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 45.8% | 46.8% | 28.0% | 46.8% | 43.6% | 45.6% | 41.6% | 44.3% | 36.3% | +0.171 | 4.3e-22 | worse |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.021 | 0.021 | 0.014 | 0.021 | 0.020 | 0.020 | 0.019 | 0.020 | 0.018 | +0.008 | 8.7e-31 | worse |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 5.2e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 10.507 | 10.453 | 9.398 | 10.453 | 10.641 | 10.587 | 10.925 | 10.745 | 12.122 | +3.333 | 3e-69 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.620 | 0.615 | 0.518 | 0.615 | 0.631 | 0.617 | 0.630 | 0.626 | 0.689 | +0.258 | 7.4e-96 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.731 | 6.741 | 6.080 | 6.741 | 6.706 | 6.704 | 6.632 | 6.677 | 6.549 | +1.564 | 1.2e-139 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 2.325 | 2.341 | 1.859 | 2.341 | 2.267 | 2.272 | 2.199 | 2.241 | 2.135 | +0.403 | 1 | tie |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.620 | 0.615 | 0.518 | 0.615 | 0.631 | 0.617 | 0.630 | 0.626 | 0.689 | +0.258 | 7.4e-96 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 3.250 | 3.251 | 3.096 | 3.251 | 3.250 | 3.243 | 3.227 | 3.237 | 3.202 | +0.248 | 5.4e-106 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.204 | 4.197 | 4.353 | 4.197 | 4.220 | 4.209 | 4.241 | 4.222 | 4.290 | -0.147 | 3.4e-09 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.301 | 0.305 | 0.183 | 0.305 | 0.289 | 0.295 | 0.269 | 0.284 | 0.228 | +0.118 | 2.1e-29 | worse |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.286 | 4.324 | 3.519 | 4.324 | 4.111 | 4.175 | 4.128 | 4.171 | 3.976 | +0.556 | 7.2e-05 | worse |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 3.500 | 3.533 | 3.142 | 3.533 | 3.468 | 3.468 | 3.359 | 3.417 | 3.268 | +1.197 | 6.1e-37 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.0% | 13.0% | 16.0% | 13.0% | 13.0% | 13.2% | 13.5% | 13.4% | 13.4% | +0.012 | 4.2e-19 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.830 | 1.849 | 1.601 | 1.849 | 1.805 | 1.830 | 1.808 | 1.818 | 1.702 | +0.439 | 1.6e-100 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.809 | 3.785 | 2.912 | 3.785 | 3.909 | 3.865 | 4.115 | 3.985 | 4.987 | +2.647 | 2.6e-97 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 165.080 | 165.317 | 149.100 | 165.317 | 164.456 | 164.424 | 162.643 | 163.761 | 160.613 | +38.354 | 1.4e-139 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 10.765 | 10.756 | 11.826 | 10.756 | 10.790 | 10.813 | 10.920 | 10.851 | 11.132 | -1.004 | 4.2e-132 | worse |
| decision time ms | 0.017 | 0.021 | 0.023 | 0.016 | 0.019 | 0.022 | 2.570 | 23.650 | 23.661 | 23.097 | 23.641 | 23.639 | 23.637 | 23.637 | 23.636 | 23.514 | +21.080 | 5.6e-144 | worse |

## Per part: mean QoE / share of sessions with a stall / rebuffer s

| controller | v1_val (n=73) | external (n=126) | v1_test (n=90) | irish4g (n=590) |
|---|---|---|---|---|
| dashjs_throughput | 3.428 / 0.329 / 4.55 | -0.276 / 0.357 / 2.26 | 3.836 / 0.300 / 7.13 | 2.083 / 0.451 / 7.32 |
| bola | 3.415 / 0.356 / 3.48 | 0.529 / 0.310 / 1.68 | 3.896 / 0.244 / 5.48 | 3.132 / 0.269 / 3.89 |
| dashjs_dynamic | 2.583 / 0.329 / 4.19 | -0.508 / 0.341 / 2.16 | 3.099 / 0.244 / 6.50 | 1.635 / 0.325 / 5.80 |
| bba0 | -5.585 / 0.603 / 31.93 | -26.620 / 0.881 / 82.60 | -3.553 / 0.533 / 29.75 | -1.269 / 0.634 / 19.97 |
| hlsjs | 0.706 / 0.329 / 10.98 | -1.217 / 0.421 / 6.55 | 2.637 / 0.333 / 10.23 | -0.500 / 0.392 / 15.10 |
| festive | -0.792 / 0.288 / 3.62 | -1.055 / 0.310 / 1.98 | -1.356 / 0.256 / 5.33 | -0.943 / 0.195 / 3.99 |
| robustmpc | 3.517 / 0.329 / 3.06 | 0.414 / 0.317 / 1.49 | 4.020 / 0.244 / 4.97 | 3.159 / 0.283 / 3.81 |
| E | 5.072 / 0.370 / 3.54 | 0.924 / 0.278 / 1.68 | 5.331 / 0.344 / 5.45 | 4.001 / 0.539 / 6.56 |
| E_open | 4.893 / 0.274 / 2.86 | 0.860 / 0.151 / 1.25 | 5.206 / 0.233 / 4.63 | 3.933 / 0.315 / 4.67 |
| cz10 | 5.072 / 0.370 / 3.54 | 0.924 / 0.278 / 1.68 | 5.331 / 0.344 / 5.45 | 4.001 / 0.539 / 6.56 |
| cz7 | 5.077 / 0.370 / 3.50 | 0.922 / 0.278 / 1.68 | 5.327 / 0.344 / 5.41 | 4.004 / 0.525 / 6.50 |
| cz5 | 5.048 / 0.370 / 3.50 | 0.932 / 0.278 / 1.62 | 5.409 / 0.333 / 5.06 | 4.024 / 0.493 / 6.30 |
| ev4 | 5.092 / 0.342 / 3.42 | 0.921 / 0.262 / 1.65 | 5.396 / 0.356 / 5.10 | 4.034 / 0.527 / 6.33 |
| ev16 | 5.008 / 0.315 / 3.40 | 0.902 / 0.246 / 1.59 | 5.304 / 0.289 / 5.10 | 4.044 / 0.485 / 6.01 |
| cz7_ev8 | 5.062 / 0.329 / 3.39 | 0.909 / 0.262 / 1.65 | 5.328 / 0.356 / 5.21 | 4.044 / 0.508 / 6.17 |
| rb10 | 4.880 / 0.342 / 3.53 | 0.955 / 0.238 / 1.43 | 5.169 / 0.278 / 5.39 | 3.953 / 0.405 / 5.69 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 21/24 | 3 | 30 | 1 |
| E_open | 3.703 | 12.169 | 4.868 | 1.004 | 20/24 | 21 | 21 | 4 |
| cz10 | 3.785 | 12.546 | 4.905 | 1.122 | 21/24 | 3 | 30 | 1 |
| cz7 | 3.787 | 12.577 | 4.900 | 1.131 | 21/24 | 4 | 30 | 1 |
| cz5 | 3.808 | 12.557 | 4.901 | 1.188 | 21/24 | 3 | 30 | 1 |
| ev4 | 3.815 | 12.604 | 4.927 | 1.163 | 22/24 | 4 | 31 | 0 |
| ev16 | 3.803 | 12.558 | 4.900 | 1.175 | 22/24 | 3 | 28 | 2 |
| cz7_ev8 | 3.811 | 12.557 | 4.921 | 1.165 | 22/24 | 4 | 30 | 0 |
| rb10 | 3.725 | 12.365 | 4.912 | 0.974 | 20/24 | 11 | 28 | 3 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | E_open | cz10 | cz7 | cz5 | ev4 | ev16 | cz7_ev8 | rb10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 5.499 | 4.023 | 5.499 | 5.449 | 5.273 | 5.289 | 5.065 | 5.192 | 4.868 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.999 | 0.597 | 0.999 | 0.985 | 0.945 | 0.965 | 0.881 | 0.929 | 0.744 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.468 | 0.280 | 0.468 | 0.458 | 0.436 | 0.456 | 0.416 | 0.443 | 0.363 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.324 | 3.519 | 4.324 | 4.286 | 4.111 | 4.175 | 4.128 | 4.171 | 3.976 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 10.453 | 9.398 | 10.453 | 10.507 | 10.641 | 10.587 | 10.925 | 10.745 | 12.122 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.615 | 0.518 | 0.615 | 0.620 | 0.631 | 0.617 | 0.630 | 0.626 | 0.689 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.785 | 2.912 | 3.785 | 3.809 | 3.909 | 3.865 | 4.115 | 3.985 | 4.987 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.741 | 6.080 | 6.741 | 6.731 | 6.706 | 6.704 | 6.632 | 6.677 | 6.549 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.916 | 2.845 | 2.916 | 2.919 | 2.929 | 2.916 | 2.916 | 2.917 | 2.916 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -1.189 | -0.247 | -1.189 | -1.153 | -1.010 | -1.013 | -0.870 | -0.951 | -0.811 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 2.073 | 1.935 | 2.073 | 2.074 | 2.082 | 2.072 | 2.057 | 2.067 | 2.036 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 3.170 | 3.185 | 3.170 | 3.167 | 3.177 | 3.198 | 3.173 | 3.184 | 3.036 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 1.940 | 2.148 | 1.940 | 1.926 | 1.915 | 1.965 | 1.913 | 1.932 | 1.657 |

### all / E: failed checks

* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.795 (p 4.9e-29)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.279 (p 7.2e-05)
* secondary, significantly worse: rebuffer s vs festive: +1.691 (p 4.8e-19)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.962 (p 1.2e-31)
* secondary, significantly worse: stall events vs bola: +0.333 (p 1e-23)
* secondary, significantly worse: stall events vs festive: +0.259 (p 1.1e-13)
* secondary, significantly worse: stall events vs robustmpc: +0.399 (p 2.3e-30)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.056 (p 0.00016)
* secondary, significantly worse: sessions with a stall vs bola: +0.188 (p 2.9e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.148 (p 1.2e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.083 (p 2.3e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.242 (p 9.5e-37)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.180 (p 7e-24)
* secondary, significantly worse: longest stall s vs bola: +1.219 (p 6.7e-27)
* secondary, significantly worse: longest stall s vs festive: +1.387 (p 3.7e-20)
* secondary, significantly worse: longest stall s vs robustmpc: +0.593 (p 0.00062)
* secondary, significantly worse: switches vs dashjs_throughput: +3.587 (p 8.3e-90)
* secondary, significantly worse: switches vs hlsjs: +8.203 (p 1e-129)
* secondary, significantly worse: switches vs festive: +7.027 (p 2.1e-137)
* secondary, significantly worse: switches vs robustmpc: +3.279 (p 8.4e-67)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.242 (p 9.7e-101)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.477 (p 2.8e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.565 (p 2.9e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.253 (p 5.4e-92)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.224 (p 6.9e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.673 (p 1.6e-120)
* secondary, significantly worse: oscillations vs festive: +3.585 (p 2.1e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.623 (p 2.1e-95)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.020 (p 0.0078)
* secondary, significantly worse: QoE mu 50 vs bola: -0.321 (p 8.2e-12)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.164 (p 0.11)

### all / E_open: failed checks

* mean hard vs bola: tie (+0.367, p 0.08)
* per-session hard vs bola: won 162/335, median -0.066, p 9.9e-05
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.092
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 9/21, median -0.045
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.245
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.149
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.163
* scenario norway_3g:tram per-session vs festive: won 33/107, median -0.098
* scenario norway_3g:tram per-session vs robustmpc: won 49/107, median -0.031
* scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.508
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.388
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.147
* scenario ireland_4g:static_A per-session vs robustmpc: won 18/50, median -0.131
* scenario norway_3g:car: 0.183 vs best competitor 0.588
* scenario ireland_4g:bus_A: 2.454 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.498 vs best competitor 1.853
* scenario ireland_4g:train_A: -5.395 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs festive: +0.055 (p 0.0013)
* secondary, significantly worse: longest stall s vs bola: +0.414 (p 0.005)
* secondary, significantly worse: longest stall s vs festive: +0.583 (p 0.0082)
* secondary, significantly worse: switches vs dashjs_throughput: +2.532 (p 2.3e-70)
* secondary, significantly worse: switches vs hlsjs: +7.148 (p 5.3e-129)
* secondary, significantly worse: switches vs festive: +5.973 (p 1.7e-132)
* secondary, significantly worse: switches vs robustmpc: +2.224 (p 2.1e-46)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.145 (p 3.2e-59)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.380 (p 1.8e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.468 (p 4.6e-136)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.156 (p 2e-58)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.352 (p 6e-48)
* secondary, significantly worse: oscillations vs hlsjs: +2.801 (p 1.2e-117)
* secondary, significantly worse: oscillations vs festive: +2.712 (p 6e-115)
* secondary, significantly worse: oscillations vs robustmpc: +1.751 (p 2.5e-69)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.221 (p 6.7e-37)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.682 (p 4.9e-43)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.065 (p 1e-22)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.051 (p 4.8e-18)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.045 (p 1.1e-10)
* secondary, significantly worse: log QoE vs bola: -0.066 (p 7.9e-05)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.319 (p 0.98)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.216 (p 0.75)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.487 (p 0.91)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.014 (p 0.9)

### all / cz10: failed checks

* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.795 (p 4.9e-29)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.279 (p 7.2e-05)
* secondary, significantly worse: rebuffer s vs festive: +1.691 (p 4.8e-19)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.962 (p 1.2e-31)
* secondary, significantly worse: stall events vs bola: +0.333 (p 1e-23)
* secondary, significantly worse: stall events vs festive: +0.259 (p 1.1e-13)
* secondary, significantly worse: stall events vs robustmpc: +0.399 (p 2.3e-30)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.056 (p 0.00016)
* secondary, significantly worse: sessions with a stall vs bola: +0.188 (p 2.9e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.148 (p 1.2e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.083 (p 2.3e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.242 (p 9.5e-37)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.180 (p 7e-24)
* secondary, significantly worse: longest stall s vs bola: +1.219 (p 6.7e-27)
* secondary, significantly worse: longest stall s vs festive: +1.387 (p 3.7e-20)
* secondary, significantly worse: longest stall s vs robustmpc: +0.593 (p 0.00062)
* secondary, significantly worse: switches vs dashjs_throughput: +3.587 (p 8.3e-90)
* secondary, significantly worse: switches vs hlsjs: +8.203 (p 1e-129)
* secondary, significantly worse: switches vs festive: +7.027 (p 2.1e-137)
* secondary, significantly worse: switches vs robustmpc: +3.279 (p 8.4e-67)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.242 (p 9.7e-101)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.477 (p 2.8e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.565 (p 2.9e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.253 (p 5.4e-92)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.224 (p 6.9e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.673 (p 1.6e-120)
* secondary, significantly worse: oscillations vs festive: +3.585 (p 2.1e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.623 (p 2.1e-95)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.020 (p 0.0078)
* secondary, significantly worse: QoE mu 50 vs bola: -0.321 (p 8.2e-12)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.164 (p 0.11)

### all / cz7: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.232 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.746 (p 9.2e-28)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.230 (p 0.0003)
* secondary, significantly worse: rebuffer s vs festive: +1.642 (p 4.2e-18)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.913 (p 2.5e-30)
* secondary, significantly worse: stall events vs bola: +0.320 (p 1.8e-22)
* secondary, significantly worse: stall events vs festive: +0.246 (p 8.3e-13)
* secondary, significantly worse: stall events vs robustmpc: +0.386 (p 6.6e-29)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.047 (p 0.0012)
* secondary, significantly worse: sessions with a stall vs bola: +0.179 (p 1.2e-25)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.139 (p 3.5e-17)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.074 (p 2.9e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.233 (p 4.1e-35)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.171 (p 5e-22)
* secondary, significantly worse: longest stall s vs bola: +1.181 (p 1.3e-25)
* secondary, significantly worse: longest stall s vs festive: +1.350 (p 2.9e-19)
* secondary, significantly worse: longest stall s vs robustmpc: +0.556 (p 7.8e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.642 (p 1.5e-92)
* secondary, significantly worse: switches vs hlsjs: +8.257 (p 1e-130)
* secondary, significantly worse: switches vs festive: +7.082 (p 1.7e-137)
* secondary, significantly worse: switches vs robustmpc: +3.333 (p 3.6e-69)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.247 (p 3.8e-104)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.482 (p 3.3e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.570 (p 3e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.258 (p 1.1e-95)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.248 (p 1.4e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.697 (p 5.3e-122)
* secondary, significantly worse: oscillations vs festive: +3.609 (p 7.4e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.647 (p 3.7e-97)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.030 (p 0.0042)
* secondary, significantly worse: QoE mu 50 vs bola: -0.285 (p 7.7e-13)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.218 (p 0.072)

### all / cz5: failed checks

* scenario ireland_4g:bus_A: 2.623 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.613 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.016 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.570 (p 3e-24)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.054 (p 0.0085)
* secondary, significantly worse: rebuffer s vs festive: +1.466 (p 1.3e-15)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.737 (p 7e-28)
* secondary, significantly worse: stall events vs bola: +0.280 (p 5.1e-19)
* secondary, significantly worse: stall events vs festive: +0.206 (p 1.5e-10)
* secondary, significantly worse: stall events vs robustmpc: +0.346 (p 4.6e-26)
* secondary, significantly worse: sessions with a stall vs bola: +0.156 (p 9.8e-22)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.116 (p 1.7e-13)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.051 (p 0.004)
* secondary, significantly worse: sessions with a stall vs festive: +0.210 (p 1.4e-30)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.148 (p 5.1e-18)
* secondary, significantly worse: longest stall s vs bola: +1.005 (p 4.5e-23)
* secondary, significantly worse: longest stall s vs festive: +1.174 (p 3.3e-17)
* secondary, significantly worse: longest stall s vs robustmpc: +0.380 (p 4.4e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.775 (p 1.8e-96)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.352 (p 0.02)
* secondary, significantly worse: switches vs hlsjs: +8.390 (p 7.8e-131)
* secondary, significantly worse: switches vs festive: +7.215 (p 9.8e-139)
* secondary, significantly worse: switches vs robustmpc: +3.466 (p 7.6e-74)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.258 (p 2.3e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.493 (p 6.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.581 (p 2.5e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.269 (p 2.7e-99)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.348 (p 1.6e-80)
* secondary, significantly worse: oscillations vs hlsjs: +3.797 (p 7.1e-123)
* secondary, significantly worse: oscillations vs festive: +3.709 (p 2.3e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.747 (p 8.2e-100)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.055 (p 0.00074)
* secondary, significantly worse: QoE mu 50 vs bola: -0.142 (p 3.4e-15)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.024 (p 0.089)

### all / ev4: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:tram per-session vs bola: won 49/107, median -0.006
* scenario ireland_4g:train_B: -0.556 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.198 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.586 (p 3e-25)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.070 (p 0.003)
* secondary, significantly worse: rebuffer s vs festive: +1.482 (p 1.8e-16)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.753 (p 1e-27)
* secondary, significantly worse: stall events vs bola: +0.299 (p 1.2e-20)
* secondary, significantly worse: stall events vs festive: +0.225 (p 1.3e-11)
* secondary, significantly worse: stall events vs robustmpc: +0.365 (p 2.1e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.044 (p 0.0028)
* secondary, significantly worse: sessions with a stall vs bola: +0.176 (p 1.9e-24)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.137 (p 3.1e-16)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.072 (p 4e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.231 (p 5.4e-34)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.168 (p 1.8e-21)
* secondary, significantly worse: longest stall s vs bola: +1.069 (p 7.5e-25)
* secondary, significantly worse: longest stall s vs festive: +1.238 (p 3.5e-18)
* secondary, significantly worse: longest stall s vs robustmpc: +0.444 (p 1.6e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.721 (p 4.6e-93)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.298 (p 0.049)
* secondary, significantly worse: switches vs hlsjs: +8.337 (p 3.3e-130)
* secondary, significantly worse: switches vs festive: +7.162 (p 7e-138)
* secondary, significantly worse: switches vs robustmpc: +3.413 (p 5.5e-70)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.244 (p 8.4e-103)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.479 (p 1.2e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.567 (p 3.2e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.255 (p 1.3e-94)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.304 (p 3.9e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.753 (p 3.6e-121)
* secondary, significantly worse: oscillations vs festive: +3.664 (p 3.6e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.703 (p 1.9e-96)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.057 (p 0.0004)
* secondary, significantly worse: QoE mu 50 vs bola: -0.146 (p 3.1e-15)

### all / ev16: failed checks

* scenario norway_3g:tram per-session vs bola: won 46/107, median -0.016
* scenario ireland_4g:train_B: -0.645 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.089 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.361 (p 6.7e-18)
* secondary, significantly worse: rebuffer s vs festive: +1.258 (p 1e-12)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.529 (p 2.3e-21)
* secondary, significantly worse: stall events vs bola: +0.215 (p 2.5e-13)
* secondary, significantly worse: stall events vs festive: +0.141 (p 5.4e-07)
* secondary, significantly worse: stall events vs robustmpc: +0.281 (p 1.5e-19)
* secondary, significantly worse: sessions with a stall vs bola: +0.137 (p 8.6e-17)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.097 (p 1.2e-09)
* secondary, significantly worse: sessions with a stall vs festive: +0.191 (p 9e-26)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.129 (p 5.1e-14)
* secondary, significantly worse: longest stall s vs bola: +1.023 (p 4.3e-20)
* secondary, significantly worse: longest stall s vs festive: +1.192 (p 7.1e-17)
* secondary, significantly worse: longest stall s vs robustmpc: +0.398 (p 2e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +4.059 (p 1e-98)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.636 (p 0.0012)
* secondary, significantly worse: switches vs hlsjs: +8.675 (p 8.2e-131)
* secondary, significantly worse: switches vs festive: +7.499 (p 6.5e-139)
* secondary, significantly worse: switches vs robustmpc: +3.751 (p 2.1e-77)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.257 (p 8.1e-105)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.492 (p 3e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.580 (p 5.7e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.268 (p 5.3e-99)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.554 (p 3e-82)
* secondary, significantly worse: oscillations vs hlsjs: +4.003 (p 6.3e-122)
* secondary, significantly worse: oscillations vs festive: +3.915 (p 9.4e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.953 (p 3.7e-101)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.129 (p 2.7e-07)
* secondary, significantly worse: QoE mu 50 vs bola: -0.002 (p 2.7e-18)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.005 (p 0.78)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.032 (p 0.062)

### all / cz7_ev8: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:tram per-session vs bola: won 46/107, median -0.006
* scenario ireland_4g:train_B: -0.622 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.208 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.489 (p 1.8e-22)
* secondary, significantly worse: rebuffer s vs festive: +1.385 (p 5.4e-15)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.656 (p 4.8e-26)
* secondary, significantly worse: stall events vs bola: +0.264 (p 3.6e-18)
* secondary, significantly worse: stall events vs festive: +0.190 (p 2.1e-09)
* secondary, significantly worse: stall events vs robustmpc: +0.330 (p 2.1e-24)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.031 (p 0.038)
* secondary, significantly worse: sessions with a stall vs bola: +0.163 (p 4.1e-22)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.123 (p 3.8e-14)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.058 (p 0.00079)
* secondary, significantly worse: sessions with a stall vs festive: +0.217 (p 1.5e-31)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.155 (p 1.2e-18)
* secondary, significantly worse: longest stall s vs bola: +1.066 (p 1.8e-23)
* secondary, significantly worse: longest stall s vs festive: +1.235 (p 8.5e-18)
* secondary, significantly worse: longest stall s vs robustmpc: +0.441 (p 4.1e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +3.879 (p 3.1e-97)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.456 (p 0.0084)
* secondary, significantly worse: switches vs hlsjs: +8.495 (p 6.9e-131)
* secondary, significantly worse: switches vs festive: +7.320 (p 2.6e-138)
* secondary, significantly worse: switches vs robustmpc: +3.571 (p 5.3e-75)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.253 (p 8e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.488 (p 3.3e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.577 (p 5.4e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.264 (p 9.8e-98)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.424 (p 7.5e-80)
* secondary, significantly worse: oscillations vs hlsjs: +3.874 (p 1.9e-122)
* secondary, significantly worse: oscillations vs festive: +3.785 (p 1.9e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.824 (p 4.3e-100)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.084 (p 3.1e-05)
* secondary, significantly worse: QoE mu 50 vs bola: -0.083 (p 6.4e-17)

### all / rb10: failed checks

* mean hard vs bola: tie (+0.337, p 0.21)
* mean hard vs robustmpc: tie (+0.517, p 0.058)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.128
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.018
* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.033
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.006
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.006
* scenario norway_3g:car: 0.549 vs best competitor 0.588
* scenario ireland_4g:bus_A: 2.660 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.471 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.479 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.165 (p 2.4e-10)
* secondary, significantly worse: rebuffer s vs festive: +1.061 (p 1.6e-06)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.332 (p 3.2e-12)
* secondary, significantly worse: stall events vs bola: +0.078 (p 0.0013)
* secondary, significantly worse: stall events vs robustmpc: +0.144 (p 8.9e-08)
* secondary, significantly worse: sessions with a stall vs bola: +0.083 (p 2.5e-08)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.043 (p 0.003)
* secondary, significantly worse: sessions with a stall vs festive: +0.138 (p 4.3e-16)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.075 (p 2.3e-06)
* secondary, significantly worse: longest stall s vs bola: +0.871 (p 2.4e-13)
* secondary, significantly worse: longest stall s vs festive: +1.039 (p 5.2e-11)
* secondary, significantly worse: longest stall s vs robustmpc: +0.245 (p 4.7e-18)
* secondary, significantly worse: switches vs dashjs_throughput: +5.256 (p 2e-118)
* secondary, significantly worse: switches vs bola: +0.672 (p 0.00095)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.833 (p 9.8e-14)
* secondary, significantly worse: switches vs hlsjs: +9.871 (p 2.1e-132)
* secondary, significantly worse: switches vs festive: +8.696 (p 1.8e-140)
* secondary, significantly worse: switches vs robustmpc: +4.948 (p 4.8e-100)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.316 (p 6.4e-118)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.551 (p 6.2e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.640 (p 3.6e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.327 (p 2.3e-110)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.427 (p 1.9e-103)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.306 (p 0.021)
* secondary, significantly worse: oscillations vs hlsjs: +4.876 (p 4.6e-126)
* secondary, significantly worse: oscillations vs festive: +4.787 (p 3.3e-125)
* secondary, significantly worse: oscillations vs robustmpc: +3.826 (p 3.6e-114)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.212 (p 1e-10)
* secondary, worse mean (n.s.): stall events vs festive: +0.005 (p 0.082)
* secondary, worse mean (n.s.): oscillations vs bola: +0.118 (p 0.16)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.140 (p 0.21)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 31 | 2 |
| E_open | 3.933 | 11.204 | 5.530 | 1.009 | 7/10 | 10 | 26 | 3 |
| cz10 | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 31 | 2 |
| cz7 | 4.004 | 11.753 | 5.526 | 1.128 | 7/10 | 4 | 31 | 2 |
| cz5 | 4.024 | 11.730 | 5.506 | 1.207 | 7/10 | 4 | 29 | 4 |
| ev4 | 4.034 | 11.793 | 5.550 | 1.166 | 8/10 | 3 | 30 | 4 |
| ev16 | 4.044 | 11.752 | 5.541 | 1.206 | 8/10 | 3 | 29 | 5 |
| cz7_ev8 | 4.044 | 11.732 | 5.564 | 1.177 | 8/10 | 3 | 31 | 2 |
| rb10 | 3.953 | 11.482 | 5.570 | 0.974 | 7/10 | 6 | 29 | 4 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | E_open | cz10 | cz7 | cz5 | ev4 | ev16 | cz7_ev8 | rb10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 6.564 | 4.667 | 6.564 | 6.501 | 6.305 | 6.326 | 6.009 | 6.168 | 5.689 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.120 | 0.636 | 1.120 | 1.102 | 1.047 | 1.078 | 0.980 | 1.032 | 0.797 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.539 | 0.315 | 0.539 | 0.525 | 0.493 | 0.527 | 0.485 | 0.508 | 0.405 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 4.745 | 3.659 | 4.745 | 4.695 | 4.494 | 4.586 | 4.478 | 4.528 | 4.196 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 11.041 | 10.690 | 11.041 | 11.103 | 11.292 | 11.154 | 11.385 | 11.292 | 12.997 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.741 | 0.622 | 0.741 | 0.747 | 0.763 | 0.745 | 0.755 | 0.754 | 0.834 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.839 | 3.322 | 3.839 | 3.864 | 4.014 | 3.903 | 4.102 | 4.029 | 5.263 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 7.382 | 6.575 | 7.382 | 7.370 | 7.342 | 7.341 | 7.258 | 7.308 | 7.141 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 3.042 | 2.956 | 3.042 | 3.047 | 3.061 | 3.044 | 3.045 | 3.047 | 3.047 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -1.607 | -0.359 | -1.607 | -1.561 | -1.405 | -1.409 | -1.180 | -1.290 | -1.048 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 2.282 | 2.175 | 2.282 | 2.284 | 2.292 | 2.283 | 2.273 | 2.281 | 2.250 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 3.260 | 3.311 | 3.260 | 3.257 | 3.262 | 3.289 | 3.289 | 3.290 | 3.119 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 1.777 | 2.067 | 1.777 | 1.762 | 1.736 | 1.798 | 1.778 | 1.782 | 1.451 |

### irish4g / E: failed checks

* mean hard vs bola: tie (+0.261, p 0.19)
* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.671 (p 7.1e-34)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.759 (p 1.6e-08)
* secondary, significantly worse: rebuffer s vs festive: +2.574 (p 4.3e-26)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.751 (p 4.5e-36)
* secondary, significantly worse: stall events vs bola: +0.497 (p 3.3e-30)
* secondary, significantly worse: stall events vs dashjs_dynamic: +0.085 (p 0.012)
* secondary, significantly worse: stall events vs festive: +0.447 (p 9.2e-21)
* secondary, significantly worse: stall events vs robustmpc: +0.554 (p 2.5e-33)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.088 (p 2.1e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.269 (p 2.8e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.214 (p 2.1e-22)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.147 (p 3.7e-12)
* secondary, significantly worse: sessions with a stall vs festive: +0.344 (p 4.2e-42)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.256 (p 2.2e-28)
* secondary, significantly worse: longest stall s vs bola: +1.816 (p 1.2e-29)
* secondary, significantly worse: longest stall s vs festive: +1.971 (p 8.2e-25)
* secondary, significantly worse: switches vs dashjs_throughput: +3.525 (p 6.4e-61)
* secondary, significantly worse: switches vs hlsjs: +8.763 (p 1e-89)
* secondary, significantly worse: switches vs festive: +7.636 (p 5.5e-95)
* secondary, significantly worse: switches vs robustmpc: +3.378 (p 7.1e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.296 (p 3.3e-72)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.589 (p 1.1e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.687 (p 1.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.311 (p 1.5e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.136 (p 9.4e-50)
* secondary, significantly worse: oscillations vs hlsjs: +3.720 (p 3.5e-83)
* secondary, significantly worse: oscillations vs festive: +3.649 (p 2.9e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.653 (p 2.3e-66)
* secondary, significantly worse: QoE mu 50 vs bola: -0.984 (p 0.008)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.598 (p 3.8e-07)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.090 (p 0.019)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +1.065 (p 0.58)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.84)

### irish4g / E_open: failed checks

* mean hard vs bola: tie (+0.151, p 0.59)
* per-session hard vs bola: won 114/241, median -0.082, p 0.012
* mean hard vs robustmpc: tie (+0.337, p 0.21)
* scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.508
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.388
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.147
* scenario ireland_4g:static_A per-session vs robustmpc: won 18/50, median -0.131
* scenario ireland_4g:bus_A: 2.454 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.498 vs best competitor 1.853
* scenario ireland_4g:train_A: -5.395 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.775 (p 0.0059)
* secondary, significantly worse: rebuffer s vs festive: +0.678 (p 0.021)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.855 (p 0.015)
* secondary, significantly worse: stall events vs robustmpc: +0.069 (p 0.021)
* secondary, significantly worse: sessions with a stall vs bola: +0.046 (p 0.016)
* secondary, significantly worse: sessions with a stall vs festive: +0.120 (p 1e-08)
* secondary, significantly worse: longest stall s vs bola: +0.729 (p 6.8e-05)
* secondary, significantly worse: longest stall s vs festive: +0.885 (p 8.3e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.175 (p 1.7e-63)
* secondary, significantly worse: switches vs hlsjs: +8.412 (p 1.4e-90)
* secondary, significantly worse: switches vs festive: +7.285 (p 3.9e-95)
* secondary, significantly worse: switches vs robustmpc: +3.027 (p 6.1e-50)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.176 (p 2.3e-52)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.470 (p 5.7e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.567 (p 6.3e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.191 (p 1.1e-57)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.619 (p 9.5e-40)
* secondary, significantly worse: oscillations vs hlsjs: +3.203 (p 9.7e-84)
* secondary, significantly worse: oscillations vs festive: +3.132 (p 9.7e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.136 (p 1.5e-59)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.252 (p 7.8e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.774 (p 9.5e-30)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.095 (p 5.7e-26)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.020 (p 0.021)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.084 (p 4.8e-25)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.009 (p 0.0086)
* secondary, worse mean (n.s.): stall events vs bola: +0.012 (p 0.25)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.032 (p 0.076)
* secondary, worse mean (n.s.): log QoE vs bola: -0.038 (p 0.52)

### irish4g / cz10: failed checks

* mean hard vs bola: tie (+0.261, p 0.19)
* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.671 (p 7.1e-34)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.759 (p 1.6e-08)
* secondary, significantly worse: rebuffer s vs festive: +2.574 (p 4.3e-26)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.751 (p 4.5e-36)
* secondary, significantly worse: stall events vs bola: +0.497 (p 3.3e-30)
* secondary, significantly worse: stall events vs dashjs_dynamic: +0.085 (p 0.012)
* secondary, significantly worse: stall events vs festive: +0.447 (p 9.2e-21)
* secondary, significantly worse: stall events vs robustmpc: +0.554 (p 2.5e-33)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.088 (p 2.1e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.269 (p 2.8e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.214 (p 2.1e-22)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.147 (p 3.7e-12)
* secondary, significantly worse: sessions with a stall vs festive: +0.344 (p 4.2e-42)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.256 (p 2.2e-28)
* secondary, significantly worse: longest stall s vs bola: +1.816 (p 1.2e-29)
* secondary, significantly worse: longest stall s vs festive: +1.971 (p 8.2e-25)
* secondary, significantly worse: switches vs dashjs_throughput: +3.525 (p 6.4e-61)
* secondary, significantly worse: switches vs hlsjs: +8.763 (p 1e-89)
* secondary, significantly worse: switches vs festive: +7.636 (p 5.5e-95)
* secondary, significantly worse: switches vs robustmpc: +3.378 (p 7.1e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.296 (p 3.3e-72)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.589 (p 1.1e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.687 (p 1.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.311 (p 1.5e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.136 (p 9.4e-50)
* secondary, significantly worse: oscillations vs hlsjs: +3.720 (p 3.5e-83)
* secondary, significantly worse: oscillations vs festive: +3.649 (p 2.9e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.653 (p 2.3e-66)
* secondary, significantly worse: QoE mu 50 vs bola: -0.984 (p 0.008)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.598 (p 3.8e-07)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.090 (p 0.019)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +1.065 (p 0.58)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.84)

### irish4g / cz7: failed checks

* mean hard vs bola: tie (+0.271, p 0.17)
* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.232 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.609 (p 1.2e-32)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.697 (p 1.1e-07)
* secondary, significantly worse: rebuffer s vs festive: +2.511 (p 5.1e-25)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.688 (p 7.5e-35)
* secondary, significantly worse: stall events vs bola: +0.478 (p 6.9e-29)
* secondary, significantly worse: stall events vs dashjs_dynamic: +0.066 (p 0.034)
* secondary, significantly worse: stall events vs festive: +0.429 (p 1.3e-19)
* secondary, significantly worse: stall events vs robustmpc: +0.536 (p 9.4e-32)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.075 (p 3.1e-05)
* secondary, significantly worse: sessions with a stall vs bola: +0.256 (p 1.4e-29)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.200 (p 9.3e-21)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.134 (p 3.7e-10)
* secondary, significantly worse: sessions with a stall vs festive: +0.331 (p 2.2e-40)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.242 (p 3.7e-26)
* secondary, significantly worse: longest stall s vs bola: +1.765 (p 2.1e-28)
* secondary, significantly worse: longest stall s vs festive: +1.921 (p 6.6e-24)
* secondary, significantly worse: switches vs dashjs_throughput: +3.588 (p 5.8e-63)
* secondary, significantly worse: switches vs hlsjs: +8.825 (p 2e-90)
* secondary, significantly worse: switches vs festive: +7.698 (p 6e-95)
* secondary, significantly worse: switches vs robustmpc: +3.441 (p 8.5e-49)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.302 (p 1.9e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.595 (p 3.5e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.692 (p 1.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.317 (p 5.6e-72)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.161 (p 2.3e-50)
* secondary, significantly worse: oscillations vs hlsjs: +3.746 (p 2.5e-84)
* secondary, significantly worse: oscillations vs festive: +3.675 (p 2e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.678 (p 6.2e-68)
* secondary, significantly worse: QoE mu 50 vs bola: -0.938 (p 0.0033)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.552 (p 1.3e-07)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.105 (p 0.024)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +1.014 (p 1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.94)

### irish4g / cz5: failed checks

* mean hard vs bola: tie (+0.349, p 0.06)
* scenario ireland_4g:bus_A: 2.623 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.613 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.016 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.413 (p 1.9e-29)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.501 (p 1.3e-05)
* secondary, significantly worse: rebuffer s vs festive: +2.315 (p 1.5e-22)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.492 (p 1.6e-32)
* secondary, significantly worse: stall events vs bola: +0.424 (p 9e-26)
* secondary, significantly worse: stall events vs festive: +0.375 (p 2.7e-17)
* secondary, significantly worse: stall events vs robustmpc: +0.481 (p 9e-29)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.042 (p 0.014)
* secondary, significantly worse: sessions with a stall vs bola: +0.224 (p 1.4e-25)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.168 (p 1.1e-16)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.102 (p 2.5e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.298 (p 6.3e-36)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.210 (p 9.7e-22)
* secondary, significantly worse: longest stall s vs bola: +1.565 (p 1e-25)
* secondary, significantly worse: longest stall s vs festive: +1.720 (p 1.1e-21)
* secondary, significantly worse: switches vs dashjs_throughput: +3.776 (p 2.5e-66)
* secondary, significantly worse: switches vs hlsjs: +9.014 (p 3.8e-90)
* secondary, significantly worse: switches vs festive: +7.886 (p 2.3e-95)
* secondary, significantly worse: switches vs robustmpc: +3.629 (p 5.3e-53)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.317 (p 8.8e-77)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.610 (p 2.4e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.708 (p 1.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.332 (p 4e-74)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.310 (p 3.4e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.895 (p 3.4e-85)
* secondary, significantly worse: oscillations vs festive: +3.824 (p 6e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.827 (p 1.3e-70)
* secondary, significantly worse: QoE mu 50 vs bola: -0.782 (p 0.0002)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.396 (p 7.7e-10)
* secondary, worse mean (n.s.): stall events vs dashjs_dynamic: +0.012 (p 0.24)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +0.814 (p 0.44)
* secondary, worse mean (n.s.): bitrate Mb/s vs bba0: -0.007 (p 0.19)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.131 (p 0.067)

### irish4g / ev4: failed checks

* mean hard vs bola: tie (+0.308, p 0.12)
* scenario ireland_4g:train_B: -0.556 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.198 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.434 (p 2.1e-31)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.522 (p 1.3e-06)
* secondary, significantly worse: rebuffer s vs festive: +2.336 (p 4.6e-24)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.513 (p 4.8e-33)
* secondary, significantly worse: stall events vs bola: +0.454 (p 5.6e-28)
* secondary, significantly worse: stall events vs festive: +0.405 (p 6.8e-19)
* secondary, significantly worse: stall events vs robustmpc: +0.512 (p 9.7e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.076 (p 3.7e-05)
* secondary, significantly worse: sessions with a stall vs bola: +0.258 (p 3.5e-29)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.202 (p 1.7e-20)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.136 (p 1.5e-10)
* secondary, significantly worse: sessions with a stall vs festive: +0.332 (p 3.1e-40)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.244 (p 6.3e-27)
* secondary, significantly worse: longest stall s vs bola: +1.656 (p 3.6e-28)
* secondary, significantly worse: longest stall s vs festive: +1.812 (p 3e-23)
* secondary, significantly worse: switches vs dashjs_throughput: +3.639 (p 6.1e-63)
* secondary, significantly worse: switches vs hlsjs: +8.876 (p 6.4e-90)
* secondary, significantly worse: switches vs festive: +7.749 (p 5.3e-95)
* secondary, significantly worse: switches vs robustmpc: +3.492 (p 2.8e-49)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.300 (p 1.3e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.593 (p 8.2e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.691 (p 2e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.315 (p 1.2e-71)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.200 (p 1e-50)
* secondary, significantly worse: oscillations vs hlsjs: +3.785 (p 8e-84)
* secondary, significantly worse: oscillations vs festive: +3.714 (p 6.5e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.717 (p 1e-67)
* secondary, significantly worse: QoE mu 50 vs bola: -0.786 (p 0.0002)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.400 (p 1.3e-09)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.069 (p 0.0073)
* secondary, worse mean (n.s.): stall events vs dashjs_dynamic: +0.042 (p 0.074)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +0.905 (p 0.75)
* secondary, worse mean (n.s.): bitrate Mb/s vs bba0: -0.007 (p 0.17)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.007 (p 0.98)

### irish4g / ev16: failed checks

* mean hard vs bola: tie (+0.349, p 0.064)
* scenario ireland_4g:train_B: -0.645 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.089 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.117 (p 2.1e-24)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.205 (p 0.0007)
* secondary, significantly worse: rebuffer s vs festive: +2.019 (p 5.7e-20)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.196 (p 3.3e-27)
* secondary, significantly worse: stall events vs bola: +0.356 (p 1.6e-20)
* secondary, significantly worse: stall events vs festive: +0.307 (p 2.3e-13)
* secondary, significantly worse: stall events vs robustmpc: +0.414 (p 3.1e-24)
* secondary, significantly worse: sessions with a stall vs bola: +0.215 (p 4.2e-23)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.159 (p 1e-14)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.093 (p 7.9e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.290 (p 3.5e-33)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.202 (p 5.1e-20)
* secondary, significantly worse: longest stall s vs bola: +1.548 (p 1.3e-23)
* secondary, significantly worse: longest stall s vs festive: +1.704 (p 3.2e-21)
* secondary, significantly worse: switches vs dashjs_throughput: +3.869 (p 9e-66)
* secondary, significantly worse: switches vs hlsjs: +9.107 (p 3e-90)
* secondary, significantly worse: switches vs festive: +7.980 (p 2.2e-95)
* secondary, significantly worse: switches vs robustmpc: +3.722 (p 1.4e-52)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.310 (p 5e-76)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.603 (p 3.5e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.701 (p 2.3e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.325 (p 4.7e-74)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.398 (p 8e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.983 (p 3.7e-84)
* secondary, significantly worse: oscillations vs festive: +3.912 (p 1.5e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.915 (p 6.4e-70)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.091 (p 0.0064)
* secondary, significantly worse: QoE mu 50 vs bola: -0.557 (p 2.6e-06)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.170 (p 3.6e-12)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.034 (p 0.066)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +0.797 (p 0.077)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.034 (p 0.48)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.87)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.090 (p 0.051)

### irish4g / cz7_ev8: failed checks

* mean hard vs bola: tie (+0.319, p 0.099)
* scenario ireland_4g:train_B: -0.622 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.208 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.275 (p 7.9e-29)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.363 (p 6e-05)
* secondary, significantly worse: rebuffer s vs festive: +2.178 (p 3.8e-22)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.355 (p 3.5e-31)
* secondary, significantly worse: stall events vs bola: +0.408 (p 1.4e-25)
* secondary, significantly worse: stall events vs festive: +0.359 (p 4.4e-16)
* secondary, significantly worse: stall events vs robustmpc: +0.466 (p 2.5e-28)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.058 (p 0.0018)
* secondary, significantly worse: sessions with a stall vs bola: +0.239 (p 7e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.183 (p 2.9e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.117 (p 2.4e-08)
* secondary, significantly worse: sessions with a stall vs festive: +0.314 (p 7.3e-38)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.225 (p 1.4e-23)
* secondary, significantly worse: longest stall s vs bola: +1.599 (p 6.5e-27)
* secondary, significantly worse: longest stall s vs festive: +1.754 (p 4.4e-22)
* secondary, significantly worse: switches vs dashjs_throughput: +3.776 (p 2.2e-65)
* secondary, significantly worse: switches vs hlsjs: +9.014 (p 2.7e-90)
* secondary, significantly worse: switches vs festive: +7.886 (p 3.2e-95)
* secondary, significantly worse: switches vs robustmpc: +3.629 (p 3.2e-52)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.308 (p 2.5e-76)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.602 (p 3.7e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.699 (p 2.1e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.323 (p 1.4e-73)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.325 (p 8e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.910 (p 8.5e-85)
* secondary, significantly worse: oscillations vs festive: +3.839 (p 7e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.842 (p 7.6e-70)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.041 (p 0.049)
* secondary, significantly worse: QoE mu 50 vs bola: -0.667 (p 1.5e-05)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.281 (p 3.8e-11)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.085 (p 0.024)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +0.848 (p 0.25)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.83)

### irish4g / rb10: failed checks

* mean hard vs bola: tie (+0.116, p 0.75)
* mean hard vs robustmpc: tie (+0.303, p 0.43)
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.006
* scenario ireland_4g:bus_A: 2.660 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.471 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.479 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.796 (p 4.9e-15)
* secondary, significantly worse: rebuffer s vs festive: +1.699 (p 1.1e-11)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.876 (p 4.9e-16)
* secondary, significantly worse: stall events vs bola: +0.173 (p 5.3e-08)
* secondary, significantly worse: stall events vs festive: +0.124 (p 2e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.231 (p 3.6e-11)
* secondary, significantly worse: sessions with a stall vs bola: +0.136 (p 1.5e-12)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.080 (p 1.2e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.210 (p 1.9e-22)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.122 (p 8.7e-10)
* secondary, significantly worse: longest stall s vs bola: +1.266 (p 1.7e-14)
* secondary, significantly worse: longest stall s vs festive: +1.422 (p 8.8e-14)
* secondary, significantly worse: longest stall s vs robustmpc: +0.515 (p 4.3e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +5.481 (p 4.7e-82)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.646 (p 3.9e-08)
* secondary, significantly worse: switches vs hlsjs: +10.719 (p 2.1e-91)
* secondary, significantly worse: switches vs festive: +9.592 (p 8.1e-96)
* secondary, significantly worse: switches vs robustmpc: +5.334 (p 2.5e-71)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.389 (p 5.6e-85)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.682 (p 4.5e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.779 (p 2.2e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.404 (p 3.5e-81)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.559 (p 5.1e-71)
* secondary, significantly worse: oscillations vs hlsjs: +5.144 (p 6.6e-87)
* secondary, significantly worse: oscillations vs festive: +5.073 (p 2.3e-86)
* secondary, significantly worse: oscillations vs robustmpc: +4.076 (p 2.2e-79)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.207 (p 1e-05)
* secondary, significantly worse: QoE mu 50 vs bola: -0.425 (p 3.1e-12)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.039 (p 5.2e-23)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.014 (p 0.56)
* secondary, worse mean (n.s.): switches vs bola: +0.364 (p 0.08)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.96)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.417 (p 0.24)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 14/14 | 0 | 14 | 12 |
| E_open | 3.232 | 14.452 | 3.706 | 0.992 | 13/14 | 12 | 17 | 2 |
| cz10 | 3.344 | 14.523 | 3.806 | 1.132 | 14/14 | 0 | 14 | 12 |
| cz7 | 3.343 | 14.523 | 3.801 | 1.139 | 14/14 | 1 | 14 | 10 |
| cz5 | 3.366 | 14.512 | 3.837 | 1.139 | 14/14 | 0 | 14 | 10 |
| ev4 | 3.368 | 14.520 | 3.832 | 1.155 | 14/14 | 2 | 14 | 10 |
| ev16 | 3.310 | 14.464 | 3.775 | 1.096 | 14/14 | 1 | 17 | 3 |
| cz7_ev8 | 3.334 | 14.509 | 3.790 | 1.134 | 14/14 | 2 | 15 | 8 |
| rb10 | 3.259 | 14.452 | 3.757 | 0.974 | 13/14 | 5 | 17 | 3 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | E_open | cz10 | cz7 | cz5 | ev4 | ev16 | cz7_ev8 | rb10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.324 | 2.707 | 3.324 | 3.302 | 3.167 | 3.173 | 3.138 | 3.201 | 3.192 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.751 | 0.519 | 0.751 | 0.747 | 0.737 | 0.734 | 0.678 | 0.720 | 0.637 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.322 | 0.208 | 0.322 | 0.322 | 0.318 | 0.311 | 0.277 | 0.308 | 0.277 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.464 | 3.234 | 3.464 | 3.452 | 3.327 | 3.335 | 3.415 | 3.442 | 3.527 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.253 | 6.761 | 9.253 | 9.291 | 9.311 | 9.429 | 9.986 | 9.630 | 10.336 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.306 | 0.357 | 0.360 | 0.362 | 0.355 | 0.374 | 0.366 | 0.393 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.675 | 2.076 | 3.675 | 3.696 | 3.696 | 3.785 | 4.142 | 3.896 | 4.426 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 5.068 | 5.432 | 5.427 | 5.408 | 5.404 | 5.355 | 5.391 | 5.340 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.657 | 2.620 | 2.657 | 2.657 | 2.658 | 2.653 | 2.654 | 2.653 | 2.650 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.334 | -0.018 | -0.334 | -0.320 | -0.203 | -0.206 | -0.239 | -0.259 | -0.329 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.647 | 1.444 | 1.647 | 1.647 | 1.653 | 1.642 | 1.616 | 1.631 | 1.599 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.987 | 2.926 | 2.987 | 2.983 | 3.004 | 3.013 | 2.936 | 2.968 | 2.865 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.273 | 2.314 | 2.273 | 2.262 | 2.280 | 2.304 | 2.188 | 2.237 | 2.079 |

### v3pool / E: failed checks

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

### v3pool / E_open: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.092
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 9/21, median -0.045
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.245
* scenario norway_3g:metro per-session vs festive: won 6/14, median -0.149
* scenario norway_3g:tram per-session vs bola: won 27/107, median -0.163
* scenario norway_3g:tram per-session vs festive: won 33/107, median -0.098
* scenario norway_3g:tram per-session vs robustmpc: won 49/107, median -0.031
* scenario norway_3g:car: 0.183 vs best competitor 0.588
* secondary, significantly worse: switches vs dashjs_throughput: +1.221 (p 3.1e-09)
* secondary, significantly worse: switches vs hlsjs: +4.567 (p 2.5e-37)
* secondary, significantly worse: switches vs festive: +3.294 (p 6e-33)
* secondary, significantly worse: switches vs robustmpc: +0.585 (p 0.015)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.080 (p 8.1e-06)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.197 (p 1.5e-39)
* secondary, significantly worse: smoothness penalty vs festive: +0.267 (p 4e-35)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.806 (p 1.1e-09)
* secondary, significantly worse: oscillations vs hlsjs: +1.979 (p 4.7e-35)
* secondary, significantly worse: oscillations vs festive: +1.855 (p 1.1e-31)
* secondary, significantly worse: oscillations vs robustmpc: +0.965 (p 1.3e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.158 (p 1.4e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.494 (p 3.2e-17)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.120 (p 1.3e-12)
* secondary, significantly worse: log QoE vs bola: -0.122 (p 5.9e-08)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.064 (p 0.00015)
* secondary, significantly worse: log QoE vs robustmpc: -0.071 (p 7.4e-05)
* secondary, worse mean (n.s.): smoothness penalty vs robustmpc: +0.084 (p 0.079)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.22)

### v3pool / cz10: failed checks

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

### v3pool / cz7: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* secondary, significantly worse: switches vs dashjs_throughput: +3.751 (p 7.6e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.170 (p 0.0017)
* secondary, significantly worse: switches vs hlsjs: +7.097 (p 2.4e-40)
* secondary, significantly worse: switches vs festive: +5.824 (p 1.1e-42)
* secondary, significantly worse: switches vs robustmpc: +3.114 (p 5.1e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 1.5e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.251 (p 1.4e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.321 (p 6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.138 (p 1.3e-25)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.426 (p 1.6e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.599 (p 8.1e-39)
* secondary, significantly worse: oscillations vs festive: +3.474 (p 1.3e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.585 (p 1.1e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.135 (p 6.3e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.330 (p 0.56)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.080 (p 0.11)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.43)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.62)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.42)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.184 (p 0.96)
* secondary, worse mean (n.s.): switches vs bola: +0.256 (p 0.27)
* secondary, worse mean (n.s.): oscillations vs bola: +0.125 (p 0.29)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.311 (p 0.13)

### v3pool / cz5: failed checks

* none
* secondary, significantly worse: switches vs dashjs_throughput: +3.772 (p 2.5e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.190 (p 0.0016)
* secondary, significantly worse: switches vs hlsjs: +7.118 (p 1.6e-40)
* secondary, significantly worse: switches vs festive: +5.844 (p 2.2e-43)
* secondary, significantly worse: switches vs robustmpc: +3.135 (p 1.5e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.136 (p 9.9e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.253 (p 7.3e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.323 (p 6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.140 (p 1.6e-26)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.426 (p 1e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.599 (p 8.1e-39)
* secondary, significantly worse: oscillations vs festive: +3.474 (p 1.3e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.585 (p 1.2e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.154 (p 1.9e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.194 (p 0.66)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.069 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.51)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.010 (p 0.71)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.031 (p 0.29)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.021 (p 0.49)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.059 (p 0.87)
* secondary, worse mean (n.s.): switches vs bola: +0.277 (p 0.28)
* secondary, worse mean (n.s.): oscillations vs bola: +0.125 (p 0.29)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.311 (p 0.13)

### v3pool / ev4: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:tram per-session vs bola: won 49/107, median -0.006
* secondary, significantly worse: switches vs dashjs_throughput: +3.889 (p 2.2e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.308 (p 0.00086)
* secondary, significantly worse: switches vs hlsjs: +7.235 (p 2.2e-40)
* secondary, significantly worse: switches vs festive: +5.962 (p 4.6e-43)
* secondary, significantly worse: switches vs robustmpc: +3.253 (p 2.5e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.129 (p 5.9e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.246 (p 2.4e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.316 (p 7.4e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.132 (p 1.7e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.516 (p 9.3e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.689 (p 1.6e-38)
* secondary, significantly worse: oscillations vs festive: +3.564 (p 2.1e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.675 (p 2.8e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.157 (p 1.1e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.201 (p 0.91)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.066 (p 0.2)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.010 (p 0.72)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.92)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.024 (p 0.43)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.67)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.067 (p 0.85)
* secondary, worse mean (n.s.): switches vs bola: +0.394 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs bola: +0.215 (p 0.22)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.401 (p 0.092)

### v3pool / ev16: failed checks

* scenario norway_3g:tram per-session vs bola: won 46/107, median -0.016
* secondary, significantly worse: switches vs dashjs_throughput: +4.446 (p 4.4e-34)
* secondary, significantly worse: switches vs bola: +0.952 (p 0.016)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.865 (p 1.3e-05)
* secondary, significantly worse: switches vs hlsjs: +7.792 (p 8.1e-41)
* secondary, significantly worse: switches vs festive: +6.519 (p 7.7e-44)
* secondary, significantly worse: switches vs robustmpc: +3.810 (p 2.4e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.148 (p 1.4e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.265 (p 1.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.335 (p 8.5e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.152 (p 1.8e-26)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.872 (p 7.8e-30)
* secondary, significantly worse: oscillations vs bola: +0.571 (p 0.027)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.758 (p 0.0066)
* secondary, significantly worse: oscillations vs hlsjs: +4.045 (p 7.1e-39)
* secondary, significantly worse: oscillations vs festive: +3.920 (p 2.5e-38)
* secondary, significantly worse: oscillations vs robustmpc: +3.031 (p 1.2e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.207 (p 9.3e-08)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.165 (p 0.77)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.010 (p 0.73)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.147 (p 1)

### v3pool / cz7_ev8: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:tram per-session vs bola: won 46/107, median -0.006
* secondary, significantly worse: switches vs dashjs_throughput: +4.090 (p 4.7e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.509 (p 0.00018)
* secondary, significantly worse: switches vs hlsjs: +7.436 (p 1.1e-40)
* secondary, significantly worse: switches vs festive: +6.163 (p 2.9e-43)
* secondary, significantly worse: switches vs robustmpc: +3.453 (p 2.7e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.140 (p 1.2e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.257 (p 1.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.327 (p 8.5e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.143 (p 4.8e-26)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.626 (p 1.9e-28)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.512 (p 0.041)
* secondary, significantly worse: oscillations vs hlsjs: +3.799 (p 8.1e-39)
* secondary, significantly worse: oscillations vs festive: +3.675 (p 9.1e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.785 (p 1.2e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.171 (p 2.6e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.228 (p 0.79)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.052 (p 0.29)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.007 (p 0.82)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.021 (p 0.49)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.010 (p 0.76)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.174 (p 0.95)
* secondary, worse mean (n.s.): switches vs bola: +0.595 (p 0.078)
* secondary, worse mean (n.s.): oscillations vs bola: +0.325 (p 0.13)

### v3pool / rb10: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.128
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.018
* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.033
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.006
* scenario norway_3g:car: 0.549 vs best competitor 0.588
* secondary, significantly worse: switches vs dashjs_throughput: +4.796 (p 3.8e-37)
* secondary, significantly worse: switches vs bola: +1.301 (p 0.0018)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.215 (p 4.3e-07)
* secondary, significantly worse: switches vs hlsjs: +8.142 (p 1.3e-41)
* secondary, significantly worse: switches vs festive: +6.869 (p 9.5e-45)
* secondary, significantly worse: switches vs robustmpc: +4.159 (p 8.3e-30)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.167 (p 2.7e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.284 (p 3.8e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.354 (p 5.4e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.171 (p 2.5e-30)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.156 (p 8.3e-34)
* secondary, significantly worse: oscillations vs bola: +0.855 (p 0.0018)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.042 (p 0.00034)
* secondary, significantly worse: oscillations vs hlsjs: +4.329 (p 2.4e-40)
* secondary, significantly worse: oscillations vs festive: +4.204 (p 4.8e-40)
* secondary, significantly worse: oscillations vs robustmpc: +3.315 (p 6.3e-36)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.222 (p 5.7e-08)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.220 (p 0.79)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.063 (p 0.38)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.259 (p 1)
