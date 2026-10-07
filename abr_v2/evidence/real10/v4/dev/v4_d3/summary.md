# v4 development run v4_d3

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
| cc5_tr1 | 12.102 | 4.714 | 1.119 | 3.655 |
| E | **12.546** | **4.905** | 1.122 | 3.785 |
| cz0 | 11.502 | 4.483 | 0.925 | 3.423 |
| cz1_tr1 | 11.947 | 4.731 | 1.172 | 3.678 |
| cc10 | 12.234 | 4.703 | 0.971 | 3.598 |
| cc5 | 12.264 | 4.690 | 1.032 | 3.614 |
| cc10_tr1 | 12.116 | 4.712 | 1.125 | 3.657 |
| cc5_tr1_ev48 | 12.080 | 4.766 | 1.215 | 3.721 |
| cc3_tr1 | 12.025 | 4.717 | 1.144 | 3.663 |
| cl3_tr1 | 12.116 | 4.703 | 1.119 | 3.649 |
| tr1_ev48 | 12.164 | 4.873 | **1.275** | **3.809** |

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
| cc5_tr1 | 14.277 | 13.994 | 11.791 | 11.145 | 0.346 | -1.359 | 5.826 | -1.911 | -5.882 | 0.538 | 11.076 | 12.575 | 6.965 | -0.875 | 14.669 | 9.710 | 6.992 | 9.044 | 4.197 | 2.759 | 2.077 | -0.113 | 3.480 | -5.701 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| cz0 | 13.798 | 13.831 | 10.822 | 10.881 | 0.668 | -1.512 | 5.120 | -1.950 | -5.831 | 0.527 | 11.518 | 12.400 | 7.133 | -0.869 | 14.307 | 8.843 | 6.556 | 8.506 | 3.943 | 2.706 | 1.808 | -0.633 | 3.068 | -4.872 |
| cz1_tr1 | 14.284 | 13.994 | 11.431 | 11.841 | 0.705 | -1.406 | 6.069 | -1.990 | -5.907 | 0.508 | 10.995 | 12.654 | 6.666 | -0.865 | 14.578 | 9.430 | 6.905 | 8.942 | 4.143 | 2.827 | 2.007 | -0.221 | 3.330 | -4.914 |
| cc10 | 14.264 | 14.008 | 11.624 | 11.212 | 0.591 | -1.437 | 5.934 | -1.820 | -5.835 | 0.657 | 11.158 | 12.532 | 7.065 | -0.886 | 14.731 | 9.955 | 7.209 | 9.204 | 4.096 | 2.602 | 2.025 | -0.716 | 3.361 | -6.302 |
| cc5 | 14.264 | 14.008 | 11.672 | 11.100 | 0.591 | -1.437 | 5.888 | -1.820 | -5.835 | 0.657 | 11.097 | 12.683 | 7.112 | -0.886 | 14.731 | 10.016 | 7.175 | 9.144 | 4.100 | 2.613 | 2.120 | -0.606 | 3.407 | -6.071 |
| cc10_tr1 | 14.277 | 13.994 | 11.858 | 11.222 | 0.346 | -1.359 | 5.888 | -1.911 | -5.882 | 0.538 | 11.076 | 12.450 | 7.033 | -0.875 | 14.669 | 9.739 | 7.089 | 9.021 | 4.184 | 2.911 | 2.079 | -0.215 | 3.482 | -5.731 |
| cc5_tr1_ev48 | 14.277 | 13.994 | 11.735 | 11.126 | 0.687 | -1.379 | 5.811 | -1.952 | -5.897 | 0.489 | 11.524 | 12.638 | 6.921 | -0.855 | 14.669 | 9.666 | 7.031 | 8.985 | 4.298 | 2.853 | 2.032 | 0.426 | 3.463 | -5.054 |
| cc3_tr1 | 14.284 | 13.896 | 11.737 | 11.137 | 0.346 | -1.359 | 5.730 | -1.911 | -5.882 | 0.538 | 11.117 | 12.658 | 6.676 | -0.875 | 14.608 | 9.605 | 6.986 | 9.033 | 4.215 | 2.763 | 2.086 | -0.115 | 3.449 | -5.340 |
| cl3_tr1 | 14.277 | 13.994 | 11.736 | 11.222 | 0.346 | -1.401 | 5.888 | -1.961 | -5.907 | 0.538 | 11.076 | 12.450 | 7.033 | -0.890 | 14.669 | 9.739 | 7.089 | 9.016 | 4.177 | 2.911 | 2.082 | -0.215 | 3.481 | -5.730 |
| tr1_ev48 | 14.352 | 14.190 | 11.878 | 11.918 | 0.687 | -1.376 | 6.320 | -2.004 | -5.894 | 0.489 | 11.565 | 12.693 | 7.432 | -0.852 | 14.761 | 9.717 | 7.095 | 9.135 | 4.319 | 2.793 | 2.033 | 0.429 | 3.500 | -5.080 |

