# v4 development run v4_d19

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
| orb3 | 12.077 | 4.716 | 1.116 | 3.654 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| ow05_ff12 | 12.121 | 4.823 | 1.213 | 3.755 |
| orb25 | 12.118 | 4.735 | 1.133 | 3.673 |
| orb35 | 11.975 | 4.683 | 1.155 | 3.646 |
| ozs0 | 12.121 | 4.828 | **1.216** | 3.758 |
| ozs1 | 12.121 | 4.823 | 1.213 | 3.755 |
| orb3_ozs0 | 12.077 | 4.720 | 1.119 | 3.657 |
| orb3_ff11 | 12.139 | 4.741 | 1.113 | 3.670 |
| orb3_ow1 | 12.077 | 4.720 | 1.159 | 3.672 |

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
| orb3 | 14.468 | 14.214 | 11.615 | 12.056 | 0.499 | -1.409 | 5.786 | -1.946 | -5.858 | 0.672 | 11.075 | 12.947 | 7.359 | -0.911 | 14.761 | 9.493 | 7.114 | 8.856 | 4.086 | 2.386 | 2.000 | 1.243 | 3.164 | -5.145 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| ow05_ff12 | 14.468 | 14.214 | 11.704 | 12.054 | 0.499 | -1.409 | 5.988 | -1.946 | -5.858 | 0.672 | 11.752 | 12.978 | 7.359 | -0.911 | 14.761 | 9.585 | 7.056 | 9.015 | 4.255 | 2.829 | 2.027 | 1.329 | 3.271 | -5.090 |
| orb25 | 14.468 | 14.214 | 11.615 | 12.054 | 0.499 | -1.409 | 5.808 | -1.946 | -5.858 | 0.672 | 11.075 | 12.947 | 7.359 | -0.911 | 14.761 | 9.578 | 7.108 | 8.930 | 4.105 | 2.309 | 2.016 | 1.263 | 3.198 | -5.121 |
| orb35 | 14.468 | 14.214 | 11.575 | 12.110 | 0.499 | -1.409 | 5.875 | -1.963 | -5.858 | 0.672 | 11.075 | 12.947 | 7.019 | -0.911 | 14.761 | 9.284 | 7.068 | 8.845 | 4.023 | 2.388 | 1.976 | 1.209 | 3.284 | -5.191 |
| ozs0 | 14.468 | 14.214 | 11.704 | 12.054 | 0.499 | -1.357 | 5.988 | -1.952 | -5.859 | 0.672 | 11.752 | 12.978 | 7.359 | -0.900 | 14.761 | 9.585 | 7.056 | 9.015 | 4.260 | 2.829 | 2.027 | 1.338 | 3.270 | -5.091 |
| ozs1 | 14.468 | 14.214 | 11.704 | 12.054 | 0.499 | -1.409 | 5.988 | -1.946 | -5.858 | 0.672 | 11.752 | 12.978 | 7.359 | -0.911 | 14.761 | 9.585 | 7.056 | 9.015 | 4.255 | 2.829 | 2.027 | 1.329 | 3.271 | -5.090 |
| orb3_ozs0 | 14.468 | 14.214 | 11.615 | 12.056 | 0.499 | -1.357 | 5.786 | -1.952 | -5.859 | 0.672 | 11.075 | 12.947 | 7.359 | -0.899 | 14.761 | 9.493 | 7.114 | 8.856 | 4.091 | 2.386 | 2.000 | 1.252 | 3.163 | -5.146 |
| orb3_ff11 | 14.522 | 14.214 | 11.615 | 12.066 | 0.499 | -1.409 | 5.808 | -1.946 | -5.858 | 0.672 | 11.075 | 12.947 | 7.618 | -0.911 | 14.761 | 9.602 | 7.212 | 8.937 | 4.101 | 2.415 | 2.000 | 1.243 | 3.183 | -5.253 |
| orb3_ow1 | 14.468 | 14.214 | 11.570 | 12.062 | 0.498 | -1.404 | 5.784 | -1.946 | -5.858 | 0.672 | 11.102 | 12.961 | 7.359 | -0.898 | 14.761 | 9.493 | 7.112 | 8.850 | 4.090 | 2.384 | 2.000 | 1.278 | 3.303 | -5.196 |

orb3: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
ow05_ff12: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
orb25: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
orb35: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
ozs0: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
ozs1: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
orb3_ozs0: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
orb3_ff11: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
orb3_ow1: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)

## orb3 minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.617 | [+1.440, +1.807] | 717/879 | 2.6e-57 | 2e-92 | BETTER |
| pooled | bola | +0.793 | [+0.669, +0.918] | 584/879 | 1.1e-32 | 9.3e-38 | BETTER |
| pooled | dashjs_dynamic | +2.097 | [+1.942, +2.264] | 780/879 | 4.7e-108 | 1.7e-119 | BETTER |
| pooled | bba0 | +9.149 | [+8.244, +10.092] | 699/879 | 4.3e-69 | 2.5e-86 | BETTER |
| pooled | hlsjs | +3.835 | [+3.333, +4.374] | 715/879 | 4.6e-42 | 2.7e-95 | BETTER |
| pooled | festive | +4.643 | [+4.272, +5.003] | 746/879 | 2.5e-104 | 1e-107 | BETTER |
| pooled | robustmpc | +0.770 | [+0.668, +0.868] | 688/879 | 2.1e-45 | 1.6e-65 | BETTER |
| pooled | pensieve_v12 | +1.605 | [+1.340, +1.894] | 684/879 | 1.2e-27 | 2.5e-53 | BETTER |
| pooled | pensieve_ctrl13 | +1.648 | [+1.374, +1.947] | 664/879 | 1.3e-27 | 1.9e-47 | BETTER |
| easy | dashjs_throughput | +1.152 | [+0.835, +1.467] | 32/37 | 2.8e-08 | 3.1e-08 | BETTER |
| easy | bola | +2.057 | [+1.608, +2.557] | 37/37 | 5.9e-10 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.538 | [+2.032, +3.052] | 36/37 | 1.4e-11 | 5.8e-11 | BETTER |
| easy | bba0 | +0.574 | [+0.176, +0.988] | 28/37 | 0.01 | 0.0077 | BETTER |
| easy | hlsjs | +2.262 | [+1.449, +3.157] | 26/37 | 1.4e-05 | 5.4e-05 | BETTER |
| easy | festive | +11.838 | [+10.744, +12.878] | 37/37 | 1.2e-21 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.558 | [+1.216, +1.916] | 35/37 | 3.5e-10 | 2.6e-10 | BETTER |
| easy | pensieve_v12 | +1.611 | [+0.803, +2.565] | 32/37 | 0.0013 | 1.4e-05 | BETTER |
| easy | pensieve_ctrl13 | +1.465 | [+0.689, +2.338] | 30/37 | 0.0015 | 0.00031 | BETTER |
| medium | dashjs_throughput | +1.627 | [+1.389, +1.907] | 414/507 | 1.4e-30 | 2.8e-52 | BETTER |
| medium | bola | +0.909 | [+0.757, +1.061] | 345/507 | 1.1e-27 | 1.2e-25 | BETTER |
| medium | dashjs_dynamic | +2.225 | [+2.021, +2.441] | 456/507 | 4.3e-69 | 2.5e-71 | BETTER |
| medium | bba0 | +9.499 | [+8.283, +10.777] | 399/507 | 7.2e-42 | 5.1e-49 | BETTER |
| medium | hlsjs | +3.894 | [+3.292, +4.556] | 414/507 | 2.9e-29 | 8.9e-56 | BETTER |
| medium | festive | +5.285 | [+4.807, +5.768] | 442/507 | 1.2e-72 | 1.9e-67 | BETTER |
| medium | robustmpc | +0.786 | [+0.656, +0.910] | 401/507 | 2.9e-29 | 2e-37 | BETTER |
| medium | pensieve_v12 | +1.727 | [+1.338, +2.160] | 384/507 | 1.7e-15 | 2.8e-26 | BETTER |
| medium | pensieve_ctrl13 | +1.736 | [+1.340, +2.173] | 370/507 | 3.3e-15 | 3.7e-22 | BETTER |
| hard | dashjs_throughput | +1.655 | [+1.385, +1.946] | 271/335 | 3.9e-26 | 3.3e-37 | BETTER |
| hard | bola | +0.479 | [+0.263, +0.696] | 202/335 | 2.1e-05 | 1.1e-07 | BETTER |
| hard | dashjs_dynamic | +1.854 | [+1.594, +2.122] | 288/335 | 1.1e-33 | 4.6e-44 | BETTER |
| hard | bba0 | +9.567 | [+8.098, +11.087] | 272/335 | 5.7e-29 | 7.8e-38 | BETTER |
| hard | hlsjs | +3.920 | [+3.026, +4.983] | 275/335 | 4.3e-14 | 7.8e-38 | BETTER |
| hard | festive | +2.875 | [+2.378, +3.373] | 267/335 | 7.4e-25 | 1.1e-34 | BETTER |
| hard | robustmpc | +0.659 | [+0.492, +0.832] | 252/335 | 4.3e-13 | 3.6e-24 | BETTER |
| hard | pensieve_v12 | +1.422 | [+1.063, +1.813] | 268/335 | 7e-13 | 6.8e-26 | BETTER |
| hard | pensieve_ctrl13 | +1.535 | [+1.152, +1.953] | 264/335 | 3.5e-13 | 2.3e-25 | BETTER |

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
| orb3 | 3.654 | 2.172 | -1.803 | -10.159 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| ow05_ff12 | 3.755 | 2.424 | -1.801 | -10.252 |
| orb25 | 3.673 | 2.193 | -1.803 | -10.249 |
| orb35 | 3.646 | 2.057 | -1.798 | -9.810 |
| ozs0 | 3.758 | 2.424 | -1.801 | -10.216 |
| ozs1 | 3.755 | 2.424 | -1.801 | -10.252 |
| orb3_ozs0 | 3.657 | 2.172 | -1.802 | -10.124 |
| orb3_ff11 | 3.670 | 2.177 | -1.824 | -10.185 |
| orb3_ow1 | 3.672 | 2.158 | -1.786 | -9.955 |

