# v4 development run v4_d23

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
| cz2g2_xA | 12.148 | 4.883 | 1.255 | 3.806 |
| cz2g1_xA | 12.129 | 4.907 | 1.266 | 3.823 |
| cz2g1_xB | 12.076 | 4.872 | 1.338 | 3.828 |
| cz2g2_xB | 12.061 | 4.883 | **1.354** | 3.840 |
| cz15g2_xA | 12.091 | 4.869 | 1.309 | 3.816 |
| cz15g2_xB | 11.973 | 4.853 | 1.317 | 3.805 |
| owg2_xA | 12.035 | 4.844 | 1.272 | 3.785 |
| owg2_xB | 11.929 | 4.809 | 1.273 | 3.761 |
| cz2g2_noow_xA | **12.151** | **4.932** | 1.233 | 3.826 |
| cz2g2_noow_xB | 12.069 | 4.911 | 1.349 | **3.855** |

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
| cz2g2_xA | 14.481 | 14.182 | 11.696 | 12.201 | 0.538 | -1.429 | 5.969 | -1.954 | -5.880 | 0.663 | 11.110 | 12.959 | 7.461 | -0.917 | 14.909 | 9.578 | 7.044 | 9.103 | 4.341 | 2.713 | 2.022 | 1.251 | 3.451 | -5.118 |
| cz2g1_xA | 14.461 | 14.253 | 11.689 | 12.214 | 0.500 | -1.381 | 5.984 | -1.986 | -5.982 | 0.658 | 11.179 | 13.050 | 7.410 | -0.900 | 14.909 | 9.526 | 7.082 | 9.147 | 4.365 | 2.690 | 2.016 | 1.302 | 3.309 | -4.639 |
| cz2g1_xB | 14.495 | 14.229 | 11.580 | 12.031 | 0.429 | -1.379 | 5.829 | -1.942 | -5.945 | 0.656 | 11.027 | 12.963 | 7.104 | -0.865 | 14.833 | 9.447 | 6.978 | 9.143 | 4.331 | 2.632 | 2.040 | 1.253 | 3.472 | -4.387 |
| cz2g2_xB | 14.495 | 14.229 | 11.601 | 12.163 | 0.519 | -1.392 | 5.844 | -1.926 | -5.867 | 0.645 | 11.092 | 13.004 | 7.097 | -0.883 | 14.833 | 9.417 | 7.062 | 9.131 | 4.332 | 2.631 | 2.029 | 1.210 | 3.468 | -4.257 |
| cz15g2_xA | 14.413 | 14.182 | 11.682 | 12.178 | 0.538 | -1.431 | 5.891 | -1.962 | -5.880 | 0.652 | 11.100 | 12.959 | 7.325 | -0.918 | 14.909 | 9.485 | 7.001 | 9.100 | 4.322 | 2.704 | 1.984 | 1.229 | 3.418 | -4.467 |
| cz15g2_xB | 14.393 | 14.229 | 11.601 | 12.150 | 0.514 | -1.392 | 5.720 | -1.933 | -5.867 | 0.645 | 11.082 | 12.968 | 6.893 | -0.883 | 14.833 | 9.269 | 6.990 | 9.080 | 4.298 | 2.623 | 1.984 | 1.210 | 3.437 | -4.297 |
| owg2_xA | 14.413 | 14.182 | 11.682 | 12.263 | 0.521 | -1.435 | 5.720 | -1.964 | -5.880 | 0.676 | 11.090 | 12.963 | 7.325 | -0.918 | 14.771 | 9.429 | 6.913 | 9.063 | 4.271 | 2.697 | 1.943 | 1.218 | 3.374 | -4.438 |
| owg2_xB | 14.372 | 14.229 | 11.601 | 12.066 | 0.514 | -1.399 | 5.599 | -1.940 | -5.867 | 0.626 | 11.062 | 12.932 | 6.791 | -0.884 | 14.833 | 9.185 | 6.886 | 9.030 | 4.244 | 2.609 | 1.921 | 1.182 | 3.399 | -4.340 |
| cz2g2_noow_xA | 14.481 | 14.182 | 11.696 | 12.208 | 0.539 | -1.451 | 6.008 | -1.948 | -5.882 | 0.663 | 11.697 | 12.959 | 7.461 | -0.911 | 14.909 | 9.584 | 7.044 | 9.157 | 4.416 | 2.710 | 2.031 | 0.498 | 3.442 | -4.987 |
| cz2g2_noow_xB | 14.495 | 14.229 | 11.601 | 12.167 | 0.520 | -1.390 | 5.938 | -1.959 | -5.873 | 0.645 | 11.645 | 13.004 | 7.097 | -0.880 | 14.833 | 9.432 | 7.062 | 9.179 | 4.367 | 2.628 | 2.037 | 0.399 | 3.507 | -4.127 |

cz2g2_xA: above the best competitor in 20/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train)
cz2g1_xA: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
cz2g1_xB: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
cz2g2_xB: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
cz15g2_xA: above the best competitor in 20/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train)
cz15g2_xB: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
owg2_xA: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
owg2_xB: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:pedestrian_B, ireland_4g:bus_A)
cz2g2_noow_xA: above the best competitor in 20/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:train, ireland_4g:train_B)
cz2g2_noow_xB: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B)

## cz2g2_xA minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.770 | [+1.595, +1.959] | 753/879 | 7e-68 | 9.6e-109 | BETTER |
| pooled | bola | +0.946 | [+0.815, +1.077] | 625/879 | 3e-40 | 2.1e-57 | BETTER |
| pooled | dashjs_dynamic | +2.249 | [+2.093, +2.417] | 803/879 | 9.4e-118 | 7.8e-127 | BETTER |
| pooled | bba0 | +9.302 | [+8.397, +10.244] | 713/879 | 6.6e-72 | 7.5e-96 | BETTER |
| pooled | hlsjs | +3.988 | [+3.483, +4.526] | 766/879 | 3.7e-45 | 1.6e-107 | BETTER |
| pooled | festive | +4.795 | [+4.433, +5.151] | 758/879 | 4e-111 | 6.9e-113 | BETTER |
| pooled | robustmpc | +0.922 | [+0.814, +1.033] | 717/879 | 1.8e-53 | 7.9e-85 | BETTER |
| pooled | pensieve_v12 | +1.758 | [+1.490, +2.055] | 704/879 | 1.1e-31 | 1.4e-66 | BETTER |
| pooled | pensieve_ctrl13 | +1.800 | [+1.522, +2.100] | 687/879 | 1.2e-31 | 2e-61 | BETTER |
| easy | dashjs_throughput | +1.223 | [+0.908, +1.544] | 33/37 | 7.9e-09 | 1.9e-08 | BETTER |
| easy | bola | +2.128 | [+1.678, +2.629] | 37/37 | 2.4e-10 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.609 | [+2.105, +3.133] | 37/37 | 7.4e-12 | 1.9e-11 | BETTER |
| easy | bba0 | +0.645 | [+0.244, +1.064] | 28/37 | 0.0048 | 0.0068 | BETTER |
| easy | hlsjs | +2.333 | [+1.520, +3.224] | 31/37 | 7.8e-06 | 1.6e-06 | BETTER |
| easy | festive | +11.910 | [+10.810, +12.942] | 37/37 | 9.5e-22 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.629 | [+1.292, +1.985] | 36/37 | 9.1e-11 | 9e-11 | BETTER |
| easy | pensieve_v12 | +1.682 | [+0.839, +2.678] | 32/37 | 0.0013 | 1.2e-05 | BETTER |
| easy | pensieve_ctrl13 | +1.536 | [+0.720, +2.461] | 31/37 | 0.0017 | 0.00024 | BETTER |
| medium | dashjs_throughput | +1.794 | [+1.562, +2.063] | 430/507 | 4.3e-38 | 5.6e-63 | BETTER |
| medium | bola | +1.076 | [+0.911, +1.240] | 365/507 | 3.1e-32 | 2e-38 | BETTER |
| medium | dashjs_dynamic | +2.393 | [+2.190, +2.605] | 469/507 | 1.1e-77 | 4.5e-75 | BETTER |
| medium | bba0 | +9.666 | [+8.463, +10.923] | 409/507 | 1.6e-43 | 9.2e-56 | BETTER |
| medium | hlsjs | +4.061 | [+3.444, +4.729] | 435/507 | 1.4e-30 | 6.5e-61 | BETTER |
| medium | festive | +5.453 | [+4.979, +5.939] | 445/507 | 2.5e-76 | 6.1e-69 | BETTER |
| medium | robustmpc | +0.953 | [+0.825, +1.079] | 418/507 | 7e-39 | 9.8e-51 | BETTER |
| medium | pensieve_v12 | +1.894 | [+1.508, +2.330] | 399/507 | 4.8e-18 | 1.2e-34 | BETTER |
| medium | pensieve_ctrl13 | +1.903 | [+1.513, +2.342] | 383/507 | 6.4e-18 | 6.5e-31 | BETTER |
| hard | dashjs_throughput | +1.794 | [+1.512, +2.090] | 290/335 | 2.6e-28 | 1.1e-42 | BETTER |
| hard | bola | +0.618 | [+0.400, +0.852] | 223/335 | 1.7e-07 | 1.9e-13 | BETTER |
| hard | dashjs_dynamic | +1.993 | [+1.723, +2.275] | 297/335 | 2.9e-35 | 8.3e-48 | BETTER |
| hard | bba0 | +9.706 | [+8.249, +11.212] | 276/335 | 3.6e-30 | 1.1e-40 | BETTER |
| hard | hlsjs | +4.059 | [+3.193, +5.099] | 300/335 | 1.8e-15 | 3.3e-44 | BETTER |
| hard | festive | +3.014 | [+2.533, +3.505] | 276/335 | 5e-28 | 1.3e-38 | BETTER |
| hard | robustmpc | +0.798 | [+0.604, +1.008] | 263/335 | 1.2e-13 | 1e-29 | BETTER |
| hard | pensieve_v12 | +1.561 | [+1.196, +1.956] | 273/335 | 3.6e-14 | 5.9e-30 | BETTER |
| hard | pensieve_ctrl13 | +1.674 | [+1.270, +2.106] | 273/335 | 3.6e-14 | 5.5e-30 | BETTER |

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
| cz2g2_xA | 3.806 | 2.426 | -1.754 | -9.907 |
| cz2g1_xA | 3.823 | 2.425 | -1.758 | -9.906 |
| cz2g1_xB | 3.828 | 2.416 | -1.478 | -9.472 |
| cz2g2_xB | 3.840 | 2.424 | -1.508 | -9.447 |
| cz15g2_xA | 3.816 | 2.380 | -1.721 | -9.594 |
| cz15g2_xB | 3.805 | 2.344 | -1.484 | -9.446 |
| owg2_xA | 3.785 | 2.303 | -1.721 | -9.555 |
| owg2_xB | 3.761 | 2.314 | -1.484 | -9.483 |
| cz2g2_noow_xA | 3.826 | 2.441 | -1.673 | -10.125 |
| cz2g2_noow_xB | 3.855 | 2.501 | -1.473 | -9.683 |