cc5_tr1: above the best competitor in 18/24 scenarios (not in: ireland_5g:static, norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B, ireland_4g:train_A)
E: above the best competitor in 21/24 scenarios (not in: ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
cz0: above the best competitor in 14/24 scenarios (not in: belgium_4g:bus, belgium_4g:tram, ireland_5g:static, ireland_5g:driving, norway_3g:car, belgium_4g:foot, belgium_4g:train, ireland_4g:pedestrian_B, ireland_4g:static_A, ireland_4g:train_B)
cz1_tr1: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
cc10: above the best competitor in 19/24 scenarios (not in: belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
cc5: above the best competitor in 18/24 scenarios (not in: ireland_5g:static, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
cc10_tr1: above the best competitor in 18/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:foot, belgium_4g:train, ireland_4g:train_B, ireland_4g:train_A)
cc5_tr1_ev48: above the best competitor in 20/24 scenarios (not in: ireland_5g:static, norway_3g:car, belgium_4g:train, ireland_4g:train_B)
cc3_tr1: above the best competitor in 18/24 scenarios (not in: belgium_4g:bus, ireland_5g:static, norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
cl3_tr1: above the best competitor in 18/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:foot, belgium_4g:train, ireland_4g:train_B, ireland_4g:train_A)
tr1_ev48: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)

## cc5_tr1 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.618 | [+1.464, +1.775] | 732/879 | 7.5e-76 | 3.3e-100 | BETTER |
| pooled | bola | +0.794 | [+0.630, +0.936] | 643/879 | 2.2e-22 | 1.3e-63 | BETTER |
| pooled | dashjs_dynamic | +2.098 | [+1.923, +2.266] | 809/879 | 5e-98 | 1.4e-127 | BETTER |
| pooled | bba0 | +9.150 | [+8.254, +10.080] | 708/879 | 1.8e-70 | 2.8e-98 | BETTER |
| pooled | hlsjs | +3.836 | [+3.310, +4.397] | 727/879 | 4.7e-39 | 6.8e-91 | BETTER |
| pooled | festive | +4.644 | [+4.260, +5.016] | 760/879 | 5e-98 | 1.5e-113 | BETTER |
| pooled | robustmpc | +0.771 | [+0.610, +0.908] | 718/879 | 3.3e-22 | 1.8e-80 | BETTER |
| easy | dashjs_throughput | +1.178 | [+0.829, +1.535] | 30/37 | 1.4e-07 | 6.3e-08 | BETTER |
| easy | bola | +2.082 | [+1.638, +2.563] | 37/37 | 2.1e-10 | 1.2e-07 | BETTER |
| easy | dashjs_dynamic | +2.563 | [+2.037, +3.097] | 36/37 | 2.9e-11 | 5.6e-11 | BETTER |
| easy | bba0 | +0.599 | [+0.253, +0.977] | 28/37 | 0.0027 | 0.0068 | BETTER |
| easy | hlsjs | +2.287 | [+1.451, +3.189] | 25/37 | 1.7e-05 | 0.00017 | BETTER |
| easy | festive | +11.864 | [+10.856, +12.820] | 37/37 | 9.2e-23 | 1.2e-07 | BETTER |
| easy | robustmpc | +1.583 | [+1.259, +1.916] | 36/37 | 4.1e-11 | 8.9e-11 | BETTER |
| medium | dashjs_throughput | +1.625 | [+1.440, +1.826] | 419/507 | 2.3e-47 | 2.5e-56 | BETTER |
| medium | bola | +0.907 | [+0.672, +1.096] | 372/507 | 1.2e-15 | 1.4e-39 | BETTER |
| medium | dashjs_dynamic | +2.224 | [+1.978, +2.454] | 469/507 | 2.8e-57 | 2.9e-75 | BETTER |
| medium | bba0 | +9.497 | [+8.305, +10.747] | 405/507 | 7.8e-43 | 2.6e-57 | BETTER |
| medium | hlsjs | +3.892 | [+3.239, +4.579] | 411/507 | 1.8e-26 | 2.7e-50 | BETTER |
| medium | festive | +5.283 | [+4.767, +5.786] | 441/507 | 7.9e-69 | 7.6e-68 | BETTER |
| medium | robustmpc | +0.784 | [+0.557, +0.969] | 409/507 | 5.1e-13 | 4.3e-44 | BETTER |
| hard | dashjs_throughput | +1.658 | [+1.386, +1.933] | 283/335 | 4.3e-27 | 2.7e-41 | BETTER |
| hard | bola | +0.482 | [+0.232, +0.700] | 234/335 | 6.5e-05 | 7.3e-19 | BETTER |
| hard | dashjs_dynamic | +1.857 | [+1.595, +2.109] | 304/335 | 1.1e-35 | 1e-48 | BETTER |
| hard | bba0 | +9.570 | [+8.107, +11.085] | 275/335 | 2.3e-29 | 2.9e-41 | BETTER |
| hard | hlsjs | +3.923 | [+2.982, +5.013] | 291/335 | 1.9e-13 | 1e-39 | BETTER |
| hard | festive | +2.878 | [+2.332, +3.405] | 282/335 | 2.4e-22 | 4.7e-41 | BETTER |
| hard | robustmpc | +0.662 | [+0.409, +0.876] | 273/335 | 1.4e-07 | 1.3e-32 | BETTER |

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
| cc5_tr1 | 3.655 | 2.495 | -1.724 | -11.277 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| cz0 | 3.423 | 2.369 | -1.646 | -10.884 |
| cz1_tr1 | 3.678 | 2.455 | -1.489 | -10.993 |
| cc10 | 3.598 | 2.444 | -1.861 | -11.995 |
| cc5 | 3.614 | 2.433 | -1.847 | -11.917 |
| cc10_tr1 | 3.657 | 2.426 | -1.724 | -11.277 |
| cc5_tr1_ev48 | 3.721 | 2.530 | -1.415 | -10.710 |
| cc3_tr1 | 3.663 | 2.584 | -1.665 | -11.118 |
| cl3_tr1 | 3.649 | 2.426 | -1.732 | -11.336 |
| tr1_ev48 | 3.809 | 2.499 | -1.415 | -10.700 |

cc5_tr1 CVaR10 minus each competitor's: dashjs_throughput +3.727, bola -0.318, dashjs_dynamic +3.029, bba0 +36.790, hlsjs +13.112, festive +0.967, robustmpc -0.898

## Every benchmark metric, pooled (mean per session; last columns: cc5_tr1 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | cc5_tr1 | E | cz0 | cz1_tr1 | cc10 | cc5 | cc10_tr1 | cc5_tr1_ev48 | cc3_tr1 | cl3_tr1 | tr1_ev48 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 3.655 | 3.785 | 3.423 | 3.678 | 3.598 | 3.614 | 3.657 | 3.721 | 3.663 | 3.649 | 3.809 | +0.771 | 1.2e-80 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 5.108 | 5.497 | 4.776 | 5.027 | 5.245 | 5.226 | 5.123 | 5.080 | 5.071 | 5.122 | 5.175 | +0.820 | 6.2e-97 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -0.570 | -1.189 | -0.511 | -0.242 | -1.188 | -1.070 | -0.604 | -0.230 | -0.428 | -0.630 | -0.162 | +0.629 | 1.1e-50 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 2.047 | 2.073 | 2.001 | 2.058 | 2.036 | 2.044 | 2.045 | 2.034 | 2.051 | 2.052 | 2.046 | +0.098 | 6.1e-41 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 8.618 | 8.862 | 8.342 | 8.571 | 8.665 | 8.691 | 8.616 | 8.544 | 8.618 | 8.613 | 8.607 | +0.855 | 1.5e-89 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.896 | 2.916 | 2.891 | 2.908 | 2.899 | 2.910 | 2.893 | 2.891 | 2.903 | 2.893 | 2.898 | +0.123 | 3.2e-59 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.196 | 6.741 | 6.119 | 6.106 | 6.539 | 6.513 | 6.211 | 6.143 | 6.152 | 6.213 | 6.212 | +1.029 | 8.7e-117 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.569 | 0.641 | 0.578 | 0.559 | 0.625 | 0.624 | 0.570 | 0.559 | 0.565 | 0.573 | 0.562 | +0.093 | 7.6e-107 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 56.1% | 58.6% | 56.2% | 55.6% | 58.0% | 58.0% | 56.1% | 55.3% | 56.0% | 56.1% | 55.4% | +0.059 | 2.5e-52 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 4.419 | 5.499 | 4.000 | 3.979 | 5.228 | 5.082 | 4.470 | 4.024 | 4.226 | 4.497 | 4.052 | +0.882 | 3.3e-07 | worse |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.719 | 0.999 | 0.637 | 0.618 | 0.923 | 0.884 | 0.728 | 0.650 | 0.680 | 0.736 | 0.659 | +0.119 | 2.2e-06 | worse |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 33.8% | 46.8% | 25.8% | 26.6% | 42.7% | 40.6% | 34.5% | 31.9% | 31.3% | 34.8% | 32.3% | +0.050 | 0.00073 | worse |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.016 | 0.021 | 0.015 | 0.014 | 0.020 | 0.019 | 0.016 | 0.015 | 0.015 | 0.017 | 0.015 | +0.003 | 2.4e-07 | worse |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 8.3e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 9.596 | 10.453 | 13.977 | 10.307 | 11.019 | 11.173 | 9.526 | 10.209 | 9.786 | 9.400 | 9.984 | +2.422 | 1.1e-52 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.553 | 0.615 | 0.845 | 0.583 | 0.689 | 0.694 | 0.550 | 0.563 | 0.564 | 0.550 | 0.535 | +0.191 | 1e-79 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.196 | 6.741 | 6.119 | 6.106 | 6.539 | 6.513 | 6.211 | 6.143 | 6.152 | 6.213 | 6.212 | +1.029 | 8.7e-117 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 1.988 | 2.341 | 1.851 | 1.845 | 2.252 | 2.204 | 2.005 | 1.859 | 1.925 | 2.014 | 1.868 | +0.067 | 6.9e-16 | worse |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.553 | 0.615 | 0.845 | 0.583 | 0.689 | 0.694 | 0.550 | 0.563 | 0.564 | 0.550 | 0.535 | +0.191 | 1e-79 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 3.175 | 3.251 | 3.134 | 3.163 | 3.212 | 3.215 | 3.175 | 3.156 | 3.172 | 3.175 | 3.165 | +0.173 | 9.7e-72 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.304 | 4.197 | 4.349 | 4.353 | 4.228 | 4.244 | 4.300 | 4.330 | 4.322 | 4.297 | 4.327 | -0.046 | 0.00094 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.220 | 0.305 | 0.195 | 0.189 | 0.282 | 0.270 | 0.223 | 0.199 | 0.208 | 0.225 | 0.201 | +0.037 | 1.3e-06 | worse |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 3.704 | 4.324 | 3.288 | 3.376 | 4.131 | 4.018 | 3.748 | 3.514 | 3.573 | 3.756 | 3.518 | -0.026 | 1.4e-23 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.956 | 3.533 | 2.575 | 2.939 | 2.966 | 2.988 | 2.934 | 2.919 | 2.936 | 2.935 | 3.083 | +0.652 | 2e-16 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.6% | 13.0% | 13.8% | 13.1% | 13.5% | 13.5% | 13.6% | 14.0% | 13.6% | 13.1% | 14.0% | +0.018 | 8.8e-25 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.724 | 1.849 | 1.532 | 1.630 | 1.786 | 1.749 | 1.739 | 1.693 | 1.692 | 1.740 | 1.716 | +0.332 | 3.2e-90 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.209 | 3.785 | 6.358 | 3.621 | 4.234 | 4.306 | 3.188 | 3.580 | 3.287 | 3.044 | 3.456 | +2.048 | 5.7e-76 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 151.955 | 165.317 | 150.060 | 149.738 | 160.378 | 159.724 | 152.330 | 150.657 | 150.880 | 152.365 | 152.343 | +25.229 | 8.7e-117 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 11.327 | 10.756 | 11.397 | 11.463 | 10.899 | 10.921 | 11.317 | 11.429 | 11.375 | 11.293 | 11.402 | -0.442 | 6.8e-71 | worse |
| decision time ms | 0.020 | 0.026 | 0.028 | 0.020 | 0.023 | 0.026 | 2.709 | 23.667 | 23.716 | 23.719 | 23.715 | 23.703 | 23.682 | 23.688 | 23.684 | 23.725 | 23.712 | 23.696 | +20.958 | 5.6e-144 | worse |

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
| cz1_tr1 | 4.625 / 0.247 / 3.15 | 0.835 / 0.198 / 1.38 | 5.052 / 0.211 / 4.68 | 3.958 / 0.292 / 4.53 |
| cc10 | 4.488 / 0.342 / 3.42 | 0.834 / 0.238 / 1.51 | 4.870 / 0.300 / 5.12 | 3.884 / 0.497 / 6.26 |
| cc5 | 4.437 / 0.329 / 3.40 | 0.845 / 0.238 / 1.47 | 4.844 / 0.289 / 5.08 | 3.916 / 0.469 / 6.06 |
| cc10_tr1 | 4.438 / 0.315 / 3.40 | 0.833 / 0.198 / 1.43 | 4.865 / 0.256 / 4.98 | 3.979 / 0.393 / 5.17 |
| cc5_tr1 | 4.388 / 0.301 / 3.35 | 0.839 / 0.198 / 1.40 | 4.841 / 0.244 / 4.96 | 3.984 / 0.386 / 5.11 |
| cc5_tr1_ev48 | 4.447 / 0.274 / 3.06 | 0.873 / 0.175 / 1.22 | 4.798 / 0.233 / 4.94 | 4.075 / 0.368 / 4.60 |
| cc3_tr1 | 4.346 / 0.288 / 3.34 | 0.832 / 0.198 / 1.37 | 4.823 / 0.233 / 4.96 | 4.006 / 0.353 / 4.84 |
| cl3_tr1 | 4.433 / 0.315 / 3.40 | 0.820 / 0.214 / 1.52 | 4.837 / 0.256 / 5.07 | 3.975 / 0.395 / 5.18 |
| tr1_ev48 | 4.795 / 0.274 / 3.16 | 0.904 / 0.175 / 1.22 | 5.101 / 0.244 / 4.92 | 4.110 / 0.373 / 4.64 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 21/24 | 3 | 30 | 1 |
| cz0 | 3.423 | 11.502 | 4.483 | 0.925 | 14/24 | 23 | 21 | 8 |
| cz1_tr1 | 3.678 | 11.947 | 4.731 | 1.172 | 20/24 | 10 | 17 | 6 |
| cc10 | 3.598 | 12.234 | 4.703 | 0.971 | 19/24 | 9 | 30 | 3 |
| cc5 | 3.614 | 12.264 | 4.690 | 1.032 | 18/24 | 11 | 28 | 3 |
| cc10_tr1 | 3.657 | 12.116 | 4.712 | 1.125 | 18/24 | 12 | 26 | 2 |
| cc5_tr1 | 3.655 | 12.102 | 4.714 | 1.119 | 18/24 | 12 | 25 | 2 |
| cc5_tr1_ev48 | 3.721 | 12.080 | 4.766 | 1.215 | 20/24 | 12 | 23 | 2 |
| cc3_tr1 | 3.663 | 12.025 | 4.717 | 1.144 | 18/24 | 13 | 21 | 4 |
| cl3_tr1 | 3.649 | 12.116 | 4.703 | 1.119 | 18/24 | 12 | 26 | 2 |
| tr1_ev48 | 3.809 | 12.164 | 4.873 | 1.275 | 21/24 | 8 | 23 | 2 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | cz0 | cz1_tr1 | cc10 | cc5 | cc10_tr1 | cc5_tr1 | cc5_tr1_ev48 | cc3_tr1 | cl3_tr1 | tr1_ev48 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 5.499 | 4.000 | 3.979 | 5.228 | 5.082 | 4.470 | 4.419 | 4.024 | 4.226 | 4.497 | 4.052 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.999 | 0.637 | 0.618 | 0.923 | 0.884 | 0.728 | 0.719 | 0.650 | 0.680 | 0.736 | 0.659 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.468 | 0.258 | 0.266 | 0.427 | 0.406 | 0.345 | 0.338 | 0.319 | 0.313 | 0.348 | 0.323 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.324 | 3.288 | 3.376 | 4.131 | 4.018 | 3.748 | 3.704 | 3.514 | 3.573 | 3.756 | 3.518 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 10.453 | 13.977 | 10.307 | 11.019 | 11.173 | 9.526 | 9.596 | 10.209 | 9.786 | 9.400 | 9.984 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.615 | 0.845 | 0.583 | 0.689 | 0.694 | 0.550 | 0.553 | 0.563 | 0.564 | 0.550 | 0.535 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.785 | 6.358 | 3.621 | 4.234 | 4.306 | 3.188 | 3.209 | 3.580 | 3.287 | 3.044 | 3.456 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.741 | 6.119 | 6.106 | 6.539 | 6.513 | 6.211 | 6.196 | 6.143 | 6.152 | 6.213 | 6.212 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.916 | 2.891 | 2.908 | 2.899 | 2.910 | 2.893 | 2.896 | 2.891 | 2.903 | 2.893 | 2.898 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -1.189 | -0.511 | -0.242 | -1.188 | -1.070 | -0.604 | -0.570 | -0.230 | -0.428 | -0.630 | -0.162 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 2.073 | 2.001 | 2.058 | 2.036 | 2.044 | 2.045 | 2.047 | 2.034 | 2.051 | 2.052 | 2.046 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 3.170 | 2.578 | 3.095 | 2.908 | 2.920 | 3.107 | 3.101 | 3.157 | 3.100 | 3.099 | 3.274 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 1.940 | 0.888 | 1.929 | 1.529 | 1.532 | 2.008 | 1.995 | 2.031 | 1.972 | 1.999 | 2.204 |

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
* secondary, significantly worse: switches vs dashjs_throughput: +3.441 (p 7.2e-105)
* secondary, significantly worse: switches vs hlsjs: +8.057 (p 1e-136)
* secondary, significantly worse: switches vs festive: +6.882 (p 7.8e-140)
* secondary, significantly worse: switches vs robustmpc: +3.133 (p 1.7e-79)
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
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.018 (p 0.42)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.4)

