# v4 development run v4_d14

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
| pensieve_v12 | 10.466 | 2.989 | -0.305 | 2.048 |
| pensieve_ctrl13 | 10.612 | 2.980 | -0.419 | 2.006 |
| b_rb8 | 12.074 | 4.764 | 1.224 | 3.723 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| ff13_ft02_s0 | 12.072 | 4.786 | **1.251** | 3.746 |
| b_rb4 | 12.072 | 4.786 | 1.251 | 3.746 |
| b_rb12 | 12.073 | 4.751 | 1.223 | 3.715 |
| x_rb8 | 12.030 | 4.716 | 1.192 | 3.681 |
| x_rb12 | 12.028 | 4.696 | 1.182 | 3.665 |
| E_rb8 | 12.513 | 4.856 | 1.119 | 3.754 |
| E_rb12 | 12.500 | 4.823 | 1.141 | 3.743 |
| b_rb8_ev48 | 12.033 | 4.789 | 1.191 | 3.723 |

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
| pensieve_v12 | 14.041 | 13.962 | 10.710 | 10.907 | 0.213 | -1.244 | 3.654 | -2.003 | -5.879 | 0.187 | 10.976 | 11.490 | 8.723 | -0.961 | 14.250 | 6.621 | 5.526 | 7.019 | 1.322 | 0.505 | 0.977 | -1.729 | 2.030 | -8.279 |
| pensieve_ctrl13 | 14.100 | 13.941 | 9.908 | 10.042 | 0.274 | -1.455 | 3.708 | -2.232 | -5.967 | 0.324 | 11.464 | 10.943 | 8.808 | -0.926 | 14.268 | 6.900 | 4.470 | 7.046 | 1.510 | 0.474 | 1.266 | -0.498 | 1.687 | -8.931 |
| b_rb8 | 14.427 | 14.190 | 11.582 | 11.869 | 0.346 | -1.502 | 6.075 | -1.933 | -5.850 | 0.637 | 11.661 | 12.805 | 7.329 | -0.912 | 14.761 | 9.508 | 7.034 | 8.937 | 4.205 | 2.840 | 2.041 | 0.165 | 3.413 | -4.949 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| ff13_ft02_s0 | 14.427 | 14.190 | 11.600 | 11.925 | 0.346 | -1.502 | 6.100 | -1.933 | -5.850 | 0.637 | 11.680 | 12.811 | 7.360 | -0.912 | 14.761 | 9.504 | 7.042 | 8.996 | 4.223 | 2.890 | 2.041 | 0.382 | 3.425 | -4.902 |
| b_rb4 | 14.427 | 14.190 | 11.600 | 11.925 | 0.346 | -1.502 | 6.100 | -1.933 | -5.850 | 0.637 | 11.680 | 12.811 | 7.360 | -0.912 | 14.761 | 9.504 | 7.042 | 8.996 | 4.223 | 2.890 | 2.041 | 0.382 | 3.425 | -4.902 |
| b_rb12 | 14.427 | 14.190 | 11.556 | 11.870 | 0.344 | -1.502 | 6.066 | -1.935 | -5.850 | 0.637 | 11.326 | 12.803 | 7.276 | -0.912 | 14.761 | 9.507 | 7.023 | 8.912 | 4.193 | 2.822 | 2.040 | 0.248 | 3.413 | -4.975 |
| x_rb8 | 14.406 | 14.190 | 11.751 | 11.978 | 0.346 | -1.494 | 6.067 | -1.922 | -5.850 | 0.637 | 11.612 | 12.732 | 6.723 | -0.912 | 14.639 | 9.478 | 6.933 | 8.974 | 4.091 | 2.917 | 2.046 | 0.471 | 3.287 | -5.039 |
| x_rb12 | 14.406 | 14.190 | 11.696 | 11.972 | 0.344 | -1.495 | 6.071 | -1.924 | -5.850 | 0.637 | 11.505 | 12.725 | 6.684 | -0.912 | 14.639 | 9.475 | 6.922 | 8.954 | 4.060 | 2.902 | 2.045 | 0.450 | 3.276 | -5.068 |
| E_rb8 | 14.594 | 14.439 | 12.006 | 12.190 | 0.591 | -1.478 | 6.817 | -1.869 | -5.850 | 0.668 | 12.094 | 13.040 | 8.718 | -0.921 | 14.822 | 10.258 | 7.557 | 9.427 | 4.095 | 2.802 | 2.010 | -0.707 | 3.444 | -6.151 |
| E_rb12 | 14.594 | 14.439 | 11.996 | 12.166 | 0.590 | -1.479 | 6.781 | -1.871 | -5.850 | 0.668 | 12.061 | 12.991 | 8.652 | -0.921 | 14.822 | 10.232 | 7.575 | 9.409 | 4.038 | 2.766 | 2.006 | -0.723 | 3.600 | -6.337 |
| b_rb8_ev48 | 14.338 | 14.190 | 11.559 | 11.863 | 0.695 | -1.494 | 5.883 | -2.019 | -5.812 | 0.600 | 11.599 | 12.692 | 6.968 | -0.881 | 14.761 | 9.453 | 6.997 | 8.862 | 4.270 | 2.810 | 2.014 | 0.268 | 3.400 | -4.981 |

b_rb8: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
ff13_ft02_s0: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
b_rb4: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
b_rb12: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
x_rb8: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
x_rb12: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
E_rb8: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B, ireland_4g:train_A)
E_rb12: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B, ireland_4g:train_A)
b_rb8_ev48: above the best competitor in 20/24 scenarios (not in: norway_3g:train, norway_3g:ferry, belgium_4g:train, ireland_4g:train_B)

## b_rb8 minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.686 | [+1.531, +1.855] | 751/879 | 1.9e-74 | 1.3e-110 | BETTER |
| pooled | bola | +0.862 | [+0.742, +0.983] | 647/879 | 3.3e-40 | 3.1e-62 | BETTER |
| pooled | dashjs_dynamic | +2.166 | [+2.027, +2.316] | 815/879 | 2.9e-128 | 4.1e-129 | BETTER |
| pooled | bba0 | +9.218 | [+8.321, +10.144] | 731/879 | 9.2e-72 | 1.1e-99 | BETTER |
| pooled | hlsjs | +3.904 | [+3.385, +4.451] | 716/879 | 1.7e-41 | 1.3e-93 | BETTER |
| pooled | festive | +4.712 | [+4.343, +5.068] | 767/879 | 7.3e-107 | 6.2e-112 | BETTER |
| pooled | robustmpc | +0.839 | [+0.717, +0.957] | 729/879 | 7.3e-39 | 7.9e-81 | BETTER |
| pooled | pensieve_v12 | +1.674 | [+1.404, +1.968] | 680/879 | 7.3e-29 | 5.4e-55 | BETTER |
| pooled | pensieve_ctrl13 | +1.717 | [+1.428, +2.019] | 690/879 | 5.5e-28 | 4.8e-54 | BETTER |
| easy | dashjs_throughput | +1.150 | [+0.863, +1.440] | 32/37 | 2.9e-09 | 7.8e-09 | BETTER |
| easy | bola | +2.054 | [+1.641, +2.498] | 37/37 | 3.9e-11 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.535 | [+2.066, +3.008] | 36/37 | 1.8e-12 | 5.6e-11 | BETTER |
| easy | bba0 | +0.571 | [+0.229, +0.923] | 29/37 | 0.003 | 0.0043 | BETTER |
| easy | hlsjs | +2.259 | [+1.419, +3.175] | 27/37 | 2.1e-05 | 4e-05 | BETTER |
| easy | festive | +11.836 | [+10.777, +12.837] | 37/37 | 3.3e-22 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.555 | [+1.243, +1.870] | 36/37 | 1.5e-11 | 9e-11 | BETTER |
| easy | pensieve_v12 | +1.608 | [+0.756, +2.603] | 32/37 | 0.0021 | 4.6e-05 | BETTER |
| easy | pensieve_ctrl13 | +1.462 | [+0.633, +2.400] | 30/37 | 0.003 | 0.00049 | BETTER |
| medium | dashjs_throughput | +1.675 | [+1.471, +1.911] | 432/507 | 2.7e-41 | 1.9e-62 | BETTER |
| medium | bola | +0.957 | [+0.816, +1.094] | 383/507 | 5.1e-35 | 4.9e-41 | BETTER |
| medium | dashjs_dynamic | +2.274 | [+2.096, +2.462] | 475/507 | 3.3e-85 | 1.1e-76 | BETTER |
| medium | bba0 | +9.547 | [+8.351, +10.799] | 418/507 | 5.1e-43 | 2.4e-57 | BETTER |
| medium | hlsjs | +3.943 | [+3.307, +4.625] | 402/507 | 5.5e-28 | 3.6e-51 | BETTER |
| medium | festive | +5.334 | [+4.855, +5.818] | 441/507 | 3e-74 | 1e-66 | BETTER |
| medium | robustmpc | +0.834 | [+0.685, +0.970] | 421/507 | 2.7e-27 | 1.2e-46 | BETTER |
| medium | pensieve_v12 | +1.775 | [+1.384, +2.204] | 370/507 | 2.8e-16 | 8.8e-26 | BETTER |
| medium | pensieve_ctrl13 | +1.784 | [+1.377, +2.221] | 374/507 | 1.2e-15 | 1.5e-23 | BETTER |
| hard | dashjs_throughput | +1.763 | [+1.506, +2.038] | 287/335 | 2.7e-31 | 6.6e-45 | BETTER |
| hard | bola | +0.587 | [+0.368, +0.810] | 227/335 | 4.7e-07 | 4.9e-16 | BETTER |
| hard | dashjs_dynamic | +1.962 | [+1.709, +2.229] | 304/335 | 3e-38 | 1.6e-48 | BETTER |
| hard | bba0 | +9.675 | [+8.226, +11.186] | 284/335 | 2.5e-30 | 1.4e-42 | BETTER |
| hard | hlsjs | +4.028 | [+3.118, +5.103] | 287/335 | 1.7e-14 | 4.1e-41 | BETTER |
| hard | festive | +2.983 | [+2.487, +3.489] | 289/335 | 8.2e-26 | 1.6e-40 | BETTER |
| hard | robustmpc | +0.768 | [+0.550, +0.992] | 272/335 | 9.4e-11 | 3.5e-30 | BETTER |
| hard | pensieve_v12 | +1.530 | [+1.146, +1.942] | 278/335 | 4.6e-13 | 3.4e-28 | BETTER |
| hard | pensieve_ctrl13 | +1.643 | [+1.217, +2.089] | 286/335 | 8e-13 | 6.5e-31 | BETTER |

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
| pensieve_v12 | 2.048 | 0.509 | -4.393 | -15.557 |
| pensieve_ctrl13 | 2.006 | 0.672 | -5.058 | -16.088 |
| b_rb8 | 3.723 | 2.475 | -1.687 | -10.604 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| ff13_ft02_s0 | 3.746 | 2.533 | -1.687 | -10.574 |
| b_rb4 | 3.746 | 2.533 | -1.687 | -10.574 |
| b_rb12 | 3.715 | 2.527 | -1.686 | -10.612 |
| x_rb8 | 3.681 | 2.527 | -1.692 | -11.089 |
| x_rb12 | 3.665 | 2.462 | -1.712 | -11.104 |
| E_rb8 | 3.754 | 2.486 | -1.978 | -12.193 |
| E_rb12 | 3.743 | 2.456 | -1.988 | -12.036 |
| b_rb8_ev48 | 3.723 | 2.480 | -1.646 | -10.411 |