cz2g2_xA CVaR10 minus each competitor's: dashjs_throughput +5.096, bola +1.051, dashjs_dynamic +4.399, bba0 +38.160, hlsjs +14.482, festive +2.337, robustmpc +0.472, pensieve_v12 +5.650, pensieve_ctrl13 +6.181

## Every benchmark metric, pooled (mean per session; last columns: cz2g2_xA vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | cz2g2_xA | cz2g1_xA | cz2g1_xB | cz2g2_xB | cz15g2_xA | cz15g2_xB | owg2_xA | owg2_xB | cz2g2_noow_xA | cz2g2_noow_xB | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.806 | 3.823 | 3.828 | 3.840 | 3.816 | 3.805 | 3.785 | 3.761 | 3.826 | 3.855 | +0.922 | 5.1e-85 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 5.049 | 5.065 | 5.026 | 5.027 | 5.031 | 4.988 | 4.989 | 4.943 | 5.105 | 5.084 | +0.761 | 1.7e-89 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | 0.193 | 0.215 | 0.347 | 0.391 | 0.286 | 0.368 | 0.287 | 0.328 | 0.110 | 0.285 | +1.393 | 2.5e-68 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.028 | 2.047 | 2.050 | 2.040 | 2.029 | 2.032 | 2.022 | 2.025 | 2.045 | 2.055 | +0.079 | 2.9e-25 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.419 | 8.445 | 8.445 | 8.433 | 8.396 | 8.387 | 8.346 | 8.335 | 8.538 | 8.550 | +0.655 | 5.2e-67 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.870 | 2.873 | 2.873 | 2.873 | 2.870 | 2.868 | 2.865 | 2.862 | 2.889 | 2.892 | +0.097 | 1.5e-44 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.038 | 6.049 | 5.982 | 5.980 | 6.018 | 5.950 | 5.982 | 5.918 | 6.128 | 6.074 | +0.870 | 2.6e-100 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.541 | 0.546 | 0.541 | 0.538 | 0.538 | 0.535 | 0.535 | 0.532 | 0.558 | 0.555 | +0.064 | 4.7e-85 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 53.6% | 53.6% | 53.5% | 53.4% | 53.4% | 53.3% | 53.2% | 53.1% | 54.9% | 54.8% | +0.034 | 1.1e-23 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 3.537 | 3.531 | 3.347 | 3.301 | 3.419 | 3.285 | 3.372 | 3.278 | 3.686 | 3.475 | +0.001 | 0.89 | tie |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.584 | 0.579 | 0.560 | 0.548 | 0.564 | 0.546 | 0.561 | 0.536 | 0.602 | 0.569 | -0.016 | 0.63 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 29.5% | 29.1% | 28.0% | 27.5% | 28.1% | 27.2% | 27.4% | 26.4% | 30.1% | 28.6% | +0.007 | 0.71 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.013 | 0.013 | 0.012 | 0.012 | 0.012 | 0.012 | 0.012 | 0.012 | 0.013 | 0.013 | +0.000 | 0.89 | tie |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 2.1e-107 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 9.704 | 9.539 | 9.358 | 9.557 | 9.851 | 9.695 | 10.019 | 9.919 | 10.107 | 9.975 | +2.530 | 1.3e-48 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.532 | 0.527 | 0.516 | 0.517 | 0.540 | 0.527 | 0.551 | 0.541 | 0.553 | 0.539 | +0.169 | 1.4e-63 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.038 | 6.049 | 5.982 | 5.980 | 6.018 | 5.950 | 5.982 | 5.918 | 6.128 | 6.074 | +0.870 | 2.6e-100 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.700 | 1.698 | 1.638 | 1.623 | 1.662 | 1.618 | 1.646 | 1.616 | 1.749 | 1.680 | -0.221 | 6.6e-40 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.532 | 0.527 | 0.516 | 0.517 | 0.540 | 0.527 | 0.551 | 0.541 | 0.553 | 0.539 | +0.169 | 1.4e-63 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.118 | 3.120 | 3.116 | 3.115 | 3.114 | 3.108 | 3.106 | 3.099 | 3.143 | 3.140 | +0.116 | 1.2e-45 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.358 | 4.361 | 4.371 | 4.375 | 4.368 | 4.377 | 4.371 | 4.382 | 4.351 | 4.366 | +0.008 | 6.5e-19 | better |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.178 | 0.177 | 0.171 | 0.168 | 0.173 | 0.167 | 0.172 | 0.164 | 0.184 | 0.174 | -0.005 | 0.71 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.225 | 3.190 | 3.097 | 3.058 | 3.159 | 3.043 | 3.102 | 3.053 | 3.295 | 3.147 | -0.505 | 5.3e-42 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.228 | 3.247 | 3.191 | 3.188 | 3.181 | 3.130 | 3.138 | 3.094 | 3.234 | 3.194 | +0.924 | 5.6e-15 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 14.5% | 13.7% | 14.0% | 14.4% | 14.5% | 14.4% | 14.4% | 14.4% | 14.4% | 14.3% | +0.027 | 2.4e-37 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 2.001 | 1.984 | 1.942 | 1.934 | 1.985 | 1.926 | 1.981 | 1.915 | 2.000 | 1.935 | +0.609 | 1.9e-69 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.408 | 3.350 | 3.127 | 3.234 | 3.531 | 3.339 | 3.675 | 3.514 | 3.588 | 3.418 | +2.247 | 5.8e-83 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 148.074 | 148.340 | 146.715 | 146.649 | 147.579 | 145.921 | 146.714 | 145.135 | 150.287 | 148.964 | +21.348 | 2.7e-100 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.541 | 11.506 | 11.535 | 11.569 | 11.565 | 11.596 | 11.593 | 11.619 | 11.474 | 11.501 | -0.228 | 2.5e-39 | worse |
| decision time ms | 0.017 | 0.021 | 0.024 | 0.017 | 0.019 | 0.022 | 1.899 | 0.464 | 0.463 | 21.041 | 21.098 | 21.065 | 21.075 | 21.058 | 21.089 | 21.072 | 21.111 | 21.003 | 21.069 | +19.142 | 5.6e-144 | worse |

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
| cz2g1_xA | 4.711 / 0.288 / 3.27 | 0.876 / 0.230 / 1.40 | 5.136 / 0.256 / 5.00 | 4.143 / 0.310 / 3.79 |
| cz2g1_xB | 4.678 / 0.274 / 3.23 | 0.880 / 0.254 / 1.33 | 5.017 / 0.256 / 5.23 | 4.171 / 0.290 / 3.51 |
| cz2g2_xA | 4.691 / 0.288 / 3.29 | 0.855 / 0.222 / 1.39 | 5.155 / 0.256 / 4.98 | 4.121 / 0.317 / 3.81 |
| cz2g2_xB | 4.694 / 0.260 / 3.15 | 0.869 / 0.214 / 1.35 | 5.095 / 0.267 / 4.99 | 4.177 / 0.292 / 3.48 |
| cz15g2_xA | 4.667 / 0.274 / 3.26 | 0.848 / 0.222 / 1.39 | 5.125 / 0.244 / 4.98 | 4.146 / 0.300 / 3.63 |
| cz15g2_xB | 4.650 / 0.260 / 3.15 | 0.856 / 0.214 / 1.35 | 5.065 / 0.267 / 4.99 | 4.139 / 0.286 / 3.46 |
| owg2_xA | 4.615 / 0.274 / 3.25 | 0.847 / 0.222 / 1.39 | 5.132 / 0.244 / 4.84 | 4.104 / 0.290 / 3.59 |
| owg2_xB | 4.626 / 0.260 / 3.15 | 0.848 / 0.214 / 1.35 | 4.991 / 0.267 / 5.09 | 4.089 / 0.275 / 3.43 |
| cz2g2_noow_xA | 4.712 / 0.301 / 3.30 | 0.879 / 0.222 / 1.39 | 5.155 / 0.267 / 5.02 | 4.144 / 0.324 / 4.02 |
| cz2g2_noow_xB | 4.716 / 0.288 / 3.21 | 0.889 / 0.214 / 1.36 | 5.109 / 0.278 / 5.00 | 4.190 / 0.302 / 3.73 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| cz2g1_xA | 3.823 | 12.129 | 4.907 | 1.266 | 19/24 | 6 | 23 | 3 |
| cz2g1_xB | 3.828 | 12.076 | 4.872 | 1.338 | 19/24 | 5 | 21 | 1 |
| cz2g2_xA | 3.806 | 12.148 | 4.883 | 1.255 | 20/24 | 6 | 23 | 4 |
| cz2g2_xB | 3.840 | 12.061 | 4.883 | 1.354 | 20/24 | 6 | 21 | 1 |
| cz15g2_xA | 3.816 | 12.091 | 4.869 | 1.309 | 20/24 | 7 | 23 | 3 |
| cz15g2_xB | 3.805 | 11.973 | 4.853 | 1.317 | 20/24 | 7 | 21 | 2 |
| owg2_xA | 3.785 | 12.035 | 4.844 | 1.272 | 19/24 | 8 | 23 | 1 |
| owg2_xB | 3.761 | 11.929 | 4.809 | 1.273 | 19/24 | 10 | 23 | 1 |
| cz2g2_noow_xA | 3.826 | 12.151 | 4.932 | 1.233 | 20/24 | 6 | 24 | 5 |
| cz2g2_noow_xB | 3.855 | 12.069 | 4.911 | 1.349 | 20/24 | 5 | 21 | 4 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | cz2g1_xA | cz2g1_xB | cz2g2_xA | cz2g2_xB | cz15g2_xA | cz15g2_xB | owg2_xA | owg2_xB | cz2g2_noow_xA | cz2g2_noow_xB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 3.531 | 3.347 | 3.537 | 3.301 | 3.419 | 3.285 | 3.372 | 3.278 | 3.686 | 3.475 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.579 | 0.560 | 0.584 | 0.548 | 0.564 | 0.546 | 0.561 | 0.536 | 0.602 | 0.569 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.291 | 0.280 | 0.295 | 0.275 | 0.281 | 0.272 | 0.274 | 0.264 | 0.301 | 0.286 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.190 | 3.097 | 3.225 | 3.058 | 3.159 | 3.043 | 3.102 | 3.053 | 3.295 | 3.147 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 9.539 | 9.358 | 9.704 | 9.557 | 9.851 | 9.695 | 10.019 | 9.919 | 10.107 | 9.975 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.527 | 0.516 | 0.532 | 0.517 | 0.540 | 0.527 | 0.551 | 0.541 | 0.553 | 0.539 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.350 | 3.127 | 3.408 | 3.234 | 3.531 | 3.339 | 3.675 | 3.514 | 3.588 | 3.418 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.049 | 5.982 | 6.038 | 5.980 | 6.018 | 5.950 | 5.982 | 5.918 | 6.128 | 6.074 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.873 | 2.873 | 2.870 | 2.873 | 2.870 | 2.868 | 2.865 | 2.862 | 2.889 | 2.892 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | 0.215 | 0.347 | 0.193 | 0.391 | 0.286 | 0.368 | 0.287 | 0.328 | 0.110 | 0.285 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.047 | 2.050 | 2.028 | 2.040 | 2.029 | 2.032 | 2.022 | 2.025 | 2.045 | 2.055 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.296 | 3.312 | 3.274 | 3.323 | 3.277 | 3.279 | 3.234 | 3.220 | 3.274 | 3.316 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 2.242 | 2.281 | 2.211 | 2.290 | 2.197 | 2.225 | 2.133 | 2.138 | 2.168 | 2.238 |

