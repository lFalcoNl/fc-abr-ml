# v4 development run v4_d13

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
| ff13_ft02 | 12.089 | 4.738 | 1.177 | 3.691 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| x_sf2_ff15_st02 | 12.037 | 4.729 | 1.170 | 3.680 |
| ff13_ft1 | 12.080 | 4.746 | 1.174 | 3.693 |
| ff15_ft02 | 12.046 | 4.718 | 1.172 | 3.675 |
| ff13_ft02_s0 | 12.072 | 4.786 | **1.251** | 3.746 |
| ff13_ft02_sf17 | 12.089 | 4.755 | 1.164 | 3.695 |
| ff13_ft02_sf25 | 12.090 | 4.733 | 1.183 | 3.690 |
| ff13_ft02_ev48 | 12.033 | 4.749 | 1.169 | 3.691 |
| ff13_ft02_cz15 | 12.087 | 4.772 | 1.223 | 3.727 |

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
| ff13_ft02 | 14.427 | 14.190 | 11.600 | 11.928 | 0.346 | -1.494 | 6.149 | -1.922 | -5.850 | 0.637 | 11.502 | 12.817 | 7.370 | -0.912 | 14.761 | 9.538 | 7.052 | 9.072 | 4.097 | 2.930 | 2.046 | -0.277 | 3.315 | -4.988 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| x_sf2_ff15_st02 | 14.406 | 14.190 | 11.769 | 12.015 | 0.346 | -1.494 | 6.119 | -1.922 | -5.850 | 0.637 | 11.400 | 12.740 | 6.754 | -0.912 | 14.639 | 9.493 | 6.933 | 9.018 | 4.101 | 2.924 | 2.046 | -0.138 | 3.298 | -5.028 |
| ff13_ft1 | 14.406 | 14.190 | 11.815 | 12.046 | 0.346 | -1.494 | 6.139 | -1.922 | -5.850 | 0.637 | 11.440 | 12.763 | 7.067 | -0.912 | 14.761 | 9.527 | 7.035 | 9.065 | 4.101 | 2.977 | 2.046 | -0.284 | 3.309 | -5.002 |
| ff15_ft02 | 14.427 | 14.190 | 11.769 | 11.884 | 0.346 | -1.494 | 6.124 | -1.922 | -5.850 | 0.637 | 11.400 | 12.767 | 6.982 | -0.912 | 14.639 | 9.504 | 7.001 | 9.014 | 4.091 | 2.877 | 2.046 | -0.138 | 3.304 | -5.016 |
| ff13_ft02_s0 | 14.427 | 14.190 | 11.600 | 11.925 | 0.346 | -1.502 | 6.100 | -1.933 | -5.850 | 0.637 | 11.680 | 12.811 | 7.360 | -0.912 | 14.761 | 9.504 | 7.042 | 8.996 | 4.223 | 2.890 | 2.041 | 0.382 | 3.425 | -4.902 |
| ff13_ft02_sf17 | 14.427 | 14.190 | 11.600 | 11.928 | 0.518 | -1.497 | 6.143 | -1.950 | -5.850 | 0.632 | 11.502 | 12.817 | 7.370 | -0.914 | 14.761 | 9.538 | 7.052 | 9.068 | 4.127 | 2.926 | 2.030 | -0.272 | 3.291 | -4.988 |
| ff13_ft02_sf25 | 14.427 | 14.196 | 11.600 | 11.931 | 0.542 | -1.478 | 6.163 | -1.864 | -5.850 | 0.676 | 11.502 | 12.817 | 7.370 | -0.911 | 14.761 | 9.538 | 7.064 | 9.081 | 4.072 | 2.977 | 2.077 | -0.257 | 3.302 | -5.020 |
| ff13_ft02_ev48 | 14.338 | 14.190 | 11.581 | 11.908 | 0.695 | -1.486 | 5.988 | -2.019 | -5.812 | 0.600 | 11.620 | 12.698 | 6.996 | -0.881 | 14.761 | 9.453 | 7.014 | 8.925 | 4.154 | 2.872 | 2.014 | 0.318 | 3.289 | -4.995 |
| ff13_ft02_cz15 | 14.427 | 14.190 | 11.681 | 11.970 | 0.355 | -1.492 | 6.247 | -1.919 | -5.850 | 0.656 | 11.502 | 12.817 | 7.519 | -0.911 | 14.761 | 9.535 | 7.127 | 9.152 | 4.126 | 2.968 | 2.074 | -0.236 | 3.354 | -4.887 |

ff13_ft02: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
x_sf2_ff15_st02: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
ff13_ft1: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
ff15_ft02: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
ff13_ft02_s0: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
ff13_ft02_sf17: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
ff13_ft02_sf25: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
ff13_ft02_ev48: above the best competitor in 20/24 scenarios (not in: norway_3g:train, norway_3g:ferry, belgium_4g:train, ireland_4g:train_B)
ff13_ft02_cz15: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)

## ff13_ft02 minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.654 | [+1.512, +1.804] | 760/879 | 6.4e-85 | 9.6e-116 | BETTER |
| pooled | bola | +0.830 | [+0.669, +0.969] | 663/879 | 7.7e-26 | 3.4e-67 | BETTER |
| pooled | dashjs_dynamic | +2.134 | [+1.964, +2.299] | 817/879 | 8.4e-103 | 2.7e-129 | BETTER |
| pooled | bba0 | +9.186 | [+8.295, +10.111] | 733/879 | 1.7e-71 | 7.7e-103 | BETTER |
| pooled | hlsjs | +3.872 | [+3.341, +4.430] | 721/879 | 1.9e-39 | 2.1e-95 | BETTER |
| pooled | festive | +4.679 | [+4.294, +5.049] | 770/879 | 2e-98 | 1.1e-111 | BETTER |
| pooled | robustmpc | +0.807 | [+0.648, +0.944] | 738/879 | 3e-24 | 1.6e-84 | BETTER |
| pooled | pensieve_v12 | +1.642 | [+1.370, +1.944] | 691/879 | 1.6e-26 | 3.8e-57 | BETTER |
| pooled | pensieve_ctrl13 | +1.684 | [+1.393, +1.990] | 694/879 | 1.6e-26 | 7e-56 | BETTER |
| easy | dashjs_throughput | +1.165 | [+0.873, +1.458] | 32/37 | 3.4e-09 | 7.8e-09 | BETTER |
| easy | bola | +2.069 | [+1.656, +2.510] | 37/37 | 3.5e-11 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.550 | [+2.072, +3.033] | 36/37 | 2.4e-12 | 5.6e-11 | BETTER |
| easy | bba0 | +0.586 | [+0.247, +0.934] | 30/37 | 0.0023 | 0.0021 | BETTER |
| easy | hlsjs | +2.274 | [+1.431, +3.187] | 27/37 | 2e-05 | 4e-05 | BETTER |
| easy | festive | +11.851 | [+10.800, +12.843] | 37/37 | 3e-22 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.570 | [+1.253, +1.889] | 36/37 | 2.2e-11 | 9e-11 | BETTER |
| easy | pensieve_v12 | +1.623 | [+0.763, +2.627] | 32/37 | 0.0021 | 4.6e-05 | BETTER |
| easy | pensieve_ctrl13 | +1.477 | [+0.638, +2.422] | 30/37 | 0.0029 | 0.00049 | BETTER |
| medium | dashjs_throughput | +1.649 | [+1.475, +1.843] | 436/507 | 8.1e-53 | 7.3e-66 | BETTER |
| medium | bola | +0.931 | [+0.699, +1.113] | 391/507 | 4.9e-17 | 4.9e-43 | BETTER |
| medium | dashjs_dynamic | +2.248 | [+2.005, +2.474] | 474/507 | 6.6e-60 | 3.9e-76 | BETTER |
| medium | bba0 | +9.522 | [+8.342, +10.764] | 419/507 | 3.7e-43 | 9.5e-60 | BETTER |
| medium | hlsjs | +3.917 | [+3.260, +4.610] | 407/507 | 2.4e-26 | 7.1e-53 | BETTER |
| medium | festive | +5.308 | [+4.788, +5.815] | 444/507 | 4.5e-68 | 1.4e-66 | BETTER |
| medium | robustmpc | +0.808 | [+0.580, +0.991] | 424/507 | 7.6e-14 | 9.8e-48 | BETTER |
| medium | pensieve_v12 | +1.749 | [+1.346, +2.181] | 375/507 | 3e-15 | 8.7e-27 | BETTER |
| medium | pensieve_ctrl13 | +1.758 | [+1.350, +2.189] | 376/507 | 2e-15 | 3.5e-24 | BETTER |
| hard | dashjs_throughput | +1.716 | [+1.454, +1.985] | 292/335 | 2.5e-30 | 7e-47 | BETTER |
| hard | bola | +0.540 | [+0.317, +0.752] | 235/335 | 2.3e-06 | 3.9e-19 | BETTER |
| hard | dashjs_dynamic | +1.915 | [+1.660, +2.169] | 307/335 | 1.9e-37 | 1.8e-49 | BETTER |
| hard | bba0 | +9.628 | [+8.181, +11.121] | 284/335 | 4.8e-30 | 2.9e-43 | BETTER |
| hard | hlsjs | +3.981 | [+3.055, +5.069] | 287/335 | 7.5e-14 | 5.7e-41 | BETTER |
| hard | festive | +2.936 | [+2.411, +3.464] | 289/335 | 3.1e-23 | 3.4e-40 | BETTER |
| hard | robustmpc | +0.720 | [+0.470, +0.935] | 278/335 | 1e-08 | 6.7e-33 | BETTER |
| hard | pensieve_v12 | +1.482 | [+1.077, +1.910] | 284/335 | 1.1e-11 | 2e-29 | BETTER |
| hard | pensieve_ctrl13 | +1.596 | [+1.146, +2.048] | 288/335 | 2.2e-11 | 3.2e-32 | BETTER |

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
| ff13_ft02 | 3.691 | 2.475 | -1.692 | -11.225 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| x_sf2_ff15_st02 | 3.680 | 2.462 | -1.692 | -11.171 |
| ff13_ft1 | 3.693 | 2.462 | -1.692 | -11.171 |
| ff15_ft02 | 3.675 | 2.462 | -1.692 | -11.227 |
| ff13_ft02_s0 | 3.746 | 2.533 | -1.687 | -10.574 |
| ff13_ft02_sf17 | 3.695 | 2.475 | -1.716 | -11.192 |
| ff13_ft02_sf25 | 3.690 | 2.527 | -1.716 | -11.256 |
| ff13_ft02_ev48 | 3.691 | 2.529 | -1.646 | -10.952 |
| ff13_ft02_cz15 | 3.727 | 2.615 | -1.692 | -11.204 |