orb3 CVaR10 minus each competitor's: dashjs_throughput +4.845, bola +0.800, dashjs_dynamic +4.147, bba0 +37.908, hlsjs +14.230, festive +2.085, robustmpc +0.220, pensieve_v12 +5.398, pensieve_ctrl13 +5.929

## Every benchmark metric, pooled (mean per session; last columns: orb3 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | orb3 | E | ow05_ff12 | orb25 | orb35 | ozs0 | ozs1 | orb3_ozs0 | orb3_ff11 | orb3_ow1 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.654 | 3.785 | 3.755 | 3.673 | 3.646 | 3.758 | 3.755 | 3.657 | 3.670 | 3.672 | +0.770 | 1.2e-65 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 4.928 | 5.497 | 5.055 | 4.957 | 4.891 | 5.056 | 5.055 | 4.929 | 4.954 | 4.931 | +0.640 | 1.6e-65 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -0.051 | -1.189 | -0.024 | -0.057 | 0.027 | -0.012 | -0.024 | -0.038 | -0.062 | 0.013 | +1.149 | 4.3e-58 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 1.994 | 2.073 | 2.030 | 2.002 | 1.988 | 2.029 | 2.030 | 1.993 | 1.991 | 1.998 | +0.045 | 1.6e-11 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.165 | 8.862 | 8.427 | 8.227 | 8.099 | 8.429 | 8.427 | 8.168 | 8.159 | 8.178 | +0.402 | 8.9e-34 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.817 | 2.916 | 2.878 | 2.834 | 2.800 | 2.878 | 2.878 | 2.817 | 2.813 | 2.816 | +0.043 | 5.3e-12 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 5.904 | 6.741 | 6.088 | 5.948 | 5.842 | 6.088 | 6.088 | 5.904 | 5.930 | 5.900 | +0.737 | 7e-81 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.533 | 0.641 | 0.554 | 0.538 | 0.526 | 0.554 | 0.554 | 0.533 | 0.534 | 0.533 | +0.057 | 4.6e-69 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 51.3% | 58.6% | 54.1% | 52.0% | 50.6% | 54.1% | 54.1% | 51.4% | 51.3% | 51.4% | +0.011 | 0.00021 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 3.669 | 5.499 | 3.776 | 3.706 | 3.545 | 3.763 | 3.776 | 3.656 | 3.708 | 3.604 | +0.133 | 0.66 | tie |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.586 | 0.999 | 0.612 | 0.589 | 0.592 | 0.613 | 0.612 | 0.587 | 0.602 | 0.588 | -0.014 | 0.73 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 30.3% | 46.8% | 31.9% | 30.4% | 29.7% | 31.9% | 31.9% | 30.3% | 31.3% | 30.3% | +0.015 | 0.38 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.013 | 0.021 | 0.014 | 0.014 | 0.013 | 0.014 | 0.014 | 0.013 | 0.014 | 0.013 | +0.000 | 0.65 | tie |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 2.1e-107 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 9.337 | 10.453 | 10.146 | 9.513 | 9.146 | 10.185 | 10.146 | 9.379 | 9.315 | 9.306 | +2.163 | 6.8e-42 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.507 | 0.615 | 0.555 | 0.519 | 0.493 | 0.555 | 0.555 | 0.508 | 0.504 | 0.506 | +0.145 | 5.4e-59 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 5.904 | 6.741 | 6.088 | 5.948 | 5.842 | 6.088 | 6.088 | 5.904 | 5.930 | 5.900 | +0.737 | 7e-81 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.743 | 2.341 | 1.778 | 1.755 | 1.703 | 1.774 | 1.778 | 1.739 | 1.756 | 1.722 | -0.178 | 1.9e-36 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.507 | 0.615 | 0.555 | 0.519 | 0.493 | 0.555 | 0.555 | 0.508 | 0.504 | 0.506 | +0.145 | 5.4e-59 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.051 | 3.251 | 3.131 | 3.073 | 3.032 | 3.131 | 3.131 | 3.052 | 3.049 | 3.051 | +0.049 | 2.5e-09 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.357 | 4.197 | 4.344 | 4.356 | 4.358 | 4.343 | 4.344 | 4.357 | 4.351 | 4.357 | +0.007 | 6.1e-18 | better |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.179 | 0.305 | 0.187 | 0.180 | 0.181 | 0.188 | 0.187 | 0.180 | 0.184 | 0.180 | -0.004 | 0.87 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.347 | 4.324 | 3.417 | 3.357 | 3.193 | 3.407 | 3.417 | 3.337 | 3.369 | 3.323 | -0.384 | 7.7e-39 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.168 | 3.533 | 3.196 | 3.184 | 3.146 | 3.196 | 3.196 | 3.167 | 3.139 | 3.164 | +0.864 | 1.9e-13 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 13.9% | 13.0% | 14.0% | 13.9% | 13.9% | 14.1% | 14.0% | 14.0% | 14.0% | 14.0% | +0.021 | 2.1e-27 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.837 | 1.849 | 1.813 | 1.831 | 1.847 | 1.814 | 1.813 | 1.837 | 1.850 | 1.838 | +0.445 | 2.8e-82 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.282 | 3.785 | 3.726 | 3.392 | 3.166 | 3.755 | 3.726 | 3.314 | 3.255 | 3.262 | +2.121 | 3e-79 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 144.799 | 165.317 | 149.303 | 145.866 | 143.269 | 149.298 | 149.303 | 144.795 | 145.424 | 144.704 | +18.074 | 7.2e-81 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.547 | 10.756 | 11.427 | 11.519 | 11.579 | 11.430 | 11.427 | 11.550 | 11.531 | 11.548 | -0.222 | 1e-35 | worse |
| decision time ms | 0.017 | 0.021 | 0.023 | 0.017 | 0.018 | 0.022 | 1.868 | 0.454 | 0.446 | 20.806 | 21.140 | 20.698 | 20.743 | 20.775 | 20.709 | 20.692 | 20.752 | 20.756 | 20.739 | +18.938 | 5.6e-144 | worse |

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
| ow05_ff12 | 4.748 / 0.288 / 3.23 | 0.877 / 0.246 / 1.45 | 5.057 / 0.244 / 5.27 | 4.047 / 0.349 / 4.11 |
| orb3 | 4.689 / 0.288 / 3.23 | 0.854 / 0.238 / 1.42 | 5.017 / 0.244 / 5.27 | 3.916 / 0.327 / 3.96 |
| orb25 | 4.697 / 0.288 / 3.23 | 0.853 / 0.238 / 1.42 | 5.018 / 0.244 / 5.27 | 3.943 / 0.329 / 4.02 |
| orb35 | 4.682 / 0.288 / 3.23 | 0.837 / 0.238 / 1.42 | 5.077 / 0.244 / 5.04 | 3.899 / 0.319 / 3.81 |
| ozs0 | 4.747 / 0.288 / 3.23 | 0.887 / 0.246 / 1.42 | 5.067 / 0.244 / 5.23 | 4.050 / 0.349 / 4.11 |
| ozs1 | 4.748 / 0.288 / 3.23 | 0.877 / 0.246 / 1.45 | 5.057 / 0.244 / 5.27 | 4.047 / 0.349 / 4.11 |
| orb3_ozs0 | 4.688 / 0.288 / 3.23 | 0.863 / 0.238 / 1.39 | 5.027 / 0.244 / 5.23 | 3.918 / 0.327 / 3.95 |
| orb3_ff11 | 4.699 / 0.288 / 3.23 | 0.866 / 0.238 / 1.42 | 5.026 / 0.244 / 5.27 | 3.934 / 0.342 / 4.02 |
| orb3_ow1 | 4.688 / 0.288 / 3.23 | 0.866 / 0.238 / 1.39 | 5.017 / 0.244 / 5.27 | 3.941 / 0.327 / 3.87 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| ow05_ff12 | 3.755 | 12.121 | 4.823 | 1.213 | 22/24 | 2 | 26 | 4 |
| orb3 | 3.654 | 12.077 | 4.716 | 1.116 | 20/24 | 6 | 24 | 7 |
| orb25 | 3.673 | 12.118 | 4.735 | 1.133 | 20/24 | 6 | 25 | 4 |
| orb35 | 3.646 | 11.975 | 4.683 | 1.155 | 20/24 | 9 | 23 | 7 |
| ozs0 | 3.758 | 12.121 | 4.828 | 1.216 | 22/24 | 3 | 26 | 4 |
| ozs1 | 3.755 | 12.121 | 4.823 | 1.213 | 22/24 | 2 | 26 | 4 |
| orb3_ozs0 | 3.657 | 12.077 | 4.720 | 1.119 | 20/24 | 7 | 24 | 7 |
| orb3_ff11 | 3.670 | 12.139 | 4.741 | 1.113 | 20/24 | 7 | 24 | 7 |
| orb3_ow1 | 3.672 | 12.077 | 4.720 | 1.159 | 20/24 | 7 | 25 | 5 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ow05_ff12 | orb3 | orb25 | orb35 | ozs0 | ozs1 | orb3_ozs0 | orb3_ff11 | orb3_ow1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 3.776 | 3.669 | 3.706 | 3.545 | 3.763 | 3.776 | 3.656 | 3.708 | 3.604 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.612 | 0.586 | 0.589 | 0.592 | 0.613 | 0.612 | 0.587 | 0.602 | 0.588 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.319 | 0.303 | 0.304 | 0.297 | 0.319 | 0.319 | 0.303 | 0.313 | 0.303 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 3.417 | 3.347 | 3.357 | 3.193 | 3.407 | 3.417 | 3.337 | 3.369 | 3.323 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.146 | 9.337 | 9.513 | 9.146 | 10.185 | 10.146 | 9.379 | 9.315 | 9.306 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.555 | 0.507 | 0.519 | 0.493 | 0.555 | 0.555 | 0.508 | 0.504 | 0.506 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.726 | 3.282 | 3.392 | 3.166 | 3.755 | 3.726 | 3.314 | 3.255 | 3.262 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.088 | 5.904 | 5.948 | 5.842 | 6.088 | 6.088 | 5.904 | 5.930 | 5.900 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.878 | 2.817 | 2.834 | 2.800 | 2.878 | 2.878 | 2.817 | 2.813 | 2.816 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.024 | -0.051 | -0.057 | 0.027 | -0.012 | -0.024 | -0.038 | -0.062 | 0.013 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.030 | 1.994 | 2.002 | 1.988 | 2.029 | 2.030 | 1.993 | 1.991 | 1.998 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.200 | 3.146 | 3.154 | 3.152 | 3.203 | 3.200 | 3.150 | 3.166 | 3.166 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 2.089 | 2.132 | 2.115 | 2.166 | 2.092 | 2.089 | 2.134 | 2.157 | 2.154 |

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