### all / cz2g1_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.030
* scenario norway_3g:train: -1.381 vs best competitor -1.244
* scenario norway_3g:metro: -5.982 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.179 vs best competitor 11.464
* scenario belgium_4g:train: 7.410 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.690 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.066 (p 1.2e-05)
* secondary, significantly worse: longest stall s vs bola: +0.085 (p 0.036)
* secondary, significantly worse: longest stall s vs festive: +0.254 (p 0.01)
* secondary, significantly worse: switches vs dashjs_throughput: +2.673 (p 2.8e-64)
* secondary, significantly worse: switches vs hlsjs: +7.289 (p 5.5e-131)
* secondary, significantly worse: switches vs festive: +6.114 (p 1.7e-132)
* secondary, significantly worse: switches vs robustmpc: +2.365 (p 6.5e-46)
* secondary, significantly worse: switches vs pensieve_v12: +1.008 (p 9.4e-11)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.750 (p 4.2e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.154 (p 2.6e-62)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.389 (p 5.4e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.478 (p 1.1e-139)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.165 (p 8.2e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.147 (p 5.3e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.132 (p 2.9e-35)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.790 (p 1.4e-58)
* secondary, significantly worse: oscillations vs hlsjs: +3.239 (p 3.4e-117)
* secondary, significantly worse: oscillations vs festive: +3.150 (p 2.4e-116)
* secondary, significantly worse: oscillations vs robustmpc: +2.189 (p 9.5e-83)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.252 (p 9.6e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.713 (p 5.3e-43)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.037 (p 6.9e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.023 (p 0.0059)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.011 (p 0.4)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.003 (p 0.85)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.075 (p 0.18)

### all / cz2g1_xB: failed checks

* scenario norway_3g:train: -1.379 vs best competitor -1.244
* scenario norway_3g:metro: -5.945 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.027 vs best competitor 11.464
* scenario belgium_4g:train: 7.104 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.632 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.055 (p 0.00042)
* secondary, significantly worse: switches vs dashjs_throughput: +2.493 (p 4.8e-61)
* secondary, significantly worse: switches vs hlsjs: +7.108 (p 1.3e-130)
* secondary, significantly worse: switches vs festive: +5.933 (p 2e-131)
* secondary, significantly worse: switches vs robustmpc: +2.184 (p 1.5e-40)
* secondary, significantly worse: switches vs pensieve_v12: +0.827 (p 9.5e-08)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.569 (p 1.6e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.143 (p 3.3e-58)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.378 (p 2e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.466 (p 1.7e-139)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.154 (p 1e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.136 (p 1.7e-47)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.121 (p 9.4e-32)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.567 (p 6.7e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.016 (p 2.5e-115)
* secondary, significantly worse: oscillations vs festive: +2.927 (p 2.4e-114)
* secondary, significantly worse: oscillations vs robustmpc: +1.966 (p 9.6e-74)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.319 (p 2.7e-36)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.779 (p 3.2e-48)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.038 (p 8.9e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.024 (p 0.0023)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.160 (p 0.088)

### all / cz2g2_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.018
* scenario norway_3g:tram per-session vs bola: won 41/107, median -0.029
* scenario norway_3g:train: -1.429 vs best competitor -1.244
* scenario norway_3g:metro: -5.880 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.110 vs best competitor 11.464
* scenario belgium_4g:train: 7.461 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs festive: +0.069 (p 7.1e-06)
* secondary, significantly worse: longest stall s vs bola: +0.120 (p 0.039)
* secondary, significantly worse: longest stall s vs festive: +0.289 (p 0.017)
* secondary, significantly worse: switches vs dashjs_throughput: +2.838 (p 5.5e-67)
* secondary, significantly worse: switches vs hlsjs: +7.454 (p 7.5e-131)
* secondary, significantly worse: switches vs festive: +6.279 (p 5e-133)
* secondary, significantly worse: switches vs robustmpc: +2.530 (p 1.4e-48)
* secondary, significantly worse: switches vs pensieve_v12: +1.173 (p 1.2e-13)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.915 (p 2e-10)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.158 (p 2.9e-63)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.394 (p 4.1e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.482 (p 9.2e-140)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.169 (p 1.7e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.151 (p 6.9e-54)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.137 (p 1e-36)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.848 (p 1.1e-59)
* secondary, significantly worse: oscillations vs hlsjs: +3.297 (p 7.3e-118)
* secondary, significantly worse: oscillations vs festive: +3.208 (p 2e-117)
* secondary, significantly worse: oscillations vs robustmpc: +2.247 (p 5.4e-83)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.263 (p 7.4e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.723 (p 2.4e-43)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.040 (p 2.7e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.026 (p 0.0019)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.001 (p 0.87)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.015 (p 0.28)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.007 (p 0.66)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.133 (p 0.056)

### all / cz2g2_xB: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.013
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.000
* scenario norway_3g:train: -1.392 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.092 vs best competitor 11.464
* scenario belgium_4g:train: 7.097 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.631 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.050 (p 0.0012)
* secondary, significantly worse: switches vs dashjs_throughput: +2.692 (p 3.2e-66)
* secondary, significantly worse: switches vs hlsjs: +7.307 (p 5.7e-131)
* secondary, significantly worse: switches vs festive: +6.132 (p 1.2e-132)
* secondary, significantly worse: switches vs robustmpc: +2.383 (p 4.1e-46)
* secondary, significantly worse: switches vs pensieve_v12: +1.026 (p 1.7e-11)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.768 (p 1.7e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.143 (p 1.1e-58)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.378 (p 1.6e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.467 (p 1.8e-139)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.154 (p 6.7e-62)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.136 (p 7.5e-49)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.122 (p 7.7e-33)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.673 (p 2.9e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.123 (p 1.8e-115)
* secondary, significantly worse: oscillations vs festive: +3.034 (p 9.6e-115)
* secondary, significantly worse: oscillations vs robustmpc: +2.073 (p 4.2e-77)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.321 (p 3.4e-38)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.782 (p 2.3e-48)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.038 (p 7.7e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.024 (p 0.0021)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.121 (p 0.25)

### all / cz15g2_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.018
* scenario norway_3g:tram per-session vs bola: won 41/107, median -0.029
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.006
* scenario norway_3g:train: -1.431 vs best competitor -1.244
* scenario norway_3g:metro: -5.880 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.100 vs best competitor 11.464
* scenario belgium_4g:train: 7.325 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs festive: +0.056 (p 0.00026)
* secondary, significantly worse: longest stall s vs festive: +0.223 (p 0.04)
* secondary, significantly worse: switches vs dashjs_throughput: +2.985 (p 3e-72)
* secondary, significantly worse: switches vs hlsjs: +7.601 (p 1.2e-131)
* secondary, significantly worse: switches vs festive: +6.425 (p 5.8e-134)
* secondary, significantly worse: switches vs robustmpc: +2.677 (p 1.1e-53)
* secondary, significantly worse: switches vs pensieve_v12: +1.320 (p 2.3e-16)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.061 (p 5.4e-13)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.166 (p 4.7e-67)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.402 (p 7.2e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.490 (p 2.8e-140)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.177 (p 3.1e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.159 (p 7.5e-56)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.145 (p 6.4e-39)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.970 (p 9.6e-66)
* secondary, significantly worse: oscillations vs hlsjs: +3.420 (p 1e-119)
* secondary, significantly worse: oscillations vs festive: +3.331 (p 2.4e-119)
* secondary, significantly worse: oscillations vs robustmpc: +2.370 (p 6.3e-88)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.256 (p 0.0019)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.283 (p 4.7e-36)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.744 (p 2.6e-45)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.040 (p 9.5e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.026 (p 0.0004)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.001 (p 0.97)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.054 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs pensieve_ctrl13: +0.005 (p 0.11)

### all / cz15g2_xB: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.013
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.000
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.281
* scenario norway_3g:train: -1.392 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.082 vs best competitor 11.464
* scenario belgium_4g:train: 6.893 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.623 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.047 (p 0.0024)
* secondary, significantly worse: switches vs dashjs_throughput: +2.829 (p 6.7e-71)
* secondary, significantly worse: switches vs hlsjs: +7.445 (p 1.6e-131)
* secondary, significantly worse: switches vs festive: +6.270 (p 6e-133)
* secondary, significantly worse: switches vs robustmpc: +2.521 (p 2.7e-51)
* secondary, significantly worse: switches vs pensieve_v12: +1.164 (p 2.5e-14)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.906 (p 9.1e-11)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.153 (p 6e-64)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.389 (p 4.8e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.477 (p 1.2e-139)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.165 (p 1.4e-66)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.146 (p 4.6e-52)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.132 (p 8.1e-36)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.778 (p 5.2e-60)
* secondary, significantly worse: oscillations vs hlsjs: +3.228 (p 3e-117)
* secondary, significantly worse: oscillations vs festive: +3.139 (p 2.2e-116)
* secondary, significantly worse: oscillations vs robustmpc: +2.177 (p 4.5e-82)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.351 (p 2.1e-44)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.811 (p 3e-51)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.043 (p 2.6e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.029 (p 5.7e-05)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.107 (p 0.3)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.064 (p 0.13)

### all / owg2_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.018
* scenario norway_3g:tram per-session vs bola: won 41/107, median -0.029
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.289
* scenario norway_3g:train: -1.435 vs best competitor -1.244
* scenario norway_3g:metro: -5.880 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.090 vs best competitor 11.464
* scenario belgium_4g:train: 7.325 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.697 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.049 (p 0.0014)
* secondary, significantly worse: switches vs dashjs_throughput: +3.154 (p 4.8e-77)
* secondary, significantly worse: switches vs hlsjs: +7.769 (p 5.3e-132)
* secondary, significantly worse: switches vs festive: +6.594 (p 2.1e-134)
* secondary, significantly worse: switches vs robustmpc: +2.845 (p 8e-59)
* secondary, significantly worse: switches vs pensieve_v12: +1.488 (p 7.8e-20)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.230 (p 4e-16)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.177 (p 1.1e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.413 (p 6.8e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.501 (p 1.9e-140)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.189 (p 3.1e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.170 (p 5.5e-59)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.156 (p 8.3e-42)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.114 (p 4.9e-71)
* secondary, significantly worse: oscillations vs hlsjs: +3.563 (p 2.5e-121)
* secondary, significantly worse: oscillations vs festive: +3.474 (p 6e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.513 (p 3.7e-93)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.399 (p 9.3e-06)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.148 (p 0.0033)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.319 (p 8.7e-42)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.779 (p 4.9e-48)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.045 (p 2.8e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.031 (p 7.9e-06)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.166 (p 0.12)

### all / owg2_xB: failed checks

* per-session easy vs bba0: won 24/37, median +0.265, p 0.087
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.013
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.618
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.001
* scenario norway_3g:train: -1.399 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.062 vs best competitor 11.464
* scenario belgium_4g:train: 6.791 vs best competitor 8.808
* scenario ireland_4g:pedestrian_B: 9.185 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.609 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.039 (p 0.012)
* secondary, significantly worse: switches vs dashjs_throughput: +3.053 (p 1.3e-77)
* secondary, significantly worse: switches vs hlsjs: +7.669 (p 7e-132)
* secondary, significantly worse: switches vs festive: +6.494 (p 4.2e-134)
* secondary, significantly worse: switches vs robustmpc: +2.745 (p 4.9e-58)
* secondary, significantly worse: switches vs pensieve_v12: +1.388 (p 2e-18)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.130 (p 1.7e-14)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.168 (p 3.4e-71)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.403 (p 2.9e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.491 (p 5.3e-140)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.179 (p 3.4e-71)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.161 (p 1e-55)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.146 (p 7.9e-39)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.953 (p 1.9e-67)
* secondary, significantly worse: oscillations vs hlsjs: +3.403 (p 1.8e-118)
* secondary, significantly worse: oscillations vs festive: +3.314 (p 5.6e-118)
* secondary, significantly worse: oscillations vs robustmpc: +2.353 (p 3.5e-88)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.239 (p 0.0019)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.383 (p 2.8e-52)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.016 (p 0.044)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.843 (p 2.9e-54)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.049 (p 7.5e-10)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.034 (p 1e-06)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.117 (p 0.28)

### all / cz2g2_noow_xA: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.007
* scenario norway_3g:tram per-session vs bola: won 43/107, median -0.029
* scenario norway_3g:train: -1.451 vs best competitor -1.244
* scenario norway_3g:metro: -5.882 vs best competitor -5.879
* scenario belgium_4g:train: 7.461 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.498 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.076 (p 8.9e-07)
* secondary, significantly worse: longest stall s vs bola: +0.190 (p 0.0096)
* secondary, significantly worse: longest stall s vs festive: +0.359 (p 0.0094)
* secondary, significantly worse: switches vs dashjs_throughput: +3.241 (p 1.2e-86)
* secondary, significantly worse: switches vs hlsjs: +7.857 (p 8.9e-132)
* secondary, significantly worse: switches vs festive: +6.681 (p 4.6e-136)
* secondary, significantly worse: switches vs robustmpc: +2.933 (p 8.9e-60)
* secondary, significantly worse: switches vs pensieve_v12: +1.576 (p 1.8e-23)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.317 (p 4e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.179 (p 1.4e-85)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.415 (p 8.6e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.503 (p 1.9e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.190 (p 1.3e-78)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.172 (p 1.7e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.158 (p 2.2e-50)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.027 (p 1.3e-68)
* secondary, significantly worse: oscillations vs hlsjs: +3.477 (p 9.5e-120)
* secondary, significantly worse: oscillations vs festive: +3.388 (p 2.1e-119)
* secondary, significantly worse: oscillations vs robustmpc: +2.427 (p 2.4e-88)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.313 (p 0.00025)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.061 (p 0.023)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.173 (p 2.4e-22)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.633 (p 1.3e-41)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.021 (p 0.0037)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.150 (p 0.75)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.002 (p 0.99)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.1)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.014 (p 0.37)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.007 (p 0.53)

### all / cz2g2_noow_xB: failed checks

* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.015
* scenario norway_3g:train: -1.390 vs best competitor -1.244
* scenario belgium_4g:train: 7.097 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.628 vs best competitor 2.701
* scenario ireland_4g:train_B: 0.399 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.060 (p 0.0001)
* secondary, significantly worse: switches vs dashjs_throughput: +3.109 (p 2.5e-85)
* secondary, significantly worse: switches vs hlsjs: +7.725 (p 5.9e-132)
* secondary, significantly worse: switches vs festive: +6.549 (p 1.7e-135)
* secondary, significantly worse: switches vs robustmpc: +2.801 (p 1.9e-58)
* secondary, significantly worse: switches vs pensieve_v12: +1.444 (p 9.4e-21)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.185 (p 1.4e-16)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.166 (p 8.9e-82)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.401 (p 5e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.489 (p 1.5e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.177 (p 5.5e-78)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.159 (p 3.5e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.144 (p 5.2e-46)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.857 (p 1.3e-64)
* secondary, significantly worse: oscillations vs hlsjs: +3.306 (p 9.8e-119)
* secondary, significantly worse: oscillations vs festive: +3.217 (p 4.7e-118)
* secondary, significantly worse: oscillations vs robustmpc: +2.256 (p 1.1e-84)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.142 (p 0.026)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.227 (p 2.6e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.687 (p 1.3e-46)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.019 (p 0.0046)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.006 (p 0.7)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.042 (p 0.27)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.210 (p 0.089)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.004 (p 0.44)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| cz2g1_xA | 4.143 | 11.183 | 5.576 | 1.462 | 9/10 | 3 | 26 | 2 |
| cz2g1_xB | 4.171 | 11.104 | 5.547 | 1.580 | 9/10 | 3 | 23 | 4 |
| cz2g2_xA | 4.121 | 11.218 | 5.547 | 1.445 | 10/10 | 1 | 26 | 2 |
| cz2g2_xB | 4.177 | 11.083 | 5.548 | 1.595 | 9/10 | 3 | 23 | 4 |
| cz15g2_xA | 4.146 | 11.154 | 5.531 | 1.532 | 10/10 | 3 | 24 | 4 |
| cz15g2_xB | 4.139 | 10.981 | 5.509 | 1.564 | 9/10 | 4 | 23 | 4 |
| owg2_xA | 4.104 | 11.073 | 5.482 | 1.507 | 9/10 | 4 | 24 | 3 |
| owg2_xB | 4.089 | 10.923 | 5.454 | 1.522 | 8/10 | 6 | 24 | 2 |
| cz2g2_noow_xA | 4.144 | 11.223 | 5.614 | 1.409 | 9/10 | 2 | 27 | 4 |
| cz2g2_noow_xB | 4.190 | 11.094 | 5.584 | 1.578 | 8/10 | 4 | 25 | 3 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | cz2g1_xA | cz2g1_xB | cz2g2_xA | cz2g2_xB | cz15g2_xA | cz15g2_xB | owg2_xA | owg2_xB | cz2g2_noow_xA | cz2g2_noow_xB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 3.792 | 3.506 | 3.806 | 3.479 | 3.633 | 3.455 | 3.587 | 3.430 | 4.021 | 3.728 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 0.590 | 0.554 | 0.597 | 0.553 | 0.571 | 0.549 | 0.563 | 0.537 | 0.620 | 0.573 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.310 | 0.290 | 0.317 | 0.292 | 0.300 | 0.286 | 0.290 | 0.275 | 0.324 | 0.302 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 3.107 | 2.956 | 3.150 | 2.935 | 3.052 | 2.914 | 3.009 | 2.895 | 3.253 | 3.061 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 9.924 | 9.831 | 10.071 | 10.029 | 10.231 | 10.183 | 10.468 | 10.447 | 10.573 | 10.522 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.621 | 0.608 | 0.625 | 0.609 | 0.633 | 0.621 | 0.650 | 0.638 | 0.654 | 0.638 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.351 | 3.147 | 3.419 | 3.280 | 3.551 | 3.397 | 3.754 | 3.602 | 3.649 | 3.497 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 6.498 | 6.420 | 6.485 | 6.419 | 6.461 | 6.384 | 6.421 | 6.343 | 6.606 | 6.542 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 2.995 | 2.997 | 2.991 | 2.995 | 2.992 | 2.989 | 2.986 | 2.983 | 3.016 | 3.021 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | 0.457 | 0.685 | 0.426 | 0.709 | 0.570 | 0.687 | 0.561 | 0.654 | 0.299 | 0.550 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.264 | 2.272 | 2.249 | 2.261 | 2.252 | 2.252 | 2.243 | 2.244 | 2.270 | 2.279 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.522 | 3.564 | 3.496 | 3.568 | 3.513 | 3.517 | 3.455 | 3.450 | 3.490 | 3.552 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 2.281 | 2.348 | 2.247 | 2.349 | 2.247 | 2.275 | 2.156 | 2.174 | 2.183 | 2.275 |

### irish4g / cz2g1_xA: failed checks

* mean easy vs bba0: tie (+0.554, p 0.062)
* per-session easy vs bba0: won 18/26, median +0.444, p 0.086
* scenario ireland_4g:bus_A: 2.690 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.041 (p 0.009)
* secondary, significantly worse: sessions with a stall vs festive: +0.115 (p 1.3e-09)
* secondary, significantly worse: longest stall s vs bola: +0.177 (p 0.0061)
* secondary, significantly worse: longest stall s vs festive: +0.333 (p 0.00072)
* secondary, significantly worse: switches vs dashjs_throughput: +2.408 (p 2.8e-39)
* secondary, significantly worse: switches vs hlsjs: +7.646 (p 1.9e-91)
* secondary, significantly worse: switches vs festive: +6.519 (p 1.1e-91)
* secondary, significantly worse: switches vs robustmpc: +2.261 (p 9.9e-29)
* secondary, significantly worse: switches vs pensieve_v12: +1.158 (p 8.6e-10)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.553 (p 5.3e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.175 (p 3.6e-40)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.468 (p 7.1e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.566 (p 1.6e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.190 (p 6.5e-48)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.194 (p 5.7e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.208 (p 9.6e-47)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.647 (p 3.4e-36)
* secondary, significantly worse: oscillations vs hlsjs: +3.232 (p 2e-81)
* secondary, significantly worse: oscillations vs festive: +3.161 (p 4.6e-81)
* secondary, significantly worse: oscillations vs robustmpc: +2.164 (p 6.8e-57)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.285 (p 0.0059)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.369 (p 0.0002)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.330 (p 1.5e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.851 (p 4.8e-31)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.057 (p 1.8e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.046 (p 9.4e-07)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.024 (p 0.39)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.027 (p 0.13)

### irish4g / cz2g1_xB: failed checks

* mean easy vs bba0: tie (+0.476, p 0.09)
* per-session easy vs bba0: won 18/26, median +0.327, p 0.12
* scenario ireland_4g:bus_A: 2.632 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.095 (p 1.3e-06)
* secondary, significantly worse: longest stall s vs festive: +0.182 (p 0.024)
* secondary, significantly worse: switches vs dashjs_throughput: +2.315 (p 2e-38)
* secondary, significantly worse: switches vs hlsjs: +7.553 (p 3.5e-91)
* secondary, significantly worse: switches vs festive: +6.425 (p 1.2e-91)
* secondary, significantly worse: switches vs robustmpc: +2.168 (p 9.8e-27)
* secondary, significantly worse: switches vs pensieve_v12: +1.064 (p 1.4e-08)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.459 (p 5.7e-16)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.162 (p 3.8e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.456 (p 5e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.553 (p 2.1e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.177 (p 4.8e-44)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.181 (p 1.5e-40)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.195 (p 5.4e-43)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.444 (p 1e-31)
* secondary, significantly worse: oscillations vs hlsjs: +3.029 (p 1.6e-80)
* secondary, significantly worse: oscillations vs festive: +2.958 (p 2.9e-80)
* secondary, significantly worse: oscillations vs robustmpc: +1.961 (p 7.5e-50)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.166 (p 0.031)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.407 (p 5.4e-34)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.929 (p 7.5e-35)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.054 (p 4.3e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.043 (p 9.8e-07)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.020 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.007 (p 0.74)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.027 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.081 (p 0.19)

### irish4g / cz2g2_xA: failed checks

* per-session easy vs bba0: won 19/26, median +0.488, p 0.065
* secondary, significantly worse: sessions with a stall vs bola: +0.047 (p 0.0036)
* secondary, significantly worse: sessions with a stall vs festive: +0.122 (p 3.6e-10)
* secondary, significantly worse: longest stall s vs bola: +0.220 (p 0.0093)
* secondary, significantly worse: longest stall s vs festive: +0.376 (p 0.0013)
* secondary, significantly worse: switches vs dashjs_throughput: +2.556 (p 8.5e-41)
* secondary, significantly worse: switches vs hlsjs: +7.793 (p 2.4e-91)
* secondary, significantly worse: switches vs festive: +6.666 (p 6e-92)
* secondary, significantly worse: switches vs robustmpc: +2.408 (p 2.5e-30)
* secondary, significantly worse: switches vs pensieve_v12: +1.305 (p 1.8e-11)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.700 (p 9.4e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.179 (p 2e-40)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.473 (p 7.7e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.570 (p 9.4e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.194 (p 6.9e-48)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.198 (p 1.6e-45)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.212 (p 1.4e-47)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.715 (p 5.8e-37)
* secondary, significantly worse: oscillations vs hlsjs: +3.300 (p 6.8e-82)
* secondary, significantly worse: oscillations vs festive: +3.229 (p 2.5e-81)
* secondary, significantly worse: oscillations vs robustmpc: +2.232 (p 6.1e-57)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.353 (p 0.0021)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.437 (p 1.9e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.343 (p 1.1e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.864 (p 3.5e-31)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.060 (p 1e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.049 (p 2.6e-07)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.031 (p 0.33)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.034 (p 0.058)

### irish4g / cz2g2_xB: failed checks

* mean easy vs bba0: tie (+0.455, p 0.11)
* per-session easy vs bba0: won 18/26, median +0.327, p 0.14
* scenario ireland_4g:bus_A: 2.631 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.097 (p 6.5e-07)
* secondary, significantly worse: switches vs dashjs_throughput: +2.514 (p 6.3e-42)
* secondary, significantly worse: switches vs hlsjs: +7.751 (p 3.9e-91)
* secondary, significantly worse: switches vs festive: +6.624 (p 1.3e-91)
* secondary, significantly worse: switches vs robustmpc: +2.366 (p 4.4e-30)
* secondary, significantly worse: switches vs pensieve_v12: +1.263 (p 3.5e-11)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.658 (p 1.1e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.164 (p 2.9e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.457 (p 4.6e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.554 (p 2.6e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.179 (p 5.3e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.182 (p 9.9e-42)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.196 (p 3.3e-44)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.576 (p 1.4e-34)
* secondary, significantly worse: oscillations vs hlsjs: +3.161 (p 1.2e-80)
* secondary, significantly worse: oscillations vs festive: +3.090 (p 2.8e-80)
* secondary, significantly worse: oscillations vs robustmpc: +2.093 (p 1.3e-52)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.214 (p 0.024)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.298 (p 0.00094)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.409 (p 7.5e-35)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.930 (p 4.6e-35)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.056 (p 1.2e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.045 (p 5.8e-07)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.2)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.008 (p 0.66)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.006 (p 0.37)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.161 (p 0.06)

### irish4g / cz15g2_xA: failed checks

* mean easy vs bba0: tie (+0.525, p 0.071)
* per-session easy vs bba0: won 17/26, median +0.388, p 0.11
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.006
* secondary, significantly worse: sessions with a stall vs festive: +0.105 (p 4.3e-08)
* secondary, significantly worse: longest stall s vs festive: +0.278 (p 0.0053)
* secondary, significantly worse: switches vs dashjs_throughput: +2.715 (p 1.9e-44)
* secondary, significantly worse: switches vs hlsjs: +7.953 (p 9.3e-92)
* secondary, significantly worse: switches vs festive: +6.825 (p 1.5e-92)
* secondary, significantly worse: switches vs robustmpc: +2.568 (p 3.6e-34)
* secondary, significantly worse: switches vs pensieve_v12: +1.464 (p 1.4e-13)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.859 (p 5.5e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.187 (p 2.2e-43)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.481 (p 3.6e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.578 (p 5.7e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.202 (p 2e-51)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.206 (p 4.8e-47)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.220 (p 4.2e-49)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.847 (p 4.3e-41)
* secondary, significantly worse: oscillations vs hlsjs: +3.432 (p 3.7e-83)
* secondary, significantly worse: oscillations vs festive: +3.361 (p 8.4e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.364 (p 5.1e-61)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.485 (p 2.9e-05)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.569 (p 1.2e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.367 (p 1.1e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.888 (p 1e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.059 (p 3.1e-10)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.048 (p 4.6e-08)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.005 (p 1)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.031 (p 0.056)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.36)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.122 (p 0.053)

### irish4g / cz15g2_xB: failed checks

* mean easy vs bba0: tie (+0.353, p 0.2)
* per-session easy vs bba0: won 16/26, median +0.224, p 0.3
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.281
* scenario ireland_4g:bus_A: 2.623 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.092 (p 2.3e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +2.668 (p 2e-45)
* secondary, significantly worse: switches vs hlsjs: +7.905 (p 2.3e-91)
* secondary, significantly worse: switches vs festive: +6.778 (p 7.4e-92)
* secondary, significantly worse: switches vs robustmpc: +2.520 (p 2.9e-34)
* secondary, significantly worse: switches vs pensieve_v12: +1.417 (p 1e-13)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.812 (p 9.1e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.175 (p 1.6e-42)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.469 (p 2.9e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.566 (p 1.7e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.190 (p 1.1e-49)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.194 (p 1.2e-44)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.208 (p 1.2e-46)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.693 (p 6.2e-38)
* secondary, significantly worse: oscillations vs hlsjs: +3.278 (p 4.9e-82)
* secondary, significantly worse: oscillations vs festive: +3.207 (p 1.6e-81)
* secondary, significantly worse: oscillations vs robustmpc: +2.210 (p 7.9e-57)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.331 (p 0.00082)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.415 (p 1.6e-05)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.444 (p 3.4e-40)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.965 (p 3.7e-37)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.063 (p 1.5e-11)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.051 (p 4.3e-09)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.32)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.003 (p 0.89)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.140 (p 0.087)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.024 (p 0.14)

### irish4g / owg2_xA: failed checks

* mean easy vs bba0: tie (+0.445, p 0.13)
* per-session easy vs bba0: won 15/26, median +0.286, p 0.27
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.289
* scenario ireland_4g:bus_A: 2.697 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.095 (p 9.2e-07)
* secondary, significantly worse: longest stall s vs festive: +0.235 (p 0.017)
* secondary, significantly worse: switches vs dashjs_throughput: +2.953 (p 7.8e-49)
* secondary, significantly worse: switches vs hlsjs: +8.190 (p 4.6e-92)
* secondary, significantly worse: switches vs festive: +7.063 (p 8e-93)
* secondary, significantly worse: switches vs robustmpc: +2.805 (p 5.1e-39)
* secondary, significantly worse: switches vs pensieve_v12: +1.702 (p 6.3e-17)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.097 (p 1e-27)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.204 (p 2.4e-49)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.497 (p 3.3e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.595 (p 3.9e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.219 (p 1.2e-55)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.223 (p 8.3e-50)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.237 (p 1.4e-51)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.051 (p 7.1e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.636 (p 3.1e-84)
* secondary, significantly worse: oscillations vs festive: +3.564 (p 7e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.568 (p 8.5e-66)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.688 (p 2.1e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.773 (p 1.5e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.406 (p 3.6e-37)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.927 (p 5.2e-35)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.066 (p 5.7e-12)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.054 (p 3.1e-10)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.020 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.007 (p 0.74)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.079 (p 0.16)

### irish4g / owg2_xB: failed checks

* mean easy vs bba0: tie (+0.295, p 0.29)
* per-session easy vs bba0: won 15/26, median +0.204, p 0.5
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.618
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.001
* scenario ireland_4g:pedestrian_B: 9.185 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.609 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.080 (p 3.8e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +2.932 (p 3.2e-50)
* secondary, significantly worse: switches vs hlsjs: +8.169 (p 1.7e-91)
* secondary, significantly worse: switches vs festive: +7.042 (p 1.7e-92)
* secondary, significantly worse: switches vs robustmpc: +2.785 (p 1.4e-39)
* secondary, significantly worse: switches vs pensieve_v12: +1.681 (p 2.2e-17)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.076 (p 1.2e-27)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.193 (p 1.7e-47)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.486 (p 2.5e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.584 (p 1.6e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.208 (p 1.7e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.211 (p 2.2e-47)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.226 (p 8.9e-49)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.898 (p 1.6e-43)
* secondary, significantly worse: oscillations vs hlsjs: +3.483 (p 1.7e-82)
* secondary, significantly worse: oscillations vs festive: +3.412 (p 2.2e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.415 (p 8.4e-62)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.536 (p 1.4e-06)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.620 (p 6.4e-09)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.484 (p 3.8e-47)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.065 (p 0.0069)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.005 (p 1e-39)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.069 (p 1.1e-12)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.057 (p 3.2e-11)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.005 (p 0.79)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.121 (p 0.13)

### irish4g / cz2g2_noow_xA: failed checks

* per-session easy vs bba0: won 19/26, median +0.549, p 0.065
* scenario ireland_4g:train_B: 0.498 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs bola: +0.054 (p 0.00065)
* secondary, significantly worse: sessions with a stall vs festive: +0.129 (p 3.5e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.041 (p 0.021)
* secondary, significantly worse: longest stall s vs bola: +0.323 (p 0.0015)
* secondary, significantly worse: longest stall s vs festive: +0.479 (p 0.00066)
* secondary, significantly worse: switches vs dashjs_throughput: +3.058 (p 9.1e-58)
* secondary, significantly worse: switches vs hlsjs: +8.295 (p 1.1e-91)
* secondary, significantly worse: switches vs festive: +7.168 (p 9e-94)
* secondary, significantly worse: switches vs robustmpc: +2.910 (p 1.1e-39)
* secondary, significantly worse: switches vs pensieve_v12: +1.807 (p 2e-20)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.202 (p 2.7e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.208 (p 2.6e-58)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.501 (p 1.5e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.599 (p 7.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.223 (p 1.9e-60)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.227 (p 2e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.241 (p 1.2e-60)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.946 (p 8.3e-45)
* secondary, significantly worse: oscillations vs hlsjs: +3.531 (p 1.1e-83)
* secondary, significantly worse: oscillations vs festive: +3.459 (p 2.1e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.463 (p 9.4e-62)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.583 (p 1e-06)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.668 (p 4.8e-10)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.221 (p 3.3e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.742 (p 1.3e-29)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.035 (p 0.00015)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.024 (p 0.0096)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.129 (p 0.16)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.032 (p 0.11)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.209 (p 0.22)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.054 (p 0.088)

### irish4g / cz2g2_noow_xB: failed checks

* mean easy vs bba0: tie (+0.466, p 0.099)
* per-session easy vs bba0: won 18/26, median +0.388, p 0.14
* scenario ireland_4g:bus_A: 2.628 vs best competitor 2.701
* scenario ireland_4g:train_B: 0.399 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs bola: +0.032 (p 0.05)
* secondary, significantly worse: sessions with a stall vs festive: +0.107 (p 3.7e-08)
* secondary, significantly worse: longest stall s vs festive: +0.288 (p 0.017)
* secondary, significantly worse: switches vs dashjs_throughput: +3.007 (p 6.5e-58)
* secondary, significantly worse: switches vs hlsjs: +8.244 (p 9.4e-92)
* secondary, significantly worse: switches vs festive: +7.117 (p 1.4e-93)
* secondary, significantly worse: switches vs robustmpc: +2.859 (p 1.3e-39)
* secondary, significantly worse: switches vs pensieve_v12: +1.756 (p 1.7e-19)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.151 (p 9.2e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.193 (p 2.9e-56)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.486 (p 1.1e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.584 (p 2.2e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.208 (p 5.3e-59)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.211 (p 9.3e-55)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.225 (p 8.7e-57)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.793 (p 5e-42)
* secondary, significantly worse: oscillations vs hlsjs: +3.378 (p 4.7e-83)
* secondary, significantly worse: oscillations vs festive: +3.307 (p 8.6e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.310 (p 2e-58)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.431 (p 6.5e-05)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.515 (p 4.8e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.285 (p 3.3e-28)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.807 (p 1.6e-33)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.030 (p 0.00012)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.019 (p 0.011)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.007 (p 0.87)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.019 (p 0.3)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.132 (p 0.14)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| cz2g1_xA | 3.171 | 14.366 | 3.732 | 0.762 | 10/14 | 6 | 17 | 3 |
| cz2g1_xB | 3.128 | 14.374 | 3.687 | 0.718 | 10/14 | 6 | 15 | 6 |
| cz2g2_xA | 3.163 | 14.345 | 3.717 | 0.769 | 10/14 | 7 | 17 | 4 |
| cz2g2_xB | 3.151 | 14.374 | 3.715 | 0.735 | 11/14 | 6 | 16 | 4 |
| cz15g2_xA | 3.144 | 14.308 | 3.707 | 0.736 | 10/14 | 7 | 17 | 6 |
| cz15g2_xB | 3.125 | 14.318 | 3.703 | 0.685 | 11/14 | 7 | 17 | 3 |
| owg2_xA | 3.134 | 14.308 | 3.725 | 0.668 | 10/14 | 7 | 17 | 5 |
| owg2_xB | 3.093 | 14.307 | 3.678 | 0.634 | 11/14 | 7 | 17 | 3 |
| cz2g2_noow_xA | 3.179 | 14.345 | 3.736 | 0.782 | 11/14 | 6 | 17 | 5 |
| cz2g2_noow_xB | 3.170 | 14.374 | 3.729 | 0.764 | 12/14 | 4 | 17 | 2 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | cz2g1_xA | cz2g1_xB | cz2g2_xA | cz2g2_xB | cz15g2_xA | cz15g2_xB | owg2_xA | owg2_xB | cz2g2_noow_xA | cz2g2_noow_xB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 2.996 | 3.024 | 2.988 | 2.937 | 2.981 | 2.937 | 2.933 | 2.967 | 3.003 | 2.960 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.557 | 0.571 | 0.557 | 0.540 | 0.550 | 0.540 | 0.557 | 0.533 | 0.564 | 0.561 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.253 | 0.260 | 0.249 | 0.242 | 0.242 | 0.242 | 0.242 | 0.242 | 0.256 | 0.253 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.361 | 3.383 | 3.379 | 3.308 | 3.379 | 3.308 | 3.293 | 3.376 | 3.381 | 3.321 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 8.754 | 8.394 | 8.955 | 8.595 | 9.076 | 8.699 | 9.104 | 8.841 | 9.156 | 8.858 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.337 | 0.328 | 0.341 | 0.327 | 0.349 | 0.334 | 0.349 | 0.342 | 0.347 | 0.336 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.349 | 3.087 | 3.388 | 3.142 | 3.491 | 3.221 | 3.512 | 3.336 | 3.464 | 3.256 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.132 | 5.089 | 5.126 | 5.083 | 5.112 | 5.064 | 5.086 | 5.049 | 5.151 | 5.119 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.626 | 2.618 | 2.624 | 2.622 | 2.623 | 2.621 | 2.619 | 2.616 | 2.630 | 2.627 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.280 | -0.342 | -0.282 | -0.259 | -0.296 | -0.285 | -0.274 | -0.338 | -0.277 | -0.256 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.602 | 1.597 | 1.576 | 1.588 | 1.572 | 1.583 | 1.569 | 1.577 | 1.586 | 1.598 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.835 | 2.800 | 2.822 | 2.824 | 2.795 | 2.791 | 2.785 | 2.750 | 2.832 | 2.834 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.161 | 2.143 | 2.139 | 2.170 | 2.097 | 2.122 | 2.087 | 2.065 | 2.139 | 2.161 |

### v3pool / cz2g1_xA: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.339, p 0.079)
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.030
* scenario norway_3g:train: -1.381 vs best competitor -1.244
* scenario norway_3g:metro: -5.982 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.179 vs best competitor 11.464
* scenario belgium_4g:train: 7.410 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.215 (p 1.5e-26)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.633 (p 0.03)
* secondary, significantly worse: switches vs hlsjs: +6.561 (p 1.2e-39)
* secondary, significantly worse: switches vs festive: +5.287 (p 4.4e-41)
* secondary, significantly worse: switches vs robustmpc: +2.578 (p 2.6e-18)
* secondary, significantly worse: switches vs pensieve_v12: +0.702 (p 0.017)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.111 (p 2e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.228 (p 2.1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.298 (p 1.1e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.114 (p 8.8e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.051 (p 3.4e-10)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.080 (p 1.2e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.253 (p 5.7e-37)
* secondary, significantly worse: oscillations vs festive: +3.128 (p 1.6e-36)
* secondary, significantly worse: oscillations vs robustmpc: +2.239 (p 3.2e-27)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.094 (p 0.00082)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.430 (p 7e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.024 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.014 (p 0.58)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.093 (p 0.65)

### v3pool / cz2g1_xB: failed checks

* mean easy vs hlsjs: tie (+1.499, p 0.051)
* mean easy vs pensieve_ctrl13: tie (+0.346, p 0.051)
* scenario norway_3g:train: -1.379 vs best competitor -1.244
* scenario norway_3g:metro: -5.945 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.027 vs best competitor 11.464
* scenario belgium_4g:train: 7.104 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +2.855 (p 4.9e-24)
* secondary, significantly worse: switches vs hlsjs: +6.201 (p 2.9e-39)
* secondary, significantly worse: switches vs festive: +4.927 (p 5.5e-40)
* secondary, significantly worse: switches vs robustmpc: +2.218 (p 3.8e-15)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.102 (p 3.7e-28)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.219 (p 1.9e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.289 (p 9.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.106 (p 1.2e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.043 (p 2.8e-10)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.817 (p 1e-21)
* secondary, significantly worse: oscillations vs hlsjs: +2.990 (p 4.8e-36)
* secondary, significantly worse: oscillations vs festive: +2.865 (p 2.4e-35)
* secondary, significantly worse: oscillations vs robustmpc: +1.976 (p 4.1e-25)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.137 (p 9.1e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.473 (p 4.9e-17)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.051 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.021 (p 0.39)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.115 (p 0.78)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.273 (p 0.18)
* secondary, worse mean (n.s.): switches vs pensieve_v12: +0.343 (p 0.3)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.47)

### v3pool / cz2g2_xA: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.317, p 0.096)
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.018
* scenario norway_3g:tram per-session vs bola: won 41/107, median -0.029
* scenario norway_3g:train: -1.429 vs best competitor -1.244
* scenario norway_3g:metro: -5.880 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.110 vs best competitor 11.464
* scenario belgium_4g:train: 7.461 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.415 (p 1.4e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.834 (p 0.01)
* secondary, significantly worse: switches vs hlsjs: +6.761 (p 9.5e-40)
* secondary, significantly worse: switches vs festive: +5.488 (p 9.8e-42)
* secondary, significantly worse: switches vs robustmpc: +2.779 (p 1.6e-19)
* secondary, significantly worse: switches vs pensieve_v12: +0.903 (p 0.0012)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.115 (p 2e-30)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.232 (p 1.3e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.302 (p 1.8e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.119 (p 6.1e-19)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.056 (p 1.3e-11)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.118 (p 4.2e-24)
* secondary, significantly worse: oscillations vs hlsjs: +3.291 (p 3.8e-37)
* secondary, significantly worse: oscillations vs festive: +3.166 (p 3.1e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.277 (p 2.6e-27)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.100 (p 2.4e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.436 (p 5.3e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.015 (p 0.26)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.010 (p 0.69)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.111 (p 0.64)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.003 (p 0.5)

### v3pool / cz2g2_xB: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.346, p 0.065)
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.013
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.000
* scenario norway_3g:train: -1.392 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.092 vs best competitor 11.464
* scenario belgium_4g:train: 7.097 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.055 (p 9.7e-26)
* secondary, significantly worse: switches vs hlsjs: +6.401 (p 8.4e-40)
* secondary, significantly worse: switches vs festive: +5.128 (p 2.3e-41)
* secondary, significantly worse: switches vs robustmpc: +2.419 (p 2e-17)
* secondary, significantly worse: switches vs pensieve_v12: +0.543 (p 0.039)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.101 (p 7.2e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.218 (p 1.6e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.288 (p 1e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.105 (p 1.4e-19)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.042 (p 1.2e-10)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.872 (p 4.1e-22)
* secondary, significantly worse: oscillations vs hlsjs: +3.045 (p 4.2e-36)
* secondary, significantly worse: oscillations vs festive: +2.920 (p 1.1e-35)
* secondary, significantly worse: oscillations vs robustmpc: +2.031 (p 9.7e-26)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.143 (p 5.4e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.479 (p 3.9e-17)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.003 (p 0.91)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.040 (p 0.47)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.474 (p 0.071)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.001 (p 0.32)

### v3pool / cz15g2_xA: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.280, p 0.061)
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.018
* scenario norway_3g:tram per-session vs bola: won 41/107, median -0.029
* scenario norway_3g:train: -1.431 vs best competitor -1.244
* scenario norway_3g:metro: -5.880 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.100 vs best competitor 11.464
* scenario belgium_4g:train: 7.325 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.536 (p 3.7e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.955 (p 0.0036)
* secondary, significantly worse: switches vs hlsjs: +6.882 (p 4e-40)
* secondary, significantly worse: switches vs festive: +5.609 (p 6.9e-42)
* secondary, significantly worse: switches vs robustmpc: +2.900 (p 9.4e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.024 (p 0.00028)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.123 (p 5.7e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.240 (p 3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.310 (p 8.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.127 (p 9.9e-20)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.064 (p 1.7e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.221 (p 5.2e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.394 (p 8.9e-38)
* secondary, significantly worse: oscillations vs festive: +3.270 (p 9.4e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.381 (p 3e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.113 (p 3.2e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.449 (p 3.1e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.008 (p 0.21)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.003 (p 0.93)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.111 (p 0.64)
* secondary, worse mean (n.s.): switches vs bola: +0.042 (p 0.54)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.107 (p 0.28)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.001 (p 0.57)

### v3pool / cz15g2_xB: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.290, p 0.07)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.052
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.013
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.000
* scenario norway_3g:train: -1.392 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.082 vs best competitor 11.464
* scenario belgium_4g:train: 6.893 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.159 (p 8e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.578 (p 0.037)
* secondary, significantly worse: switches vs hlsjs: +6.505 (p 5.3e-40)
* secondary, significantly worse: switches vs festive: +5.232 (p 2.4e-41)
* secondary, significantly worse: switches vs robustmpc: +2.522 (p 2.1e-18)
* secondary, significantly worse: switches vs pensieve_v12: +0.647 (p 0.015)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.109 (p 5.9e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.225 (p 3.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.295 (p 1e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.112 (p 2e-20)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.049 (p 5.4e-11)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.952 (p 1.6e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.125 (p 2e-36)
* secondary, significantly worse: oscillations vs festive: +3.000 (p 5e-36)
* secondary, significantly worse: oscillations vs robustmpc: +2.111 (p 1.6e-26)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.162 (p 5.2e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.497 (p 9.2e-18)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.003 (p 0.91)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.040 (p 0.47)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.37)

### v3pool / owg2_xA: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.280, p 0.061)
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.018
* scenario norway_3g:tram per-session vs bola: won 41/107, median -0.029
* scenario norway_3g:train: -1.435 vs best competitor -1.244
* scenario norway_3g:metro: -5.880 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.090 vs best competitor 11.464
* scenario belgium_4g:train: 7.325 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.564 (p 1.6e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.983 (p 0.0031)
* secondary, significantly worse: switches vs hlsjs: +6.910 (p 3.2e-40)
* secondary, significantly worse: switches vs festive: +5.637 (p 5.3e-42)
* secondary, significantly worse: switches vs robustmpc: +2.927 (p 4.2e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.052 (p 0.00012)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.123 (p 1.4e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.240 (p 3.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.310 (p 8.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.127 (p 3.1e-20)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.064 (p 1.1e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.242 (p 1.4e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.415 (p 3.1e-38)
* secondary, significantly worse: oscillations vs festive: +3.291 (p 3.2e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.401 (p 1e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.140 (p 1.3e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.476 (p 1.5e-15)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.003 (p 0.92)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.025 (p 0.4)
* secondary, worse mean (n.s.): switches vs bola: +0.069 (p 0.49)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.128 (p 0.25)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.63)

### v3pool / owg2_xB: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.279, p 0.079)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.052
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.013
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* scenario norway_3g:train: -1.399 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.062 vs best competitor 11.464
* scenario belgium_4g:train: 6.791 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.301 (p 1.1e-28)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.720 (p 0.014)
* secondary, significantly worse: switches vs hlsjs: +6.647 (p 2.3e-40)
* secondary, significantly worse: switches vs festive: +5.374 (p 1.1e-41)
* secondary, significantly worse: switches vs robustmpc: +2.664 (p 9.1e-20)
* secondary, significantly worse: switches vs pensieve_v12: +0.789 (p 0.0041)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.117 (p 1.9e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.233 (p 2.6e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.303 (p 4.8e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.120 (p 4e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.057 (p 4.2e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.066 (p 2e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.239 (p 3.4e-37)
* secondary, significantly worse: oscillations vs festive: +3.114 (p 8.6e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.225 (p 1.1e-27)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.176 (p 8.6e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.512 (p 2.5e-18)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.003 (p 0.93)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.108 (p 0.75)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.63)

### v3pool / cz2g2_noow_xA: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.317, p 0.096)
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.007
* scenario norway_3g:tram per-session vs bola: won 43/107, median -0.029
* scenario norway_3g:train: -1.451 vs best competitor -1.244
* scenario norway_3g:metro: -5.882 vs best competitor -5.879
* scenario belgium_4g:train: 7.461 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.616 (p 2.6e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.035 (p 0.0027)
* secondary, significantly worse: switches vs hlsjs: +6.962 (p 2.5e-40)
* secondary, significantly worse: switches vs festive: +5.689 (p 1.3e-42)
* secondary, significantly worse: switches vs robustmpc: +2.979 (p 2.6e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.104 (p 5.4e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.121 (p 6e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.237 (p 1e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.307 (p 8.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.124 (p 3.3e-20)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.061 (p 3.6e-13)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.194 (p 3.8e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.367 (p 2.9e-37)
* secondary, significantly worse: oscillations vs festive: +3.242 (p 3e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.353 (p 6.4e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.075 (p 9.2e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.411 (p 1.3e-14)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.030 (p 0.29)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.46)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.113 (p 0.67)
* secondary, worse mean (n.s.): switches vs bola: +0.121 (p 0.43)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.080 (p 0.35)

### v3pool / cz2g2_noow_xB: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.346, p 0.065)
* scenario norway_3g:metro per-session vs bola: won 6/14, median -0.015
* scenario norway_3g:train: -1.390 vs best competitor -1.244
* scenario belgium_4g:train: 7.097 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.318 (p 7.1e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.737 (p 0.012)
* secondary, significantly worse: switches vs hlsjs: +6.664 (p 2.7e-40)
* secondary, significantly worse: switches vs festive: +5.391 (p 4.4e-42)
* secondary, significantly worse: switches vs robustmpc: +2.682 (p 4.2e-20)
* secondary, significantly worse: switches vs pensieve_v12: +0.806 (p 0.0016)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.111 (p 6.4e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.227 (p 1.2e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.297 (p 4.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.114 (p 2.4e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.051 (p 6.3e-13)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.986 (p 7.1e-24)
* secondary, significantly worse: oscillations vs hlsjs: +3.159 (p 6.4e-37)
* secondary, significantly worse: oscillations vs festive: +3.035 (p 1.5e-36)
* secondary, significantly worse: oscillations vs robustmpc: +2.145 (p 1.4e-27)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.107 (p 0.00031)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.443 (p 1.2e-16)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.014 (p 0.57)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.053 (p 0.6)