b_rb8 CVaR10 minus each competitor's: dashjs_throughput +4.400, bola +0.355, dashjs_dynamic +3.702, bba0 +37.463, hlsjs +13.785, festive +1.640, robustmpc -0.225, pensieve_v12 +4.953, pensieve_ctrl13 +5.484

## Every benchmark metric, pooled (mean per session; last columns: b_rb8 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | b_rb8 | E | ff13_ft02_s0 | b_rb4 | b_rb12 | x_rb8 | x_rb12 | E_rb8 | E_rb12 | b_rb8_ev48 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.723 | 3.785 | 3.746 | 3.746 | 3.715 | 3.681 | 3.665 | 3.754 | 3.743 | 3.723 | +0.839 | 3.2e-81 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 5.065 | 5.497 | 5.084 | 5.084 | 5.057 | 5.048 | 5.038 | 5.431 | 5.411 | 5.016 | +0.776 | 1.1e-99 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -0.178 | -1.189 | -0.142 | -0.142 | -0.186 | -0.292 | -0.322 | -1.119 | -1.104 | -0.035 | +1.021 | 8.9e-58 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.051 | 2.073 | 2.071 | 2.071 | 2.044 | 2.052 | 2.043 | 2.011 | 1.996 | 2.030 | +0.102 | 1e-38 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.536 | 8.862 | 8.573 | 8.573 | 8.521 | 8.550 | 8.530 | 8.700 | 8.667 | 8.500 | +0.773 | 1.6e-81 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.900 | 2.916 | 2.904 | 2.904 | 2.897 | 2.907 | 2.903 | 2.898 | 2.891 | 2.900 | +0.127 | 7.4e-66 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.144 | 6.741 | 6.157 | 6.157 | 6.134 | 6.135 | 6.126 | 6.685 | 6.658 | 6.088 | +0.977 | 2.8e-133 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.575 | 0.641 | 0.576 | 0.576 | 0.574 | 0.576 | 0.575 | 0.636 | 0.633 | 0.563 | +0.098 | 1.2e-133 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 55.5% | 58.6% | 55.6% | 55.6% | 55.4% | 55.7% | 55.6% | 57.9% | 57.6% | 55.2% | +0.053 | 2e-48 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 3.952 | 5.499 | 3.933 | 3.933 | 3.952 | 4.056 | 4.077 | 5.353 | 5.315 | 3.745 | +0.416 | 0.0022 | worse |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.636 | 0.999 | 0.642 | 0.642 | 0.633 | 0.629 | 0.630 | 0.944 | 0.932 | 0.586 | +0.036 | 0.12 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 31.4% | 46.8% | 31.4% | 31.4% | 31.4% | 30.1% | 30.1% | 46.8% | 46.8% | 28.7% | +0.026 | 0.074 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.015 | 0.021 | 0.014 | 0.014 | 0.015 | 0.015 | 0.015 | 0.020 | 0.020 | 0.014 | +0.002 | 0.0022 | worse |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 6.9e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.706 | 10.453 | 10.669 | 10.669 | 10.561 | 10.653 | 10.534 | 10.672 | 10.319 | 11.284 | +3.532 | 6.7e-80 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.586 | 0.615 | 0.582 | 0.582 | 0.584 | 0.584 | 0.584 | 0.638 | 0.634 | 0.597 | +0.223 | 6.1e-99 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.144 | 6.741 | 6.157 | 6.157 | 6.134 | 6.135 | 6.126 | 6.685 | 6.658 | 6.088 | +0.977 | 2.8e-133 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.836 | 2.341 | 1.830 | 1.830 | 1.836 | 1.870 | 1.877 | 2.293 | 2.281 | 1.768 | -0.086 | 3.5e-27 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.586 | 0.615 | 0.582 | 0.582 | 0.584 | 0.584 | 0.584 | 0.638 | 0.634 | 0.597 | +0.223 | 6.1e-99 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.157 | 3.251 | 3.163 | 3.163 | 3.151 | 3.162 | 3.157 | 3.213 | 3.200 | 3.148 | +0.154 | 3e-77 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.339 | 4.197 | 4.338 | 4.338 | 4.340 | 4.344 | 4.343 | 4.211 | 4.214 | 4.359 | -0.012 | 3.6e-12 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.194 | 0.305 | 0.196 | 0.196 | 0.193 | 0.192 | 0.193 | 0.289 | 0.285 | 0.179 | +0.011 | 0.086 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.533 | 4.324 | 3.521 | 3.521 | 3.539 | 3.542 | 3.560 | 4.288 | 4.317 | 3.413 | -0.197 | 6.8e-34 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.084 | 3.533 | 3.138 | 3.138 | 2.970 | 3.040 | 2.939 | 3.281 | 3.029 | 3.005 | +0.781 | 4.5e-14 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 13.7% | 13.0% | 13.0% | 13.0% | 14.2% | 13.6% | 14.1% | 14.8% | 15.8% | 14.4% | +0.018 | 5.9e-25 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.757 | 1.849 | 1.717 | 1.717 | 1.771 | 1.737 | 1.752 | 1.995 | 2.046 | 1.699 | +0.366 | 6.2e-79 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.962 | 3.785 | 3.944 | 3.944 | 3.900 | 3.848 | 3.805 | 3.871 | 3.783 | 4.333 | +2.801 | 3e-99 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 150.684 | 165.317 | 150.997 | 150.997 | 150.429 | 150.449 | 150.246 | 163.945 | 163.275 | 149.300 | +23.958 | 2.9e-133 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.353 | 10.756 | 11.336 | 11.336 | 11.357 | 11.352 | 11.354 | 10.825 | 10.842 | 11.462 | -0.417 | 2.2e-102 | worse |
| decision time ms | 0.020 | 0.024 | 0.026 | 0.019 | 0.021 | 0.025 | 2.067 | 0.532 | 0.528 | 23.474 | 24.024 | 23.990 | 24.003 | 23.325 | 23.579 | 23.335 | 23.209 | 22.896 | 23.520 | +21.407 | 5.6e-144 | worse |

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
| pensieve_v12 | 3.905 / 0.260 / 5.01 | 0.768 / 0.190 / 1.93 | 4.117 / 0.289 / 7.72 | 1.776 / 0.392 / 9.95 |
| pensieve_ctrl13 | 3.786 / 0.315 / 5.53 | 0.779 / 0.198 / 2.08 | 3.691 / 0.333 / 8.08 | 1.791 / 0.449 / 11.16 |
| E | 5.072 / 0.370 / 3.54 | 0.924 / 0.278 / 1.68 | 5.331 / 0.344 / 5.45 | 4.001 / 0.539 / 6.56 |
| ff13_ft02_s0 | 4.658 / 0.288 / 3.41 | 0.862 / 0.278 / 1.50 | 5.071 / 0.300 / 5.25 | 4.047 / 0.327 / 4.32 |
| b_rb4 | 4.658 / 0.288 / 3.41 | 0.862 / 0.278 / 1.50 | 5.071 / 0.300 / 5.25 | 4.047 / 0.327 / 4.32 |
| b_rb8 | 4.653 / 0.288 / 3.41 | 0.860 / 0.278 / 1.50 | 5.038 / 0.300 / 5.31 | 4.018 / 0.327 / 4.33 |
| b_rb12 | 4.649 / 0.288 / 3.41 | 0.846 / 0.278 / 1.52 | 5.036 / 0.300 / 5.31 | 4.010 / 0.327 / 4.33 |
| x_rb8 | 4.655 / 0.288 / 3.42 | 0.824 / 0.278 / 1.50 | 5.097 / 0.278 / 4.95 | 3.954 / 0.312 / 4.54 |
| x_rb12 | 4.653 / 0.288 / 3.42 | 0.818 / 0.278 / 1.51 | 5.093 / 0.278 / 4.95 | 3.934 / 0.312 / 4.57 |
| E_rb8 | 5.040 / 0.370 / 3.54 | 0.949 / 0.278 / 1.54 | 5.280 / 0.344 / 5.55 | 3.961 / 0.539 / 6.36 |
| E_rb12 | 5.028 / 0.370 / 3.54 | 0.941 / 0.278 / 1.55 | 5.262 / 0.344 / 5.55 | 3.951 / 0.539 / 6.30 |
| b_rb8_ev48 | 4.600 / 0.247 / 3.22 | 0.858 / 0.222 / 1.33 | 5.021 / 0.256 / 4.87 | 4.028 / 0.310 / 4.16 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| ff13_ft02_s0 | 3.746 | 12.072 | 4.786 | 1.251 | 21/24 | 4 | 27 | 4 |
| b_rb4 | 3.746 | 12.072 | 4.786 | 1.251 | 21/24 | 4 | 27 | 4 |
| b_rb8 | 3.723 | 12.074 | 4.764 | 1.224 | 21/24 | 4 | 27 | 4 |
| b_rb12 | 3.715 | 12.073 | 4.751 | 1.223 | 20/24 | 5 | 26 | 5 |
| x_rb8 | 3.681 | 12.030 | 4.716 | 1.192 | 21/24 | 4 | 25 | 6 |
| x_rb12 | 3.665 | 12.028 | 4.696 | 1.182 | 21/24 | 4 | 24 | 7 |
| E_rb8 | 3.754 | 12.513 | 4.856 | 1.119 | 20/24 | 5 | 39 | 1 |
| E_rb12 | 3.743 | 12.500 | 4.823 | 1.141 | 20/24 | 5 | 39 | 3 |
| b_rb8_ev48 | 3.723 | 12.033 | 4.789 | 1.191 | 20/24 | 9 | 24 | 4 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ff13_ft02_s0 | b_rb4 | b_rb8 | b_rb12 | x_rb8 | x_rb12 | E_rb8 | E_rb12 | b_rb8_ev48 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 3.933 | 3.933 | 3.952 | 3.952 | 4.056 | 4.077 | 5.353 | 5.315 | 3.745 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.642 | 0.642 | 0.636 | 0.633 | 0.629 | 0.630 | 0.944 | 0.932 | 0.586 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.314 | 0.314 | 0.314 | 0.314 | 0.301 | 0.301 | 0.468 | 0.468 | 0.287 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 3.521 | 3.521 | 3.533 | 3.539 | 3.542 | 3.560 | 4.288 | 4.317 | 3.413 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.669 | 10.669 | 10.706 | 10.561 | 10.653 | 10.534 | 10.672 | 10.319 | 11.284 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.582 | 0.582 | 0.586 | 0.584 | 0.584 | 0.584 | 0.638 | 0.634 | 0.597 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.944 | 3.944 | 3.962 | 3.900 | 3.848 | 3.805 | 3.871 | 3.783 | 4.333 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.157 | 6.157 | 6.144 | 6.134 | 6.135 | 6.126 | 6.685 | 6.658 | 6.088 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.904 | 2.904 | 2.900 | 2.897 | 2.907 | 2.903 | 2.898 | 2.891 | 2.900 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.142 | -0.142 | -0.178 | -0.186 | -0.292 | -0.322 | -1.119 | -1.104 | -0.035 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.071 | 2.071 | 2.051 | 2.044 | 2.052 | 2.043 | 2.011 | 1.996 | 2.030 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.164 | 3.164 | 3.137 | 3.131 | 3.096 | 3.081 | 3.116 | 3.109 | 3.125 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 2.001 | 2.001 | 1.966 | 1.964 | 1.927 | 1.912 | 1.841 | 1.841 | 1.931 |

