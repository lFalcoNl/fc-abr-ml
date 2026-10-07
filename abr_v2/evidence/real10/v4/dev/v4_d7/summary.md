# v4 development run v4_d7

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
| ab6_ad5 | 12.334 | 4.783 | 1.131 | 3.709 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| s1_ff15 | 11.991 | 4.739 | 1.182 | 3.688 |
| ab4 | 12.461 | 4.862 | 1.123 | 3.757 |
| ab6 | 12.381 | 4.824 | 1.173 | 3.751 |
| ab8 | 12.191 | 4.820 | **1.193** | 3.748 |
| ad5 | 12.297 | 4.804 | 1.133 | 3.720 |
| ad3 | 12.459 | 4.818 | 1.123 | 3.731 |
| ab8_ad5 | 12.206 | 4.793 | 1.169 | 3.724 |
| ab6_ad5_ev48 | 12.258 | 4.801 | 1.166 | 3.730 |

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
| ab6_ad5 | 14.573 | 14.439 | 11.921 | 11.898 | 0.580 | -1.495 | 6.183 | -1.950 | -5.893 | 0.609 | 11.596 | 12.949 | 7.521 | -0.921 | 14.822 | 9.896 | 7.162 | 9.238 | 4.115 | 2.835 | 1.956 | -0.110 | 3.380 | -5.459 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| s1_ff15 | 14.284 | 14.190 | 11.431 | 11.835 | 0.705 | -1.408 | 6.082 | -1.991 | -5.907 | 0.508 | 11.402 | 12.654 | 6.815 | -0.865 | 14.639 | 9.440 | 6.970 | 8.988 | 4.133 | 2.840 | 2.007 | -0.150 | 3.325 | -4.866 |
| ab4 | 14.594 | 14.439 | 11.873 | 12.279 | 0.591 | -1.491 | 6.611 | -1.922 | -5.855 | 0.668 | 11.790 | 13.014 | 8.711 | -0.921 | 14.822 | 10.151 | 7.572 | 9.423 | 4.102 | 2.761 | 2.007 | -0.225 | 3.482 | -6.190 |
| ab6 | 14.594 | 14.439 | 11.765 | 12.205 | 0.594 | -1.503 | 6.513 | -1.933 | -5.827 | 0.609 | 11.596 | 13.021 | 7.657 | -0.918 | 14.822 | 9.987 | 7.301 | 9.339 | 4.106 | 2.899 | 1.992 | -0.079 | 3.398 | -5.570 |
| ab8 | 14.519 | 14.439 | 11.887 | 11.955 | 0.547 | -1.510 | 6.327 | -2.002 | -5.892 | 0.499 | 11.535 | 12.917 | 7.188 | -0.907 | 14.822 | 9.620 | 7.040 | 9.164 | 4.221 | 2.608 | 2.047 | -0.020 | 3.374 | -5.087 |
| ad5 | 14.573 | 14.439 | 11.941 | 11.909 | 0.581 | -1.494 | 6.190 | -1.944 | -5.945 | 0.668 | 11.657 | 12.824 | 7.521 | -0.919 | 14.822 | 9.822 | 7.345 | 9.305 | 4.128 | 2.671 | 2.001 | -0.068 | 3.391 | -5.475 |
| ad3 | 14.594 | 14.439 | 11.873 | 11.790 | 0.591 | -1.493 | 6.416 | -1.926 | -5.855 | 0.668 | 11.790 | 13.014 | 8.487 | -0.911 | 14.822 | 10.146 | 7.554 | 9.335 | 4.122 | 2.778 | 2.006 | -0.221 | 3.453 | -5.941 |
| ab8_ad5 | 14.519 | 14.439 | 11.764 | 11.892 | 0.530 | -1.508 | 6.145 | -2.006 | -5.893 | 0.499 | 11.535 | 12.917 | 7.208 | -0.911 | 14.822 | 9.652 | 7.035 | 9.110 | 4.196 | 2.670 | 2.038 | -0.040 | 3.360 | -5.086 |
| ab6_ad5_ev48 | 14.468 | 14.337 | 11.844 | 11.645 | 0.736 | -1.407 | 5.935 | -1.935 | -5.890 | 0.645 | 11.524 | 12.874 | 7.150 | -0.867 | 14.822 | 9.805 | 7.201 | 9.084 | 4.228 | 2.859 | 2.060 | 0.515 | 3.328 | -5.267 |

ab6_ad5: above the best competitor in 21/24 scenarios (not in: belgium_4g:train, ireland_4g:train_B, ireland_4g:train_A)
E: above the best competitor in 21/24 scenarios (not in: ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
s1_ff15: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
ab4: above the best competitor in 22/24 scenarios (not in: ireland_4g:train_B, ireland_4g:train_A)
ab6: above the best competitor in 21/24 scenarios (not in: belgium_4g:train, ireland_4g:train_B, ireland_4g:train_A)
ab8: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B)
ad5: above the best competitor in 20/24 scenarios (not in: belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
ad3: above the best competitor in 22/24 scenarios (not in: ireland_4g:train_B, ireland_4g:train_A)
ab8_ad5: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B)
ab6_ad5_ev48: above the best competitor in 22/24 scenarios (not in: belgium_4g:train, ireland_4g:train_B)

## ab6_ad5 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.673 | [+1.524, +1.828] | 748/879 | 2e-81 | 4e-110 | BETTER |
| pooled | bola | +0.849 | [+0.679, +0.999] | 642/879 | 1.5e-23 | 3.1e-62 | BETTER |
| pooled | dashjs_dynamic | +2.153 | [+1.976, +2.324] | 816/879 | 2.5e-97 | 1.3e-126 | BETTER |
| pooled | bba0 | +9.205 | [+8.311, +10.130] | 748/879 | 1.9e-72 | 4e-110 | BETTER |
| pooled | hlsjs | +3.891 | [+3.372, +4.433] | 726/879 | 7.2e-42 | 2.9e-93 | BETTER |
| pooled | festive | +4.698 | [+4.309, +5.073] | 751/879 | 5.6e-97 | 1.7e-106 | BETTER |
| pooled | robustmpc | +0.826 | [+0.660, +0.972] | 720/879 | 6.7e-23 | 1.5e-79 | BETTER |
| easy | dashjs_throughput | +1.409 | [+1.071, +1.752] | 33/37 | 1.8e-09 | 1.9e-09 | BETTER |
| easy | bola | +2.314 | [+1.905, +2.740] | 37/37 | 7.4e-13 | 1.2e-07 | BETTER |
| easy | dashjs_dynamic | +2.794 | [+2.303, +3.280] | 36/37 | 3.2e-13 | 5.3e-11 | BETTER |
| easy | bba0 | +0.831 | [+0.543, +1.137] | 33/37 | 4.1e-06 | 9.5e-06 | BETTER |
| easy | hlsjs | +2.519 | [+1.631, +3.480] | 29/37 | 8e-06 | 8.5e-06 | BETTER |
| easy | festive | +12.095 | [+11.091, +13.042] | 37/37 | 3e-23 | 1.2e-07 | BETTER |
| easy | robustmpc | +1.815 | [+1.484, +2.141] | 36/37 | 1.1e-12 | 3.7e-11 | BETTER |
| medium | dashjs_throughput | +1.694 | [+1.512, +1.895] | 426/507 | 7.6e-52 | 1.3e-62 | BETTER |
| medium | bola | +0.976 | [+0.735, +1.171] | 379/507 | 2.6e-17 | 1.2e-40 | BETTER |
| medium | dashjs_dynamic | +2.293 | [+2.045, +2.527] | 475/507 | 1.2e-59 | 8.9e-76 | BETTER |
| medium | bba0 | +9.567 | [+8.381, +10.807] | 426/507 | 1e-43 | 1.5e-63 | BETTER |
| medium | hlsjs | +3.962 | [+3.298, +4.653] | 412/507 | 8e-27 | 6.2e-52 | BETTER |
| medium | festive | +5.353 | [+4.831, +5.868] | 442/507 | 2.1e-68 | 4.5e-66 | BETTER |
| medium | robustmpc | +0.853 | [+0.627, +1.036] | 410/507 | 4.1e-15 | 3e-46 | BETTER |
| hard | dashjs_throughput | +1.670 | [+1.395, +1.944] | 289/335 | 1.4e-27 | 3.1e-44 | BETTER |
| hard | bola | +0.494 | [+0.237, +0.734] | 226/335 | 0.00015 | 3.4e-16 | BETTER |
| hard | dashjs_dynamic | +1.869 | [+1.587, +2.137] | 305/335 | 4.6e-32 | 3.7e-47 | BETTER |
| hard | bba0 | +9.582 | [+8.155, +11.070] | 289/335 | 2.6e-30 | 5.8e-45 | BETTER |
| hard | hlsjs | +3.935 | [+3.051, +4.946] | 285/335 | 4.1e-15 | 1.4e-39 | BETTER |
| hard | festive | +2.890 | [+2.345, +3.432] | 272/335 | 8.6e-22 | 7.6e-35 | BETTER |
| hard | robustmpc | +0.674 | [+0.393, +0.927] | 274/335 | 2.1e-06 | 8.5e-29 | BETTER |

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
| ab6_ad5 | 3.709 | 2.525 | -1.766 | -11.587 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| s1_ff15 | 3.688 | 2.444 | -1.540 | -11.013 |
| ab4 | 3.757 | 2.489 | -1.798 | -12.120 |
| ab6 | 3.751 | 2.546 | -1.779 | -11.655 |
| ab8 | 3.748 | 2.525 | -1.664 | -11.313 |
| ad5 | 3.720 | 2.497 | -1.766 | -11.616 |
| ad3 | 3.731 | 2.456 | -1.766 | -11.983 |
| ab8_ad5 | 3.724 | 2.525 | -1.676 | -11.264 |
| ab6_ad5_ev48 | 3.730 | 2.601 | -1.586 | -11.219 |

