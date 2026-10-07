# v4 development run v4_d4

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
| cx1_tr1_ev48 | 11.903 | 4.721 | 1.182 | 3.675 |
| cz1_tr1 | 11.947 | 4.731 | 1.172 | 3.678 |
| cz1_tr1_ev48 | 11.903 | 4.721 | 1.182 | 3.675 |
| cz2_tr1_ev48 | 11.974 | **4.793** | **1.238** | 3.741 |
| cz05_tr1_ev48 | 11.694 | 4.639 | 1.134 | 3.600 |
| cx1_tr1 | 11.947 | 4.729 | 1.172 | 3.677 |
| cx2_tr1_ev48 | 11.974 | 4.793 | 1.238 | 3.741 |
| cx1_tr15_ev48 | 11.551 | 4.536 | 1.005 | 3.486 |
| cz1_tr1_ev16 | 11.945 | 4.718 | 1.170 | 3.670 |
| tr1_ev96 | **12.094** | 4.790 | 1.236 | **3.743** |
| cx1_tr1_ev48_rb8 | 11.884 | 4.723 | 1.231 | 3.694 |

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
| cx1_tr1_ev48 | 14.216 | 13.994 | 11.292 | 11.699 | 0.682 | -1.376 | 5.922 | -2.011 | -5.894 | 0.489 | 11.443 | 12.602 | 6.574 | -0.852 | 14.578 | 9.363 | 6.910 | 8.826 | 4.180 | 2.871 | 1.988 | 0.315 | 3.298 | -4.850 |
| cz1_tr1 | 14.284 | 13.994 | 11.431 | 11.842 | 0.705 | -1.406 | 6.069 | -1.990 | -5.907 | 0.508 | 10.995 | 12.654 | 6.666 | -0.865 | 14.578 | 9.430 | 6.905 | 8.942 | 4.143 | 2.827 | 2.007 | -0.221 | 3.330 | -4.914 |
| cz1_tr1_ev48 | 14.216 | 13.994 | 11.292 | 11.699 | 0.682 | -1.376 | 5.922 | -2.011 | -5.894 | 0.489 | 11.443 | 12.602 | 6.574 | -0.852 | 14.578 | 9.363 | 6.910 | 8.826 | 4.180 | 2.871 | 1.988 | 0.315 | 3.298 | -4.850 |
| cz2_tr1_ev48 | 14.257 | 13.994 | 11.546 | 11.807 | 0.687 | -1.376 | 6.086 | -2.004 | -5.894 | 0.489 | 11.443 | 12.602 | 6.969 | -0.852 | 14.639 | 9.467 | 7.035 | 8.993 | 4.239 | 2.912 | 2.007 | 0.367 | 3.421 | -4.941 |
| cz05_tr1_ev48 | 13.930 | 13.994 | 10.904 | 11.358 | 0.675 | -1.386 | 5.495 | -1.960 | -5.894 | 0.483 | 11.400 | 12.557 | 6.540 | -0.853 | 14.409 | 9.102 | 6.774 | 8.684 | 4.128 | 2.960 | 1.904 | 0.286 | 3.214 | -4.568 |
| cx1_tr1 | 14.284 | 13.994 | 11.431 | 11.842 | 0.705 | -1.406 | 6.069 | -1.989 | -5.907 | 0.508 | 10.995 | 12.654 | 6.666 | -0.865 | 14.578 | 9.430 | 6.905 | 8.942 | 4.139 | 2.827 | 2.007 | -0.221 | 3.331 | -4.914 |
| cx2_tr1_ev48 | 14.257 | 13.994 | 11.546 | 11.807 | 0.687 | -1.376 | 6.086 | -2.004 | -5.894 | 0.489 | 11.443 | 12.602 | 6.969 | -0.852 | 14.639 | 9.467 | 7.035 | 8.993 | 4.239 | 2.912 | 2.007 | 0.367 | 3.421 | -4.941 |
| cx1_tr15_ev48 | 14.209 | 13.925 | 10.971 | 11.775 | 0.329 | -1.378 | 5.497 | -2.035 | -5.911 | 0.303 | 11.212 | 12.411 | 6.506 | -0.868 | 14.552 | 8.672 | 6.744 | 8.620 | 3.888 | 2.536 | 1.631 | 0.329 | 3.063 | -4.662 |
| cz1_tr1_ev16 | 14.270 | 13.994 | 11.349 | 11.716 | 0.700 | -1.362 | 6.042 | -2.002 | -5.894 | 0.508 | 11.055 | 12.622 | 6.638 | -0.845 | 14.578 | 9.430 | 6.884 | 8.910 | 4.144 | 2.892 | 2.004 | -0.298 | 3.310 | -4.861 |
| tr1_ev96 | 14.332 | 14.092 | 11.706 | 11.655 | 0.674 | -1.368 | 6.102 | -1.970 | -5.899 | 0.445 | 11.565 | 12.608 | 6.993 | -0.859 | 14.761 | 9.607 | 7.086 | 8.990 | 4.254 | 2.846 | 1.977 | 0.356 | 3.462 | -5.036 |
| cx1_tr1_ev48_rb8 | 14.216 | 13.994 | 11.292 | 11.699 | 0.680 | -1.369 | 5.909 | -1.958 | -5.894 | 0.489 | 11.443 | 12.602 | 6.622 | -0.852 | 14.578 | 9.323 | 6.906 | 8.825 | 4.183 | 2.870 | 1.982 | 0.310 | 3.311 | -4.501 |

cx1_tr1_ev48: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
cz1_tr1: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
cz1_tr1_ev48: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
cz2_tr1_ev48: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
cz05_tr1_ev48: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:pedestrian_B, ireland_4g:train_B)
cx1_tr1: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
cx2_tr1_ev48: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
cx1_tr15_ev48: above the best competitor in 15/24 scenarios (not in: belgium_4g:bus, norway_3g:car, belgium_4g:bicycle, belgium_4g:foot, belgium_4g:train, ireland_4g:pedestrian_B, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B)
cz1_tr1_ev16: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
tr1_ev96: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
cx1_tr1_ev48_rb8: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)

## cx1_tr1_ev48 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.638 | [+1.489, +1.796] | 741/879 | 4.9e-78 | 6.8e-106 | BETTER |
| pooled | bola | +0.814 | [+0.662, +0.943] | 613/879 | 5.2e-28 | 5.8e-64 | BETTER |
| pooled | dashjs_dynamic | +2.118 | [+1.950, +2.287] | 822/879 | 2e-102 | 4.7e-133 | BETTER |
| pooled | bba0 | +9.170 | [+8.268, +10.103] | 707/879 | 1.9e-70 | 2.1e-94 | BETTER |
| pooled | hlsjs | +3.856 | [+3.331, +4.415] | 723/879 | 1.4e-39 | 9.4e-92 | BETTER |
| pooled | festive | +4.664 | [+4.288, +5.020] | 741/879 | 8.6e-103 | 1.5e-111 | BETTER |
| pooled | robustmpc | +0.791 | [+0.647, +0.915] | 729/879 | 3.9e-28 | 1.2e-91 | BETTER |
| easy | dashjs_throughput | +0.979 | [+0.691, +1.259] | 29/37 | 8e-08 | 3e-07 | BETTER |
| easy | bola | +1.883 | [+1.510, +2.272] | 37/37 | 2e-11 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.364 | [+1.917, +2.801] | 36/37 | 2.3e-12 | 5.6e-11 | BETTER |
| easy | bba0 | +0.400 | [+0.089, +0.715] | 25/37 | 0.018 | 0.029 | BETTER |
| easy | hlsjs | +2.088 | [+1.241, +3.002] | 25/37 | 6.3e-05 | 0.00018 | BETTER |
| easy | festive | +11.665 | [+10.625, +12.650] | 37/37 | 2.9e-22 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.384 | [+1.092, +1.671] | 36/37 | 4.8e-11 | 2.5e-10 | BETTER |
| medium | dashjs_throughput | +1.632 | [+1.444, +1.842] | 425/507 | 3.2e-46 | 5.1e-60 | BETTER |
| medium | bola | +0.914 | [+0.687, +1.092] | 368/507 | 2.4e-17 | 9.1e-45 | BETTER |
| medium | dashjs_dynamic | +2.231 | [+1.988, +2.464] | 479/507 | 7e-58 | 5.9e-79 | BETTER |
| medium | bba0 | +9.505 | [+8.305, +10.765] | 406/507 | 1.9e-42 | 4.8e-55 | BETTER |
| medium | hlsjs | +3.900 | [+3.240, +4.590] | 410/507 | 3e-26 | 6.3e-51 | BETTER |
| medium | festive | +5.291 | [+4.782, +5.788] | 433/507 | 1.1e-70 | 1.7e-68 | BETTER |
| medium | robustmpc | +0.791 | [+0.576, +0.961] | 421/507 | 1e-14 | 1.8e-53 | BETTER |
| hard | dashjs_throughput | +1.720 | [+1.464, +1.995] | 287/335 | 2.2e-30 | 2e-43 | BETTER |
| hard | bola | +0.545 | [+0.353, +0.730] | 208/335 | 4.5e-08 | 1.1e-13 | BETTER |
| hard | dashjs_dynamic | +1.920 | [+1.675, +2.167] | 307/335 | 1e-39 | 2.2e-50 | BETTER |
| hard | bba0 | +9.632 | [+8.173, +11.150] | 276/335 | 8.1e-30 | 7.4e-41 | BETTER |
| hard | hlsjs | +3.986 | [+3.074, +5.065] | 288/335 | 3.9e-14 | 1.9e-40 | BETTER |
| hard | festive | +2.940 | [+2.438, +3.450] | 271/335 | 3.2e-25 | 1.1e-37 | BETTER |
| hard | robustmpc | +0.725 | [+0.525, +0.913] | 272/335 | 5.1e-12 | 4.6e-34 | BETTER |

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
| cx1_tr1_ev48 | 3.675 | 2.459 | -1.415 | -10.802 |
| cz1_tr1 | 3.678 | 2.455 | -1.489 | -10.993 |
| cz1_tr1_ev48 | 3.675 | 2.459 | -1.415 | -10.802 |
| cz2_tr1_ev48 | 3.741 | 2.527 | -1.359 | -10.747 |
| cz05_tr1_ev48 | 3.600 | 2.405 | -1.359 | -10.547 |
| cx1_tr1 | 3.677 | 2.455 | -1.489 | -10.993 |
| cx2_tr1_ev48 | 3.741 | 2.527 | -1.359 | -10.747 |
| cx1_tr15_ev48 | 3.486 | 2.151 | -1.332 | -10.239 |
| cz1_tr1_ev16 | 3.670 | 2.455 | -1.471 | -11.001 |
| tr1_ev96 | 3.743 | 2.493 | -1.445 | -10.757 |
| cx1_tr1_ev48_rb8 | 3.694 | 2.527 | -1.337 | -10.596 |

