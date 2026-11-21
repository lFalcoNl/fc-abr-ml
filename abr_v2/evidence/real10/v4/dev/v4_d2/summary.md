# v4 development run v4_d2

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
| co_ev16 | 11.853 | 4.738 | 0.803 | 3.538 |
| E | **12.546** | **4.905** | 1.122 | 3.785 |
| cz0 | 11.502 | 4.483 | 0.925 | 3.423 |
| czm4 | 5.165 | 1.588 | -0.782 | 0.835 |
| ev48 | 12.408 | 4.881 | 1.216 | 3.801 |
| cev48 | 12.411 | 4.884 | 1.203 | 3.798 |
| tr05 | 12.405 | 4.897 | 1.160 | 3.789 |
| tr1 | 12.300 | 4.889 | **1.255** | **3.816** |
| co | 12.179 | 4.881 | 0.870 | 3.660 |
| cz2_ev16 | 12.193 | 4.798 | 0.936 | 3.637 |
| cz0_ev16_tr05 | 11.473 | 4.488 | 0.923 | 3.423 |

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
| co_ev16 | 14.301 | 14.195 | 11.455 | 12.055 | 0.245 | -1.135 | 6.074 | -1.844 | -5.929 | 0.164 | 11.418 | 12.704 | 7.461 | -0.957 | 14.580 | 9.174 | 6.720 | 9.020 | 4.139 | 2.726 | 1.442 | -0.738 | 2.593 | -5.087 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| cz0 | 13.798 | 13.831 | 10.822 | 10.881 | 0.668 | -1.512 | 5.120 | -1.950 | -5.831 | 0.527 | 11.518 | 12.400 | 7.133 | -0.869 | 14.307 | 8.843 | 6.556 | 8.506 | 3.943 | 2.706 | 1.808 | -0.633 | 3.068 | -4.872 |
| czm4 | 6.437 | 6.608 | 4.757 | 5.493 | -0.074 | -1.345 | 1.727 | -2.004 | -5.683 | -0.172 | 6.082 | 5.626 | 2.512 | -1.050 | 8.301 | 2.947 | 2.234 | 3.512 | 1.204 | 1.075 | 0.549 | -2.469 | 0.681 | -6.124 |
| ev48 | 14.468 | 14.337 | 12.002 | 12.064 | 0.741 | -1.479 | 6.477 | -1.934 | -5.812 | 0.640 | 11.997 | 12.701 | 8.007 | -0.881 | 14.822 | 10.113 | 7.334 | 9.328 | 4.222 | 2.926 | 2.116 | -0.084 | 3.549 | -5.775 |
| cev48 | 14.468 | 14.337 | 12.027 | 12.205 | 0.741 | -1.477 | 6.492 | -1.932 | -5.810 | 0.640 | 11.564 | 12.662 | 8.020 | -0.880 | 14.822 | 10.118 | 7.419 | 9.345 | 4.201 | 2.801 | 2.121 | -0.342 | 3.585 | -5.842 |
| tr05 | 14.542 | 14.296 | 12.181 | 12.475 | 0.578 | -1.487 | 6.886 | -1.915 | -5.833 | 0.596 | 11.464 | 12.769 | 8.367 | -0.885 | 14.807 | 10.100 | 7.427 | 9.412 | 4.156 | 2.904 | 2.089 | -0.701 | 3.529 | -6.225 |
| tr1 | 14.420 | 14.214 | 12.062 | 12.440 | 0.346 | -1.401 | 6.637 | -1.960 | -5.907 | 0.538 | 11.240 | 12.558 | 7.700 | -0.890 | 14.761 | 9.968 | 7.137 | 9.344 | 4.225 | 2.856 | 2.098 | -0.282 | 3.597 | -5.589 |
| co | 14.563 | 14.319 | 11.849 | 12.050 | 0.304 | -1.121 | 6.481 | -1.939 | -5.924 | 0.183 | 11.587 | 12.929 | 8.131 | -0.951 | 14.648 | 9.692 | 7.131 | 9.295 | 4.297 | 2.590 | 1.509 | -0.757 | 2.788 | -5.421 |
| cz2_ev16 | 14.355 | 14.073 | 11.774 | 11.909 | 0.544 | -1.478 | 6.189 | -1.872 | -5.785 | 0.647 | 11.204 | 12.552 | 7.443 | -0.907 | 14.639 | 9.862 | 7.372 | 9.217 | 4.164 | 2.920 | 2.119 | -0.397 | 2.823 | -5.697 |
| cz0_ev16_tr05 | 13.787 | 13.831 | 10.856 | 10.934 | 0.694 | -1.481 | 5.179 | -1.951 | -5.844 | 0.507 | 11.278 | 12.291 | 6.885 | -0.860 | 14.261 | 8.807 | 6.505 | 8.447 | 3.973 | 2.932 | 1.818 | -0.790 | 3.068 | -4.982 |

co_ev16: above the best competitor in 18/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:pedestrian_B, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:pedestrian_A)
E: above the best competitor in 21/24 scenarios (not in: ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
cz0: above the best competitor in 14/24 scenarios (not in: belgium_4g:bus, belgium_4g:tram, ireland_5g:static, ireland_5g:driving, norway_3g:car, belgium_4g:foot, belgium_4g:train, ireland_4g:pedestrian_B, ireland_4g:static_A, ireland_4g:train_B)
czm4: above the best competitor in 3/24 scenarios (not in: belgium_4g:car, belgium_4g:bus, belgium_4g:tram, ireland_5g:static, norway_3g:bus, ireland_5g:driving, norway_3g:car, belgium_4g:bicycle, belgium_4g:foot, belgium_4g:train, norway_3g:tram, ireland_4g:static_B, ireland_4g:pedestrian_B, ireland_4g:bus_B, ireland_4g:car_B, ireland_4g:car_A, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:pedestrian_A, ireland_4g:train_A)
ev48: above the best competitor in 22/24 scenarios (not in: ireland_4g:train_B, ireland_4g:train_A)
cev48: above the best competitor in 22/24 scenarios (not in: ireland_4g:train_B, ireland_4g:train_A)
tr05: above the best competitor in 22/24 scenarios (not in: ireland_4g:train_B, ireland_4g:train_A)
tr1: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, ireland_4g:train_B, ireland_4g:train_A)
co: above the best competitor in 19/24 scenarios (not in: norway_3g:car, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:train_A)
cz2_ev16: above the best competitor in 20/24 scenarios (not in: belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B, ireland_4g:train_A)
cz0_ev16_tr05: above the best competitor in 12/24 scenarios (not in: belgium_4g:bus, belgium_4g:tram, ireland_5g:static, ireland_5g:driving, norway_3g:car, belgium_4g:bicycle, belgium_4g:foot, belgium_4g:train, ireland_4g:static_B, ireland_4g:pedestrian_B, ireland_4g:static_A, ireland_4g:train_B)

## co_ev16 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.501 | [+1.231, +1.724] | 730/879 | 2.2e-29 | 2.4e-104 | BETTER |
| pooled | bola | +0.677 | [+0.407, +0.887] | 514/879 | 5.7e-08 | 7.1e-35 | BETTER |
| pooled | dashjs_dynamic | +1.981 | [+1.699, +2.216] | 796/879 | 3.3e-44 | 6.3e-127 | BETTER |
| pooled | bba0 | +9.033 | [+8.117, +9.973] | 689/879 | 2.3e-66 | 1.5e-88 | BETTER |
| pooled | hlsjs | +3.719 | [+3.171, +4.286] | 692/879 | 1.2e-34 | 1.5e-82 | BETTER |
| pooled | festive | +4.527 | [+4.103, +4.923] | 637/879 | 1.6e-83 | 6.9e-90 | BETTER |
| pooled | robustmpc | +0.654 | [+0.393, +0.853] | 625/879 | 6e-08 | 8.8e-66 | BETTER |
| easy | dashjs_throughput | +0.929 | [+0.673, +1.181] | 31/37 | 3.1e-08 | 1.7e-06 | BETTER |
| easy | bola | +1.833 | [+1.441, +2.245] | 37/37 | 2.3e-10 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.314 | [+1.880, +2.743] | 36/37 | 3.4e-12 | 9.7e-11 | BETTER |
| easy | bba0 | +0.350 | [+0.001, +0.697] | 23/37 | 0.065 | 0.061 | tie |
| easy | hlsjs | +2.038 | [+1.175, +2.981] | 25/37 | 0.00013 | 0.00038 | BETTER |
| easy | festive | +11.615 | [+10.506, +12.661] | 37/37 | 3.5e-21 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.334 | [+1.037, +1.632] | 35/37 | 3.3e-10 | 1.9e-10 | BETTER |
| medium | dashjs_throughput | +1.649 | [+1.449, +1.876] | 425/507 | 1.7e-41 | 4.9e-62 | BETTER |
| medium | bola | +0.931 | [+0.689, +1.132] | 323/507 | 4.1e-15 | 7.2e-31 | BETTER |
| medium | dashjs_dynamic | +2.248 | [+1.988, +2.497] | 470/507 | 2.1e-52 | 2.1e-77 | BETTER |
| medium | bba0 | +9.521 | [+8.326, +10.786] | 400/507 | 1.8e-42 | 2.2e-53 | BETTER |
| medium | hlsjs | +3.916 | [+3.272, +4.606] | 395/507 | 1.9e-26 | 9.3e-47 | BETTER |
| medium | festive | +5.308 | [+4.802, +5.810] | 393/507 | 1.6e-69 | 2.4e-61 | BETTER |
| medium | robustmpc | +0.808 | [+0.593, +0.978] | 372/507 | 4.6e-15 | 5.6e-43 | BETTER |
| hard | dashjs_throughput | +1.342 | [+0.692, +1.815] | 274/335 | 5.8e-06 | 1.5e-39 | BETTER |
| hard | bola | +0.166 | [-0.437, +0.572] | 154/335 | 0.54 | 0.0043 | tie |
| hard | dashjs_dynamic | +1.541 | [+0.902, +1.995] | 290/335 | 1.7e-07 | 3.7e-45 | BETTER |
| hard | bba0 | +9.254 | [+7.720, +10.836] | 266/335 | 7.5e-26 | 1e-36 | BETTER |
| hard | hlsjs | +3.607 | [+2.596, +4.757] | 272/335 | 2e-10 | 8.9e-36 | BETTER |
| hard | festive | +2.562 | [+1.890, +3.185] | 207/335 | 5.9e-13 | 1e-22 | BETTER |
| hard | robustmpc | +0.346 | [-0.262, +0.763] | 218/335 | 0.21 | 2.9e-18 | tie |

Significantly better than every competitor: pooled: YES, easy: no, medium: YES, hard: no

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
| co_ev16 | 3.538 | 2.183 | -1.337 | -11.209 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| cz0 | 3.423 | 2.369 | -1.646 | -10.884 |
| czm4 | 0.835 | 0.744 | -1.328 | -9.576 |
| ev48 | 3.801 | 2.520 | -1.750 | -11.537 |
| cev48 | 3.798 | 2.597 | -1.774 | -11.620 |
| tr05 | 3.789 | 2.517 | -1.714 | -11.921 |
| tr1 | 3.816 | 2.520 | -1.707 | -11.169 |
| co | 3.660 | 2.187 | -1.404 | -11.455 |
| cz2_ev16 | 3.637 | 2.671 | -1.837 | -12.593 |
| cz0_ev16_tr05 | 3.423 | 2.449 | -1.501 | -10.961 |

co_ev16 CVaR10 minus each competitor's: dashjs_throughput +3.795, bola -0.250, dashjs_dynamic +3.097, bba0 +36.858, hlsjs +13.180, festive +1.035, robustmpc -0.830

