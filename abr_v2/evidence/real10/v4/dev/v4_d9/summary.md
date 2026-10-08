# v4 development run v4_d9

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
| sf2 | 12.008 | 4.708 | 1.182 | 3.672 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| ab4 | 12.461 | 4.861 | 1.123 | 3.756 |
| sf15 | 11.998 | 4.708 | 1.182 | 3.671 |
| sf25 | 12.009 | 4.702 | 1.194 | 3.672 |
| sf3 | 12.013 | 4.689 | 1.203 | 3.669 |
| sf2_cz2 | 12.078 | 4.780 | **1.211** | 3.727 |
| sf2_ff1 | 12.115 | 4.794 | 1.179 | 3.724 |
| sf2_ev48 | 11.973 | 4.711 | 1.149 | 3.659 |
| sf2_s3 | 12.008 | 4.715 | 1.203 | 3.683 |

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
| sf2 | 14.304 | 14.190 | 11.431 | 11.834 | 0.775 | -1.492 | 6.143 | -1.940 | -5.850 | 0.661 | 11.453 | 12.722 | 7.094 | -0.912 | 14.639 | 9.468 | 6.986 | 9.027 | 4.061 | 2.827 | 2.045 | -0.163 | 3.277 | -4.837 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| ab4 | 14.594 | 14.439 | 11.873 | 12.279 | 0.591 | -1.491 | 6.626 | -1.922 | -5.855 | 0.668 | 11.790 | 13.014 | 8.725 | -0.921 | 14.822 | 10.151 | 7.572 | 9.433 | 4.097 | 2.761 | 2.007 | -0.245 | 3.482 | -6.192 |
| sf15 | 14.304 | 14.190 | 11.431 | 11.846 | 0.738 | -1.499 | 6.134 | -1.962 | -5.861 | 0.556 | 11.453 | 12.722 | 7.094 | -0.914 | 14.639 | 9.448 | 6.986 | 9.023 | 4.064 | 2.826 | 2.032 | -0.154 | 3.294 | -4.844 |
| sf25 | 14.304 | 14.196 | 11.431 | 11.837 | 0.541 | -1.484 | 6.165 | -1.883 | -5.850 | 0.681 | 11.453 | 12.722 | 7.094 | -0.912 | 14.639 | 9.468 | 6.998 | 9.056 | 4.049 | 2.772 | 2.072 | -0.140 | 3.281 | -4.830 |
| sf3 | 14.304 | 14.219 | 11.431 | 11.839 | 0.568 | -1.478 | 6.165 | -1.875 | -5.850 | 0.668 | 11.461 | 12.722 | 7.266 | -0.911 | 14.639 | 9.470 | 7.005 | 9.047 | 4.018 | 2.807 | 2.116 | -0.205 | 3.285 | -4.810 |
| sf2_cz2 | 14.345 | 14.190 | 11.628 | 11.981 | 0.568 | -1.492 | 6.357 | -1.924 | -5.850 | 0.661 | 11.453 | 12.736 | 7.468 | -0.912 | 14.700 | 9.571 | 7.031 | 9.141 | 4.148 | 2.899 | 2.081 | -0.112 | 3.363 | -5.131 |
| sf2_ff1 | 14.366 | 14.239 | 11.681 | 11.924 | 0.775 | -1.492 | 6.358 | -1.940 | -5.850 | 0.661 | 11.343 | 12.835 | 7.795 | -0.912 | 14.792 | 9.586 | 7.127 | 9.137 | 4.162 | 2.816 | 2.045 | -0.257 | 3.293 | -5.055 |
| sf2_ev48 | 14.216 | 14.190 | 11.349 | 11.720 | 0.729 | -1.488 | 5.959 | -2.023 | -5.812 | 0.605 | 11.647 | 12.657 | 6.799 | -0.882 | 14.639 | 9.425 | 6.932 | 8.900 | 4.129 | 2.885 | 2.020 | -0.272 | 3.255 | -4.795 |
| sf2_s3 | 14.304 | 14.190 | 11.431 | 11.946 | 0.775 | -1.490 | 6.217 | -1.940 | -5.850 | 0.661 | 11.229 | 12.722 | 7.094 | -0.912 | 14.639 | 9.468 | 7.012 | 9.024 | 4.060 | 2.874 | 2.045 | -0.259 | 3.318 | -4.823 |

sf2: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
ab4: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B, ireland_4g:train_A)
sf15: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
sf25: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
sf3: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
sf2_cz2: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
sf2_ff1: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
sf2_ev48: above the best competitor in 20/24 scenarios (not in: norway_3g:train, norway_3g:ferry, belgium_4g:train, ireland_4g:train_B)
sf2_s3: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)

## sf2 minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.635 | [+1.489, +1.789] | 750/879 | 6.8e-81 | 4.2e-112 | BETTER |
| pooled | bola | +0.811 | [+0.649, +0.949] | 670/879 | 2.3e-25 | 8.5e-68 | BETTER |
| pooled | dashjs_dynamic | +2.115 | [+1.946, +2.279] | 817/879 | 4.8e-101 | 4e-129 | BETTER |
| pooled | bba0 | +9.167 | [+8.273, +10.094] | 726/879 | 3.6e-71 | 5.1e-102 | BETTER |
| pooled | hlsjs | +3.853 | [+3.323, +4.410] | 714/879 | 3.9e-39 | 3e-91 | BETTER |
| pooled | festive | +4.660 | [+4.275, +5.031] | 774/879 | 6.3e-99 | 2.9e-112 | BETTER |
| pooled | robustmpc | +0.788 | [+0.628, +0.923] | 739/879 | 1.5e-23 | 2.7e-84 | BETTER |
| pooled | pensieve_v12 | +1.623 | [+1.348, +1.927] | 679/879 | 4.9e-26 | 1.1e-53 | BETTER |
| pooled | pensieve_ctrl13 | +1.666 | [+1.373, +1.974] | 685/879 | 6.5e-26 | 7.3e-52 | BETTER |
| easy | dashjs_throughput | +1.084 | [+0.803, +1.363] | 31/37 | 7.5e-09 | 2.6e-08 | BETTER |
| easy | bola | +1.988 | [+1.596, +2.398] | 37/37 | 1.8e-11 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.469 | [+2.014, +2.921] | 36/37 | 1.5e-12 | 5.6e-11 | BETTER |
| easy | bba0 | +0.506 | [+0.185, +0.833] | 30/37 | 0.0047 | 0.0034 | BETTER |
| easy | hlsjs | +2.194 | [+1.350, +3.110] | 26/37 | 3.5e-05 | 8.3e-05 | BETTER |
| easy | festive | +11.770 | [+10.721, +12.762] | 37/37 | 3.1e-22 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.489 | [+1.190, +1.788] | 36/37 | 1.8e-11 | 9e-11 | BETTER |
| easy | pensieve_v12 | +1.543 | [+0.678, +2.543] | 29/37 | 0.0033 | 0.00022 | BETTER |
| easy | pensieve_ctrl13 | +1.396 | [+0.553, +2.335] | 27/37 | 0.0047 | 0.0021 | BETTER |
| medium | dashjs_throughput | +1.619 | [+1.442, +1.813] | 429/507 | 1.5e-50 | 6.5e-63 | BETTER |
| medium | bola | +0.901 | [+0.671, +1.083] | 393/507 | 3.3e-16 | 5.1e-43 | BETTER |
| medium | dashjs_dynamic | +2.218 | [+1.975, +2.442] | 475/507 | 5.3e-59 | 3.5e-76 | BETTER |
| medium | bba0 | +9.491 | [+8.306, +10.738] | 414/507 | 7.9e-43 | 3.4e-59 | BETTER |
| medium | hlsjs | +3.886 | [+3.230, +4.575] | 402/507 | 4e-26 | 9.3e-50 | BETTER |
| medium | festive | +5.278 | [+4.765, +5.783] | 448/507 | 1.7e-68 | 1e-67 | BETTER |
| medium | robustmpc | +0.778 | [+0.552, +0.955] | 424/507 | 2e-13 | 1.4e-47 | BETTER |
| medium | pensieve_v12 | +1.719 | [+1.317, +2.149] | 367/507 | 7.1e-15 | 1.8e-24 | BETTER |
| medium | pensieve_ctrl13 | +1.728 | [+1.323, +2.157] | 373/507 | 4.6e-15 | 3.7e-22 | BETTER |
| hard | dashjs_throughput | +1.721 | [+1.453, +1.998] | 290/335 | 3.9e-29 | 3.8e-46 | BETTER |
| hard | bola | +0.545 | [+0.328, +0.748] | 240/335 | 1e-06 | 2.3e-19 | BETTER |
| hard | dashjs_dynamic | +1.920 | [+1.659, +2.178] | 306/335 | 1.2e-36 | 3.2e-49 | BETTER |
| hard | bba0 | +9.633 | [+8.184, +11.131] | 282/335 | 4.7e-30 | 2.9e-43 | BETTER |
| hard | hlsjs | +3.986 | [+3.052, +5.079] | 286/335 | 8.3e-14 | 1.8e-40 | BETTER |
| hard | festive | +2.941 | [+2.417, +3.471] | 289/335 | 2.4e-23 | 1.6e-39 | BETTER |
| hard | robustmpc | +0.726 | [+0.469, +0.943] | 279/335 | 1.3e-08 | 8.6e-33 | BETTER |
| hard | pensieve_v12 | +1.488 | [+1.085, +1.916] | 283/335 | 1e-11 | 6.9e-29 | BETTER |
| hard | pensieve_ctrl13 | +1.601 | [+1.147, +2.062] | 285/335 | 3.2e-11 | 2.6e-31 | BETTER |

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
| sf2 | 3.672 | 2.455 | -1.615 | -11.191 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| ab4 | 3.756 | 2.489 | -1.798 | -12.124 |
| sf15 | 3.671 | 2.455 | -1.615 | -11.180 |
| sf25 | 3.672 | 2.475 | -1.669 | -11.192 |
| sf3 | 3.669 | 2.475 | -1.690 | -11.223 |
| sf2_cz2 | 3.727 | 2.589 | -1.681 | -11.310 |
| sf2_ff1 | 3.724 | 2.460 | -1.690 | -11.323 |
| sf2_ev48 | 3.659 | 2.527 | -1.635 | -11.082 |
| sf2_s3 | 3.683 | 2.452 | -1.669 | -11.135 |