cx1_tr1_ev48 CVaR10 minus each competitor's: dashjs_throughput +4.202, bola +0.157, dashjs_dynamic +3.504, bba0 +37.265, hlsjs +13.587, festive +1.442, robustmpc -0.423

## Every benchmark metric, pooled (mean per session; last columns: cx1_tr1_ev48 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | cx1_tr1_ev48 | cz1_tr1 | cz1_tr1_ev48 | cz2_tr1_ev48 | cz05_tr1_ev48 | cx1_tr1 | cx2_tr1_ev48 | cx1_tr15_ev48 | cz1_tr1_ev16 | tr1_ev96 | cx1_tr1_ev48_rb8 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 3.675 | 3.678 | 3.675 | 3.741 | 3.600 | 3.677 | 3.741 | 3.486 | 3.670 | 3.743 | 3.694 | +0.791 | 7.4e-92 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.988 | 5.027 | 4.988 | 5.076 | 4.875 | 5.027 | 5.076 | 4.700 | 5.013 | 5.090 | 4.983 | +0.699 | 2e-93 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -0.141 | -0.242 | -0.141 | -0.139 | -0.105 | -0.245 | -0.139 | -0.044 | -0.233 | -0.171 | -0.054 | +1.058 | 1.9e-75 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 2.034 | 2.058 | 2.034 | 2.042 | 2.023 | 2.059 | 2.042 | 1.956 | 2.046 | 2.027 | 2.035 | +0.085 | 1.2e-30 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 8.510 | 8.571 | 8.510 | 8.584 | 8.426 | 8.571 | 8.584 | 7.988 | 8.541 | 8.507 | 8.499 | +0.747 | 2.2e-84 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.902 | 2.908 | 2.902 | 2.905 | 2.894 | 2.908 | 2.905 | 2.816 | 2.905 | 2.892 | 2.900 | +0.128 | 3.1e-69 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.063 | 6.106 | 6.063 | 6.133 | 5.979 | 6.106 | 6.133 | 5.609 | 6.091 | 6.145 | 6.053 | +0.896 | 1.5e-112 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.551 | 0.559 | 0.551 | 0.556 | 0.544 | 0.559 | 0.556 | 0.477 | 0.555 | 0.554 | 0.549 | +0.074 | 2.6e-93 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 55.2% | 55.6% | 55.2% | 55.5% | 54.9% | 55.6% | 55.5% | 49.6% | 55.4% | 55.0% | 55.1% | +0.050 | 4e-47 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 3.829 | 3.979 | 3.829 | 3.922 | 3.670 | 3.983 | 3.922 | 3.416 | 3.955 | 3.971 | 3.731 | +0.293 | 0.76 | tie |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.581 | 0.618 | 0.581 | 0.609 | 0.554 | 0.620 | 0.609 | 0.498 | 0.597 | 0.613 | 0.572 | -0.018 | 0.62 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 25.9% | 26.6% | 25.9% | 28.2% | 23.8% | 26.7% | 28.2% | 21.3% | 26.4% | 30.4% | 25.8% | -0.028 | 0.042 | better |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.014 | 0.014 | 0.014 | 0.014 | 0.013 | 0.014 | 0.014 | 0.012 | 0.014 | 0.014 | 0.013 | +0.001 | 0.76 | tie |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 5.9e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 10.744 | 10.308 | 10.744 | 10.381 | 11.265 | 10.292 | 10.381 | 8.648 | 10.478 | 10.428 | 10.741 | +3.570 | 1.9e-90 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.593 | 0.583 | 0.593 | 0.566 | 0.635 | 0.583 | 0.566 | 0.463 | 0.584 | 0.560 | 0.596 | +0.231 | 1.1e-108 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.063 | 6.106 | 6.063 | 6.133 | 5.979 | 6.106 | 6.133 | 5.609 | 6.091 | 6.145 | 6.053 | +0.896 | 1.5e-112 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 1.796 | 1.845 | 1.796 | 1.826 | 1.744 | 1.846 | 1.826 | 1.661 | 1.837 | 1.842 | 1.763 | -0.126 | 9.2e-44 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.593 | 0.583 | 0.593 | 0.566 | 0.635 | 0.583 | 0.566 | 0.463 | 0.584 | 0.560 | 0.596 | +0.231 | 1.1e-108 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 3.149 | 3.163 | 3.149 | 3.162 | 3.134 | 3.163 | 3.162 | 3.032 | 3.156 | 3.150 | 3.146 | +0.147 | 8.5e-67 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.364 | 4.353 | 4.364 | 4.351 | 4.378 | 4.352 | 4.351 | 4.402 | 4.358 | 4.343 | 4.368 | +0.014 | 4.2e-25 | better |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.178 | 0.189 | 0.178 | 0.186 | 0.169 | 0.190 | 0.186 | 0.152 | 0.183 | 0.188 | 0.175 | -0.006 | 0.7 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 3.372 | 3.376 | 3.372 | 3.440 | 3.227 | 3.376 | 3.440 | 3.102 | 3.423 | 3.519 | 3.283 | -0.359 | 5.6e-48 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.860 | 2.939 | 2.860 | 2.963 | 2.713 | 2.939 | 2.963 | 2.749 | 2.927 | 2.955 | 2.847 | +0.557 | 3e-10 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.9% | 13.1% | 13.9% | 13.9% | 13.9% | 13.1% | 13.9% | 13.9% | 13.5% | 14.0% | 14.0% | +0.021 | 1.4e-27 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.618 | 1.630 | 1.618 | 1.660 | 1.579 | 1.631 | 1.660 | 1.660 | 1.627 | 1.693 | 1.628 | +0.226 | 3.5e-53 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.909 | 3.621 | 3.909 | 3.671 | 4.308 | 3.604 | 3.671 | 2.695 | 3.711 | 3.761 | 3.957 | +2.747 | 1.4e-101 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 148.697 | 149.738 | 148.697 | 150.402 | 146.636 | 149.748 | 150.402 | 137.561 | 149.385 | 150.705 | 148.442 | +21.971 | 1.5e-112 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 11.532 | 11.463 | 11.532 | 11.472 | 11.595 | 11.461 | 11.472 | 11.922 | 11.499 | 11.478 | 11.547 | -0.237 | 9.5e-40 | worse |
| decision time ms | 0.025 | 0.026 | 0.028 | 0.022 | 0.022 | 0.027 | 2.205 | 28.147 | 27.312 | 27.663 | 27.729 | 28.137 | 28.371 | 27.272 | 27.338 | 27.264 | 27.216 | 27.011 | +25.941 | 5.6e-144 | worse |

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
| cz1_tr1 | 4.625 / 0.247 / 3.15 | 0.835 / 0.198 / 1.38 | 5.053 / 0.211 / 4.68 | 3.958 / 0.292 / 4.53 |
| cz1_tr1_ev48 | 4.548 / 0.233 / 3.12 | 0.853 / 0.175 / 1.21 | 4.976 / 0.211 / 4.71 | 3.971 / 0.288 / 4.34 |
| cz2_tr1_ev48 | 4.674 / 0.260 / 3.13 | 0.872 / 0.175 / 1.21 | 5.013 / 0.211 / 4.89 | 4.044 / 0.319 / 4.45 |
| cz05_tr1_ev48 | 4.338 / 0.233 / 3.12 | 0.846 / 0.175 / 1.21 | 4.779 / 0.211 / 4.67 | 3.917 / 0.256 / 4.11 |
| cx1_tr1 | 4.626 / 0.247 / 3.15 | 0.836 / 0.198 / 1.38 | 5.053 / 0.211 / 4.68 | 3.957 / 0.293 / 4.54 |
| cx1_tr1_ev48 | 4.548 / 0.233 / 3.12 | 0.853 / 0.175 / 1.21 | 4.976 / 0.211 / 4.71 | 3.971 / 0.288 / 4.34 |
| cx2_tr1_ev48 | 4.674 / 0.260 / 3.13 | 0.872 / 0.175 / 1.21 | 5.013 / 0.211 / 4.89 | 4.044 / 0.319 / 4.45 |
| cx1_tr15_ev48 | 4.358 / 0.219 / 3.08 | 0.815 / 0.175 / 1.18 | 4.906 / 0.200 / 4.40 | 3.731 / 0.222 / 3.79 |
| cz1_tr1_ev16 | 4.611 / 0.247 / 3.15 | 0.851 / 0.183 / 1.28 | 4.998 / 0.211 / 4.77 | 3.953 / 0.292 / 4.50 |
| tr1_ev96 | 4.681 / 0.260 / 3.10 | 0.871 / 0.175 / 1.24 | 4.971 / 0.233 / 4.99 | 4.053 / 0.347 / 4.51 |
| cx1_tr1_ev48_rb8 | 4.545 / 0.233 / 3.11 | 0.855 / 0.175 / 1.21 | 4.987 / 0.211 / 4.67 | 3.997 / 0.286 / 4.20 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| cz1_tr1 | 3.678 | 11.947 | 4.731 | 1.172 | 20/24 | 10 | 17 | 6 |
| cz1_tr1_ev48 | 3.675 | 11.903 | 4.721 | 1.182 | 21/24 | 11 | 17 | 5 |
| cz2_tr1_ev48 | 3.741 | 11.974 | 4.793 | 1.238 | 21/24 | 10 | 17 | 7 |
| cz05_tr1_ev48 | 3.600 | 11.694 | 4.639 | 1.134 | 20/24 | 14 | 16 | 6 |
| cx1_tr1 | 3.677 | 11.947 | 4.729 | 1.172 | 20/24 | 10 | 17 | 6 |
| cx1_tr1_ev48 | 3.675 | 11.903 | 4.721 | 1.182 | 21/24 | 11 | 17 | 5 |
| cx2_tr1_ev48 | 3.741 | 11.974 | 4.793 | 1.238 | 21/24 | 10 | 17 | 7 |
| cx1_tr15_ev48 | 3.486 | 11.551 | 4.536 | 1.005 | 15/24 | 27 | 20 | 1 |
| cz1_tr1_ev16 | 3.670 | 11.945 | 4.718 | 1.170 | 20/24 | 10 | 17 | 5 |
| tr1_ev96 | 3.743 | 12.094 | 4.790 | 1.236 | 21/24 | 10 | 18 | 8 |
| cx1_tr1_ev48_rb8 | 3.694 | 11.884 | 4.723 | 1.231 | 21/24 | 11 | 16 | 5 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | cz1_tr1 | cz1_tr1_ev48 | cz2_tr1_ev48 | cz05_tr1_ev48 | cx1_tr1 | cx1_tr1_ev48 | cx2_tr1_ev48 | cx1_tr15_ev48 | cz1_tr1_ev16 | tr1_ev96 | cx1_tr1_ev48_rb8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 3.979 | 3.829 | 3.922 | 3.670 | 3.983 | 3.829 | 3.922 | 3.416 | 3.955 | 3.971 | 3.731 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.618 | 0.581 | 0.609 | 0.554 | 0.620 | 0.581 | 0.609 | 0.498 | 0.597 | 0.613 | 0.572 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.266 | 0.259 | 0.282 | 0.238 | 0.267 | 0.259 | 0.282 | 0.213 | 0.264 | 0.304 | 0.258 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 3.376 | 3.372 | 3.440 | 3.227 | 3.376 | 3.372 | 3.440 | 3.102 | 3.423 | 3.519 | 3.283 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 10.308 | 10.744 | 10.381 | 11.265 | 10.292 | 10.744 | 10.381 | 8.648 | 10.478 | 10.428 | 10.741 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.583 | 0.593 | 0.566 | 0.635 | 0.583 | 0.593 | 0.566 | 0.463 | 0.584 | 0.560 | 0.596 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.621 | 3.909 | 3.671 | 4.308 | 3.604 | 3.909 | 3.671 | 2.695 | 3.711 | 3.761 | 3.957 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.106 | 6.063 | 6.133 | 5.979 | 6.106 | 6.063 | 6.133 | 5.609 | 6.091 | 6.145 | 6.053 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.908 | 2.902 | 2.905 | 2.894 | 2.908 | 2.902 | 2.905 | 2.816 | 2.905 | 2.892 | 2.900 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -0.242 | -0.141 | -0.139 | -0.105 | -0.245 | -0.141 | -0.139 | -0.044 | -0.233 | -0.171 | -0.054 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 2.058 | 2.034 | 2.042 | 2.023 | 2.059 | 2.034 | 2.042 | 1.956 | 2.046 | 2.027 | 2.035 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 3.095 | 3.082 | 3.174 | 2.965 | 3.094 | 3.082 | 3.174 | 3.023 | 3.086 | 3.183 | 3.098 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 1.929 | 1.895 | 2.042 | 1.694 | 1.928 | 1.895 | 2.042 | 2.097 | 1.917 | 2.062 | 1.906 |