ab6_ad5 CVaR10 minus each competitor's: dashjs_throughput +3.417, bola -0.628, dashjs_dynamic +2.720, bba0 +36.481, hlsjs +12.802, festive +0.657, robustmpc -1.208

## Every benchmark metric, pooled (mean per session; last columns: ab6_ad5 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | ab6_ad5 | E | s1_ff15 | ab4 | ab6 | ab8 | ad5 | ad3 | ab8_ad5 | ab6_ad5_ev48 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 3.709 | 3.785 | 3.688 | 3.757 | 3.751 | 3.748 | 3.720 | 3.731 | 3.724 | 3.730 | +0.826 | 6.8e-80 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 5.152 | 5.497 | 5.033 | 5.364 | 5.246 | 5.144 | 5.192 | 5.307 | 5.107 | 5.107 | +0.863 | 1.1e-101 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -0.482 | -1.189 | -0.219 | -0.914 | -0.593 | -0.310 | -0.556 | -0.847 | -0.295 | -0.273 | +0.717 | 1.8e-49 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 2.056 | 2.073 | 2.055 | 2.062 | 2.059 | 2.059 | 2.058 | 2.061 | 2.057 | 2.039 | +0.107 | 7.4e-47 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 8.596 | 8.862 | 8.543 | 8.710 | 8.632 | 8.588 | 8.628 | 8.691 | 8.576 | 8.559 | +0.832 | 4.5e-89 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.906 | 2.916 | 2.907 | 2.901 | 2.899 | 2.913 | 2.904 | 2.903 | 2.912 | 2.907 | +0.132 | 1.1e-67 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.289 | 6.741 | 6.109 | 6.549 | 6.390 | 6.258 | 6.342 | 6.490 | 6.225 | 6.232 | +1.122 | 1.2e-134 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.585 | 0.641 | 0.558 | 0.617 | 0.597 | 0.576 | 0.591 | 0.612 | 0.573 | 0.573 | +0.108 | 8.8e-134 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 56.3% | 58.6% | 55.4% | 57.3% | 56.6% | 55.9% | 56.5% | 57.2% | 55.8% | 55.9% | +0.060 | 2.7e-57 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 4.371 | 5.499 | 3.961 | 5.062 | 4.591 | 4.178 | 4.493 | 4.929 | 4.122 | 4.099 | +0.835 | 9.2e-07 | worse |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.686 | 0.999 | 0.581 | 0.843 | 0.747 | 0.630 | 0.725 | 0.813 | 0.623 | 0.618 | +0.086 | 0.00036 | worse |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 33.7% | 46.8% | 27.0% | 46.8% | 38.5% | 30.0% | 36.5% | 44.7% | 29.2% | 29.9% | +0.049 | 0.0013 | worse |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.016 | 0.021 | 0.014 | 0.019 | 0.017 | 0.015 | 0.017 | 0.018 | 0.015 | 0.015 | +0.003 | 7.9e-07 | worse |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 5.9e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 10.478 | 10.453 | 10.414 | 10.358 | 10.312 | 10.437 | 10.503 | 10.469 | 10.549 | 11.076 | +3.304 | 7.4e-78 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.607 | 0.615 | 0.582 | 0.594 | 0.595 | 0.600 | 0.609 | 0.604 | 0.610 | 0.618 | +0.245 | 2.5e-106 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.289 | 6.741 | 6.109 | 6.549 | 6.390 | 6.258 | 6.342 | 6.490 | 6.225 | 6.232 | +1.122 | 1.2e-134 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 1.973 | 2.341 | 1.839 | 2.198 | 2.044 | 1.910 | 2.012 | 2.155 | 1.891 | 1.884 | +0.051 | 7.9e-17 | worse |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.607 | 0.615 | 0.582 | 0.594 | 0.595 | 0.600 | 0.609 | 0.604 | 0.610 | 0.618 | +0.245 | 2.5e-106 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 3.172 | 3.251 | 3.157 | 3.206 | 3.177 | 3.171 | 3.179 | 3.202 | 3.167 | 3.164 | +0.169 | 3.7e-81 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.322 | 4.197 | 4.362 | 4.243 | 4.294 | 4.345 | 4.305 | 4.258 | 4.349 | 4.347 | -0.028 | 4.3e-06 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.210 | 0.305 | 0.178 | 0.258 | 0.229 | 0.193 | 0.222 | 0.249 | 0.191 | 0.189 | +0.026 | 0.0002 | worse |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 3.763 | 4.324 | 3.498 | 4.288 | 3.912 | 3.627 | 3.845 | 4.222 | 3.573 | 3.608 | +0.033 | 7.1e-25 | worse |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 3.198 | 3.533 | 2.992 | 3.448 | 3.332 | 3.224 | 3.235 | 3.344 | 3.171 | 3.029 | +0.895 | 1.5e-21 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.1% | 13.0% | 13.1% | 13.0% | 13.0% | 13.0% | 13.1% | 13.0% | 13.1% | 13.9% | +0.013 | 8.9e-20 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.756 | 1.849 | 1.639 | 1.841 | 1.839 | 1.772 | 1.755 | 1.791 | 1.726 | 1.689 | +0.365 | 4.8e-85 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.849 | 3.785 | 3.692 | 3.762 | 3.797 | 3.833 | 3.840 | 3.812 | 3.891 | 4.189 | +2.687 | 2.5e-101 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 154.232 | 165.317 | 149.822 | 160.603 | 156.712 | 153.475 | 155.531 | 159.157 | 152.667 | 152.832 | +27.507 | 1.3e-134 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 11.233 | 10.756 | 11.478 | 10.953 | 11.126 | 11.320 | 11.168 | 10.995 | 11.344 | 11.354 | -0.536 | 4.7e-111 | worse |
| decision time ms | 0.022 | 0.026 | 0.029 | 0.021 | 0.023 | 0.027 | 2.172 | 27.088 | 26.807 | 26.707 | 26.963 | 26.827 | 27.046 | 27.158 | 27.070 | 27.124 | 26.785 | +24.917 | 5.6e-144 | worse |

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
| s1_ff15 | 4.655 / 0.247 / 3.15 | 0.856 / 0.198 / 1.34 | 5.041 / 0.233 / 4.84 | 3.967 / 0.293 / 4.49 |
| ab4 | 4.958 / 0.370 / 3.53 | 0.937 / 0.278 / 1.59 | 5.277 / 0.344 / 5.30 | 3.978 / 0.539 / 5.96 |
| ab6 | 4.930 / 0.315 / 3.41 | 0.883 / 0.270 / 1.54 | 5.216 / 0.289 / 5.19 | 3.994 / 0.432 / 5.30 |
| ab8 | 4.761 / 0.301 / 3.43 | 0.860 / 0.238 / 1.47 | 5.129 / 0.244 / 5.13 | 4.029 / 0.322 / 4.70 |
| ad5 | 4.710 / 0.288 / 3.42 | 0.864 / 0.262 / 1.56 | 5.119 / 0.267 / 4.88 | 3.994 / 0.412 / 5.19 |
| ad3 | 4.766 / 0.315 / 3.47 | 0.934 / 0.278 / 1.56 | 5.129 / 0.311 / 5.28 | 3.987 / 0.520 / 5.78 |
| ab6_ad5 | 4.698 / 0.288 / 3.42 | 0.869 / 0.262 / 1.52 | 5.124 / 0.256 / 4.85 | 3.978 / 0.371 / 5.02 |
| ab8_ad5 | 4.660 / 0.288 / 3.42 | 0.859 / 0.238 / 1.47 | 5.097 / 0.244 / 4.85 | 4.011 / 0.312 / 4.66 |
| ab6_ad5_ev48 | 4.627 / 0.233 / 3.27 | 0.890 / 0.198 / 1.27 | 4.989 / 0.233 / 4.98 | 4.033 / 0.339 / 4.67 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 21/24 | 3 | 30 | 1 |
| s1_ff15 | 3.688 | 11.991 | 4.739 | 1.182 | 21/24 | 8 | 17 | 5 |
| ab4 | 3.757 | 12.461 | 4.862 | 1.123 | 22/24 | 2 | 29 | 2 |
| ab6 | 3.751 | 12.381 | 4.824 | 1.173 | 21/24 | 6 | 26 | 2 |
| ab8 | 3.748 | 12.191 | 4.820 | 1.193 | 20/24 | 8 | 19 | 5 |
| ad5 | 3.720 | 12.297 | 4.804 | 1.133 | 20/24 | 8 | 25 | 2 |
| ad3 | 3.731 | 12.459 | 4.818 | 1.123 | 22/24 | 4 | 28 | 2 |
| ab6_ad5 | 3.709 | 12.334 | 4.783 | 1.131 | 21/24 | 7 | 23 | 5 |
| ab8_ad5 | 3.724 | 12.206 | 4.793 | 1.169 | 20/24 | 9 | 20 | 4 |
| ab6_ad5_ev48 | 3.730 | 12.258 | 4.801 | 1.166 | 22/24 | 8 | 19 | 6 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | s1_ff15 | ab4 | ab6 | ab8 | ad5 | ad3 | ab6_ad5 | ab8_ad5 | ab6_ad5_ev48 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 5.499 | 3.961 | 5.062 | 4.591 | 4.178 | 4.493 | 4.929 | 4.371 | 4.122 | 4.099 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.999 | 0.581 | 0.843 | 0.747 | 0.630 | 0.725 | 0.813 | 0.686 | 0.623 | 0.618 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.468 | 0.270 | 0.468 | 0.385 | 0.300 | 0.365 | 0.447 | 0.337 | 0.292 | 0.299 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.324 | 3.498 | 4.288 | 3.912 | 3.627 | 3.845 | 4.222 | 3.763 | 3.573 | 3.608 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 10.453 | 10.414 | 10.358 | 10.312 | 10.437 | 10.503 | 10.469 | 10.478 | 10.549 | 11.076 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.615 | 0.582 | 0.594 | 0.595 | 0.600 | 0.609 | 0.604 | 0.607 | 0.610 | 0.618 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.785 | 3.692 | 3.762 | 3.797 | 3.833 | 3.840 | 3.812 | 3.849 | 3.891 | 4.189 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.741 | 6.109 | 6.549 | 6.390 | 6.258 | 6.342 | 6.490 | 6.289 | 6.225 | 6.232 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.916 | 2.907 | 2.901 | 2.899 | 2.913 | 2.904 | 2.903 | 2.906 | 2.912 | 2.907 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -1.189 | -0.219 | -0.914 | -0.593 | -0.310 | -0.556 | -0.847 | -0.482 | -0.295 | -0.273 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 2.073 | 2.055 | 2.062 | 2.059 | 2.059 | 2.058 | 2.061 | 2.056 | 2.057 | 2.039 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 3.170 | 3.106 | 3.163 | 3.156 | 3.148 | 3.111 | 3.127 | 3.102 | 3.114 | 3.112 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 1.940 | 1.943 | 1.975 | 1.966 | 1.947 | 1.892 | 1.919 | 1.888 | 1.895 | 1.876 |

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