sf2 CVaR10 minus each competitor's: dashjs_throughput +3.813, bola -0.232, dashjs_dynamic +3.115, bba0 +36.876, hlsjs +13.198, festive +1.053, robustmpc -0.812, pensieve_v12 +4.366, pensieve_ctrl13 +4.897

## Every benchmark metric, pooled (mean per session; last columns: sf2 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | sf2 | E | ab4 | sf15 | sf25 | sf3 | sf2_cz2 | sf2_ff1 | sf2_ev48 | sf2_s3 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.672 | 3.785 | 3.756 | 3.671 | 3.672 | 3.669 | 3.727 | 3.724 | 3.659 | 3.683 | +0.788 | 1.1e-84 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 5.056 | 5.497 | 5.365 | 5.050 | 5.064 | 5.075 | 5.138 | 5.151 | 5.002 | 5.075 | +0.768 | 7.2e-102 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -0.352 | -1.189 | -0.918 | -0.337 | -0.371 | -0.417 | -0.372 | -0.421 | -0.241 | -0.360 | +0.847 | 4.7e-61 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.068 | 2.073 | 2.062 | 2.064 | 2.070 | 2.073 | 2.077 | 2.068 | 2.039 | 2.071 | +0.119 | 1.7e-56 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.563 | 8.862 | 8.712 | 8.548 | 8.612 | 8.683 | 8.641 | 8.581 | 8.507 | 8.596 | +0.800 | 6.7e-89 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.910 | 2.916 | 2.901 | 2.907 | 2.915 | 2.926 | 2.915 | 2.898 | 2.906 | 2.911 | +0.136 | 1.9e-75 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.156 | 6.741 | 6.551 | 6.146 | 6.171 | 6.191 | 6.220 | 6.254 | 6.097 | 6.171 | +0.988 | 3e-133 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.577 | 0.641 | 0.617 | 0.574 | 0.582 | 0.587 | 0.583 | 0.582 | 0.565 | 0.579 | +0.100 | 7.1e-134 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 55.7% | 58.6% | 57.3% | 55.4% | 56.5% | 57.7% | 56.0% | 55.7% | 55.3% | 55.8% | +0.054 | 3.2e-51 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 4.130 | 5.499 | 5.068 | 4.106 | 4.157 | 4.219 | 4.238 | 4.304 | 3.952 | 4.157 | +0.593 | 0.0018 | worse |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.642 | 0.999 | 0.843 | 0.631 | 0.659 | 0.673 | 0.672 | 0.691 | 0.592 | 0.670 | +0.042 | 0.084 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 30.3% | 46.8% | 46.8% | 29.6% | 30.8% | 31.3% | 32.7% | 33.9% | 27.9% | 30.3% | +0.015 | 0.3 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.015 | 0.021 | 0.019 | 0.015 | 0.015 | 0.015 | 0.015 | 0.016 | 0.014 | 0.015 | +0.002 | 0.0018 | worse |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 6.9e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.635 | 10.453 | 10.365 | 10.647 | 10.705 | 10.751 | 10.251 | 10.414 | 11.243 | 10.510 | +3.461 | 1.3e-83 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.590 | 0.615 | 0.594 | 0.589 | 0.596 | 0.600 | 0.564 | 0.579 | 0.602 | 0.585 | +0.228 | 1.2e-107 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.156 | 6.741 | 6.551 | 6.146 | 6.171 | 6.191 | 6.220 | 6.254 | 6.097 | 6.171 | +0.988 | 3e-133 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.894 | 2.341 | 2.200 | 1.886 | 1.903 | 1.923 | 1.929 | 1.951 | 1.836 | 1.903 | -0.028 | 6.6e-28 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.590 | 0.615 | 0.594 | 0.589 | 0.596 | 0.600 | 0.564 | 0.579 | 0.602 | 0.585 | +0.228 | 1.2e-107 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.167 | 3.251 | 3.207 | 3.163 | 3.176 | 3.191 | 3.181 | 3.169 | 3.156 | 3.172 | +0.164 | 1.7e-83 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.340 | 4.197 | 4.243 | 4.344 | 4.334 | 4.329 | 4.325 | 4.316 | 4.358 | 4.332 | -0.011 | 2.6e-14 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.196 | 0.305 | 0.258 | 0.193 | 0.201 | 0.206 | 0.206 | 0.211 | 0.181 | 0.205 | +0.013 | 0.058 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.591 | 4.324 | 4.291 | 3.573 | 3.565 | 3.609 | 3.667 | 3.722 | 3.478 | 3.523 | -0.140 | 3.2e-36 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.018 | 3.533 | 3.449 | 3.011 | 3.021 | 3.033 | 3.111 | 3.106 | 2.928 | 3.024 | +0.714 | 1.9e-19 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 13.0% | 13.0% | 13.0% | 12.9% | 13.0% | 13.0% | 13.0% | 13.0% | 13.8% | 13.0% | +0.011 | 2.3e-18 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.675 | 1.849 | 1.840 | 1.665 | 1.678 | 1.684 | 1.715 | 1.745 | 1.637 | 1.680 | +0.284 | 2.7e-66 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.877 | 3.785 | 3.768 | 3.861 | 3.901 | 3.952 | 3.638 | 3.807 | 4.256 | 3.800 | +2.716 | 7.2e-102 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 150.966 | 165.317 | 160.650 | 150.723 | 151.340 | 151.842 | 152.550 | 153.380 | 149.534 | 151.334 | +24.240 | 3e-133 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.334 | 10.756 | 10.952 | 11.364 | 11.298 | 11.255 | 11.268 | 11.278 | 11.446 | 11.314 | -0.436 | 4.2e-104 | worse |
| decision time ms | 0.020 | 0.025 | 0.027 | 0.019 | 0.022 | 0.026 | 2.111 | 0.582 | 0.579 | 25.229 | 25.087 | 25.271 | 25.296 | 25.303 | 25.182 | 25.225 | 25.178 | 25.303 | 25.210 | +23.118 | 5.6e-144 | worse |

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
| ab4 | 4.957 / 0.370 / 3.53 | 0.938 / 0.278 / 1.59 | 5.285 / 0.344 / 5.30 | 3.977 / 0.539 / 5.97 |
| sf15 | 4.655 / 0.260 / 3.23 | 0.834 / 0.278 / 1.54 | 5.069 / 0.278 / 4.90 | 3.942 / 0.307 / 4.64 |
| sf2 | 4.670 / 0.247 / 3.22 | 0.836 / 0.278 / 1.54 | 5.072 / 0.289 / 4.93 | 3.940 / 0.317 / 4.67 |
| sf25 | 4.649 / 0.274 / 3.34 | 0.836 / 0.278 / 1.54 | 5.087 / 0.289 / 4.93 | 3.942 / 0.322 / 4.70 |
| sf3 | 4.652 / 0.288 / 3.38 | 0.845 / 0.278 / 1.54 | 5.093 / 0.289 / 4.97 | 3.933 / 0.327 / 4.78 |
| sf2_cz2 | 4.769 / 0.288 / 3.34 | 0.855 / 0.278 / 1.54 | 5.140 / 0.289 / 4.95 | 3.996 / 0.347 / 4.82 |
| sf2_ff1 | 4.826 / 0.274 / 3.23 | 0.874 / 0.278 / 1.56 | 5.098 / 0.300 / 5.34 | 3.987 / 0.366 / 4.87 |
| sf2_ev48 | 4.575 / 0.233 / 3.22 | 0.849 / 0.222 / 1.32 | 4.989 / 0.244 / 4.81 | 3.943 / 0.302 / 4.47 |
| sf2_s3 | 4.692 / 0.247 / 3.22 | 0.829 / 0.278 / 1.56 | 5.136 / 0.289 / 4.79 | 3.947 / 0.317 / 4.73 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| ab4 | 3.756 | 12.461 | 4.861 | 1.123 | 20/24 | 4 | 37 | 2 |
| sf15 | 3.671 | 11.998 | 4.708 | 1.182 | 19/24 | 7 | 26 | 5 |
| sf2 | 3.672 | 12.008 | 4.708 | 1.182 | 20/24 | 6 | 26 | 5 |
| sf25 | 3.672 | 12.009 | 4.702 | 1.194 | 20/24 | 7 | 28 | 2 |
| sf3 | 3.669 | 12.013 | 4.689 | 1.203 | 20/24 | 6 | 29 | 2 |
| sf2_cz2 | 3.727 | 12.078 | 4.780 | 1.211 | 20/24 | 5 | 29 | 2 |
| sf2_ff1 | 3.724 | 12.115 | 4.794 | 1.179 | 20/24 | 5 | 29 | 4 |
| sf2_ev48 | 3.659 | 11.973 | 4.711 | 1.149 | 20/24 | 8 | 24 | 4 |
| sf2_s3 | 3.683 | 12.008 | 4.715 | 1.203 | 20/24 | 6 | 26 | 5 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ab4 | sf15 | sf2 | sf25 | sf3 | sf2_cz2 | sf2_ff1 | sf2_ev48 | sf2_s3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 5.068 | 4.106 | 4.130 | 4.157 | 4.219 | 4.238 | 4.304 | 3.952 | 4.157 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.843 | 0.631 | 0.642 | 0.659 | 0.673 | 0.672 | 0.691 | 0.592 | 0.670 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.468 | 0.296 | 0.303 | 0.308 | 0.313 | 0.327 | 0.339 | 0.279 | 0.303 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 4.291 | 3.573 | 3.591 | 3.565 | 3.609 | 3.667 | 3.722 | 3.478 | 3.523 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.365 | 10.647 | 10.635 | 10.705 | 10.751 | 10.251 | 10.414 | 11.243 | 10.510 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.594 | 0.589 | 0.590 | 0.596 | 0.600 | 0.564 | 0.579 | 0.602 | 0.585 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.768 | 3.861 | 3.877 | 3.901 | 3.952 | 3.638 | 3.807 | 4.256 | 3.800 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.551 | 6.146 | 6.156 | 6.171 | 6.191 | 6.220 | 6.254 | 6.097 | 6.171 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.901 | 2.907 | 2.910 | 2.915 | 2.926 | 2.915 | 2.898 | 2.906 | 2.911 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.918 | -0.337 | -0.352 | -0.371 | -0.417 | -0.372 | -0.421 | -0.241 | -0.360 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.062 | 2.064 | 2.068 | 2.070 | 2.073 | 2.077 | 2.068 | 2.039 | 2.071 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.162 | 3.082 | 3.081 | 3.076 | 3.069 | 3.163 | 3.145 | 3.057 | 3.099 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 1.974 | 1.904 | 1.900 | 1.885 | 1.870 | 2.036 | 1.987 | 1.853 | 1.930 |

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