### all / cc10: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 16/41, median -0.779
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.176
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.145
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.014
* scenario belgium_4g:bicycle: 11.158 vs best competitor 11.309
* scenario belgium_4g:train: 7.065 vs best competitor 7.680
* scenario ireland_4g:bus_A: 2.602 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.716 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.302 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.524 (p 3.4e-20)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.008 (p 0.034)
* secondary, significantly worse: rebuffer s vs festive: +1.420 (p 6.1e-14)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.691 (p 2.7e-23)
* secondary, significantly worse: stall events vs bola: +0.257 (p 4.5e-16)
* secondary, significantly worse: stall events vs festive: +0.183 (p 1.1e-08)
* secondary, significantly worse: stall events vs robustmpc: +0.323 (p 4e-22)
* secondary, significantly worse: sessions with a stall vs bola: +0.147 (p 4.2e-18)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.107 (p 1.6e-10)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.042 (p 0.018)
* secondary, significantly worse: sessions with a stall vs festive: +0.201 (p 1.1e-27)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.139 (p 1.6e-15)
* secondary, significantly worse: longest stall s vs bola: +1.025 (p 2.9e-20)
* secondary, significantly worse: longest stall s vs festive: +1.194 (p 1.8e-16)
* secondary, significantly worse: longest stall s vs robustmpc: +0.400 (p 7.1e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +4.154 (p 3.2e-106)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.730 (p 0.00012)
* secondary, significantly worse: switches vs hlsjs: +8.769 (p 4.6e-135)
* secondary, significantly worse: switches vs festive: +7.594 (p 4.7e-141)
* secondary, significantly worse: switches vs robustmpc: +3.845 (p 2.8e-86)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.316 (p 1.4e-114)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.551 (p 3.1e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.640 (p 4.1e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.327 (p 1.1e-111)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.673 (p 6e-92)
* secondary, significantly worse: oscillations vs hlsjs: +4.123 (p 2.1e-127)
* secondary, significantly worse: oscillations vs festive: +4.034 (p 2e-127)
* secondary, significantly worse: oscillations vs robustmpc: +3.073 (p 6.4e-108)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.222 (p 4e-15)
* secondary, significantly worse: QoE mu 50 vs bola: -0.320 (p 6.6e-12)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.015 (p 0.38)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.012 (p 0.67)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.268 (p 0.8)

### all / cc5: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 15/41, median -0.785
* scenario ireland_5g:static per-session vs bba0: won 20/41, median +0.000
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.143
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.265
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.014
* scenario ireland_5g:static: 11.100 vs best competitor 11.180
* scenario belgium_4g:bicycle: 11.097 vs best competitor 11.309
* scenario belgium_4g:train: 7.112 vs best competitor 7.680
* scenario ireland_4g:bus_A: 2.613 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.606 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.071 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.378 (p 5.9e-18)
* secondary, significantly worse: rebuffer s vs festive: +1.274 (p 5.1e-12)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.545 (p 7.7e-21)
* secondary, significantly worse: stall events vs bola: +0.218 (p 3e-13)
* secondary, significantly worse: stall events vs festive: +0.144 (p 7.5e-07)
* secondary, significantly worse: stall events vs robustmpc: +0.284 (p 2.8e-19)
* secondary, significantly worse: sessions with a stall vs bola: +0.126 (p 5.1e-15)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.086 (p 6e-08)
* secondary, significantly worse: sessions with a stall vs festive: +0.181 (p 2.2e-24)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.118 (p 1.9e-12)
* secondary, significantly worse: longest stall s vs bola: +0.913 (p 5.3e-19)
* secondary, significantly worse: longest stall s vs festive: +1.082 (p 6.4e-15)
* secondary, significantly worse: longest stall s vs robustmpc: +0.288 (p 1.9e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +4.307 (p 1.8e-110)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.884 (p 7.2e-06)
* secondary, significantly worse: switches vs hlsjs: +8.923 (p 3.7e-136)
* secondary, significantly worse: switches vs festive: +7.747 (p 1.8e-141)
* secondary, significantly worse: switches vs robustmpc: +3.999 (p 1.2e-92)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.321 (p 1.7e-117)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.556 (p 3.7e-136)
* secondary, significantly worse: smoothness penalty vs festive: +0.644 (p 4.2e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.332 (p 6.7e-116)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.745 (p 2.3e-93)
* secondary, significantly worse: oscillations vs hlsjs: +4.195 (p 7.2e-128)
* secondary, significantly worse: oscillations vs festive: +4.106 (p 4.5e-128)
* secondary, significantly worse: oscillations vs robustmpc: +3.144 (p 7.3e-110)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.248 (p 2.3e-17)
* secondary, significantly worse: QoE mu 50 vs bola: -0.202 (p 6.2e-15)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.022 (p 0.23)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.000 (p 0.66)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.265 (p 0.83)

### all / cc10_tr1: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 15/41, median -0.727
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.249
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.069
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.029
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.016
* scenario norway_3g:car: 0.538 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.076 vs best competitor 11.309
* scenario belgium_4g:foot: 12.450 vs best competitor 12.498
* scenario belgium_4g:train: 7.033 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.215 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.731 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.767 (p 1.1e-06)
* secondary, significantly worse: rebuffer s vs festive: +0.663 (p 0.0013)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.934 (p 8e-08)
* secondary, significantly worse: stall events vs bola: +0.063 (p 0.0047)
* secondary, significantly worse: stall events vs robustmpc: +0.129 (p 5.6e-07)
* secondary, significantly worse: sessions with a stall vs bola: +0.065 (p 4.1e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.119 (p 4.9e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.057 (p 0.00019)
* secondary, significantly worse: longest stall s vs bola: +0.642 (p 5.9e-10)
* secondary, significantly worse: longest stall s vs festive: +0.811 (p 2.6e-08)
* secondary, significantly worse: longest stall s vs robustmpc: +0.017 (p 1.4e-21)
* secondary, significantly worse: switches vs dashjs_throughput: +2.660 (p 8.5e-74)
* secondary, significantly worse: switches vs hlsjs: +7.275 (p 4.2e-134)
* secondary, significantly worse: switches vs festive: +6.100 (p 7.1e-139)
* secondary, significantly worse: switches vs robustmpc: +2.352 (p 5.4e-50)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.176 (p 4.1e-78)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.411 (p 2.4e-134)
* secondary, significantly worse: smoothness penalty vs festive: +0.500 (p 2e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.187 (p 8.3e-80)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.627 (p 3.1e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.076 (p 3.5e-120)
* secondary, significantly worse: oscillations vs festive: +2.987 (p 5.2e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.026 (p 1.1e-75)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.090 (p 1.1e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.550 (p 1.5e-41)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.017 (p 0.021)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.025 (p 0.098)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.003 (p 0.57)

### all / cc5_tr1: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 14/41, median -0.779
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.249
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.069
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.029
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.016
* scenario ireland_5g:static: 11.145 vs best competitor 11.180
* scenario norway_3g:car: 0.538 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.076 vs best competitor 11.309
* scenario belgium_4g:train: 6.965 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.113 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.701 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.715 (p 6.2e-06)
* secondary, significantly worse: rebuffer s vs festive: +0.611 (p 0.0039)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.882 (p 3.4e-07)
* secondary, significantly worse: stall events vs bola: +0.053 (p 0.012)
* secondary, significantly worse: stall events vs robustmpc: +0.119 (p 2.4e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 2.6e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.113 (p 4.8e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.050 (p 0.00077)
* secondary, significantly worse: longest stall s vs bola: +0.599 (p 4.2e-09)
* secondary, significantly worse: longest stall s vs festive: +0.768 (p 1.4e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +2.730 (p 3.8e-76)
* secondary, significantly worse: switches vs hlsjs: +7.346 (p 1.5e-134)
* secondary, significantly worse: switches vs festive: +6.171 (p 6.4e-139)
* secondary, significantly worse: switches vs robustmpc: +2.422 (p 1.2e-52)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.180 (p 3.9e-78)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.415 (p 3.9e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.504 (p 2e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.191 (p 1.2e-79)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.648 (p 2.1e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.098 (p 5.1e-120)
* secondary, significantly worse: oscillations vs festive: +3.009 (p 1.1e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.048 (p 6.2e-76)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.105 (p 1.4e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.565 (p 3.5e-44)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.014 (p 0.041)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.018 (p 0.22)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.000 (p 0.8)

### all / cc5_tr1_ev48: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 14/41, median -0.850
* scenario ireland_5g:static per-session vs bba0: won 20/41, median -0.041
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.239
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.027
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.212
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.047
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario ireland_5g:static: 11.126 vs best competitor 11.180
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.921 vs best competitor 7.680
* scenario ireland_4g:train_B: 0.426 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.320 (p 0.035)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.487 (p 0.014)
* secondary, significantly worse: stall events vs robustmpc: +0.050 (p 0.021)
* secondary, significantly worse: sessions with a stall vs bola: +0.039 (p 0.0044)
* secondary, significantly worse: sessions with a stall vs festive: +0.093 (p 5.1e-09)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.031 (p 0.039)
* secondary, significantly worse: longest stall s vs bola: +0.409 (p 0.00014)
* secondary, significantly worse: longest stall s vs festive: +0.578 (p 0.00012)
* secondary, significantly worse: switches vs dashjs_throughput: +3.344 (p 2.9e-92)
* secondary, significantly worse: switches vs hlsjs: +7.959 (p 5.9e-135)
* secondary, significantly worse: switches vs festive: +6.784 (p 3.1e-140)
* secondary, significantly worse: switches vs robustmpc: +3.035 (p 3.3e-72)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.190 (p 3.4e-86)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.425 (p 1.9e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.514 (p 2.4e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.201 (p 3.2e-89)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.019 (p 7.8e-67)
* secondary, significantly worse: oscillations vs hlsjs: +3.469 (p 7.6e-123)
* secondary, significantly worse: oscillations vs festive: +3.380 (p 2.8e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.419 (p 6.8e-89)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.158 (p 1.2e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.618 (p 5.3e-49)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.019 (p 0.0035)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.217 (p 0.25)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.005 (p 0.34)

### all / cc3_tr1: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 14/41, median -0.779
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* scenario ireland_5g:driving per-session vs bba0: won 13/37, median -0.267
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.069
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.029
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.012
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.016
* scenario belgium_4g:bus: 13.896 vs best competitor 13.966
* scenario ireland_5g:static: 11.137 vs best competitor 11.180
* scenario norway_3g:car: 0.538 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.117 vs best competitor 11.309
* scenario belgium_4g:train: 6.676 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.115 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.523 (p 0.00072)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.690 (p 5.5e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.081 (p 0.00082)
* secondary, significantly worse: sessions with a stall vs bola: +0.033 (p 0.011)
* secondary, significantly worse: sessions with a stall vs festive: +0.088 (p 1.3e-08)
* secondary, significantly worse: longest stall s vs bola: +0.468 (p 8.7e-07)
* secondary, significantly worse: longest stall s vs festive: +0.637 (p 7.2e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +2.920 (p 1.5e-83)
* secondary, significantly worse: switches vs hlsjs: +7.536 (p 4.1e-135)
* secondary, significantly worse: switches vs festive: +6.361 (p 4e-139)
* secondary, significantly worse: switches vs robustmpc: +2.612 (p 1e-61)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.190 (p 4.8e-85)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.426 (p 5.7e-136)
* secondary, significantly worse: smoothness penalty vs festive: +0.514 (p 2.1e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.201 (p 1.2e-90)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.726 (p 1e-56)
* secondary, significantly worse: oscillations vs hlsjs: +3.175 (p 1.3e-121)
* secondary, significantly worse: oscillations vs festive: +3.086 (p 1.2e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.125 (p 4.9e-81)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.149 (p 1.3e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.609 (p 1.2e-49)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.419 (p 0.072)
* secondary, worse mean (n.s.): stall events vs bola: +0.015 (p 0.32)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.025 (p 0.083)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.19)

### all / cl3_tr1: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 15/41, median -0.727
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.249
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.008
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.016
* scenario norway_3g:car: 0.538 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.076 vs best competitor 11.309
* scenario belgium_4g:foot: 12.450 vs best competitor 12.498
* scenario belgium_4g:train: 7.033 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.215 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.730 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.793 (p 2.7e-07)
* secondary, significantly worse: rebuffer s vs festive: +0.690 (p 0.00052)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.960 (p 1.2e-08)
* secondary, significantly worse: stall events vs bola: +0.071 (p 0.0018)
* secondary, significantly worse: stall events vs robustmpc: +0.137 (p 1.1e-07)
* secondary, significantly worse: sessions with a stall vs bola: +0.068 (p 1.1e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.123 (p 1.2e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.060 (p 8.5e-05)
* secondary, significantly worse: longest stall s vs bola: +0.651 (p 1.4e-10)
* secondary, significantly worse: longest stall s vs festive: +0.820 (p 1.5e-08)
* secondary, significantly worse: longest stall s vs robustmpc: +0.026 (p 5.6e-21)
* secondary, significantly worse: switches vs dashjs_throughput: +2.535 (p 5.4e-72)
* secondary, significantly worse: switches vs hlsjs: +7.150 (p 3e-134)
* secondary, significantly worse: switches vs festive: +5.975 (p 1.7e-138)
* secondary, significantly worse: switches vs robustmpc: +2.226 (p 8.2e-48)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.177 (p 4.1e-78)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.412 (p 1.9e-134)
* secondary, significantly worse: smoothness penalty vs festive: +0.500 (p 3.1e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.188 (p 2.4e-79)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.484 (p 3.2e-49)
* secondary, significantly worse: oscillations vs hlsjs: +2.933 (p 6.1e-120)
* secondary, significantly worse: oscillations vs festive: +2.844 (p 1.4e-120)
* secondary, significantly worse: oscillations vs robustmpc: +1.883 (p 1.5e-72)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.088 (p 7.1e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.549 (p 1.8e-41)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.018 (p 0.017)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.028 (p 0.059)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.004 (p 0.49)

### all / tr1_ev48: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.073
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 7.432 vs best competitor 7.680
* scenario ireland_4g:train_B: 0.429 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.349 (p 0.022)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.516 (p 0.0084)
* secondary, significantly worse: stall events vs robustmpc: +0.059 (p 0.0072)
* secondary, significantly worse: sessions with a stall vs bola: +0.043 (p 0.0018)
* secondary, significantly worse: sessions with a stall vs festive: +0.098 (p 1.3e-09)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.035 (p 0.019)
* secondary, significantly worse: longest stall s vs bola: +0.413 (p 6.8e-05)
* secondary, significantly worse: longest stall s vs festive: +0.582 (p 0.00018)
* secondary, significantly worse: switches vs dashjs_throughput: +3.118 (p 1.4e-85)
* secondary, significantly worse: switches vs hlsjs: +7.734 (p 2.1e-132)
* secondary, significantly worse: switches vs festive: +6.559 (p 2.2e-139)
* secondary, significantly worse: switches vs robustmpc: +2.810 (p 1.7e-63)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.161 (p 9.5e-80)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.397 (p 6.8e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.485 (p 3.4e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.173 (p 1.7e-79)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.895 (p 2e-61)
* secondary, significantly worse: oscillations vs hlsjs: +3.345 (p 1.4e-120)
* secondary, significantly worse: oscillations vs festive: +3.256 (p 8.2e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.295 (p 7e-84)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.089 (p 6.7e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.549 (p 3.3e-39)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.013 (p 0.033)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.245 (p 0.21)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.84)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 31 | 2 |
| cz0 | 3.714 | 10.524 | 5.100 | 1.121 | 7/10 | 9 | 30 | 4 |
| cz1_tr1 | 3.958 | 11.014 | 5.360 | 1.318 | 9/10 | 4 | 20 | 5 |
| cc10 | 3.884 | 11.425 | 5.398 | 1.042 | 7/10 | 5 | 30 | 5 |
| cc5 | 3.916 | 11.467 | 5.386 | 1.133 | 7/10 | 4 | 30 | 5 |
| cc10_tr1 | 3.979 | 11.256 | 5.415 | 1.269 | 8/10 | 3 | 29 | 2 |
| cc5_tr1 | 3.984 | 11.236 | 5.426 | 1.270 | 8/10 | 3 | 28 | 1 |
| cc5_tr1_ev48 | 4.075 | 11.205 | 5.488 | 1.412 | 9/10 | 2 | 28 | 0 |
| cc3_tr1 | 4.006 | 11.144 | 5.436 | 1.320 | 9/10 | 4 | 26 | 2 |
| cl3_tr1 | 3.975 | 11.256 | 5.408 | 1.269 | 8/10 | 3 | 29 | 2 |
| tr1_ev48 | 4.110 | 11.269 | 5.540 | 1.421 | 9/10 | 2 | 28 | 0 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | cz0 | cz1_tr1 | cc10 | cc5 | cc10_tr1 | cc5_tr1 | cc5_tr1_ev48 | cc3_tr1 | cl3_tr1 | tr1_ev48 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 6.564 | 4.597 | 4.531 | 6.262 | 6.059 | 5.174 | 5.114 | 4.602 | 4.836 | 5.181 | 4.636 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.120 | 0.663 | 0.644 | 1.042 | 1.000 | 0.803 | 0.793 | 0.703 | 0.741 | 0.807 | 0.712 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.539 | 0.275 | 0.292 | 0.497 | 0.469 | 0.393 | 0.386 | 0.368 | 0.353 | 0.395 | 0.373 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 4.745 | 3.364 | 3.461 | 4.506 | 4.310 | 3.901 | 3.850 | 3.611 | 3.658 | 3.903 | 3.633 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 11.041 | 14.773 | 10.842 | 11.264 | 11.458 | 9.647 | 9.714 | 10.353 | 9.958 | 9.625 | 10.290 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.741 | 0.998 | 0.683 | 0.804 | 0.808 | 0.628 | 0.630 | 0.644 | 0.642 | 0.630 | 0.629 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.839 | 6.668 | 3.666 | 4.127 | 4.200 | 2.959 | 2.968 | 3.356 | 3.064 | 2.924 | 3.310 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 7.382 | 6.708 | 6.616 | 7.229 | 7.199 | 6.793 | 6.780 | 6.717 | 6.724 | 6.793 | 6.749 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 3.042 | 3.024 | 3.043 | 3.024 | 3.038 | 3.021 | 3.024 | 3.018 | 3.034 | 3.020 | 3.025 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -1.607 | -0.530 | -0.240 | -1.515 | -1.342 | -0.665 | -0.618 | -0.173 | -0.403 | -0.674 | -0.161 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 2.282 | 2.227 | 2.285 | 2.255 | 2.265 | 2.277 | 2.280 | 2.271 | 2.288 | 2.279 | 2.276 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 3.260 | 2.716 | 3.276 | 3.080 | 3.108 | 3.350 | 3.354 | 3.431 | 3.364 | 3.346 | 3.481 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 1.777 | 0.721 | 1.911 | 1.472 | 1.492 | 2.094 | 2.094 | 2.143 | 2.079 | 2.086 | 2.223 |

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

### irish4g / cc10: failed checks

* mean hard vs bola: tie (+0.184, p 0.35)
* mean hard vs robustmpc: tie (+0.370, p 0.07)
* scenario ireland_4g:bus_A: 2.602 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.716 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.302 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.370 (p 4.1e-27)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.458 (p 2.4e-05)
* secondary, significantly worse: rebuffer s vs festive: +2.273 (p 6.5e-22)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.450 (p 1.3e-29)
* secondary, significantly worse: stall events vs bola: +0.419 (p 3.1e-24)
* secondary, significantly worse: stall events vs festive: +0.369 (p 4.3e-16)
* secondary, significantly worse: stall events vs robustmpc: +0.476 (p 2.6e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.046 (p 0.024)
* secondary, significantly worse: sessions with a stall vs bola: +0.227 (p 5.2e-24)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.171 (p 2.6e-15)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.105 (p 1.4e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.302 (p 2.7e-35)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.214 (p 3.5e-21)
* secondary, significantly worse: longest stall s vs bola: +1.577 (p 3.2e-24)
* secondary, significantly worse: longest stall s vs festive: +1.733 (p 1.8e-21)
* secondary, significantly worse: switches vs dashjs_throughput: +3.749 (p 4.4e-67)
* secondary, significantly worse: switches vs hlsjs: +8.986 (p 3.3e-91)
* secondary, significantly worse: switches vs festive: +7.859 (p 3.7e-95)
* secondary, significantly worse: switches vs robustmpc: +3.602 (p 3.3e-53)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.359 (p 1.9e-79)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.652 (p 3.1e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.749 (p 2.2e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.373 (p 1.5e-77)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.424 (p 3.5e-58)
* secondary, significantly worse: oscillations vs hlsjs: +4.008 (p 3.3e-86)
* secondary, significantly worse: oscillations vs festive: +3.937 (p 2.3e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.941 (p 2.1e-72)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.120 (p 0.00081)
* secondary, significantly worse: QoE mu 50 vs bola: -0.892 (p 0.0038)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.506 (p 5.7e-08)
* secondary, worse mean (n.s.): stall events vs dashjs_dynamic: +0.007 (p 0.28)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +0.826 (p 0.36)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.027 (p 0.055)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.016 (p 0.13)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.396 (p 0.28)

### irish4g / cc5: failed checks

* mean hard vs bola: tie (+0.275, p 0.13)
* scenario ireland_4g:bus_A: 2.613 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.606 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.071 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.167 (p 7.3e-25)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.255 (p 0.0013)
* secondary, significantly worse: rebuffer s vs festive: +2.070 (p 1.6e-19)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.247 (p 4.3e-27)
* secondary, significantly worse: stall events vs bola: +0.376 (p 7.5e-22)
* secondary, significantly worse: stall events vs festive: +0.327 (p 2.3e-14)
* secondary, significantly worse: stall events vs robustmpc: +0.434 (p 5.3e-25)
* secondary, significantly worse: sessions with a stall vs bola: +0.200 (p 5.7e-21)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.144 (p 1.6e-12)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.078 (p 0.00033)
* secondary, significantly worse: sessions with a stall vs festive: +0.275 (p 3.2e-32)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.186 (p 8.4e-18)
* secondary, significantly worse: longest stall s vs bola: +1.380 (p 2.4e-22)
* secondary, significantly worse: longest stall s vs festive: +1.536 (p 3e-19)
* secondary, significantly worse: longest stall s vs robustmpc: +0.630 (p 0.038)
* secondary, significantly worse: switches vs dashjs_throughput: +3.942 (p 3.4e-71)
* secondary, significantly worse: switches vs hlsjs: +9.180 (p 4.4e-92)
* secondary, significantly worse: switches vs festive: +8.053 (p 1.7e-95)
* secondary, significantly worse: switches vs robustmpc: +3.795 (p 7.3e-59)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.363 (p 2.1e-81)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.656 (p 9.7e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.753 (p 2.2e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.378 (p 8.3e-80)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.497 (p 3.2e-59)
* secondary, significantly worse: oscillations vs hlsjs: +4.081 (p 1e-86)
* secondary, significantly worse: oscillations vs festive: +4.010 (p 5.1e-87)
* secondary, significantly worse: oscillations vs robustmpc: +3.014 (p 3.1e-74)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.150 (p 9.6e-05)
* secondary, significantly worse: QoE mu 50 vs bola: -0.719 (p 0.00011)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.333 (p 5e-11)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_throughput: +0.019 (p 0.35)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.107 (p 0.26)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.013 (p 0.38)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.002 (p 0.89)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.376 (p 0.37)

### irish4g / cc10_tr1: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.016
* scenario ireland_4g:train_B: -0.215 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.731 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.282 (p 5.2e-12)
* secondary, significantly worse: rebuffer s vs festive: +1.184 (p 3.7e-08)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.362 (p 2e-12)
* secondary, significantly worse: stall events vs bola: +0.180 (p 3.2e-09)
* secondary, significantly worse: stall events vs festive: +0.131 (p 1.8e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.237 (p 3.2e-12)
* secondary, significantly worse: sessions with a stall vs bola: +0.124 (p 1.2e-11)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.068 (p 0.00045)
* secondary, significantly worse: sessions with a stall vs festive: +0.198 (p 4.3e-20)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.110 (p 7.2e-09)
* secondary, significantly worse: longest stall s vs bola: +0.971 (p 3.6e-12)
* secondary, significantly worse: longest stall s vs festive: +1.127 (p 4.3e-11)
* secondary, significantly worse: longest stall s vs robustmpc: +0.221 (p 1.7e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +2.132 (p 1.4e-40)
* secondary, significantly worse: switches vs hlsjs: +7.369 (p 8.9e-91)
* secondary, significantly worse: switches vs festive: +6.242 (p 1.2e-93)
* secondary, significantly worse: switches vs robustmpc: +1.985 (p 2.6e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.183 (p 1e-50)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.476 (p 5.8e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.574 (p 4.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.198 (p 1e-54)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.256 (p 7.9e-27)
* secondary, significantly worse: oscillations vs hlsjs: +2.841 (p 6.3e-81)
* secondary, significantly worse: oscillations vs festive: +2.769 (p 9.7e-82)
* secondary, significantly worse: oscillations vs robustmpc: +1.773 (p 3.8e-45)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.556 (p 2.2e-22)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.030 (p 0.00052)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.019 (p 0.0084)
* secondary, significantly worse: QoE mu 50 vs bola: -0.042 (p 3.5e-14)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.002 (p 0.96)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.035 (p 0.15)

### irish4g / cc5_tr1: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.016
* scenario ireland_4g:train_B: -0.113 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.701 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.222 (p 2.9e-11)
* secondary, significantly worse: rebuffer s vs festive: +1.125 (p 1.4e-07)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.302 (p 6.5e-12)
* secondary, significantly worse: stall events vs bola: +0.169 (p 1.4e-08)
* secondary, significantly worse: stall events vs festive: +0.120 (p 4.9e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.227 (p 1.3e-11)
* secondary, significantly worse: sessions with a stall vs bola: +0.117 (p 7.3e-11)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.061 (p 0.0012)
* secondary, significantly worse: sessions with a stall vs festive: +0.192 (p 2.8e-19)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.103 (p 2.6e-08)
* secondary, significantly worse: longest stall s vs bola: +0.920 (p 1.6e-11)
* secondary, significantly worse: longest stall s vs festive: +1.076 (p 1.8e-10)
* secondary, significantly worse: longest stall s vs robustmpc: +0.169 (p 1.5e-10)
* secondary, significantly worse: switches vs dashjs_throughput: +2.198 (p 3e-42)
* secondary, significantly worse: switches vs hlsjs: +7.436 (p 4.7e-91)
* secondary, significantly worse: switches vs festive: +6.308 (p 1.1e-93)
* secondary, significantly worse: switches vs robustmpc: +2.051 (p 5.2e-27)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.185 (p 2.3e-50)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.478 (p 2.2e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.575 (p 4.7e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.199 (p 2.9e-54)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.264 (p 3.9e-27)
* secondary, significantly worse: oscillations vs hlsjs: +2.849 (p 9.3e-81)
* secondary, significantly worse: oscillations vs festive: +2.778 (p 1.4e-81)
* secondary, significantly worse: oscillations vs robustmpc: +1.781 (p 3.7e-45)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.568 (p 8.5e-24)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.027 (p 0.0013)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.016 (p 0.02)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.047 (p 0.079)

### irish4g / cc5_tr1_ev48: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario ireland_4g:train_B: 0.426 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.710 (p 1.2e-06)
* secondary, significantly worse: rebuffer s vs festive: +0.612 (p 0.00018)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.789 (p 2.7e-06)
* secondary, significantly worse: stall events vs bola: +0.080 (p 0.00052)
* secondary, significantly worse: stall events vs festive: +0.031 (p 0.0098)
* secondary, significantly worse: stall events vs robustmpc: +0.137 (p 3.2e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.098 (p 1.7e-08)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.042 (p 0.021)
* secondary, significantly worse: sessions with a stall vs festive: +0.173 (p 4.6e-17)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.085 (p 2.8e-06)
* secondary, significantly worse: longest stall s vs bola: +0.682 (p 3e-07)
* secondary, significantly worse: longest stall s vs festive: +0.837 (p 2e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +2.837 (p 3.6e-55)
* secondary, significantly worse: switches vs hlsjs: +8.075 (p 1.5e-91)
* secondary, significantly worse: switches vs festive: +6.947 (p 1.1e-94)
* secondary, significantly worse: switches vs robustmpc: +2.690 (p 1.9e-40)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.198 (p 1.8e-56)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.492 (p 1.5e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.589 (p 5.3e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.213 (p 1.3e-60)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.653 (p 1.7e-37)
* secondary, significantly worse: oscillations vs hlsjs: +3.237 (p 1.1e-82)
* secondary, significantly worse: oscillations vs festive: +3.166 (p 3.8e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.169 (p 1.8e-54)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.110 (p 3.2e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.632 (p 3.6e-27)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.033 (p 3e-05)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.022 (p 0.0016)

### irish4g / cc3_tr1: failed checks

* per-session easy vs bba0: won 17/26, median +0.265, p 0.08
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.012
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.016
* scenario ireland_4g:train_B: -0.115 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.944 (p 1.7e-08)
* secondary, significantly worse: rebuffer s vs festive: +0.846 (p 2.8e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.023 (p 6.3e-09)
* secondary, significantly worse: stall events vs bola: +0.117 (p 1.7e-05)
* secondary, significantly worse: stall events vs festive: +0.068 (p 0.0026)
* secondary, significantly worse: stall events vs robustmpc: +0.175 (p 6.8e-08)
* secondary, significantly worse: sessions with a stall vs bola: +0.083 (p 4.4e-07)
* secondary, significantly worse: sessions with a stall vs festive: +0.158 (p 2.6e-15)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.069 (p 8.2e-05)
* secondary, significantly worse: longest stall s vs bola: +0.728 (p 6.5e-09)
* secondary, significantly worse: longest stall s vs festive: +0.884 (p 2.7e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +2.442 (p 2.6e-48)
* secondary, significantly worse: switches vs hlsjs: +7.680 (p 1.3e-91)
* secondary, significantly worse: switches vs festive: +6.553 (p 7.1e-94)
* secondary, significantly worse: switches vs robustmpc: +2.295 (p 1.5e-34)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.197 (p 3.7e-56)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.490 (p 7.1e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.588 (p 4.7e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.212 (p 7e-63)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.361 (p 1.8e-29)
* secondary, significantly worse: oscillations vs hlsjs: +2.946 (p 5.2e-82)
* secondary, significantly worse: oscillations vs festive: +2.875 (p 5.8e-83)
* secondary, significantly worse: oscillations vs robustmpc: +1.878 (p 1.5e-49)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.104 (p 0.0003)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.625 (p 1.6e-27)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.018 (p 0.016)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.027 (p 0.13)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.006 (p 0.17)

### irish4g / cl3_tr1: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.016
* scenario ireland_4g:train_B: -0.215 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.730 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.289 (p 3.8e-12)
* secondary, significantly worse: rebuffer s vs festive: +1.191 (p 2.8e-08)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.369 (p 1.4e-12)
* secondary, significantly worse: stall events vs bola: +0.183 (p 2.2e-09)
* secondary, significantly worse: stall events vs festive: +0.134 (p 1.4e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.241 (p 2e-12)
* secondary, significantly worse: sessions with a stall vs bola: +0.125 (p 8.2e-12)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.069 (p 0.00034)
* secondary, significantly worse: sessions with a stall vs festive: +0.200 (p 2.7e-20)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.112 (p 4.9e-09)
* secondary, significantly worse: longest stall s vs bola: +0.974 (p 2.9e-12)
* secondary, significantly worse: longest stall s vs festive: +1.129 (p 3.6e-11)
* secondary, significantly worse: longest stall s vs robustmpc: +0.223 (p 1.9e-09)
* secondary, significantly worse: switches vs dashjs_throughput: +2.110 (p 3.3e-40)
* secondary, significantly worse: switches vs hlsjs: +7.347 (p 8.9e-91)
* secondary, significantly worse: switches vs festive: +6.220 (p 1.4e-93)
* secondary, significantly worse: switches vs robustmpc: +1.963 (p 4.2e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.184 (p 1.1e-50)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.477 (p 6e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.575 (p 6.8e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.199 (p 1.4e-54)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.220 (p 5.2e-26)
* secondary, significantly worse: oscillations vs hlsjs: +2.805 (p 1.3e-80)
* secondary, significantly worse: oscillations vs festive: +2.734 (p 1.4e-81)
* secondary, significantly worse: oscillations vs robustmpc: +1.737 (p 4.2e-44)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.556 (p 1.8e-22)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.031 (p 0.00044)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.020 (p 0.0069)
* secondary, significantly worse: QoE mu 50 vs bola: -0.051 (p 5.2e-14)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.003 (p 0.89)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.035 (p 0.18)

### irish4g / tr1_ev48: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.073
* scenario ireland_4g:train_B: 0.429 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.744 (p 7e-07)
* secondary, significantly worse: rebuffer s vs festive: +0.646 (p 0.0001)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.823 (p 1e-06)
* secondary, significantly worse: stall events vs bola: +0.088 (p 0.00025)
* secondary, significantly worse: stall events vs festive: +0.039 (p 0.0054)
* secondary, significantly worse: stall events vs robustmpc: +0.146 (p 7.5e-07)
* secondary, significantly worse: sessions with a stall vs bola: +0.103 (p 6.7e-09)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.047 (p 0.0092)
* secondary, significantly worse: sessions with a stall vs festive: +0.178 (p 1.1e-17)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.090 (p 7.5e-07)
* secondary, significantly worse: longest stall s vs bola: +0.704 (p 2e-07)
* secondary, significantly worse: longest stall s vs festive: +0.859 (p 1.2e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +2.775 (p 1.6e-53)
* secondary, significantly worse: switches vs hlsjs: +8.012 (p 1.2e-90)
* secondary, significantly worse: switches vs festive: +6.885 (p 1.8e-94)
* secondary, significantly worse: switches vs robustmpc: +2.627 (p 1.5e-38)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.183 (p 5.7e-54)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.477 (p 1.7e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.574 (p 5.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.198 (p 4.3e-57)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.607 (p 7.5e-36)
* secondary, significantly worse: oscillations vs hlsjs: +3.192 (p 9.7e-82)
* secondary, significantly worse: oscillations vs festive: +3.120 (p 3.4e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.124 (p 1e-52)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.079 (p 0.00069)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.600 (p 1.1e-24)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.027 (p 0.00047)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.015 (p 0.029)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 14/14 | 0 | 14 | 12 |
| cz0 | 2.829 | 13.813 | 3.402 | 0.423 | 7/14 | 21 | 21 | 3 |
| cz1_tr1 | 3.106 | 14.152 | 3.625 | 0.796 | 11/14 | 13 | 15 | 2 |
| cc10 | 3.014 | 14.148 | 3.484 | 0.791 | 12/14 | 11 | 17 | 5 |
| cc5 | 2.998 | 14.148 | 3.468 | 0.773 | 11/14 | 13 | 17 | 4 |
| cc10_tr1 | 2.999 | 14.149 | 3.478 | 0.757 | 10/14 | 14 | 15 | 5 |
| cc5_tr1 | 2.982 | 14.149 | 3.463 | 0.733 | 10/14 | 14 | 15 | 5 |
| cc5_tr1_ev48 | 2.998 | 14.149 | 3.500 | 0.710 | 11/14 | 15 | 18 | 3 |
| cc3_tr1 | 2.963 | 14.108 | 3.455 | 0.695 | 9/14 | 16 | 15 | 5 |
| cl3_tr1 | 2.984 | 14.149 | 3.465 | 0.734 | 10/14 | 14 | 15 | 2 |
| tr1_ev48 | 3.194 | 14.278 | 3.703 | 0.900 | 12/14 | 7 | 15 | 4 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | cz0 | cz1_tr1 | cc10 | cc5 | cc10_tr1 | cc5_tr1 | cc5_tr1_ev48 | cc3_tr1 | cl3_tr1 | tr1_ev48 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.324 | 2.781 | 2.852 | 3.115 | 3.085 | 3.034 | 2.998 | 2.843 | 2.982 | 3.100 | 2.861 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.751 | 0.585 | 0.564 | 0.678 | 0.647 | 0.574 | 0.567 | 0.540 | 0.557 | 0.592 | 0.550 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.322 | 0.225 | 0.215 | 0.284 | 0.277 | 0.246 | 0.239 | 0.218 | 0.232 | 0.253 | 0.221 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.464 | 3.132 | 3.202 | 3.363 | 3.422 | 3.434 | 3.407 | 3.317 | 3.401 | 3.455 | 3.283 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.253 | 12.353 | 9.215 | 10.519 | 10.592 | 9.277 | 9.356 | 9.917 | 9.436 | 8.941 | 9.360 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.533 | 0.380 | 0.456 | 0.461 | 0.388 | 0.397 | 0.399 | 0.403 | 0.387 | 0.342 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.675 | 5.727 | 3.529 | 4.453 | 4.522 | 3.654 | 3.702 | 4.038 | 3.740 | 3.291 | 3.754 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 4.916 | 5.063 | 5.132 | 5.112 | 5.024 | 5.003 | 4.971 | 4.985 | 5.029 | 5.116 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.657 | 2.620 | 2.632 | 2.642 | 2.649 | 2.633 | 2.635 | 2.632 | 2.636 | 2.632 | 2.639 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.334 | -0.473 | -0.245 | -0.520 | -0.515 | -0.478 | -0.471 | -0.347 | -0.479 | -0.539 | -0.163 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.647 | 1.539 | 1.597 | 1.590 | 1.591 | 1.571 | 1.571 | 1.552 | 1.568 | 1.588 | 1.574 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.987 | 2.296 | 2.726 | 2.558 | 2.537 | 2.611 | 2.585 | 2.599 | 2.560 | 2.596 | 2.851 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.273 | 1.230 | 1.966 | 1.647 | 1.615 | 1.834 | 1.792 | 1.802 | 1.754 | 1.821 | 2.166 |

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
* secondary, significantly worse: switches vs dashjs_throughput: +3.675 (p 8.7e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.093 (p 0.00053)
* secondary, significantly worse: switches vs hlsjs: +7.021 (p 1.2e-43)
* secondary, significantly worse: switches vs festive: +5.747 (p 4.9e-45)
* secondary, significantly worse: switches vs robustmpc: +3.038 (p 1.6e-26)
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
* secondary, worse mean (n.s.): switches vs bola: +0.180 (p 0.37)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.145 (p 0.23)

### v3pool / cc10: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.539, p 0.07
* mean easy vs bba0: tie (+0.578, p 0.093)
* per-session easy vs bba0: won 8/11, median +0.224, p 0.069
* mean easy vs hlsjs: tie (+1.272, p 0.091)
* per-session easy vs hlsjs: won 6/11, median +0.077, p 0.21
* scenario ireland_5g:static per-session vs dashjs_throughput: won 16/41, median -0.779
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.176
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.145
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.014
* scenario belgium_4g:bicycle: 11.158 vs best competitor 11.309
* scenario belgium_4g:train: 7.065 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +4.979 (p 1e-39)
* secondary, significantly worse: switches vs bola: +1.484 (p 0.00031)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.398 (p 8e-09)
* secondary, significantly worse: switches vs hlsjs: +8.325 (p 2.1e-44)
* secondary, significantly worse: switches vs festive: +7.052 (p 2.3e-46)
* secondary, significantly worse: switches vs robustmpc: +4.343 (p 3.9e-34)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.230 (p 3.7e-40)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.346 (p 3.2e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.416 (p 5.9e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.233 (p 2.1e-37)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.183 (p 8.7e-35)
* secondary, significantly worse: oscillations vs bola: +0.882 (p 0.0025)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.069 (p 0.00044)
* secondary, significantly worse: oscillations vs hlsjs: +4.356 (p 4.4e-42)
* secondary, significantly worse: oscillations vs festive: +4.232 (p 4.7e-42)
* secondary, significantly worse: oscillations vs robustmpc: +3.343 (p 9.5e-37)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.430 (p 8.5e-25)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.142 (p 0.6)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.010 (p 0.85)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.095 (p 0.65)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.094 (p 1)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.007 (p 0.27)

### v3pool / cc5: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.539, p 0.07
* mean easy vs bba0: tie (+0.578, p 0.093)
* per-session easy vs bba0: won 8/11, median +0.224, p 0.069
* mean easy vs hlsjs: tie (+1.272, p 0.091)
* per-session easy vs hlsjs: won 6/11, median +0.077, p 0.21
* scenario ireland_5g:static per-session vs dashjs_throughput: won 15/41, median -0.785
* scenario ireland_5g:static per-session vs bba0: won 20/41, median +0.000
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.143
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.265
* scenario norway_3g:tram per-session vs bola: won 50/107, median -0.014
* scenario ireland_5g:static: 11.100 vs best competitor 11.180
* scenario belgium_4g:bicycle: 11.097 vs best competitor 11.309
* scenario belgium_4g:train: 7.112 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +5.052 (p 5.3e-40)
* secondary, significantly worse: switches vs bola: +1.557 (p 0.00014)
* secondary, significantly worse: switches vs dashjs_dynamic: +2.471 (p 2.2e-09)
* secondary, significantly worse: switches vs hlsjs: +8.398 (p 1.2e-44)
* secondary, significantly worse: switches vs festive: +7.125 (p 2.3e-46)
* secondary, significantly worse: switches vs robustmpc: +4.415 (p 9e-35)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.235 (p 7.4e-41)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.352 (p 1.5e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.422 (p 5.9e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.239 (p 1.1e-38)
* secondary, significantly worse: oscillations vs dashjs_throughput: +3.253 (p 3.6e-35)
* secondary, significantly worse: oscillations vs bola: +0.952 (p 0.0011)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +1.138 (p 0.00023)
* secondary, significantly worse: oscillations vs hlsjs: +4.426 (p 3.8e-42)
* secondary, significantly worse: oscillations vs festive: +4.301 (p 4e-42)
* secondary, significantly worse: oscillations vs robustmpc: +3.412 (p 6.7e-37)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.450 (p 4.1e-26)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.113 (p 0.49)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.154 (p 0.81)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.114 (p 0.62)
* secondary, worse mean (n.s.): QoE, switch weight 4 vs robustmpc: -0.039 (p 0.28)

### v3pool / cc10_tr1: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.539, p 0.073
* mean easy vs bba0: tie (+0.579, p 0.094)
* per-session easy vs bba0: won 9/11, median +0.245, p 0.082
* mean easy vs hlsjs: tie (+1.273, p 0.087)
* per-session easy vs hlsjs: won 6/11, median +0.077, p 0.21
* scenario ireland_5g:static per-session vs dashjs_throughput: won 15/41, median -0.727
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.249
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.069
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.029
* scenario norway_3g:car: 0.538 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.076 vs best competitor 11.309
* scenario belgium_4g:foot: 12.450 vs best competitor 12.498
* scenario belgium_4g:train: 7.033 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.737 (p 3.2e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.156 (p 0.00053)
* secondary, significantly worse: switches vs hlsjs: +7.083 (p 9.9e-44)
* secondary, significantly worse: switches vs festive: +5.810 (p 1.1e-45)
* secondary, significantly worse: switches vs robustmpc: +3.100 (p 1.6e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.163 (p 7.6e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.279 (p 9.9e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.349 (p 8.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.166 (p 2.2e-28)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.384 (p 1.3e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.557 (p 2.5e-40)
* secondary, significantly worse: oscillations vs festive: +3.433 (p 2.2e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.543 (p 4.3e-31)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.202 (p 2.7e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.538 (p 8.2e-28)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.061 (p 0.14)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.166 (p 0.8)
* secondary, worse mean (n.s.): switches vs bola: +0.242 (p 0.31)
* secondary, worse mean (n.s.): oscillations vs bola: +0.083 (p 0.41)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.270 (p 0.15)

### v3pool / cc5_tr1: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.539, p 0.073
* mean easy vs bba0: tie (+0.579, p 0.094)
* per-session easy vs bba0: won 9/11, median +0.245, p 0.082
* mean easy vs hlsjs: tie (+1.273, p 0.087)
* per-session easy vs hlsjs: won 6/11, median +0.077, p 0.21
* scenario ireland_5g:static per-session vs dashjs_throughput: won 14/41, median -0.779
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.249
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.069
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.029
* scenario ireland_5g:static: 11.145 vs best competitor 11.180
* scenario norway_3g:car: 0.538 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.076 vs best competitor 11.309
* scenario belgium_4g:train: 6.965 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.817 (p 1e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.235 (p 0.00024)
* secondary, significantly worse: switches vs hlsjs: +7.163 (p 6.7e-44)
* secondary, significantly worse: switches vs festive: +5.889 (p 1.2e-45)
* secondary, significantly worse: switches vs robustmpc: +3.180 (p 3e-27)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.171 (p 1.6e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.287 (p 6.7e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.357 (p 8.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.174 (p 5.3e-29)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.433 (p 1.7e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.606 (p 2.5e-40)
* secondary, significantly worse: oscillations vs festive: +3.481 (p 2.7e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.592 (p 2.8e-31)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.223 (p 1e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.559 (p 2.3e-29)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.026 (p 0.089)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.139 (p 0.62)
* secondary, worse mean (n.s.): switches vs bola: +0.322 (p 0.24)
* secondary, worse mean (n.s.): oscillations vs bola: +0.131 (p 0.35)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.318 (p 0.13)

### v3pool / cc5_tr1_ev48: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.539, p 0.073
* mean easy vs bba0: tie (+0.579, p 0.094)
* per-session easy vs bba0: won 9/11, median +0.245, p 0.082
* mean easy vs hlsjs: tie (+1.273, p 0.087)
* per-session easy vs hlsjs: won 6/11, median +0.077, p 0.21
* scenario ireland_5g:static per-session vs dashjs_throughput: won 14/41, median -0.850
* scenario ireland_5g:static per-session vs bba0: won 20/41, median -0.041
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.239
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.027
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.212
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.047
* scenario ireland_5g:static: 11.126 vs best competitor 11.180
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.921 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +4.377 (p 2.4e-37)
* secondary, significantly worse: switches vs bola: +0.882 (p 0.011)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.796 (p 1.1e-06)
* secondary, significantly worse: switches vs hlsjs: +7.723 (p 4.9e-44)
* secondary, significantly worse: switches vs festive: +6.450 (p 4.4e-46)
* secondary, significantly worse: switches vs robustmpc: +3.740 (p 1.1e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.173 (p 1.7e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.290 (p 4.9e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.360 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.176 (p 2e-32)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.768 (p 3.7e-30)
* secondary, significantly worse: oscillations vs bola: +0.467 (p 0.046)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.654 (p 0.016)
* secondary, significantly worse: oscillations vs hlsjs: +3.941 (p 3.9e-41)
* secondary, significantly worse: oscillations vs festive: +3.817 (p 3.9e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.927 (p 9.4e-35)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.255 (p 2.9e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.591 (p 3.4e-31)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.049 (p 0.21)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.012 (p 0.098)
* secondary, worse mean (n.s.): log QoE vs bola: -0.013 (p 0.28)

### v3pool / cc3_tr1: failed checks

* mean easy vs dashjs_throughput: tie (+0.566, p 0.064)
* per-session easy vs dashjs_throughput: won 6/11, median +0.539, p 0.13
* mean easy vs bba0: tie (+0.538, p 0.13)
* per-session easy vs bba0: won 8/11, median +0.245, p 0.21
* mean easy vs hlsjs: tie (+1.232, p 0.1)
* per-session easy vs hlsjs: won 6/11, median +0.077, p 0.28
* scenario ireland_5g:static per-session vs dashjs_throughput: won 14/41, median -0.779
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* scenario ireland_5g:driving per-session vs bba0: won 13/37, median -0.267
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.069
* scenario norway_3g:tram per-session vs bola: won 44/107, median -0.029
* scenario belgium_4g:bus: 13.896 vs best competitor 13.966
* scenario ireland_5g:static: 11.137 vs best competitor 11.180
* scenario norway_3g:car: 0.538 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.117 vs best competitor 11.309
* scenario belgium_4g:train: 6.676 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.896 (p 4.3e-36)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.315 (p 0.0001)
* secondary, significantly worse: switches vs hlsjs: +7.242 (p 6.2e-44)
* secondary, significantly worse: switches vs festive: +5.969 (p 1.3e-45)
* secondary, significantly worse: switches vs robustmpc: +3.260 (p 2.8e-28)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.177 (p 1.2e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.294 (p 4.1e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.364 (p 8.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.181 (p 2.3e-30)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.471 (p 1.1e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.644 (p 1.3e-40)
* secondary, significantly worse: oscillations vs festive: +3.519 (p 1.1e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.630 (p 4.3e-32)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.241 (p 6.9e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.577 (p 4.3e-31)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.010 (p 0.067)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.133 (p 0.61)
* secondary, worse mean (n.s.): switches vs bola: +0.401 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs bola: +0.170 (p 0.32)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.356 (p 0.11)

### v3pool / cl3_tr1: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.539, p 0.073
* mean easy vs bba0: tie (+0.579, p 0.094)
* per-session easy vs bba0: won 9/11, median +0.245, p 0.082
* mean easy vs hlsjs: tie (+1.273, p 0.087)
* per-session easy vs hlsjs: won 6/11, median +0.077, p 0.21
* scenario ireland_5g:static per-session vs dashjs_throughput: won 15/41, median -0.727
* scenario ireland_5g:static per-session vs hlsjs: won 16/41, median -0.185
* scenario ireland_5g:driving per-session vs bba0: won 15/37, median -0.249
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.008
* scenario norway_3g:car: 0.538 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.076 vs best competitor 11.309
* scenario belgium_4g:foot: 12.450 vs best competitor 12.498
* scenario belgium_4g:train: 7.033 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.401 (p 4e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.820 (p 0.0049)
* secondary, significantly worse: switches vs hlsjs: +6.747 (p 7.1e-44)
* secondary, significantly worse: switches vs festive: +5.474 (p 2.3e-45)
* secondary, significantly worse: switches vs robustmpc: +2.765 (p 8.7e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.162 (p 3.5e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.278 (p 7.1e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.348 (p 9.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.165 (p 5.1e-28)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.021 (p 9e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.194 (p 2.2e-40)
* secondary, significantly worse: oscillations vs festive: +3.069 (p 3.8e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.180 (p 2.5e-29)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.197 (p 8.5e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.533 (p 1.2e-27)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.127 (p 0.35)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.188 (p 0.94)

### v3pool / tr1_ev48: failed checks

* mean easy vs hlsjs: tie (+1.403, p 0.055)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 7.432 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.820 (p 5e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.239 (p 0.00046)
* secondary, significantly worse: switches vs hlsjs: +7.166 (p 1.7e-42)
* secondary, significantly worse: switches vs festive: +5.893 (p 2.8e-45)
* secondary, significantly worse: switches vs robustmpc: +3.183 (p 3.4e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.117 (p 2.2e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.233 (p 7.8e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.303 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.120 (p 1.1e-25)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.484 (p 1.6e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.657 (p 5.8e-40)
* secondary, significantly worse: oscillations vs festive: +3.533 (p 7.9e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.644 (p 8e-32)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.110 (p 8e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.446 (p 5.6e-20)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.015 (p 0.1)
* secondary, worse mean (n.s.): switches vs bola: +0.325 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs bola: +0.183 (p 0.2)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.370 (p 0.097)