### all / E: failed checks

* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:train: 8.762 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.795 (p 5.2e-29)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.279 (p 7.2e-05)
* secondary, significantly worse: rebuffer s vs festive: +1.691 (p 5.2e-19)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.962 (p 1.3e-31)
* secondary, significantly worse: stall events vs bola: +0.333 (p 1.1e-23)
* secondary, significantly worse: stall events vs festive: +0.259 (p 1.2e-13)
* secondary, significantly worse: stall events vs robustmpc: +0.399 (p 2.5e-30)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.056 (p 0.00016)
* secondary, significantly worse: sessions with a stall vs bola: +0.188 (p 3.1e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.148 (p 1.3e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.083 (p 2.3e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.242 (p 1e-36)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.180 (p 7.5e-24)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.126 (p 1.1e-13)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.077 (p 1.6e-06)
* secondary, significantly worse: longest stall s vs bola: +1.219 (p 7.2e-27)
* secondary, significantly worse: longest stall s vs festive: +1.387 (p 4e-20)
* secondary, significantly worse: longest stall s vs robustmpc: +0.593 (p 0.00062)
* secondary, significantly worse: switches vs dashjs_throughput: +3.587 (p 9.2e-90)
* secondary, significantly worse: switches vs hlsjs: +8.203 (p 1.3e-129)
* secondary, significantly worse: switches vs festive: +7.027 (p 2.7e-137)
* secondary, significantly worse: switches vs robustmpc: +3.279 (p 9.1e-67)
* secondary, significantly worse: switches vs pensieve_v12: +1.922 (p 1e-29)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.663 (p 1.1e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.242 (p 1.1e-100)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.477 (p 3.6e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.565 (p 3.8e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.253 (p 6.1e-92)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.235 (p 1.2e-82)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.220 (p 2.5e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.224 (p 7.6e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.673 (p 2e-120)
* secondary, significantly worse: oscillations vs festive: +3.585 (p 2.7e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.623 (p 2.3e-95)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.510 (p 3.3e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.258 (p 4.4e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.020 (p 0.0078)
* secondary, significantly worse: QoE mu 50 vs bola: -0.321 (p 8.7e-12)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.164 (p 0.11)

### all / ff13_ft02_s0: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:train: 7.360 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.382 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.230 (p 0.016)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.397 (p 0.0022)
* secondary, significantly worse: sessions with a stall vs bola: +0.034 (p 0.0071)
* secondary, significantly worse: sessions with a stall vs festive: +0.089 (p 5.3e-09)
* secondary, significantly worse: longest stall s vs bola: +0.416 (p 1.2e-05)
* secondary, significantly worse: longest stall s vs festive: +0.585 (p 0.00013)
* secondary, significantly worse: switches vs dashjs_throughput: +3.803 (p 2.4e-106)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.380 (p 0.017)
* secondary, significantly worse: switches vs hlsjs: +8.419 (p 6.8e-133)
* secondary, significantly worse: switches vs festive: +7.243 (p 6.1e-139)
* secondary, significantly worse: switches vs robustmpc: +3.495 (p 6.8e-79)
* secondary, significantly worse: switches vs pensieve_v12: +2.138 (p 1.1e-40)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.879 (p 1.9e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.208 (p 9.5e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.444 (p 8.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.532 (p 5.1e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.219 (p 6.1e-97)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.201 (p 9.7e-80)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.187 (p 1.3e-64)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.383 (p 9.2e-84)
* secondary, significantly worse: oscillations vs hlsjs: +3.833 (p 3.1e-123)
* secondary, significantly worse: oscillations vs festive: +3.744 (p 4.8e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.783 (p 5.7e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.669 (p 3.6e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.418 (p 1.2e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.144 (p 8.3e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.604 (p 3.1e-44)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.126 (p 0.1)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.042 (p 0.074)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.026 (p 0.074)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.32)

### all / b_rb4: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:train: 7.360 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.382 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.230 (p 0.016)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.397 (p 0.0022)
* secondary, significantly worse: sessions with a stall vs bola: +0.034 (p 0.0071)
* secondary, significantly worse: sessions with a stall vs festive: +0.089 (p 5.3e-09)
* secondary, significantly worse: longest stall s vs bola: +0.416 (p 1.2e-05)
* secondary, significantly worse: longest stall s vs festive: +0.585 (p 0.00013)
* secondary, significantly worse: switches vs dashjs_throughput: +3.803 (p 2.4e-106)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.380 (p 0.017)
* secondary, significantly worse: switches vs hlsjs: +8.419 (p 6.8e-133)
* secondary, significantly worse: switches vs festive: +7.243 (p 6.1e-139)
* secondary, significantly worse: switches vs robustmpc: +3.495 (p 6.8e-79)
* secondary, significantly worse: switches vs pensieve_v12: +2.138 (p 1.1e-40)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.879 (p 1.9e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.208 (p 9.5e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.444 (p 8.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.532 (p 5.1e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.219 (p 6.1e-97)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.201 (p 9.7e-80)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.187 (p 1.3e-64)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.383 (p 9.2e-84)
* secondary, significantly worse: oscillations vs hlsjs: +3.833 (p 3.1e-123)
* secondary, significantly worse: oscillations vs festive: +3.744 (p 4.8e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.783 (p 5.7e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.669 (p 3.6e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.418 (p 1.2e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.144 (p 8.3e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.604 (p 3.1e-44)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.126 (p 0.1)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.042 (p 0.074)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.026 (p 0.074)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.32)

### all / b_rb8: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:train: 7.329 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.165 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.249 (p 0.013)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.416 (p 0.0022)
* secondary, significantly worse: sessions with a stall vs bola: +0.034 (p 0.0071)
* secondary, significantly worse: sessions with a stall vs festive: +0.089 (p 5.4e-09)
* secondary, significantly worse: longest stall s vs bola: +0.428 (p 8.3e-06)
* secondary, significantly worse: longest stall s vs festive: +0.597 (p 0.00013)
* secondary, significantly worse: switches vs dashjs_throughput: +3.841 (p 4.2e-107)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.418 (p 0.0098)
* secondary, significantly worse: switches vs hlsjs: +8.456 (p 9.2e-133)
* secondary, significantly worse: switches vs festive: +7.281 (p 6e-139)
* secondary, significantly worse: switches vs robustmpc: +3.532 (p 8.5e-80)
* secondary, significantly worse: switches vs pensieve_v12: +2.175 (p 1.8e-41)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.917 (p 6e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.212 (p 4.3e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.448 (p 8.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.536 (p 5.1e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.223 (p 7.6e-99)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.205 (p 1.6e-80)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.191 (p 2.4e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.402 (p 3.1e-84)
* secondary, significantly worse: oscillations vs hlsjs: +3.851 (p 1.5e-123)
* secondary, significantly worse: oscillations vs festive: +3.762 (p 2.3e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.801 (p 3.2e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.687 (p 1.5e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.436 (p 4.7e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.157 (p 1.4e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.617 (p 1.2e-45)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.145 (p 0.098)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.036 (p 0.13)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.026 (p 0.074)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.010 (p 0.16)

### all / b_rb12: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.326 vs best competitor 11.464
* scenario belgium_4g:train: 7.276 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.248 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.249 (p 0.016)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.416 (p 0.002)
* secondary, significantly worse: sessions with a stall vs bola: +0.034 (p 0.0071)
* secondary, significantly worse: sessions with a stall vs festive: +0.089 (p 5.4e-09)
* secondary, significantly worse: longest stall s vs bola: +0.434 (p 1.3e-05)
* secondary, significantly worse: longest stall s vs festive: +0.602 (p 0.00014)
* secondary, significantly worse: switches vs dashjs_throughput: +3.695 (p 4.4e-105)
* secondary, significantly worse: switches vs hlsjs: +8.311 (p 9.6e-133)
* secondary, significantly worse: switches vs festive: +7.135 (p 6.1e-139)
* secondary, significantly worse: switches vs robustmpc: +3.387 (p 1e-77)
* secondary, significantly worse: switches vs pensieve_v12: +2.030 (p 1.9e-38)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.771 (p 6.6e-30)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.210 (p 1e-105)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.445 (p 8.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.534 (p 5.1e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.221 (p 8e-99)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.203 (p 2.9e-80)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.189 (p 9.9e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.339 (p 3.3e-83)
* secondary, significantly worse: oscillations vs hlsjs: +3.788 (p 1.4e-123)
* secondary, significantly worse: oscillations vs festive: +3.700 (p 2.3e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.738 (p 5.8e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.625 (p 2.1e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.373 (p 4.8e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.167 (p 2.4e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.627 (p 6.2e-47)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.145 (p 0.094)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.033 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.026 (p 0.074)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.272 (p 0.056)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.014 (p 0.1)

### all / x_rb8: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:train: 6.723 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.471 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.520 (p 0.0056)
* secondary, significantly worse: sessions with a stall vs festive: +0.076 (p 2.8e-07)
* secondary, significantly worse: longest stall s vs bola: +0.437 (p 0.00022)
* secondary, significantly worse: longest stall s vs festive: +0.606 (p 0.00097)
* secondary, significantly worse: switches vs dashjs_throughput: +3.787 (p 8e-108)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.364 (p 0.019)
* secondary, significantly worse: switches vs hlsjs: +8.403 (p 2.4e-134)
* secondary, significantly worse: switches vs festive: +7.228 (p 2.7e-139)
* secondary, significantly worse: switches vs robustmpc: +3.479 (p 4.4e-82)
* secondary, significantly worse: switches vs pensieve_v12: +2.122 (p 1.6e-41)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.863 (p 5.8e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.211 (p 1.9e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.446 (p 9.9e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.535 (p 5.2e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.222 (p 2.4e-101)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.204 (p 6.3e-82)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.190 (p 3.3e-66)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.287 (p 7e-83)
* secondary, significantly worse: oscillations vs hlsjs: +3.736 (p 1.5e-124)
* secondary, significantly worse: oscillations vs festive: +3.647 (p 1.7e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.686 (p 2e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.572 (p 7.2e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.321 (p 2.6e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.166 (p 1.8e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.627 (p 1.5e-49)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.353 (p 0.077)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.249 (p 0.21)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.030 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.082)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.35)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.55)

### all / x_rb12: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.495 vs best competitor -1.244
* scenario belgium_4g:train: 6.684 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.450 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.541 (p 0.0032)
* secondary, significantly worse: sessions with a stall vs festive: +0.076 (p 2.8e-07)
* secondary, significantly worse: longest stall s vs bola: +0.455 (p 0.00021)
* secondary, significantly worse: longest stall s vs festive: +0.624 (p 0.00075)
* secondary, significantly worse: switches vs dashjs_throughput: +3.668 (p 2e-105)
* secondary, significantly worse: switches vs hlsjs: +8.283 (p 3.4e-134)
* secondary, significantly worse: switches vs festive: +7.108 (p 3e-139)
* secondary, significantly worse: switches vs robustmpc: +3.359 (p 7.3e-80)
* secondary, significantly worse: switches vs pensieve_v12: +2.002 (p 8.4e-39)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.744 (p 9.7e-30)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.211 (p 3e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.446 (p 1.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.535 (p 5.2e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.222 (p 2.1e-101)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.204 (p 2.9e-82)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.190 (p 3.1e-66)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.245 (p 3.5e-82)
* secondary, significantly worse: oscillations vs hlsjs: +3.694 (p 1.5e-124)
* secondary, significantly worse: oscillations vs festive: +3.605 (p 2.2e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.644 (p 6.3e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.530 (p 3.2e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.279 (p 1.4e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.175 (p 3.1e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.635 (p 3.8e-50)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.374 (p 0.061)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.270 (p 0.17)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.031 (p 0.2)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.082)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.35)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.245 (p 0.078)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.007 (p 0.33)

### all / E_rb8: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:train: 8.718 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.707 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.151 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.650 (p 1.4e-27)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.134 (p 0.00046)
* secondary, significantly worse: rebuffer s vs festive: +1.546 (p 1.8e-18)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.817 (p 5.1e-30)
* secondary, significantly worse: stall events vs bola: +0.279 (p 1.2e-20)
* secondary, significantly worse: stall events vs festive: +0.205 (p 1.9e-11)
* secondary, significantly worse: stall events vs robustmpc: +0.345 (p 1.6e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.056 (p 0.00016)
* secondary, significantly worse: sessions with a stall vs bola: +0.188 (p 3.2e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.148 (p 1.4e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.083 (p 2.4e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.242 (p 1.1e-36)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.180 (p 8e-24)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.126 (p 1.2e-13)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.077 (p 1.7e-06)
* secondary, significantly worse: longest stall s vs bola: +1.183 (p 2.9e-26)
* secondary, significantly worse: longest stall s vs festive: +1.352 (p 1.1e-19)
* secondary, significantly worse: longest stall s vs robustmpc: +0.558 (p 0.00022)
* secondary, significantly worse: switches vs dashjs_throughput: +3.807 (p 1.3e-94)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.383 (p 0.012)
* secondary, significantly worse: switches vs hlsjs: +8.422 (p 8.5e-130)
* secondary, significantly worse: switches vs festive: +7.247 (p 2.9e-137)
* secondary, significantly worse: switches vs robustmpc: +3.498 (p 2.4e-73)
* secondary, significantly worse: switches vs pensieve_v12: +2.141 (p 4.3e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.883 (p 7.1e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.264 (p 2.1e-104)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.500 (p 4.2e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.588 (p 3.8e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.276 (p 9.7e-97)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.257 (p 3.2e-87)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.243 (p 6.7e-73)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.311 (p 3.6e-78)
* secondary, significantly worse: oscillations vs hlsjs: +3.760 (p 3.6e-121)
* secondary, significantly worse: oscillations vs festive: +3.671 (p 6.4e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.710 (p 1.2e-97)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.596 (p 1.8e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.345 (p 1.5e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.076 (p 3.7e-05)
* secondary, significantly worse: QoE mu 50 vs bola: -0.251 (p 5.8e-12)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.013 (p 0.98)

### all / E_rb12: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.479 vs best competitor -1.244
* scenario belgium_4g:train: 8.652 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.723 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.337 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.612 (p 1.7e-26)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.095 (p 0.00028)
* secondary, significantly worse: rebuffer s vs festive: +1.508 (p 7.1e-19)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.779 (p 2.1e-30)
* secondary, significantly worse: stall events vs bola: +0.266 (p 2e-19)
* secondary, significantly worse: stall events vs festive: +0.192 (p 4.4e-11)
* secondary, significantly worse: stall events vs robustmpc: +0.332 (p 1.8e-26)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.056 (p 0.00016)
* secondary, significantly worse: sessions with a stall vs bola: +0.188 (p 3.4e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.148 (p 1.4e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.083 (p 2.3e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.242 (p 1.1e-36)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.180 (p 8e-24)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.126 (p 1.2e-13)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.077 (p 1.7e-06)
* secondary, significantly worse: longest stall s vs bola: +1.212 (p 4.7e-25)
* secondary, significantly worse: longest stall s vs festive: +1.380 (p 5.1e-20)
* secondary, significantly worse: longest stall s vs robustmpc: +0.586 (p 0.00016)
* secondary, significantly worse: switches vs dashjs_throughput: +3.453 (p 2.4e-87)
* secondary, significantly worse: switches vs hlsjs: +8.068 (p 2.1e-129)
* secondary, significantly worse: switches vs festive: +6.893 (p 2.6e-137)
* secondary, significantly worse: switches vs robustmpc: +3.144 (p 1.6e-65)
* secondary, significantly worse: switches vs pensieve_v12: +1.787 (p 5e-27)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.529 (p 4.9e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.261 (p 3e-103)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.496 (p 4.2e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.584 (p 3.9e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.272 (p 2.2e-96)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.254 (p 7.2e-87)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.239 (p 3.4e-72)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.222 (p 3.5e-75)
* secondary, significantly worse: oscillations vs hlsjs: +3.671 (p 1.6e-120)
* secondary, significantly worse: oscillations vs festive: +3.582 (p 6.3e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.621 (p 6.4e-96)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.507 (p 3.5e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.256 (p 4.9e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.104 (p 1.7e-06)
* secondary, significantly worse: QoE mu 50 vs bola: -0.236 (p 2.4e-11)
* secondary, significantly worse: log QoE vs bola: -0.005 (p 0.0049)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.030 (p 0.31)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.020 (p 0.7)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.005 (p 0.31)

### all / b_rb8_ev48: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.010
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.016
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.023
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario norway_3g:ferry: -2.019 vs best competitor -2.003
* scenario belgium_4g:train: 6.968 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.268 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.061 (p 2.8e-05)
* secondary, significantly worse: longest stall s vs bola: +0.308 (p 0.0035)
* secondary, significantly worse: longest stall s vs festive: +0.477 (p 0.0035)
* secondary, significantly worse: switches vs dashjs_throughput: +4.419 (p 3.6e-113)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.995 (p 2.5e-06)
* secondary, significantly worse: switches vs hlsjs: +9.034 (p 8.8e-134)
* secondary, significantly worse: switches vs festive: +7.859 (p 1.1e-140)
* secondary, significantly worse: switches vs robustmpc: +4.110 (p 7.7e-92)
* secondary, significantly worse: switches vs pensieve_v12: +2.753 (p 1.8e-57)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.495 (p 3.3e-48)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.224 (p 7.3e-109)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.459 (p 7.8e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.547 (p 6.8e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.235 (p 1.3e-103)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.217 (p 1.2e-85)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.202 (p 1.1e-70)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.772 (p 4.8e-91)
* secondary, significantly worse: oscillations vs hlsjs: +4.222 (p 2.3e-125)
* secondary, significantly worse: oscillations vs festive: +4.133 (p 5.1e-125)
* secondary, significantly worse: oscillations vs robustmpc: +3.172 (p 2.4e-104)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.058 (p 3.3e-23)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.807 (p 5.4e-16)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.213 (p 2.8e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.673 (p 4.5e-53)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.042 (p 0.62)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.209 (p 0.52)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.007 (p 0.63)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.011 (p 0.091)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| ff13_ft02_s0 | 4.047 | 11.122 | 5.436 | 1.422 | 9/10 | 1 | 29 | 4 |
| b_rb4 | 4.047 | 11.122 | 5.436 | 1.422 | 9/10 | 1 | 29 | 4 |
| b_rb8 | 4.018 | 11.124 | 5.409 | 1.388 | 9/10 | 1 | 30 | 3 |
| b_rb12 | 4.010 | 11.123 | 5.394 | 1.388 | 9/10 | 1 | 30 | 3 |
| x_rb8 | 3.954 | 11.066 | 5.330 | 1.342 | 9/10 | 2 | 27 | 3 |
| x_rb12 | 3.934 | 11.064 | 5.303 | 1.329 | 9/10 | 2 | 27 | 4 |
| E_rb8 | 3.961 | 11.663 | 5.462 | 1.119 | 8/10 | 3 | 39 | 5 |
| E_rb12 | 3.951 | 11.645 | 5.417 | 1.156 | 8/10 | 3 | 38 | 7 |
| b_rb8_ev48 | 4.028 | 11.086 | 5.437 | 1.376 | 9/10 | 3 | 28 | 4 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ff13_ft02_s0 | b_rb4 | b_rb8 | b_rb12 | x_rb8 | x_rb12 | E_rb8 | E_rb12 | b_rb8_ev48 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 4.316 | 4.316 | 4.335 | 4.331 | 4.542 | 4.573 | 6.362 | 6.304 | 4.155 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.634 | 0.634 | 0.632 | 0.629 | 0.620 | 0.622 | 1.061 | 1.042 | 0.588 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.327 | 0.327 | 0.327 | 0.327 | 0.312 | 0.312 | 0.539 | 0.539 | 0.310 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 3.547 | 3.547 | 3.551 | 3.557 | 3.622 | 3.649 | 4.662 | 4.705 | 3.455 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 11.231 | 11.231 | 11.278 | 11.093 | 11.149 | 10.998 | 11.346 | 10.875 | 11.612 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.690 | 0.690 | 0.695 | 0.692 | 0.688 | 0.688 | 0.773 | 0.767 | 0.700 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 4.005 | 4.005 | 4.014 | 3.934 | 3.836 | 3.792 | 3.958 | 3.846 | 4.215 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 6.642 | 6.642 | 6.624 | 6.613 | 6.621 | 6.611 | 7.307 | 7.272 | 6.581 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 3.036 | 3.036 | 3.030 | 3.027 | 3.041 | 3.037 | 3.018 | 3.010 | 3.029 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | -0.002 | -0.002 | -0.043 | -0.049 | -0.252 | -0.294 | -1.507 | -1.478 | 0.090 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.294 | 2.294 | 2.269 | 2.261 | 2.268 | 2.257 | 2.198 | 2.180 | 2.256 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.357 | 3.357 | 3.324 | 3.318 | 3.266 | 3.245 | 3.189 | 3.184 | 3.327 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 1.978 | 1.978 | 1.935 | 1.933 | 1.889 | 1.869 | 1.643 | 1.650 | 1.926 |

### irish4g / E: failed checks

* mean hard vs bola: tie (+0.261, p 0.19)
* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.671 (p 7.7e-34)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.759 (p 1.6e-08)
* secondary, significantly worse: rebuffer s vs festive: +2.574 (p 4.6e-26)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.751 (p 4.8e-36)
* secondary, significantly worse: stall events vs bola: +0.497 (p 3.5e-30)
* secondary, significantly worse: stall events vs dashjs_dynamic: +0.085 (p 0.012)
* secondary, significantly worse: stall events vs festive: +0.447 (p 9.7e-21)
* secondary, significantly worse: stall events vs robustmpc: +0.554 (p 2.7e-33)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.088 (p 2.1e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.269 (p 3e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.214 (p 2.3e-22)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.147 (p 3.9e-12)
* secondary, significantly worse: sessions with a stall vs festive: +0.344 (p 4.5e-42)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.256 (p 2.3e-28)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.147 (p 5.1e-11)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.090 (p 2.8e-05)
* secondary, significantly worse: longest stall s vs bola: +1.816 (p 1.3e-29)
* secondary, significantly worse: longest stall s vs festive: +1.971 (p 8.7e-25)
* secondary, significantly worse: switches vs dashjs_throughput: +3.525 (p 6.6e-61)
* secondary, significantly worse: switches vs hlsjs: +8.763 (p 1.1e-89)
* secondary, significantly worse: switches vs festive: +7.636 (p 7.1e-95)
* secondary, significantly worse: switches vs robustmpc: +3.378 (p 7.6e-47)
* secondary, significantly worse: switches vs pensieve_v12: +2.275 (p 3e-27)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.669 (p 3.2e-42)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.296 (p 3.6e-72)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.589 (p 1.3e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.687 (p 2.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.311 (p 1.5e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.314 (p 8.6e-71)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.328 (p 5.1e-73)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.136 (p 1e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.720 (p 3.9e-83)
* secondary, significantly worse: oscillations vs festive: +3.649 (p 3.2e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.653 (p 2.4e-66)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.773 (p 1.8e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.858 (p 4.7e-15)
* secondary, significantly worse: QoE mu 50 vs bola: -0.984 (p 0.008)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.598 (p 3.9e-07)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.090 (p 0.019)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +1.065 (p 0.58)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.85)

### irish4g / ff13_ft02_s0: failed checks

* scenario ireland_4g:train_B: 0.382 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.424 (p 0.00028)
* secondary, significantly worse: rebuffer s vs festive: +0.327 (p 0.0017)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.504 (p 0.00015)
* secondary, significantly worse: stall events vs robustmpc: +0.068 (p 0.027)
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.00028)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 3.4e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.013)
* secondary, significantly worse: longest stall s vs bola: +0.618 (p 1e-06)
* secondary, significantly worse: longest stall s vs festive: +0.773 (p 2.4e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.715 (p 2.6e-73)
* secondary, significantly worse: switches vs hlsjs: +8.953 (p 2.8e-91)
* secondary, significantly worse: switches vs festive: +7.825 (p 1.7e-94)
* secondary, significantly worse: switches vs robustmpc: +3.568 (p 3.3e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.464 (p 7.4e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.859 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.244 (p 9.2e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.537 (p 9.6e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.635 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.259 (p 3.8e-72)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.263 (p 9.1e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.277 (p 2.4e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.302 (p 3.2e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.886 (p 3.2e-85)
* secondary, significantly worse: oscillations vs festive: +3.815 (p 3.4e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.819 (p 5.4e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.939 (p 5e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.024 (p 2.6e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.186 (p 3.9e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.707 (p 4.8e-32)
* secondary, worse mean (n.s.): stall events vs bola: +0.010 (p 0.47)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.96)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.015 (p 0.058)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.004 (p 0.68)

### irish4g / b_rb4: failed checks

* scenario ireland_4g:train_B: 0.382 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.424 (p 0.00028)
* secondary, significantly worse: rebuffer s vs festive: +0.327 (p 0.0017)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.504 (p 0.00015)
* secondary, significantly worse: stall events vs robustmpc: +0.068 (p 0.027)
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.00028)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 3.4e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.013)
* secondary, significantly worse: longest stall s vs bola: +0.618 (p 1e-06)
* secondary, significantly worse: longest stall s vs festive: +0.773 (p 2.4e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.715 (p 2.6e-73)
* secondary, significantly worse: switches vs hlsjs: +8.953 (p 2.8e-91)
* secondary, significantly worse: switches vs festive: +7.825 (p 1.7e-94)
* secondary, significantly worse: switches vs robustmpc: +3.568 (p 3.3e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.464 (p 7.4e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.859 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.244 (p 9.2e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.537 (p 9.6e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.635 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.259 (p 3.8e-72)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.263 (p 9.1e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.277 (p 2.4e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.302 (p 3.2e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.886 (p 3.2e-85)
* secondary, significantly worse: oscillations vs festive: +3.815 (p 3.4e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.819 (p 5.4e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.939 (p 5e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.024 (p 2.6e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.186 (p 3.9e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.707 (p 4.8e-32)
* secondary, worse mean (n.s.): stall events vs bola: +0.010 (p 0.47)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.96)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.015 (p 0.058)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.004 (p 0.68)

### irish4g / b_rb8: failed checks

* scenario ireland_4g:train_B: 0.165 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.442 (p 0.00021)
* secondary, significantly worse: rebuffer s vs festive: +0.345 (p 0.0017)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.522 (p 0.00022)
* secondary, significantly worse: stall events vs robustmpc: +0.066 (p 0.039)
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.00028)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 3.5e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.013)
* secondary, significantly worse: longest stall s vs bola: +0.621 (p 7e-07)
* secondary, significantly worse: longest stall s vs festive: +0.777 (p 2.5e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.763 (p 4.3e-74)
* secondary, significantly worse: switches vs hlsjs: +9.000 (p 3.2e-91)
* secondary, significantly worse: switches vs festive: +7.873 (p 1.7e-94)
* secondary, significantly worse: switches vs robustmpc: +3.615 (p 7.5e-56)
* secondary, significantly worse: switches vs pensieve_v12: +2.512 (p 1.1e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.907 (p 6.9e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.249 (p 4.3e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.542 (p 1.1e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.640 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.264 (p 1.3e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.268 (p 5.2e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.282 (p 1.3e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.310 (p 1.1e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.895 (p 1.6e-85)
* secondary, significantly worse: oscillations vs festive: +3.824 (p 1.7e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.827 (p 3.8e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.947 (p 3.3e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.032 (p 1.4e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.203 (p 6.1e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.724 (p 2.2e-33)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.021 (p 0.023)
* secondary, worse mean (n.s.): stall events vs bola: +0.008 (p 0.58)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.96)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.010 (p 0.51)

### irish4g / b_rb12: failed checks

* scenario ireland_4g:train_B: 0.248 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.438 (p 0.00029)
* secondary, significantly worse: rebuffer s vs festive: +0.341 (p 0.0016)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.518 (p 0.00021)
* secondary, significantly worse: stall events vs robustmpc: +0.063 (p 0.047)
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.00029)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 3.4e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.013)
* secondary, significantly worse: longest stall s vs bola: +0.627 (p 1.9e-06)
* secondary, significantly worse: longest stall s vs festive: +0.783 (p 3.3e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.578 (p 1.9e-72)
* secondary, significantly worse: switches vs hlsjs: +8.815 (p 3.2e-91)
* secondary, significantly worse: switches vs festive: +7.688 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.431 (p 3.5e-54)
* secondary, significantly worse: switches vs pensieve_v12: +2.327 (p 5.1e-33)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.722 (p 6.7e-44)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.247 (p 6.3e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.540 (p 1.1e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.638 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.262 (p 1.2e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.266 (p 3.8e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.280 (p 1.2e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.231 (p 6.2e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.815 (p 1.7e-85)
* secondary, significantly worse: oscillations vs festive: +3.744 (p 1.7e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.747 (p 5.4e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.868 (p 4.9e-15)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.953 (p 3.5e-16)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.215 (p 1.9e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.736 (p 4.2e-34)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.025 (p 0.013)
* secondary, worse mean (n.s.): stall events vs bola: +0.005 (p 0.66)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.96)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.013 (p 0.37)

### irish4g / x_rb8: failed checks

* per-session easy vs bba0: won 19/26, median +0.362, p 0.062
* scenario ireland_4g:train_B: 0.471 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.650 (p 0.0011)
* secondary, significantly worse: rebuffer s vs festive: +0.553 (p 0.004)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.730 (p 0.00045)
* secondary, significantly worse: sessions with a stall vs bola: +0.042 (p 0.0061)
* secondary, significantly worse: sessions with a stall vs festive: +0.117 (p 2.3e-10)
* secondary, significantly worse: longest stall s vs bola: +0.692 (p 7.2e-06)
* secondary, significantly worse: longest stall s vs festive: +0.848 (p 2.4e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.634 (p 1.3e-73)
* secondary, significantly worse: switches vs hlsjs: +8.871 (p 4.6e-92)
* secondary, significantly worse: switches vs festive: +7.744 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.486 (p 9.2e-57)
* secondary, significantly worse: switches vs pensieve_v12: +2.383 (p 1.9e-34)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.778 (p 7.7e-46)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.243 (p 8.4e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.536 (p 4.6e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.633 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.257 (p 3.1e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.261 (p 1.7e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.275 (p 5.3e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.132 (p 1.5e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.717 (p 6.1e-86)
* secondary, significantly worse: oscillations vs festive: +3.646 (p 4.9e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.649 (p 9.4e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.769 (p 1.5e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.854 (p 3.4e-14)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.206 (p 1.8e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.727 (p 5.3e-35)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.054 (p 0.086)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.029 (p 0.1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.010 (p 0.19)

### irish4g / x_rb12: failed checks

* per-session easy vs bba0: won 19/26, median +0.362, p 0.062
* scenario ireland_4g:train_B: 0.450 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.681 (p 0.00074)
* secondary, significantly worse: rebuffer s vs festive: +0.583 (p 0.0025)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.761 (p 0.00021)
* secondary, significantly worse: sessions with a stall vs bola: +0.042 (p 0.0061)
* secondary, significantly worse: sessions with a stall vs festive: +0.117 (p 2.3e-10)
* secondary, significantly worse: longest stall s vs bola: +0.719 (p 7.5e-06)
* secondary, significantly worse: longest stall s vs festive: +0.875 (p 1.9e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.483 (p 2.6e-71)
* secondary, significantly worse: switches vs hlsjs: +8.720 (p 4.6e-92)
* secondary, significantly worse: switches vs festive: +7.593 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.336 (p 8.3e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.232 (p 5.1e-32)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.627 (p 1.4e-42)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.243 (p 1e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.536 (p 4.6e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.633 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.258 (p 2.8e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.261 (p 6.6e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.275 (p 2.8e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.088 (p 4e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.673 (p 6.9e-86)
* secondary, significantly worse: oscillations vs festive: +3.602 (p 7e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.605 (p 2.1e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.725 (p 7.1e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.810 (p 2.9e-13)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.216 (p 4.7e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.738 (p 1.9e-35)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.056 (p 0.075)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.029 (p 0.1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.014 (p 0.09)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.003 (p 0.89)

### irish4g / E_rb8: failed checks

* mean hard vs bola: tie (+0.261, p 0.18)
* scenario ireland_4g:train_B: -0.707 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.151 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.469 (p 9.8e-33)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.557 (p 2.3e-07)
* secondary, significantly worse: rebuffer s vs festive: +2.372 (p 1.3e-25)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.549 (p 5.4e-34)
* secondary, significantly worse: stall events vs bola: +0.437 (p 3.6e-29)
* secondary, significantly worse: stall events vs festive: +0.388 (p 1.4e-19)
* secondary, significantly worse: stall events vs robustmpc: +0.495 (p 6e-32)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.088 (p 2.1e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.269 (p 3e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.214 (p 2.4e-22)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.147 (p 4.1e-12)
* secondary, significantly worse: sessions with a stall vs festive: +0.344 (p 4.7e-42)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.256 (p 2.4e-28)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.147 (p 5.4e-11)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.090 (p 2.9e-05)
* secondary, significantly worse: longest stall s vs bola: +1.733 (p 1.6e-28)
* secondary, significantly worse: longest stall s vs festive: +1.889 (p 6.2e-24)
* secondary, significantly worse: switches vs dashjs_throughput: +3.831 (p 8e-66)
* secondary, significantly worse: switches vs hlsjs: +9.068 (p 1.2e-89)
* secondary, significantly worse: switches vs festive: +7.941 (p 6.5e-95)
* secondary, significantly worse: switches vs robustmpc: +3.683 (p 9.2e-53)
* secondary, significantly worse: switches vs pensieve_v12: +2.580 (p 8.3e-33)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.975 (p 4.4e-49)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.327 (p 6.1e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.620 (p 1.4e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.718 (p 2.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.342 (p 7.2e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.346 (p 4e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.360 (p 2.1e-75)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.254 (p 3.1e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.839 (p 9.4e-84)
* secondary, significantly worse: oscillations vs festive: +3.768 (p 9.5e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.771 (p 1.3e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.892 (p 3.8e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.976 (p 4e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.042 (p 0.033)
* secondary, significantly worse: QoE mu 50 vs bola: -0.884 (p 0.006)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.498 (p 1e-07)
* secondary, significantly worse: log QoE vs bola: -0.015 (p 0.015)
* secondary, worse mean (n.s.): stall events vs dashjs_dynamic: +0.025 (p 0.14)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +0.982 (p 0.93)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.034 (p 0.17)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.022 (p 0.38)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.224 (p 0.43)

### irish4g / E_rb12: failed checks

* mean hard vs bola: tie (+0.298, p 0.16)
* scenario ireland_4g:train_B: -0.723 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.337 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.412 (p 3.6e-31)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.500 (p 1.2e-07)
* secondary, significantly worse: rebuffer s vs festive: +2.314 (p 3.1e-26)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.492 (p 1.7e-34)
* secondary, significantly worse: stall events vs bola: +0.419 (p 9.7e-28)
* secondary, significantly worse: stall events vs festive: +0.369 (p 3e-19)
* secondary, significantly worse: stall events vs robustmpc: +0.476 (p 6.5e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.088 (p 2.2e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.269 (p 3.2e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.214 (p 2.4e-22)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.147 (p 4.1e-12)
* secondary, significantly worse: sessions with a stall vs festive: +0.344 (p 4.9e-42)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.256 (p 2.5e-28)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.147 (p 5.3e-11)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.090 (p 2.9e-05)
* secondary, significantly worse: longest stall s vs bola: +1.775 (p 5.4e-27)
* secondary, significantly worse: longest stall s vs festive: +1.931 (p 2.8e-24)
* secondary, significantly worse: switches vs dashjs_throughput: +3.359 (p 5.1e-59)
* secondary, significantly worse: switches vs hlsjs: +8.597 (p 1.9e-89)
* secondary, significantly worse: switches vs festive: +7.469 (p 6.8e-95)
* secondary, significantly worse: switches vs robustmpc: +3.212 (p 1.3e-45)
* secondary, significantly worse: switches vs pensieve_v12: +2.108 (p 7.5e-25)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.503 (p 9.1e-40)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.321 (p 5.4e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.615 (p 1.4e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.712 (p 2.7e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.336 (p 1.3e-72)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.340 (p 9.3e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.354 (p 6.2e-75)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.142 (p 1.8e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.727 (p 4.1e-83)
* secondary, significantly worse: oscillations vs festive: +3.656 (p 9e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.659 (p 6.2e-67)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.780 (p 1.6e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.864 (p 5.3e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.077 (p 0.0064)
* secondary, significantly worse: QoE mu 50 vs bola: -0.855 (p 0.011)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.468 (p 2.7e-07)
* secondary, worse mean (n.s.): stall events vs dashjs_dynamic: +0.007 (p 0.22)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +1.024 (p 1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.041 (p 0.075)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.030 (p 0.24)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.004 (p 0.95)
* secondary, worse mean (n.s.): log QoE vs bola: -0.034 (p 0.25)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.218 (p 0.56)

### irish4g / b_rb8_ev48: failed checks

* per-session easy vs bba0: won 18/26, median +0.301, p 0.067
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.023
* scenario ireland_4g:train_B: 0.268 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.263 (p 0.0086)
* secondary, significantly worse: rebuffer s vs festive: +0.166 (p 0.029)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.343 (p 0.042)
* secondary, significantly worse: sessions with a stall vs bola: +0.041 (p 0.0084)
* secondary, significantly worse: sessions with a stall vs festive: +0.115 (p 1.8e-10)
* secondary, significantly worse: longest stall s vs bola: +0.525 (p 0.0001)
* secondary, significantly worse: longest stall s vs festive: +0.681 (p 7.4e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +4.097 (p 1.1e-75)
* secondary, significantly worse: switches vs hlsjs: +9.334 (p 1.9e-91)
* secondary, significantly worse: switches vs festive: +8.207 (p 5e-95)
* secondary, significantly worse: switches vs robustmpc: +3.949 (p 4.9e-60)
* secondary, significantly worse: switches vs pensieve_v12: +2.846 (p 4.1e-40)
* secondary, significantly worse: switches vs pensieve_ctrl13: +3.241 (p 5.3e-53)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.255 (p 3.3e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.548 (p 8.7e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.646 (p 3.4e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.270 (p 5.3e-75)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.273 (p 3.7e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.287 (p 2.6e-70)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.512 (p 4.2e-58)
* secondary, significantly worse: oscillations vs hlsjs: +4.097 (p 4.5e-86)
* secondary, significantly worse: oscillations vs festive: +4.025 (p 5.4e-86)
* secondary, significantly worse: oscillations vs robustmpc: +3.029 (p 1.3e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.149 (p 8.7e-19)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.234 (p 3.7e-22)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.247 (p 1.5e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.768 (p 2.9e-36)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.022 (p 0.0077)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.022 (p 0.51)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.027 (p 0.12)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.261 (p 0.14)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.011 (p 0.23)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| ff13_ft02_s0 | 3.132 | 14.319 | 3.646 | 0.815 | 12/14 | 5 | 18 | 9 |
| b_rb4 | 3.132 | 14.319 | 3.646 | 0.815 | 12/14 | 5 | 18 | 9 |
| b_rb8 | 3.119 | 14.319 | 3.632 | 0.805 | 12/14 | 5 | 18 | 9 |
| b_rb12 | 3.111 | 14.319 | 3.622 | 0.801 | 11/14 | 6 | 18 | 9 |
| x_rb8 | 3.122 | 14.308 | 3.637 | 0.806 | 12/14 | 6 | 18 | 8 |
| x_rb12 | 3.118 | 14.308 | 3.630 | 0.807 | 12/14 | 6 | 18 | 8 |
| E_rb8 | 3.331 | 14.523 | 3.793 | 1.117 | 12/14 | 3 | 19 | 11 |
| E_rb12 | 3.319 | 14.523 | 3.782 | 1.102 | 12/14 | 3 | 19 | 11 |
| b_rb8_ev48 | 3.100 | 14.271 | 3.650 | 0.717 | 11/14 | 11 | 23 | 1 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ff13_ft02_s0 | b_rb4 | b_rb8 | b_rb12 | x_rb8 | x_rb12 | E_rb8 | E_rb12 | b_rb8_ev48 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 3.151 | 3.151 | 3.172 | 3.179 | 3.063 | 3.064 | 3.294 | 3.296 | 2.908 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.657 | 0.657 | 0.644 | 0.640 | 0.647 | 0.647 | 0.706 | 0.706 | 0.581 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.287 | 0.287 | 0.287 | 0.287 | 0.280 | 0.280 | 0.322 | 0.322 | 0.239 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.468 | 3.468 | 3.496 | 3.502 | 3.379 | 3.379 | 3.525 | 3.525 | 3.328 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.522 | 9.522 | 9.540 | 9.474 | 9.640 | 9.585 | 9.298 | 9.183 | 10.616 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.361 | 0.361 | 0.363 | 0.361 | 0.373 | 0.372 | 0.362 | 0.362 | 0.386 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.820 | 3.820 | 3.858 | 3.830 | 3.872 | 3.834 | 3.696 | 3.654 | 4.574 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.167 | 5.167 | 5.164 | 5.156 | 5.141 | 5.137 | 5.415 | 5.403 | 5.081 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.636 | 2.636 | 2.635 | 2.632 | 2.633 | 2.630 | 2.653 | 2.648 | 2.634 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.427 | -0.427 | -0.454 | -0.467 | -0.375 | -0.380 | -0.327 | -0.340 | -0.290 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.615 | 1.615 | 1.606 | 1.601 | 1.610 | 1.606 | 1.628 | 1.620 | 1.568 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.771 | 2.771 | 2.756 | 2.750 | 2.750 | 2.746 | 2.968 | 2.957 | 2.714 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.049 | 2.049 | 2.029 | 2.028 | 2.004 | 2.001 | 2.244 | 2.233 | 1.941 |

### v3pool / E: failed checks

* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:train: 8.762 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.083 (p 0.00078)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.052 (p 0.026)
* secondary, significantly worse: switches vs dashjs_throughput: +3.713 (p 4e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.131 (p 0.0024)
* secondary, significantly worse: switches vs hlsjs: +7.059 (p 5.5e-40)
* secondary, significantly worse: switches vs festive: +5.785 (p 1.9e-42)
* secondary, significantly worse: switches vs robustmpc: +3.076 (p 2.1e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.201 (p 4.7e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.131 (p 6.8e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.248 (p 5.6e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.318 (p 7.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.135 (p 2.1e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.072 (p 1.3e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.405 (p 2.5e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.578 (p 1.8e-38)
* secondary, significantly worse: oscillations vs festive: +3.453 (p 3e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.564 (p 2.4e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.130 (p 0.00011)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.006 (p 1)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.351 (p 0.5)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.083 (p 0.096)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.44)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.25)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.43)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.000 (p 0.58)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.196 (p 1)
* secondary, worse mean (n.s.): switches vs bola: +0.218 (p 0.31)
* secondary, worse mean (n.s.): oscillations vs bola: +0.104 (p 0.34)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.291 (p 0.15)

### v3pool / ff13_ft02_s0: failed checks

* mean easy vs hlsjs: tie (+1.444, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:train: 7.360 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.983 (p 2.5e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.401 (p 0.00022)
* secondary, significantly worse: switches vs hlsjs: +7.329 (p 9.8e-42)
* secondary, significantly worse: switches vs festive: +6.055 (p 3.3e-44)
* secondary, significantly worse: switches vs robustmpc: +3.346 (p 5e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.471 (p 6.8e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.135 (p 9.9e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.252 (p 3.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.322 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.139 (p 3e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.076 (p 6.9e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.003 (p 0.0016)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.550 (p 6.9e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.436 (p 0.049)
* secondary, significantly worse: oscillations vs hlsjs: +3.723 (p 3.6e-39)
* secondary, significantly worse: oscillations vs festive: +3.599 (p 4.7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.709 (p 2.9e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.395 (p 3.9e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.179 (p 0.9)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.048 (p 0.062)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.017 (p 0.52)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.004 (p 0.93)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.200 (p 0.86)
* secondary, worse mean (n.s.): switches vs bola: +0.488 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs bola: +0.249 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.118 (p 0.33)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.059 (p 0.89)

### v3pool / b_rb4: failed checks

* mean easy vs hlsjs: tie (+1.444, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:train: 7.360 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.983 (p 2.5e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.401 (p 0.00022)
* secondary, significantly worse: switches vs hlsjs: +7.329 (p 9.8e-42)
* secondary, significantly worse: switches vs festive: +6.055 (p 3.3e-44)
* secondary, significantly worse: switches vs robustmpc: +3.346 (p 5e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.471 (p 6.8e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.135 (p 9.9e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.252 (p 3.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.322 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.139 (p 3e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.076 (p 6.9e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.003 (p 0.0016)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.550 (p 6.9e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.436 (p 0.049)
* secondary, significantly worse: oscillations vs hlsjs: +3.723 (p 3.6e-39)
* secondary, significantly worse: oscillations vs festive: +3.599 (p 4.7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.709 (p 2.9e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.395 (p 3.9e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.179 (p 0.9)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.048 (p 0.062)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.017 (p 0.52)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.004 (p 0.93)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.200 (p 0.86)
* secondary, worse mean (n.s.): switches vs bola: +0.488 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs bola: +0.249 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.118 (p 0.33)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.059 (p 0.89)

### v3pool / b_rb8: failed checks

* mean easy vs hlsjs: tie (+1.444, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:train: 7.329 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.000 (p 2.7e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.419 (p 0.0002)
* secondary, significantly worse: switches vs hlsjs: +7.346 (p 1.3e-41)
* secondary, significantly worse: switches vs festive: +6.073 (p 3.4e-44)
* secondary, significantly worse: switches vs robustmpc: +3.363 (p 2.6e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.488 (p 5.9e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.138 (p 8.4e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.254 (p 3.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.324 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.141 (p 2.4e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.078 (p 7.2e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.005 (p 0.00097)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.588 (p 7.2e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.474 (p 0.037)
* secondary, significantly worse: oscillations vs hlsjs: +3.761 (p 3.6e-39)
* secondary, significantly worse: oscillations vs festive: +3.637 (p 4.7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.747 (p 2.3e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.398 (p 2.9e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.200 (p 0.99)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.048 (p 0.061)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.017 (p 0.52)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.032 (p 0.87)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.228 (p 0.87)
* secondary, worse mean (n.s.): switches vs bola: +0.505 (p 0.12)
* secondary, worse mean (n.s.): oscillations vs bola: +0.287 (p 0.11)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.156 (p 0.26)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.062 (p 0.96)

### v3pool / b_rb12: failed checks

* mean easy vs hlsjs: tie (+1.444, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.326 vs best competitor 11.464
* scenario belgium_4g:train: 7.276 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.934 (p 5.8e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.353 (p 0.00033)
* secondary, significantly worse: switches vs hlsjs: +7.280 (p 1.3e-41)
* secondary, significantly worse: switches vs festive: +6.007 (p 3.5e-44)
* secondary, significantly worse: switches vs robustmpc: +3.298 (p 6.7e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.422 (p 1.6e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.135 (p 9.6e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.252 (p 3.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.322 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.139 (p 2.8e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.076 (p 1.1e-16)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.003 (p 0.0016)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.561 (p 1.4e-29)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.446 (p 0.043)
* secondary, significantly worse: oscillations vs hlsjs: +3.734 (p 3.7e-39)
* secondary, significantly worse: oscillations vs festive: +3.609 (p 4.8e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.720 (p 2.7e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.406 (p 4.6e-17)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.207 (p 1)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.048 (p 0.061)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.017 (p 0.52)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.039 (p 0.74)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.234 (p 0.92)
* secondary, worse mean (n.s.): switches vs bola: +0.439 (p 0.16)
* secondary, worse mean (n.s.): oscillations vs bola: +0.260 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.128 (p 0.31)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.070 (p 0.97)

### v3pool / x_rb8: failed checks

* mean easy vs hlsjs: tie (+1.433, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:train: 6.723 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.100 (p 1.7e-35)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.519 (p 5.2e-05)
* secondary, significantly worse: switches vs hlsjs: +7.446 (p 2.3e-42)
* secondary, significantly worse: switches vs festive: +6.173 (p 1.4e-44)
* secondary, significantly worse: switches vs robustmpc: +3.464 (p 1e-26)
* secondary, significantly worse: switches vs pensieve_v12: +1.588 (p 6.6e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.147 (p 5.4e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.264 (p 4.5e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.334 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.150 (p 3.5e-29)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.088 (p 2.7e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.015 (p 0.00093)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.602 (p 1.3e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.488 (p 0.032)
* secondary, significantly worse: oscillations vs hlsjs: +3.775 (p 9.2e-40)
* secondary, significantly worse: oscillations vs festive: +3.651 (p 1.2e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.761 (p 6.5e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.421 (p 1.1e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.090 (p 0.86)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.72)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.111 (p 0.72)
* secondary, worse mean (n.s.): switches vs bola: +0.606 (p 0.072)
* secondary, worse mean (n.s.): oscillations vs bola: +0.301 (p 0.11)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.170 (p 0.23)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.085 (p 0.98)

### v3pool / x_rb12: failed checks

* mean easy vs hlsjs: tie (+1.433, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.495 vs best competitor -1.244
* scenario belgium_4g:train: 6.684 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.045 (p 2.3e-35)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.464 (p 7.3e-05)
* secondary, significantly worse: switches vs hlsjs: +7.391 (p 2.7e-42)
* secondary, significantly worse: switches vs festive: +6.118 (p 1.6e-44)
* secondary, significantly worse: switches vs robustmpc: +3.408 (p 2e-26)
* secondary, significantly worse: switches vs pensieve_v12: +1.533 (p 1.3e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.146 (p 5.8e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.263 (p 4.5e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.333 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.150 (p 3.3e-29)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.087 (p 1.9e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.014 (p 0.0011)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.564 (p 2.6e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.450 (p 0.042)
* secondary, significantly worse: oscillations vs hlsjs: +3.737 (p 9.2e-40)
* secondary, significantly worse: oscillations vs festive: +3.612 (p 1.3e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.723 (p 8.4e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.425 (p 7.1e-19)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.092 (p 0.87)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.73)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.111 (p 0.73)
* secondary, worse mean (n.s.): switches vs bola: +0.550 (p 0.093)
* secondary, worse mean (n.s.): oscillations vs bola: +0.263 (p 0.15)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.131 (p 0.26)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.089 (p 0.84)

### v3pool / E_rb8: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:train: 8.718 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.083 (p 0.00078)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.052 (p 0.025)
* secondary, significantly worse: switches vs dashjs_throughput: +3.758 (p 4.9e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.176 (p 0.0018)
* secondary, significantly worse: switches vs hlsjs: +7.104 (p 5e-40)
* secondary, significantly worse: switches vs festive: +5.830 (p 2.1e-42)
* secondary, significantly worse: switches vs robustmpc: +3.121 (p 5.5e-22)
* secondary, significantly worse: switches vs pensieve_v12: +1.246 (p 2.8e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.137 (p 2.1e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.253 (p 5.6e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.323 (p 7.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.140 (p 3.3e-25)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.077 (p 3.1e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.005 (p 0.0013)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.426 (p 3.4e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.599 (p 1.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.474 (p 2.2e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.585 (p 2.3e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.147 (p 2e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.322 (p 0.44)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.038 (p 0.27)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.44)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.62)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.43)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.061 (p 0.46)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.257 (p 0.99)
* secondary, worse mean (n.s.): switches vs bola: +0.263 (p 0.25)
* secondary, worse mean (n.s.): oscillations vs bola: +0.125 (p 0.31)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.311 (p 0.13)

### v3pool / E_rb12: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.479 vs best competitor -1.244
* scenario belgium_4g:train: 8.652 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.083 (p 0.0008)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.052 (p 0.025)
* secondary, significantly worse: switches vs dashjs_throughput: +3.644 (p 1.5e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.062 (p 0.0038)
* secondary, significantly worse: switches vs hlsjs: +6.990 (p 5.7e-40)
* secondary, significantly worse: switches vs festive: +5.716 (p 1.8e-42)
* secondary, significantly worse: switches vs robustmpc: +3.007 (p 2.3e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.131 (p 0.0001)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.136 (p 2.1e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.253 (p 5.6e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.323 (p 7.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.140 (p 3.1e-25)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.077 (p 3.6e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.004 (p 0.0018)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.384 (p 5.8e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.557 (p 1.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.433 (p 2.3e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.543 (p 2.5e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.159 (p 4.1e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.324 (p 0.43)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.038 (p 0.27)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.43)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.62)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.42)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.061 (p 0.46)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.257 (p 1)
* secondary, worse mean (n.s.): switches vs bola: +0.149 (p 0.39)
* secondary, worse mean (n.s.): oscillations vs bola: +0.083 (p 0.37)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.270 (p 0.17)

### v3pool / b_rb8_ev48: failed checks

* mean easy vs hlsjs: tie (+1.396, p 0.058)
* mean easy vs pensieve_v12: tie (+0.266, p 0.058)
* mean easy vs pensieve_ctrl13: tie (+0.243, p 0.28)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.054
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.010
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.016
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario norway_3g:ferry: -2.019 vs best competitor -2.003
* scenario belgium_4g:train: 6.968 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +5.076 (p 1e-38)
* secondary, significantly worse: switches vs bola: +1.581 (p 0.00024)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.495 (p 1.3e-08)
* secondary, significantly worse: switches vs hlsjs: +8.422 (p 1.2e-42)
* secondary, significantly worse: switches vs festive: +7.149 (p 1.1e-45)
* secondary, significantly worse: switches vs robustmpc: +4.439 (p 4.9e-33)
* secondary, significantly worse: switches vs pensieve_v12: +2.564 (p 1.5e-18)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.972 (p 0.00056)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.160 (p 7.5e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.277 (p 5.1e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.347 (p 7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.164 (p 5.4e-31)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.101 (p 2.2e-19)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.028 (p 2.9e-05)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.304 (p 7.9e-34)
* secondary, significantly worse: oscillations vs bola: +1.003 (p 0.00062)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.190 (p 0.00016)
* secondary, significantly worse: oscillations vs hlsjs: +4.478 (p 2.1e-40)
* secondary, significantly worse: oscillations vs festive: +4.353 (p 2.8e-40)
* secondary, significantly worse: oscillations vs robustmpc: +3.464 (p 1e-35)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.872 (p 4.7e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.145 (p 0.001)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.481 (p 1.3e-21)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.060 (p 0.48)