### all / ab4: failed checks

* scenario norway_3g:train: -1.491 vs best competitor -1.244
* scenario belgium_4g:train: 8.725 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.245 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.192 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.364 (p 1.4e-21)
* secondary, significantly worse: rebuffer s vs festive: +1.260 (p 2e-14)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.531 (p 1e-23)
* secondary, significantly worse: stall events vs bola: +0.177 (p 3.5e-13)
* secondary, significantly worse: stall events vs festive: +0.104 (p 4.4e-07)
* secondary, significantly worse: stall events vs robustmpc: +0.243 (p 7.9e-20)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.056 (p 0.00015)
* secondary, significantly worse: sessions with a stall vs bola: +0.188 (p 3.3e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.148 (p 1.3e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.083 (p 2.2e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.242 (p 1.1e-36)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.180 (p 7.9e-24)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.126 (p 1.1e-13)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.077 (p 1.6e-06)
* secondary, significantly worse: longest stall s vs bola: +1.186 (p 3.3e-24)
* secondary, significantly worse: longest stall s vs festive: +1.355 (p 3.6e-18)
* secondary, significantly worse: longest stall s vs robustmpc: +0.561 (p 4e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.499 (p 2.1e-91)
* secondary, significantly worse: switches vs hlsjs: +8.115 (p 1.3e-129)
* secondary, significantly worse: switches vs festive: +6.940 (p 3.3e-137)
* secondary, significantly worse: switches vs robustmpc: +3.191 (p 2.2e-67)
* secondary, significantly worse: switches vs pensieve_v12: +1.834 (p 5.6e-29)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.576 (p 1.6e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.221 (p 2.6e-100)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.456 (p 5.3e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.545 (p 5.1e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.232 (p 1.9e-91)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.214 (p 1.8e-79)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.199 (p 1.2e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.207 (p 7.5e-78)
* secondary, significantly worse: oscillations vs hlsjs: +3.656 (p 6.7e-121)
* secondary, significantly worse: oscillations vs festive: +3.568 (p 2.6e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.606 (p 4.9e-95)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.493 (p 4.8e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.241 (p 0.00015)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.211 (p 1.6e-11)
* secondary, significantly worse: QoE mu 50 vs bola: -0.051 (p 9.2e-16)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.076 (p 0.21)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.61)

### all / sf15: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.499 vs best competitor -1.244
* scenario norway_3g:car: 0.556 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* scenario belgium_4g:train: 7.094 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.154 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.402 (p 0.049)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.570 (p 0.0066)
* secondary, significantly worse: sessions with a stall vs festive: +0.071 (p 1.8e-06)
* secondary, significantly worse: longest stall s vs bola: +0.467 (p 4.3e-05)
* secondary, significantly worse: longest stall s vs festive: +0.636 (p 0.0005)
* secondary, significantly worse: switches vs dashjs_throughput: +3.782 (p 9.9e-110)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.358 (p 0.025)
* secondary, significantly worse: switches vs hlsjs: +8.397 (p 5.9e-135)
* secondary, significantly worse: switches vs festive: +7.222 (p 1.1e-139)
* secondary, significantly worse: switches vs robustmpc: +3.473 (p 6.3e-84)
* secondary, significantly worse: switches vs pensieve_v12: +2.116 (p 6.9e-42)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.858 (p 7.1e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.216 (p 4.5e-110)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.451 (p 5.2e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.539 (p 1.2e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.227 (p 6.9e-107)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.209 (p 2.1e-84)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.194 (p 1.7e-66)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.300 (p 8.2e-84)
* secondary, significantly worse: oscillations vs hlsjs: +3.750 (p 4.2e-127)
* secondary, significantly worse: oscillations vs festive: +3.661 (p 9.9e-127)
* secondary, significantly worse: oscillations vs robustmpc: +2.700 (p 5.1e-101)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.586 (p 2.4e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.334 (p 1.7e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.155 (p 1.8e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.615 (p 2.5e-48)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.299 (p 0.32)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.032 (p 0.18)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.016 (p 0.19)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.008 (p 0.59)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.31)

### all / sf2: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.492 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* scenario belgium_4g:train: 7.094 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.163 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.426 (p 0.021)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.593 (p 0.0018)
* secondary, significantly worse: sessions with a stall vs festive: +0.077 (p 1.7e-07)
* secondary, significantly worse: longest stall s vs bola: +0.485 (p 9.4e-06)
* secondary, significantly worse: longest stall s vs festive: +0.654 (p 0.00021)
* secondary, significantly worse: switches vs dashjs_throughput: +3.769 (p 4.9e-109)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.346 (p 0.032)
* secondary, significantly worse: switches vs hlsjs: +8.385 (p 6.6e-135)
* secondary, significantly worse: switches vs festive: +7.209 (p 2.8e-139)
* secondary, significantly worse: switches vs robustmpc: +3.461 (p 1.7e-83)
* secondary, significantly worse: switches vs pensieve_v12: +2.104 (p 4.1e-41)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.845 (p 3.3e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.217 (p 1.1e-110)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.452 (p 5.2e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.541 (p 1.2e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.228 (p 1.1e-107)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.210 (p 5.4e-85)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.196 (p 8.6e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.316 (p 3.8e-84)
* secondary, significantly worse: oscillations vs hlsjs: +3.766 (p 2.9e-127)
* secondary, significantly worse: oscillations vs festive: +3.677 (p 3.9e-127)
* secondary, significantly worse: oscillations vs robustmpc: +2.716 (p 8.5e-102)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.602 (p 1.5e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.350 (p 7.7e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.145 (p 7.6e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.606 (p 1.6e-47)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.322 (p 0.21)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.042 (p 0.086)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.023 (p 0.058)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.015 (p 0.3)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.001 (p 0.6)

### all / sf25: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.031
* scenario norway_3g:train: -1.484 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* scenario belgium_4g:train: 7.094 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.140 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.454 (p 0.0057)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.621 (p 0.0005)
* secondary, significantly worse: stall events vs robustmpc: +0.059 (p 0.016)
* secondary, significantly worse: sessions with a stall vs bola: +0.028 (p 0.02)
* secondary, significantly worse: sessions with a stall vs festive: +0.083 (p 3.1e-08)
* secondary, significantly worse: longest stall s vs bola: +0.460 (p 2e-05)
* secondary, significantly worse: longest stall s vs festive: +0.628 (p 0.00038)
* secondary, significantly worse: switches vs dashjs_throughput: +3.840 (p 2.9e-109)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.416 (p 0.016)
* secondary, significantly worse: switches vs hlsjs: +8.455 (p 7.2e-135)
* secondary, significantly worse: switches vs festive: +7.280 (p 1.9e-139)
* secondary, significantly worse: switches vs robustmpc: +3.531 (p 5.6e-85)
* secondary, significantly worse: switches vs pensieve_v12: +2.174 (p 2.1e-42)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.916 (p 2.4e-35)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.223 (p 3.7e-112)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.458 (p 4.5e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.546 (p 8.5e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.234 (p 4.5e-109)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.216 (p 3.2e-86)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.201 (p 2.8e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.340 (p 7.7e-85)
* secondary, significantly worse: oscillations vs hlsjs: +3.790 (p 1.9e-127)
* secondary, significantly worse: oscillations vs festive: +3.701 (p 1.9e-127)
* secondary, significantly worse: oscillations vs robustmpc: +2.739 (p 1.8e-102)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.626 (p 5.7e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.374 (p 7.7e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.130 (p 1.5e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.590 (p 1.9e-46)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.350 (p 0.099)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.020 (p 0.16)

### all / sf3: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.461 vs best competitor 11.464
* scenario belgium_4g:train: 7.266 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.205 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.516 (p 0.00035)
* secondary, significantly worse: rebuffer s vs festive: +0.412 (p 0.024)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.683 (p 9.8e-06)
* secondary, significantly worse: stall events vs robustmpc: +0.074 (p 0.0026)
* secondary, significantly worse: sessions with a stall vs bola: +0.033 (p 0.0076)
* secondary, significantly worse: sessions with a stall vs festive: +0.088 (p 7.8e-09)
* secondary, significantly worse: longest stall s vs bola: +0.504 (p 6.2e-07)
* secondary, significantly worse: longest stall s vs festive: +0.672 (p 2.5e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.885 (p 4.1e-110)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.462 (p 0.011)
* secondary, significantly worse: switches vs hlsjs: +8.501 (p 8.4e-135)
* secondary, significantly worse: switches vs festive: +7.325 (p 7e-140)
* secondary, significantly worse: switches vs robustmpc: +3.577 (p 2.2e-85)
* secondary, significantly worse: switches vs pensieve_v12: +2.220 (p 7.7e-43)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.961 (p 2.2e-36)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.226 (p 3e-113)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.461 (p 3.2e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.550 (p 4e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.237 (p 3.1e-110)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.219 (p 1.1e-86)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.205 (p 6.6e-71)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.391 (p 3.2e-87)
* secondary, significantly worse: oscillations vs hlsjs: +3.841 (p 7.3e-128)
* secondary, significantly worse: oscillations vs festive: +3.752 (p 8.2e-128)
* secondary, significantly worse: oscillations vs robustmpc: +2.791 (p 2.8e-104)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.677 (p 2.2e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.425 (p 4.2e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.110 (p 9.3e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.570 (p 6.2e-45)
* secondary, worse mean (n.s.): stall events vs bola: +0.008 (p 0.46)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.025 (p 0.084)

### all / sf2_cz2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.492 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* scenario belgium_4g:train: 7.468 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.112 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.535 (p 0.00099)
* secondary, significantly worse: rebuffer s vs festive: +0.431 (p 0.029)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.702 (p 1.8e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.073 (p 0.002)
* secondary, significantly worse: sessions with a stall vs bola: +0.047 (p 0.00026)
* secondary, significantly worse: sessions with a stall vs festive: +0.101 (p 6.3e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.039 (p 0.0072)
* secondary, significantly worse: longest stall s vs bola: +0.562 (p 1.5e-07)
* secondary, significantly worse: longest stall s vs festive: +0.731 (p 1e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.386 (p 3.8e-95)
* secondary, significantly worse: switches vs hlsjs: +8.001 (p 4.9e-133)
* secondary, significantly worse: switches vs festive: +6.826 (p 1.3e-138)
* secondary, significantly worse: switches vs robustmpc: +3.077 (p 4.4e-70)
* secondary, significantly worse: switches vs pensieve_v12: +1.720 (p 8.7e-30)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.462 (p 5.1e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.191 (p 7.6e-98)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.426 (p 1.1e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.514 (p 1.8e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.202 (p 1.8e-93)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.183 (p 8.4e-76)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.169 (p 4e-60)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.077 (p 3.5e-73)
* secondary, significantly worse: oscillations vs hlsjs: +3.527 (p 9.2e-123)
* secondary, significantly worse: oscillations vs festive: +3.438 (p 1.5e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.477 (p 5.6e-92)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.363 (p 5.1e-06)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.111 (p 0.0056)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.081 (p 0.00071)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.541 (p 6.7e-40)
* secondary, worse mean (n.s.): stall events vs bola: +0.007 (p 0.49)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.007 (p 0.64)

### all / sf2_ff1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.116
* scenario norway_3g:train: -1.492 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.343 vs best competitor 11.464
* scenario belgium_4g:train: 7.795 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.257 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.601 (p 3.3e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.497 (p 0.0073)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.768 (p 2.3e-06)
* secondary, significantly worse: stall events vs robustmpc: +0.091 (p 0.00021)
* secondary, significantly worse: sessions with a stall vs bola: +0.059 (p 1e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.114 (p 1.3e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.051 (p 0.00071)
* secondary, significantly worse: longest stall s vs bola: +0.617 (p 1.8e-09)
* secondary, significantly worse: longest stall s vs festive: +0.786 (p 2.5e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.548 (p 4.5e-100)
* secondary, significantly worse: switches vs hlsjs: +8.164 (p 1.1e-132)
* secondary, significantly worse: switches vs festive: +6.989 (p 4.2e-138)
* secondary, significantly worse: switches vs robustmpc: +3.240 (p 2.2e-73)
* secondary, significantly worse: switches vs pensieve_v12: +1.883 (p 1.8e-34)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.625 (p 1.2e-27)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.206 (p 9.4e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.441 (p 1.9e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.530 (p 1.1e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.217 (p 3.2e-95)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.199 (p 1.7e-80)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.184 (p 9.3e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.246 (p 2.8e-79)
* secondary, significantly worse: oscillations vs hlsjs: +3.695 (p 4e-124)
* secondary, significantly worse: oscillations vs festive: +3.606 (p 2e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.645 (p 4.9e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.531 (p 1.5e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.280 (p 2.4e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.047 (p 0.021)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.507 (p 8.5e-34)
* secondary, worse mean (n.s.): stall events vs bola: +0.025 (p 0.19)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.019 (p 0.17)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.125 (p 0.18)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.012 (p 0.098)

### all / sf2_ev48: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* scenario norway_3g:tram per-session vs bola: won 43/107, median -0.018
* scenario norway_3g:train: -1.488 vs best competitor -1.244
* scenario norway_3g:ferry: -2.023 vs best competitor -2.003
* scenario belgium_4g:train: 6.799 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.272 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.053 (p 0.00019)
* secondary, significantly worse: longest stall s vs bola: +0.373 (p 0.0038)
* secondary, significantly worse: longest stall s vs festive: +0.541 (p 0.0058)
* secondary, significantly worse: switches vs dashjs_throughput: +4.378 (p 3.9e-115)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.954 (p 8.3e-06)
* secondary, significantly worse: switches vs hlsjs: +8.993 (p 1.7e-135)
* secondary, significantly worse: switches vs festive: +7.818 (p 5.7e-141)
* secondary, significantly worse: switches vs robustmpc: +4.069 (p 2.4e-95)
* secondary, significantly worse: switches vs pensieve_v12: +2.712 (p 1e-58)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.454 (p 1.1e-49)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.229 (p 4.4e-113)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.464 (p 1.7e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.553 (p 6.9e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.240 (p 8.7e-111)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.222 (p 2.5e-89)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.207 (p 1.6e-72)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.695 (p 2.6e-91)
* secondary, significantly worse: oscillations vs hlsjs: +4.144 (p 2.2e-128)
* secondary, significantly worse: oscillations vs festive: +4.056 (p 2.8e-128)
* secondary, significantly worse: oscillations vs robustmpc: +3.094 (p 4.8e-107)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.981 (p 6.7e-22)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.729 (p 6.6e-15)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.204 (p 4.5e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.664 (p 1.1e-54)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.249 (p 0.56)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.145 (p 0.99)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.416 (p 0.47)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.35)

### all / sf2_s3: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.490 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.229 vs best competitor 11.464
* scenario belgium_4g:train: 7.094 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.259 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.454 (p 0.0036)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.621 (p 0.00092)
* secondary, significantly worse: stall events vs robustmpc: +0.071 (p 0.0045)
* secondary, significantly worse: sessions with a stall vs festive: +0.077 (p 1.6e-07)
* secondary, significantly worse: longest stall s vs bola: +0.418 (p 7.4e-06)
* secondary, significantly worse: longest stall s vs festive: +0.587 (p 0.00063)
* secondary, significantly worse: switches vs dashjs_throughput: +3.644 (p 1.5e-105)
* secondary, significantly worse: switches vs hlsjs: +8.259 (p 7e-135)
* secondary, significantly worse: switches vs festive: +7.084 (p 3.3e-139)
* secondary, significantly worse: switches vs robustmpc: +3.336 (p 1e-80)
* secondary, significantly worse: switches vs pensieve_v12: +1.978 (p 9.6e-38)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.720 (p 1.3e-29)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.211 (p 7.6e-108)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.447 (p 5.3e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.535 (p 1.2e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.222 (p 1.5e-105)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.204 (p 6.8e-82)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.190 (p 2.7e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.239 (p 8.6e-81)
* secondary, significantly worse: oscillations vs hlsjs: +3.688 (p 8e-127)
* secondary, significantly worse: oscillations vs festive: +3.600 (p 8e-127)
* secondary, significantly worse: oscillations vs robustmpc: +2.638 (p 4.1e-100)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.524 (p 1.3e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.273 (p 2.6e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.130 (p 9.5e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.591 (p 3.4e-46)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.350 (p 0.21)
* secondary, worse mean (n.s.): stall events vs bola: +0.005 (p 0.68)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.023 (p 0.058)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.015 (p 0.31)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.221 (p 0.12)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| ab4 | 3.977 | 11.588 | 5.465 | 1.161 | 8/10 | 3 | 39 | 3 |
| sf15 | 3.942 | 11.045 | 5.324 | 1.323 | 9/10 | 3 | 28 | 3 |
| sf2 | 3.940 | 11.059 | 5.323 | 1.319 | 9/10 | 2 | 31 | 2 |
| sf25 | 3.942 | 11.059 | 5.321 | 1.325 | 9/10 | 3 | 30 | 1 |
| sf3 | 3.933 | 11.060 | 5.296 | 1.338 | 9/10 | 1 | 33 | 1 |
| sf2_cz2 | 3.996 | 11.149 | 5.414 | 1.325 | 9/10 | 1 | 32 | 2 |
| sf2_ff1 | 3.987 | 11.188 | 5.427 | 1.281 | 9/10 | 1 | 34 | 1 |
| sf2_ev48 | 3.943 | 11.030 | 5.341 | 1.306 | 9/10 | 3 | 28 | 5 |
| sf2_s3 | 3.947 | 11.059 | 5.322 | 1.336 | 9/10 | 2 | 30 | 1 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ab4 | sf15 | sf2 | sf25 | sf3 | sf2_cz2 | sf2_ff1 | sf2_ev48 | sf2_s3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 5.966 | 4.643 | 4.673 | 4.700 | 4.781 | 4.817 | 4.865 | 4.473 | 4.731 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.903 | 0.620 | 0.636 | 0.658 | 0.676 | 0.676 | 0.700 | 0.590 | 0.673 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.539 | 0.307 | 0.317 | 0.322 | 0.327 | 0.347 | 0.366 | 0.302 | 0.317 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 4.720 | 3.695 | 3.720 | 3.670 | 3.729 | 3.820 | 3.857 | 3.566 | 3.668 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 10.937 | 11.110 | 11.092 | 11.173 | 11.220 | 10.664 | 10.914 | 11.508 | 10.941 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.713 | 0.690 | 0.691 | 0.698 | 0.702 | 0.663 | 0.687 | 0.700 | 0.684 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 3.841 | 3.890 | 3.895 | 3.929 | 4.003 | 3.625 | 3.831 | 4.114 | 3.792 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 7.134 | 6.643 | 6.653 | 6.670 | 6.693 | 6.729 | 6.759 | 6.600 | 6.671 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 3.027 | 3.043 | 3.046 | 3.052 | 3.065 | 3.050 | 3.028 | 3.039 | 3.047 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | -1.217 | -0.334 | -0.357 | -0.373 | -0.438 | -0.400 | -0.443 | -0.214 | -0.390 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.271 | 2.284 | 2.287 | 2.290 | 2.294 | 2.297 | 2.286 | 2.266 | 2.291 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.264 | 3.252 | 3.249 | 3.244 | 3.231 | 3.333 | 3.301 | 3.244 | 3.263 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 1.837 | 1.873 | 1.867 | 1.848 | 1.827 | 2.006 | 1.927 | 1.844 | 1.896 |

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

### irish4g / ab4: failed checks

* mean hard vs bola: tie (+0.303, p 0.1)
* scenario ireland_4g:train_B: -0.245 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.192 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.074 (p 1.2e-26)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.161 (p 0.0006)
* secondary, significantly worse: rebuffer s vs festive: +1.976 (p 2.6e-21)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.153 (p 1.9e-28)
* secondary, significantly worse: stall events vs bola: +0.280 (p 1.7e-19)
* secondary, significantly worse: stall events vs festive: +0.231 (p 2.6e-13)
* secondary, significantly worse: stall events vs robustmpc: +0.337 (p 8e-24)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.088 (p 2.1e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.269 (p 3.1e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.214 (p 2.3e-22)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.147 (p 3.9e-12)
* secondary, significantly worse: sessions with a stall vs festive: +0.344 (p 4.8e-42)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.256 (p 2.4e-28)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.147 (p 5e-11)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.090 (p 2.7e-05)
* secondary, significantly worse: longest stall s vs bola: +1.790 (p 9.4e-27)
* secondary, significantly worse: longest stall s vs festive: +1.946 (p 2.9e-23)
* secondary, significantly worse: switches vs dashjs_throughput: +3.422 (p 2.9e-62)
* secondary, significantly worse: switches vs hlsjs: +8.659 (p 1e-89)
* secondary, significantly worse: switches vs festive: +7.532 (p 1.4e-94)
* secondary, significantly worse: switches vs robustmpc: +3.275 (p 3.1e-47)
* secondary, significantly worse: switches vs pensieve_v12: +2.171 (p 1.9e-26)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.566 (p 7e-40)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.268 (p 8.5e-71)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.561 (p 1.5e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.658 (p 2.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.283 (p 9.6e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.286 (p 2.8e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.300 (p 1.5e-70)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.137 (p 7.6e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.722 (p 1.9e-83)
* secondary, significantly worse: oscillations vs festive: +3.651 (p 4.1e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.654 (p 9e-66)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.775 (p 2.5e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.859 (p 5.9e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.215 (p 2.2e-06)
* secondary, significantly worse: QoE mu 50 vs bola: -0.594 (p 3.8e-05)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.208 (p 8.3e-12)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.030 (p 0.011)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +1.039 (p 0.5)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.024 (p 0.078)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.013 (p 0.29)

### irish4g / sf15: failed checks

* mean easy vs bba0: tie (+0.417, p 0.057)
* per-session easy vs bba0: won 20/26, median +0.301, p 0.055
* scenario ireland_4g:train_B: -0.154 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.750 (p 0.00027)
* secondary, significantly worse: rebuffer s vs festive: +0.653 (p 0.0069)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.830 (p 0.00019)
* secondary, significantly worse: sessions with a stall vs bola: +0.037 (p 0.011)
* secondary, significantly worse: sessions with a stall vs festive: +0.112 (p 8.2e-10)
* secondary, significantly worse: longest stall s vs bola: +0.766 (p 3.9e-07)
* secondary, significantly worse: longest stall s vs festive: +0.921 (p 5.5e-06)
* secondary, significantly worse: longest stall s vs robustmpc: +0.015 (p 8.1e-22)
* secondary, significantly worse: switches vs dashjs_throughput: +3.595 (p 8e-74)
* secondary, significantly worse: switches vs hlsjs: +8.832 (p 3.7e-92)
* secondary, significantly worse: switches vs festive: +7.705 (p 1.2e-94)
* secondary, significantly worse: switches vs robustmpc: +3.447 (p 6.1e-57)
* secondary, significantly worse: switches vs pensieve_v12: +2.344 (p 1.1e-33)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.739 (p 1.3e-44)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.244 (p 1.3e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.537 (p 1.3e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.635 (p 3.4e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.259 (p 1.3e-75)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.263 (p 1.5e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.277 (p 1.7e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.186 (p 4.4e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.771 (p 1.5e-87)
* secondary, significantly worse: oscillations vs festive: +3.700 (p 2.2e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.703 (p 3.9e-70)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.824 (p 1.3e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.908 (p 3.6e-15)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.184 (p 8.2e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.705 (p 2.6e-33)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.054 (p 0.067)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.16)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.084)

### irish4g / sf2: failed checks

* mean easy vs bba0: tie (+0.431, p 0.05)
* scenario ireland_4g:train_B: -0.163 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.781 (p 6e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.683 (p 0.0025)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.861 (p 2.9e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.069 (p 0.022)
* secondary, significantly worse: sessions with a stall vs bola: +0.047 (p 0.0011)
* secondary, significantly worse: sessions with a stall vs festive: +0.122 (p 2.1e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.034 (p 0.045)
* secondary, significantly worse: longest stall s vs bola: +0.790 (p 5.7e-08)
* secondary, significantly worse: longest stall s vs festive: +0.946 (p 1.5e-06)
* secondary, significantly worse: longest stall s vs robustmpc: +0.039 (p 5.7e-21)
* secondary, significantly worse: switches vs dashjs_throughput: +3.576 (p 4.2e-73)
* secondary, significantly worse: switches vs hlsjs: +8.814 (p 3.8e-92)
* secondary, significantly worse: switches vs festive: +7.686 (p 2.9e-94)
* secondary, significantly worse: switches vs robustmpc: +3.429 (p 1.3e-56)
* secondary, significantly worse: switches vs pensieve_v12: +2.325 (p 4.2e-33)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.720 (p 1.3e-45)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.245 (p 5.6e-76)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.539 (p 1.3e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.636 (p 5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.260 (p 9.8e-76)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.264 (p 7.2e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.278 (p 5.6e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.192 (p 6.3e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.776 (p 2e-87)
* secondary, significantly worse: oscillations vs festive: +3.705 (p 2e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.708 (p 9.1e-70)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.829 (p 1.1e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.914 (p 2e-15)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.174 (p 5.9e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.696 (p 7.7e-33)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.000 (p 0.0012)
* secondary, worse mean (n.s.): stall events vs bola: +0.012 (p 0.49)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.18)

### irish4g / sf25: failed checks

* mean easy vs bba0: tie (+0.431, p 0.05)
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.031
* scenario ireland_4g:train_B: -0.140 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.807 (p 1.2e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.710 (p 0.00092)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.887 (p 1e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.092 (p 0.0025)
* secondary, significantly worse: sessions with a stall vs bola: +0.053 (p 0.00048)
* secondary, significantly worse: sessions with a stall vs festive: +0.127 (p 8.2e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.039 (p 0.024)
* secondary, significantly worse: longest stall s vs bola: +0.740 (p 3.8e-07)
* secondary, significantly worse: longest stall s vs festive: +0.896 (p 7.3e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.658 (p 1.1e-72)
* secondary, significantly worse: switches vs hlsjs: +8.895 (p 5.6e-92)
* secondary, significantly worse: switches vs festive: +7.768 (p 2.1e-94)
* secondary, significantly worse: switches vs robustmpc: +3.510 (p 8.2e-58)
* secondary, significantly worse: switches vs pensieve_v12: +2.407 (p 4e-34)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.802 (p 9.2e-48)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.252 (p 5.4e-77)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.545 (p 1.2e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.643 (p 5.1e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.267 (p 1e-76)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.271 (p 4.9e-70)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.285 (p 4.5e-70)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.225 (p 5.4e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.810 (p 1.4e-87)
* secondary, significantly worse: oscillations vs festive: +3.739 (p 1.2e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.742 (p 1.2e-70)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.863 (p 3.1e-14)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.947 (p 2.1e-15)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.158 (p 5.9e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.679 (p 4.2e-32)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.019 (p 0.0032)
* secondary, worse mean (n.s.): stall events vs bola: +0.034 (p 0.13)

### irish4g / sf3: failed checks

* scenario ireland_4g:train_B: -0.205 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.889 (p 2.2e-07)
* secondary, significantly worse: rebuffer s vs festive: +0.792 (p 6.9e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.969 (p 8.4e-08)
* secondary, significantly worse: stall events vs bola: +0.053 (p 0.02)
* secondary, significantly worse: stall events vs festive: +0.003 (p 0.049)
* secondary, significantly worse: stall events vs robustmpc: +0.110 (p 0.0003)
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.00017)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 2.3e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.012)
* secondary, significantly worse: longest stall s vs bola: +0.799 (p 8.6e-09)
* secondary, significantly worse: longest stall s vs festive: +0.955 (p 1.9e-07)
* secondary, significantly worse: longest stall s vs robustmpc: +0.048 (p 1.6e-18)
* secondary, significantly worse: switches vs dashjs_throughput: +3.705 (p 2.1e-73)
* secondary, significantly worse: switches vs hlsjs: +8.942 (p 5.6e-92)
* secondary, significantly worse: switches vs festive: +7.815 (p 7.2e-95)
* secondary, significantly worse: switches vs robustmpc: +3.558 (p 1e-57)
* secondary, significantly worse: switches vs pensieve_v12: +2.454 (p 2.2e-34)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.849 (p 1.9e-48)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.257 (p 1e-77)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.550 (p 1.1e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.647 (p 3.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.271 (p 5.1e-77)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.275 (p 3.3e-70)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.289 (p 7.6e-71)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.300 (p 1.7e-57)
* secondary, significantly worse: oscillations vs hlsjs: +3.885 (p 4.2e-88)
* secondary, significantly worse: oscillations vs festive: +3.814 (p 4.2e-88)
* secondary, significantly worse: oscillations vs robustmpc: +2.817 (p 3.8e-72)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.937 (p 4.8e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.022 (p 1.2e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.135 (p 4e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.656 (p 5.5e-31)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.040 (p 0.012)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.95)

### irish4g / sf2_cz2: failed checks

* scenario ireland_4g:train_B: -0.112 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.925 (p 7.1e-07)
* secondary, significantly worse: rebuffer s vs festive: +0.827 (p 7.2e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.004 (p 1e-07)
* secondary, significantly worse: stall events vs bola: +0.053 (p 0.019)
* secondary, significantly worse: stall events vs festive: +0.003 (p 0.045)
* secondary, significantly worse: stall events vs robustmpc: +0.110 (p 0.00014)
* secondary, significantly worse: sessions with a stall vs bola: +0.078 (p 1.1e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.153 (p 4.2e-15)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.064 (p 0.00022)
* secondary, significantly worse: longest stall s vs bola: +0.891 (p 8.4e-10)
* secondary, significantly worse: longest stall s vs festive: +1.046 (p 4e-08)
* secondary, significantly worse: longest stall s vs robustmpc: +0.140 (p 1.5e-16)
* secondary, significantly worse: switches vs dashjs_throughput: +3.149 (p 1.5e-62)
* secondary, significantly worse: switches vs hlsjs: +8.386 (p 4.3e-91)
* secondary, significantly worse: switches vs festive: +7.259 (p 4.1e-94)
* secondary, significantly worse: switches vs robustmpc: +3.002 (p 8.1e-47)
* secondary, significantly worse: switches vs pensieve_v12: +1.898 (p 6.1e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.293 (p 3e-36)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.218 (p 7.3e-67)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.511 (p 7.4e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.608 (p 7.4e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.233 (p 1.1e-66)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.236 (p 3.5e-62)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.250 (p 1.5e-64)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.922 (p 1.3e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.507 (p 2.2e-83)
* secondary, significantly worse: oscillations vs festive: +3.436 (p 2.1e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.439 (p 5e-62)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.559 (p 6.2e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.644 (p 1.9e-09)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.099 (p 9.1e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.620 (p 3.1e-27)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.022 (p 0.18)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.001 (p 0.34)

### irish4g / sf2_ff1: failed checks

* scenario ireland_4g:train_B: -0.257 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.973 (p 1.7e-08)
* secondary, significantly worse: rebuffer s vs festive: +0.876 (p 9.7e-06)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.053 (p 6e-09)
* secondary, significantly worse: stall events vs bola: +0.076 (p 0.0041)
* secondary, significantly worse: stall events vs festive: +0.027 (p 0.012)
* secondary, significantly worse: stall events vs robustmpc: +0.134 (p 1.5e-05)
* secondary, significantly worse: sessions with a stall vs bola: +0.097 (p 1.3e-08)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.041 (p 0.017)
* secondary, significantly worse: sessions with a stall vs festive: +0.171 (p 2.7e-17)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.083 (p 8.3e-06)
* secondary, significantly worse: longest stall s vs bola: +0.927 (p 1.4e-11)
* secondary, significantly worse: longest stall s vs festive: +1.083 (p 6.8e-09)
* secondary, significantly worse: longest stall s vs robustmpc: +0.176 (p 3.5e-13)
* secondary, significantly worse: switches vs dashjs_throughput: +3.398 (p 4.8e-68)
* secondary, significantly worse: switches vs hlsjs: +8.636 (p 3.2e-91)
* secondary, significantly worse: switches vs festive: +7.508 (p 3.8e-94)
* secondary, significantly worse: switches vs robustmpc: +3.251 (p 1.5e-50)
* secondary, significantly worse: switches vs pensieve_v12: +2.147 (p 1.7e-29)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.542 (p 4.9e-42)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.241 (p 6.5e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.534 (p 1e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.632 (p 5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.256 (p 6e-70)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.260 (p 3.2e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.274 (p 1.4e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.127 (p 6.5e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.712 (p 6.9e-86)
* secondary, significantly worse: oscillations vs festive: +3.641 (p 2.3e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.644 (p 5.7e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.764 (p 2.4e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.849 (p 6.4e-14)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.069 (p 0.0016)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.590 (p 7.8e-24)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.023 (p 0.0049)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.012 (p 0.073)

### irish4g / sf2_ev48: failed checks

* mean easy vs bba0: tie (+0.401, p 0.068)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.086
* scenario ireland_4g:train_B: -0.272 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.580 (p 0.0043)
* secondary, significantly worse: rebuffer s vs festive: +0.483 (p 0.033)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.660 (p 0.024)
* secondary, significantly worse: sessions with a stall vs bola: +0.032 (p 0.029)
* secondary, significantly worse: sessions with a stall vs festive: +0.107 (p 1.5e-09)
* secondary, significantly worse: longest stall s vs bola: +0.637 (p 8e-05)
* secondary, significantly worse: longest stall s vs festive: +0.792 (p 0.00015)
* secondary, significantly worse: switches vs dashjs_throughput: +3.993 (p 2.5e-76)
* secondary, significantly worse: switches vs hlsjs: +9.231 (p 1.6e-92)
* secondary, significantly worse: switches vs festive: +8.103 (p 4.5e-95)
* secondary, significantly worse: switches vs robustmpc: +3.846 (p 1.3e-61)
* secondary, significantly worse: switches vs pensieve_v12: +2.742 (p 9.6e-40)
* secondary, significantly worse: switches vs pensieve_ctrl13: +3.137 (p 2.9e-53)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.254 (p 1.8e-77)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.548 (p 5.5e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.645 (p 3.4e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.269 (p 1.5e-77)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.273 (p 1.2e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.287 (p 2.2e-70)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.410 (p 6.2e-58)
* secondary, significantly worse: oscillations vs hlsjs: +3.995 (p 1.4e-87)
* secondary, significantly worse: oscillations vs festive: +3.924 (p 1.1e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.927 (p 7.5e-71)
* secondary, significantly worse: oscillations vs pensieve_v12: +1.047 (p 1.8e-17)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.132 (p 1.5e-20)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.228 (p 1.8e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.749 (p 1.4e-36)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.024 (p 0.0082)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.024 (p 0.44)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.019 (p 0.28)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.158 (p 0.32)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.012 (p 0.05)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.001 (p 0.52)

### irish4g / sf2_s3: failed checks

* mean easy vs bba0: tie (+0.431, p 0.05)
* scenario ireland_4g:train_B: -0.259 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.839 (p 3.2e-06)
* secondary, significantly worse: rebuffer s vs festive: +0.741 (p 0.0021)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.918 (p 5.6e-06)
* secondary, significantly worse: stall events vs bola: +0.049 (p 0.041)
* secondary, significantly worse: stall events vs robustmpc: +0.107 (p 0.00047)
* secondary, significantly worse: sessions with a stall vs bola: +0.047 (p 0.0011)
* secondary, significantly worse: sessions with a stall vs festive: +0.122 (p 2.1e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.034 (p 0.045)
* secondary, significantly worse: longest stall s vs bola: +0.738 (p 4.2e-08)
* secondary, significantly worse: longest stall s vs festive: +0.894 (p 2.7e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.425 (p 3.2e-70)
* secondary, significantly worse: switches vs hlsjs: +8.663 (p 3.9e-92)
* secondary, significantly worse: switches vs festive: +7.536 (p 3.1e-94)
* secondary, significantly worse: switches vs robustmpc: +3.278 (p 2.4e-54)
* secondary, significantly worse: switches vs pensieve_v12: +2.175 (p 3.6e-30)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.569 (p 1.6e-41)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.238 (p 7.8e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.531 (p 1.3e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.629 (p 5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.253 (p 1.5e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.257 (p 1.8e-66)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.271 (p 8.4e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.088 (p 6e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.673 (p 4.7e-87)
* secondary, significantly worse: oscillations vs festive: +3.602 (p 3.3e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.605 (p 2e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.725 (p 2.1e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.810 (p 9.8e-13)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.156 (p 7.7e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.677 (p 6.9e-32)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.22)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| ab4 | 3.307 | 14.523 | 3.801 | 1.027 | 12/14 | 2 | 18 | 10 |
| sf15 | 3.118 | 14.252 | 3.627 | 0.818 | 10/14 | 9 | 17 | 10 |
| sf2 | 3.123 | 14.252 | 3.628 | 0.833 | 11/14 | 8 | 18 | 9 |
| sf25 | 3.123 | 14.255 | 3.615 | 0.857 | 11/14 | 8 | 19 | 8 |
| sf3 | 3.129 | 14.265 | 3.623 | 0.859 | 11/14 | 7 | 19 | 8 |
| sf2_cz2 | 3.178 | 14.275 | 3.668 | 0.921 | 11/14 | 7 | 17 | 8 |
| sf2_ff1 | 3.188 | 14.308 | 3.683 | 0.918 | 11/14 | 6 | 17 | 10 |
| sf2_ev48 | 3.079 | 14.204 | 3.606 | 0.747 | 11/14 | 12 | 23 | 1 |
| sf2_s3 | 3.146 | 14.252 | 3.648 | 0.862 | 11/14 | 8 | 18 | 7 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ab4 | sf15 | sf2 | sf25 | sf3 | sf2_cz2 | sf2_ff1 | sf2_ev48 | sf2_s3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 3.234 | 3.010 | 3.020 | 3.050 | 3.071 | 3.057 | 3.158 | 2.889 | 2.986 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.720 | 0.654 | 0.654 | 0.661 | 0.668 | 0.664 | 0.671 | 0.595 | 0.664 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.322 | 0.273 | 0.273 | 0.280 | 0.284 | 0.284 | 0.284 | 0.232 | 0.273 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.416 | 3.322 | 3.326 | 3.350 | 3.364 | 3.354 | 3.447 | 3.296 | 3.228 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.197 | 9.702 | 9.702 | 9.751 | 9.792 | 9.408 | 9.394 | 10.702 | 9.630 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.351 | 0.383 | 0.385 | 0.388 | 0.390 | 0.361 | 0.360 | 0.403 | 0.382 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.619 | 3.803 | 3.841 | 3.844 | 3.848 | 3.664 | 3.758 | 4.547 | 3.817 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.359 | 5.130 | 5.140 | 5.152 | 5.168 | 5.183 | 5.224 | 5.071 | 5.149 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.644 | 2.630 | 2.632 | 2.636 | 2.642 | 2.637 | 2.633 | 2.634 | 2.633 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.309 | -0.343 | -0.344 | -0.365 | -0.373 | -0.315 | -0.376 | -0.298 | -0.298 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.635 | 1.614 | 1.619 | 1.621 | 1.624 | 1.627 | 1.622 | 1.576 | 1.623 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.955 | 2.735 | 2.738 | 2.735 | 2.739 | 2.817 | 2.828 | 2.677 | 2.763 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.253 | 1.968 | 1.968 | 1.959 | 1.958 | 2.096 | 2.109 | 1.871 | 1.999 |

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

### v3pool / ab4: failed checks

* scenario norway_3g:train: -1.491 vs best competitor -1.244
* scenario belgium_4g:train: 8.725 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.083 (p 0.00077)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.052 (p 0.026)
* secondary, significantly worse: switches vs dashjs_throughput: +3.657 (p 2.6e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.076 (p 0.0032)
* secondary, significantly worse: switches vs hlsjs: +7.003 (p 5.7e-40)
* secondary, significantly worse: switches vs festive: +5.730 (p 1.4e-42)
* secondary, significantly worse: switches vs robustmpc: +3.021 (p 1.2e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.145 (p 4.1e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.125 (p 1.8e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.242 (p 7e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.312 (p 9.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.129 (p 2.6e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.066 (p 2.5e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.349 (p 2.9e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.522 (p 1.2e-38)
* secondary, significantly worse: oscillations vs festive: +3.398 (p 2.1e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.509 (p 1.6e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.203 (p 4.4e-07)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.261 (p 0.65)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.052 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.44)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.42)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.148 (p 0.82)
* secondary, worse mean (n.s.): switches vs bola: +0.163 (p 0.38)
* secondary, worse mean (n.s.): oscillations vs bola: +0.048 (p 0.42)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.235 (p 0.21)

### v3pool / sf15: failed checks

* mean easy vs hlsjs: tie (+1.377, p 0.051)
* mean easy vs pensieve_ctrl13: tie (+0.224, p 0.17)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.499 vs best competitor -1.244
* scenario norway_3g:car: 0.556 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* scenario belgium_4g:train: 7.094 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.163 (p 5.7e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.581 (p 2.1e-05)
* secondary, significantly worse: switches vs hlsjs: +7.509 (p 6.5e-43)
* secondary, significantly worse: switches vs festive: +6.235 (p 6.2e-45)
* secondary, significantly worse: switches vs robustmpc: +3.526 (p 2.6e-28)
* secondary, significantly worse: switches vs pensieve_v12: +1.651 (p 6.8e-10)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.157 (p 4.5e-39)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.274 (p 1e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.344 (p 1.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.161 (p 2.7e-33)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.098 (p 3.6e-19)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.025 (p 0.00043)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.533 (p 4.9e-30)
* secondary, significantly worse: oscillations vs hlsjs: +3.706 (p 1.4e-40)
* secondary, significantly worse: oscillations vs festive: +3.581 (p 2e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.692 (p 3.9e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.432 (p 7.2e-20)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.038 (p 0.51)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.035 (p 0.19)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.003 (p 0.92)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.054 (p 0.47)
* secondary, worse mean (n.s.): switches vs bola: +0.668 (p 0.057)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.059 (p 0.43)
* secondary, worse mean (n.s.): oscillations vs bola: +0.232 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.419 (p 0.055)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.100 (p 0.32)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.096 (p 0.16)

### v3pool / sf2: failed checks

* mean easy vs hlsjs: tie (+1.377, p 0.051)
* mean easy vs pensieve_ctrl13: tie (+0.224, p 0.17)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.492 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* scenario belgium_4g:train: 7.094 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.163 (p 4.9e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.581 (p 2.9e-05)
* secondary, significantly worse: switches vs hlsjs: +7.509 (p 6.4e-43)
* secondary, significantly worse: switches vs festive: +6.235 (p 5.3e-45)
* secondary, significantly worse: switches vs robustmpc: +3.526 (p 3.5e-28)
* secondary, significantly worse: switches vs pensieve_v12: +1.651 (p 1.1e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.159 (p 1.6e-39)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.276 (p 1e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.346 (p 8.2e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.163 (p 3.4e-34)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.100 (p 1.2e-19)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.027 (p 0.00019)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.571 (p 1.6e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.457 (p 0.04)
* secondary, significantly worse: oscillations vs hlsjs: +3.744 (p 6.5e-41)
* secondary, significantly worse: oscillations vs festive: +3.619 (p 9.2e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.730 (p 3.2e-33)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.421 (p 2.4e-19)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.047 (p 0.53)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.035 (p 0.19)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.003 (p 0.92)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.058 (p 0.49)
* secondary, worse mean (n.s.): switches vs bola: +0.668 (p 0.064)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.059 (p 0.45)
* secondary, worse mean (n.s.): oscillations vs bola: +0.270 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.138 (p 0.27)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.086 (p 0.52)

### v3pool / sf25: failed checks

* mean easy vs hlsjs: tie (+1.380, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.227, p 0.16)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.484 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* scenario belgium_4g:train: 7.094 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.211 (p 1.3e-37)
* secondary, significantly worse: switches vs bola: +0.716 (p 0.048)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.630 (p 1.9e-05)
* secondary, significantly worse: switches vs hlsjs: +7.557 (p 5.2e-43)
* secondary, significantly worse: switches vs festive: +6.284 (p 4.8e-45)
* secondary, significantly worse: switches vs robustmpc: +3.574 (p 1.7e-28)
* secondary, significantly worse: switches vs pensieve_v12: +1.699 (p 6.2e-10)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.162 (p 4.9e-40)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.279 (p 1e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.349 (p 7.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.166 (p 8.1e-35)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.103 (p 7.7e-20)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.030 (p 0.0001)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.574 (p 3.8e-31)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.460 (p 0.043)
* secondary, significantly worse: oscillations vs hlsjs: +3.747 (p 6.5e-41)
* secondary, significantly worse: oscillations vs festive: +3.623 (p 7.8e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.734 (p 5.2e-33)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.410 (p 6.7e-19)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.077 (p 0.72)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.11)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.71)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.082 (p 0.68)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.107 (p 0.34)
* secondary, worse mean (n.s.): oscillations vs bola: +0.273 (p 0.15)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.142 (p 0.29)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.074 (p 1)

### v3pool / sf3: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.237, p 0.15)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.351, p 0.051
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.461 vs best competitor 11.464
* scenario belgium_4g:train: 7.266 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.253 (p 9e-38)
* secondary, significantly worse: switches vs bola: +0.758 (p 0.039)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.671 (p 1.4e-05)
* secondary, significantly worse: switches vs hlsjs: +7.599 (p 5.4e-43)
* secondary, significantly worse: switches vs festive: +6.325 (p 4.1e-45)
* secondary, significantly worse: switches vs robustmpc: +3.616 (p 5.6e-29)
* secondary, significantly worse: switches vs pensieve_v12: +1.740 (p 4.7e-10)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.164 (p 3.5e-40)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.281 (p 1e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.351 (p 7.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.168 (p 4.5e-36)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.105 (p 8.4e-20)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.032 (p 4.1e-05)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.578 (p 4.6e-31)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.464 (p 0.045)
* secondary, significantly worse: oscillations vs hlsjs: +3.751 (p 6.5e-41)
* secondary, significantly worse: oscillations vs festive: +3.626 (p 8e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.737 (p 2.6e-33)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.394 (p 2.3e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.098 (p 0.88)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.045 (p 0.087)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.014 (p 0.63)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.096 (p 0.76)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.149 (p 0.26)
* secondary, worse mean (n.s.): oscillations vs bola: +0.277 (p 0.15)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.145 (p 0.28)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.058 (p 0.64)

### v3pool / sf2_cz2: failed checks

* mean easy vs hlsjs: tie (+1.399, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.247, p 0.15)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.492 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.453 vs best competitor 11.464
* scenario belgium_4g:train: 7.468 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.869 (p 9.7e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.287 (p 0.00064)
* secondary, significantly worse: switches vs hlsjs: +7.215 (p 2.7e-42)
* secondary, significantly worse: switches vs festive: +5.941 (p 1.1e-44)
* secondary, significantly worse: switches vs robustmpc: +3.232 (p 1.5e-24)
* secondary, significantly worse: switches vs pensieve_v12: +1.356 (p 2.2e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.135 (p 1.6e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.252 (p 1.4e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.322 (p 8.3e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.138 (p 1.4e-29)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.076 (p 1.4e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.003 (p 0.0034)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.394 (p 1e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.567 (p 1.8e-40)
* secondary, significantly worse: oscillations vs festive: +3.443 (p 2.6e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.554 (p 4e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.379 (p 2.5e-17)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.084 (p 0.82)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.045 (p 0.073)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.014 (p 0.61)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.086 (p 0.68)
* secondary, worse mean (n.s.): switches vs bola: +0.374 (p 0.24)
* secondary, worse mean (n.s.): oscillations vs bola: +0.093 (p 0.37)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.280 (p 0.16)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.043 (p 0.69)

### v3pool / sf2_ff1: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.280, p 0.11)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.361, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.116
* scenario norway_3g:train: -1.492 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.343 vs best competitor 11.464
* scenario belgium_4g:train: 7.795 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.855 (p 2.6e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.273 (p 0.0007)
* secondary, significantly worse: switches vs hlsjs: +7.201 (p 2.2e-41)
* secondary, significantly worse: switches vs festive: +5.927 (p 7e-44)
* secondary, significantly worse: switches vs robustmpc: +3.218 (p 3.3e-24)
* secondary, significantly worse: switches vs pensieve_v12: +1.343 (p 5.5e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 5.8e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.251 (p 4.3e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.321 (p 8.2e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.137 (p 4e-28)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.074 (p 5.9e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.002 (p 0.0045)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.488 (p 1.2e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.661 (p 2.5e-39)
* secondary, significantly worse: oscillations vs festive: +3.536 (p 3.5e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.647 (p 2.2e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.338 (p 1.1e-14)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.185 (p 0.76)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.003 (p 0.79)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.045 (p 0.076)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.014 (p 0.6)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.179 (p 0.59)
* secondary, worse mean (n.s.): switches vs bola: +0.360 (p 0.21)
* secondary, worse mean (n.s.): oscillations vs bola: +0.187 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.374 (p 0.076)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.055 (p 0.59)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.002 (p 0.26)

### v3pool / sf2_ev48: failed checks

* mean easy vs hlsjs: tie (+1.329, p 0.056)
* mean easy vs pensieve_v12: tie (+0.199, p 0.059)
* per-session easy vs pensieve_v12: won 10/11, median +0.265, p 0.053
* mean easy vs pensieve_ctrl13: tie (+0.176, p 0.37)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.054
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.010
* scenario norway_3g:tram per-session vs bola: won 43/107, median -0.018
* scenario norway_3g:train: -1.488 vs best competitor -1.244
* scenario norway_3g:ferry: -2.023 vs best competitor -2.003
* scenario belgium_4g:train: 6.799 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +5.163 (p 7.7e-40)
* secondary, significantly worse: switches vs bola: +1.668 (p 0.00013)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.581 (p 3.5e-09)
* secondary, significantly worse: switches vs hlsjs: +8.509 (p 2e-43)
* secondary, significantly worse: switches vs festive: +7.235 (p 5.8e-46)
* secondary, significantly worse: switches vs robustmpc: +4.526 (p 6.7e-35)
* secondary, significantly worse: switches vs pensieve_v12: +2.651 (p 2.8e-20)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.059 (p 0.00013)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.177 (p 1.5e-39)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.294 (p 8.2e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.364 (p 7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.180 (p 1.6e-35)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.118 (p 1.4e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.045 (p 4.1e-06)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.277 (p 1.9e-34)
* secondary, significantly worse: oscillations vs bola: +0.976 (p 0.0011)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.163 (p 0.00024)
* secondary, significantly worse: oscillations vs hlsjs: +4.450 (p 1e-41)
* secondary, significantly worse: oscillations vs festive: +4.325 (p 1.4e-41)
* secondary, significantly worse: oscillations vs robustmpc: +3.436 (p 4e-37)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.844 (p 5.8e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.155 (p 0.00034)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.490 (p 2.5e-23)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.028 (p 0.43)

### v3pool / sf2_s3: failed checks

* mean easy vs hlsjs: tie (+1.377, p 0.051)
* mean easy vs pensieve_ctrl13: tie (+0.224, p 0.17)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.091
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:train: -1.490 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.229 vs best competitor 11.464
* scenario belgium_4g:train: 7.094 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.090 (p 2e-36)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.509 (p 6.6e-05)
* secondary, significantly worse: switches vs hlsjs: +7.436 (p 6.7e-43)
* secondary, significantly worse: switches vs festive: +6.163 (p 5.8e-45)
* secondary, significantly worse: switches vs robustmpc: +3.453 (p 1e-27)
* secondary, significantly worse: switches vs pensieve_v12: +1.578 (p 3.6e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.156 (p 1.7e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.273 (p 1e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.343 (p 8.2e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.160 (p 2.2e-33)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.097 (p 8.5e-19)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.024 (p 0.00031)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.547 (p 3.9e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.433 (p 0.047)
* secondary, significantly worse: oscillations vs hlsjs: +3.720 (p 6.5e-41)
* secondary, significantly worse: oscillations vs festive: +3.595 (p 9.3e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.706 (p 6.8e-33)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.413 (p 1.1e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.013 (p 0.37)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.035 (p 0.19)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.003 (p 0.93)
* secondary, worse mean (n.s.): switches vs bola: +0.595 (p 0.092)
* secondary, worse mean (n.s.): oscillations vs bola: +0.246 (p 0.15)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.114 (p 0.34)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.077 (p 0.67)