## Every benchmark metric, pooled (mean per session; last columns: co_ev16 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | co_ev16 | E | cz0 | czm4 | ev48 | cev48 | tr05 | tr1 | co | cz2_ev16 | cz0_ev16_tr05 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 3.538 | 3.785 | 3.423 | 0.835 | 3.801 | 3.798 | 3.789 | 3.816 | 3.660 | 3.637 | 3.423 | +0.654 | 1.4e-65 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.870 | 5.497 | 4.776 | 1.849 | 5.319 | 5.358 | 5.373 | 5.289 | 5.106 | 5.201 | 4.738 | +0.582 | 2.6e-40 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -0.335 | -1.189 | -0.511 | -2.111 | -0.610 | -0.735 | -0.814 | -0.464 | -0.543 | -0.906 | -0.397 | +0.864 | 7.3e-72 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.905 | 2.073 | 2.001 | 1.197 | 2.042 | 2.055 | 2.077 | 2.077 | 1.941 | 2.045 | 1.999 | -0.044 | 0.03 | worse |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 7.990 | 8.862 | 8.342 | 4.882 | 8.669 | 8.753 | 8.823 | 8.753 | 8.257 | 8.677 | 8.321 | +0.227 | 3.2e-10 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.839 | 2.916 | 2.891 | 2.420 | 2.910 | 2.920 | 2.916 | 2.906 | 2.863 | 2.930 | 2.891 | +0.065 | 8.9e-15 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.902 | 6.741 | 6.119 | 2.815 | 6.526 | 6.573 | 6.501 | 6.326 | 6.180 | 6.472 | 5.972 | +0.735 | 3.9e-40 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.474 | 0.641 | 0.578 | 0.238 | 0.611 | 0.617 | 0.606 | 0.579 | 0.504 | 0.612 | 0.555 | -0.003 | 0.41 | tie |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 51.2% | 58.6% | 56.2% | 37.3% | 57.2% | 57.8% | 57.6% | 56.4% | 53.0% | 57.8% | 55.4% | +0.010 | 0.031 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 3.912 | 5.499 | 4.000 | 2.575 | 4.688 | 4.863 | 4.963 | 4.499 | 4.387 | 4.879 | 3.836 | +0.375 | 0.00089 | worse |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.555 | 0.999 | 0.637 | 0.361 | 0.799 | 0.843 | 0.849 | 0.768 | 0.670 | 0.754 | 0.575 | -0.044 | 0.11 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 21.3% | 46.8% | 25.8% | 9.0% | 38.6% | 38.6% | 40.8% | 36.5% | 28.0% | 33.6% | 23.5% | -0.075 | 4.7e-08 | better |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.013 | 0.021 | 0.015 | 0.008 | 0.018 | 0.018 | 0.019 | 0.017 | 0.015 | 0.018 | 0.014 | +0.000 | 0.00091 | worse |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 2.1e-107 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 9.783 | 10.453 | 13.977 | 14.007 | 11.448 | 11.262 | 9.695 | 9.060 | 9.586 | 11.803 | 12.889 | +2.609 | 2e-55 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.542 | 0.615 | 0.845 | 0.594 | 0.649 | 0.643 | 0.546 | 0.496 | 0.542 | 0.696 | 0.751 | +0.180 | 9.1e-64 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.902 | 6.741 | 6.119 | 2.815 | 6.526 | 6.573 | 6.501 | 6.326 | 6.180 | 6.472 | 5.972 | +0.735 | 3.9e-40 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 1.823 | 2.341 | 1.851 | 1.386 | 2.076 | 2.133 | 2.166 | 2.014 | 1.978 | 2.138 | 1.798 | -0.099 | 1.4e-55 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.542 | 0.615 | 0.845 | 0.594 | 0.649 | 0.643 | 0.546 | 0.496 | 0.542 | 0.696 | 0.751 | +0.180 | 9.1e-64 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 3.073 | 3.251 | 3.134 | 2.553 | 3.201 | 3.223 | 3.223 | 3.197 | 3.132 | 3.209 | 3.130 | +0.070 | 7e-06 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.383 | 4.197 | 4.349 | 4.473 | 4.272 | 4.260 | 4.254 | 4.286 | 4.331 | 4.296 | 4.372 | +0.032 | 7e-37 | better |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.170 | 0.305 | 0.195 | 0.110 | 0.244 | 0.258 | 0.260 | 0.235 | 0.205 | 0.231 | 0.176 | -0.014 | 0.15 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 3.239 | 4.324 | 3.288 | 2.289 | 3.844 | 3.915 | 4.002 | 3.728 | 3.575 | 3.902 | 3.248 | -0.492 | 1.7e-59 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.849 | 3.533 | 2.575 | 0.888 | 3.158 | 3.219 | 3.373 | 3.289 | 3.151 | 3.047 | 2.564 | +0.545 | 0.16 | tie |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 16.3% | 13.0% | 13.8% | 34.1% | 13.8% | 13.7% | 13.1% | 13.1% | 15.7% | 13.5% | 13.9% | +0.044 | 8.6e-48 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.565 | 1.849 | 1.532 | 1.156 | 1.764 | 1.753 | 1.781 | 1.768 | 1.615 | 1.682 | 1.537 | +0.173 | 2.3e-11 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.094 | 3.785 | 6.358 | 6.354 | 4.474 | 4.352 | 3.282 | 2.826 | 3.016 | 4.710 | 5.545 | +1.933 | 8.5e-74 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 144.750 | 165.317 | 150.060 | 69.036 | 160.042 | 161.210 | 159.432 | 155.136 | 151.554 | 158.714 | 146.471 | +18.025 | 3.7e-40 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 11.950 | 10.756 | 11.397 | 13.180 | 11.062 | 11.005 | 11.038 | 11.229 | 11.711 | 11.082 | 11.552 | +0.181 | 5.2e-07 | better |
| decision time ms | 0.009 | 0.011 | 0.012 | 0.008 | 0.010 | 0.011 | 1.387 | 11.751 | 12.040 | 12.037 | 11.986 | 12.027 | 12.010 | 12.056 | 12.027 | 11.742 | 12.061 | 12.043 | +10.364 | 5.6e-144 | worse |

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
| cz0 | 4.093 / 0.247 / 3.34 | 0.853 / 0.214 / 1.07 | 4.569 / 0.222 / 4.72 | 3.714 / 0.275 / 4.60 |
| czm4 | 1.184 / 0.096 / 1.86 | -0.177 / 0.135 / 0.86 | 1.715 / 0.111 / 3.13 | 0.874 / 0.076 / 2.95 |
| ev48 | 4.843 / 0.301 / 3.38 | 0.921 / 0.222 / 1.39 | 5.235 / 0.289 / 4.95 | 4.069 / 0.446 / 5.51 |
| cev48 | 4.894 / 0.301 / 3.38 | 0.906 / 0.222 / 1.48 | 5.268 / 0.289 / 4.96 | 4.056 / 0.446 / 5.75 |
| tr05 | 5.004 / 0.315 / 3.40 | 0.923 / 0.222 / 1.55 | 5.453 / 0.289 / 4.68 | 3.997 / 0.478 / 5.93 |
| tr1 | 4.898 / 0.329 / 3.42 | 0.865 / 0.214 / 1.54 | 5.367 / 0.278 / 4.66 | 4.076 / 0.415 / 5.24 |
| co | 4.896 / 0.274 / 3.04 | 0.871 / 0.151 / 1.25 | 5.171 / 0.233 / 4.90 | 3.872 / 0.315 / 5.15 |
| co_ev16 | 4.791 / 0.205 / 2.74 | 0.813 / 0.151 / 1.25 | 5.052 / 0.189 / 4.54 | 3.734 / 0.231 / 4.53 |
| cz2_ev16 | 4.741 / 0.301 / 3.38 | 0.836 / 0.246 / 1.54 | 5.087 / 0.256 / 5.00 | 3.878 / 0.371 / 5.76 |
| cz0_ev16_tr05 | 4.147 / 0.233 / 3.09 | 0.834 / 0.190 / 1.07 | 4.582 / 0.211 / 4.64 | 3.710 / 0.249 / 4.40 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 21/24 | 3 | 30 | 1 |
| cz0 | 3.423 | 11.502 | 4.483 | 0.925 | 14/24 | 23 | 21 | 8 |
| czm4 | 0.835 | 5.165 | 1.588 | -0.782 | 3/24 | 133 | 43 | 0 |
| ev48 | 3.801 | 12.408 | 4.881 | 1.216 | 22/24 | 4 | 27 | 2 |
| cev48 | 3.798 | 12.411 | 4.884 | 1.203 | 22/24 | 4 | 27 | 1 |
| tr05 | 3.789 | 12.405 | 4.897 | 1.160 | 22/24 | 4 | 26 | 1 |
| tr1 | 3.816 | 12.300 | 4.889 | 1.255 | 20/24 | 7 | 25 | 1 |
| co | 3.660 | 12.179 | 4.881 | 0.870 | 19/24 | 24 | 22 | 5 |
| co_ev16 | 3.538 | 11.853 | 4.738 | 0.803 | 18/24 | 28 | 23 | 3 |
| cz2_ev16 | 3.637 | 12.193 | 4.798 | 0.936 | 20/24 | 8 | 27 | 4 |
| cz0_ev16_tr05 | 3.423 | 11.473 | 4.488 | 0.923 | 12/24 | 25 | 20 | 8 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | cz0 | czm4 | ev48 | cev48 | tr05 | tr1 | co | co_ev16 | cz2_ev16 | cz0_ev16_tr05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 5.499 | 4.000 | 2.575 | 4.688 | 4.863 | 4.963 | 4.499 | 4.387 | 3.912 | 4.879 | 3.836 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.999 | 0.637 | 0.361 | 0.799 | 0.843 | 0.849 | 0.768 | 0.670 | 0.555 | 0.754 | 0.575 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.468 | 0.258 | 0.090 | 0.386 | 0.386 | 0.408 | 0.365 | 0.280 | 0.213 | 0.336 | 0.235 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.324 | 3.288 | 2.289 | 3.844 | 3.915 | 4.002 | 3.728 | 3.575 | 3.239 | 3.902 | 3.248 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 10.453 | 13.977 | 14.007 | 11.448 | 11.262 | 9.695 | 9.060 | 9.586 | 9.783 | 11.803 | 12.889 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.615 | 0.845 | 0.594 | 0.649 | 0.643 | 0.546 | 0.496 | 0.542 | 0.542 | 0.696 | 0.751 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.785 | 6.358 | 6.354 | 4.474 | 4.352 | 3.282 | 2.826 | 3.016 | 3.094 | 4.710 | 5.545 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.741 | 6.119 | 2.815 | 6.526 | 6.573 | 6.501 | 6.326 | 6.180 | 5.902 | 6.472 | 5.972 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.916 | 2.891 | 2.420 | 2.910 | 2.920 | 2.916 | 2.906 | 2.863 | 2.839 | 2.930 | 2.891 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -1.189 | -0.511 | -2.111 | -0.610 | -0.735 | -0.814 | -0.464 | -0.543 | -0.335 | -0.906 | -0.397 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 2.073 | 2.001 | 1.197 | 2.042 | 2.055 | 2.077 | 2.077 | 1.941 | 1.905 | 2.045 | 1.999 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 3.170 | 2.578 | 0.241 | 3.153 | 3.155 | 3.243 | 3.320 | 3.117 | 2.996 | 2.942 | 2.672 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 1.940 | 0.888 | -0.947 | 1.856 | 1.870 | 2.151 | 2.329 | 2.033 | 1.912 | 1.550 | 1.169 |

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

### all / cz0: failed checks