### all / s1_ff15: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.815 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.044 (p 0.0025)
* secondary, significantly worse: longest stall s vs bola: +0.393 (p 0.0015)
* secondary, significantly worse: longest stall s vs festive: +0.562 (p 0.0052)
* secondary, significantly worse: switches vs dashjs_throughput: +3.548 (p 4.6e-109)
* secondary, significantly worse: switches vs hlsjs: +8.164 (p 3.8e-135)
* secondary, significantly worse: switches vs festive: +6.989 (p 1.2e-139)
* secondary, significantly worse: switches vs robustmpc: +3.240 (p 1.8e-80)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.209 (p 4.6e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.444 (p 5e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.532 (p 7.9e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.220 (p 1.5e-102)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.131 (p 9.6e-79)
* secondary, significantly worse: oscillations vs hlsjs: +3.580 (p 4.6e-126)
* secondary, significantly worse: oscillations vs festive: +3.491 (p 6.8e-126)
* secondary, significantly worse: oscillations vs robustmpc: +2.530 (p 5.4e-97)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.192 (p 1.4e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.652 (p 1e-52)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.258 (p 0.74)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.154 (p 0.73)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.425 (p 0.3)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.125 (p 0.19)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.31)

### all / ab4: failed checks

* scenario ireland_4g:train_B: -0.225 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.190 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.358 (p 1.5e-21)
* secondary, significantly worse: rebuffer s vs festive: +1.255 (p 1.9e-14)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.525 (p 8e-24)
* secondary, significantly worse: stall events vs bola: +0.177 (p 3.9e-13)
* secondary, significantly worse: stall events vs festive: +0.104 (p 4.2e-07)
* secondary, significantly worse: stall events vs robustmpc: +0.243 (p 6.1e-20)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.056 (p 0.00015)
* secondary, significantly worse: sessions with a stall vs bola: +0.188 (p 3.1e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.148 (p 1.3e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.083 (p 2.2e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.242 (p 1e-36)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.180 (p 7.5e-24)
* secondary, significantly worse: longest stall s vs bola: +1.183 (p 2.8e-24)
* secondary, significantly worse: longest stall s vs festive: +1.352 (p 2.9e-18)
* secondary, significantly worse: longest stall s vs robustmpc: +0.558 (p 4e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.493 (p 2e-91)
* secondary, significantly worse: switches vs hlsjs: +8.108 (p 1.1e-129)
* secondary, significantly worse: switches vs festive: +6.933 (p 2.6e-137)
* secondary, significantly worse: switches vs robustmpc: +3.184 (p 4e-67)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.221 (p 2.7e-100)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.456 (p 4.1e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.544 (p 4e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.232 (p 1.7e-91)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.201 (p 1.5e-77)
* secondary, significantly worse: oscillations vs hlsjs: +3.651 (p 7.6e-121)
* secondary, significantly worse: oscillations vs festive: +3.562 (p 2.8e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.601 (p 5.8e-95)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.213 (p 1.1e-11)
* secondary, significantly worse: QoE mu 50 vs bola: -0.046 (p 8.2e-16)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.069 (p 0.22)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.010 (p 0.55)

### all / ab6: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.052
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* scenario belgium_4g:train: 7.657 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.079 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.570 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.887 (p 9e-10)
* secondary, significantly worse: rebuffer s vs festive: +0.784 (p 2e-06)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.055 (p 1.3e-11)
* secondary, significantly worse: stall events vs bola: +0.082 (p 0.00015)
* secondary, significantly worse: stall events vs festive: +0.008 (p 0.012)
* secondary, significantly worse: stall events vs robustmpc: +0.148 (p 3.5e-09)
* secondary, significantly worse: sessions with a stall vs bola: +0.105 (p 1.3e-11)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.065 (p 3.6e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.159 (p 1.2e-19)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.097 (p 5.2e-09)
* secondary, significantly worse: longest stall s vs bola: +0.806 (p 1.8e-13)
* secondary, significantly worse: longest stall s vs festive: +0.975 (p 4e-10)
* secondary, significantly worse: longest stall s vs robustmpc: +0.181 (p 1.6e-17)
* secondary, significantly worse: switches vs dashjs_throughput: +3.446 (p 4.9e-94)
* secondary, significantly worse: switches vs hlsjs: +8.061 (p 3.9e-130)
* secondary, significantly worse: switches vs festive: +6.886 (p 3e-137)
* secondary, significantly worse: switches vs robustmpc: +3.138 (p 7.8e-69)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.222 (p 8.7e-103)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.457 (p 4.6e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.545 (p 6e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.233 (p 2.1e-94)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.237 (p 1e-78)
* secondary, significantly worse: oscillations vs hlsjs: +3.686 (p 7.8e-123)
* secondary, significantly worse: oscillations vs festive: +3.597 (p 2.1e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.636 (p 2.7e-98)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.371 (p 9.4e-23)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.023 (p 0.31)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.011 (p 0.24)

### all / ab8: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.116
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.061
* scenario norway_3g:tram per-session vs bola: won 47/107, median -0.016
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.166
* scenario norway_3g:car: 0.499 vs best competitor 0.588
* scenario belgium_4g:train: 7.188 vs best competitor 7.680
* scenario ireland_4g:bus_A: 2.608 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.020 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.475 (p 0.0067)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.642 (p 0.002)
* secondary, significantly worse: sessions with a stall vs festive: +0.075 (p 9.5e-07)
* secondary, significantly worse: longest stall s vs bola: +0.522 (p 6.5e-06)
* secondary, significantly worse: longest stall s vs festive: +0.691 (p 0.00011)
* secondary, significantly worse: switches vs dashjs_throughput: +3.571 (p 1.5e-102)
* secondary, significantly worse: switches vs hlsjs: +8.187 (p 9.5e-132)
* secondary, significantly worse: switches vs festive: +7.011 (p 1.6e-138)
* secondary, significantly worse: switches vs robustmpc: +3.263 (p 1.7e-75)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.227 (p 6.2e-111)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.462 (p 7.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.551 (p 8.6e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.238 (p 5.1e-101)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.272 (p 2.6e-82)
* secondary, significantly worse: oscillations vs hlsjs: +3.721 (p 9.9e-125)
* secondary, significantly worse: oscillations vs festive: +3.633 (p 1.1e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.671 (p 1.4e-100)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.043 (p 0.0019)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.503 (p 1.6e-34)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.371 (p 0.14)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.031 (p 0.18)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.020 (p 0.11)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.013 (p 0.41)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.148 (p 0.14)

### all / ad5: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.116
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.065
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* scenario belgium_4g:train: 7.521 vs best competitor 7.680
* scenario ireland_4g:bus_A: 2.671 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.068 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.475 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.790 (p 2e-08)
* secondary, significantly worse: rebuffer s vs festive: +0.686 (p 2.6e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.957 (p 6.5e-10)
* secondary, significantly worse: stall events vs bola: +0.059 (p 0.0047)
* secondary, significantly worse: stall events vs robustmpc: +0.125 (p 6.7e-07)
* secondary, significantly worse: sessions with a stall vs bola: +0.085 (p 8.4e-09)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.046 (p 0.0024)
* secondary, significantly worse: sessions with a stall vs festive: +0.140 (p 1.3e-16)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.077 (p 1.1e-06)
* secondary, significantly worse: longest stall s vs bola: +0.740 (p 1.7e-12)
* secondary, significantly worse: longest stall s vs festive: +0.909 (p 1e-09)
* secondary, significantly worse: longest stall s vs robustmpc: +0.115 (p 2e-18)
* secondary, significantly worse: switches vs dashjs_throughput: +3.637 (p 4e-106)
* secondary, significantly worse: switches vs hlsjs: +8.253 (p 1.2e-132)
* secondary, significantly worse: switches vs festive: +7.077 (p 4.6e-139)
* secondary, significantly worse: switches vs robustmpc: +3.329 (p 3.1e-78)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.236 (p 7.5e-113)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.471 (p 8.7e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.560 (p 8.6e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.247 (p 3.3e-106)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.279 (p 2e-83)
* secondary, significantly worse: oscillations vs hlsjs: +3.728 (p 5.8e-124)
* secondary, significantly worse: oscillations vs festive: +3.639 (p 7.6e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.678 (p 3.4e-100)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.419 (p 8.1e-28)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.214 (p 0.072)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.007 (p 0.45)

### all / ad3: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.112
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario ireland_4g:train_B: -0.221 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.941 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.225 (p 2.2e-18)
* secondary, significantly worse: rebuffer s vs festive: +1.121 (p 1.8e-12)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.392 (p 4.4e-21)
* secondary, significantly worse: stall events vs bola: +0.148 (p 2.9e-10)
* secondary, significantly worse: stall events vs festive: +0.074 (p 2e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.214 (p 1.4e-16)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.035 (p 0.018)
* secondary, significantly worse: sessions with a stall vs bola: +0.167 (p 4.7e-23)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.127 (p 1.4e-14)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.063 (p 0.00031)
* secondary, significantly worse: sessions with a stall vs festive: +0.222 (p 1.4e-32)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.159 (p 5.7e-20)
* secondary, significantly worse: longest stall s vs bola: +1.117 (p 5.9e-22)
* secondary, significantly worse: longest stall s vs festive: +1.286 (p 5e-17)
* secondary, significantly worse: longest stall s vs robustmpc: +0.492 (p 2.5e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +3.603 (p 4.7e-97)
* secondary, significantly worse: switches vs hlsjs: +8.218 (p 2.7e-131)
* secondary, significantly worse: switches vs festive: +7.043 (p 8.6e-139)
* secondary, significantly worse: switches vs robustmpc: +3.295 (p 3.6e-72)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.231 (p 2.7e-103)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.466 (p 6.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.554 (p 4.1e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.242 (p 9.5e-98)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.251 (p 1.3e-80)
* secondary, significantly worse: oscillations vs hlsjs: +3.701 (p 9.5e-123)
* secondary, significantly worse: oscillations vs festive: +3.612 (p 5.3e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.651 (p 2.3e-97)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.272 (p 3e-16)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.180 (p 0.11)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.007 (p 0.61)

### all / ab6_ad5: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.116
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.065
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.020
* scenario belgium_4g:train: 7.521 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.110 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.459 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.668 (p 1.8e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.564 (p 0.0018)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.835 (p 9.7e-07)
* secondary, significantly worse: stall events vs robustmpc: +0.086 (p 0.00039)
* secondary, significantly worse: sessions with a stall vs bola: +0.057 (p 4.2e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.111 (p 5.9e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.049 (p 0.0014)
* secondary, significantly worse: longest stall s vs bola: +0.658 (p 1.3e-09)
* secondary, significantly worse: longest stall s vs festive: +0.827 (p 1.1e-07)
* secondary, significantly worse: longest stall s vs robustmpc: +0.033 (p 7.2e-25)
* secondary, significantly worse: switches vs dashjs_throughput: +3.612 (p 4.9e-105)
* secondary, significantly worse: switches vs hlsjs: +8.228 (p 9e-133)
* secondary, significantly worse: switches vs festive: +7.052 (p 4.5e-139)
* secondary, significantly worse: switches vs robustmpc: +3.304 (p 9.6e-78)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.234 (p 5.8e-112)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.469 (p 9e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.558 (p 8.6e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.245 (p 2.6e-106)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.288 (p 2.9e-83)
* secondary, significantly worse: oscillations vs hlsjs: +3.737 (p 3.4e-125)
* secondary, significantly worse: oscillations vs festive: +3.648 (p 3.4e-125)
* secondary, significantly worse: oscillations vs robustmpc: +2.687 (p 2.8e-101)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.472 (p 7.8e-33)
* secondary, worse mean (n.s.): stall events vs bola: +0.020 (p 0.2)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.017 (p 0.24)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.189 (p 0.1)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.012 (p 0.37)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.37)

### all / ab8_ad5: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.116
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.061
* scenario norway_3g:tram per-session vs bola: won 45/107, median -0.020
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.149
* scenario norway_3g:car: 0.499 vs best competitor 0.588
* scenario belgium_4g:train: 7.208 vs best competitor 7.680
* scenario ireland_4g:bus_A: 2.670 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.040 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.419 (p 0.025)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.586 (p 0.0061)
* secondary, significantly worse: sessions with a stall vs festive: +0.067 (p 8e-06)
* secondary, significantly worse: longest stall s vs bola: +0.468 (p 3.6e-05)
* secondary, significantly worse: longest stall s vs festive: +0.637 (p 0.00028)
* secondary, significantly worse: switches vs dashjs_throughput: +3.684 (p 3e-108)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.261 (p 0.047)
* secondary, significantly worse: switches vs hlsjs: +8.299 (p 3.1e-133)
* secondary, significantly worse: switches vs festive: +7.124 (p 2.7e-139)
* secondary, significantly worse: switches vs robustmpc: +3.375 (p 1.8e-81)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.236 (p 1.2e-115)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.472 (p 1.3e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.560 (p 1.3e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.248 (p 8.9e-109)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.330 (p 9.9e-86)
* secondary, significantly worse: oscillations vs hlsjs: +3.779 (p 9.3e-127)
* secondary, significantly worse: oscillations vs festive: +3.691 (p 4.2e-127)
* secondary, significantly worse: oscillations vs robustmpc: +2.729 (p 4.5e-103)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.076 (p 5e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.536 (p 4.6e-39)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.315 (p 0.26)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.024 (p 0.34)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.013 (p 0.32)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.005 (p 0.77)

### all / ab6_ad5_ev48: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.128
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.069
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.093
* scenario norway_3g:tram per-session vs bola: won 43/107, median -0.029
* scenario belgium_4g:train: 7.150 vs best competitor 7.680
* scenario ireland_4g:train_B: 0.515 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.563 (p 0.024)
* secondary, significantly worse: sessions with a stall vs festive: +0.074 (p 2e-06)
* secondary, significantly worse: longest stall s vs bola: +0.502 (p 7.1e-05)
* secondary, significantly worse: longest stall s vs festive: +0.671 (p 0.00014)
* secondary, significantly worse: switches vs dashjs_throughput: +4.210 (p 8.2e-113)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.787 (p 3.7e-05)
* secondary, significantly worse: switches vs hlsjs: +8.826 (p 5.2e-134)
* secondary, significantly worse: switches vs festive: +7.651 (p 1.8e-141)
* secondary, significantly worse: switches vs robustmpc: +3.902 (p 5.2e-93)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.245 (p 1.4e-113)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.480 (p 4.3e-134)
* secondary, significantly worse: smoothness penalty vs festive: +0.568 (p 5.3e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.256 (p 7.8e-110)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.628 (p 6.1e-91)
* secondary, significantly worse: oscillations vs hlsjs: +4.077 (p 3.1e-127)
* secondary, significantly worse: oscillations vs festive: +3.989 (p 2.8e-127)
* secondary, significantly worse: oscillations vs robustmpc: +3.027 (p 2.1e-106)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.069 (p 0.00014)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.529 (p 2.6e-39)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.396 (p 0.063)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.292 (p 0.2)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.018 (p 0.34)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.019 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.011 (p 0.44)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.42)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 31 | 2 |
| s1_ff15 | 3.967 | 11.040 | 5.366 | 1.330 | 9/10 | 4 | 19 | 5 |
| ab4 | 3.978 | 11.588 | 5.466 | 1.163 | 8/10 | 3 | 31 | 3 |
| ab6 | 3.994 | 11.475 | 5.440 | 1.248 | 8/10 | 2 | 29 | 2 |
| ab8 | 4.029 | 11.221 | 5.473 | 1.317 | 8/10 | 3 | 24 | 2 |
| ad5 | 3.994 | 11.360 | 5.450 | 1.249 | 7/10 | 3 | 29 | 2 |
| ad3 | 3.987 | 11.585 | 5.460 | 1.193 | 8/10 | 3 | 31 | 2 |
| ab6_ad5 | 3.978 | 11.412 | 5.418 | 1.245 | 8/10 | 2 | 28 | 1 |
| ab8_ad5 | 4.011 | 11.243 | 5.443 | 1.311 | 8/10 | 3 | 23 | 3 |
| ab6_ad5_ev48 | 4.033 | 11.349 | 5.466 | 1.324 | 9/10 | 1 | 26 | 4 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | s1_ff15 | ab4 | ab6 | ab8 | ad5 | ad3 | ab6_ad5 | ab8_ad5 | ab6_ad5_ev48 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 6.564 | 4.487 | 5.957 | 5.297 | 4.704 | 5.195 | 5.776 | 5.023 | 4.664 | 4.672 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.120 | 0.592 | 0.903 | 0.785 | 0.637 | 0.766 | 0.878 | 0.714 | 0.627 | 0.651 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.539 | 0.293 | 0.539 | 0.432 | 0.322 | 0.412 | 0.520 | 0.371 | 0.312 | 0.339 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 4.745 | 3.592 | 4.715 | 4.166 | 3.714 | 4.080 | 4.587 | 3.958 | 3.679 | 3.715 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 11.041 | 11.003 | 10.927 | 10.883 | 11.102 | 11.034 | 10.946 | 11.002 | 11.156 | 11.447 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.741 | 0.686 | 0.713 | 0.712 | 0.714 | 0.718 | 0.712 | 0.714 | 0.718 | 0.723 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.839 | 3.780 | 3.834 | 3.895 | 3.936 | 3.883 | 3.832 | 3.900 | 3.956 | 4.102 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 7.382 | 6.614 | 7.133 | 6.932 | 6.775 | 6.904 | 7.081 | 6.828 | 6.748 | 6.778 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 3.042 | 3.042 | 3.026 | 3.026 | 3.046 | 3.033 | 3.026 | 3.036 | 3.047 | 3.036 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -1.607 | -0.200 | -1.209 | -0.736 | -0.289 | -0.664 | -1.075 | -0.562 | -0.279 | -0.262 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 2.282 | 2.281 | 2.271 | 2.272 | 2.282 | 2.276 | 2.273 | 2.274 | 2.281 | 2.267 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 3.260 | 3.282 | 3.265 | 3.281 | 3.315 | 3.277 | 3.276 | 3.263 | 3.292 | 3.311 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 1.777 | 1.911 | 1.839 | 1.856 | 1.886 | 1.841 | 1.852 | 1.835 | 1.856 | 1.865 |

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

### irish4g / s1_ff15: failed checks

* mean easy vs bba0: tie (+0.411, p 0.061)
* per-session easy vs bba0: won 19/26, median +0.301, p 0.066
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.595 (p 0.0055)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.675 (p 0.0055)
* secondary, significantly worse: sessions with a stall vs festive: +0.098 (p 6.9e-08)
* secondary, significantly worse: longest stall s vs bola: +0.662 (p 1.9e-05)
* secondary, significantly worse: longest stall s vs festive: +0.818 (p 8.3e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.488 (p 2.2e-73)
* secondary, significantly worse: switches vs hlsjs: +8.725 (p 3.6e-92)
* secondary, significantly worse: switches vs festive: +7.598 (p 1.3e-94)
* secondary, significantly worse: switches vs robustmpc: +3.341 (p 3.3e-56)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.240 (p 2.9e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.533 (p 1.5e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.631 (p 5.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.255 (p 1.8e-74)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.076 (p 8.8e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.661 (p 1.8e-86)
* secondary, significantly worse: oscillations vs festive: +3.590 (p 2.4e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.593 (p 9e-68)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.213 (p 2.6e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.735 (p 1.9e-35)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.497 (p 0.074)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.025 (p 0.42)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.024 (p 0.11)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.010 (p 0.57)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.068)

### irish4g / ab4: failed checks

* mean hard vs bola: tie (+0.305, p 0.1)
* scenario ireland_4g:train_B: -0.225 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.190 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.065 (p 1.3e-26)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.153 (p 0.00064)
* secondary, significantly worse: rebuffer s vs festive: +1.968 (p 2.4e-21)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.145 (p 1.3e-28)
* secondary, significantly worse: stall events vs bola: +0.280 (p 2.2e-19)
* secondary, significantly worse: stall events vs festive: +0.231 (p 2.6e-13)
* secondary, significantly worse: stall events vs robustmpc: +0.337 (p 5.5e-24)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.088 (p 2e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.269 (p 2.9e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.214 (p 2.2e-22)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.147 (p 3.7e-12)
* secondary, significantly worse: sessions with a stall vs festive: +0.344 (p 4.4e-42)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.256 (p 2.3e-28)
* secondary, significantly worse: longest stall s vs bola: +1.785 (p 7.5e-27)
* secondary, significantly worse: longest stall s vs festive: +1.941 (p 2.2e-23)
* secondary, significantly worse: switches vs dashjs_throughput: +3.412 (p 2.9e-62)
* secondary, significantly worse: switches vs hlsjs: +8.649 (p 9.2e-90)
* secondary, significantly worse: switches vs festive: +7.522 (p 1.1e-94)
* secondary, significantly worse: switches vs robustmpc: +3.264 (p 5.7e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.268 (p 7.4e-71)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.561 (p 1.2e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.658 (p 2.2e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.282 (p 9e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.131 (p 1.3e-51)
* secondary, significantly worse: oscillations vs hlsjs: +3.715 (p 2.6e-83)
* secondary, significantly worse: oscillations vs festive: +3.644 (p 5.4e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.647 (p 1.1e-65)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.216 (p 1.8e-06)
* secondary, significantly worse: QoE mu 50 vs bola: -0.586 (p 3.3e-05)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.200 (p 8.2e-12)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.028 (p 0.011)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +1.034 (p 0.49)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.025 (p 0.064)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.014 (p 0.27)

### irish4g / ab6: failed checks

* scenario ireland_4g:train_B: -0.079 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.570 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.405 (p 2.3e-14)
* secondary, significantly worse: rebuffer s vs festive: +1.308 (p 3.6e-11)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.485 (p 1.3e-15)
* secondary, significantly worse: stall events vs bola: +0.161 (p 6.5e-09)
* secondary, significantly worse: stall events vs festive: +0.112 (p 1.1e-06)
* secondary, significantly worse: stall events vs robustmpc: +0.219 (p 3.5e-12)
* secondary, significantly worse: sessions with a stall vs bola: +0.163 (p 1.2e-15)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.107 (p 1.3e-07)
* secondary, significantly worse: sessions with a stall vs festive: +0.237 (p 5.7e-25)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.149 (p 1.3e-12)
* secondary, significantly worse: longest stall s vs bola: +1.237 (p 1.1e-15)
* secondary, significantly worse: longest stall s vs festive: +1.392 (p 7e-14)
* secondary, significantly worse: longest stall s vs robustmpc: +0.486 (p 6.5e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +3.368 (p 5.7e-64)
* secondary, significantly worse: switches vs hlsjs: +8.605 (p 7.6e-90)
* secondary, significantly worse: switches vs festive: +7.478 (p 1.1e-94)
* secondary, significantly worse: switches vs robustmpc: +3.220 (p 1.7e-48)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.267 (p 1.3e-72)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.560 (p 1.4e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.658 (p 2.3e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.282 (p 1.5e-71)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.192 (p 7.8e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.776 (p 2.6e-85)
* secondary, significantly worse: oscillations vs festive: +3.705 (p 3.9e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.708 (p 1.6e-69)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.417 (p 8.6e-15)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.026 (p 0.0082)
* secondary, significantly worse: QoE mu 50 vs bola: -0.113 (p 1.3e-12)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.011 (p 0.017)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.041 (p 0.056)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.014 (p 0.092)

### irish4g / ab8: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.166
* scenario ireland_4g:bus_A: 2.608 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.020 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.812 (p 1.5e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.714 (p 0.0014)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.891 (p 2.8e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.071 (p 0.016)
* secondary, significantly worse: sessions with a stall vs bola: +0.053 (p 0.0009)
* secondary, significantly worse: sessions with a stall vs festive: +0.127 (p 2.6e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.039 (p 0.029)
* secondary, significantly worse: longest stall s vs bola: +0.785 (p 4.7e-07)
* secondary, significantly worse: longest stall s vs festive: +0.941 (p 1.8e-06)
* secondary, significantly worse: longest stall s vs robustmpc: +0.034 (p 2.2e-19)
* secondary, significantly worse: switches vs dashjs_throughput: +3.586 (p 2e-70)
* secondary, significantly worse: switches vs hlsjs: +8.824 (p 2.1e-90)
* secondary, significantly worse: switches vs festive: +7.697 (p 5.9e-95)
* secondary, significantly worse: switches vs robustmpc: +3.439 (p 4.5e-55)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.269 (p 7.9e-77)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.562 (p 1.5e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.659 (p 2.8e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.284 (p 2.4e-75)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.232 (p 3.1e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.817 (p 2.6e-86)
* secondary, significantly worse: oscillations vs festive: +3.746 (p 2.1e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.749 (p 9e-71)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.052 (p 0.014)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.574 (p 2.7e-23)
* secondary, worse mean (n.s.): stall events vs bola: +0.014 (p 0.21)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.24)

### irish4g / ad5: failed checks

* scenario ireland_4g:bus_A: 2.671 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.068 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.475 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.302 (p 4.5e-13)
* secondary, significantly worse: rebuffer s vs festive: +1.205 (p 7.7e-10)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.382 (p 3.2e-13)
* secondary, significantly worse: stall events vs bola: +0.142 (p 1.4e-07)
* secondary, significantly worse: stall events vs festive: +0.093 (p 6.1e-06)
* secondary, significantly worse: stall events vs robustmpc: +0.200 (p 9.7e-11)
* secondary, significantly worse: sessions with a stall vs bola: +0.142 (p 2.5e-13)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.086 (p 6.9e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.217 (p 5e-23)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.129 (p 6.8e-11)
* secondary, significantly worse: longest stall s vs bola: +1.150 (p 9.3e-15)
* secondary, significantly worse: longest stall s vs festive: +1.306 (p 7.8e-13)
* secondary, significantly worse: longest stall s vs robustmpc: +0.399 (p 1.2e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +3.519 (p 2e-71)
* secondary, significantly worse: switches vs hlsjs: +8.756 (p 1e-90)
* secondary, significantly worse: switches vs festive: +7.629 (p 4.7e-95)
* secondary, significantly worse: switches vs robustmpc: +3.371 (p 7.5e-54)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.272 (p 1.2e-77)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.565 (p 1.5e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.663 (p 2.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.287 (p 2.6e-75)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.180 (p 2.3e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.764 (p 2.7e-84)
* secondary, significantly worse: oscillations vs festive: +3.693 (p 2.3e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.697 (p 1e-68)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.445 (p 4.1e-16)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.018 (p 0.047)
* secondary, significantly worse: QoE mu 50 vs bola: -0.041 (p 3.2e-12)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.026 (p 0.011)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.020 (p 0.35)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.007 (p 0.48)

### irish4g / ad3: failed checks

* mean hard vs bola: tie (+0.336, p 0.079)
* scenario ireland_4g:train_B: -0.221 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.941 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.884 (p 7.6e-24)
* secondary, significantly worse: rebuffer s vs festive: +1.786 (p 3e-19)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.963 (p 4.9e-26)
* secondary, significantly worse: stall events vs bola: +0.254 (p 3.8e-17)
* secondary, significantly worse: stall events vs festive: +0.205 (p 9.2e-12)
* secondary, significantly worse: stall events vs robustmpc: +0.312 (p 1e-21)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.069 (p 0.00022)
* secondary, significantly worse: sessions with a stall vs bola: +0.251 (p 5.3e-28)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.195 (p 5.2e-19)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.129 (p 9.2e-10)
* secondary, significantly worse: sessions with a stall vs festive: +0.325 (p 2.3e-39)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.237 (p 4.9e-26)
* secondary, significantly worse: longest stall s vs bola: +1.657 (p 1.4e-24)
* secondary, significantly worse: longest stall s vs festive: +1.813 (p 1.3e-21)
* secondary, significantly worse: switches vs dashjs_throughput: +3.431 (p 6.5e-63)
* secondary, significantly worse: switches vs hlsjs: +8.668 (p 8.2e-90)
* secondary, significantly worse: switches vs festive: +7.541 (p 7.9e-95)
* secondary, significantly worse: switches vs robustmpc: +3.283 (p 1.3e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.266 (p 3.2e-70)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.559 (p 1.2e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.657 (p 2.3e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.281 (p 7.6e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.129 (p 1.5e-51)
* secondary, significantly worse: oscillations vs hlsjs: +3.714 (p 3.7e-83)
* secondary, significantly worse: oscillations vs festive: +3.642 (p 1.1e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.646 (p 8e-66)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.268 (p 2.9e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.025 (p 0.046)
* secondary, significantly worse: QoE mu 50 vs bola: -0.452 (p 6.2e-06)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.065 (p 2e-13)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.015 (p 0.009)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +0.906 (p 0.19)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.014 (p 0.2)

### irish4g / ab6_ad5: failed checks

* scenario ireland_4g:train_B: -0.110 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.459 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.131 (p 2e-09)
* secondary, significantly worse: rebuffer s vs festive: +1.034 (p 5e-07)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.211 (p 2.1e-09)
* secondary, significantly worse: stall events vs bola: +0.090 (p 0.00028)
* secondary, significantly worse: stall events vs festive: +0.041 (p 0.0014)
* secondary, significantly worse: stall events vs robustmpc: +0.147 (p 8.3e-07)
* secondary, significantly worse: sessions with a stall vs bola: +0.102 (p 1.3e-08)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.046 (p 0.012)
* secondary, significantly worse: sessions with a stall vs festive: +0.176 (p 1.9e-17)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.088 (p 2.4e-06)
* secondary, significantly worse: longest stall s vs bola: +1.028 (p 1.3e-11)
* secondary, significantly worse: longest stall s vs festive: +1.184 (p 2.7e-10)
* secondary, significantly worse: longest stall s vs robustmpc: +0.277 (p 1.6e-12)
* secondary, significantly worse: switches vs dashjs_throughput: +3.486 (p 2.5e-70)
* secondary, significantly worse: switches vs hlsjs: +8.724 (p 9.1e-91)
* secondary, significantly worse: switches vs festive: +7.597 (p 6.2e-95)
* secondary, significantly worse: switches vs robustmpc: +3.339 (p 3.3e-53)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.269 (p 5.7e-77)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.562 (p 1.5e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.659 (p 2.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.284 (p 3e-75)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.197 (p 3.2e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.781 (p 1.3e-85)
* secondary, significantly worse: oscillations vs festive: +3.710 (p 8.5e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.714 (p 5.5e-70)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.521 (p 9.6e-21)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.015 (p 0.029)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.032 (p 0.019)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.004 (p 0.5)

### irish4g / ab8_ad5: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.149
* scenario ireland_4g:bus_A: 2.670 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.040 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.771 (p 4.9e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.674 (p 0.0037)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.851 (p 0.00013)
* secondary, significantly worse: stall events vs robustmpc: +0.061 (p 0.04)
* secondary, significantly worse: sessions with a stall vs bola: +0.042 (p 0.0056)
* secondary, significantly worse: sessions with a stall vs festive: +0.117 (p 3.4e-10)
* secondary, significantly worse: longest stall s vs bola: +0.749 (p 1.4e-06)
* secondary, significantly worse: longest stall s vs festive: +0.905 (p 5.5e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.641 (p 6.5e-73)
* secondary, significantly worse: switches vs hlsjs: +8.878 (p 4.6e-91)
* secondary, significantly worse: switches vs festive: +7.751 (p 5.8e-95)
* secondary, significantly worse: switches vs robustmpc: +3.493 (p 1.4e-57)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.273 (p 3.5e-79)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.566 (p 5.1e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.664 (p 3e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.288 (p 2.4e-77)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.253 (p 5.4e-56)
* secondary, significantly worse: oscillations vs hlsjs: +3.837 (p 9.6e-87)
* secondary, significantly worse: oscillations vs festive: +3.766 (p 2.8e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.769 (p 3.1e-71)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.080 (p 0.00043)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.601 (p 1.3e-25)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.012 (p 0.0087)
* secondary, worse mean (n.s.): stall events vs bola: +0.003 (p 0.39)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.029 (p 0.1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.21)

### irish4g / ab6_ad5_ev48: failed checks

* scenario ireland_4g:train_B: 0.515 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.780 (p 1.9e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.682 (p 0.00024)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.859 (p 1.9e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.085 (p 0.0025)
* secondary, significantly worse: sessions with a stall vs bola: +0.069 (p 4.6e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.144 (p 2.5e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.056 (p 0.0013)
* secondary, significantly worse: longest stall s vs bola: +0.785 (p 5.9e-07)
* secondary, significantly worse: longest stall s vs festive: +0.941 (p 4.6e-07)
* secondary, significantly worse: longest stall s vs robustmpc: +0.034 (p 2.5e-18)
* secondary, significantly worse: switches vs dashjs_throughput: +3.932 (p 3.8e-74)
* secondary, significantly worse: switches vs hlsjs: +9.169 (p 2.2e-91)
* secondary, significantly worse: switches vs festive: +8.042 (p 4.3e-96)
* secondary, significantly worse: switches vs robustmpc: +3.785 (p 2.6e-60)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.277 (p 3.8e-78)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.571 (p 4.1e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.668 (p 3.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.292 (p 8.6e-77)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.398 (p 9.6e-59)
* secondary, significantly worse: oscillations vs hlsjs: +3.983 (p 8.1e-87)
* secondary, significantly worse: oscillations vs festive: +3.912 (p 2.8e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.915 (p 2e-71)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.050 (p 0.03)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.571 (p 1.4e-23)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.015 (p 0.031)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.003 (p 0.028)
* secondary, worse mean (n.s.): stall events vs bola: +0.027 (p 0.11)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.45)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.097 (p 0.29)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.004 (p 0.43)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 14/14 | 0 | 14 | 12 |
| s1_ff15 | 3.119 | 14.241 | 3.638 | 0.801 | 12/14 | 7 | 15 | 3 |
| ab4 | 3.304 | 14.523 | 3.800 | 1.021 | 14/14 | 0 | 14 | 10 |
| ab6 | 3.255 | 14.523 | 3.744 | 0.979 | 13/14 | 4 | 14 | 6 |
| ab8 | 3.175 | 14.482 | 3.673 | 0.877 | 12/14 | 5 | 15 | 5 |
| ad5 | 3.161 | 14.512 | 3.669 | 0.836 | 13/14 | 5 | 14 | 6 |
| ad3 | 3.208 | 14.523 | 3.690 | 0.943 | 14/14 | 2 | 14 | 8 |
| ab6_ad5 | 3.161 | 14.512 | 3.670 | 0.838 | 13/14 | 5 | 14 | 6 |
| ab8_ad5 | 3.139 | 14.482 | 3.653 | 0.804 | 12/14 | 6 | 15 | 5 |
| ab6_ad5_ev48 | 3.111 | 14.408 | 3.635 | 0.763 | 13/14 | 7 | 18 | 1 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | s1_ff15 | ab4 | ab6 | ab8 | ad5 | ad3 | ab6_ad5 | ab8_ad5 | ab6_ad5_ev48 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.324 | 2.888 | 3.234 | 3.149 | 3.105 | 3.062 | 3.198 | 3.040 | 3.017 | 2.929 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.751 | 0.561 | 0.720 | 0.671 | 0.616 | 0.640 | 0.682 | 0.630 | 0.616 | 0.550 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.322 | 0.221 | 0.322 | 0.287 | 0.256 | 0.270 | 0.298 | 0.266 | 0.253 | 0.218 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.464 | 3.307 | 3.416 | 3.392 | 3.449 | 3.367 | 3.477 | 3.367 | 3.357 | 3.389 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.253 | 9.211 | 9.197 | 9.145 | 9.080 | 9.419 | 9.495 | 9.408 | 9.311 | 10.318 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.370 | 0.351 | 0.355 | 0.368 | 0.388 | 0.384 | 0.389 | 0.388 | 0.404 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.675 | 3.512 | 3.616 | 3.599 | 3.623 | 3.751 | 3.772 | 3.744 | 3.758 | 4.367 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 5.078 | 5.357 | 5.284 | 5.203 | 5.194 | 5.283 | 5.188 | 5.157 | 5.117 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.657 | 2.631 | 2.644 | 2.641 | 2.642 | 2.640 | 2.652 | 2.640 | 2.636 | 2.643 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.334 | -0.257 | -0.312 | -0.302 | -0.352 | -0.336 | -0.383 | -0.320 | -0.327 | -0.294 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.647 | 1.595 | 1.635 | 1.622 | 1.603 | 1.612 | 1.627 | 1.610 | 1.600 | 1.572 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.987 | 2.748 | 2.954 | 2.900 | 2.807 | 2.772 | 2.824 | 2.773 | 2.751 | 2.706 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.273 | 2.007 | 2.252 | 2.190 | 2.071 | 1.996 | 2.056 | 1.995 | 1.975 | 1.898 |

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

### v3pool / s1_ff15: failed checks

* mean easy vs hlsjs: tie (+1.366, p 0.05)
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.815 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.671 (p 6.2e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.090 (p 0.00054)
* secondary, significantly worse: switches vs hlsjs: +7.017 (p 3.3e-43)
* secondary, significantly worse: switches vs festive: +5.744 (p 5.8e-45)
* secondary, significantly worse: switches vs robustmpc: +3.035 (p 1.2e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.145 (p 2e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.261 (p 7.9e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.331 (p 4.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.148 (p 8.5e-30)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.242 (p 1.6e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.415 (p 6.7e-41)
* secondary, significantly worse: oscillations vs festive: +3.291 (p 7.9e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.401 (p 1.2e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.148 (p 1.3e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.484 (p 2.5e-22)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.039 (p 0.32)
* secondary, worse mean (n.s.): switches vs bola: +0.176 (p 0.36)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.128 (p 0.26)

### v3pool / ab4: failed checks

* none
* secondary, significantly worse: switches vs dashjs_throughput: +3.657 (p 2.1e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.076 (p 0.003)
* secondary, significantly worse: switches vs hlsjs: +7.003 (p 4.7e-40)
* secondary, significantly worse: switches vs festive: +5.730 (p 1.1e-42)
* secondary, significantly worse: switches vs robustmpc: +3.021 (p 1e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.125 (p 1.7e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.242 (p 5.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.312 (p 7.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.128 (p 2.3e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.346 (p 3e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.519 (p 1e-38)
* secondary, significantly worse: oscillations vs festive: +3.394 (p 1.8e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.505 (p 1.4e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.205 (p 2.9e-07)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.261 (p 0.65)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.052 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.42)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.62)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.41)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.148 (p 0.8)
* secondary, worse mean (n.s.): switches vs bola: +0.163 (p 0.37)
* secondary, worse mean (n.s.): oscillations vs bola: +0.045 (p 0.41)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.232 (p 0.2)

### v3pool / ab6: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.052
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* scenario belgium_4g:train: 7.657 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.606 (p 2.3e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.024 (p 0.0031)
* secondary, significantly worse: switches vs hlsjs: +6.952 (p 3e-40)
* secondary, significantly worse: switches vs festive: +5.678 (p 9.2e-43)
* secondary, significantly worse: switches vs robustmpc: +2.969 (p 5.5e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.129 (p 5.7e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.246 (p 6.6e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.316 (p 8.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.133 (p 2.5e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.329 (p 3.3e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.502 (p 1.1e-38)
* secondary, significantly worse: oscillations vs festive: +3.377 (p 1.9e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.488 (p 3.2e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.278 (p 1.6e-10)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.176 (p 0.82)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.003 (p 0.8)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.124 (p 0.61)
* secondary, worse mean (n.s.): switches vs bola: +0.111 (p 0.42)
* secondary, worse mean (n.s.): oscillations vs bola: +0.028 (p 0.42)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.215 (p 0.22)

### v3pool / ab8: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.116
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.061
* scenario norway_3g:tram per-session vs bola: won 47/107, median -0.016
* scenario norway_3g:car: 0.499 vs best competitor 0.588
* scenario belgium_4g:train: 7.188 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.540 (p 2e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.958 (p 0.0048)
* secondary, significantly worse: switches vs hlsjs: +6.886 (p 3.4e-41)
* secondary, significantly worse: switches vs festive: +5.612 (p 1.5e-43)
* secondary, significantly worse: switches vs robustmpc: +2.903 (p 3.5e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.142 (p 1.9e-39)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.259 (p 9.9e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.329 (p 1.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.146 (p 2.7e-27)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.353 (p 1.6e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.526 (p 1.3e-39)
* secondary, significantly worse: oscillations vs festive: +3.401 (p 1.9e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.512 (p 3.6e-31)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.023 (p 0.048)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.359 (p 8.6e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.133 (p 0.47)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.181 (p 0.67)
* secondary, worse mean (n.s.): switches vs bola: +0.045 (p 0.52)
* secondary, worse mean (n.s.): oscillations vs bola: +0.052 (p 0.36)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.239 (p 0.19)

### v3pool / ad5: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.116
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.065
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.002
* scenario belgium_4g:train: 7.521 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.879 (p 5.9e-36)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.298 (p 0.0003)
* secondary, significantly worse: switches vs hlsjs: +7.225 (p 2.9e-42)
* secondary, significantly worse: switches vs festive: +5.952 (p 3.4e-44)
* secondary, significantly worse: switches vs robustmpc: +3.242 (p 7.8e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.162 (p 1.1e-39)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.279 (p 5.1e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.349 (p 8.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.166 (p 6.2e-33)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.481 (p 1.6e-30)
* secondary, significantly worse: oscillations vs hlsjs: +3.654 (p 7.5e-41)
* secondary, significantly worse: oscillations vs festive: +3.529 (p 1.3e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.640 (p 8.5e-33)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.368 (p 3.9e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.089 (p 0.8)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.099 (p 0.76)
* secondary, worse mean (n.s.): switches vs bola: +0.384 (p 0.21)
* secondary, worse mean (n.s.): oscillations vs bola: +0.180 (p 0.23)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.367 (p 0.088)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.032 (p 0.5)

### v3pool / ad3: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.112
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* secondary, significantly worse: switches vs dashjs_throughput: +3.955 (p 2.1e-35)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.374 (p 0.0003)
* secondary, significantly worse: switches vs hlsjs: +7.301 (p 5e-42)
* secondary, significantly worse: switches vs festive: +6.028 (p 1.9e-44)
* secondary, significantly worse: switches vs robustmpc: +3.318 (p 5.5e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.158 (p 1.7e-39)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.275 (p 4.9e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.345 (p 6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.162 (p 7e-32)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.502 (p 1.9e-30)
* secondary, significantly worse: oscillations vs hlsjs: +3.675 (p 1.1e-40)
* secondary, significantly worse: oscillations vs festive: +3.550 (p 1.9e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.661 (p 9.5e-33)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.279 (p 1.2e-11)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.226 (p 0.92)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.014 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.010 (p 0.75)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.014 (p 0.76)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.209 (p 0.96)
* secondary, worse mean (n.s.): switches vs bola: +0.460 (p 0.18)
* secondary, worse mean (n.s.): oscillations vs bola: +0.201 (p 0.23)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.388 (p 0.087)

### v3pool / ab6_ad5: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.116
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.065
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.020
* scenario belgium_4g:train: 7.521 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.869 (p 5.8e-36)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.287 (p 0.00028)
* secondary, significantly worse: switches vs hlsjs: +7.215 (p 2.6e-42)
* secondary, significantly worse: switches vs festive: +5.941 (p 2.7e-44)
* secondary, significantly worse: switches vs robustmpc: +3.232 (p 5.3e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.163 (p 7.8e-40)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.280 (p 5.3e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.350 (p 8.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.166 (p 2.3e-33)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.474 (p 2.1e-30)
* secondary, significantly worse: oscillations vs hlsjs: +3.647 (p 7.4e-41)
* secondary, significantly worse: oscillations vs festive: +3.522 (p 1.3e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.633 (p 1.3e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.374 (p 2.5e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.067 (p 0.68)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.099 (p 0.75)
* secondary, worse mean (n.s.): switches vs bola: +0.374 (p 0.21)
* secondary, worse mean (n.s.): oscillations vs bola: +0.173 (p 0.23)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.360 (p 0.091)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.038 (p 0.26)

### v3pool / ab8_ad5: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.116
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.061
* scenario norway_3g:tram per-session vs bola: won 45/107, median -0.020
* scenario norway_3g:car: 0.499 vs best competitor 0.588
* scenario belgium_4g:train: 7.208 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.772 (p 1.1e-36)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.190 (p 0.00046)
* secondary, significantly worse: switches vs hlsjs: +7.118 (p 2e-42)
* secondary, significantly worse: switches vs festive: +5.844 (p 2.6e-44)
* secondary, significantly worse: switches vs robustmpc: +3.135 (p 2.1e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.162 (p 6.7e-41)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.279 (p 3.2e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.349 (p 1.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.166 (p 2.3e-33)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.488 (p 3.3e-31)
* secondary, significantly worse: oscillations vs hlsjs: +3.661 (p 3.6e-41)
* secondary, significantly worse: oscillations vs festive: +3.536 (p 5.4e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.647 (p 3.6e-33)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.068 (p 0.0019)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.404 (p 8.4e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.044 (p 0.45)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.089 (p 0.67)
* secondary, worse mean (n.s.): switches vs bola: +0.277 (p 0.26)
* secondary, worse mean (n.s.): oscillations vs bola: +0.187 (p 0.2)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.374 (p 0.073)

### v3pool / ab6_ad5_ev48: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.128
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.069
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.093
* scenario norway_3g:tram per-session vs bola: won 43/107, median -0.029
* scenario belgium_4g:train: 7.150 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +4.779 (p 8.5e-40)
* secondary, significantly worse: switches vs bola: +1.284 (p 0.0011)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.197 (p 3.7e-08)
* secondary, significantly worse: switches vs hlsjs: +8.125 (p 4.1e-43)
* secondary, significantly worse: switches vs festive: +6.851 (p 1.1e-45)
* secondary, significantly worse: switches vs robustmpc: +4.142 (p 5.6e-34)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.178 (p 9.9e-40)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.295 (p 3.7e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.365 (p 7.9e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.182 (p 1.8e-35)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.097 (p 2.1e-33)
* secondary, significantly worse: oscillations vs bola: +0.796 (p 0.0045)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.983 (p 0.00083)
* secondary, significantly worse: oscillations vs hlsjs: +4.270 (p 1.5e-41)
* secondary, significantly worse: oscillations vs festive: +4.145 (p 3.4e-41)
* secondary, significantly worse: oscillations vs robustmpc: +3.256 (p 5e-36)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.109 (p 5.6e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.445 (p 6.1e-21)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.121 (p 0.33)