### all / cz1_tr1: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 10.995 vs best competitor 11.309
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.221 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.041 (p 0.005)
* secondary, significantly worse: longest stall s vs bola: +0.271 (p 0.012)
* secondary, significantly worse: longest stall s vs festive: +0.440 (p 0.032)
* secondary, significantly worse: switches vs dashjs_throughput: +3.443 (p 6.4e-105)
* secondary, significantly worse: switches vs hlsjs: +8.058 (p 1e-136)
* secondary, significantly worse: switches vs festive: +6.883 (p 7.8e-140)
* secondary, significantly worse: switches vs robustmpc: +3.134 (p 1.4e-79)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.210 (p 7.3e-103)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.445 (p 1e-136)
* secondary, significantly worse: smoothness penalty vs festive: +0.533 (p 7.9e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.221 (p 6.7e-104)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.060 (p 6.3e-75)
* secondary, significantly worse: oscillations vs hlsjs: +3.510 (p 6.1e-127)
* secondary, significantly worse: oscillations vs festive: +3.421 (p 1e-126)
* secondary, significantly worse: oscillations vs robustmpc: +2.460 (p 1.3e-95)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.195 (p 5.8e-24)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.656 (p 6.9e-55)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.276 (p 0.56)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.172 (p 0.68)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.443 (p 0.34)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.018 (p 0.45)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.019 (p 0.42)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.4)