* mean easy vs bba0: tie (-0.001, p 0.99)
* per-session easy vs bba0: won 20/37, median +0.143, p 0.88
* scenario ireland_5g:static per-session vs dashjs_throughput: won 12/41, median -0.905
* scenario ireland_5g:static per-session vs bba0: won 15/41, median -0.184
* scenario ireland_5g:static per-session vs hlsjs: won 15/41, median -0.436
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.006
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 17/37, median -0.128
* scenario ireland_5g:driving per-session vs bba0: won 10/37, median -1.094
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.074
* scenario norway_3g:tram per-session vs bola: won 43/107, median -0.035
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.719
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.031
* scenario ireland_4g:static_A per-session vs bola: won 20/50, median -0.035
* scenario belgium_4g:bus: 13.831 vs best competitor 13.966
* scenario belgium_4g:tram: 10.822 vs best competitor 10.857
* scenario ireland_5g:static: 10.881 vs best competitor 11.180
* scenario ireland_5g:driving: 5.120 vs best competitor 5.205
* scenario norway_3g:car: 0.527 vs best competitor 0.588
* scenario belgium_4g:foot: 12.400 vs best competitor 12.498
* scenario belgium_4g:train: 7.133 vs best competitor 7.680
* scenario ireland_4g:pedestrian_B: 8.843 vs best competitor 9.200
* scenario ireland_4g:static_A: 1.808 vs best competitor 1.853
* scenario ireland_4g:train_B: -0.633 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.033 (p 0.023)
* secondary, significantly worse: longest stall s vs festive: +0.352 (p 0.031)
* secondary, significantly worse: switches vs dashjs_throughput: +7.111 (p 3.6e-138)
* secondary, significantly worse: switches vs bola: +2.528 (p 4.6e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +3.688 (p 3.2e-49)
* secondary, significantly worse: switches vs hlsjs: +11.727 (p 4.7e-140)
* secondary, significantly worse: switches vs festive: +10.552 (p 4.9e-143)
* secondary, significantly worse: switches vs robustmpc: +6.803 (p 1.2e-132)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.472 (p 1.4e-138)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.707 (p 6.1e-140)
* secondary, significantly worse: smoothness penalty vs festive: +0.795 (p 3.7e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.483 (p 4.6e-138)
* secondary, significantly worse: oscillations vs dashjs_throughput: +4.797 (p 2.7e-127)
* secondary, significantly worse: oscillations vs bola: +1.489 (p 2.1e-16)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.677 (p 2.3e-18)
* secondary, significantly worse: oscillations vs hlsjs: +6.247 (p 5.3e-138)
* secondary, significantly worse: oscillations vs festive: +6.158 (p 7.6e-138)
* secondary, significantly worse: oscillations vs robustmpc: +5.197 (p 3.7e-134)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.182 (p 4e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.642 (p 3.5e-62)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.909 (p 9.8e-36)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.296 (p 0.47)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.193 (p 0.73)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.464 (p 0.25)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.038 (p 0.22)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.183 (p 0.13)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.019 (p 0.28)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.005 (p 0.72)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs dashjs_throughput: -0.028 (p 0.2)

### all / czm4: failed checks

* mean pooled vs dashjs_throughput: WORSE (-1.201, p 4.2e-14)
* per-session pooled vs dashjs_throughput: won 377/879, median -0.551, p 5.9e-15
* mean pooled vs bola: WORSE (-2.026, p 1.3e-74)
* per-session pooled vs bola: won 129/879, median -1.692, p 5.7e-85
* mean pooled vs dashjs_dynamic: WORSE (-0.722, p 1.3e-07)
* per-session pooled vs dashjs_dynamic: won 364/879, median -0.648, p 9e-14
* per-session pooled vs bba0: won 435/879, median -0.216, p 2.4e-08
* per-session pooled vs hlsjs: won 416/879, median -0.025, p 0.47
* mean pooled vs robustmpc: WORSE (-2.049, p 2.2e-58)
* per-session pooled vs robustmpc: won 191/879, median -1.206, p 9e-69
* mean easy vs dashjs_throughput: WORSE (-5.759, p 2.4e-20)
* per-session easy vs dashjs_throughput: won 0/37, median -6.732, p 2.4e-11
* mean easy vs bola: WORSE (-4.855, p 1.6e-22)
* per-session easy vs bola: won 0/37, median -4.767, p 2.4e-11
* mean easy vs dashjs_dynamic: WORSE (-4.374, p 5.7e-18)
* per-session easy vs dashjs_dynamic: won 0/37, median -4.575, p 2.4e-11
* mean easy vs bba0: WORSE (-6.338, p 3e-27)
* per-session easy vs bba0: won 0/37, median -6.388, p 2.4e-11
* mean easy vs hlsjs: WORSE (-4.650, p 7.9e-10)
* per-session easy vs hlsjs: won 4/37, median -4.177, p 1.3e-08
* mean easy vs robustmpc: WORSE (-5.354, p 9.8e-22)
* per-session easy vs robustmpc: won 0/37, median -5.627, p 2.4e-11
* mean medium vs dashjs_throughput: WORSE (-1.501, p 2.5e-12)
* per-session medium vs dashjs_throughput: won 211/507, median -0.638, p 4.3e-12
* mean medium vs bola: WORSE (-2.219, p 1.1e-48)
* per-session medium vs bola: won 75/507, median -1.971, p 1.6e-52
* mean medium vs dashjs_dynamic: WORSE (-0.903, p 7.8e-07)
* per-session medium vs dashjs_dynamic: won 201/507, median -0.763, p 6.1e-11
* per-session medium vs bba0: won 233/507, median -1.588, p 0.00047
* per-session medium vs hlsjs: won 243/507, median +0.000, p 0.64
* mean medium vs robustmpc: WORSE (-2.342, p 9.5e-44)
* per-session medium vs robustmpc: won 108/507, median -1.538, p 3.6e-43
* mean hard vs dashjs_throughput: tie (-0.244, p 0.31)
* per-session hard vs dashjs_throughput: won 166/335, median -0.013, p 0.17
* mean hard vs bola: WORSE (-1.419, p 1.2e-18)
* per-session hard vs bola: won 54/335, median -1.241, p 1.8e-26
* mean hard vs dashjs_dynamic: tie (-0.045, p 0.83)
* per-session hard vs dashjs_dynamic: won 163/335, median -0.122, p 0.15
* per-session hard vs hlsjs: won 169/335, median +0.004, p 0.22
* per-session hard vs festive: won 156/335, median -0.188, p 0.00068
* mean hard vs robustmpc: WORSE (-1.239, p 1.4e-10)
* per-session hard vs robustmpc: won 83/335, median -0.816, p 3.6e-20
* scenario ireland_5g:static per-session vs dashjs_throughput: won 5/41, median -7.273
* scenario ireland_5g:static per-session vs bola: won 4/41, median -5.363
* scenario ireland_5g:static per-session vs dashjs_dynamic: won 5/41, median -5.045
* scenario ireland_5g:static per-session vs bba0: won 5/41, median -7.010
* scenario ireland_5g:static per-session vs hlsjs: won 7/41, median -6.546
* scenario ireland_5g:static per-session vs robustmpc: won 3/41, median -5.278
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.744
* scenario norway_3g:bus per-session vs festive: won 3/11, median -0.503
* scenario norway_3g:bus per-session vs robustmpc: won 5/11, median -0.056
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.269
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 5/37, median -3.787
* scenario ireland_5g:driving per-session vs bola: won 2/37, median -3.278
* scenario ireland_5g:driving per-session vs dashjs_dynamic: won 5/37, median -3.081
* scenario ireland_5g:driving per-session vs bba0: won 8/37, median -5.398
* scenario ireland_5g:driving per-session vs hlsjs: won 7/37, median -0.905
* scenario ireland_5g:driving per-session vs festive: won 16/37, median -0.220
* scenario ireland_5g:driving per-session vs robustmpc: won 3/37, median -2.994
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.436
* scenario norway_3g:ferry per-session vs festive: won 8/21, median -0.196
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.363
* scenario norway_3g:metro per-session vs festive: won 7/14, median -0.089
* scenario norway_3g:tram per-session vs bola: won 28/107, median -0.245
* scenario norway_3g:tram per-session vs festive: won 32/107, median -0.180
* scenario norway_3g:tram per-session vs robustmpc: won 48/107, median -0.065
* scenario ireland_4g:pedestrian_B per-session vs dashjs_throughput: won 0/18, median -4.198
* scenario ireland_4g:pedestrian_B per-session vs bola: won 0/18, median -4.065
* scenario ireland_4g:pedestrian_B per-session vs dashjs_dynamic: won 0/18, median -3.138
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 0/18, median -6.077
* scenario ireland_4g:pedestrian_B per-session vs hlsjs: won 3/18, median -3.103
* scenario ireland_4g:pedestrian_B per-session vs robustmpc: won 0/18, median -4.307
* scenario ireland_4g:bus_B per-session vs dashjs_throughput: won 1/12, median -3.169
* scenario ireland_4g:bus_B per-session vs bola: won 0/12, median -3.068
* scenario ireland_4g:bus_B per-session vs dashjs_dynamic: won 1/12, median -1.991
* scenario ireland_4g:bus_B per-session vs bba0: won 3/12, median -4.339
* scenario ireland_4g:bus_B per-session vs hlsjs: won 5/12, median -0.220
* scenario ireland_4g:bus_B per-session vs robustmpc: won 0/12, median -3.455
* scenario ireland_4g:car_B per-session vs dashjs_throughput: won 10/75, median -5.642
* scenario ireland_4g:car_B per-session vs bola: won 4/75, median -4.398
* scenario ireland_4g:car_B per-session vs dashjs_dynamic: won 7/75, median -3.454
* scenario ireland_4g:car_B per-session vs bba0: won 11/75, median -5.894
* scenario ireland_4g:car_B per-session vs hlsjs: won 24/75, median -2.835
* scenario ireland_4g:car_B per-session vs robustmpc: won 5/75, median -4.648
* scenario ireland_4g:car_A per-session vs dashjs_throughput: won 91/236, median -0.886
* scenario ireland_4g:car_A per-session vs bola: won 34/236, median -2.162
* scenario ireland_4g:car_A per-session vs dashjs_dynamic: won 84/236, median -0.768
* scenario ireland_4g:car_A per-session vs bba0: won 95/236, median -1.912
* scenario ireland_4g:car_A per-session vs robustmpc: won 45/236, median -1.747
* scenario ireland_4g:bus_A per-session vs dashjs_throughput: won 8/17, median -0.350
* scenario ireland_4g:bus_A per-session vs bola: won 2/17, median -1.643
* scenario ireland_4g:bus_A per-session vs dashjs_dynamic: won 8/17, median -0.350
* scenario ireland_4g:bus_A per-session vs festive: won 8/17, median -0.208
* scenario ireland_4g:bus_A per-session vs robustmpc: won 4/17, median -0.984
* scenario ireland_4g:static_A per-session vs bola: won 0/50, median -1.068
* scenario ireland_4g:static_A per-session vs hlsjs: won 18/50, median -0.135
* scenario ireland_4g:static_A per-session vs festive: won 8/50, median -0.680
* scenario ireland_4g:static_A per-session vs robustmpc: won 2/50, median -0.826
* scenario ireland_4g:train_B per-session vs dashjs_throughput: won 7/18, median -0.624
* scenario ireland_4g:train_B per-session vs bola: won 3/18, median -1.539
* scenario ireland_4g:train_B per-session vs dashjs_dynamic: won 6/18, median -0.883
* scenario ireland_4g:train_B per-session vs hlsjs: won 8/18, median -0.087
* scenario ireland_4g:train_B per-session vs robustmpc: won 4/18, median -0.757
* scenario ireland_4g:pedestrian_A per-session vs dashjs_throughput: won 45/114, median -0.761
* scenario ireland_4g:pedestrian_A per-session vs bola: won 16/114, median -1.818
* scenario ireland_4g:pedestrian_A per-session vs dashjs_dynamic: won 44/114, median -0.687
* scenario ireland_4g:pedestrian_A per-session vs bba0: won 51/114, median -0.988
* scenario ireland_4g:pedestrian_A per-session vs robustmpc: won 21/114, median -1.276
* scenario ireland_4g:train_A per-session vs dashjs_throughput: won 19/42, median -0.143
* scenario ireland_4g:train_A per-session vs bola: won 10/42, median -1.619
* scenario ireland_4g:train_A per-session vs dashjs_dynamic: won 18/42, median -0.225
* scenario ireland_4g:train_A per-session vs robustmpc: won 16/42, median -0.617
* scenario belgium_4g:car: 6.437 vs best competitor 13.386
* scenario belgium_4g:bus: 6.608 vs best competitor 13.966
* scenario belgium_4g:tram: 4.757 vs best competitor 10.857
* scenario ireland_5g:static: 5.493 vs best competitor 11.180
* scenario norway_3g:bus: -0.074 vs best competitor 0.071
* scenario ireland_5g:driving: 1.727 vs best competitor 5.205
* scenario norway_3g:car: -0.172 vs best competitor 0.588
* scenario belgium_4g:bicycle: 6.082 vs best competitor 11.309
* scenario belgium_4g:foot: 5.626 vs best competitor 12.498
* scenario belgium_4g:train: 2.512 vs best competitor 7.680
* scenario norway_3g:tram: -1.050 vs best competitor -1.015
* scenario ireland_4g:static_B: 8.301 vs best competitor 14.307
* scenario ireland_4g:pedestrian_B: 2.947 vs best competitor 9.200
* scenario ireland_4g:bus_B: 2.234 vs best competitor 6.030
* scenario ireland_4g:car_B: 3.512 vs best competitor 7.943
* scenario ireland_4g:car_A: 1.204 vs best competitor 3.445
* scenario ireland_4g:bus_A: 1.075 vs best competitor 2.701
* scenario ireland_4g:static_A: 0.549 vs best competitor 1.853
* scenario ireland_4g:train_B: -2.469 vs best competitor 0.596
* scenario ireland_4g:pedestrian_A: 0.681 vs best competitor 2.646
* scenario ireland_4g:train_A: -6.124 vs best competitor -5.340
* secondary, significantly worse: switches vs dashjs_throughput: +7.141 (p 1.7e-100)
* secondary, significantly worse: switches vs bola: +2.557 (p 7.1e-26)
* secondary, significantly worse: switches vs dashjs_dynamic: +3.718 (p 8.2e-48)
* secondary, significantly worse: switches vs hlsjs: +11.757 (p 7.9e-135)
* secondary, significantly worse: switches vs festive: +10.581 (p 1.8e-124)
* secondary, significantly worse: switches vs robustmpc: +6.833 (p 1.7e-101)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.221 (p 4.4e-16)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.456 (p 1.1e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.544 (p 2.8e-122)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.232 (p 3e-38)
* secondary, significantly worse: oscillations vs dashjs_throughput: +4.793 (p 1.1e-115)
* secondary, significantly worse: oscillations vs bola: +1.485 (p 6.6e-18)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.672 (p 4.2e-22)
* secondary, significantly worse: oscillations vs hlsjs: +6.242 (p 1.2e-130)
* secondary, significantly worse: oscillations vs festive: +6.154 (p 9e-130)
* secondary, significantly worse: oscillations vs robustmpc: +5.192 (p 9e-121)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -3.486 (p 1.6e-140)
* secondary, significantly worse: bitrate Mb/s vs bola: -2.679 (p 2.1e-137)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -3.119 (p 2e-139)
* secondary, significantly worse: bitrate Mb/s vs bba0: -3.946 (p 3.1e-143)
* secondary, significantly worse: bitrate Mb/s vs hlsjs: -2.277 (p 1.7e-79)
* secondary, significantly worse: bitrate Mb/s vs robustmpc: -2.352 (p 4.8e-129)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.490 (p 8.7e-93)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.415 (p 8.1e-104)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.476 (p 2.9e-94)
* secondary, significantly worse: P.1203 O46 MOS vs bba0: -0.303 (p 7.5e-23)
* secondary, significantly worse: P.1203 O46 MOS vs hlsjs: -0.256 (p 1.3e-23)
* secondary, significantly worse: P.1203 O46 MOS vs robustmpc: -0.353 (p 3.7e-88)
* secondary, significantly worse: QoE mu 50 vs bola: -1.243 (p 3.7e-46)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.911 (p 2.3e-19)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.784 (p 1.2e-114)
* secondary, significantly worse: log QoE vs bola: -0.804 (p 4.9e-133)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.726 (p 6.2e-117)
* secondary, significantly worse: log QoE vs hlsjs: -0.280 (p 3.3e-36)
* secondary, significantly worse: log QoE vs robustmpc: -0.752 (p 8e-128)
* secondary, significantly worse: QoE, switch weight 2 vs dashjs_throughput: -1.422 (p 7.7e-16)
* secondary, significantly worse: QoE, switch weight 2 vs bola: -1.740 (p 4.7e-76)
* secondary, significantly worse: QoE, switch weight 2 vs dashjs_dynamic: -0.463 (p 2.1e-07)
* secondary, significantly worse: QoE, switch weight 2 vs robustmpc: -2.280 (p 2.6e-70)
* secondary, significantly worse: QoE, switch weight 4 vs dashjs_throughput: -1.863 (p 4.1e-16)
* secondary, significantly worse: QoE, switch weight 4 vs bola: -1.169 (p 1.9e-32)
* secondary, significantly worse: QoE, switch weight 4 vs hlsjs: -0.351 (p 7.6e-12)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -2.744 (p 1.1e-70)

### all / ev48: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.016
* scenario ireland_4g:train_B: -0.084 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.775 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.984 (p 5.6e-11)
* secondary, significantly worse: rebuffer s vs festive: +0.880 (p 1.2e-07)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.151 (p 3.5e-13)
* secondary, significantly worse: stall events vs bola: +0.133 (p 1.5e-07)
* secondary, significantly worse: stall events vs festive: +0.059 (p 0.00095)
* secondary, significantly worse: stall events vs robustmpc: +0.199 (p 6.3e-13)
* secondary, significantly worse: sessions with a stall vs bola: +0.106 (p 8.3e-12)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.066 (p 1.6e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.160 (p 5.6e-20)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.098 (p 2.6e-09)
* secondary, significantly worse: longest stall s vs bola: +0.739 (p 1.3e-12)
* secondary, significantly worse: longest stall s vs festive: +0.908 (p 5.8e-11)
* secondary, significantly worse: longest stall s vs robustmpc: +0.114 (p 2.4e-16)
* secondary, significantly worse: switches vs dashjs_throughput: +4.582 (p 6.2e-109)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.159 (p 4.5e-07)
* secondary, significantly worse: switches vs hlsjs: +9.198 (p 1.5e-131)
* secondary, significantly worse: switches vs festive: +8.023 (p 5.6e-141)
* secondary, significantly worse: switches vs robustmpc: +4.274 (p 1.3e-89)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.275 (p 7.7e-111)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.510 (p 2.4e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.599 (p 3.6e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.286 (p 3.8e-105)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.914 (p 5.1e-92)
* secondary, significantly worse: oscillations vs hlsjs: +4.363 (p 8e-125)
* secondary, significantly worse: oscillations vs festive: +4.274 (p 5.8e-125)
* secondary, significantly worse: oscillations vs robustmpc: +3.313 (p 2.5e-108)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.235 (p 3.6e-14)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.001 (p 0.97)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.001 (p 0.74)

### all / cev48: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.016
* scenario ireland_4g:train_B: -0.342 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.842 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.159 (p 1.7e-13)
* secondary, significantly worse: rebuffer s vs festive: +1.056 (p 1.3e-08)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.326 (p 3.3e-15)
* secondary, significantly worse: stall events vs bola: +0.177 (p 1.8e-10)
* secondary, significantly worse: stall events vs festive: +0.104 (p 3.2e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.243 (p 3.9e-16)
* secondary, significantly worse: sessions with a stall vs bola: +0.106 (p 8.1e-12)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.066 (p 1.6e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.160 (p 5.5e-20)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.098 (p 2.6e-09)
* secondary, significantly worse: longest stall s vs bola: +0.810 (p 2.8e-15)
* secondary, significantly worse: longest stall s vs festive: +0.979 (p 1.5e-12)
* secondary, significantly worse: longest stall s vs robustmpc: +0.185 (p 4.5e-13)
* secondary, significantly worse: switches vs dashjs_throughput: +4.396 (p 8.9e-106)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.973 (p 1.5e-05)
* secondary, significantly worse: switches vs hlsjs: +9.011 (p 2.1e-131)
* secondary, significantly worse: switches vs festive: +7.836 (p 4.1e-141)
* secondary, significantly worse: switches vs robustmpc: +4.088 (p 1.1e-86)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.269 (p 1.1e-108)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.504 (p 2.5e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.593 (p 3.6e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.280 (p 6.4e-104)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.791 (p 3.1e-88)
* secondary, significantly worse: oscillations vs hlsjs: +4.240 (p 7.3e-125)
* secondary, significantly worse: oscillations vs festive: +4.151 (p 7.3e-125)
* secondary, significantly worse: oscillations vs robustmpc: +3.190 (p 2.3e-106)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.188 (p 6.3e-11)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.001 (p 0.97)

### all / tr05: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.011
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.002
* scenario ireland_4g:train_B: -0.701 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.225 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.260 (p 1.5e-15)
* secondary, significantly worse: rebuffer s vs festive: +1.156 (p 5.2e-09)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.427 (p 2.9e-17)
* secondary, significantly worse: stall events vs bola: +0.183 (p 5.4e-11)
* secondary, significantly worse: stall events vs festive: +0.109 (p 9.2e-06)
* secondary, significantly worse: stall events vs robustmpc: +0.249 (p 1.8e-17)
* secondary, significantly worse: sessions with a stall vs bola: +0.129 (p 5.6e-16)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.089 (p 1e-08)
* secondary, significantly worse: sessions with a stall vs festive: +0.183 (p 2e-24)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.121 (p 5.4e-13)
* secondary, significantly worse: longest stall s vs bola: +0.896 (p 3.6e-16)
* secondary, significantly worse: longest stall s vs festive: +1.065 (p 2.1e-12)
* secondary, significantly worse: longest stall s vs robustmpc: +0.271 (p 2.1e-12)
* secondary, significantly worse: switches vs dashjs_throughput: +2.829 (p 4.7e-76)
* secondary, significantly worse: switches vs hlsjs: +7.445 (p 9.3e-130)
* secondary, significantly worse: switches vs festive: +6.270 (p 1e-136)
* secondary, significantly worse: switches vs robustmpc: +2.521 (p 9.4e-51)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.173 (p 8e-85)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.408 (p 2.1e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.496 (p 2e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.184 (p 7.2e-81)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.721 (p 1.1e-56)
* secondary, significantly worse: oscillations vs hlsjs: +3.171 (p 7.1e-118)
* secondary, significantly worse: oscillations vs festive: +3.082 (p 4.1e-117)
* secondary, significantly worse: oscillations vs robustmpc: +2.121 (p 5.8e-80)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.260 (p 4.2e-15)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.024 (p 0.16)

### all / tr1: failed checks

* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.008
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.016
* scenario norway_3g:car: 0.538 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.240 vs best competitor 11.309
* scenario ireland_4g:train_B: -0.282 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.589 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.795 (p 3.4e-08)
* secondary, significantly worse: rebuffer s vs festive: +0.691 (p 0.00034)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.962 (p 9.1e-10)
* secondary, significantly worse: stall events vs bola: +0.102 (p 4.6e-05)
* secondary, significantly worse: stall events vs festive: +0.028 (p 0.022)
* secondary, significantly worse: stall events vs robustmpc: +0.168 (p 4.5e-10)
* secondary, significantly worse: sessions with a stall vs bola: +0.085 (p 3.3e-09)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.046 (p 0.0022)
* secondary, significantly worse: sessions with a stall vs festive: +0.140 (p 2.3e-16)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.077 (p 5.5e-07)
* secondary, significantly worse: longest stall s vs bola: +0.623 (p 1e-11)
* secondary, significantly worse: longest stall s vs festive: +0.792 (p 2.3e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +2.195 (p 3.6e-59)
* secondary, significantly worse: switches vs hlsjs: +6.810 (p 1.9e-129)
* secondary, significantly worse: switches vs festive: +5.635 (p 2.8e-135)
* secondary, significantly worse: switches vs robustmpc: +1.886 (p 1.2e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.122 (p 1e-61)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.358 (p 4.8e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.446 (p 2.5e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.133 (p 1.1e-55)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.265 (p 5e-37)
* secondary, significantly worse: oscillations vs hlsjs: +2.714 (p 2.6e-112)
* secondary, significantly worse: oscillations vs festive: +2.626 (p 1.1e-112)
* secondary, significantly worse: oscillations vs robustmpc: +1.664 (p 2.8e-60)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.436 (p 3.3e-28)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.27)

### all / co: failed checks

* mean hard vs bola: tie (+0.233, p 0.39)
* per-session hard vs bola: won 164/335, median -0.052, p 7.9e-05
* mean hard vs robustmpc: tie (+0.413, p 0.14)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.128
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.092
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 8/21, median -0.071
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.245
* scenario norway_3g:metro per-session vs festive: won 7/14, median -0.011
* scenario norway_3g:tram per-session vs bola: won 29/107, median -0.155
* scenario norway_3g:tram per-session vs festive: won 36/107, median -0.098
* scenario norway_3g:tram per-session vs robustmpc: won 52/107, median -0.008
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.267
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.388
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.147
* scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.131
* scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.193
* scenario norway_3g:car: 0.183 vs best competitor 0.588
* scenario ireland_4g:bus_A: 2.590 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.509 vs best competitor 1.853
* scenario ireland_4g:train_B: -0.757 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.421 vs best competitor -5.340
* secondary, significantly worse: stall events vs robustmpc: +0.071 (p 0.013)
* secondary, significantly worse: sessions with a stall vs festive: +0.055 (p 0.0013)
* secondary, significantly worse: longest stall s vs bola: +0.470 (p 5.3e-05)
* secondary, significantly worse: longest stall s vs festive: +0.639 (p 0.0022)
* secondary, significantly worse: switches vs dashjs_throughput: +2.720 (p 1.7e-76)
* secondary, significantly worse: switches vs hlsjs: +7.336 (p 2.5e-129)
* secondary, significantly worse: switches vs festive: +6.160 (p 2.6e-133)
* secondary, significantly worse: switches vs robustmpc: +2.412 (p 6.9e-50)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.169 (p 9.7e-67)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.404 (p 1.2e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.493 (p 3.4e-137)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.180 (p 1.2e-62)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.455 (p 5.5e-52)
* secondary, significantly worse: oscillations vs hlsjs: +2.904 (p 4.8e-118)
* secondary, significantly worse: oscillations vs festive: +2.816 (p 5.3e-116)
* secondary, significantly worse: oscillations vs robustmpc: +1.854 (p 5e-71)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.121 (p 2.6e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.582 (p 3.2e-34)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.047 (p 2e-14)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.033 (p 1.2e-10)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.039 (p 2.9e-07)
* secondary, significantly worse: log QoE vs bola: -0.060 (p 0.0038)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.683 (p 0.1)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.579 (p 0.51)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.850 (p 0.093)
* secondary, worse mean (n.s.): stall events vs bola: +0.005 (p 0.6)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.008 (p 0.22)

### all / co_ev16: failed checks

* mean easy vs bba0: tie (+0.350, p 0.065)
* per-session easy vs bba0: won 23/37, median +0.265, p 0.061
* mean hard vs bola: tie (+0.166, p 0.54)
* per-session hard vs bola: won 154/335, median -0.116, p 0.0043
* mean hard vs robustmpc: tie (+0.346, p 0.21)
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.128
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.340
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.186
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.139
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 9/21, median -0.086
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.249
* scenario norway_3g:metro per-session vs festive: won 7/14, median -0.021
* scenario norway_3g:tram per-session vs bola: won 28/107, median -0.163
* scenario norway_3g:tram per-session vs festive: won 35/107, median -0.102
* scenario norway_3g:tram per-session vs robustmpc: won 50/107, median -0.010
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.320
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.343
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.467
* scenario ireland_4g:static_A per-session vs festive: won 15/50, median -0.201
* scenario ireland_4g:static_A per-session vs robustmpc: won 16/50, median -0.223
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.226
* scenario norway_3g:car: 0.164 vs best competitor 0.588
* scenario belgium_4g:train: 7.461 vs best competitor 7.680
* scenario ireland_4g:pedestrian_B: 9.174 vs best competitor 9.200
* scenario ireland_4g:static_A: 1.442 vs best competitor 1.853
* scenario ireland_4g:train_B: -0.738 vs best competitor 0.596
* scenario ireland_4g:pedestrian_A: 2.593 vs best competitor 2.646
* secondary, significantly worse: rebuffer s vs bola: +0.208 (p 0.0042)
* secondary, significantly worse: rebuffer s vs festive: +0.105 (p 0.014)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.375 (p 0.00076)
* secondary, significantly worse: switches vs dashjs_throughput: +2.917 (p 3.1e-82)
* secondary, significantly worse: switches vs hlsjs: +7.532 (p 1.4e-131)
* secondary, significantly worse: switches vs festive: +6.357 (p 2.1e-132)
* secondary, significantly worse: switches vs robustmpc: +2.609 (p 1.4e-55)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.169 (p 7.8e-64)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.404 (p 9.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.492 (p 2.6e-134)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.180 (p 5.2e-64)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.534 (p 7e-56)
* secondary, significantly worse: oscillations vs hlsjs: +2.983 (p 2.3e-121)
* secondary, significantly worse: oscillations vs festive: +2.894 (p 1.5e-118)
* secondary, significantly worse: oscillations vs robustmpc: +1.933 (p 2.3e-74)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.399 (p 3.1e-72)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.032 (p 5.6e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.859 (p 3.6e-62)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.072 (p 6.5e-22)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.057 (p 1.3e-20)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.076 (p 2.7e-19)
* secondary, significantly worse: log QoE vs bola: -0.096 (p 1.8e-09)
* secondary, significantly worse: log QoE vs robustmpc: -0.044 (p 0.027)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.134 (p 0.83)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.302 (p 0.87)
* secondary, worse mean (n.s.): log QoE vs dashjs_dynamic: -0.018 (p 0.11)

### all / cz2_ev16: failed checks

* mean hard vs bola: tie (+0.299, p 0.27)
* mean hard vs robustmpc: tie (+0.479, p 0.085)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:tram per-session vs bola: won 47/107, median -0.012
* scenario belgium_4g:bicycle: 11.204 vs best competitor 11.309
* scenario belgium_4g:train: 7.443 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.397 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.697 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.175 (p 6.7e-08)
* secondary, significantly worse: rebuffer s vs festive: +1.072 (p 1.8e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.343 (p 9.1e-10)
* secondary, significantly worse: stall events vs bola: +0.089 (p 0.00046)
* secondary, significantly worse: stall events vs robustmpc: +0.155 (p 2.4e-08)
* secondary, significantly worse: sessions with a stall vs bola: +0.056 (p 5.6e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.110 (p 4.1e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.048 (p 0.0016)
* secondary, significantly worse: longest stall s vs bola: +0.797 (p 1.3e-10)
* secondary, significantly worse: longest stall s vs festive: +0.966 (p 1.2e-09)
* secondary, significantly worse: longest stall s vs robustmpc: +0.172 (p 7.2e-22)
* secondary, significantly worse: switches vs dashjs_throughput: +4.937 (p 1.5e-120)
* secondary, significantly worse: switches vs bola: +0.354 (p 0.032)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.514 (p 1.1e-11)
* secondary, significantly worse: switches vs hlsjs: +9.553 (p 8.3e-136)
* secondary, significantly worse: switches vs festive: +8.378 (p 1.1e-141)
* secondary, significantly worse: switches vs robustmpc: +4.629 (p 5.9e-104)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.323 (p 1.1e-123)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.558 (p 8.3e-136)
* secondary, significantly worse: smoothness penalty vs festive: +0.646 (p 5.9e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.334 (p 5.8e-122)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.149 (p 7.4e-103)
* secondary, significantly worse: oscillations vs hlsjs: +4.598 (p 7.9e-130)
* secondary, significantly worse: oscillations vs festive: +4.510 (p 1.1e-129)
* secondary, significantly worse: oscillations vs robustmpc: +3.548 (p 2.8e-117)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.290 (p 2.9e-18)
* secondary, significantly worse: QoE mu 50 vs bola: -0.039 (p 2.5e-30)
* secondary, worse mean (n.s.): stall events vs festive: +0.015 (p 0.061)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.016 (p 0.26)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.028 (p 0.3)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.247 (p 1)

### all / cz0_ev16_tr05: failed checks

* mean easy vs bba0: tie (-0.030, p 0.85)
* per-session easy vs bba0: won 21/37, median +0.061, p 0.77
* scenario ireland_5g:static per-session vs dashjs_throughput: won 12/41, median -0.905
* scenario ireland_5g:static per-session vs bba0: won 14/41, median -0.224
* scenario ireland_5g:static per-session vs hlsjs: won 14/41, median -0.436
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.027
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 16/37, median -0.192
* scenario ireland_5g:driving per-session vs bba0: won 10/37, median -1.094
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.083
* scenario norway_3g:tram per-session vs bola: won 43/107, median -0.041
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.853
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.012
* scenario ireland_4g:static_A per-session vs bola: won 18/50, median -0.042
* scenario belgium_4g:bus: 13.831 vs best competitor 13.966
* scenario belgium_4g:tram: 10.856 vs best competitor 10.857
* scenario ireland_5g:static: 10.934 vs best competitor 11.180
* scenario ireland_5g:driving: 5.179 vs best competitor 5.205
* scenario norway_3g:car: 0.507 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.278 vs best competitor 11.309
* scenario belgium_4g:foot: 12.291 vs best competitor 12.498
* scenario belgium_4g:train: 6.885 vs best competitor 7.680
* scenario ireland_4g:static_B: 14.261 vs best competitor 14.307
* scenario ireland_4g:pedestrian_B: 8.807 vs best competitor 9.200
* scenario ireland_4g:static_A: 1.818 vs best competitor 1.853
* scenario ireland_4g:train_B: -0.790 vs best competitor 0.596
* secondary, significantly worse: switches vs dashjs_throughput: +6.023 (p 8.4e-136)
* secondary, significantly worse: switches vs bola: +1.439 (p 1.2e-12)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.600 (p 7e-33)
* secondary, significantly worse: switches vs hlsjs: +10.638 (p 7.4e-140)
* secondary, significantly worse: switches vs festive: +9.463 (p 1.6e-142)
* secondary, significantly worse: switches vs robustmpc: +5.714 (p 3.3e-127)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.378 (p 2.9e-136)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.613 (p 7.4e-140)
* secondary, significantly worse: smoothness penalty vs festive: +0.702 (p 3.7e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.389 (p 7.3e-135)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.984 (p 7.9e-121)
* secondary, significantly worse: oscillations vs bola: +0.676 (p 1.6e-05)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.863 (p 3.9e-07)
* secondary, significantly worse: oscillations vs hlsjs: +5.433 (p 9.9e-137)
* secondary, significantly worse: oscillations vs festive: +5.345 (p 1.3e-136)
* secondary, significantly worse: oscillations vs robustmpc: +4.383 (p 8.5e-130)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.329 (p 2e-34)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.789 (p 2.4e-79)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.020 (p 0.038)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.628 (p 3.6e-18)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.132 (p 0.066)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.029 (p 0.21)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.299 (p 0.44)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.010 (p 0.47)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.143 (p 1)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.311 (p 0.14)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.006 (p 0.57)
* secondary, worse mean (n.s.): log QoE vs bola: -0.001 (p 0.061)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 31 | 2 |
| cz0 | 3.714 | 10.524 | 5.100 | 1.121 | 7/10 | 9 | 30 | 4 |
| czm4 | 0.874 | 4.594 | 1.778 | -0.740 | 0/10 | 99 | 43 | 0 |
| ev48 | 4.069 | 11.562 | 5.523 | 1.311 | 8/10 | 2 | 29 | 3 |
| cev48 | 4.056 | 11.565 | 5.515 | 1.290 | 8/10 | 2 | 28 | 2 |
| tr05 | 3.997 | 11.548 | 5.498 | 1.171 | 8/10 | 3 | 30 | 2 |
| tr1 | 4.076 | 11.443 | 5.522 | 1.343 | 8/10 | 3 | 27 | 2 |
| co | 3.872 | 11.217 | 5.563 | 0.813 | 6/10 | 12 | 27 | 3 |
| co_ev16 | 3.734 | 10.837 | 5.368 | 0.777 | 6/10 | 15 | 21 | 8 |
| cz2_ev16 | 3.878 | 11.332 | 5.456 | 0.959 | 8/10 | 4 | 29 | 1 |
| cz0_ev16_tr05 | 3.710 | 10.486 | 5.106 | 1.108 | 6/10 | 10 | 21 | 7 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | cz0 | czm4 | ev48 | cev48 | tr05 | tr1 | co | co_ev16 | cz2_ev16 | cz0_ev16_tr05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 6.564 | 4.597 | 2.947 | 5.513 | 5.753 | 5.930 | 5.240 | 5.146 | 4.531 | 5.761 | 4.396 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.120 | 0.663 | 0.341 | 0.876 | 0.931 | 0.942 | 0.837 | 0.742 | 0.585 | 0.802 | 0.590 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.539 | 0.275 | 0.076 | 0.446 | 0.446 | 0.478 | 0.415 | 0.315 | 0.231 | 0.371 | 0.249 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 4.745 | 3.364 | 2.216 | 4.076 | 4.201 | 4.392 | 3.970 | 3.676 | 3.254 | 4.146 | 3.331 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 11.041 | 14.773 | 16.159 | 11.876 | 11.637 | 10.163 | 9.444 | 10.903 | 11.132 | 12.407 | 13.554 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.741 | 0.998 | 0.636 | 0.773 | 0.766 | 0.654 | 0.592 | 0.654 | 0.648 | 0.830 | 0.877 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.839 | 6.668 | 7.392 | 4.444 | 4.273 | 3.266 | 2.764 | 3.453 | 3.551 | 4.827 | 5.736 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 7.382 | 6.708 | 2.968 | 7.139 | 7.197 | 7.084 | 6.875 | 6.702 | 6.357 | 7.085 | 6.519 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 3.042 | 3.024 | 2.475 | 3.039 | 3.053 | 3.047 | 3.036 | 2.976 | 2.949 | 3.067 | 3.028 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -1.607 | -0.530 | -2.225 | -0.810 | -0.990 | -1.172 | -0.614 | -0.753 | -0.464 | -1.173 | -0.395 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 2.282 | 2.227 | 1.370 | 2.260 | 2.276 | 2.291 | 2.301 | 2.179 | 2.139 | 2.262 | 2.228 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 3.260 | 2.716 | 0.237 | 3.295 | 3.289 | 3.342 | 3.484 | 3.218 | 3.086 | 3.049 | 2.833 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 1.777 | 0.721 | -1.035 | 1.749 | 1.756 | 2.034 | 2.300 | 1.909 | 1.791 | 1.389 | 1.079 |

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

### irish4g / cz0: failed checks

* mean easy vs bba0: tie (-0.104, p 0.63)
* per-session easy vs bba0: won 14/26, median +0.163, p 0.53
* mean hard vs bola: tie (+0.263, p 0.076)
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.719
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.031
* scenario ireland_4g:static_A per-session vs bola: won 20/50, median -0.035
* scenario ireland_4g:pedestrian_B: 8.843 vs best competitor 9.200
* scenario ireland_4g:static_A: 1.808 vs best competitor 1.853
* scenario ireland_4g:train_B: -0.633 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.704 (p 0.00082)
* secondary, significantly worse: rebuffer s vs festive: +0.607 (p 0.0085)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.784 (p 0.0023)
* secondary, significantly worse: stall events vs robustmpc: +0.097 (p 0.0095)
* secondary, significantly worse: sessions with a stall vs festive: +0.080 (p 5e-06)
* secondary, significantly worse: longest stall s vs bola: +0.435 (p 0.003)
* secondary, significantly worse: longest stall s vs festive: +0.590 (p 0.001)
* secondary, significantly worse: switches vs dashjs_throughput: +7.258 (p 1.6e-93)
* secondary, significantly worse: switches vs bola: +2.141 (p 2.1e-14)
* secondary, significantly worse: switches vs dashjs_dynamic: +3.422 (p 1.3e-29)
* secondary, significantly worse: switches vs hlsjs: +12.495 (p 7.9e-95)
* secondary, significantly worse: switches vs festive: +11.368 (p 3e-96)
* secondary, significantly worse: switches vs robustmpc: +7.110 (p 1.4e-91)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.552 (p 1.6e-95)
* secondary, significantly worse: smoothness penalty vs bola: +0.002 (p 0.015)
* secondary, significantly worse: smoothness penalty vs dashjs_dynamic: +0.030 (p 0.00038)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.845 (p 1.2e-94)
* secondary, significantly worse: smoothness penalty vs festive: +0.943 (p 2.7e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.567 (p 5.1e-94)
* secondary, significantly worse: oscillations vs dashjs_throughput: +4.964 (p 7.1e-87)
* secondary, significantly worse: oscillations vs bola: +1.163 (p 8.9e-08)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.351 (p 8.1e-09)
* secondary, significantly worse: oscillations vs hlsjs: +6.549 (p 3.8e-94)
* secondary, significantly worse: oscillations vs festive: +6.478 (p 3.8e-94)
* secondary, significantly worse: oscillations vs robustmpc: +5.481 (p 9.7e-93)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.120 (p 0.0038)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.641 (p 6.9e-35)
* secondary, significantly worse: QoE, switch weight 2 vs robustmpc: -0.013 (p 0.019)
* secondary, significantly worse: QoE, switch weight 4 vs dashjs_throughput: -0.026 (p 0.0065)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -1.146 (p 2e-37)
* secondary, worse mean (n.s.): stall events vs bola: +0.039 (p 0.092)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.005 (p 0.74)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.027 (p 0.058)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.016 (p 0.28)

### irish4g / czm4: failed checks

* mean pooled vs dashjs_throughput: WORSE (-1.210, p 2.9e-09)
* per-session pooled vs dashjs_throughput: won 212/590, median -1.121, p 8e-15
* mean pooled vs bola: WORSE (-2.258, p 7.4e-58)
* per-session pooled vs bola: won 69/590, median -2.101, p 1.3e-64
* mean pooled vs dashjs_dynamic: WORSE (-0.762, p 1.7e-05)
* per-session pooled vs dashjs_dynamic: won 199/590, median -0.973, p 2.1e-15
* per-session pooled vs bba0: won 246/590, median -1.912, p 0.21
* per-session pooled vs hlsjs: won 280/590, median -0.089, p 0.64
* mean pooled vs robustmpc: WORSE (-2.286, p 1.1e-43)
* per-session pooled vs robustmpc: won 97/590, median -1.640, p 1.5e-55
* mean easy vs dashjs_throughput: WORSE (-5.223, p 3.5e-13)
* per-session easy vs dashjs_throughput: won 0/26, median -4.679, p 4.6e-08
* mean easy vs bola: WORSE (-4.413, p 1e-15)
* per-session easy vs bola: won 0/26, median -4.218, p 4.6e-08
* mean easy vs dashjs_dynamic: WORSE (-3.698, p 9.3e-13)
* per-session easy vs dashjs_dynamic: won 0/26, median -3.418, p 4.6e-08
* mean easy vs bba0: WORSE (-6.034, p 9.7e-19)
* per-session easy vs bba0: won 0/26, median -6.140, p 4.6e-08
* mean easy vs hlsjs: WORSE (-3.926, p 1.8e-05)
* per-session easy vs hlsjs: won 4/26, median -3.103, p 2.8e-05
* mean easy vs robustmpc: WORSE (-4.919, p 9.8e-15)
* per-session easy vs robustmpc: won 0/26, median -5.181, p 4.6e-08
* mean medium vs dashjs_throughput: WORSE (-1.612, p 1.5e-08)
* per-session medium vs dashjs_throughput: won 102/323, median -2.048, p 8.8e-12
* mean medium vs bola: WORSE (-2.578, p 1.2e-37)
* per-session medium vs bola: won 38/323, median -2.704, p 3.6e-38
* mean medium vs dashjs_dynamic: WORSE (-1.020, p 2.8e-05)
* per-session medium vs dashjs_dynamic: won 92/323, median -1.582, p 1.7e-11
* mean medium vs bba0: tie (+0.087, p 0.87)
* per-session medium vs bba0: won 109/323, median -3.310, p 7.5e-05
* per-session medium vs hlsjs: won 157/323, median -0.040, p 0.86
* mean medium vs robustmpc: WORSE (-2.727, p 7.7e-34)
* per-session medium vs robustmpc: won 50/323, median -2.306, p 2.3e-33
* mean hard vs dashjs_throughput: tie (-0.238, p 0.45)
* per-session hard vs dashjs_throughput: won 110/241, median -0.275, p 0.058
* mean hard vs bola: WORSE (-1.598, p 1e-15)
* per-session hard vs bola: won 31/241, median -1.502, p 1.9e-23
* mean hard vs dashjs_dynamic: tie (-0.099, p 0.74)
* per-session hard vs dashjs_dynamic: won 107/241, median -0.289, p 0.023
* per-session hard vs hlsjs: won 119/241, median -0.004, p 0.49
* per-session hard vs festive: won 115/241, median -0.129, p 0.001
* mean hard vs robustmpc: WORSE (-1.411, p 1.6e-08)
* per-session hard vs robustmpc: won 47/241, median -0.867, p 3.8e-19
* scenario ireland_4g:pedestrian_B per-session vs dashjs_throughput: won 0/18, median -4.198
* scenario ireland_4g:pedestrian_B per-session vs bola: won 0/18, median -4.065
* scenario ireland_4g:pedestrian_B per-session vs dashjs_dynamic: won 0/18, median -3.138
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 0/18, median -6.077
* scenario ireland_4g:pedestrian_B per-session vs hlsjs: won 3/18, median -3.103
* scenario ireland_4g:pedestrian_B per-session vs robustmpc: won 0/18, median -4.307
* scenario ireland_4g:bus_B per-session vs dashjs_throughput: won 1/12, median -3.169
* scenario ireland_4g:bus_B per-session vs bola: won 0/12, median -3.068
* scenario ireland_4g:bus_B per-session vs dashjs_dynamic: won 1/12, median -1.991
* scenario ireland_4g:bus_B per-session vs bba0: won 3/12, median -4.339
* scenario ireland_4g:bus_B per-session vs hlsjs: won 5/12, median -0.220
* scenario ireland_4g:bus_B per-session vs robustmpc: won 0/12, median -3.455
* scenario ireland_4g:car_B per-session vs dashjs_throughput: won 10/75, median -5.642
* scenario ireland_4g:car_B per-session vs bola: won 4/75, median -4.398
* scenario ireland_4g:car_B per-session vs dashjs_dynamic: won 7/75, median -3.454
* scenario ireland_4g:car_B per-session vs bba0: won 11/75, median -5.894
* scenario ireland_4g:car_B per-session vs hlsjs: won 24/75, median -2.835
* scenario ireland_4g:car_B per-session vs robustmpc: won 5/75, median -4.648
* scenario ireland_4g:car_A per-session vs dashjs_throughput: won 91/236, median -0.886
* scenario ireland_4g:car_A per-session vs bola: won 34/236, median -2.162
* scenario ireland_4g:car_A per-session vs dashjs_dynamic: won 84/236, median -0.768
* scenario ireland_4g:car_A per-session vs bba0: won 95/236, median -1.912
* scenario ireland_4g:car_A per-session vs robustmpc: won 45/236, median -1.747
* scenario ireland_4g:bus_A per-session vs dashjs_throughput: won 8/17, median -0.350
* scenario ireland_4g:bus_A per-session vs bola: won 2/17, median -1.643
* scenario ireland_4g:bus_A per-session vs dashjs_dynamic: won 8/17, median -0.350
* scenario ireland_4g:bus_A per-session vs festive: won 8/17, median -0.208
* scenario ireland_4g:bus_A per-session vs robustmpc: won 4/17, median -0.984
* scenario ireland_4g:static_A per-session vs bola: won 0/50, median -1.068
* scenario ireland_4g:static_A per-session vs hlsjs: won 18/50, median -0.135
* scenario ireland_4g:static_A per-session vs festive: won 8/50, median -0.680
* scenario ireland_4g:static_A per-session vs robustmpc: won 2/50, median -0.826
* scenario ireland_4g:train_B per-session vs dashjs_throughput: won 7/18, median -0.624
* scenario ireland_4g:train_B per-session vs bola: won 3/18, median -1.539
* scenario ireland_4g:train_B per-session vs dashjs_dynamic: won 6/18, median -0.883
* scenario ireland_4g:train_B per-session vs hlsjs: won 8/18, median -0.087
* scenario ireland_4g:train_B per-session vs robustmpc: won 4/18, median -0.757
* scenario ireland_4g:pedestrian_A per-session vs dashjs_throughput: won 45/114, median -0.761
* scenario ireland_4g:pedestrian_A per-session vs bola: won 16/114, median -1.818
* scenario ireland_4g:pedestrian_A per-session vs dashjs_dynamic: won 44/114, median -0.687
* scenario ireland_4g:pedestrian_A per-session vs bba0: won 51/114, median -0.988
* scenario ireland_4g:pedestrian_A per-session vs robustmpc: won 21/114, median -1.276
* scenario ireland_4g:train_A per-session vs dashjs_throughput: won 19/42, median -0.143
* scenario ireland_4g:train_A per-session vs bola: won 10/42, median -1.619
* scenario ireland_4g:train_A per-session vs dashjs_dynamic: won 18/42, median -0.225
* scenario ireland_4g:train_A per-session vs robustmpc: won 16/42, median -0.617
* scenario ireland_4g:static_B: 8.301 vs best competitor 14.307
* scenario ireland_4g:pedestrian_B: 2.947 vs best competitor 9.200
* scenario ireland_4g:bus_B: 2.234 vs best competitor 6.030
* scenario ireland_4g:car_B: 3.512 vs best competitor 7.943
* scenario ireland_4g:car_A: 1.204 vs best competitor 3.445
* scenario ireland_4g:bus_A: 1.075 vs best competitor 2.701
* scenario ireland_4g:static_A: 0.549 vs best competitor 1.853
* scenario ireland_4g:train_B: -2.469 vs best competitor 0.596
* scenario ireland_4g:pedestrian_A: 0.681 vs best competitor 2.646
* scenario ireland_4g:train_A: -6.124 vs best competitor -5.340
* secondary, significantly worse: switches vs dashjs_throughput: +8.644 (p 1.6e-86)
* secondary, significantly worse: switches vs bola: +3.527 (p 5e-35)
* secondary, significantly worse: switches vs dashjs_dynamic: +4.808 (p 3.2e-53)
* secondary, significantly worse: switches vs hlsjs: +13.881 (p 2.2e-96)
* secondary, significantly worse: switches vs festive: +12.754 (p 1.4e-95)
* secondary, significantly worse: switches vs robustmpc: +8.497 (p 7.2e-92)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.191 (p 1.5e-12)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.484 (p 1e-95)
* secondary, significantly worse: smoothness penalty vs festive: +0.581 (p 2e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.206 (p 2.2e-32)
* secondary, significantly worse: oscillations vs dashjs_throughput: +5.688 (p 1.8e-89)
* secondary, significantly worse: oscillations vs bola: +1.886 (p 1.1e-18)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +2.075 (p 6.5e-21)
* secondary, significantly worse: oscillations vs hlsjs: +7.273 (p 1.2e-95)
* secondary, significantly worse: oscillations vs festive: +7.202 (p 1.8e-95)
* secondary, significantly worse: oscillations vs robustmpc: +6.205 (p 1.8e-93)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -3.860 (p 2e-95)
* secondary, significantly worse: bitrate Mb/s vs bola: -2.926 (p 2.7e-93)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -3.440 (p 1.3e-94)
* secondary, significantly worse: bitrate Mb/s vs bba0: -4.381 (p 2.2e-96)
* secondary, significantly worse: bitrate Mb/s vs hlsjs: -2.475 (p 5.7e-52)
* secondary, significantly worse: bitrate Mb/s vs robustmpc: -2.584 (p 1.6e-86)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.576 (p 2.6e-79)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.500 (p 4.7e-86)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.565 (p 1.2e-80)
* secondary, significantly worse: P.1203 O46 MOS vs bba0: -0.445 (p 3.4e-37)
* secondary, significantly worse: P.1203 O46 MOS vs hlsjs: -0.293 (p 7.2e-22)
* secondary, significantly worse: P.1203 O46 MOS vs robustmpc: -0.417 (p 6.8e-75)
* secondary, significantly worse: QoE mu 50 vs bola: -1.602 (p 2.3e-39)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -1.216 (p 6.5e-20)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.814 (p 5.8e-74)
* secondary, significantly worse: log QoE vs bola: -0.844 (p 1.7e-89)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.756 (p 1.2e-76)
* secondary, significantly worse: log QoE vs hlsjs: -0.229 (p 6.5e-20)
* secondary, significantly worse: log QoE vs robustmpc: -0.792 (p 3.5e-86)
* secondary, significantly worse: QoE, switch weight 2 vs dashjs_throughput: -1.400 (p 1.5e-15)
* secondary, significantly worse: QoE, switch weight 2 vs bola: -1.899 (p 1.6e-58)
* secondary, significantly worse: QoE, switch weight 2 vs dashjs_dynamic: -0.430 (p 1.9e-09)
* secondary, significantly worse: QoE, switch weight 2 vs robustmpc: -2.491 (p 2.1e-57)
* secondary, significantly worse: QoE, switch weight 4 vs dashjs_throughput: -1.782 (p 8.2e-16)
* secondary, significantly worse: QoE, switch weight 4 vs bola: -1.180 (p 1.1e-24)
* secondary, significantly worse: QoE, switch weight 4 vs hlsjs: -0.078 (p 6.9e-10)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -2.902 (p 7.7e-59)

### irish4g / ev48: failed checks

* scenario ireland_4g:train_B: -0.084 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.775 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.621 (p 9.9e-18)
* secondary, significantly worse: rebuffer s vs festive: +1.523 (p 4.1e-14)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.700 (p 2.5e-19)
* secondary, significantly worse: stall events vs bola: +0.253 (p 3.5e-14)
* secondary, significantly worse: stall events vs festive: +0.203 (p 4.7e-09)
* secondary, significantly worse: stall events vs robustmpc: +0.310 (p 6.5e-18)
* secondary, significantly worse: sessions with a stall vs bola: +0.176 (p 2.5e-18)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.120 (p 7.1e-10)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.054 (p 0.0082)
* secondary, significantly worse: sessions with a stall vs festive: +0.251 (p 5.2e-28)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.163 (p 4.3e-15)
* secondary, significantly worse: longest stall s vs bola: +1.146 (p 5.6e-16)
* secondary, significantly worse: longest stall s vs festive: +1.302 (p 1.3e-14)
* secondary, significantly worse: longest stall s vs robustmpc: +0.395 (p 4.8e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +4.361 (p 3e-72)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.525 (p 0.028)
* secondary, significantly worse: switches vs hlsjs: +9.598 (p 3.3e-90)
* secondary, significantly worse: switches vs festive: +8.471 (p 1e-95)
* secondary, significantly worse: switches vs robustmpc: +4.214 (p 2.4e-59)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.328 (p 1e-78)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.621 (p 2.2e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.719 (p 2.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.343 (p 1.5e-76)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.741 (p 1.3e-60)
* secondary, significantly worse: oscillations vs hlsjs: +4.325 (p 8.1e-86)
* secondary, significantly worse: oscillations vs festive: +4.254 (p 3.2e-86)
* secondary, significantly worse: oscillations vs robustmpc: +3.258 (p 4.1e-74)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.210 (p 2.6e-06)
* secondary, significantly worse: QoE mu 50 vs bola: -0.187 (p 9.5e-11)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.013 (p 0.33)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.001 (p 0.85)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.119 (p 0.25)

### irish4g / cev48: failed checks

* scenario ireland_4g:train_B: -0.342 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.842 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.861 (p 1.7e-20)
* secondary, significantly worse: rebuffer s vs festive: +1.763 (p 2.5e-15)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.941 (p 1.1e-21)
* secondary, significantly worse: stall events vs bola: +0.307 (p 9.1e-18)
* secondary, significantly worse: stall events vs festive: +0.258 (p 3.9e-11)
* secondary, significantly worse: stall events vs robustmpc: +0.364 (p 9.8e-21)
* secondary, significantly worse: sessions with a stall vs bola: +0.176 (p 2.3e-18)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.120 (p 6.9e-10)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.054 (p 0.0081)
* secondary, significantly worse: sessions with a stall vs festive: +0.251 (p 5.1e-28)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.163 (p 4.1e-15)
* secondary, significantly worse: longest stall s vs bola: +1.272 (p 1.2e-18)
* secondary, significantly worse: longest stall s vs festive: +1.427 (p 6.4e-17)
* secondary, significantly worse: longest stall s vs robustmpc: +0.521 (p 0.00025)
* secondary, significantly worse: switches vs dashjs_throughput: +4.122 (p 1.9e-69)
* secondary, significantly worse: switches vs hlsjs: +9.359 (p 3.3e-90)
* secondary, significantly worse: switches vs festive: +8.232 (p 1.1e-95)
* secondary, significantly worse: switches vs robustmpc: +3.975 (p 3e-57)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.321 (p 6.3e-78)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.614 (p 2.2e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.712 (p 2.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.336 (p 2.3e-75)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.569 (p 3.1e-57)
* secondary, significantly worse: oscillations vs hlsjs: +4.154 (p 7.9e-86)
* secondary, significantly worse: oscillations vs festive: +4.083 (p 4.4e-86)
* secondary, significantly worse: oscillations vs robustmpc: +3.086 (p 1.9e-72)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.152 (p 0.00016)
* secondary, significantly worse: QoE mu 50 vs bola: -0.367 (p 3.1e-09)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.286 (p 0.15)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.111 (p 0.093)

### irish4g / tr05: failed checks

* mean hard vs bola: tie (+0.313, p 0.11)
* scenario ireland_4g:train_B: -0.701 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.225 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.038 (p 4.8e-23)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.126 (p 0.036)
* secondary, significantly worse: rebuffer s vs festive: +1.941 (p 3.9e-16)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.118 (p 4.2e-24)
* secondary, significantly worse: stall events vs bola: +0.319 (p 1.5e-19)
* secondary, significantly worse: stall events vs festive: +0.269 (p 2e-12)
* secondary, significantly worse: stall events vs robustmpc: +0.376 (p 4.7e-23)
* secondary, significantly worse: sessions with a stall vs bola: +0.208 (p 2.3e-23)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.153 (p 2.3e-14)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.086 (p 2.5e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.283 (p 5.2e-33)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.195 (p 1.1e-19)
* secondary, significantly worse: longest stall s vs bola: +1.463 (p 2.4e-19)
* secondary, significantly worse: longest stall s vs festive: +1.618 (p 6.2e-17)
* secondary, significantly worse: longest stall s vs robustmpc: +0.712 (p 0.0014)
* secondary, significantly worse: switches vs dashjs_throughput: +2.647 (p 8.1e-49)
* secondary, significantly worse: switches vs hlsjs: +7.885 (p 4.4e-90)
* secondary, significantly worse: switches vs festive: +6.758 (p 4.4e-94)
* secondary, significantly worse: switches vs robustmpc: +2.500 (p 1.9e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.209 (p 9e-61)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.502 (p 7.3e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.600 (p 3.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.224 (p 4.2e-62)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.563 (p 1e-34)
* secondary, significantly worse: oscillations vs hlsjs: +3.147 (p 7.7e-81)
* secondary, significantly worse: oscillations vs festive: +3.076 (p 8.5e-81)
* secondary, significantly worse: oscillations vs robustmpc: +2.080 (p 1.3e-54)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.265 (p 2.8e-08)
* secondary, significantly worse: QoE mu 50 vs bola: -0.549 (p 3.4e-08)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.163 (p 2.1e-15)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.027 (p 0.12)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.6)

### irish4g / tr1: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.016
* scenario ireland_4g:train_B: -0.282 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.589 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.348 (p 8.1e-14)
* secondary, significantly worse: rebuffer s vs festive: +1.250 (p 3.5e-09)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.427 (p 1.2e-14)
* secondary, significantly worse: stall events vs bola: +0.214 (p 2e-11)
* secondary, significantly worse: stall events vs festive: +0.164 (p 9.8e-07)
* secondary, significantly worse: stall events vs robustmpc: +0.271 (p 8.6e-15)
* secondary, significantly worse: sessions with a stall vs bola: +0.146 (p 9.2e-15)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.090 (p 2.9e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.220 (p 5.8e-23)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.132 (p 6.6e-12)
* secondary, significantly worse: longest stall s vs bola: +1.041 (p 8.4e-14)
* secondary, significantly worse: longest stall s vs festive: +1.196 (p 6.7e-12)
* secondary, significantly worse: longest stall s vs robustmpc: +0.290 (p 3e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +1.929 (p 2e-35)
* secondary, significantly worse: switches vs hlsjs: +7.166 (p 1.3e-89)
* secondary, significantly worse: switches vs festive: +6.039 (p 3.1e-93)
* secondary, significantly worse: switches vs robustmpc: +1.781 (p 1.4e-20)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.146 (p 7.4e-43)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.440 (p 1.3e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.537 (p 6.8e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.161 (p 4.5e-44)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.061 (p 3e-20)
* secondary, significantly worse: oscillations vs hlsjs: +2.646 (p 7e-77)
* secondary, significantly worse: oscillations vs festive: +2.575 (p 9.3e-78)
* secondary, significantly worse: oscillations vs robustmpc: +1.578 (p 1.2e-38)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.474 (p 4.6e-17)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.015 (p 0.031)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.024 (p 0.23)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.004 (p 0.4)

### irish4g / co: failed checks

* mean hard vs bola: tie (-0.044, p 0.9)
* per-session hard vs bola: won 115/241, median -0.084, p 0.012
* mean hard vs robustmpc: tie (+0.142, p 0.73)
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.267
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.388
* scenario ireland_4g:static_A per-session vs festive: won 17/50, median -0.147
* scenario ireland_4g:static_A per-session vs robustmpc: won 19/50, median -0.131
* scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.193
* scenario ireland_4g:bus_A: 2.590 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.509 vs best competitor 1.853
* scenario ireland_4g:train_B: -0.757 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.421 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.254 (p 2.3e-05)
* secondary, significantly worse: rebuffer s vs festive: +1.157 (p 0.0023)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.334 (p 8.4e-05)
* secondary, significantly worse: stall events vs bola: +0.119 (p 0.0004)
* secondary, significantly worse: stall events vs festive: +0.069 (p 0.0076)
* secondary, significantly worse: stall events vs robustmpc: +0.176 (p 1.7e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.046 (p 0.016)
* secondary, significantly worse: sessions with a stall vs festive: +0.120 (p 1e-08)
* secondary, significantly worse: longest stall s vs bola: +0.746 (p 8.2e-07)
* secondary, significantly worse: longest stall s vs festive: +0.902 (p 5.7e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.388 (p 1.4e-66)
* secondary, significantly worse: switches vs hlsjs: +8.625 (p 8.6e-91)
* secondary, significantly worse: switches vs festive: +7.498 (p 3.2e-95)
* secondary, significantly worse: switches vs robustmpc: +3.241 (p 7.9e-52)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.209 (p 6.5e-58)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.502 (p 4.9e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.599 (p 4.3e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.224 (p 2.5e-60)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.749 (p 5.2e-43)
* secondary, significantly worse: oscillations vs hlsjs: +3.334 (p 1.1e-83)
* secondary, significantly worse: oscillations vs festive: +3.263 (p 5.8e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.266 (p 1.5e-60)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.125 (p 4.2e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.646 (p 4e-23)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.075 (p 1.6e-17)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.064 (p 3.6e-17)
* secondary, significantly worse: QoE mu 50 vs bola: -0.130 (p 1.2e-12)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.032 (p 0.075)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.005 (p 0.16)
* secondary, worse mean (n.s.): log QoE vs bola: -0.035 (p 0.78)

### irish4g / co_ev16: failed checks

* mean easy vs bba0: tie (+0.209, p 0.4)
* per-session easy vs bba0: won 15/26, median +0.265, p 0.45
* mean hard vs bola: tie (-0.081, p 0.82)
* per-session hard vs bola: won 108/241, median -0.118, p 0.18
* mean hard vs robustmpc: tie (+0.105, p 0.81)
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.320
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.343
* scenario ireland_4g:static_A per-session vs bola: won 4/50, median -0.467
* scenario ireland_4g:static_A per-session vs festive: won 15/50, median -0.201
* scenario ireland_4g:static_A per-session vs robustmpc: won 16/50, median -0.223
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.226
* scenario ireland_4g:pedestrian_B: 9.174 vs best competitor 9.200
* scenario ireland_4g:static_A: 1.442 vs best competitor 1.853
* scenario ireland_4g:train_B: -0.738 vs best competitor 0.596
* scenario ireland_4g:pedestrian_A: 2.593 vs best competitor 2.646
* secondary, significantly worse: switches vs dashjs_throughput: +3.617 (p 1.1e-70)
* secondary, significantly worse: switches vs hlsjs: +8.854 (p 3.7e-92)
* secondary, significantly worse: switches vs festive: +7.727 (p 8.4e-95)
* secondary, significantly worse: switches vs robustmpc: +3.469 (p 5.3e-57)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.202 (p 4.2e-56)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.495 (p 2.8e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.593 (p 1.1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.217 (p 3.2e-62)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.847 (p 1.1e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.432 (p 3.3e-87)
* secondary, significantly worse: oscillations vs festive: +3.361 (p 1.5e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.364 (p 7.7e-64)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.471 (p 1.8e-54)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.051 (p 0.00018)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.992 (p 1.2e-43)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.102 (p 6.8e-25)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.027 (p 0.0031)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.091 (p 2.4e-26)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.045 (p 5.7e-08)
* secondary, significantly worse: log QoE vs bola: -0.075 (p 0.0079)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.076 (p 0.0032)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.639 (p 1)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.541 (p 1)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.718 (p 0.26)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.019 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.036 (p 0.066)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.325 (p 0.42)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.481 (p 0.29)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.023 (p 0.35)

### irish4g / cz2_ev16: failed checks

* mean hard vs bola: tie (+0.101, p 0.79)
* mean hard vs robustmpc: tie (+0.287, p 0.46)
* scenario ireland_4g:train_B: -0.397 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.697 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.869 (p 6.7e-13)
* secondary, significantly worse: rebuffer s vs festive: +1.771 (p 2.7e-10)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.948 (p 8.8e-14)
* secondary, significantly worse: stall events vs bola: +0.178 (p 5e-08)
* secondary, significantly worse: stall events vs festive: +0.129 (p 5.3e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.236 (p 3.8e-11)
* secondary, significantly worse: sessions with a stall vs bola: +0.102 (p 7.2e-09)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.046 (p 0.0076)
* secondary, significantly worse: sessions with a stall vs festive: +0.176 (p 4.3e-18)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.088 (p 2.5e-06)
* secondary, significantly worse: longest stall s vs bola: +1.217 (p 2.4e-13)
* secondary, significantly worse: longest stall s vs festive: +1.372 (p 8.1e-13)
* secondary, significantly worse: longest stall s vs robustmpc: +0.466 (p 2.7e-10)
* secondary, significantly worse: switches vs dashjs_throughput: +4.892 (p 2.4e-81)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.056 (p 3.6e-05)
* secondary, significantly worse: switches vs hlsjs: +10.129 (p 8.5e-93)
* secondary, significantly worse: switches vs festive: +9.002 (p 6.5e-96)
* secondary, significantly worse: switches vs robustmpc: +4.744 (p 7.9e-72)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.384 (p 2.3e-87)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.677 (p 5.8e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.775 (p 2.4e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.399 (p 1.1e-85)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.124 (p 7.5e-69)
* secondary, significantly worse: oscillations vs hlsjs: +4.708 (p 6.3e-89)
* secondary, significantly worse: oscillations vs festive: +4.637 (p 3.8e-89)
* secondary, significantly worse: oscillations vs robustmpc: +3.641 (p 2.7e-81)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.264 (p 4e-08)
* secondary, significantly worse: QoE mu 50 vs bola: -0.550 (p 1.2e-14)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.164 (p 3.5e-23)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.478 (p 0.12)

### irish4g / cz0_ev16_tr05: failed checks

* mean easy vs bba0: tie (-0.143, p 0.48)
* per-session easy vs bba0: won 14/26, median +0.082, p 0.39
* mean hard vs bola: tie (+0.250, p 0.092)
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.853
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.012
* scenario ireland_4g:static_A per-session vs bola: won 18/50, median -0.042
* scenario ireland_4g:static_B: 14.261 vs best competitor 14.307
* scenario ireland_4g:pedestrian_B: 8.807 vs best competitor 9.200
* scenario ireland_4g:static_A: 1.818 vs best competitor 1.853
* scenario ireland_4g:train_B: -0.790 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.054 (p 0.0012)
* secondary, significantly worse: longest stall s vs festive: +0.557 (p 0.0096)
* secondary, significantly worse: switches vs dashjs_throughput: +6.039 (p 1e-91)
* secondary, significantly worse: switches vs bola: +0.922 (p 5.8e-05)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.203 (p 4.4e-17)
* secondary, significantly worse: switches vs hlsjs: +11.276 (p 1.7e-94)
* secondary, significantly worse: switches vs festive: +10.149 (p 3.2e-96)
* secondary, significantly worse: switches vs robustmpc: +5.892 (p 9.4e-88)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.431 (p 4.2e-94)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.725 (p 1.7e-94)
* secondary, significantly worse: smoothness penalty vs festive: +0.822 (p 3.2e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.446 (p 6.4e-93)
* secondary, significantly worse: oscillations vs dashjs_throughput: +4.032 (p 5.7e-82)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.419 (p 0.034)
* secondary, significantly worse: oscillations vs hlsjs: +5.617 (p 2.6e-93)
* secondary, significantly worse: oscillations vs festive: +5.546 (p 3.2e-93)
* secondary, significantly worse: oscillations vs robustmpc: +4.549 (p 4.4e-90)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.309 (p 1.6e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.830 (p 1.2e-48)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.023 (p 0.016)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.788 (p 1.1e-20)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.504 (p 0.32)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.407 (p 0.37)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.584 (p 0.24)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.024 (p 0.51)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.402 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs bola: +0.231 (p 0.15)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.012 (p 0.097)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 14/14 | 0 | 14 | 12 |
| cz0 | 2.829 | 13.813 | 3.402 | 0.423 | 7/14 | 21 | 21 | 3 |
| czm4 | 0.756 | 6.515 | 1.254 | -0.892 | 3/14 | 77 | 38 | 7 |
| ev48 | 3.255 | 14.408 | 3.755 | 0.973 | 14/14 | 2 | 17 | 2 |
| cev48 | 3.272 | 14.408 | 3.776 | 0.981 | 14/14 | 2 | 17 | 2 |
| tr05 | 3.365 | 14.431 | 3.844 | 1.132 | 14/14 | 2 | 14 | 1 |
| tr1 | 3.285 | 14.327 | 3.778 | 1.029 | 12/14 | 5 | 14 | 2 |
| co | 3.227 | 14.452 | 3.686 | 1.015 | 13/14 | 12 | 18 | 1 |
| co_ev16 | 3.138 | 14.253 | 3.631 | 0.871 | 12/14 | 15 | 18 | 1 |
| cz2_ev16 | 3.146 | 14.227 | 3.643 | 0.878 | 12/14 | 7 | 17 | 3 |
| cz0_ev16_tr05 | 2.838 | 13.807 | 3.403 | 0.449 | 6/14 | 22 | 21 | 2 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | cz0 | czm4 | ev48 | cev48 | tr05 | tr1 | co | co_ev16 | cz2_ev16 | cz0_ev16_tr05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.324 | 2.781 | 1.817 | 3.002 | 3.045 | 2.990 | 2.985 | 2.836 | 2.648 | 3.078 | 2.691 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.751 | 0.585 | 0.401 | 0.640 | 0.664 | 0.657 | 0.626 | 0.522 | 0.495 | 0.657 | 0.543 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.322 | 0.225 | 0.118 | 0.263 | 0.263 | 0.266 | 0.263 | 0.208 | 0.176 | 0.263 | 0.208 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.464 | 3.132 | 2.439 | 3.371 | 3.330 | 3.204 | 3.235 | 3.370 | 3.206 | 3.403 | 3.077 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.253 | 12.353 | 9.612 | 10.574 | 10.495 | 8.740 | 8.277 | 6.896 | 7.028 | 10.571 | 11.529 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.533 | 0.508 | 0.393 | 0.389 | 0.325 | 0.299 | 0.314 | 0.326 | 0.423 | 0.495 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.675 | 5.727 | 4.235 | 4.536 | 4.512 | 3.315 | 2.952 | 2.125 | 2.163 | 4.471 | 5.156 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 4.916 | 2.503 | 5.275 | 5.301 | 5.311 | 5.205 | 5.112 | 4.974 | 5.220 | 4.858 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.657 | 2.620 | 2.309 | 2.647 | 2.649 | 2.651 | 2.640 | 2.633 | 2.614 | 2.651 | 2.611 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.334 | -0.473 | -1.877 | -0.200 | -0.213 | -0.082 | -0.158 | -0.113 | -0.072 | -0.361 | -0.401 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.647 | 1.539 | 0.843 | 1.597 | 1.604 | 1.640 | 1.621 | 1.455 | 1.427 | 1.602 | 1.534 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.987 | 2.296 | 0.248 | 2.862 | 2.882 | 3.040 | 2.986 | 2.913 | 2.811 | 2.723 | 2.343 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.273 | 1.230 | -0.767 | 2.075 | 2.103 | 2.391 | 2.388 | 2.285 | 2.158 | 1.878 | 1.353 |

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

### v3pool / cz0: failed checks

* mean easy vs dashjs_throughput: tie (+0.271, p 0.24)
* per-session easy vs dashjs_throughput: won 6/11, median +0.323, p 0.26
* mean easy vs bba0: tie (+0.243, p 0.31)
* per-session easy vs bba0: won 6/11, median +0.061, p 0.39
* mean easy vs hlsjs: tie (+0.937, p 0.18)
* per-session easy vs hlsjs: won 6/11, median +0.077, p 0.46
* scenario ireland_5g:static per-session vs dashjs_throughput: won 12/41, median -0.905
* scenario ireland_5g:static per-session vs bba0: won 15/41, median -0.184
* scenario ireland_5g:static per-session vs hlsjs: won 15/41, median -0.436
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.006
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 17/37, median -0.128
* scenario ireland_5g:driving per-session vs bba0: won 10/37, median -1.094
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.074
* scenario norway_3g:tram per-session vs bola: won 43/107, median -0.035
* scenario belgium_4g:bus: 13.831 vs best competitor 13.966
* scenario belgium_4g:tram: 10.822 vs best competitor 10.857
* scenario ireland_5g:static: 10.881 vs best competitor 11.180
* scenario ireland_5g:driving: 5.120 vs best competitor 5.205
* scenario norway_3g:car: 0.527 vs best competitor 0.588
* scenario belgium_4g:foot: 12.400 vs best competitor 12.498
* scenario belgium_4g:train: 7.133 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +6.813 (p 2.1e-45)
* secondary, significantly worse: switches vs bola: +3.318 (p 1.4e-14)
* secondary, significantly worse: switches vs dashjs_dynamic: +4.232 (p 4.3e-21)
* secondary, significantly worse: switches vs hlsjs: +10.159 (p 9.3e-46)
* secondary, significantly worse: switches vs festive: +8.886 (p 2.9e-47)
* secondary, significantly worse: switches vs robustmpc: +6.176 (p 4.2e-42)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.307 (p 1.6e-43)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.424 (p 7.9e-46)
* secondary, significantly worse: smoothness penalty vs festive: +0.494 (p 2.9e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.311 (p 1.6e-43)
* secondary, significantly worse: oscillations vs dashjs_throughput: +4.457 (p 1.2e-41)
* secondary, significantly worse: oscillations vs bola: +2.156 (p 6.1e-11)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +2.343 (p 5.8e-12)
* secondary, significantly worse: oscillations vs hlsjs: +5.630 (p 1.2e-44)
* secondary, significantly worse: oscillations vs festive: +5.505 (p 1.8e-44)
* secondary, significantly worse: oscillations vs robustmpc: +4.616 (p 2.1e-42)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.310 (p 2e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.646 (p 3.4e-35)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.025 (p 0.011)
* secondary, significantly worse: log QoE vs bola: -0.026 (p 0.03)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.424 (p 0.016)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.051 (p 0.096)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.11)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs dashjs_throughput: -0.033 (p 0.074)

### v3pool / czm4: failed checks

* mean pooled vs dashjs_throughput: WORSE (-1.184, p 4.5e-06)
* per-session pooled vs dashjs_throughput: won 165/289, median +0.359, p 0.1
* mean pooled vs bola: WORSE (-1.550, p 3.6e-18)
* per-session pooled vs bola: won 60/289, median -0.445, p 4.8e-19
* mean pooled vs dashjs_dynamic: WORSE (-0.640, p 0.0031)
* per-session pooled vs dashjs_dynamic: won 165/289, median +0.351, p 0.24
* mean pooled vs hlsjs: tie (+0.287, p 0.53)
* per-session pooled vs hlsjs: won 136/289, median +0.000, p 0.58
* mean pooled vs robustmpc: WORSE (-1.565, p 6.5e-16)
* per-session pooled vs robustmpc: won 94/289, median -0.310, p 1.1e-11
* mean easy vs dashjs_throughput: WORSE (-7.027, p 3.4e-11)
* per-session easy vs dashjs_throughput: won 0/11, median -7.012, p 0.0016
* mean easy vs bola: WORSE (-5.899, p 1.3e-09)
* per-session easy vs bola: won 0/11, median -5.847, p 0.0016
* mean easy vs dashjs_dynamic: WORSE (-5.973, p 1.1e-09)
* per-session easy vs dashjs_dynamic: won 0/11, median -5.926, p 0.0016
* mean easy vs bba0: WORSE (-7.055, p 7.9e-10)
* per-session easy vs bba0: won 0/11, median -6.673, p 0.0016
* mean easy vs hlsjs: WORSE (-6.361, p 2.1e-07)
* per-session easy vs hlsjs: won 0/11, median -6.351, p 0.0016
* mean easy vs robustmpc: WORSE (-6.383, p 2.8e-09)
* per-session easy vs robustmpc: won 0/11, median -6.384, p 0.0016
* mean medium vs dashjs_throughput: WORSE (-1.308, p 7.2e-05)
* per-session medium vs dashjs_throughput: won 109/184, median +0.383, p 0.36
* mean medium vs bola: WORSE (-1.590, p 1.1e-12)
* per-session medium vs bola: won 37/184, median -0.386, p 3.4e-13
* mean medium vs dashjs_dynamic: WORSE (-0.696, p 0.011)
* per-session medium vs dashjs_dynamic: won 109/184, median +0.386, p 0.53
* mean medium vs hlsjs: tie (-0.201, p 0.65)
* per-session medium vs hlsjs: won 86/184, median +0.000, p 0.6
* mean medium vs robustmpc: WORSE (-1.668, p 2.4e-11)
* per-session medium vs robustmpc: won 58/184, median -0.257, p 1.2e-07
* mean hard vs dashjs_throughput: tie (-0.257, p 0.55)
* per-session hard vs dashjs_throughput: won 56/94, median +0.545, p 0.74
* mean hard vs bola: WORSE (-0.963, p 0.00041)
* per-session hard vs bola: won 23/94, median -0.748, p 0.00015
* mean hard vs dashjs_dynamic: tie (+0.094, p 0.77)
* per-session hard vs dashjs_dynamic: won 56/94, median +0.525, p 0.58
* per-session hard vs hlsjs: won 50/94, median +0.006, p 0.27
* per-session hard vs festive: won 41/94, median -0.208, p 0.35
* mean hard vs robustmpc: WORSE (-0.799, p 0.0031)
* per-session hard vs robustmpc: won 36/94, median -0.566, p 0.0043
* scenario ireland_5g:static per-session vs dashjs_throughput: won 5/41, median -7.273
* scenario ireland_5g:static per-session vs bola: won 4/41, median -5.363
* scenario ireland_5g:static per-session vs dashjs_dynamic: won 5/41, median -5.045
* scenario ireland_5g:static per-session vs bba0: won 5/41, median -7.010
* scenario ireland_5g:static per-session vs hlsjs: won 7/41, median -6.546
* scenario ireland_5g:static per-session vs robustmpc: won 3/41, median -5.278
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.744
* scenario norway_3g:bus per-session vs festive: won 3/11, median -0.503
* scenario norway_3g:bus per-session vs robustmpc: won 5/11, median -0.056
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.269
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 5/37, median -3.787
* scenario ireland_5g:driving per-session vs bola: won 2/37, median -3.278
* scenario ireland_5g:driving per-session vs dashjs_dynamic: won 5/37, median -3.081
* scenario ireland_5g:driving per-session vs bba0: won 8/37, median -5.398
* scenario ireland_5g:driving per-session vs hlsjs: won 7/37, median -0.905
* scenario ireland_5g:driving per-session vs festive: won 16/37, median -0.220
* scenario ireland_5g:driving per-session vs robustmpc: won 3/37, median -2.994
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.436
* scenario norway_3g:ferry per-session vs festive: won 8/21, median -0.196
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.363
* scenario norway_3g:metro per-session vs festive: won 7/14, median -0.089
* scenario norway_3g:tram per-session vs bola: won 28/107, median -0.245
* scenario norway_3g:tram per-session vs festive: won 32/107, median -0.180
* scenario norway_3g:tram per-session vs robustmpc: won 48/107, median -0.065
* scenario belgium_4g:car: 6.437 vs best competitor 13.386
* scenario belgium_4g:bus: 6.608 vs best competitor 13.966
* scenario belgium_4g:tram: 4.757 vs best competitor 10.857
* scenario ireland_5g:static: 5.493 vs best competitor 11.180
* scenario norway_3g:bus: -0.074 vs best competitor 0.071
* scenario ireland_5g:driving: 1.727 vs best competitor 5.205
* scenario norway_3g:car: -0.172 vs best competitor 0.588
* scenario belgium_4g:bicycle: 6.082 vs best competitor 11.309
* scenario belgium_4g:foot: 5.626 vs best competitor 12.498
* scenario belgium_4g:train: 2.512 vs best competitor 7.680
* scenario norway_3g:tram: -1.050 vs best competitor -1.015
* secondary, significantly worse: switches vs dashjs_throughput: +4.073 (p 4.8e-12)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.491 (p 0.0092)
* secondary, significantly worse: switches vs hlsjs: +7.419 (p 1.1e-31)
* secondary, significantly worse: switches vs festive: +6.145 (p 5.4e-18)
* secondary, significantly worse: switches vs robustmpc: +3.436 (p 5.9e-11)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.282 (p 0.0069)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.398 (p 2e-26)
* secondary, significantly worse: smoothness penalty vs festive: +0.468 (p 5e-15)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.285 (p 6.1e-06)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.965 (p 4.2e-23)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.851 (p 0.0053)
* secondary, significantly worse: oscillations vs hlsjs: +4.138 (p 1.6e-35)
* secondary, significantly worse: oscillations vs festive: +4.014 (p 2.4e-33)
* secondary, significantly worse: oscillations vs robustmpc: +3.125 (p 1.2e-22)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -2.723 (p 2.6e-47)
* secondary, significantly worse: bitrate Mb/s vs bola: -2.174 (p 9.4e-47)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -2.464 (p 2.6e-47)
* secondary, significantly worse: bitrate Mb/s vs bba0: -3.059 (p 2.6e-47)
* secondary, significantly worse: bitrate Mb/s vs hlsjs: -1.873 (p 5.1e-33)
* secondary, significantly worse: bitrate Mb/s vs robustmpc: -1.880 (p 4.3e-45)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.315 (p 8.4e-11)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.240 (p 1.4e-14)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.294 (p 3.4e-10)
* secondary, significantly worse: P.1203 O46 MOS vs hlsjs: -0.182 (p 0.003)
* secondary, significantly worse: P.1203 O46 MOS vs robustmpc: -0.223 (p 4.4e-12)
* secondary, significantly worse: QoE mu 50 vs bola: -0.509 (p 4.5e-09)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.289 (p 0.018)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.721 (p 1.2e-41)
* secondary, significantly worse: log QoE vs bola: -0.722 (p 1.5e-44)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.665 (p 6.8e-41)
* secondary, significantly worse: log QoE vs hlsjs: -0.383 (p 5.5e-19)
* secondary, significantly worse: log QoE vs robustmpc: -0.671 (p 9.2e-43)
* secondary, significantly worse: QoE, switch weight 2 vs bola: -1.416 (p 2e-17)
* secondary, significantly worse: QoE, switch weight 2 vs robustmpc: -1.850 (p 8.7e-12)
* secondary, significantly worse: QoE, switch weight 4 vs bola: -1.148 (p 3.2e-09)
* secondary, significantly worse: QoE, switch weight 4 vs dashjs_dynamic: -0.308 (p 0.039)
* secondary, significantly worse: QoE, switch weight 4 vs hlsjs: -0.909 (p 0.013)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -2.420 (p 7.7e-11)
* secondary, worse mean (n.s.): switches vs bola: +0.578 (p 0.41)
* secondary, worse mean (n.s.): oscillations vs bola: +0.664 (p 0.093)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.014 (p 0.23)
* secondary, worse mean (n.s.): QoE, switch weight 2 vs dashjs_throughput: -1.466 (p 0.072)
* secondary, worse mean (n.s.): QoE, switch weight 2 vs dashjs_dynamic: -0.529 (p 0.65)
* secondary, worse mean (n.s.): QoE, switch weight 2 vs hlsjs: -0.112 (p 0.16)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs dashjs_throughput: -2.029 (p 0.061)

### v3pool / ev48: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.016
* secondary, significantly worse: switches vs dashjs_throughput: +5.035 (p 5.8e-38)
* secondary, significantly worse: switches vs bola: +1.540 (p 0.00052)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.453 (p 7.1e-08)
* secondary, significantly worse: switches vs hlsjs: +8.381 (p 4e-42)
* secondary, significantly worse: switches vs festive: +7.107 (p 2.4e-45)
* secondary, significantly worse: switches vs robustmpc: +4.398 (p 1.3e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.168 (p 1.2e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.284 (p 2.7e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.354 (p 5.4e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.171 (p 6.5e-31)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.266 (p 1.4e-32)
* secondary, significantly worse: oscillations vs bola: +0.965 (p 0.0013)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.152 (p 0.00035)
* secondary, significantly worse: oscillations vs hlsjs: +4.439 (p 3e-40)
* secondary, significantly worse: oscillations vs festive: +4.315 (p 4.9e-40)
* secondary, significantly worse: oscillations vs robustmpc: +3.426 (p 2e-35)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.287 (p 3.4e-13)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.030 (p 0.24)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.103 (p 0.69)

### v3pool / cev48: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.016
* secondary, significantly worse: switches vs dashjs_throughput: +4.955 (p 1.7e-37)
* secondary, significantly worse: switches vs bola: +1.460 (p 0.00092)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.374 (p 1.9e-07)
* secondary, significantly worse: switches vs hlsjs: +8.301 (p 5.1e-42)
* secondary, significantly worse: switches vs festive: +7.028 (p 1.8e-45)
* secondary, significantly worse: switches vs robustmpc: +4.318 (p 7.8e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.164 (p 5.2e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.280 (p 2.8e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.350 (p 5.4e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.167 (p 4.8e-31)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.242 (p 3.6e-32)
* secondary, significantly worse: oscillations vs bola: +0.941 (p 0.0014)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.128 (p 0.00041)
* secondary, significantly worse: oscillations vs hlsjs: +4.415 (p 3e-40)
* secondary, significantly worse: oscillations vs festive: +4.291 (p 5e-40)
* secondary, significantly worse: oscillations vs robustmpc: +3.401 (p 3.7e-35)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.261 (p 8.8e-12)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.072 (p 0.27)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.062 (p 0.69)

### v3pool / tr05: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.011
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.002
* secondary, significantly worse: switches vs dashjs_throughput: +3.201 (p 1.6e-28)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.619 (p 0.033)
* secondary, significantly worse: switches vs hlsjs: +6.547 (p 2.1e-40)
* secondary, significantly worse: switches vs festive: +5.273 (p 4.8e-43)
* secondary, significantly worse: switches vs robustmpc: +2.564 (p 1.3e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.099 (p 1.2e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.215 (p 3.9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.285 (p 2.8e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.102 (p 6.4e-21)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.045 (p 2e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.218 (p 3.5e-38)
* secondary, significantly worse: oscillations vs festive: +3.093 (p 1.7e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.204 (p 6.8e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.251 (p 7.9e-10)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.017 (p 0.18)

### v3pool / tr1: failed checks

* mean easy vs hlsjs: tie (+1.451, p 0.051)
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.008
* scenario norway_3g:car: 0.538 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.240 vs best competitor 11.309
* secondary, significantly worse: switches vs dashjs_throughput: +2.737 (p 1.9e-25)
* secondary, significantly worse: switches vs hlsjs: +6.083 (p 3.3e-40)
* secondary, significantly worse: switches vs festive: +4.810 (p 1.8e-42)
* secondary, significantly worse: switches vs robustmpc: +2.100 (p 1.6e-14)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.073 (p 1.5e-24)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.190 (p 5.9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.260 (p 1.2e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.077 (p 5.3e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.682 (p 1.8e-18)
* secondary, significantly worse: oscillations vs hlsjs: +2.855 (p 9.6e-37)
* secondary, significantly worse: oscillations vs festive: +2.730 (p 2.9e-36)
* secondary, significantly worse: oscillations vs robustmpc: +1.841 (p 5.8e-23)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.021 (p 0.00088)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.357 (p 8.4e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.013 (p 0.25)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.156 (p 0.25)

### v3pool / co: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.128
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.269
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.166
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.092
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 8/21, median -0.071
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.245
* scenario norway_3g:metro per-session vs festive: won 7/14, median -0.011
* scenario norway_3g:tram per-session vs bola: won 29/107, median -0.155
* scenario norway_3g:tram per-session vs festive: won 36/107, median -0.098
* scenario norway_3g:tram per-session vs robustmpc: won 52/107, median -0.008
* scenario norway_3g:car: 0.183 vs best competitor 0.588
* secondary, significantly worse: switches vs dashjs_throughput: +1.356 (p 2.6e-11)
* secondary, significantly worse: switches vs hlsjs: +4.702 (p 8.1e-38)
* secondary, significantly worse: switches vs festive: +3.429 (p 1.9e-34)
* secondary, significantly worse: switches vs robustmpc: +0.720 (p 0.0027)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.088 (p 1.6e-07)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.205 (p 9.8e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.275 (p 1.6e-36)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.092 (p 0.014)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.855 (p 1.6e-10)
* secondary, significantly worse: oscillations vs hlsjs: +2.028 (p 1.5e-35)
* secondary, significantly worse: oscillations vs festive: +1.903 (p 1.8e-32)
* secondary, significantly worse: oscillations vs robustmpc: +1.014 (p 4.3e-12)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.113 (p 2.3e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.449 (p 5.6e-15)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.109 (p 4.1e-11)
* secondary, significantly worse: log QoE vs bola: -0.111 (p 4.9e-07)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.053 (p 0.0011)
* secondary, significantly worse: log QoE vs robustmpc: -0.059 (p 0.00061)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.102 (p 0.33)

### v3pool / co_ev16: failed checks

* mean easy vs hlsjs: tie (+1.378, p 0.051)
* per-session hard vs bola: won 46/94, median -0.036, p 0.0036
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.128
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.340
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.186
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.139
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.167
* scenario norway_3g:ferry per-session vs festive: won 9/21, median -0.086
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.249
* scenario norway_3g:metro per-session vs festive: won 7/14, median -0.021
* scenario norway_3g:tram per-session vs bola: won 28/107, median -0.163
* scenario norway_3g:tram per-session vs festive: won 35/107, median -0.102
* scenario norway_3g:tram per-session vs robustmpc: won 50/107, median -0.010
* scenario norway_3g:car: 0.164 vs best competitor 0.588
* scenario belgium_4g:train: 7.461 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +1.488 (p 1.8e-12)
* secondary, significantly worse: switches vs hlsjs: +4.834 (p 1.3e-38)
* secondary, significantly worse: switches vs festive: +3.561 (p 1.9e-33)
* secondary, significantly worse: switches vs robustmpc: +0.851 (p 0.00083)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.100 (p 2.2e-06)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.217 (p 1.2e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.287 (p 8.9e-33)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.104 (p 0.022)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.893 (p 1e-10)
* secondary, significantly worse: oscillations vs hlsjs: +2.066 (p 4e-35)
* secondary, significantly worse: oscillations vs festive: +1.941 (p 3.6e-32)
* secondary, significantly worse: oscillations vs robustmpc: +1.052 (p 7.5e-12)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.252 (p 3.9e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.588 (p 1.2e-21)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.137 (p 9.9e-15)
* secondary, significantly worse: log QoE vs bola: -0.139 (p 6.2e-10)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.081 (p 6e-06)
* secondary, significantly worse: log QoE vs robustmpc: -0.088 (p 2.6e-06)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.26)

### v3pool / cz2_ev16: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.098
* mean easy vs hlsjs: tie (+1.352, p 0.067)
* per-session easy vs hlsjs: won 7/11, median +0.564, p 0.07
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:tram per-session vs bola: won 47/107, median -0.012
* scenario belgium_4g:bicycle: 11.204 vs best competitor 11.309
* scenario belgium_4g:train: 7.443 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +5.031 (p 2.3e-40)
* secondary, significantly worse: switches vs bola: +1.536 (p 0.00018)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.450 (p 7.3e-09)
* secondary, significantly worse: switches vs hlsjs: +8.377 (p 3.4e-43)
* secondary, significantly worse: switches vs festive: +7.104 (p 6.8e-46)
* secondary, significantly worse: switches vs robustmpc: +4.394 (p 1.5e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.197 (p 2.5e-39)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.314 (p 5.4e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.384 (p 8.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.201 (p 5.2e-37)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.201 (p 1.5e-35)
* secondary, significantly worse: oscillations vs bola: +0.900 (p 0.0012)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.087 (p 0.0002)
* secondary, significantly worse: oscillations vs hlsjs: +4.374 (p 5.1e-42)
* secondary, significantly worse: oscillations vs festive: +4.249 (p 1.2e-41)
* secondary, significantly worse: oscillations vs robustmpc: +3.360 (p 3e-37)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.342 (p 4.2e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.105 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.135 (p 0.98)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.006 (p 0.53)

### v3pool / cz0_ev16_tr05: failed checks

* mean easy vs dashjs_throughput: tie (+0.266, p 0.24)
* per-session easy vs dashjs_throughput: won 6/11, median +0.323, p 0.26
* mean easy vs bba0: tie (+0.237, p 0.3)
* per-session easy vs bba0: won 7/11, median +0.061, p 0.37
* mean easy vs hlsjs: tie (+0.932, p 0.18)
* per-session easy vs hlsjs: won 6/11, median +0.077, p 0.46
* scenario ireland_5g:static per-session vs dashjs_throughput: won 12/41, median -0.905
* scenario ireland_5g:static per-session vs bba0: won 14/41, median -0.224
* scenario ireland_5g:static per-session vs hlsjs: won 14/41, median -0.436
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.027
* scenario ireland_5g:driving per-session vs dashjs_throughput: won 16/37, median -0.192
* scenario ireland_5g:driving per-session vs bba0: won 10/37, median -1.094
* scenario norway_3g:metro per-session vs bola: won 5/14, median -0.083
* scenario norway_3g:tram per-session vs bola: won 43/107, median -0.041
* scenario belgium_4g:bus: 13.831 vs best competitor 13.966
* scenario belgium_4g:tram: 10.856 vs best competitor 10.857
* scenario ireland_5g:static: 10.934 vs best competitor 11.180
* scenario ireland_5g:driving: 5.179 vs best competitor 5.205
* scenario norway_3g:car: 0.507 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.278 vs best competitor 11.309
* scenario belgium_4g:foot: 12.291 vs best competitor 12.498
* scenario belgium_4g:train: 6.885 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +5.990 (p 8.3e-45)
* secondary, significantly worse: switches vs bola: +2.495 (p 1.1e-10)
* secondary, significantly worse: switches vs dashjs_dynamic: +3.408 (p 4.4e-18)
* secondary, significantly worse: switches vs hlsjs: +9.336 (p 1.1e-45)
* secondary, significantly worse: switches vs festive: +8.062 (p 8.2e-47)
* secondary, significantly worse: switches vs robustmpc: +5.353 (p 2e-40)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.269 (p 8.9e-44)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.386 (p 7.9e-46)
* secondary, significantly worse: smoothness penalty vs festive: +0.456 (p 5.5e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.273 (p 3.9e-41)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.886 (p 4.6e-40)
* secondary, significantly worse: oscillations vs bola: +1.585 (p 1.1e-07)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.772 (p 1e-08)
* secondary, significantly worse: oscillations vs hlsjs: +5.059 (p 2.5e-44)
* secondary, significantly worse: oscillations vs festive: +4.934 (p 2.5e-44)
* secondary, significantly worse: oscillations vs robustmpc: +4.045 (p 9.8e-41)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.368 (p 4.7e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.109 (p 8.2e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.704 (p 1.1e-38)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.030 (p 0.0026)
* secondary, significantly worse: log QoE vs bola: -0.032 (p 0.012)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.013 (p 0.42)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.301 (p 0.21)