ff13_ft02 CVaR10 minus each competitor's: dashjs_throughput +3.779, bola -0.266, dashjs_dynamic +3.082, bba0 +36.843, hlsjs +13.165, festive +1.019, robustmpc -0.845, pensieve_v12 +4.333, pensieve_ctrl13 +4.864

## Every benchmark metric, pooled (mean per session; last columns: ff13_ft02 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | ff13_ft02 | E | x_sf2_ff15_st02 | ff13_ft1 | ff15_ft02 | ff13_ft02_s0 | ff13_ft02_sf17 | ff13_ft02_sf25 | ff13_ft02_ev48 | ff13_ft02_cz15 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.691 | 3.785 | 3.680 | 3.693 | 3.675 | 3.746 | 3.695 | 3.690 | 3.691 | 3.727 | +0.807 | 6.3e-85 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 5.095 | 5.497 | 5.059 | 5.081 | 5.070 | 5.084 | 5.092 | 5.103 | 5.032 | 5.137 | +0.806 | 1.1e-103 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -0.391 | -1.189 | -0.327 | -0.339 | -0.378 | -0.142 | -0.365 | -0.417 | -0.204 | -0.369 | +0.808 | 2.4e-57 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.068 | 2.073 | 2.069 | 2.069 | 2.067 | 2.071 | 2.067 | 2.071 | 2.041 | 2.075 | +0.119 | 3.3e-57 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.590 | 8.862 | 8.576 | 8.586 | 8.578 | 8.573 | 8.579 | 8.638 | 8.522 | 8.639 | +0.827 | 1.1e-91 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.910 | 2.916 | 2.911 | 2.910 | 2.911 | 2.904 | 2.908 | 2.916 | 2.905 | 2.915 | +0.136 | 2.1e-74 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.186 | 6.741 | 6.149 | 6.167 | 6.165 | 6.157 | 6.178 | 6.203 | 6.114 | 6.219 | +1.018 | 1.6e-133 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.579 | 0.641 | 0.577 | 0.578 | 0.578 | 0.576 | 0.576 | 0.584 | 0.566 | 0.582 | +0.102 | 5.4e-134 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 55.9% | 58.6% | 55.9% | 55.9% | 55.9% | 55.6% | 55.7% | 56.8% | 55.5% | 56.1% | +0.057 | 6.2e-53 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 4.213 | 5.499 | 4.105 | 4.142 | 4.172 | 3.933 | 4.182 | 4.249 | 3.944 | 4.234 | +0.676 | 0.00019 | worse |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.655 | 0.999 | 0.642 | 0.651 | 0.645 | 0.642 | 0.652 | 0.669 | 0.600 | 0.664 | +0.056 | 0.018 | worse |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 31.4% | 46.8% | 30.1% | 30.9% | 30.5% | 31.4% | 31.2% | 31.7% | 28.7% | 32.1% | +0.026 | 0.069 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.015 | 0.021 | 0.015 | 0.015 | 0.015 | 0.014 | 0.015 | 0.015 | 0.014 | 0.015 | +0.002 | 0.00018 | worse |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 6.9e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.512 | 10.453 | 10.622 | 10.546 | 10.601 | 10.669 | 10.499 | 10.587 | 11.157 | 10.325 | +3.338 | 5.5e-76 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.574 | 0.615 | 0.583 | 0.575 | 0.582 | 0.582 | 0.572 | 0.580 | 0.589 | 0.564 | +0.212 | 6.3e-95 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.186 | 6.741 | 6.149 | 6.167 | 6.165 | 6.157 | 6.178 | 6.203 | 6.114 | 6.219 | +1.018 | 1.6e-133 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.921 | 2.341 | 1.886 | 1.898 | 1.908 | 1.830 | 1.911 | 1.933 | 1.833 | 1.928 | -0.001 | 3e-24 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.574 | 0.615 | 0.583 | 0.575 | 0.582 | 0.582 | 0.572 | 0.580 | 0.589 | 0.564 | +0.212 | 6.3e-95 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.174 | 3.251 | 3.169 | 3.171 | 3.172 | 3.163 | 3.171 | 3.183 | 3.157 | 3.183 | +0.172 | 9.5e-85 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.332 | 4.197 | 4.341 | 4.336 | 4.338 | 4.338 | 4.333 | 4.328 | 4.354 | 4.328 | -0.019 | 3e-10 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.200 | 0.305 | 0.196 | 0.199 | 0.197 | 0.196 | 0.199 | 0.205 | 0.183 | 0.203 | +0.017 | 0.011 | worse |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.648 | 4.324 | 3.550 | 3.583 | 3.612 | 3.521 | 3.634 | 3.654 | 3.507 | 3.674 | -0.082 | 8.2e-32 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.163 | 3.533 | 3.083 | 3.126 | 3.126 | 3.138 | 3.160 | 3.167 | 3.036 | 3.173 | +0.859 | 1.4e-22 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 13.0% | 13.0% | 13.0% | 13.0% | 13.0% | 13.0% | 12.9% | 13.0% | 13.8% | 12.9% | +0.011 | 5e-18 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.717 | 1.849 | 1.697 | 1.709 | 1.702 | 1.717 | 1.715 | 1.720 | 1.668 | 1.727 | +0.325 | 8.5e-70 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.830 | 3.785 | 3.853 | 3.812 | 3.866 | 3.944 | 3.802 | 3.849 | 4.234 | 3.712 | +2.669 | 2e-97 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 151.700 | 165.317 | 150.800 | 151.231 | 151.189 | 150.997 | 151.523 | 152.114 | 149.939 | 152.514 | +24.974 | 1.7e-133 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.315 | 10.756 | 11.333 | 11.322 | 11.328 | 11.336 | 11.333 | 11.277 | 11.436 | 11.284 | -0.454 | 1.5e-106 | worse |
| decision time ms | 0.018 | 0.023 | 0.025 | 0.018 | 0.020 | 0.024 | 2.031 | 0.515 | 0.518 | 23.447 | 23.415 | 23.425 | 23.394 | 23.440 | 23.467 | 23.455 | 23.484 | 23.390 | 23.428 | +21.416 | 5.6e-144 | worse |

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
| x_sf2_ff15_st02 | 4.667 / 0.288 / 3.42 | 0.819 / 0.278 / 1.54 | 5.127 / 0.278 / 4.89 | 3.949 / 0.312 / 4.62 |
| ff13_ft02 | 4.687 / 0.288 / 3.42 | 0.858 / 0.278 / 1.54 | 5.073 / 0.300 / 5.30 | 3.961 / 0.327 / 4.72 |
| ff13_ft1 | 4.683 / 0.288 / 3.42 | 0.837 / 0.278 / 1.54 | 5.139 / 0.289 / 4.91 | 3.960 / 0.322 / 4.67 |
| ff15_ft02 | 4.670 / 0.288 / 3.42 | 0.832 / 0.278 / 1.54 | 5.068 / 0.278 / 5.22 | 3.947 / 0.317 / 4.67 |
| ff13_ft02_s0 | 4.658 / 0.288 / 3.41 | 0.862 / 0.278 / 1.50 | 5.071 / 0.300 / 5.25 | 4.047 / 0.327 / 4.32 |
| ff13_ft02_sf17 | 4.708 / 0.260 / 3.33 | 0.856 / 0.278 / 1.54 | 5.067 / 0.300 / 5.30 | 3.967 / 0.327 / 4.68 |
| ff13_ft02_sf25 | 4.730 / 0.274 / 3.34 | 0.858 / 0.278 / 1.54 | 5.088 / 0.300 / 5.32 | 3.953 / 0.334 / 4.78 |
| ff13_ft02_ev48 | 4.631 / 0.247 / 3.23 | 0.861 / 0.222 / 1.32 | 5.062 / 0.256 / 4.81 | 3.970 / 0.310 / 4.46 |
| ff13_ft02_cz15 | 4.729 / 0.301 / 3.42 | 0.865 / 0.278 / 1.54 | 5.107 / 0.300 / 5.30 | 4.004 / 0.336 / 4.75 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| x_sf2_ff15_st02 | 3.680 | 12.037 | 4.729 | 1.170 | 20/24 | 5 | 26 | 4 |
| ff13_ft02 | 3.691 | 12.089 | 4.738 | 1.177 | 21/24 | 4 | 28 | 3 |
| ff13_ft1 | 3.693 | 12.080 | 4.746 | 1.174 | 20/24 | 5 | 27 | 4 |
| ff15_ft02 | 3.675 | 12.046 | 4.718 | 1.172 | 20/24 | 5 | 27 | 3 |
| ff13_ft02_s0 | 3.746 | 12.072 | 4.786 | 1.251 | 21/24 | 4 | 27 | 4 |
| ff13_ft02_sf17 | 3.695 | 12.089 | 4.755 | 1.164 | 21/24 | 4 | 27 | 4 |
| ff13_ft02_sf25 | 3.690 | 12.090 | 4.733 | 1.183 | 21/24 | 4 | 29 | 2 |
| ff13_ft02_ev48 | 3.691 | 12.033 | 4.749 | 1.169 | 20/24 | 8 | 24 | 5 |
| ff13_ft02_cz15 | 3.727 | 12.087 | 4.772 | 1.223 | 21/24 | 4 | 29 | 2 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | x_sf2_ff15_st02 | ff13_ft02 | ff13_ft1 | ff15_ft02 | ff13_ft02_s0 | ff13_ft02_sf17 | ff13_ft02_sf25 | ff13_ft02_ev48 | ff13_ft02_cz15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 4.105 | 4.213 | 4.142 | 4.172 | 3.933 | 4.182 | 4.249 | 3.944 | 4.234 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.642 | 0.655 | 0.651 | 0.645 | 0.642 | 0.652 | 0.669 | 0.600 | 0.664 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.301 | 0.314 | 0.309 | 0.305 | 0.314 | 0.312 | 0.317 | 0.287 | 0.321 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 3.550 | 3.648 | 3.583 | 3.612 | 3.521 | 3.634 | 3.654 | 3.507 | 3.674 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.622 | 10.512 | 10.546 | 10.601 | 10.669 | 10.499 | 10.587 | 11.157 | 10.325 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.583 | 0.574 | 0.575 | 0.582 | 0.582 | 0.572 | 0.580 | 0.589 | 0.564 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.853 | 3.830 | 3.812 | 3.866 | 3.944 | 3.802 | 3.849 | 4.234 | 3.712 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.149 | 6.186 | 6.167 | 6.165 | 6.157 | 6.178 | 6.203 | 6.114 | 6.219 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.911 | 2.910 | 2.910 | 2.911 | 2.904 | 2.908 | 2.916 | 2.905 | 2.915 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.327 | -0.391 | -0.339 | -0.378 | -0.142 | -0.365 | -0.417 | -0.204 | -0.369 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.069 | 2.068 | 2.069 | 2.067 | 2.071 | 2.067 | 2.071 | 2.041 | 2.075 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.097 | 3.116 | 3.118 | 3.093 | 3.164 | 3.123 | 3.109 | 3.102 | 3.164 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 1.931 | 1.968 | 1.967 | 1.928 | 2.001 | 1.978 | 1.949 | 1.923 | 2.037 |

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