### all / ow05_ff12: failed checks

* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs bola: +0.039 (p 0.0053)
* secondary, significantly worse: sessions with a stall vs festive: +0.093 (p 3.5e-09)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.031 (p 0.044)
* secondary, significantly worse: longest stall s vs bola: +0.312 (p 0.00018)
* secondary, significantly worse: longest stall s vs festive: +0.480 (p 0.0003)
* secondary, significantly worse: switches vs dashjs_throughput: +3.280 (p 3.9e-83)
* secondary, significantly worse: switches vs hlsjs: +7.895 (p 1.7e-130)
* secondary, significantly worse: switches vs festive: +6.720 (p 4.8e-135)
* secondary, significantly worse: switches vs robustmpc: +2.972 (p 1.7e-64)
* secondary, significantly worse: switches vs pensieve_v12: +1.614 (p 1e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.356 (p 1.2e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.182 (p 2.7e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.417 (p 2.1e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.505 (p 1.2e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.193 (p 1.5e-76)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.175 (p 1.2e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.160 (p 7e-47)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.165 (p 2e-72)
* secondary, significantly worse: oscillations vs hlsjs: +3.614 (p 1.1e-119)
* secondary, significantly worse: oscillations vs festive: +3.526 (p 1.3e-119)
* secondary, significantly worse: oscillations vs robustmpc: +2.564 (p 1.2e-91)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.451 (p 6.3e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.199 (p 0.002)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.213 (p 1.6e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.673 (p 1.9e-42)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.033 (p 0.00015)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.073 (p 0.31)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.240 (p 0.11)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.013 (p 0.43)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.018 (p 0.096)

### all / orb3: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.386 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.077 (p 1.3e-06)
* secondary, significantly worse: longest stall s vs bola: +0.241 (p 0.01)
* secondary, significantly worse: longest stall s vs festive: +0.410 (p 0.0058)
* secondary, significantly worse: switches vs dashjs_throughput: +2.471 (p 9.5e-59)
* secondary, significantly worse: switches vs hlsjs: +7.086 (p 2.4e-130)
* secondary, significantly worse: switches vs festive: +5.911 (p 8.2e-134)
* secondary, significantly worse: switches vs robustmpc: +2.163 (p 6.7e-42)
* secondary, significantly worse: switches vs pensieve_v12: +0.805 (p 1.4e-08)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.547 (p 3.6e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 6.6e-53)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.369 (p 3e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.458 (p 1.3e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.145 (p 6.2e-59)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.127 (p 2.5e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.112 (p 1.2e-32)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.721 (p 5.8e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.171 (p 7.2e-119)
* secondary, significantly worse: oscillations vs festive: +3.082 (p 1e-118)
* secondary, significantly worse: oscillations vs robustmpc: +2.121 (p 2.2e-79)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.397 (p 3.9e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.857 (p 2.8e-50)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.005 (p 2.7e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.094 (p 3.3e-18)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.079 (p 2e-12)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.133 (p 0.65)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.023 (p 0.1)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.015 (p 0.36)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.007 (p 0.39)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.030 (p 0.86)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.018 (p 0.054)
* secondary, worse mean (n.s.): log QoE vs bola: -0.006 (p 0.72)

### all / orb25: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.309 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.078 (p 8.4e-07)
* secondary, significantly worse: longest stall s vs bola: +0.252 (p 0.0088)
* secondary, significantly worse: longest stall s vs festive: +0.421 (p 0.0044)
* secondary, significantly worse: switches vs dashjs_throughput: +2.647 (p 1.1e-64)
* secondary, significantly worse: switches vs hlsjs: +7.263 (p 2.1e-130)
* secondary, significantly worse: switches vs festive: +6.088 (p 3.4e-134)
* secondary, significantly worse: switches vs robustmpc: +2.339 (p 1.7e-46)
* secondary, significantly worse: switches vs pensieve_v12: +0.982 (p 1.5e-11)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.724 (p 2.6e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.146 (p 1.3e-58)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.381 (p 2.9e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.470 (p 1.3e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.157 (p 2.7e-62)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.139 (p 8.8e-50)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.125 (p 1.7e-35)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.832 (p 1.3e-60)
* secondary, significantly worse: oscillations vs hlsjs: +3.281 (p 2.5e-119)
* secondary, significantly worse: oscillations vs festive: +3.192 (p 2.5e-119)
* secondary, significantly worse: oscillations vs robustmpc: +2.231 (p 8.8e-83)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.117 (p 0.048)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.353 (p 6.9e-24)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.813 (p 3.3e-48)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.077 (p 6.1e-14)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.001 (p 0.00019)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.062 (p 2.4e-09)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.003 (p 0.97)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.170 (p 0.52)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.024 (p 0.087)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.016 (p 0.31)

### all / orb35: failed checks

* mean easy vs bba0: tie (+0.472, p 0.054)
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.020
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* scenario belgium_4g:train: 7.019 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.388 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.072 (p 6.5e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +2.280 (p 1.4e-50)
* secondary, significantly worse: switches vs hlsjs: +6.895 (p 1.1e-129)
* secondary, significantly worse: switches vs festive: +5.720 (p 7.7e-133)
* secondary, significantly worse: switches vs robustmpc: +1.972 (p 1.2e-35)
* secondary, significantly worse: switches vs pensieve_v12: +0.614 (p 7.6e-06)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.356 (p 0.007)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.120 (p 1.3e-44)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.355 (p 3.1e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.444 (p 1.8e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.131 (p 6.1e-52)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.113 (p 1.3e-40)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.099 (p 5.2e-27)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.605 (p 3e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.055 (p 9.6e-118)
* secondary, significantly worse: oscillations vs festive: +2.966 (p 2e-117)
* secondary, significantly worse: oscillations vs robustmpc: +2.005 (p 6.8e-75)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.459 (p 1.2e-31)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.092 (p 0.049)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.919 (p 4.7e-53)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.067 (p 7.9e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.110 (p 2.3e-22)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.096 (p 3.2e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.009 (p 0.79)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.009 (p 0.59)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.088 (p 0.12)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.256 (p 0.063)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.035 (p 0.89)
* secondary, worse mean (n.s.): log QoE vs bola: -0.013 (p 0.63)

### all / ozs0: failed checks

* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.012
* scenario norway_3g:train: -1.357 vs best competitor -1.244
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs bola: +0.039 (p 0.0053)
* secondary, significantly worse: sessions with a stall vs festive: +0.093 (p 3.5e-09)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.031 (p 0.044)
* secondary, significantly worse: longest stall s vs bola: +0.302 (p 0.00025)
* secondary, significantly worse: longest stall s vs festive: +0.471 (p 0.00035)
* secondary, significantly worse: switches vs dashjs_throughput: +3.320 (p 3.4e-84)
* secondary, significantly worse: switches vs hlsjs: +7.935 (p 1.5e-130)
* secondary, significantly worse: switches vs festive: +6.760 (p 2.8e-135)
* secondary, significantly worse: switches vs robustmpc: +3.011 (p 1.5e-65)
* secondary, significantly worse: switches vs pensieve_v12: +1.654 (p 7.5e-26)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.396 (p 1.5e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.182 (p 1.1e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.417 (p 2.5e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.506 (p 7.4e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.193 (p 7.4e-77)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.175 (p 5.3e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.161 (p 2.4e-47)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.195 (p 6.3e-73)
* secondary, significantly worse: oscillations vs hlsjs: +3.644 (p 8.5e-120)
* secondary, significantly worse: oscillations vs festive: +3.555 (p 1e-119)
* secondary, significantly worse: oscillations vs robustmpc: +2.594 (p 1.7e-92)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.480 (p 1.4e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.229 (p 0.00086)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.213 (p 1.1e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.674 (p 1.7e-42)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.032 (p 0.00015)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.060 (p 0.34)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.227 (p 0.15)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.014 (p 0.4)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.018 (p 0.096)

### all / ozs1: failed checks

* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs bola: +0.039 (p 0.0053)
* secondary, significantly worse: sessions with a stall vs festive: +0.093 (p 3.5e-09)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.031 (p 0.044)
* secondary, significantly worse: longest stall s vs bola: +0.312 (p 0.00018)
* secondary, significantly worse: longest stall s vs festive: +0.480 (p 0.0003)
* secondary, significantly worse: switches vs dashjs_throughput: +3.280 (p 3.9e-83)
* secondary, significantly worse: switches vs hlsjs: +7.895 (p 1.7e-130)
* secondary, significantly worse: switches vs festive: +6.720 (p 4.8e-135)
* secondary, significantly worse: switches vs robustmpc: +2.972 (p 1.7e-64)
* secondary, significantly worse: switches vs pensieve_v12: +1.614 (p 1e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.356 (p 1.2e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.182 (p 2.7e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.417 (p 2.1e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.505 (p 1.2e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.193 (p 1.5e-76)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.175 (p 1.2e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.160 (p 7e-47)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.165 (p 2e-72)
* secondary, significantly worse: oscillations vs hlsjs: +3.614 (p 1.1e-119)
* secondary, significantly worse: oscillations vs festive: +3.526 (p 1.3e-119)
* secondary, significantly worse: oscillations vs robustmpc: +2.564 (p 1.2e-91)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.451 (p 6.3e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.199 (p 0.002)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.213 (p 1.6e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.673 (p 1.9e-42)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.033 (p 0.00015)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.073 (p 0.31)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.240 (p 0.11)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.013 (p 0.43)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.018 (p 0.096)

### all / orb3_ozs0: failed checks

* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.012
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* scenario norway_3g:train: -1.357 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.386 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.077 (p 1.3e-06)
* secondary, significantly worse: longest stall s vs bola: +0.232 (p 0.014)
* secondary, significantly worse: longest stall s vs festive: +0.401 (p 0.0066)
* secondary, significantly worse: switches vs dashjs_throughput: +2.513 (p 7.6e-60)
* secondary, significantly worse: switches vs hlsjs: +7.129 (p 2.2e-130)
* secondary, significantly worse: switches vs festive: +5.953 (p 4.7e-134)
* secondary, significantly worse: switches vs robustmpc: +2.205 (p 5.7e-43)
* secondary, significantly worse: switches vs pensieve_v12: +0.848 (p 2.6e-09)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.589 (p 1e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 2.9e-53)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.370 (p 2.9e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.458 (p 8.3e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.146 (p 2.8e-59)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.127 (p 1.2e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.113 (p 4.6e-33)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.753 (p 1.5e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.203 (p 5.1e-119)
* secondary, significantly worse: oscillations vs festive: +3.114 (p 7.7e-119)
* secondary, significantly worse: oscillations vs robustmpc: +2.152 (p 2.4e-80)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.397 (p 2.3e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.857 (p 2.5e-50)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.005 (p 3e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.093 (p 3.4e-18)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.079 (p 2e-12)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.120 (p 0.75)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.023 (p 0.1)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.015 (p 0.36)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.039 (p 0.24)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.030 (p 0.82)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.018 (p 0.054)
* secondary, worse mean (n.s.): log QoE vs bola: -0.008 (p 0.8)

### all / orb3_ff11: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* scenario belgium_4g:train: 7.618 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.415 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.033 (p 0.021)
* secondary, significantly worse: sessions with a stall vs festive: +0.088 (p 7.1e-08)
* secondary, significantly worse: longest stall s vs bola: +0.264 (p 0.0029)
* secondary, significantly worse: longest stall s vs festive: +0.433 (p 0.002)
* secondary, significantly worse: switches vs dashjs_throughput: +2.449 (p 7.5e-58)
* secondary, significantly worse: switches vs hlsjs: +7.065 (p 4.6e-130)
* secondary, significantly worse: switches vs festive: +5.890 (p 9.7e-134)
* secondary, significantly worse: switches vs robustmpc: +2.141 (p 5.4e-41)
* secondary, significantly worse: switches vs pensieve_v12: +0.784 (p 2.2e-08)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.526 (p 5e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.131 (p 4.5e-51)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.366 (p 4.4e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.455 (p 1.3e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.142 (p 1.1e-56)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.124 (p 9.6e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.109 (p 3.8e-32)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.694 (p 1.1e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.143 (p 3.2e-118)
* secondary, significantly worse: oscillations vs festive: +3.055 (p 6.5e-118)
* secondary, significantly worse: oscillations vs robustmpc: +2.093 (p 9.8e-78)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.371 (p 2.4e-24)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.832 (p 2.4e-47)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.098 (p 3.9e-19)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.083 (p 1e-12)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.004 (p 0.79)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.171 (p 0.37)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.002 (p 0.79)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.025 (p 0.11)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.004 (p 0.98)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.022 (p 0.13)
* secondary, worse mean (n.s.): log QoE vs bola: -0.009 (p 1)

### all / orb3_ow1: failed checks

* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.004
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.382
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* scenario norway_3g:train: -1.404 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.102 vs best competitor 11.464
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.384 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.077 (p 1.2e-06)
* secondary, significantly worse: longest stall s vs bola: +0.218 (p 0.015)
* secondary, significantly worse: longest stall s vs festive: +0.387 (p 0.0072)
* secondary, significantly worse: switches vs dashjs_throughput: +2.440 (p 3.7e-58)
* secondary, significantly worse: switches vs hlsjs: +7.056 (p 4.5e-130)
* secondary, significantly worse: switches vs festive: +5.881 (p 1.2e-133)
* secondary, significantly worse: switches vs robustmpc: +2.132 (p 5.3e-41)
* secondary, significantly worse: switches vs pensieve_v12: +0.775 (p 3.6e-08)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.516 (p 9.5e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.133 (p 4.1e-52)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.368 (p 2.2e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.457 (p 2.5e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.144 (p 9e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.126 (p 6.6e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.111 (p 4.5e-32)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.701 (p 1.4e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.150 (p 1.5e-118)
* secondary, significantly worse: oscillations vs festive: +3.061 (p 4.6e-118)
* secondary, significantly worse: oscillations vs robustmpc: +2.100 (p 1.1e-78)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.401 (p 3.4e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.861 (p 2e-50)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.009 (p 4.9e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.094 (p 6.4e-18)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.019 (p 0.033)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.080 (p 5.9e-12)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.067 (p 0.8)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.023 (p 0.1)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.015 (p 0.36)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.034 (p 0.8)
* secondary, worse mean (n.s.): log QoE vs bola: -0.003 (p 0.75)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| ow05_ff12 | 4.047 | 11.177 | 5.464 | 1.379 | 10/10 | 1 | 31 | 2 |
| orb3 | 3.916 | 11.114 | 5.306 | 1.276 | 9/10 | 5 | 28 | 8 |
| orb25 | 3.943 | 11.173 | 5.337 | 1.295 | 9/10 | 4 | 27 | 8 |
| orb35 | 3.899 | 10.969 | 5.256 | 1.318 | 9/10 | 7 | 26 | 6 |
| ozs0 | 4.050 | 11.177 | 5.468 | 1.380 | 10/10 | 1 | 31 | 2 |
| ozs1 | 4.047 | 11.177 | 5.464 | 1.379 | 10/10 | 1 | 31 | 2 |
| orb3_ozs0 | 3.918 | 11.114 | 5.310 | 1.276 | 9/10 | 5 | 28 | 8 |
| orb3_ff11 | 3.934 | 11.190 | 5.339 | 1.269 | 9/10 | 6 | 27 | 10 |
| orb3_ow1 | 3.941 | 11.114 | 5.307 | 1.335 | 9/10 | 5 | 27 | 8 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ow05_ff12 | orb3 | orb25 | orb35 | ozs0 | ozs1 | orb3_ozs0 | orb3_ff11 | orb3_ow1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 4.113 | 3.960 | 4.015 | 3.811 | 4.107 | 4.113 | 3.954 | 4.018 | 3.870 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.627 | 0.592 | 0.597 | 0.593 | 0.631 | 0.627 | 0.595 | 0.615 | 0.597 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.349 | 0.327 | 0.329 | 0.319 | 0.349 | 0.349 | 0.327 | 0.342 | 0.327 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 3.393 | 3.293 | 3.309 | 3.123 | 3.381 | 3.393 | 3.282 | 3.327 | 3.259 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 10.698 | 9.588 | 9.824 | 9.331 | 10.724 | 10.698 | 9.617 | 9.563 | 9.569 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.659 | 0.595 | 0.611 | 0.576 | 0.659 | 0.659 | 0.595 | 0.591 | 0.594 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 3.771 | 3.178 | 3.325 | 3.027 | 3.788 | 3.771 | 3.197 | 3.137 | 3.154 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 6.545 | 6.299 | 6.362 | 6.215 | 6.545 | 6.545 | 6.300 | 6.333 | 6.294 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 2.996 | 2.915 | 2.939 | 2.893 | 2.996 | 2.996 | 2.916 | 2.908 | 2.915 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | 0.139 | 0.114 | 0.103 | 0.201 | 0.146 | 0.139 | 0.120 | 0.093 | 0.201 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.245 | 2.196 | 2.207 | 2.187 | 2.244 | 2.245 | 2.196 | 2.192 | 2.202 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.389 | 3.321 | 3.332 | 3.323 | 3.391 | 3.389 | 3.323 | 3.343 | 3.347 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 2.072 | 2.132 | 2.109 | 2.171 | 2.073 | 2.072 | 2.133 | 2.162 | 2.159 |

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

### irish4g / ow05_ff12: failed checks

* per-session easy vs bba0: won 18/26, median +0.301, p 0.052
* secondary, significantly worse: rebuffer s vs bola: +0.221 (p 0.01)
* secondary, significantly worse: rebuffer s vs festive: +0.124 (p 0.028)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.301 (p 0.011)
* secondary, significantly worse: stall events vs robustmpc: +0.061 (p 0.032)
* secondary, significantly worse: sessions with a stall vs bola: +0.080 (p 5.6e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.154 (p 2.6e-14)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.066 (p 0.0004)
* secondary, significantly worse: longest stall s vs bola: +0.463 (p 2e-05)
* secondary, significantly worse: longest stall s vs festive: +0.619 (p 3.5e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.183 (p 2.4e-55)
* secondary, significantly worse: switches vs hlsjs: +8.420 (p 6.5e-90)
* secondary, significantly worse: switches vs festive: +7.293 (p 3.4e-93)
* secondary, significantly worse: switches vs robustmpc: +3.036 (p 5.4e-45)
* secondary, significantly worse: switches vs pensieve_v12: +1.932 (p 5.9e-23)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.327 (p 1e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.213 (p 2.3e-50)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.506 (p 6.5e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.604 (p 1.1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.228 (p 4.8e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.232 (p 1.5e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.246 (p 1.3e-55)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.068 (p 1.1e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.653 (p 8.8e-83)
* secondary, significantly worse: oscillations vs festive: +3.581 (p 5.6e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.585 (p 1.2e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.705 (p 1e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.790 (p 5e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.282 (p 1e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.804 (p 2.6e-30)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.055 (p 3.9e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.044 (p 5.3e-05)
* secondary, worse mean (n.s.): stall events vs bola: +0.003 (p 0.57)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.024 (p 0.19)

### irish4g / orb3: failed checks

* mean easy vs bba0: tie (+0.485, p 0.087)
* per-session easy vs bba0: won 18/26, median +0.265, p 0.096
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* scenario ireland_4g:bus_A: 2.386 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.00083)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 1.5e-10)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.021)
* secondary, significantly worse: longest stall s vs bola: +0.364 (p 0.0027)
* secondary, significantly worse: longest stall s vs festive: +0.519 (p 0.0002)
* secondary, significantly worse: switches vs dashjs_throughput: +2.073 (p 4.4e-33)
* secondary, significantly worse: switches vs hlsjs: +7.310 (p 7.7e-90)
* secondary, significantly worse: switches vs festive: +6.183 (p 2.5e-92)
* secondary, significantly worse: switches vs robustmpc: +1.925 (p 6.1e-24)
* secondary, significantly worse: switches vs pensieve_v12: +0.822 (p 1.3e-06)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.217 (p 2.2e-12)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.149 (p 3.9e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.442 (p 7.7e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.540 (p 1.3e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.164 (p 1.1e-42)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.168 (p 7.2e-38)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.182 (p 2.6e-40)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.475 (p 2.2e-31)
* secondary, significantly worse: oscillations vs hlsjs: +3.059 (p 6.5e-82)
* secondary, significantly worse: oscillations vs festive: +2.988 (p 4.9e-82)
* secondary, significantly worse: oscillations vs robustmpc: +1.992 (p 8.2e-52)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.197 (p 0.04)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.528 (p 1.2e-28)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.049 (p 8.7e-38)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.044 (p 0.0052)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.136 (p 9.4e-24)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.060 (p 0.034)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.125 (p 1.8e-20)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.068 (p 0.23)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.148 (p 0.17)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.025 (p 0.45)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.97)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.112 (p 0.098)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.109 (p 0.054)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.005 (p 0.82)
* secondary, worse mean (n.s.): log QoE vs bola: -0.017 (p 0.98)

### irish4g / orb25: failed checks

* per-session easy vs bba0: won 18/26, median +0.301, p 0.058
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* scenario ireland_4g:bus_A: 2.309 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.059 (p 0.00061)
* secondary, significantly worse: sessions with a stall vs festive: +0.134 (p 7.5e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.046 (p 0.016)
* secondary, significantly worse: longest stall s vs bola: +0.380 (p 0.0022)
* secondary, significantly worse: longest stall s vs festive: +0.535 (p 0.00014)
* secondary, significantly worse: switches vs dashjs_throughput: +2.308 (p 2e-38)
* secondary, significantly worse: switches vs hlsjs: +7.546 (p 7.6e-90)
* secondary, significantly worse: switches vs festive: +6.419 (p 1.1e-92)
* secondary, significantly worse: switches vs robustmpc: +2.161 (p 4.8e-28)
* secondary, significantly worse: switches vs pensieve_v12: +1.058 (p 1.5e-09)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.453 (p 5.4e-16)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.166 (p 2.4e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.459 (p 7.6e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.557 (p 1.3e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.181 (p 8.7e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.184 (p 2.3e-41)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.198 (p 1.3e-43)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.622 (p 2.9e-36)
* secondary, significantly worse: oscillations vs hlsjs: +3.207 (p 2.4e-82)
* secondary, significantly worse: oscillations vs festive: +3.136 (p 1.2e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.139 (p 2.7e-55)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.259 (p 0.0035)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.344 (p 0.00096)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.466 (p 4e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.987 (p 1.1e-35)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.112 (p 5.6e-19)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.101 (p 1.1e-16)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.123 (p 0.18)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.026 (p 0.14)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.203 (p 0.12)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.031 (p 0.34)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.89)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.046 (p 0.7)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.036 (p 0.71)
* secondary, worse mean (n.s.): log QoE vs bola: -0.006 (p 0.34)

### irish4g / orb35: failed checks

* mean easy vs bba0: tie (+0.341, p 0.28)
* per-session easy vs bba0: won 17/26, median +0.265, p 0.25
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.020
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* scenario ireland_4g:bus_A: 2.388 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.049 (p 0.0051)
* secondary, significantly worse: sessions with a stall vs festive: +0.124 (p 1.4e-09)
* secondary, significantly worse: longest stall s vs bola: +0.193 (p 0.031)
* secondary, significantly worse: longest stall s vs festive: +0.349 (p 0.0021)
* secondary, significantly worse: switches vs dashjs_throughput: +1.815 (p 4.5e-26)
* secondary, significantly worse: switches vs hlsjs: +7.053 (p 2.2e-89)
* secondary, significantly worse: switches vs festive: +5.925 (p 1.7e-91)
* secondary, significantly worse: switches vs robustmpc: +1.668 (p 2.7e-18)
* secondary, significantly worse: switches vs pensieve_v12: +0.564 (p 0.00045)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.959 (p 7.4e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.130 (p 1.9e-25)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.424 (p 1.5e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.521 (p 1.6e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.145 (p 3.5e-36)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.149 (p 2.1e-32)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.163 (p 8.5e-34)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.324 (p 1.8e-26)
* secondary, significantly worse: oscillations vs hlsjs: +2.908 (p 7.9e-81)
* secondary, significantly worse: oscillations vs festive: +2.837 (p 7.8e-81)
* secondary, significantly worse: oscillations vs robustmpc: +1.841 (p 2.4e-47)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.613 (p 3.5e-33)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.193 (p 0.00027)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.134 (p 1.6e-40)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.158 (p 1.8e-28)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.083 (p 9e-05)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.147 (p 5e-25)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.027 (p 0.49)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.036 (p 0.063)
* secondary, worse mean (n.s.): oscillations vs pensieve_ctrl13: +0.046 (p 0.54)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.128 (p 0.087)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.027 (p 0.51)
* secondary, worse mean (n.s.): log QoE vs bola: -0.027 (p 0.24)

### irish4g / ozs0: failed checks

* per-session easy vs bba0: won 18/26, median +0.301, p 0.052
* secondary, significantly worse: rebuffer s vs bola: +0.215 (p 0.01)
* secondary, significantly worse: rebuffer s vs festive: +0.117 (p 0.028)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.294 (p 0.011)
* secondary, significantly worse: stall events vs robustmpc: +0.064 (p 0.023)
* secondary, significantly worse: sessions with a stall vs bola: +0.080 (p 5.6e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.154 (p 2.6e-14)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.066 (p 0.0004)
* secondary, significantly worse: longest stall s vs bola: +0.452 (p 2.4e-05)
* secondary, significantly worse: longest stall s vs festive: +0.607 (p 3.8e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.208 (p 7.8e-56)
* secondary, significantly worse: switches vs hlsjs: +8.446 (p 6.5e-90)
* secondary, significantly worse: switches vs festive: +7.319 (p 2.7e-93)
* secondary, significantly worse: switches vs robustmpc: +3.061 (p 2.4e-45)
* secondary, significantly worse: switches vs pensieve_v12: +1.958 (p 2.2e-23)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.353 (p 2.3e-34)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.213 (p 1.4e-50)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.507 (p 6.1e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.604 (p 1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.228 (p 3e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.232 (p 1.1e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.246 (p 8.7e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.085 (p 7.4e-47)
* secondary, significantly worse: oscillations vs hlsjs: +3.669 (p 8.8e-83)
* secondary, significantly worse: oscillations vs festive: +3.598 (p 5.6e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.602 (p 4.8e-64)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.722 (p 6.7e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.807 (p 2.7e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.282 (p 1e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.803 (p 2.5e-30)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.055 (p 3.9e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.044 (p 5.2e-05)
* secondary, worse mean (n.s.): stall events vs bola: +0.007 (p 0.47)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.024 (p 0.19)

### irish4g / ozs1: failed checks

* per-session easy vs bba0: won 18/26, median +0.301, p 0.052
* secondary, significantly worse: rebuffer s vs bola: +0.221 (p 0.01)
* secondary, significantly worse: rebuffer s vs festive: +0.124 (p 0.028)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.301 (p 0.011)
* secondary, significantly worse: stall events vs robustmpc: +0.061 (p 0.032)
* secondary, significantly worse: sessions with a stall vs bola: +0.080 (p 5.6e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.154 (p 2.6e-14)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.066 (p 0.0004)
* secondary, significantly worse: longest stall s vs bola: +0.463 (p 2e-05)
* secondary, significantly worse: longest stall s vs festive: +0.619 (p 3.5e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.183 (p 2.4e-55)
* secondary, significantly worse: switches vs hlsjs: +8.420 (p 6.5e-90)
* secondary, significantly worse: switches vs festive: +7.293 (p 3.4e-93)
* secondary, significantly worse: switches vs robustmpc: +3.036 (p 5.4e-45)
* secondary, significantly worse: switches vs pensieve_v12: +1.932 (p 5.9e-23)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.327 (p 1e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.213 (p 2.3e-50)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.506 (p 6.5e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.604 (p 1.1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.228 (p 4.8e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.232 (p 1.5e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.246 (p 1.3e-55)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.068 (p 1.1e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.653 (p 8.8e-83)
* secondary, significantly worse: oscillations vs festive: +3.581 (p 5.6e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.585 (p 1.2e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.705 (p 1e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.790 (p 5e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.282 (p 1e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.804 (p 2.6e-30)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.055 (p 3.9e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.044 (p 5.3e-05)
* secondary, worse mean (n.s.): stall events vs bola: +0.003 (p 0.57)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.024 (p 0.19)

### irish4g / orb3_ozs0: failed checks

* mean easy vs bba0: tie (+0.485, p 0.087)
* per-session easy vs bba0: won 18/26, median +0.265, p 0.096
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* scenario ireland_4g:bus_A: 2.386 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.00083)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 1.5e-10)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.021)
* secondary, significantly worse: longest stall s vs bola: +0.352 (p 0.003)
* secondary, significantly worse: longest stall s vs festive: +0.508 (p 0.00021)
* secondary, significantly worse: switches vs dashjs_throughput: +2.102 (p 1.2e-33)
* secondary, significantly worse: switches vs hlsjs: +7.339 (p 7.8e-90)
* secondary, significantly worse: switches vs festive: +6.212 (p 2.4e-92)
* secondary, significantly worse: switches vs robustmpc: +1.954 (p 2.6e-24)
* secondary, significantly worse: switches vs pensieve_v12: +0.851 (p 7e-07)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.246 (p 7.8e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.149 (p 2.6e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.443 (p 7.8e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.540 (p 1.2e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.164 (p 6.5e-43)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.168 (p 5.5e-38)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.182 (p 1.8e-40)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.493 (p 1.3e-31)
* secondary, significantly worse: oscillations vs hlsjs: +3.078 (p 6.6e-82)
* secondary, significantly worse: oscillations vs festive: +3.007 (p 4.9e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.010 (p 2.6e-52)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.215 (p 0.031)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.528 (p 1.1e-28)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.049 (p 8.6e-38)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.043 (p 0.0051)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.136 (p 9.2e-24)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.060 (p 0.034)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.124 (p 1.6e-20)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.061 (p 0.23)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.141 (p 0.18)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.029 (p 0.37)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.96)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.131 (p 0.078)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.108 (p 0.054)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.005 (p 0.81)
* secondary, worse mean (n.s.): log QoE vs bola: -0.018 (p 0.96)

### irish4g / orb3_ff11: failed checks

* mean easy vs bba0: tie (+0.561, p 0.056)
* per-session easy vs bba0: won 19/26, median +0.469, p 0.073
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* scenario ireland_4g:bus_A: 2.415 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.073 (p 4.8e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.147 (p 2.9e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.059 (p 0.0018)
* secondary, significantly worse: longest stall s vs bola: +0.398 (p 0.00058)
* secondary, significantly worse: longest stall s vs festive: +0.553 (p 4.7e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +2.047 (p 3e-32)
* secondary, significantly worse: switches vs hlsjs: +7.285 (p 1.2e-89)
* secondary, significantly worse: switches vs festive: +6.158 (p 2.8e-92)
* secondary, significantly worse: switches vs robustmpc: +1.900 (p 4e-23)
* secondary, significantly worse: switches vs pensieve_v12: +0.797 (p 2.1e-06)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.192 (p 4e-12)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.145 (p 9.1e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.439 (p 1.2e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.536 (p 1.3e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.160 (p 1.3e-40)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.164 (p 9.4e-38)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.178 (p 3.5e-40)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.434 (p 4.6e-30)
* secondary, significantly worse: oscillations vs hlsjs: +3.019 (p 2.9e-81)
* secondary, significantly worse: oscillations vs festive: +2.947 (p 2.9e-81)
* secondary, significantly worse: oscillations vs robustmpc: +1.951 (p 4.4e-50)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.494 (p 9.1e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.016 (p 3.2e-35)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.010 (p 0.00089)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.143 (p 4.5e-25)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.067 (p 0.0083)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.132 (p 2e-21)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.125 (p 0.071)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.028 (p 0.1)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.205 (p 0.063)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.049 (p 0.098)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.017 (p 0.38)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.071 (p 0.18)
* secondary, worse mean (n.s.): oscillations vs pensieve_ctrl13: +0.156 (p 0.088)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.075 (p 0.13)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.012 (p 1)
* secondary, worse mean (n.s.): log QoE vs bola: -0.022 (p 0.57)

### irish4g / orb3_ow1: failed checks

* mean easy vs bba0: tie (+0.485, p 0.087)
* per-session easy vs bba0: won 18/26, median +0.265, p 0.096
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.382
* scenario ireland_4g:train_B per-session vs bola: won 9/18, median -0.032
* scenario ireland_4g:bus_A: 2.384 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.00083)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 1.1e-10)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.021)
* secondary, significantly worse: longest stall s vs bola: +0.330 (p 0.0041)
* secondary, significantly worse: longest stall s vs festive: +0.486 (p 0.00026)
* secondary, significantly worse: switches vs dashjs_throughput: +2.054 (p 4.3e-33)
* secondary, significantly worse: switches vs hlsjs: +7.292 (p 1.1e-89)
* secondary, significantly worse: switches vs festive: +6.164 (p 3.4e-92)
* secondary, significantly worse: switches vs robustmpc: +1.907 (p 1.2e-23)
* secondary, significantly worse: switches vs pensieve_v12: +0.803 (p 1.9e-06)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.198 (p 7.1e-12)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.148 (p 1e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.442 (p 7e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.539 (p 1.7e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.163 (p 1.8e-41)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.167 (p 1.7e-37)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.181 (p 8.5e-40)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.451 (p 3.3e-30)
* secondary, significantly worse: oscillations vs hlsjs: +3.036 (p 1.4e-81)
* secondary, significantly worse: oscillations vs festive: +2.964 (p 1.4e-81)
* secondary, significantly worse: oscillations vs robustmpc: +1.968 (p 3.8e-51)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.533 (p 1.3e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.114 (p 0.05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.054 (p 6.4e-38)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.049 (p 0.007)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.136 (p 1.5e-23)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.125 (p 6.4e-20)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.057 (p 0.22)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.031 (p 0.34)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.97)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.088 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs pensieve_ctrl13: +0.173 (p 0.052)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.061 (p 0.054)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.005 (p 0.84)
* secondary, worse mean (n.s.): log QoE vs bola: -0.011 (p 0.97)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| ow05_ff12 | 3.157 | 14.353 | 3.698 | 0.787 | 12/14 | 3 | 16 | 7 |
| orb3 | 3.119 | 14.353 | 3.679 | 0.707 | 11/14 | 4 | 17 | 5 |
| orb25 | 3.121 | 14.353 | 3.679 | 0.716 | 11/14 | 4 | 17 | 5 |
| orb35 | 3.129 | 14.353 | 3.679 | 0.738 | 11/14 | 4 | 17 | 5 |
| ozs0 | 3.164 | 14.353 | 3.705 | 0.795 | 12/14 | 4 | 16 | 7 |
| ozs1 | 3.157 | 14.353 | 3.698 | 0.787 | 12/14 | 3 | 16 | 7 |
| orb3_ozs0 | 3.126 | 14.353 | 3.686 | 0.716 | 11/14 | 5 | 17 | 5 |
| orb3_ff11 | 3.130 | 14.382 | 3.690 | 0.716 | 11/14 | 3 | 17 | 5 |
| orb3_ow1 | 3.124 | 14.353 | 3.688 | 0.707 | 11/14 | 5 | 17 | 5 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | ow05_ff12 | orb3 | orb25 | orb35 | ozs0 | ozs1 | orb3_ozs0 | orb3_ff11 | orb3_ow1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 3.089 | 3.075 | 3.075 | 3.004 | 3.062 | 3.089 | 3.048 | 3.075 | 3.060 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.581 | 0.574 | 0.574 | 0.588 | 0.578 | 0.581 | 0.571 | 0.574 | 0.571 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.256 | 0.253 | 0.253 | 0.253 | 0.256 | 0.256 | 0.253 | 0.253 | 0.253 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.465 | 3.455 | 3.455 | 3.335 | 3.460 | 3.465 | 3.451 | 3.455 | 3.453 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.017 | 8.824 | 8.879 | 8.768 | 9.087 | 9.017 | 8.893 | 8.810 | 8.768 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.344 | 0.329 | 0.332 | 0.325 | 0.344 | 0.344 | 0.330 | 0.327 | 0.327 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.633 | 3.495 | 3.529 | 3.450 | 3.689 | 3.633 | 3.554 | 3.495 | 3.481 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.154 | 5.097 | 5.103 | 5.080 | 5.153 | 5.154 | 5.096 | 5.106 | 5.096 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.637 | 2.616 | 2.619 | 2.611 | 2.637 | 2.637 | 2.616 | 2.618 | 2.614 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.359 | -0.387 | -0.384 | -0.327 | -0.333 | -0.359 | -0.362 | -0.376 | -0.371 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.592 | 1.581 | 1.583 | 1.581 | 1.589 | 1.592 | 1.579 | 1.583 | 1.581 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.813 | 2.790 | 2.790 | 2.804 | 2.819 | 2.813 | 2.796 | 2.802 | 2.797 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.126 | 2.132 | 2.126 | 2.154 | 2.131 | 2.126 | 2.137 | 2.148 | 2.143 |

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

### v3pool / ow05_ff12: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.478 (p 5.8e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.896 (p 0.0069)
* secondary, significantly worse: switches vs hlsjs: +6.824 (p 3.2e-40)
* secondary, significantly worse: switches vs festive: +5.550 (p 1.1e-41)
* secondary, significantly worse: switches vs robustmpc: +2.841 (p 7.9e-21)
* secondary, significantly worse: switches vs pensieve_v12: +0.965 (p 0.00042)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.118 (p 7.5e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.235 (p 9.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.305 (p 3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.121 (p 5.9e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.058 (p 5.5e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.363 (p 4.5e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.536 (p 4.6e-38)
* secondary, significantly worse: oscillations vs festive: +3.412 (p 8.8e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.522 (p 2.9e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.407 (p 3.5e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.116 (p 0.32)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.001 (p 1)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.197 (p 0.7)
* secondary, worse mean (n.s.): oscillations vs bola: +0.062 (p 0.34)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.249 (p 0.13)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.071 (p 0.075)

### v3pool / orb3: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.284 (p 3.7e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.702 (p 0.029)
* secondary, significantly worse: switches vs hlsjs: +6.630 (p 3.4e-40)
* secondary, significantly worse: switches vs festive: +5.356 (p 1.3e-41)
* secondary, significantly worse: switches vs robustmpc: +2.647 (p 2.9e-19)
* secondary, significantly worse: switches vs pensieve_v12: +0.772 (p 0.0039)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.103 (p 5.9e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.220 (p 9.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.290 (p 3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.107 (p 5.6e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.044 (p 2e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.225 (p 4.6e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.398 (p 4.6e-38)
* secondary, significantly worse: oscillations vs festive: +3.273 (p 8.9e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.384 (p 1.9e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.128 (p 0.015)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.464 (p 5.5e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.102 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.014 (p 0.59)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.187 (p 0.63)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.111 (p 0.27)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.64)

### v3pool / orb25: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.339 (p 1.4e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.758 (p 0.021)
* secondary, significantly worse: switches vs hlsjs: +6.685 (p 3.3e-40)
* secondary, significantly worse: switches vs festive: +5.412 (p 1.3e-41)
* secondary, significantly worse: switches vs robustmpc: +2.702 (p 1.3e-19)
* secondary, significantly worse: switches vs pensieve_v12: +0.827 (p 0.0026)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.106 (p 2e-30)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.223 (p 9.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.293 (p 3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.109 (p 4.1e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.046 (p 1.8e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.260 (p 1.1e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.433 (p 4.6e-38)
* secondary, significantly worse: oscillations vs festive: +3.308 (p 9e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.419 (p 1.5e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.123 (p 0.016)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.459 (p 5.6e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.102 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.014 (p 0.58)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.187 (p 0.62)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.145 (p 0.22)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.42)

### v3pool / orb35: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* scenario belgium_4g:train: 7.019 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.228 (p 1.9e-26)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.647 (p 0.041)
* secondary, significantly worse: switches vs hlsjs: +6.574 (p 4e-40)
* secondary, significantly worse: switches vs festive: +5.301 (p 1.4e-41)
* secondary, significantly worse: switches vs robustmpc: +2.592 (p 7.2e-19)
* secondary, significantly worse: switches vs pensieve_v12: +0.716 (p 0.0068)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.099 (p 1.2e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.216 (p 1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.286 (p 3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.103 (p 9.1e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.040 (p 8.5e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.180 (p 1.6e-24)
* secondary, significantly worse: oscillations vs hlsjs: +3.353 (p 4.5e-38)
* secondary, significantly worse: oscillations vs festive: +3.228 (p 8.8e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.339 (p 3.5e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.146 (p 0.0091)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.482 (p 3.3e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.031 (p 0.11)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.014 (p 0.59)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.067 (p 0.25)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.066 (p 0.33)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.012 (p 0.75)

### v3pool / ozs0: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.012
* scenario norway_3g:train: -1.357 vs best competitor -1.244
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.547 (p 1.7e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.965 (p 0.0044)
* secondary, significantly worse: switches vs hlsjs: +6.893 (p 2.5e-40)
* secondary, significantly worse: switches vs festive: +5.619 (p 5.8e-42)
* secondary, significantly worse: switches vs robustmpc: +2.910 (p 1.8e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.035 (p 0.00013)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.118 (p 4.7e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.235 (p 9.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.305 (p 2.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.122 (p 4.4e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.059 (p 2.8e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.419 (p 2.3e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.592 (p 3.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.467 (p 6.7e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.578 (p 1e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.408 (p 3.2e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.090 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.193 (p 0.65)
* secondary, worse mean (n.s.): switches vs bola: +0.052 (p 0.51)
* secondary, worse mean (n.s.): oscillations vs bola: +0.118 (p 0.27)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.304 (p 0.1)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.073 (p 0.055)

### v3pool / ozs1: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.478 (p 5.8e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.896 (p 0.0069)
* secondary, significantly worse: switches vs hlsjs: +6.824 (p 3.2e-40)
* secondary, significantly worse: switches vs festive: +5.550 (p 1.1e-41)
* secondary, significantly worse: switches vs robustmpc: +2.841 (p 7.9e-21)
* secondary, significantly worse: switches vs pensieve_v12: +0.965 (p 0.00042)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.118 (p 7.5e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.235 (p 9.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.305 (p 3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.121 (p 5.9e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.058 (p 5.5e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.363 (p 4.5e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.536 (p 4.6e-38)
* secondary, significantly worse: oscillations vs festive: +3.412 (p 8.8e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.522 (p 2.9e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.407 (p 3.5e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.116 (p 0.32)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.001 (p 1)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.197 (p 0.7)
* secondary, worse mean (n.s.): oscillations vs bola: +0.062 (p 0.34)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.249 (p 0.13)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.071 (p 0.075)

### v3pool / orb3_ozs0: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.012
* scenario norway_3g:train: -1.357 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.353 (p 1.1e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.772 (p 0.02)
* secondary, significantly worse: switches vs hlsjs: +6.699 (p 2.8e-40)
* secondary, significantly worse: switches vs festive: +5.426 (p 7.1e-42)
* secondary, significantly worse: switches vs robustmpc: +2.716 (p 6.4e-20)
* secondary, significantly worse: switches vs pensieve_v12: +0.841 (p 0.0014)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.104 (p 3.9e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.220 (p 9.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.290 (p 2.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.107 (p 4.2e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.044 (p 1e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.284 (p 2.2e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.457 (p 3.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.332 (p 6.7e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.443 (p 6.7e-29)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.130 (p 0.01)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.465 (p 4.8e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.076 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.014 (p 0.59)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.183 (p 0.59)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.170 (p 0.2)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.007 (p 0.64)

### v3pool / orb3_ff11: failed checks

* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.075 vs best competitor 11.464
* scenario belgium_4g:train: 7.618 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.270 (p 3.7e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.689 (p 0.032)
* secondary, significantly worse: switches vs hlsjs: +6.616 (p 3.5e-40)
* secondary, significantly worse: switches vs festive: +5.343 (p 1.3e-41)
* secondary, significantly worse: switches vs robustmpc: +2.633 (p 3.4e-19)
* secondary, significantly worse: switches vs pensieve_v12: +0.758 (p 0.004)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.101 (p 1.2e-28)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.218 (p 9.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.288 (p 3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.105 (p 8.6e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.042 (p 2.5e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.225 (p 3.9e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.398 (p 4.6e-38)
* secondary, significantly worse: oscillations vs festive: +3.273 (p 8.9e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.384 (p 1.9e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.120 (p 0.026)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.456 (p 7.1e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.102 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.014 (p 0.59)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.187 (p 0.62)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.111 (p 0.27)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.62)

### v3pool / orb3_ow1: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.325, p 0.098)
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.004
* scenario norway_3g:train: -1.404 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.102 vs best competitor 11.464
* scenario belgium_4g:train: 7.359 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.228 (p 1.3e-26)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.647 (p 0.044)
* secondary, significantly worse: switches vs hlsjs: +6.574 (p 3.8e-40)
* secondary, significantly worse: switches vs festive: +5.301 (p 1e-41)
* secondary, significantly worse: switches vs robustmpc: +2.592 (p 1.2e-18)
* secondary, significantly worse: switches vs pensieve_v12: +0.716 (p 0.0072)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.101 (p 1.8e-28)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.218 (p 9.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.288 (p 2.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.105 (p 4.5e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.042 (p 3.2e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.211 (p 6.7e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.384 (p 4.5e-38)
* secondary, significantly worse: oscillations vs festive: +3.260 (p 1.3e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.370 (p 2.3e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.130 (p 0.012)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.466 (p 5.5e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.087 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.014 (p 0.59)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.185 (p 0.62)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.097 (p 0.29)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.62)