### all / cz1_tr1_ev48: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.377
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.024
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.574 vs best competitor 7.680
* scenario ireland_4g:train_B: 0.315 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.034 (p 0.018)
* secondary, significantly worse: longest stall s vs festive: +0.435 (p 0.044)
* secondary, significantly worse: switches vs dashjs_throughput: +3.878 (p 1.8e-112)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.455 (p 0.0043)
* secondary, significantly worse: switches vs hlsjs: +8.494 (p 7.8e-137)
* secondary, significantly worse: switches vs festive: +7.319 (p 3.1e-140)
* secondary, significantly worse: switches vs robustmpc: +3.570 (p 2.1e-90)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.220 (p 3.6e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.455 (p 4.1e-137)
* secondary, significantly worse: smoothness penalty vs festive: +0.543 (p 3.5e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.231 (p 9.3e-109)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.348 (p 8.6e-84)
* secondary, significantly worse: oscillations vs hlsjs: +3.797 (p 6.5e-128)
* secondary, significantly worse: oscillations vs festive: +3.709 (p 3.6e-128)
* secondary, significantly worse: oscillations vs robustmpc: +2.747 (p 1.2e-101)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.238 (p 7.7e-33)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.698 (p 2.1e-59)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.126 (p 0.57)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.022 (p 0.39)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.293 (p 0.75)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.267 (p 0.12)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.095)

### all / cz2_tr1_ev48: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.068
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.128
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.049
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.073
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.969 vs best competitor 7.680
* scenario ireland_4g:train_B: 0.367 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.057 (p 0.00015)
* secondary, significantly worse: longest stall s vs bola: +0.335 (p 0.021)
* secondary, significantly worse: longest stall s vs festive: +0.504 (p 0.0094)
* secondary, significantly worse: switches vs dashjs_throughput: +3.515 (p 3.5e-102)
* secondary, significantly worse: switches vs hlsjs: +8.131 (p 1.1e-134)
* secondary, significantly worse: switches vs festive: +6.956 (p 7.7e-140)
* secondary, significantly worse: switches vs robustmpc: +3.207 (p 2.6e-79)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.193 (p 3.1e-96)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.428 (p 3.2e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.517 (p 3.5e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.204 (p 5.2e-99)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.110 (p 1.2e-73)
* secondary, significantly worse: oscillations vs hlsjs: +3.560 (p 1.5e-124)
* secondary, significantly worse: oscillations vs festive: +3.471 (p 1.6e-125)
* secondary, significantly worse: oscillations vs robustmpc: +2.510 (p 1.3e-93)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.168 (p 1.2e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.629 (p 4.6e-50)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.219 (p 0.76)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.115 (p 0.93)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.386 (p 0.52)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.009 (p 0.53)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.002 (p 0.89)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.092 (p 0.28)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.24)

### all / cz05_tr1_ev48: failed checks

* mean easy vs bba0: tie (+0.191, p 0.21)
* per-session easy vs bba0: won 24/37, median +0.224, p 0.26
* scenario ireland_5g:static per-session vs dashjs_throughput: won 16/41, median -0.717
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.239
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 12/37, median -0.803
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.449
* scenario ireland_4g:static_A per-session vs bola: won 20/50, median -0.034
* scenario norway_3g:car: 0.483 vs best competitor 0.588
* scenario belgium_4g:train: 6.540 vs best competitor 7.680
* scenario ireland_4g:pedestrian_B: 9.102 vs best competitor 9.200
* scenario ireland_4g:train_B: 0.286 vs best competitor 0.596
* secondary, significantly worse: switches vs dashjs_throughput: +4.399 (p 3.5e-123)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.976 (p 9.1e-08)
* secondary, significantly worse: switches vs hlsjs: +9.015 (p 2.2e-138)
* secondary, significantly worse: switches vs festive: +7.840 (p 4.9e-141)
* secondary, significantly worse: switches vs robustmpc: +4.091 (p 1.4e-105)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.262 (p 9.4e-120)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.497 (p 2.9e-138)
* secondary, significantly worse: smoothness penalty vs festive: +0.586 (p 2.4e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.273 (p 6e-119)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.747 (p 3.3e-97)
* secondary, significantly worse: oscillations vs hlsjs: +4.197 (p 2.3e-131)
* secondary, significantly worse: oscillations vs festive: +4.108 (p 2.4e-131)
* secondary, significantly worse: oscillations vs robustmpc: +3.147 (p 7.4e-113)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.322 (p 2e-50)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.782 (p 3.1e-71)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.016 (p 0.015)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.134 (p 0.07)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.013 (p 0.4)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.122 (p 0.88)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.291 (p 0.28)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.002 (p 0.51)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.103 (p 0.79)

### all / cx1_tr1: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 10.995 vs best competitor 11.309
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.221 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.042 (p 0.004)
* secondary, significantly worse: longest stall s vs bola: +0.271 (p 0.011)
* secondary, significantly worse: longest stall s vs festive: +0.440 (p 0.031)
* secondary, significantly worse: switches vs dashjs_throughput: +3.427 (p 1.3e-104)
* secondary, significantly worse: switches vs hlsjs: +8.042 (p 1e-136)
* secondary, significantly worse: switches vs festive: +6.867 (p 1.2e-139)
* secondary, significantly worse: switches vs robustmpc: +3.118 (p 2.7e-79)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.210 (p 7.3e-103)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.445 (p 1e-136)
* secondary, significantly worse: smoothness penalty vs festive: +0.533 (p 8e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.221 (p 7.4e-104)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.043 (p 1.8e-74)
* secondary, significantly worse: oscillations vs hlsjs: +3.493 (p 6.3e-127)
* secondary, significantly worse: oscillations vs festive: +3.404 (p 1e-126)
* secondary, significantly worse: oscillations vs robustmpc: +2.443 (p 4.1e-95)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.195 (p 9.8e-24)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.655 (p 7.2e-55)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.279 (p 0.52)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.176 (p 0.71)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.447 (p 0.3)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.020 (p 0.4)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.003 (p 0.46)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.4)

### all / cx1_tr1_ev48: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.377
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.024
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.574 vs best competitor 7.680
* scenario ireland_4g:train_B: 0.315 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.034 (p 0.018)
* secondary, significantly worse: longest stall s vs festive: +0.435 (p 0.044)
* secondary, significantly worse: switches vs dashjs_throughput: +3.878 (p 1.8e-112)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.455 (p 0.0043)
* secondary, significantly worse: switches vs hlsjs: +8.494 (p 7.8e-137)
* secondary, significantly worse: switches vs festive: +7.319 (p 3.1e-140)
* secondary, significantly worse: switches vs robustmpc: +3.570 (p 2.1e-90)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.220 (p 3.6e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.455 (p 4.1e-137)
* secondary, significantly worse: smoothness penalty vs festive: +0.543 (p 3.5e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.231 (p 9.3e-109)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.348 (p 8.6e-84)
* secondary, significantly worse: oscillations vs hlsjs: +3.797 (p 6.5e-128)
* secondary, significantly worse: oscillations vs festive: +3.709 (p 3.6e-128)
* secondary, significantly worse: oscillations vs robustmpc: +2.747 (p 1.2e-101)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.238 (p 7.7e-33)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.698 (p 2.1e-59)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.126 (p 0.57)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.022 (p 0.39)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.293 (p 0.75)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.267 (p 0.12)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.095)

### all / cx2_tr1_ev48: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.068
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.128
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.049
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.073
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.969 vs best competitor 7.680
* scenario ireland_4g:train_B: 0.367 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.057 (p 0.00015)
* secondary, significantly worse: longest stall s vs bola: +0.335 (p 0.021)
* secondary, significantly worse: longest stall s vs festive: +0.504 (p 0.0094)
* secondary, significantly worse: switches vs dashjs_throughput: +3.515 (p 3.5e-102)
* secondary, significantly worse: switches vs hlsjs: +8.131 (p 1.1e-134)
* secondary, significantly worse: switches vs festive: +6.956 (p 7.7e-140)
* secondary, significantly worse: switches vs robustmpc: +3.207 (p 2.6e-79)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.193 (p 3.1e-96)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.428 (p 3.2e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.517 (p 3.5e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.204 (p 5.2e-99)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.110 (p 1.2e-73)
* secondary, significantly worse: oscillations vs hlsjs: +3.560 (p 1.5e-124)
* secondary, significantly worse: oscillations vs festive: +3.471 (p 1.6e-125)
* secondary, significantly worse: oscillations vs robustmpc: +2.510 (p 1.3e-93)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.168 (p 1.2e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.629 (p 4.6e-50)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.219 (p 0.76)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.115 (p 0.93)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.386 (p 0.52)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.009 (p 0.53)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.002 (p 0.89)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.092 (p 0.28)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.24)

### all / cx1_tr15_ev48: failed checks

* mean easy vs bba0: tie (+0.048, p 0.8)
* per-session easy vs bba0: won 23/37, median +0.143, p 0.76
* per-session hard vs bola: won 144/335, median -0.069, p 0.19
* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.214
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.125
* scenario norway_3g:train per-session vs bola: won 6/19, median -0.122
* scenario norway_3g:train per-session vs festive: won 8/19, median -0.053
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.537
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.045
* scenario norway_3g:ferry per-session vs festive: won 9/21, median -0.051
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.096
* scenario norway_3g:tram per-session vs bola: won 34/107, median -0.049
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.876
* scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.337
* scenario ireland_4g:static_A per-session vs bola: won 8/50, median -0.245
* scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.207
* scenario belgium_4g:bus: 13.925 vs best competitor 13.966
* scenario norway_3g:car: 0.303 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.212 vs best competitor 11.309
* scenario belgium_4g:foot: 12.411 vs best competitor 12.498
* scenario belgium_4g:train: 6.506 vs best competitor 7.680
* scenario ireland_4g:pedestrian_B: 8.672 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.536 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.631 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.329 vs best competitor 0.596
* secondary, significantly worse: switches vs dashjs_throughput: +1.783 (p 6.5e-42)
* secondary, significantly worse: switches vs hlsjs: +6.398 (p 1.3e-132)
* secondary, significantly worse: switches vs festive: +5.223 (p 1.1e-128)
* secondary, significantly worse: switches vs robustmpc: +1.474 (p 7.7e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.089 (p 3.5e-21)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.325 (p 3.1e-134)
* secondary, significantly worse: smoothness penalty vs festive: +0.413 (p 1.6e-137)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.101 (p 5.1e-31)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.134 (p 9.8e-30)
* secondary, significantly worse: oscillations vs hlsjs: +2.584 (p 3.1e-114)
* secondary, significantly worse: oscillations vs festive: +2.495 (p 6.8e-115)
* secondary, significantly worse: oscillations vs robustmpc: +1.534 (p 1.5e-55)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.692 (p 5.9e-119)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.325 (p 7.9e-53)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.152 (p 3.5e-91)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.094 (p 2.1e-35)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.019 (p 0.039)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.080 (p 2e-31)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.025 (p 1.7e-13)
* secondary, significantly worse: log QoE vs bola: -0.045 (p 2.5e-05)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.166 (p 0.73)

### all / cz1_tr1_ev16: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.096
* scenario norway_3g:tram per-session vs bola: won 40/107, median -0.020
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.055 vs best competitor 11.309
* scenario belgium_4g:train: 6.638 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.298 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.039 (p 0.0078)
* secondary, significantly worse: longest stall s vs bola: +0.317 (p 0.014)
* secondary, significantly worse: longest stall s vs festive: +0.486 (p 0.018)
* secondary, significantly worse: switches vs dashjs_throughput: +3.612 (p 2.8e-107)
* secondary, significantly worse: switches vs hlsjs: +8.228 (p 2.1e-136)
* secondary, significantly worse: switches vs festive: +7.052 (p 9.5e-140)
* secondary, significantly worse: switches vs robustmpc: +3.304 (p 6.8e-83)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.211 (p 1.9e-104)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.446 (p 1.2e-136)
* secondary, significantly worse: smoothness penalty vs festive: +0.535 (p 5.4e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.222 (p 5.1e-105)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.150 (p 2.7e-78)
* secondary, significantly worse: oscillations vs hlsjs: +3.600 (p 4.6e-127)
* secondary, significantly worse: oscillations vs festive: +3.511 (p 4.3e-127)
* secondary, significantly worse: oscillations vs robustmpc: +2.549 (p 4.1e-97)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.210 (p 4.7e-28)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.670 (p 3.3e-56)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.252 (p 0.77)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.148 (p 0.6)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.419 (p 0.46)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.189 (p 0.12)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.18)

### all / tr1_ev96: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.213
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.128
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.027
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.049
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.088
* scenario norway_3g:tram per-session vs bola: won 37/107, median -0.049
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.029
* scenario norway_3g:car: 0.445 vs best competitor 0.588
* scenario belgium_4g:train: 6.993 vs best competitor 7.680
* scenario ireland_4g:train_B: 0.356 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.078 (p 3.8e-07)
* secondary, significantly worse: longest stall s vs bola: +0.414 (p 0.00063)
* secondary, significantly worse: longest stall s vs festive: +0.583 (p 0.00045)
* secondary, significantly worse: switches vs dashjs_throughput: +3.562 (p 1.6e-98)
* secondary, significantly worse: switches vs hlsjs: +8.177 (p 4.9e-134)
* secondary, significantly worse: switches vs festive: +7.002 (p 3e-140)
* secondary, significantly worse: switches vs robustmpc: +3.254 (p 4.1e-76)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.187 (p 1.3e-91)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.422 (p 3.6e-134)
* secondary, significantly worse: smoothness penalty vs festive: +0.511 (p 2.4e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.198 (p 3.3e-93)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.200 (p 4.9e-73)
* secondary, significantly worse: oscillations vs hlsjs: +3.650 (p 5.7e-124)
* secondary, significantly worse: oscillations vs festive: +3.561 (p 1.4e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.600 (p 1e-93)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.156 (p 5.8e-19)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.616 (p 1.1e-46)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.019 (p 0.0044)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.268 (p 0.26)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.164 (p 0.63)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.435 (p 0.15)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.014 (p 0.43)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.024 (p 0.078)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.016 (p 0.28)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.139 (p 0.2)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.005 (p 0.29)

### all / cx1_tr1_ev48_rb8: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.377
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.027
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.048
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.014
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.622 vs best competitor 7.680
* scenario ireland_4g:train_B: 0.310 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.033 (p 0.023)
* secondary, significantly worse: switches vs dashjs_throughput: +3.875 (p 7.1e-112)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.452 (p 0.0046)
* secondary, significantly worse: switches vs hlsjs: +8.490 (p 7.8e-137)
* secondary, significantly worse: switches vs festive: +7.315 (p 2.3e-140)
* secondary, significantly worse: switches vs robustmpc: +3.567 (p 2.2e-90)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.223 (p 1.8e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.458 (p 4.1e-137)
* secondary, significantly worse: smoothness penalty vs festive: +0.546 (p 3.5e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.234 (p 8.5e-110)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.396 (p 5.9e-85)
* secondary, significantly worse: oscillations vs hlsjs: +3.845 (p 4.6e-128)
* secondary, significantly worse: oscillations vs festive: +3.757 (p 2.6e-128)
* secondary, significantly worse: oscillations vs robustmpc: +2.795 (p 1e-102)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.248 (p 7e-35)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.708 (p 2.5e-60)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.027 (p 0.19)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.194 (p 0.27)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.178 (p 0.34)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.347 (p 0.11)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.010 (p 0.069)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| cz1_tr1 | 3.958 | 11.014 | 5.360 | 1.318 | 9/10 | 4 | 20 | 5 |
| cz1_tr1_ev48 | 3.971 | 10.967 | 5.360 | 1.353 | 9/10 | 5 | 19 | 6 |
| cz2_tr1_ev48 | 4.044 | 11.059 | 5.447 | 1.406 | 9/10 | 3 | 24 | 2 |
| cz05_tr1_ev48 | 3.917 | 10.735 | 5.285 | 1.349 | 8/10 | 6 | 19 | 6 |
| cx1_tr1 | 3.957 | 11.014 | 5.357 | 1.319 | 9/10 | 4 | 20 | 5 |
| cx1_tr1_ev48 | 3.971 | 10.967 | 5.360 | 1.353 | 9/10 | 5 | 19 | 6 |
| cx2_tr1_ev48 | 4.044 | 11.059 | 5.447 | 1.406 | 9/10 | 3 | 24 | 2 |
| cx1_tr15_ev48 | 3.731 | 10.481 | 5.093 | 1.178 | 6/10 | 11 | 20 | 3 |
| cz1_tr1_ev16 | 3.953 | 11.014 | 5.352 | 1.316 | 9/10 | 4 | 21 | 5 |
| tr1_ev96 | 4.053 | 11.193 | 5.459 | 1.398 | 9/10 | 2 | 25 | 2 |
| cx1_tr1_ev48_rb8 | 3.997 | 10.940 | 5.362 | 1.418 | 9/10 | 5 | 18 | 7 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | cz1_tr1 | cz1_tr1_ev48 | cz2_tr1_ev48 | cz05_tr1_ev48 | cx1_tr1 | cx1_tr1_ev48 | cx2_tr1_ev48 | cx1_tr15_ev48 | cz1_tr1_ev16 | tr1_ev96 | cx1_tr1_ev48_rb8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 4.531 | 4.343 | 4.451 | 4.112 | 4.537 | 4.343 | 4.451 | 3.787 | 4.501 | 4.506 | 4.204 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 0.644 | 0.607 | 0.644 | 0.568 | 0.647 | 0.607 | 0.644 | 0.492 | 0.627 | 0.659 | 0.595 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.292 | 0.288 | 0.319 | 0.256 | 0.293 | 0.288 | 0.319 | 0.222 | 0.292 | 0.347 | 0.286 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 3.461 | 3.433 | 3.521 | 3.214 | 3.462 | 3.433 | 3.521 | 3.094 | 3.487 | 3.590 | 3.301 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 10.842 | 11.156 | 10.746 | 11.717 | 10.829 | 11.156 | 10.746 | 8.608 | 10.915 | 10.746 | 11.159 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.683 | 0.692 | 0.662 | 0.734 | 0.683 | 0.692 | 0.662 | 0.529 | 0.683 | 0.654 | 0.696 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.666 | 3.837 | 3.559 | 4.271 | 3.653 | 3.837 | 3.559 | 2.322 | 3.681 | 3.617 | 3.908 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 6.616 | 6.576 | 6.655 | 6.490 | 6.617 | 6.576 | 6.655 | 5.992 | 6.602 | 6.674 | 6.562 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 3.043 | 3.034 | 3.036 | 3.028 | 3.043 | 3.034 | 3.036 | 2.925 | 3.037 | 3.018 | 3.032 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -0.240 | -0.097 | -0.099 | 0.010 | -0.245 | -0.097 | -0.099 | 0.050 | -0.224 | -0.128 | 0.026 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 2.285 | 2.266 | 2.275 | 2.257 | 2.285 | 2.266 | 2.275 | 2.175 | 2.274 | 2.259 | 2.267 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 3.276 | 3.279 | 3.382 | 3.183 | 3.274 | 3.279 | 3.382 | 3.202 | 3.270 | 3.398 | 3.301 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 1.910 | 1.896 | 2.058 | 1.715 | 1.909 | 1.896 | 2.058 | 2.145 | 1.904 | 2.090 | 1.909 |

### irish4g / cz1_tr1: failed checks

* mean easy vs bba0: tie (+0.385, p 0.065)
* per-session easy vs bba0: won 19/26, median +0.330, p 0.073
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario ireland_4g:train_B: -0.221 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.639 (p 0.002)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.719 (p 0.0046)
* secondary, significantly worse: stall events vs robustmpc: +0.078 (p 0.012)
* secondary, significantly worse: sessions with a stall vs festive: +0.097 (p 1e-07)
* secondary, significantly worse: longest stall s vs bola: +0.532 (p 0.00032)
* secondary, significantly worse: longest stall s vs festive: +0.687 (p 0.00057)
* secondary, significantly worse: switches vs dashjs_throughput: +3.327 (p 2.2e-69)
* secondary, significantly worse: switches vs hlsjs: +8.564 (p 4.5e-93)
* secondary, significantly worse: switches vs festive: +7.437 (p 8.6e-95)
* secondary, significantly worse: switches vs robustmpc: +3.180 (p 2.9e-54)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.237 (p 1.2e-71)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.530 (p 3.1e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.628 (p 5.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.252 (p 3.8e-75)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.963 (p 9.9e-48)
* secondary, significantly worse: oscillations vs hlsjs: +3.547 (p 1.1e-86)
* secondary, significantly worse: oscillations vs festive: +3.476 (p 1.5e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.480 (p 9.8e-66)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.211 (p 7.5e-17)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.732 (p 4.8e-36)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.542 (p 0.067)
* secondary, worse mean (n.s.): stall events vs bola: +0.020 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.14)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.008 (p 0.63)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.11)

### irish4g / cz1_tr1_ev48: failed checks

* mean easy vs bba0: tie (+0.339, p 0.11)
* per-session easy vs bba0: won 16/26, median +0.265, p 0.17
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.024
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario ireland_4g:train_B: 0.315 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.451 (p 0.033)
* secondary, significantly worse: sessions with a stall vs festive: +0.093 (p 1.8e-07)
* secondary, significantly worse: longest stall s vs bola: +0.503 (p 0.0034)
* secondary, significantly worse: longest stall s vs festive: +0.659 (p 0.0012)
* secondary, significantly worse: switches vs dashjs_throughput: +3.641 (p 2.4e-74)
* secondary, significantly worse: switches vs hlsjs: +8.878 (p 2.9e-93)
* secondary, significantly worse: switches vs festive: +7.751 (p 7.4e-95)
* secondary, significantly worse: switches vs robustmpc: +3.493 (p 1.8e-59)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.246 (p 4.3e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.539 (p 2e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.637 (p 5.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.261 (p 2.9e-77)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.134 (p 5.2e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.719 (p 2.2e-87)
* secondary, significantly worse: oscillations vs festive: +3.647 (p 1.1e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.651 (p 3.6e-68)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.251 (p 7.7e-22)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.773 (p 1.3e-38)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.017 (p 0.011)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.353 (p 0.14)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.530 (p 0.093)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.041 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.019 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.005 (p 0.8)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.006 (p 0.2)

### irish4g / cz2_tr1_ev48: failed checks

* per-session easy vs bba0: won 18/26, median +0.350, p 0.058
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.073
* scenario ireland_4g:train_B: 0.367 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.559 (p 0.0022)
* secondary, significantly worse: rebuffer s vs festive: +0.461 (p 0.017)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.639 (p 0.0049)
* secondary, significantly worse: stall events vs robustmpc: +0.078 (p 0.0061)
* secondary, significantly worse: sessions with a stall vs bola: +0.049 (p 0.0024)
* secondary, significantly worse: sessions with a stall vs festive: +0.124 (p 6e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.036 (p 0.038)
* secondary, significantly worse: longest stall s vs bola: +0.591 (p 0.00031)
* secondary, significantly worse: longest stall s vs festive: +0.747 (p 4e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.231 (p 4.3e-66)
* secondary, significantly worse: switches vs hlsjs: +8.468 (p 4.3e-92)
* secondary, significantly worse: switches vs festive: +7.341 (p 1.5e-94)
* secondary, significantly worse: switches vs robustmpc: +3.083 (p 1.2e-50)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.216 (p 2.2e-66)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.510 (p 1.1e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.607 (p 5.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.231 (p 6.5e-70)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.856 (p 2.5e-45)
* secondary, significantly worse: oscillations vs hlsjs: +3.441 (p 6.9e-84)
* secondary, significantly worse: oscillations vs festive: +3.369 (p 4.4e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.373 (p 7.5e-61)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.172 (p 5.1e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.694 (p 2.6e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.015 (p 0.02)
* secondary, worse mean (n.s.): stall events vs bola: +0.020 (p 0.16)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.004 (p 0.28)

### irish4g / cz05_tr1_ev48: failed checks

* mean easy vs bba0: tie (+0.107, p 0.59)
* per-session easy vs bba0: won 15/26, median +0.204, p 0.73
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.449
* scenario ireland_4g:static_A per-session vs bola: won 20/50, median -0.034
* scenario ireland_4g:pedestrian_B: 9.102 vs best competitor 9.200
* scenario ireland_4g:train_B: 0.286 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.061 (p 0.00052)
* secondary, significantly worse: longest stall s vs festive: +0.440 (p 0.038)
* secondary, significantly worse: switches vs dashjs_throughput: +4.202 (p 1.8e-82)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.366 (p 0.044)
* secondary, significantly worse: switches vs hlsjs: +9.439 (p 5.3e-94)
* secondary, significantly worse: switches vs festive: +8.312 (p 2e-95)
* secondary, significantly worse: switches vs robustmpc: +4.054 (p 3.6e-71)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.288 (p 2.5e-82)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.582 (p 5.3e-94)
* secondary, significantly worse: smoothness penalty vs festive: +0.679 (p 7.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.303 (p 5.9e-84)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.568 (p 3.6e-63)
* secondary, significantly worse: oscillations vs hlsjs: +4.153 (p 2.5e-89)
* secondary, significantly worse: oscillations vs festive: +4.081 (p 2.5e-89)
* secondary, significantly worse: oscillations vs robustmpc: +3.085 (p 1.3e-77)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.338 (p 1.7e-34)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.859 (p 8.5e-46)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.023 (p 0.0026)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.012 (p 0.043)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.220 (p 0.65)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.122 (p 0.63)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.299 (p 0.95)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.002 (p 0.95)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.285 (p 0.19)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.152 (p 0.82)

### irish4g / cx1_tr1: failed checks

* mean easy vs bba0: tie (+0.385, p 0.065)
* per-session easy vs bba0: won 19/26, median +0.330, p 0.073
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario ireland_4g:train_B: -0.221 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.644 (p 0.0016)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.724 (p 0.0036)
* secondary, significantly worse: stall events vs robustmpc: +0.081 (p 0.0084)
* secondary, significantly worse: sessions with a stall vs festive: +0.098 (p 6.9e-08)
* secondary, significantly worse: longest stall s vs bola: +0.532 (p 0.0003)
* secondary, significantly worse: longest stall s vs festive: +0.688 (p 0.00052)
* secondary, significantly worse: switches vs dashjs_throughput: +3.314 (p 3.5e-69)
* secondary, significantly worse: switches vs hlsjs: +8.551 (p 4.5e-93)
* secondary, significantly worse: switches vs festive: +7.424 (p 8.9e-95)
* secondary, significantly worse: switches vs robustmpc: +3.166 (p 3.8e-54)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.237 (p 1.2e-71)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.530 (p 3.1e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.628 (p 5.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.252 (p 3.8e-75)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.949 (p 2.2e-47)
* secondary, significantly worse: oscillations vs hlsjs: +3.534 (p 1.1e-86)
* secondary, significantly worse: oscillations vs festive: +3.463 (p 1.5e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.466 (p 1.5e-65)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.211 (p 1e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.732 (p 5e-36)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.547 (p 0.06)
* secondary, worse mean (n.s.): stall events vs bola: +0.024 (p 0.13)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.024 (p 0.11)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.010 (p 0.56)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.11)

### irish4g / cx1_tr1_ev48: failed checks

* mean easy vs bba0: tie (+0.339, p 0.11)
* per-session easy vs bba0: won 16/26, median +0.265, p 0.17
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.024
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario ireland_4g:train_B: 0.315 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.451 (p 0.033)
* secondary, significantly worse: sessions with a stall vs festive: +0.093 (p 1.8e-07)
* secondary, significantly worse: longest stall s vs bola: +0.503 (p 0.0034)
* secondary, significantly worse: longest stall s vs festive: +0.659 (p 0.0012)
* secondary, significantly worse: switches vs dashjs_throughput: +3.641 (p 2.4e-74)
* secondary, significantly worse: switches vs hlsjs: +8.878 (p 2.9e-93)
* secondary, significantly worse: switches vs festive: +7.751 (p 7.4e-95)
* secondary, significantly worse: switches vs robustmpc: +3.493 (p 1.8e-59)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.246 (p 4.3e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.539 (p 2e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.637 (p 5.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.261 (p 2.9e-77)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.134 (p 5.2e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.719 (p 2.2e-87)
* secondary, significantly worse: oscillations vs festive: +3.647 (p 1.1e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.651 (p 3.6e-68)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.251 (p 7.7e-22)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.773 (p 1.3e-38)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.017 (p 0.011)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.353 (p 0.14)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.530 (p 0.093)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.041 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.019 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.005 (p 0.8)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.006 (p 0.2)

### irish4g / cx2_tr1_ev48: failed checks

* per-session easy vs bba0: won 18/26, median +0.350, p 0.058
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.073
* scenario ireland_4g:train_B: 0.367 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.559 (p 0.0022)
* secondary, significantly worse: rebuffer s vs festive: +0.461 (p 0.017)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.639 (p 0.0049)
* secondary, significantly worse: stall events vs robustmpc: +0.078 (p 0.0061)
* secondary, significantly worse: sessions with a stall vs bola: +0.049 (p 0.0024)
* secondary, significantly worse: sessions with a stall vs festive: +0.124 (p 6e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.036 (p 0.038)
* secondary, significantly worse: longest stall s vs bola: +0.591 (p 0.00031)
* secondary, significantly worse: longest stall s vs festive: +0.747 (p 4e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.231 (p 4.3e-66)
* secondary, significantly worse: switches vs hlsjs: +8.468 (p 4.3e-92)
* secondary, significantly worse: switches vs festive: +7.341 (p 1.5e-94)
* secondary, significantly worse: switches vs robustmpc: +3.083 (p 1.2e-50)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.216 (p 2.2e-66)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.510 (p 1.1e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.607 (p 5.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.231 (p 6.5e-70)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.856 (p 2.5e-45)
* secondary, significantly worse: oscillations vs hlsjs: +3.441 (p 6.9e-84)
* secondary, significantly worse: oscillations vs festive: +3.369 (p 4.4e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.373 (p 7.5e-61)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.172 (p 5.1e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.694 (p 2.6e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.015 (p 0.02)
* secondary, worse mean (n.s.): stall events vs bola: +0.020 (p 0.16)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.004 (p 0.28)

### irish4g / cx1_tr15_ev48: failed checks

* mean easy vs bba0: tie (-0.147, p 0.52)
* per-session easy vs bba0: won 14/26, median +0.163, p 0.51
* per-session hard vs bola: won 103/241, median -0.076, p 0.51
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 6/18, median -0.876
* scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.337
* scenario ireland_4g:static_A per-session vs bola: won 8/50, median -0.245
* scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.207
* scenario ireland_4g:pedestrian_B: 8.672 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.536 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.631 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.329 vs best competitor 0.596
* secondary, significantly worse: switches vs dashjs_throughput: +1.093 (p 8.5e-17)
* secondary, significantly worse: switches vs hlsjs: +6.331 (p 3.1e-91)
* secondary, significantly worse: switches vs festive: +5.203 (p 3.5e-87)
* secondary, significantly worse: switches vs robustmpc: +0.946 (p 8.5e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.083 (p 3.6e-09)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.376 (p 1.2e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.474 (p 2.1e-93)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.098 (p 1.4e-18)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.619 (p 5.5e-10)
* secondary, significantly worse: oscillations vs hlsjs: +2.203 (p 5.4e-76)
* secondary, significantly worse: oscillations vs festive: +2.132 (p 6e-77)
* secondary, significantly worse: oscillations vs robustmpc: +1.136 (p 3.8e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.835 (p 1.9e-88)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.416 (p 3.5e-42)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.356 (p 5e-65)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.127 (p 2.4e-37)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.051 (p 6.6e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.115 (p 4.4e-36)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.009 (p 1.7e-08)
* secondary, significantly worse: log QoE vs bola: -0.039 (p 0.016)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.027 (p 0.13)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.164 (p 0.46)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.320 (p 0.41)

### irish4g / cz1_tr1_ev16: failed checks

* mean easy vs bba0: tie (+0.385, p 0.065)
* per-session easy vs bba0: won 19/26, median +0.330, p 0.073
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario ireland_4g:train_B: -0.298 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.609 (p 0.0027)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.689 (p 0.0069)
* secondary, significantly worse: stall events vs robustmpc: +0.061 (p 0.034)
* secondary, significantly worse: sessions with a stall vs festive: +0.097 (p 7.9e-08)
* secondary, significantly worse: longest stall s vs bola: +0.558 (p 0.00018)
* secondary, significantly worse: longest stall s vs festive: +0.713 (p 0.00045)
* secondary, significantly worse: switches vs dashjs_throughput: +3.400 (p 1.7e-70)
* secondary, significantly worse: switches vs hlsjs: +8.637 (p 4.4e-93)
* secondary, significantly worse: switches vs festive: +7.510 (p 8.2e-95)
* secondary, significantly worse: switches vs robustmpc: +3.253 (p 2.2e-55)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.237 (p 2.9e-72)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.531 (p 3e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.628 (p 5.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.252 (p 1.4e-75)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.978 (p 1.1e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.563 (p 4.7e-87)
* secondary, significantly worse: oscillations vs festive: +3.492 (p 3.6e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.495 (p 5.6e-66)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.225 (p 4.8e-19)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.747 (p 8e-37)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.014 (p 0.029)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.512 (p 0.083)
* secondary, worse mean (n.s.): stall events vs bola: +0.003 (p 0.42)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.14)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.008 (p 0.62)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.003 (p 0.48)

### irish4g / tr1_ev96: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.029
* scenario ireland_4g:train_B: 0.356 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.613 (p 0.00012)
* secondary, significantly worse: rebuffer s vs festive: +0.516 (p 0.0027)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.693 (p 0.00022)
* secondary, significantly worse: stall events vs robustmpc: +0.093 (p 0.00096)
* secondary, significantly worse: sessions with a stall vs bola: +0.078 (p 4e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.153 (p 1.1e-14)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.064 (p 0.00025)
* secondary, significantly worse: longest stall s vs bola: +0.661 (p 3.3e-06)
* secondary, significantly worse: longest stall s vs festive: +0.816 (p 1.7e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.231 (p 2.2e-62)
* secondary, significantly worse: switches vs hlsjs: +8.468 (p 4.5e-91)
* secondary, significantly worse: switches vs festive: +7.341 (p 5.9e-95)
* secondary, significantly worse: switches vs robustmpc: +3.083 (p 8.7e-48)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.209 (p 1.3e-61)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.502 (p 8.5e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.599 (p 7.4e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.223 (p 2.5e-66)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.914 (p 2.3e-44)
* secondary, significantly worse: oscillations vs hlsjs: +3.498 (p 4e-84)
* secondary, significantly worse: oscillations vs festive: +3.427 (p 1.2e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.431 (p 7.4e-61)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.154 (p 6.1e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.675 (p 1.3e-29)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.033 (p 6.9e-05)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.022 (p 0.002)
* secondary, worse mean (n.s.): stall events vs bola: +0.036 (p 0.057)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.022 (p 0.21)

### irish4g / cx1_tr1_ev48_rb8: failed checks

* mean easy vs bba0: tie (+0.312, p 0.14)
* per-session easy vs bba0: won 15/26, median +0.224, p 0.21
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.048
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.014
* scenario ireland_4g:train_B: 0.310 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.092 (p 3.3e-07)
* secondary, significantly worse: longest stall s vs bola: +0.371 (p 0.023)
* secondary, significantly worse: longest stall s vs festive: +0.527 (p 0.0065)
* secondary, significantly worse: switches vs dashjs_throughput: +3.644 (p 1.3e-73)
* secondary, significantly worse: switches vs hlsjs: +8.881 (p 3e-93)
* secondary, significantly worse: switches vs festive: +7.754 (p 5.3e-95)
* secondary, significantly worse: switches vs robustmpc: +3.497 (p 2e-59)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.251 (p 2.9e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.544 (p 2e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.641 (p 5.8e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.265 (p 4.7e-78)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.205 (p 4.1e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.790 (p 1.7e-87)
* secondary, significantly worse: oscillations vs festive: +3.719 (p 7.6e-88)
* secondary, significantly worse: oscillations vs robustmpc: +2.722 (p 3.1e-69)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.266 (p 1.1e-23)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.787 (p 2.3e-39)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.019 (p 0.0065)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.311 (p 0.17)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.214 (p 0.3)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.391 (p 0.43)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.029 (p 0.31)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.27)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.003 (p 0.88)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.008 (p 0.12)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| cz1_tr1 | 3.106 | 14.152 | 3.626 | 0.796 | 11/14 | 13 | 15 | 2 |
| cz1_tr1_ev48 | 3.070 | 14.115 | 3.600 | 0.742 | 12/14 | 13 | 18 | 2 |
| cz2_tr1_ev48 | 3.122 | 14.137 | 3.645 | 0.808 | 12/14 | 13 | 16 | 3 |
| cz05_tr1_ev48 | 2.953 | 13.959 | 3.506 | 0.582 | 12/14 | 14 | 20 | 3 |
| cx1_tr1 | 3.106 | 14.152 | 3.626 | 0.797 | 11/14 | 13 | 15 | 2 |
| cx1_tr1_ev48 | 3.070 | 14.115 | 3.600 | 0.742 | 12/14 | 13 | 18 | 2 |
| cx2_tr1_ev48 | 3.122 | 14.137 | 3.645 | 0.808 | 12/14 | 13 | 16 | 3 |
| cx1_tr15_ev48 | 2.984 | 14.080 | 3.559 | 0.560 | 9/14 | 23 | 18 | 4 |
| cz1_tr1_ev16 | 3.092 | 14.145 | 3.605 | 0.794 | 11/14 | 13 | 15 | 4 |
| tr1_ev96 | 3.110 | 14.223 | 3.616 | 0.821 | 12/14 | 12 | 17 | 4 |
| cx1_tr1_ev48_rb8 | 3.074 | 14.115 | 3.601 | 0.749 | 12/14 | 13 | 18 | 2 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | cz1_tr1 | cz1_tr1_ev48 | cz2_tr1_ev48 | cz05_tr1_ev48 | cx1_tr1 | cx1_tr1_ev48 | cx2_tr1_ev48 | cx1_tr15_ev48 | cz1_tr1_ev16 | tr1_ev96 | cx1_tr1_ev48_rb8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 2.852 | 2.780 | 2.842 | 2.768 | 2.852 | 2.780 | 2.842 | 2.661 | 2.840 | 2.880 | 2.765 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.564 | 0.529 | 0.536 | 0.526 | 0.564 | 0.529 | 0.536 | 0.512 | 0.536 | 0.519 | 0.526 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.215 | 0.201 | 0.208 | 0.201 | 0.215 | 0.201 | 0.208 | 0.194 | 0.208 | 0.215 | 0.201 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.202 | 3.246 | 3.275 | 3.254 | 3.202 | 3.246 | 3.275 | 3.120 | 3.291 | 3.375 | 3.246 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.218 | 9.903 | 9.637 | 10.343 | 9.197 | 9.903 | 9.637 | 8.730 | 9.585 | 9.779 | 9.886 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.380 | 0.392 | 0.371 | 0.434 | 0.380 | 0.392 | 0.371 | 0.328 | 0.383 | 0.369 | 0.391 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.529 | 4.055 | 3.900 | 4.384 | 3.505 | 4.055 | 3.900 | 3.457 | 3.772 | 4.055 | 4.055 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.063 | 5.016 | 5.066 | 4.937 | 5.063 | 5.016 | 5.066 | 4.827 | 5.048 | 5.066 | 5.014 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.632 | 2.632 | 2.638 | 2.622 | 2.632 | 2.632 | 2.638 | 2.596 | 2.635 | 2.634 | 2.632 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.245 | -0.231 | -0.223 | -0.340 | -0.245 | -0.231 | -0.223 | -0.234 | -0.250 | -0.260 | -0.217 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.597 | 1.560 | 1.567 | 1.545 | 1.597 | 1.560 | 1.567 | 1.508 | 1.579 | 1.553 | 1.560 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.726 | 2.678 | 2.751 | 2.519 | 2.727 | 2.678 | 2.751 | 2.656 | 2.709 | 2.742 | 2.683 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.966 | 1.894 | 2.009 | 1.650 | 1.967 | 1.894 | 2.009 | 2.000 | 1.942 | 2.004 | 1.900 |

### v3pool / cz1_tr1: failed checks

* per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* mean easy vs bba0: tie (+0.583, p 0.063)
* per-session easy vs bba0: won 9/11, median +0.265, p 0.084
* mean easy vs hlsjs: tie (+1.277, p 0.072)
* per-session easy vs hlsjs: won 7/11, median +0.444, p 0.11
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 10.995 vs best competitor 11.309
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.678 (p 7.9e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.097 (p 0.00052)
* secondary, significantly worse: switches vs hlsjs: +7.024 (p 1.2e-43)
* secondary, significantly worse: switches vs festive: +5.751 (p 4.9e-45)
* secondary, significantly worse: switches vs robustmpc: +3.042 (p 1.3e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.154 (p 6.9e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.271 (p 1.8e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.341 (p 4.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.158 (p 1.3e-30)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.260 (p 7.9e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.433 (p 2e-41)
* secondary, significantly worse: oscillations vs festive: +3.308 (p 2.4e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.419 (p 3.3e-31)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.163 (p 2.1e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.499 (p 1.5e-24)
* secondary, worse mean (n.s.): switches vs bola: +0.183 (p 0.36)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.145 (p 0.23)

### v3pool / cz1_tr1_ev48: failed checks

* per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* mean easy vs bba0: tie (+0.545, p 0.066)
* per-session easy vs bba0: won 9/11, median +0.245, p 0.084
* mean easy vs hlsjs: tie (+1.240, p 0.076)
* per-session easy vs hlsjs: won 7/11, median +0.444, p 0.12
* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.377
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.574 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +4.363 (p 4.8e-39)
* secondary, significantly worse: switches vs bola: +0.869 (p 0.011)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.782 (p 7.5e-07)
* secondary, significantly worse: switches vs hlsjs: +7.709 (p 7.7e-44)
* secondary, significantly worse: switches vs festive: +6.436 (p 9.4e-46)
* secondary, significantly worse: switches vs robustmpc: +3.727 (p 3.4e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.166 (p 6.8e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.283 (p 1.8e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.353 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.170 (p 1.1e-33)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.785 (p 4.7e-32)
* secondary, significantly worse: oscillations vs bola: +0.484 (p 0.032)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.671 (p 0.01)
* secondary, significantly worse: oscillations vs hlsjs: +3.958 (p 1.5e-41)
* secondary, significantly worse: oscillations vs festive: +3.834 (p 1.7e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.945 (p 1.6e-34)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.210 (p 1.2e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.546 (p 1.6e-26)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.004 (p 0.19)
* secondary, worse mean (n.s.): log QoE vs bola: -0.005 (p 0.47)

### v3pool / cz2_tr1_ev48: failed checks

* per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* mean easy vs bba0: tie (+0.568, p 0.07)
* per-session easy vs bba0: won 9/11, median +0.245, p 0.084
* mean easy vs hlsjs: tie (+1.262, p 0.077)
* per-session easy vs hlsjs: won 7/11, median +0.444, p 0.12
* scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.068
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.128
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.049
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.969 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +4.097 (p 3.6e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.516 (p 2.5e-05)
* secondary, significantly worse: switches vs hlsjs: +7.443 (p 3.7e-43)
* secondary, significantly worse: switches vs festive: +6.170 (p 1.1e-45)
* secondary, significantly worse: switches vs robustmpc: +3.460 (p 5.7e-30)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.145 (p 1.2e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.262 (p 7.9e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.332 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.149 (p 2.2e-31)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.630 (p 2e-29)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.516 (p 0.041)
* secondary, significantly worse: oscillations vs hlsjs: +3.803 (p 9.6e-42)
* secondary, significantly worse: oscillations vs festive: +3.678 (p 1.1e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.789 (p 1.2e-33)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.160 (p 8.7e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.496 (p 1.9e-23)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.007 (p 0.086)
* secondary, worse mean (n.s.): switches vs bola: +0.602 (p 0.052)
* secondary, worse mean (n.s.): oscillations vs bola: +0.329 (p 0.1)

### v3pool / cz05_tr1_ev48: failed checks

* mean easy vs dashjs_throughput: tie (+0.418, p 0.066)
* per-session easy vs dashjs_throughput: won 6/11, median +0.323, p 0.15
* mean easy vs bba0: tie (+0.390, p 0.077)
* per-session easy vs bba0: won 9/11, median +0.245, p 0.085
* mean easy vs hlsjs: tie (+1.084, p 0.097)
* per-session easy vs hlsjs: won 7/11, median +0.160, p 0.24
* scenario ireland_5g:static per-session vs dashjs_throughput: won 16/41, median -0.717
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.239
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 12/37, median -0.803
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario norway_3g:car: 0.483 vs best competitor 0.588
* scenario belgium_4g:train: 6.540 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +4.803 (p 1.6e-41)
* secondary, significantly worse: switches vs bola: +1.308 (p 0.0002)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.221 (p 7.8e-10)
* secondary, significantly worse: switches vs hlsjs: +8.149 (p 8.3e-45)
* secondary, significantly worse: switches vs festive: +6.875 (p 4.6e-46)
* secondary, significantly worse: switches vs robustmpc: +4.166 (p 1.4e-35)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.208 (p 3.2e-41)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.325 (p 5.2e-45)
* secondary, significantly worse: smoothness penalty vs festive: +0.395 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.212 (p 1.8e-35)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.114 (p 3.3e-35)
* secondary, significantly worse: oscillations vs bola: +0.813 (p 0.0014)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.000 (p 0.00038)
* secondary, significantly worse: oscillations vs hlsjs: +4.287 (p 6.8e-43)
* secondary, significantly worse: oscillations vs festive: +4.163 (p 7.3e-43)
* secondary, significantly worse: oscillations vs robustmpc: +3.273 (p 1.2e-36)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.289 (p 2.1e-20)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.030 (p 5.9e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.625 (p 6.6e-33)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.019 (p 0.021)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.27)
* secondary, worse mean (n.s.): log QoE vs bola: -0.020 (p 0.11)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.004 (p 0.31)

### v3pool / cx1_tr1: failed checks

* per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* mean easy vs bba0: tie (+0.583, p 0.063)
* per-session easy vs bba0: won 9/11, median +0.265, p 0.084
* mean easy vs hlsjs: tie (+1.277, p 0.072)
* per-session easy vs hlsjs: won 7/11, median +0.444, p 0.11
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 10.995 vs best competitor 11.309
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.657 (p 1.1e-36)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.076 (p 0.00059)
* secondary, significantly worse: switches vs hlsjs: +7.003 (p 1.2e-43)
* secondary, significantly worse: switches vs festive: +5.730 (p 7.1e-45)
* secondary, significantly worse: switches vs robustmpc: +3.021 (p 1.9e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.154 (p 7.4e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.271 (p 1.8e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.341 (p 4.2e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.157 (p 1.4e-30)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.235 (p 9.4e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.408 (p 1.9e-41)
* secondary, significantly worse: oscillations vs festive: +3.284 (p 2.4e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.394 (p 6.7e-31)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.163 (p 2.6e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.499 (p 1.6e-24)
* secondary, worse mean (n.s.): switches vs bola: +0.163 (p 0.39)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.121 (p 0.25)

### v3pool / cx1_tr1_ev48: failed checks

* per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* mean easy vs bba0: tie (+0.545, p 0.066)
* per-session easy vs bba0: won 9/11, median +0.245, p 0.084
* mean easy vs hlsjs: tie (+1.240, p 0.076)
* per-session easy vs hlsjs: won 7/11, median +0.444, p 0.12
* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.377
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.574 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +4.363 (p 4.8e-39)
* secondary, significantly worse: switches vs bola: +0.869 (p 0.011)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.782 (p 7.5e-07)
* secondary, significantly worse: switches vs hlsjs: +7.709 (p 7.7e-44)
* secondary, significantly worse: switches vs festive: +6.436 (p 9.4e-46)
* secondary, significantly worse: switches vs robustmpc: +3.727 (p 3.4e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.166 (p 6.8e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.283 (p 1.8e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.353 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.170 (p 1.1e-33)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.785 (p 4.7e-32)
* secondary, significantly worse: oscillations vs bola: +0.484 (p 0.032)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.671 (p 0.01)
* secondary, significantly worse: oscillations vs hlsjs: +3.958 (p 1.5e-41)
* secondary, significantly worse: oscillations vs festive: +3.834 (p 1.7e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.945 (p 1.6e-34)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.210 (p 1.2e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.546 (p 1.6e-26)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.004 (p 0.19)
* secondary, worse mean (n.s.): log QoE vs bola: -0.005 (p 0.47)

### v3pool / cx2_tr1_ev48: failed checks

* per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* mean easy vs bba0: tie (+0.568, p 0.07)
* per-session easy vs bba0: won 9/11, median +0.245, p 0.084
* mean easy vs hlsjs: tie (+1.262, p 0.077)
* per-session easy vs hlsjs: won 7/11, median +0.444, p 0.12
* scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.068
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.128
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.049
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.969 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +4.097 (p 3.6e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.516 (p 2.5e-05)
* secondary, significantly worse: switches vs hlsjs: +7.443 (p 3.7e-43)
* secondary, significantly worse: switches vs festive: +6.170 (p 1.1e-45)
* secondary, significantly worse: switches vs robustmpc: +3.460 (p 5.7e-30)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.145 (p 1.2e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.262 (p 7.9e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.332 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.149 (p 2.2e-31)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.630 (p 2e-29)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.516 (p 0.041)
* secondary, significantly worse: oscillations vs hlsjs: +3.803 (p 9.6e-42)
* secondary, significantly worse: oscillations vs festive: +3.678 (p 1.1e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.789 (p 1.2e-33)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.160 (p 8.7e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.496 (p 1.9e-23)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.007 (p 0.086)
* secondary, worse mean (n.s.): switches vs bola: +0.602 (p 0.052)
* secondary, worse mean (n.s.): oscillations vs bola: +0.329 (p 0.1)

### v3pool / cx1_tr15_ev48: failed checks

* mean easy vs dashjs_throughput: tie (+0.538, p 0.067)
* per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.13
* mean easy vs bba0: tie (+0.510, p 0.11)
* per-session easy vs bba0: won 9/11, median +0.122, p 0.13
* mean easy vs hlsjs: tie (+1.205, p 0.091)
* per-session easy vs hlsjs: won 7/11, median +0.360, p 0.17
* per-session hard vs bola: won 41/94, median -0.059, p 0.17
* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.123
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.214
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.125
* scenario norway_3g:train per-session vs bola: won 6/19, median -0.122
* scenario norway_3g:train per-session vs festive: won 8/19, median -0.053
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.537
* scenario norway_3g:ferry per-session vs bola: won 8/21, median -0.045
* scenario norway_3g:ferry per-session vs festive: won 9/21, median -0.051
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.096
* scenario norway_3g:tram per-session vs bola: won 34/107, median -0.049
* scenario belgium_4g:bus: 13.925 vs best competitor 13.966
* scenario norway_3g:car: 0.303 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.212 vs best competitor 11.309
* scenario belgium_4g:foot: 12.411 vs best competitor 12.498
* scenario belgium_4g:train: 6.506 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.190 (p 9.4e-28)
* secondary, significantly worse: switches vs hlsjs: +6.536 (p 6.4e-42)
* secondary, significantly worse: switches vs festive: +5.263 (p 2.8e-42)
* secondary, significantly worse: switches vs robustmpc: +2.554 (p 3.4e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.102 (p 1.5e-20)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.219 (p 5.3e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.289 (p 3.9e-44)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.106 (p 4.7e-17)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.187 (p 6.7e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.360 (p 1.8e-39)
* secondary, significantly worse: oscillations vs festive: +3.235 (p 2.8e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.346 (p 3.6e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.399 (p 1.1e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.140 (p 1.8e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.735 (p 1.6e-31)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.028 (p 0.033)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.056 (p 2.5e-06)
* secondary, significantly worse: log QoE vs bola: -0.057 (p 0.00018)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.609 (p 0.059)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.073 (p 0.47)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.007 (p 0.27)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.006 (p 0.3)

### v3pool / cz1_tr1_ev16: failed checks

* per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* mean easy vs bba0: tie (+0.575, p 0.067)
* per-session easy vs bba0: won 9/11, median +0.245, p 0.084
* mean easy vs hlsjs: tie (+1.269, p 0.074)
* per-session easy vs hlsjs: won 7/11, median +0.444, p 0.12
* scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.096
* scenario norway_3g:tram per-session vs bola: won 40/107, median -0.020
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.055 vs best competitor 11.309
* scenario belgium_4g:train: 6.638 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +4.045 (p 5.6e-38)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.464 (p 2.2e-05)
* secondary, significantly worse: switches vs hlsjs: +7.391 (p 1.9e-43)
* secondary, significantly worse: switches vs festive: +6.118 (p 3.7e-45)
* secondary, significantly worse: switches vs robustmpc: +3.408 (p 7.3e-29)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.157 (p 2.2e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.274 (p 1.8e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.344 (p 2.8e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.161 (p 2.3e-31)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.502 (p 4.9e-30)
* secondary, significantly worse: oscillations vs hlsjs: +3.675 (p 3.1e-41)
* secondary, significantly worse: oscillations vs festive: +3.550 (p 3.5e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.661 (p 2.5e-32)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.178 (p 9.3e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.514 (p 4.1e-25)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.023 (p 0.28)
* secondary, worse mean (n.s.): switches vs bola: +0.550 (p 0.076)
* secondary, worse mean (n.s.): oscillations vs bola: +0.201 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.388 (p 0.061)

### v3pool / tr1_ev96: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.07
* mean easy vs bba0: tie (+0.653, p 0.061)
* mean easy vs hlsjs: tie (+1.347, p 0.068)
* per-session easy vs hlsjs: won 7/11, median +0.444, p 0.083
* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.213
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.128
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.027
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.049
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.088
* scenario norway_3g:tram per-session vs bola: won 37/107, median -0.049
* scenario norway_3g:car: 0.445 vs best competitor 0.588
* scenario belgium_4g:train: 6.993 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +4.239 (p 4.2e-37)
* secondary, significantly worse: switches vs bola: +0.744 (p 0.034)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.657 (p 1.2e-05)
* secondary, significantly worse: switches vs hlsjs: +7.585 (p 1.8e-43)
* secondary, significantly worse: switches vs festive: +6.311 (p 1e-45)
* secondary, significantly worse: switches vs robustmpc: +3.602 (p 1.5e-29)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.143 (p 6.2e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.260 (p 1.2e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.330 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.147 (p 2.8e-29)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.785 (p 1.4e-29)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.671 (p 0.014)
* secondary, significantly worse: oscillations vs hlsjs: +3.958 (p 5.4e-41)
* secondary, significantly worse: oscillations vs festive: +3.834 (p 4.5e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.945 (p 1.1e-33)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.160 (p 1.1e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.496 (p 1.6e-23)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.107 (p 0.24)
* secondary, worse mean (n.s.): oscillations vs bola: +0.484 (p 0.051)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.011 (p 0.094)
* secondary, worse mean (n.s.): log QoE vs bola: -0.012 (p 0.29)

### v3pool / cx1_tr1_ev48_rb8: failed checks

* per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* mean easy vs bba0: tie (+0.545, p 0.066)
* per-session easy vs bba0: won 9/11, median +0.245, p 0.084
* mean easy vs hlsjs: tie (+1.240, p 0.076)
* per-session easy vs hlsjs: won 7/11, median +0.444, p 0.12
* scenario ireland_5g:static per-session vs dashjs_throughput: won 18/41, median -0.377
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.027
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.622 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +4.346 (p 4.2e-39)
* secondary, significantly worse: switches vs bola: +0.851 (p 0.011)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.765 (p 8.4e-07)
* secondary, significantly worse: switches vs hlsjs: +7.692 (p 7.7e-44)
* secondary, significantly worse: switches vs festive: +6.419 (p 9.3e-46)
* secondary, significantly worse: switches vs robustmpc: +3.709 (p 3.5e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.165 (p 6.4e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.282 (p 1.8e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.352 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.169 (p 1.1e-33)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.785 (p 4.2e-32)
* secondary, significantly worse: oscillations vs bola: +0.484 (p 0.029)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.671 (p 0.009)
* secondary, significantly worse: oscillations vs hlsjs: +3.958 (p 1.5e-41)
* secondary, significantly worse: oscillations vs festive: +3.834 (p 1.7e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.945 (p 1.5e-34)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.212 (p 7.2e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.548 (p 1.3e-26)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.004 (p 0.17)
* secondary, worse mean (n.s.): log QoE vs bola: -0.006 (p 0.45)