### all / x_sf2_ff15_st02: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.754 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.138 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.402 (p 0.047)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.569 (p 0.0041)
* secondary, significantly worse: sessions with a stall vs festive: +0.076 (p 2.7e-07)
* secondary, significantly worse: longest stall s vs bola: +0.445 (p 6.8e-05)
* secondary, significantly worse: longest stall s vs festive: +0.613 (p 0.0006)
* secondary, significantly worse: switches vs dashjs_throughput: +3.757 (p 9e-107)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.333 (p 0.031)
* secondary, significantly worse: switches vs hlsjs: +8.372 (p 3.4e-134)
* secondary, significantly worse: switches vs festive: +7.197 (p 2.9e-139)
* secondary, significantly worse: switches vs robustmpc: +3.448 (p 1.1e-80)
* secondary, significantly worse: switches vs pensieve_v12: +2.091 (p 3.4e-40)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.833 (p 2.7e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.210 (p 5.4e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.445 (p 9.9e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.533 (p 5.2e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.221 (p 4.7e-100)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.203 (p 7.2e-81)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.188 (p 2.6e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.292 (p 2.2e-82)
* secondary, significantly worse: oscillations vs hlsjs: +3.742 (p 3.1e-124)
* secondary, significantly worse: oscillations vs festive: +3.653 (p 3.4e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.692 (p 4.9e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.578 (p 6.4e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.327 (p 2.6e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.152 (p 3.2e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.612 (p 3.8e-48)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.298 (p 0.18)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.042 (p 0.09)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.082)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.35)

### all / ff13_ft02: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:train: 7.370 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.277 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.509 (p 0.0031)
* secondary, significantly worse: rebuffer s vs festive: +0.406 (p 0.039)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.676 (p 0.00019)
* secondary, significantly worse: stall events vs robustmpc: +0.056 (p 0.019)
* secondary, significantly worse: sessions with a stall vs bola: +0.034 (p 0.007)
* secondary, significantly worse: sessions with a stall vs festive: +0.089 (p 5.3e-09)
* secondary, significantly worse: longest stall s vs bola: +0.543 (p 5.1e-07)
* secondary, significantly worse: longest stall s vs festive: +0.712 (p 4.3e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.646 (p 2.1e-103)
* secondary, significantly worse: switches vs hlsjs: +8.262 (p 7e-133)
* secondary, significantly worse: switches vs festive: +7.086 (p 6.2e-139)
* secondary, significantly worse: switches vs robustmpc: +3.338 (p 7.5e-76)
* secondary, significantly worse: switches vs pensieve_v12: +1.981 (p 1.2e-36)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.722 (p 1.5e-29)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.201 (p 8.4e-105)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.436 (p 8.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.525 (p 5.1e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.212 (p 7.6e-95)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.194 (p 3e-77)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.179 (p 4.9e-63)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.270 (p 3.5e-81)
* secondary, significantly worse: oscillations vs hlsjs: +3.719 (p 3.4e-123)
* secondary, significantly worse: oscillations vs festive: +3.630 (p 6.3e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.669 (p 2e-97)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.555 (p 2.9e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.304 (p 7.3e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.115 (p 2e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.576 (p 9.7e-42)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.026 (p 0.073)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.223 (p 0.1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.000 (p 0.71)

### all / ff13_ft1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.440 vs best competitor 11.464
* scenario belgium_4g:train: 7.067 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.284 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.438 (p 0.019)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.605 (p 0.0008)
* secondary, significantly worse: stall events vs robustmpc: +0.051 (p 0.039)
* secondary, significantly worse: sessions with a stall vs bola: +0.030 (p 0.019)
* secondary, significantly worse: sessions with a stall vs festive: +0.084 (p 2.6e-08)
* secondary, significantly worse: longest stall s vs bola: +0.478 (p 1.2e-05)
* secondary, significantly worse: longest stall s vs festive: +0.647 (p 0.00017)
* secondary, significantly worse: switches vs dashjs_throughput: +3.680 (p 1e-104)
* secondary, significantly worse: switches vs hlsjs: +8.296 (p 4e-133)
* secondary, significantly worse: switches vs festive: +7.121 (p 5.1e-139)
* secondary, significantly worse: switches vs robustmpc: +3.372 (p 8.9e-78)
* secondary, significantly worse: switches vs pensieve_v12: +2.015 (p 7e-38)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.757 (p 1.6e-30)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.202 (p 2.3e-104)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.437 (p 5.3e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.526 (p 5.2e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.213 (p 4.3e-96)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.195 (p 1.1e-78)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.181 (p 6.2e-64)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.251 (p 2.2e-80)
* secondary, significantly worse: oscillations vs hlsjs: +3.701 (p 7e-123)
* secondary, significantly worse: oscillations vs festive: +3.612 (p 1.3e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.651 (p 4.6e-97)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.537 (p 5.5e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.286 (p 1.2e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.134 (p 7.9e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.595 (p 8e-45)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.334 (p 0.098)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.022 (p 0.14)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.257 (p 0.07)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.001 (p 0.6)

### all / ff15_ft02: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.982 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.138 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.469 (p 0.01)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.636 (p 0.0012)
* secondary, significantly worse: sessions with a stall vs bola: +0.025 (p 0.043)
* secondary, significantly worse: sessions with a stall vs festive: +0.080 (p 8.5e-08)
* secondary, significantly worse: longest stall s vs bola: +0.507 (p 3.9e-06)
* secondary, significantly worse: longest stall s vs festive: +0.676 (p 0.00018)
* secondary, significantly worse: switches vs dashjs_throughput: +3.735 (p 4.2e-106)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.312 (p 0.041)
* secondary, significantly worse: switches vs hlsjs: +8.350 (p 4.4e-134)
* secondary, significantly worse: switches vs festive: +7.175 (p 3.3e-139)
* secondary, significantly worse: switches vs robustmpc: +3.427 (p 9.6e-80)
* secondary, significantly worse: switches vs pensieve_v12: +2.069 (p 1.6e-39)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.811 (p 8.4e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.209 (p 4.5e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.444 (p 1e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.533 (p 5.2e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.220 (p 1.9e-99)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.202 (p 2.1e-80)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.187 (p 4.8e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.305 (p 6.2e-83)
* secondary, significantly worse: oscillations vs hlsjs: +3.754 (p 2.1e-124)
* secondary, significantly worse: oscillations vs festive: +3.666 (p 2.3e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.704 (p 3.1e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.590 (p 3.6e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.339 (p 1.8e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.136 (p 3.9e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.596 (p 2.6e-45)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.365 (p 0.084)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.046 (p 0.053)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.25)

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

### all / ff13_ft02_sf17: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.497 vs best competitor -1.244
* scenario belgium_4g:train: 7.370 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.272 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.479 (p 0.011)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.646 (p 0.00063)
* secondary, significantly worse: stall events vs robustmpc: +0.052 (p 0.025)
* secondary, significantly worse: sessions with a stall vs bola: +0.032 (p 0.011)
* secondary, significantly worse: sessions with a stall vs festive: +0.086 (p 1.3e-08)
* secondary, significantly worse: longest stall s vs bola: +0.529 (p 1.8e-06)
* secondary, significantly worse: longest stall s vs festive: +0.697 (p 9.5e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.634 (p 6.9e-103)
* secondary, significantly worse: switches vs hlsjs: +8.249 (p 1.3e-132)
* secondary, significantly worse: switches vs festive: +7.074 (p 5e-139)
* secondary, significantly worse: switches vs robustmpc: +3.325 (p 2e-75)
* secondary, significantly worse: switches vs pensieve_v12: +1.968 (p 4.1e-37)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.710 (p 4.7e-29)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.199 (p 6.5e-104)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.434 (p 7.2e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.523 (p 1.1e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.210 (p 5.8e-94)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.192 (p 6.3e-77)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.178 (p 5.7e-62)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.241 (p 7.4e-80)
* secondary, significantly worse: oscillations vs hlsjs: +3.691 (p 1.5e-122)
* secondary, significantly worse: oscillations vs festive: +3.602 (p 2.4e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.641 (p 5.3e-96)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.527 (p 1e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.275 (p 3.3e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.122 (p 5.4e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.583 (p 2.5e-42)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.375 (p 0.096)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.1)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.210 (p 0.12)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.43)

### all / ff13_ft02_sf25: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:train: 7.370 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.257 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.545 (p 0.00068)
* secondary, significantly worse: rebuffer s vs festive: +0.441 (p 0.016)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.712 (p 4e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.069 (p 0.0037)
* secondary, significantly worse: sessions with a stall vs bola: +0.038 (p 0.0036)
* secondary, significantly worse: sessions with a stall vs festive: +0.092 (p 2.3e-09)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.030 (p 0.044)
* secondary, significantly worse: longest stall s vs bola: +0.549 (p 3.4e-07)
* secondary, significantly worse: longest stall s vs festive: +0.718 (p 3.4e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.721 (p 4.3e-103)
* secondary, significantly worse: switches vs hlsjs: +8.337 (p 1e-132)
* secondary, significantly worse: switches vs festive: +7.162 (p 1.1e-138)
* secondary, significantly worse: switches vs robustmpc: +3.413 (p 5.1e-77)
* secondary, significantly worse: switches vs pensieve_v12: +2.056 (p 1e-37)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.797 (p 3.2e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.207 (p 4e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.442 (p 6.3e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.531 (p 3.9e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.218 (p 1.4e-96)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.200 (p 1.9e-78)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.185 (p 4.8e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.288 (p 3.1e-81)
* secondary, significantly worse: oscillations vs hlsjs: +3.737 (p 4.4e-123)
* secondary, significantly worse: oscillations vs festive: +3.648 (p 4.4e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.687 (p 7.5e-97)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.573 (p 1.1e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.322 (p 5.1e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.098 (p 0.00015)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.559 (p 1.2e-40)
* secondary, worse mean (n.s.): stall events vs bola: +0.003 (p 0.64)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.298 (p 0.055)

### all / ff13_ft02_ev48: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.016
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario norway_3g:train: -1.486 vs best competitor -1.244
* scenario norway_3g:ferry: -2.019 vs best competitor -2.003
* scenario belgium_4g:train: 6.996 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.318 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.061 (p 2.7e-05)
* secondary, significantly worse: longest stall s vs bola: +0.402 (p 0.0019)
* secondary, significantly worse: longest stall s vs festive: +0.570 (p 0.0021)
* secondary, significantly worse: switches vs dashjs_throughput: +4.291 (p 2.1e-111)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.868 (p 3.3e-05)
* secondary, significantly worse: switches vs hlsjs: +8.907 (p 1.3e-133)
* secondary, significantly worse: switches vs festive: +7.732 (p 1.2e-140)
* secondary, significantly worse: switches vs robustmpc: +3.983 (p 7.2e-90)
* secondary, significantly worse: switches vs pensieve_v12: +2.626 (p 1.1e-54)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.367 (p 4.8e-46)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.216 (p 7.6e-108)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.451 (p 8e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.540 (p 6.8e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.227 (p 3.4e-102)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.209 (p 1.7e-83)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.195 (p 7.8e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.673 (p 3.9e-89)
* secondary, significantly worse: oscillations vs hlsjs: +4.123 (p 7e-125)
* secondary, significantly worse: oscillations vs festive: +4.034 (p 8.9e-125)
* secondary, significantly worse: oscillations vs robustmpc: +3.073 (p 3e-103)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.959 (p 1.3e-20)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.708 (p 8.4e-14)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.187 (p 1.4e-17)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.647 (p 5.2e-51)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.241 (p 0.42)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.137 (p 0.69)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.408 (p 0.28)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.007 (p 0.62)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.23)

### all / ff13_ft02_cz15: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.492 vs best competitor -1.244
* scenario belgium_4g:train: 7.519 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.236 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.531 (p 0.00073)
* secondary, significantly worse: rebuffer s vs festive: +0.427 (p 0.022)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.698 (p 6.2e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.065 (p 0.0056)
* secondary, significantly worse: sessions with a stall vs bola: +0.041 (p 0.0014)
* secondary, significantly worse: sessions with a stall vs festive: +0.096 (p 5e-10)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.033 (p 0.022)
* secondary, significantly worse: longest stall s vs bola: +0.569 (p 6e-08)
* secondary, significantly worse: longest stall s vs festive: +0.737 (p 1.5e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.460 (p 7.5e-98)
* secondary, significantly worse: switches vs hlsjs: +8.075 (p 2.2e-132)
* secondary, significantly worse: switches vs festive: +6.900 (p 1.9e-138)
* secondary, significantly worse: switches vs robustmpc: +3.151 (p 7.3e-71)
* secondary, significantly worse: switches vs pensieve_v12: +1.794 (p 1.6e-31)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.536 (p 1.5e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.190 (p 2.3e-101)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.426 (p 7.9e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.514 (p 5.5e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.201 (p 1.2e-90)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.183 (p 2.5e-75)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.169 (p 7.6e-61)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.151 (p 5.8e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.601 (p 6.9e-123)
* secondary, significantly worse: oscillations vs festive: +3.512 (p 7.9e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.551 (p 4.8e-94)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.437 (p 1.2e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.185 (p 0.00061)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.082 (p 0.00018)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.542 (p 1.6e-38)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.001 (p 0.97)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.036 (p 0.44)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| x_sf2_ff15_st02 | 3.949 | 11.076 | 5.348 | 1.304 | 9/10 | 1 | 28 | 3 |
| ff13_ft02 | 3.961 | 11.145 | 5.362 | 1.309 | 9/10 | 1 | 30 | 3 |
| ff13_ft1 | 3.960 | 11.138 | 5.363 | 1.307 | 9/10 | 1 | 30 | 2 |
| ff15_ft02 | 3.947 | 11.084 | 5.342 | 1.306 | 9/10 | 1 | 29 | 3 |
| ff13_ft02_s0 | 4.047 | 11.122 | 5.436 | 1.422 | 9/10 | 1 | 29 | 4 |
| ff13_ft02_sf17 | 3.967 | 11.145 | 5.383 | 1.295 | 9/10 | 1 | 30 | 3 |
| ff13_ft02_sf25 | 3.953 | 11.145 | 5.346 | 1.309 | 9/10 | 1 | 31 | 2 |
| ff13_ft02_ev48 | 3.970 | 11.086 | 5.368 | 1.329 | 9/10 | 3 | 28 | 4 |
| ff13_ft02_cz15 | 4.004 | 11.143 | 5.405 | 1.357 | 9/10 | 1 | 30 | 3 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | x_sf2_ff15_st02 | ff13_ft02 | ff13_ft1 | ff15_ft02 | ff13_ft02_s0 | ff13_ft02_sf17 | ff13_ft02_sf25 | ff13_ft02_ev48 | ff13_ft02_cz15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 4.619 | 4.716 | 4.670 | 4.668 | 4.316 | 4.681 | 4.777 | 4.460 | 4.748 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.632 | 0.651 | 0.644 | 0.639 | 0.634 | 0.649 | 0.671 | 0.598 | 0.663 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.312 | 0.327 | 0.322 | 0.317 | 0.327 | 0.327 | 0.334 | 0.310 | 0.336 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 3.642 | 3.727 | 3.689 | 3.683 | 3.547 | 3.713 | 3.742 | 3.608 | 3.765 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 11.108 | 11.005 | 11.024 | 11.090 | 11.231 | 11.005 | 11.093 | 11.441 | 10.786 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.687 | 0.679 | 0.679 | 0.686 | 0.690 | 0.678 | 0.687 | 0.691 | 0.667 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 3.859 | 3.846 | 3.817 | 3.875 | 4.005 | 3.831 | 3.897 | 4.103 | 3.715 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 6.640 | 6.677 | 6.660 | 6.653 | 6.642 | 6.669 | 6.695 | 6.613 | 6.718 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 3.046 | 3.043 | 3.043 | 3.045 | 3.036 | 3.040 | 3.049 | 3.035 | 3.049 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | -0.310 | -0.365 | -0.334 | -0.346 | -0.002 | -0.335 | -0.416 | -0.179 | -0.344 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.289 | 2.289 | 2.289 | 2.288 | 2.294 | 2.288 | 2.291 | 2.267 | 2.298 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.262 | 3.282 | 3.281 | 3.260 | 3.357 | 3.289 | 3.266 | 3.279 | 3.337 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 1.888 | 1.924 | 1.923 | 1.888 | 1.978 | 1.934 | 1.893 | 1.897 | 2.002 |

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

### irish4g / x_sf2_ff15_st02: failed checks

* scenario ireland_4g:train_B: -0.138 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.726 (p 0.00054)
* secondary, significantly worse: rebuffer s vs festive: +0.629 (p 0.0031)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.806 (p 0.00028)
* secondary, significantly worse: stall events vs robustmpc: +0.066 (p 0.033)
* secondary, significantly worse: sessions with a stall vs bola: +0.042 (p 0.0061)
* secondary, significantly worse: sessions with a stall vs festive: +0.117 (p 2.3e-10)
* secondary, significantly worse: longest stall s vs bola: +0.712 (p 2.3e-06)
* secondary, significantly worse: longest stall s vs festive: +0.868 (p 1.4e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.593 (p 2.3e-72)
* secondary, significantly worse: switches vs hlsjs: +8.831 (p 4.6e-92)
* secondary, significantly worse: switches vs festive: +7.703 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.446 (p 1.9e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.342 (p 3.5e-33)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.737 (p 5e-45)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.241 (p 1.5e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.535 (p 4.6e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.632 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.256 (p 2.2e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.260 (p 5e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.274 (p 1.2e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.156 (p 3e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.741 (p 1.3e-85)
* secondary, significantly worse: oscillations vs festive: +3.669 (p 1.1e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.673 (p 1.6e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.793 (p 6e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.878 (p 1.5e-14)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.188 (p 5.6e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.709 (p 7.2e-34)
* secondary, worse mean (n.s.): stall events vs bola: +0.008 (p 0.52)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.029 (p 0.1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.33)

### irish4g / ff13_ft02: failed checks

* scenario ireland_4g:train_B: -0.277 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.824 (p 3.7e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.726 (p 0.00041)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.904 (p 1e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.085 (p 0.0056)
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.00028)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 3.4e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.013)
* secondary, significantly worse: longest stall s vs bola: +0.798 (p 5e-08)
* secondary, significantly worse: longest stall s vs festive: +0.953 (p 9e-07)
* secondary, significantly worse: longest stall s vs robustmpc: +0.047 (p 7.4e-19)
* secondary, significantly worse: switches vs dashjs_throughput: +3.490 (p 1.8e-70)
* secondary, significantly worse: switches vs hlsjs: +8.727 (p 2.9e-91)
* secondary, significantly worse: switches vs festive: +7.600 (p 1.7e-94)
* secondary, significantly worse: switches vs robustmpc: +3.342 (p 3.6e-52)
* secondary, significantly worse: switches vs pensieve_v12: +2.239 (p 5.5e-31)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.634 (p 4.1e-43)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.234 (p 6.3e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.527 (p 1e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.624 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.249 (p 2.4e-70)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.252 (p 1.2e-65)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.266 (p 5.1e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.142 (p 7.2e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.727 (p 4.1e-85)
* secondary, significantly worse: oscillations vs festive: +3.656 (p 4.9e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.659 (p 1.8e-67)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.780 (p 1.5e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.864 (p 2.8e-14)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.151 (p 2e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.672 (p 5e-30)
* secondary, worse mean (n.s.): stall events vs bola: +0.027 (p 0.18)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.96)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.17)

### irish4g / ff13_ft1: failed checks

* scenario ireland_4g:train_B: -0.284 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.777 (p 0.00014)
* secondary, significantly worse: rebuffer s vs festive: +0.680 (p 0.0011)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.857 (p 3.6e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.078 (p 0.011)
* secondary, significantly worse: sessions with a stall vs bola: +0.053 (p 0.00088)
* secondary, significantly worse: sessions with a stall vs festive: +0.127 (p 1.8e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.039 (p 0.029)
* secondary, significantly worse: longest stall s vs bola: +0.759 (p 2.9e-07)
* secondary, significantly worse: longest stall s vs festive: +0.915 (p 3.3e-06)
* secondary, significantly worse: longest stall s vs robustmpc: +0.008 (p 2.4e-20)
* secondary, significantly worse: switches vs dashjs_throughput: +3.508 (p 5.2e-71)
* secondary, significantly worse: switches vs hlsjs: +8.746 (p 2.8e-91)
* secondary, significantly worse: switches vs festive: +7.619 (p 1.7e-94)
* secondary, significantly worse: switches vs robustmpc: +3.361 (p 4.8e-53)
* secondary, significantly worse: switches vs pensieve_v12: +2.258 (p 2.4e-31)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.653 (p 2.7e-43)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.234 (p 7.2e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.527 (p 1.1e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.624 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.248 (p 3.1e-71)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.252 (p 8.9e-66)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.266 (p 3.6e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.114 (p 7.3e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.698 (p 8.1e-85)
* secondary, significantly worse: oscillations vs festive: +3.627 (p 9.8e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.631 (p 4.1e-67)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.751 (p 3.4e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.836 (p 7.1e-14)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.167 (p 2.1e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.688 (p 1.7e-31)
* secondary, worse mean (n.s.): stall events vs bola: +0.020 (p 0.28)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.17)

### irish4g / ff15_ft02: failed checks

* scenario ireland_4g:train_B: -0.138 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.775 (p 0.00013)
* secondary, significantly worse: rebuffer s vs festive: +0.678 (p 0.0012)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.855 (p 7.4e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.073 (p 0.018)
* secondary, significantly worse: sessions with a stall vs bola: +0.047 (p 0.0022)
* secondary, significantly worse: sessions with a stall vs festive: +0.122 (p 4.5e-11)
* secondary, significantly worse: longest stall s vs bola: +0.753 (p 3.5e-07)
* secondary, significantly worse: longest stall s vs festive: +0.909 (p 3.6e-06)
* secondary, significantly worse: longest stall s vs robustmpc: +0.002 (p 1.6e-20)
* secondary, significantly worse: switches vs dashjs_throughput: +3.575 (p 3.5e-72)
* secondary, significantly worse: switches vs hlsjs: +8.812 (p 4.7e-92)
* secondary, significantly worse: switches vs festive: +7.685 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.427 (p 5.5e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.324 (p 5.8e-33)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.719 (p 5.3e-45)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.241 (p 2.5e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.534 (p 4.7e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.631 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.256 (p 6.8e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.259 (p 1e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.273 (p 2.9e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.171 (p 6.4e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.756 (p 7.1e-86)
* secondary, significantly worse: oscillations vs festive: +3.685 (p 5.8e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.688 (p 8.5e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.808 (p 3.8e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.893 (p 9e-15)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.175 (p 3.3e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.696 (p 1.6e-32)
* secondary, worse mean (n.s.): stall events vs bola: +0.015 (p 0.37)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.034 (p 0.055)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.28)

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

### irish4g / ff13_ft02_sf17: failed checks

* scenario ireland_4g:train_B: -0.272 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.789 (p 0.00015)
* secondary, significantly worse: rebuffer s vs festive: +0.692 (p 0.0014)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.869 (p 2.9e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.083 (p 0.0058)
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.00024)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 3.4e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.012)
* secondary, significantly worse: longest stall s vs bola: +0.784 (p 1.4e-07)
* secondary, significantly worse: longest stall s vs festive: +0.939 (p 1.7e-06)
* secondary, significantly worse: longest stall s vs robustmpc: +0.033 (p 9.1e-20)
* secondary, significantly worse: switches vs dashjs_throughput: +3.490 (p 2.5e-70)
* secondary, significantly worse: switches vs hlsjs: +8.727 (p 2.9e-91)
* secondary, significantly worse: switches vs festive: +7.600 (p 1.5e-94)
* secondary, significantly worse: switches vs robustmpc: +3.342 (p 6.5e-52)
* secondary, significantly worse: switches vs pensieve_v12: +2.239 (p 1.5e-31)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.634 (p 1.3e-42)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.232 (p 1.4e-72)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.525 (p 1e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.623 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.247 (p 3.9e-70)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.251 (p 2e-65)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.265 (p 1.2e-66)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.127 (p 1.7e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.712 (p 5.5e-85)
* secondary, significantly worse: oscillations vs festive: +3.641 (p 8.5e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.644 (p 8.6e-67)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.764 (p 2e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.849 (p 1.1e-13)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.158 (p 1.1e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.680 (p 2.1e-30)
* secondary, worse mean (n.s.): stall events vs bola: +0.025 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.96)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.011 (p 0.081)

### irish4g / ff13_ft02_sf25: failed checks

* scenario ireland_4g:train_B: -0.257 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.885 (p 2.9e-06)
* secondary, significantly worse: rebuffer s vs festive: +0.787 (p 5.6e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.964 (p 7.4e-07)
* secondary, significantly worse: stall events vs bola: +0.047 (p 0.042)
* secondary, significantly worse: stall events vs robustmpc: +0.105 (p 0.0006)
* secondary, significantly worse: sessions with a stall vs bola: +0.064 (p 7.1e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.139 (p 6e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.051 (p 0.0043)
* secondary, significantly worse: longest stall s vs bola: +0.812 (p 2.7e-08)
* secondary, significantly worse: longest stall s vs festive: +0.968 (p 4.4e-07)
* secondary, significantly worse: longest stall s vs robustmpc: +0.061 (p 5.2e-18)
* secondary, significantly worse: switches vs dashjs_throughput: +3.578 (p 8.1e-70)
* secondary, significantly worse: switches vs hlsjs: +8.815 (p 4.2e-91)
* secondary, significantly worse: switches vs festive: +7.688 (p 1.7e-94)
* secondary, significantly worse: switches vs robustmpc: +3.431 (p 6e-53)
* secondary, significantly worse: switches vs pensieve_v12: +2.327 (p 9.7e-32)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.722 (p 5.4e-45)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.241 (p 4.4e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.534 (p 8.5e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.632 (p 3.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.256 (p 1.8e-71)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.260 (p 8.7e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.274 (p 1.4e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.193 (p 9.3e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.778 (p 2.6e-85)
* secondary, significantly worse: oscillations vs festive: +3.707 (p 2.2e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.710 (p 1e-67)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.831 (p 1.1e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.915 (p 2.6e-15)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.132 (p 1e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.654 (p 3.3e-29)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.008 (p 0.65)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.68)

### irish4g / ff13_ft02_ev48: failed checks

* per-session easy vs bba0: won 18/26, median +0.301, p 0.067
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario ireland_4g:train_B: 0.318 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.568 (p 0.0027)
* secondary, significantly worse: rebuffer s vs festive: +0.470 (p 0.011)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.648 (p 0.01)
* secondary, significantly worse: sessions with a stall vs bola: +0.041 (p 0.0083)
* secondary, significantly worse: sessions with a stall vs festive: +0.115 (p 1.8e-10)
* secondary, significantly worse: longest stall s vs bola: +0.679 (p 3.9e-05)
* secondary, significantly worse: longest stall s vs festive: +0.834 (p 3.7e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.925 (p 8.6e-74)
* secondary, significantly worse: switches vs hlsjs: +9.163 (p 1.9e-91)
* secondary, significantly worse: switches vs festive: +8.036 (p 5e-95)
* secondary, significantly worse: switches vs robustmpc: +3.778 (p 3.9e-58)
* secondary, significantly worse: switches vs pensieve_v12: +2.675 (p 1.7e-37)
* secondary, significantly worse: switches vs pensieve_ctrl13: +3.069 (p 1.1e-50)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.245 (p 2.6e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.539 (p 8.7e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.636 (p 3.4e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.260 (p 6.5e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.264 (p 1.7e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.278 (p 8.1e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.400 (p 1.1e-56)
* secondary, significantly worse: oscillations vs hlsjs: +3.985 (p 1.3e-85)
* secondary, significantly worse: oscillations vs festive: +3.914 (p 1.2e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.917 (p 1e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.037 (p 1e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.122 (p 7.4e-20)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.214 (p 6.1e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.735 (p 1.7e-34)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.016 (p 0.023)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.032 (p 0.29)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.027 (p 0.12)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.090 (p 0.4)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.005 (p 0.36)

### irish4g / ff13_ft02_cz15: failed checks

* scenario ireland_4g:train_B: -0.236 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.856 (p 4.7e-06)
* secondary, significantly worse: rebuffer s vs festive: +0.758 (p 0.00017)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.935 (p 2.2e-06)
* secondary, significantly worse: stall events vs robustmpc: +0.097 (p 0.0013)
* secondary, significantly worse: sessions with a stall vs bola: +0.066 (p 4.1e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.141 (p 2.5e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.053 (p 0.0028)
* secondary, significantly worse: longest stall s vs bola: +0.835 (p 4.3e-09)
* secondary, significantly worse: longest stall s vs festive: +0.991 (p 2.1e-07)
* secondary, significantly worse: longest stall s vs robustmpc: +0.084 (p 2e-17)
* secondary, significantly worse: switches vs dashjs_throughput: +3.271 (p 9.3e-66)
* secondary, significantly worse: switches vs hlsjs: +8.508 (p 4.1e-91)
* secondary, significantly worse: switches vs festive: +7.381 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.124 (p 4.7e-48)
* secondary, significantly worse: switches vs pensieve_v12: +2.020 (p 1.5e-26)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.415 (p 6.4e-39)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.222 (p 4.6e-70)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.515 (p 9e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.613 (p 3.4e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.237 (p 2.4e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.240 (p 4.4e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.254 (p 1.3e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.012 (p 1.4e-48)
* secondary, significantly worse: oscillations vs hlsjs: +3.597 (p 7.7e-85)
* secondary, significantly worse: oscillations vs festive: +3.525 (p 6.1e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.529 (p 1.3e-64)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.649 (p 7.3e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.734 (p 3.6e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.110 (p 6.6e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.631 (p 2.5e-27)
* secondary, worse mean (n.s.): stall events vs bola: +0.039 (p 0.074)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.010 (p 0.56)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.42)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| x_sf2_ff15_st02 | 3.133 | 14.308 | 3.643 | 0.826 | 11/14 | 7 | 18 | 8 |
| ff13_ft02 | 3.138 | 14.319 | 3.644 | 0.838 | 12/14 | 5 | 17 | 10 |
| ff13_ft1 | 3.148 | 14.308 | 3.664 | 0.834 | 11/14 | 7 | 17 | 9 |
| ff15_ft02 | 3.121 | 14.319 | 3.622 | 0.829 | 11/14 | 6 | 18 | 9 |
| ff13_ft02_s0 | 3.132 | 14.319 | 3.646 | 0.815 | 12/14 | 5 | 18 | 9 |
| ff13_ft02_sf17 | 3.140 | 14.319 | 3.653 | 0.829 | 12/14 | 5 | 17 | 10 |
| ff13_ft02_sf25 | 3.153 | 14.322 | 3.656 | 0.861 | 12/14 | 5 | 17 | 10 |
| ff13_ft02_ev48 | 3.122 | 14.271 | 3.662 | 0.759 | 11/14 | 10 | 23 | 1 |
| ff13_ft02_cz15 | 3.162 | 14.319 | 3.662 | 0.878 | 12/14 | 5 | 17 | 10 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | x_sf2_ff15_st02 | ff13_ft02 | ff13_ft1 | ff15_ft02 | ff13_ft02_s0 | ff13_ft02_sf17 | ff13_ft02_sf25 | ff13_ft02_ev48 | ff13_ft02_cz15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 3.057 | 3.185 | 3.064 | 3.160 | 3.151 | 3.162 | 3.170 | 2.892 | 3.186 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.661 | 0.664 | 0.664 | 0.657 | 0.657 | 0.657 | 0.664 | 0.602 | 0.668 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.280 | 0.287 | 0.284 | 0.280 | 0.287 | 0.280 | 0.284 | 0.239 | 0.291 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.362 | 3.488 | 3.368 | 3.468 | 3.468 | 3.472 | 3.476 | 3.300 | 3.488 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.630 | 9.505 | 9.571 | 9.602 | 9.522 | 9.467 | 9.554 | 10.578 | 9.384 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.371 | 0.360 | 0.364 | 0.370 | 0.361 | 0.358 | 0.363 | 0.382 | 0.352 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.841 | 3.799 | 3.803 | 3.848 | 3.820 | 3.744 | 3.751 | 4.502 | 3.706 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.147 | 5.183 | 5.158 | 5.168 | 5.167 | 5.177 | 5.197 | 5.094 | 5.200 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.635 | 2.639 | 2.638 | 2.638 | 2.636 | 2.637 | 2.644 | 2.637 | 2.641 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.361 | -0.444 | -0.349 | -0.444 | -0.427 | -0.426 | -0.419 | -0.257 | -0.420 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.619 | 1.618 | 1.621 | 1.616 | 1.615 | 1.617 | 1.624 | 1.580 | 1.622 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.762 | 2.778 | 2.785 | 2.751 | 2.771 | 2.782 | 2.790 | 2.739 | 2.810 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.021 | 2.057 | 2.057 | 2.011 | 2.049 | 2.066 | 2.064 | 1.975 | 2.107 |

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

### v3pool / x_sf2_ff15_st02: failed checks

* mean easy vs hlsjs: tie (+1.433, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.754 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.090 (p 1.2e-35)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.509 (p 5.8e-05)
* secondary, significantly worse: switches vs hlsjs: +7.436 (p 2.3e-42)
* secondary, significantly worse: switches vs festive: +6.163 (p 1.5e-44)
* secondary, significantly worse: switches vs robustmpc: +3.453 (p 1.4e-26)
* secondary, significantly worse: switches vs pensieve_v12: +1.578 (p 7.5e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.145 (p 5.8e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.261 (p 4.1e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.331 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.148 (p 4.5e-29)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.085 (p 4.8e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.013 (p 0.0012)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.571 (p 1.7e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.457 (p 0.039)
* secondary, significantly worse: oscillations vs hlsjs: +3.744 (p 9.2e-40)
* secondary, significantly worse: oscillations vs festive: +3.619 (p 1.2e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.730 (p 8.4e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.415 (p 1.5e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.085 (p 0.85)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.73)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.094 (p 0.79)
* secondary, worse mean (n.s.): switches vs bola: +0.595 (p 0.079)
* secondary, worse mean (n.s.): oscillations vs bola: +0.270 (p 0.13)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.138 (p 0.3)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.079 (p 1)

### v3pool / ff13_ft02: failed checks

* mean easy vs hlsjs: tie (+1.444, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:train: 7.370 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.965 (p 3.1e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.384 (p 0.00028)
* secondary, significantly worse: switches vs hlsjs: +7.311 (p 8.9e-42)
* secondary, significantly worse: switches vs festive: +6.038 (p 3.2e-44)
* secondary, significantly worse: switches vs robustmpc: +3.329 (p 4.8e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.453 (p 1.2e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 9.1e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.251 (p 3.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.321 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.138 (p 2.8e-27)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.075 (p 2.8e-16)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.002 (p 0.0016)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.529 (p 1.3e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.702 (p 3.6e-39)
* secondary, significantly worse: oscillations vs festive: +3.578 (p 4.7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.689 (p 3.1e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.378 (p 8.7e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.213 (p 1)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.048 (p 0.063)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.017 (p 0.52)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.024 (p 0.69)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.220 (p 1)
* secondary, worse mean (n.s.): switches vs bola: +0.471 (p 0.15)
* secondary, worse mean (n.s.): oscillations vs bola: +0.228 (p 0.16)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.415 (p 0.057)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.097 (p 0.41)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.042 (p 0.64)

### v3pool / ff13_ft1: failed checks

* mean easy vs hlsjs: tie (+1.433, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.280, p 0.16)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.440 vs best competitor 11.464
* scenario belgium_4g:train: 7.067 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.031 (p 5.6e-35)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.450 (p 0.00012)
* secondary, significantly worse: switches vs hlsjs: +7.377 (p 3.7e-42)
* secondary, significantly worse: switches vs festive: +6.104 (p 2.9e-44)
* secondary, significantly worse: switches vs robustmpc: +3.394 (p 4.8e-26)
* secondary, significantly worse: switches vs pensieve_v12: +1.519 (p 2.2e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.138 (p 4.5e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.255 (p 2.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.325 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.142 (p 7.5e-28)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.079 (p 5.7e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.006 (p 0.0013)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.533 (p 7.5e-30)
* secondary, significantly worse: oscillations vs hlsjs: +3.706 (p 3.5e-39)
* secondary, significantly worse: oscillations vs festive: +3.581 (p 4.4e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.692 (p 3e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.403 (p 3.5e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.091 (p 0.91)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.045 (p 0.088)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.014 (p 0.63)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.100 (p 0.84)
* secondary, worse mean (n.s.): switches vs bola: +0.536 (p 0.1)
* secondary, worse mean (n.s.): oscillations vs bola: +0.232 (p 0.15)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.419 (p 0.05)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.100 (p 0.39)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.068 (p 0.95)

### v3pool / ff15_ft02: failed checks

* mean easy vs hlsjs: tie (+1.444, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.982 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.062 (p 3.3e-35)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.481 (p 8.4e-05)
* secondary, significantly worse: switches vs hlsjs: +7.408 (p 3.7e-42)
* secondary, significantly worse: switches vs festive: +6.135 (p 1.9e-44)
* secondary, significantly worse: switches vs robustmpc: +3.426 (p 4.1e-26)
* secondary, significantly worse: switches vs pensieve_v12: +1.550 (p 1.9e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.144 (p 1.1e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.261 (p 4.2e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.331 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.148 (p 4.4e-29)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.085 (p 3.7e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.012 (p 0.00095)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.578 (p 2.5e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.464 (p 0.039)
* secondary, significantly worse: oscillations vs hlsjs: +3.751 (p 1.3e-39)
* secondary, significantly worse: oscillations vs festive: +3.626 (p 1.7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.737 (p 1.1e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.393 (p 1.7e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.188 (p 0.95)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.73)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.005 (p 0.85)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.200 (p 0.86)
* secondary, worse mean (n.s.): switches vs bola: +0.567 (p 0.09)
* secondary, worse mean (n.s.): oscillations vs bola: +0.277 (p 0.13)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.145 (p 0.28)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.058 (p 0.89)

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

### v3pool / ff13_ft02_sf17: failed checks

* mean easy vs hlsjs: tie (+1.444, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.497 vs best competitor -1.244
* scenario belgium_4g:train: 7.370 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.927 (p 5.8e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.346 (p 0.00035)
* secondary, significantly worse: switches vs hlsjs: +7.273 (p 1.3e-41)
* secondary, significantly worse: switches vs festive: +6.000 (p 4e-44)
* secondary, significantly worse: switches vs robustmpc: +3.291 (p 7.4e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.415 (p 1.4e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.132 (p 3.6e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.249 (p 3.4e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.319 (p 8.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.136 (p 2.3e-26)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.073 (p 3.5e-16)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.000 (p 0.0038)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.474 (p 1.2e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.647 (p 1e-38)
* secondary, significantly worse: oscillations vs festive: +3.522 (p 1e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.633 (p 1.3e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.385 (p 5.1e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.190 (p 0.93)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.1)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.72)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.008 (p 0.85)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.204 (p 0.87)
* secondary, worse mean (n.s.): switches vs bola: +0.433 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs bola: +0.173 (p 0.21)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.360 (p 0.084)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.042 (p 0.55)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.049 (p 1)

### v3pool / ff13_ft02_sf25: failed checks

* mean easy vs hlsjs: tie (+1.447, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.294, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:train: 7.370 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.014 (p 1.5e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.433 (p 0.00019)
* secondary, significantly worse: switches vs hlsjs: +7.360 (p 9.2e-42)
* secondary, significantly worse: switches vs festive: +6.087 (p 3.5e-44)
* secondary, significantly worse: switches vs robustmpc: +3.377 (p 2e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.502 (p 6.2e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.137 (p 5.2e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.254 (p 2.7e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.324 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.141 (p 2.8e-28)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.078 (p 2e-16)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.005 (p 0.00094)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.481 (p 8.9e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.654 (p 6.6e-39)
* secondary, significantly worse: oscillations vs festive: +3.529 (p 7.2e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.640 (p 1.7e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.365 (p 1.8e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.198 (p 0.93)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.045 (p 0.082)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.014 (p 0.61)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.012 (p 0.75)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.208 (p 0.89)
* secondary, worse mean (n.s.): switches vs bola: +0.519 (p 0.12)
* secondary, worse mean (n.s.): oscillations vs bola: +0.180 (p 0.23)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.367 (p 0.087)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.048 (p 0.61)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.029 (p 0.23)

### v3pool / ff13_ft02_ev48: failed checks

* mean easy vs hlsjs: tie (+1.396, p 0.058)
* mean easy vs pensieve_v12: tie (+0.266, p 0.058)
* mean easy vs pensieve_ctrl13: tie (+0.243, p 0.28)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.054
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.016
* scenario norway_3g:train: -1.486 vs best competitor -1.244
* scenario norway_3g:ferry: -2.019 vs best competitor -2.003
* scenario belgium_4g:train: 6.996 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +5.038 (p 1.1e-38)
* secondary, significantly worse: switches vs bola: +1.543 (p 0.00034)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.457 (p 2.2e-08)
* secondary, significantly worse: switches vs hlsjs: +8.384 (p 1.2e-42)
* secondary, significantly worse: switches vs festive: +7.111 (p 1.1e-45)
* secondary, significantly worse: switches vs robustmpc: +4.401 (p 5.9e-33)
* secondary, significantly worse: switches vs pensieve_v12: +2.526 (p 1.8e-18)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.934 (p 0.00061)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.156 (p 8.5e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.273 (p 4.2e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.343 (p 7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.160 (p 6.3e-31)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.097 (p 2.8e-19)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.024 (p 3.6e-05)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.232 (p 1.8e-33)
* secondary, significantly worse: oscillations vs bola: +0.931 (p 0.0014)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.118 (p 0.00034)
* secondary, significantly worse: oscillations vs hlsjs: +4.405 (p 1.8e-40)
* secondary, significantly worse: oscillations vs festive: +4.280 (p 2.8e-40)
* secondary, significantly worse: oscillations vs robustmpc: +3.391 (p 1.5e-35)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.799 (p 1.8e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.132 (p 0.0031)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.468 (p 1.8e-21)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.032 (p 0.46)

### v3pool / ff13_ft02_cz15: failed checks

* mean easy vs hlsjs: tie (+1.444, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.492 vs best competitor -1.244
* scenario belgium_4g:train: 7.519 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.052 (p 0.043)
* secondary, significantly worse: switches vs dashjs_throughput: +3.844 (p 2.3e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.263 (p 0.00083)
* secondary, significantly worse: switches vs hlsjs: +7.190 (p 1.9e-41)
* secondary, significantly worse: switches vs festive: +5.917 (p 5.1e-44)
* secondary, significantly worse: switches vs robustmpc: +3.208 (p 4e-24)
* secondary, significantly worse: switches vs pensieve_v12: +1.332 (p 7.5e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.126 (p 6.3e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.243 (p 3.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.313 (p 8.5e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.130 (p 9.7e-26)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.067 (p 7.5e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.436 (p 1.2e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.609 (p 3.4e-39)
* secondary, significantly worse: oscillations vs festive: +3.484 (p 4.5e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.595 (p 1e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.362 (p 3e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.213 (p 0.99)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.003 (p 0.94)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.021 (p 0.43)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.024 (p 0.69)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.220 (p 0.99)
* secondary, worse mean (n.s.): switches vs bola: +0.349 (p 0.23)
* secondary, worse mean (n.s.): oscillations vs bola: +0.135 (p 0.28)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.322 (p 0.11)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.003 (p 0.69)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.026 (p 0.43)
