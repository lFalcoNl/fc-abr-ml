# v4 development run v4_d18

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
| ow05 | 12.061 | 4.802 | 1.210 | 3.739 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| o3_t2 | 12.061 | 4.803 | 1.216 | 3.742 |
| ow02 | 12.061 | 4.808 | 1.222 | 3.747 |
| ow1 | 12.061 | 4.806 | **1.261** | 3.760 |
| or2 | 12.061 | 4.692 | 1.168 | 3.659 |
| or2_ow05 | 12.061 | 4.681 | 1.166 | 3.652 |
| or3_ow05 | 12.005 | 4.654 | 1.098 | 3.608 |
| ow05_ff14 | 12.047 | 4.792 | 1.207 | 3.731 |
| ow05_ff12 | 12.121 | 4.823 | 1.213 | 3.755 |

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
| ow05 | 14.427 | 14.214 | 11.704 | 12.015 | 0.499 | -1.409 | 5.965 | -1.946 | -5.858 | 0.672 | 11.672 | 12.951 | 7.257 | -0.911 | 14.700 | 9.501 | 6.978 | 8.934 | 4.250 | 2.805 | 2.027 | 1.326 | 3.274 | -5.090 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| o3_t2 | 14.427 | 14.214 | 11.704 | 12.022 | 0.499 | -1.439 | 5.958 | -1.945 | -5.858 | 0.672 | 11.672 | 12.951 | 7.257 | -0.910 | 14.700 | 9.501 | 6.978 | 8.935 | 4.251 | 2.805 | 2.027 | 1.322 | 3.294 | -5.074 |
| ow02 | 14.427 | 14.214 | 11.704 | 12.011 | 0.499 | -1.407 | 5.958 | -1.945 | -5.858 | 0.672 | 11.672 | 12.951 | 7.257 | -0.910 | 14.700 | 9.501 | 6.978 | 8.932 | 4.266 | 2.805 | 2.027 | 1.356 | 3.303 | -5.082 |
| ow1 | 14.427 | 14.214 | 11.704 | 12.022 | 0.498 | -1.404 | 5.965 | -1.946 | -5.858 | 0.672 | 11.672 | 12.951 | 7.257 | -0.899 | 14.700 | 9.501 | 6.978 | 8.915 | 4.259 | 2.805 | 2.027 | 1.375 | 3.413 | -5.085 |
| or2 | 14.427 | 14.214 | 11.564 | 11.787 | 0.499 | -1.439 | 5.790 | -1.945 | -5.858 | 0.672 | 11.089 | 12.955 | 6.833 | -0.910 | 14.700 | 9.501 | 6.889 | 8.759 | 4.139 | 2.461 | 2.022 | 1.275 | 3.257 | -5.042 |
| or2_ow05 | 14.427 | 14.214 | 11.594 | 11.778 | 0.499 | -1.409 | 5.801 | -1.946 | -5.858 | 0.672 | 11.013 | 12.920 | 6.840 | -0.911 | 14.700 | 9.501 | 6.910 | 8.740 | 4.124 | 2.432 | 2.022 | 1.229 | 3.240 | -5.009 |
| or3_ow05 | 14.427 | 14.214 | 11.350 | 11.958 | 0.499 | -1.421 | 5.634 | -1.910 | -5.869 | 0.672 | 10.891 | 12.675 | 6.866 | -0.913 | 14.700 | 9.386 | 6.853 | 8.595 | 4.100 | 2.452 | 2.000 | 1.339 | 3.097 | -5.053 |
| ow05_ff14 | 14.427 | 14.214 | 11.742 | 12.048 | 0.499 | -1.409 | 5.965 | -1.946 | -5.858 | 0.672 | 11.631 | 12.864 | 7.162 | -0.911 | 14.700 | 9.472 | 6.978 | 8.909 | 4.236 | 2.793 | 2.027 | 1.326 | 3.265 | -5.090 |
| ow05_ff12 | 14.468 | 14.214 | 11.704 | 12.054 | 0.499 | -1.409 | 5.988 | -1.946 | -5.858 | 0.672 | 11.752 | 12.978 | 7.359 | -0.911 | 14.761 | 9.585 | 7.056 | 9.015 | 4.255 | 2.829 | 2.027 | 1.329 | 3.271 | -5.090 |

ow05: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
o3_t2: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
ow02: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
ow1: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
or2: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
or2_ow05: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
or3_ow05: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
ow05_ff14: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
ow05_ff12: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)

## ow05 minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.702 | [+1.530, +1.890] | 736/879 | 1.8e-64 | 1.7e-103 | BETTER |
| pooled | bola | +0.878 | [+0.755, +1.002] | 627/879 | 4e-40 | 7.8e-56 | BETTER |
| pooled | dashjs_dynamic | +2.182 | [+2.032, +2.345] | 803/879 | 2.9e-119 | 7.1e-126 | BETTER |
| pooled | bba0 | +9.234 | [+8.330, +10.176] | 717/879 | 9.7e-71 | 1.1e-95 | BETTER |
| pooled | hlsjs | +3.920 | [+3.415, +4.464] | 727/879 | 1.4e-43 | 1.9e-100 | BETTER |
| pooled | festive | +4.727 | [+4.364, +5.084] | 761/879 | 1.8e-108 | 3.8e-112 | BETTER |
| pooled | robustmpc | +0.855 | [+0.754, +0.954] | 726/879 | 1.1e-54 | 4.1e-81 | BETTER |
| pooled | pensieve_v12 | +1.690 | [+1.427, +1.980] | 686/879 | 3.8e-30 | 6.5e-59 | BETTER |
| pooled | pensieve_ctrl13 | +1.733 | [+1.456, +2.030] | 680/879 | 5.1e-30 | 3.8e-55 | BETTER |
| easy | dashjs_throughput | +1.137 | [+0.832, +1.441] | 32/37 | 1.2e-08 | 1.6e-08 | BETTER |
| easy | bola | +2.041 | [+1.621, +2.507] | 37/37 | 1.2e-10 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.522 | [+2.044, +3.013] | 36/37 | 4.5e-12 | 5.6e-11 | BETTER |
| easy | bba0 | +0.558 | [+0.204, +0.932] | 28/37 | 0.0055 | 0.0055 | BETTER |
| easy | hlsjs | +2.246 | [+1.429, +3.136] | 27/37 | 1.5e-05 | 4e-05 | BETTER |
| easy | festive | +11.823 | [+10.764, +12.831] | 37/37 | 3.9e-22 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.542 | [+1.214, +1.881] | 36/37 | 9.6e-11 | 1.3e-10 | BETTER |
| easy | pensieve_v12 | +1.595 | [+0.754, +2.578] | 31/37 | 0.0019 | 5.7e-05 | BETTER |
| easy | pensieve_ctrl13 | +1.449 | [+0.633, +2.365] | 29/37 | 0.0028 | 0.00077 | BETTER |
| medium | dashjs_throughput | +1.713 | [+1.482, +1.989] | 423/507 | 1.7e-34 | 2.7e-59 | BETTER |
| medium | bola | +0.995 | [+0.844, +1.145] | 373/507 | 1.1e-32 | 4.2e-37 | BETTER |
| medium | dashjs_dynamic | +2.312 | [+2.116, +2.521] | 471/507 | 4.5e-76 | 1.7e-74 | BETTER |
| medium | bba0 | +9.585 | [+8.380, +10.851] | 412/507 | 7.6e-43 | 2e-55 | BETTER |
| medium | hlsjs | +3.980 | [+3.374, +4.641] | 418/507 | 3.4e-30 | 1.1e-57 | BETTER |
| medium | festive | +5.372 | [+4.896, +5.850] | 445/507 | 3e-75 | 1.7e-68 | BETTER |
| medium | robustmpc | +0.872 | [+0.741, +1.000] | 423/507 | 3.5e-34 | 2.1e-47 | BETTER |
| medium | pensieve_v12 | +1.813 | [+1.427, +2.237] | 383/507 | 6.8e-17 | 1.8e-29 | BETTER |
| medium | pensieve_ctrl13 | +1.822 | [+1.425, +2.255] | 379/507 | 1.6e-16 | 7.8e-27 | BETTER |
| hard | dashjs_throughput | +1.749 | [+1.482, +2.035] | 281/335 | 2.8e-29 | 2.8e-41 | BETTER |
| hard | bola | +0.573 | [+0.360, +0.788] | 217/335 | 2.8e-07 | 3.1e-13 | BETTER |
| hard | dashjs_dynamic | +1.948 | [+1.693, +2.213] | 296/335 | 1.9e-37 | 1.8e-47 | BETTER |
| hard | bba0 | +9.661 | [+8.196, +11.175] | 277/335 | 1e-29 | 8.2e-41 | BETTER |
| hard | hlsjs | +4.014 | [+3.120, +5.079] | 282/335 | 1e-14 | 5.3e-41 | BETTER |
| hard | festive | +2.969 | [+2.475, +3.464] | 279/335 | 2.1e-26 | 1.8e-38 | BETTER |
| hard | robustmpc | +0.753 | [+0.589, +0.921] | 267/335 | 1e-16 | 1.5e-29 | BETTER |
| hard | pensieve_v12 | +1.516 | [+1.152, +1.907] | 272/335 | 4.3e-14 | 2.5e-28 | BETTER |
| hard | pensieve_ctrl13 | +1.629 | [+1.243, +2.045] | 272/335 | 2e-14 | 2.6e-28 | BETTER |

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
| ow05 | 3.739 | 2.447 | -1.801 | -10.253 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| o3_t2 | 3.742 | 2.447 | -1.801 | -10.234 |
| ow02 | 3.747 | 2.447 | -1.798 | -10.198 |
| ow1 | 3.760 | 2.447 | -1.798 | -10.040 |
| or2 | 3.659 | 2.405 | -1.798 | -10.245 |
| or2_ow05 | 3.652 | 2.360 | -1.810 | -10.259 |
| or3_ow05 | 3.608 | 2.214 | -1.798 | -10.036 |
| ow05_ff14 | 3.731 | 2.447 | -1.801 | -10.213 |
| ow05_ff12 | 3.755 | 2.424 | -1.801 | -10.252 |

ow05 CVaR10 minus each competitor's: dashjs_throughput +4.751, bola +0.706, dashjs_dynamic +4.053, bba0 +37.814, hlsjs +14.136, festive +1.991, robustmpc +0.126, pensieve_v12 +5.304, pensieve_ctrl13 +5.835

## Every benchmark metric, pooled (mean per session; last columns: ow05 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | ow05 | E | o3_t2 | ow02 | ow1 | or2 | or2_ow05 | or3_ow05 | ow05_ff14 | ow05_ff12 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.739 | 3.785 | 3.742 | 3.747 | 3.760 | 3.659 | 3.652 | 3.608 | 3.731 | 3.755 | +0.855 | 2.3e-81 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 5.036 | 5.497 | 5.040 | 5.042 | 5.041 | 4.934 | 4.924 | 4.834 | 5.023 | 5.055 | +0.748 | 2.6e-91 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -0.033 | -1.189 | -0.032 | -0.018 | 0.039 | -0.044 | -0.045 | 0.044 | -0.025 | -0.024 | +1.166 | 3.3e-62 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.031 | 2.073 | 2.033 | 2.034 | 2.035 | 2.009 | 2.005 | 1.992 | 2.031 | 2.030 | +0.082 | 2.7e-29 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.426 | 8.862 | 8.424 | 8.438 | 8.438 | 8.239 | 8.231 | 8.117 | 8.425 | 8.427 | +0.662 | 4.1e-68 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.880 | 2.916 | 2.880 | 2.881 | 2.880 | 2.839 | 2.837 | 2.804 | 2.882 | 2.878 | +0.106 | 5.4e-48 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.070 | 6.741 | 6.073 | 6.075 | 6.067 | 5.932 | 5.921 | 5.784 | 6.057 | 6.088 | +0.902 | 4e-109 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.554 | 0.641 | 0.554 | 0.555 | 0.553 | 0.542 | 0.540 | 0.527 | 0.553 | 0.554 | +0.077 | 2.3e-98 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 54.1% | 58.6% | 54.0% | 54.2% | 54.1% | 52.2% | 52.1% | 50.9% | 54.1% | 54.1% | +0.039 | 4.4e-28 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 3.766 | 5.499 | 3.768 | 3.756 | 3.694 | 3.668 | 3.659 | 3.467 | 3.742 | 3.776 | +0.229 | 0.19 | tie |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.603 | 0.999 | 0.604 | 0.605 | 0.605 | 0.584 | 0.581 | 0.557 | 0.601 | 0.612 | +0.003 | 0.69 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 31.2% | 46.8% | 31.2% | 31.2% | 31.2% | 29.9% | 29.8% | 27.5% | 30.7% | 31.9% | +0.024 | 0.12 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.014 | 0.021 | 0.014 | 0.014 | 0.014 | 0.013 | 0.013 | 0.013 | 0.014 | 0.014 | +0.001 | 0.18 | tie |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 8.3e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.179 | 10.453 | 10.185 | 10.197 | 10.152 | 9.727 | 9.700 | 9.259 | 10.208 | 10.146 | +3.005 | 6e-66 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.556 | 0.615 | 0.556 | 0.556 | 0.555 | 0.529 | 0.529 | 0.499 | 0.559 | 0.555 | +0.194 | 8.2e-78 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.070 | 6.741 | 6.073 | 6.075 | 6.067 | 5.932 | 5.921 | 5.784 | 6.057 | 6.088 | +0.902 | 4e-109 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.775 | 2.341 | 1.776 | 1.772 | 1.751 | 1.743 | 1.740 | 1.677 | 1.767 | 1.778 | -0.147 | 9.9e-34 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.556 | 0.615 | 0.556 | 0.556 | 0.555 | 0.529 | 0.529 | 0.499 | 0.559 | 0.555 | +0.194 | 8.2e-78 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.130 | 3.251 | 3.130 | 3.131 | 3.130 | 3.073 | 3.071 | 3.025 | 3.131 | 3.131 | +0.128 | 5.6e-52 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.348 | 4.197 | 4.348 | 4.348 | 4.348 | 4.358 | 4.359 | 4.374 | 4.350 | 4.344 | -0.003 | 6.8e-14 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.184 | 0.305 | 0.185 | 0.185 | 0.185 | 0.178 | 0.178 | 0.170 | 0.184 | 0.187 | +0.001 | 0.56 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.409 | 4.324 | 3.409 | 3.397 | 3.379 | 3.337 | 3.331 | 3.135 | 3.389 | 3.417 | -0.321 | 4.4e-36 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.173 | 3.533 | 3.174 | 3.174 | 3.172 | 3.037 | 3.035 | 2.945 | 3.139 | 3.196 | +0.870 | 3.5e-16 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 13.9% | 13.0% | 13.9% | 13.9% | 14.1% | 13.8% | 13.9% | 13.8% | 13.9% | 14.0% | +0.021 | 1.1e-27 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.794 | 1.849 | 1.794 | 1.793 | 1.795 | 1.784 | 1.784 | 1.779 | 1.784 | 1.813 | +0.402 | 1.7e-75 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.727 | 3.785 | 3.744 | 3.735 | 3.713 | 3.470 | 3.449 | 3.167 | 3.739 | 3.726 | +2.565 | 1.2e-91 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 148.858 | 165.317 | 148.934 | 148.980 | 148.796 | 145.472 | 145.216 | 141.861 | 148.548 | 149.303 | +22.133 | 4.5e-109 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.438 | 10.756 | 11.435 | 11.433 | 11.440 | 11.517 | 11.524 | 11.607 | 11.447 | 11.427 | -0.331 | 4e-69 | worse |
| decision time ms | 0.017 | 0.022 | 0.023 | 0.017 | 0.019 | 0.022 | 1.906 | 0.463 | 0.461 | 21.269 | 21.664 | 21.243 | 21.269 | 21.253 | 21.290 | 21.297 | 21.336 | 21.271 | 21.230 | +19.363 | 5.6e-144 | worse |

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
| o3_t2 | 4.715 / 0.288 / 3.25 | 0.868 / 0.246 / 1.45 | 5.048 / 0.244 / 5.27 | 4.035 / 0.339 / 4.10 |
| ow02 | 4.723 / 0.288 / 3.23 | 0.868 / 0.246 / 1.45 | 5.044 / 0.244 / 5.27 | 4.043 / 0.339 / 4.08 |
| ow05 | 4.726 / 0.288 / 3.23 | 0.868 / 0.246 / 1.45 | 5.045 / 0.244 / 5.27 | 4.030 / 0.339 / 4.10 |
| ow1 | 4.727 / 0.288 / 3.23 | 0.878 / 0.246 / 1.41 | 5.048 / 0.244 / 5.27 | 4.060 / 0.339 / 4.00 |
| or2 | 4.613 / 0.274 / 3.25 | 0.830 / 0.238 / 1.42 | 4.945 / 0.244 / 5.27 | 3.950 / 0.324 / 3.96 |
| or2_ow05 | 4.627 / 0.274 / 3.23 | 0.825 / 0.238 / 1.42 | 4.942 / 0.244 / 5.27 | 3.938 / 0.322 / 3.95 |
| or3_ow05 | 4.543 / 0.260 / 3.19 | 0.802 / 0.238 / 1.42 | 5.012 / 0.244 / 4.76 | 3.877 / 0.290 / 3.74 |
| ow05_ff14 | 4.687 / 0.288 / 3.23 | 0.856 / 0.246 / 1.45 | 5.094 / 0.244 / 5.08 | 4.018 / 0.332 / 4.09 |
| ow05_ff12 | 4.748 / 0.288 / 3.23 | 0.877 / 0.246 / 1.45 | 5.057 / 0.244 / 5.27 | 4.047 / 0.349 / 4.11 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| o3_t2 | 3.742 | 12.061 | 4.803 | 1.216 | 22/24 | 3 | 25 | 5 |
| ow02 | 3.747 | 12.061 | 4.808 | 1.222 | 22/24 | 3 | 25 | 5 |
| ow05 | 3.739 | 12.061 | 4.802 | 1.210 | 22/24 | 3 | 25 | 5 |
| ow1 | 3.760 | 12.061 | 4.806 | 1.261 | 22/24 | 4 | 25 | 4 |
| or2 | 3.659 | 12.061 | 4.692 | 1.168 | 20/24 | 7 | 24 | 4 |
| or2_ow05 | 3.652 | 12.061 | 4.681 | 1.166 | 20/24 | 7 | 24 | 4 |
| or3_ow05 | 3.608 | 12.005 | 4.654 | 1.098 | 20/24 | 10 | 23 | 4 |
| ow05_ff14 | 3.731 | 12.047 | 4.792 | 1.207 | 22/24 | 3 | 25 | 5 |
| ow05_ff12 | 3.755 | 12.121 | 4.823 | 1.213 | 22/24 | 2 | 26 | 4 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | o3_t2 | ow02 | ow05 | ow1 | or2 | or2_ow05 | or3_ow05 | ow05_ff14 | ow05_ff12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 3.768 | 3.756 | 3.766 | 3.694 | 3.668 | 3.659 | 3.467 | 3.742 | 3.776 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.604 | 0.605 | 0.603 | 0.605 | 0.584 | 0.581 | 0.557 | 0.601 | 0.612 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.312 | 0.312 | 0.312 | 0.312 | 0.299 | 0.298 | 0.275 | 0.307 | 0.319 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 3.409 | 3.397 | 3.409 | 3.379 | 3.337 | 3.331 | 3.135 | 3.389 | 3.417 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.185 | 10.197 | 10.179 | 10.152 | 9.727 | 9.700 | 9.259 | 10.208 | 10.146 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.556 | 0.556 | 0.556 | 0.555 | 0.529 | 0.529 | 0.499 | 0.559 | 0.555 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.744 | 3.735 | 3.727 | 3.713 | 3.470 | 3.449 | 3.167 | 3.739 | 3.726 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.073 | 6.075 | 6.070 | 6.067 | 5.932 | 5.921 | 5.784 | 6.057 | 6.088 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.880 | 2.881 | 2.880 | 2.880 | 2.839 | 2.837 | 2.804 | 2.882 | 2.878 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.032 | -0.018 | -0.033 | 0.039 | -0.044 | -0.045 | 0.044 | -0.025 | -0.024 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.033 | 2.034 | 2.031 | 2.035 | 2.009 | 2.005 | 1.992 | 2.031 | 2.030 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.186 | 3.191 | 3.182 | 3.205 | 3.130 | 3.123 | 3.109 | 3.171 | 3.200 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 2.075 | 2.079 | 2.069 | 2.094 | 2.071 | 2.064 | 2.110 | 2.053 | 2.089 |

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

### all / o3_t2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.439 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs bola: +0.032 (p 0.02)
* secondary, significantly worse: sessions with a stall vs festive: +0.086 (p 2.7e-08)
* secondary, significantly worse: longest stall s vs bola: +0.304 (p 0.00041)
* secondary, significantly worse: longest stall s vs festive: +0.473 (p 0.00048)
* secondary, significantly worse: switches vs dashjs_throughput: +3.320 (p 2.4e-84)
* secondary, significantly worse: switches vs hlsjs: +7.935 (p 2.1e-131)
* secondary, significantly worse: switches vs festive: +6.760 (p 1.1e-135)
* secondary, significantly worse: switches vs robustmpc: +3.011 (p 1.6e-65)
* secondary, significantly worse: switches vs pensieve_v12: +1.654 (p 6.1e-26)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.396 (p 1e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.182 (p 6.4e-77)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.418 (p 4.2e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.506 (p 1.4e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.193 (p 1.6e-77)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.175 (p 2.8e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.161 (p 4.3e-48)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.183 (p 3.2e-73)
* secondary, significantly worse: oscillations vs hlsjs: +3.633 (p 3.4e-121)
* secondary, significantly worse: oscillations vs festive: +3.544 (p 6.7e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.582 (p 5.7e-92)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.469 (p 3e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.217 (p 0.00075)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.228 (p 2.9e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.688 (p 7.5e-45)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.031 (p 0.00024)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.065 (p 0.44)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.232 (p 0.16)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.005 (p 0.67)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.11)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.017 (p 0.12)

### all / ow02: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.407 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs bola: +0.032 (p 0.02)
* secondary, significantly worse: sessions with a stall vs festive: +0.086 (p 2.7e-08)
* secondary, significantly worse: longest stall s vs bola: +0.292 (p 0.00059)
* secondary, significantly worse: longest stall s vs festive: +0.461 (p 0.00088)
* secondary, significantly worse: switches vs dashjs_throughput: +3.331 (p 4.1e-85)
* secondary, significantly worse: switches vs hlsjs: +7.947 (p 2.3e-131)
* secondary, significantly worse: switches vs festive: +6.771 (p 1.2e-135)
* secondary, significantly worse: switches vs robustmpc: +3.023 (p 1.5e-65)
* secondary, significantly worse: switches vs pensieve_v12: +1.666 (p 4e-26)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.407 (p 5.8e-20)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.183 (p 7.7e-77)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.418 (p 4.4e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.506 (p 7.4e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.194 (p 7.6e-78)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.176 (p 8.5e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.161 (p 3.3e-48)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.174 (p 1e-72)
* secondary, significantly worse: oscillations vs hlsjs: +3.623 (p 1.4e-120)
* secondary, significantly worse: oscillations vs festive: +3.535 (p 2.4e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.573 (p 1.5e-91)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.460 (p 4.4e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.208 (p 0.001)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.226 (p 2.9e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.687 (p 7.4e-45)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.030 (p 0.00041)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.053 (p 0.52)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.220 (p 0.19)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.006 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.11)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.015 (p 0.17)

### all / ow05: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs bola: +0.032 (p 0.02)
* secondary, significantly worse: sessions with a stall vs festive: +0.086 (p 2.7e-08)
* secondary, significantly worse: longest stall s vs bola: +0.304 (p 0.00045)
* secondary, significantly worse: longest stall s vs festive: +0.473 (p 0.00051)
* secondary, significantly worse: switches vs dashjs_throughput: +3.313 (p 1e-84)
* secondary, significantly worse: switches vs hlsjs: +7.928 (p 2.4e-131)
* secondary, significantly worse: switches vs festive: +6.753 (p 1.5e-135)
* secondary, significantly worse: switches vs robustmpc: +3.005 (p 7.6e-66)
* secondary, significantly worse: switches vs pensieve_v12: +1.647 (p 1.1e-25)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.389 (p 2.2e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.183 (p 2.4e-77)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.418 (p 5.8e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.507 (p 8.2e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.194 (p 9e-78)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.176 (p 9.4e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.162 (p 2.6e-48)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.166 (p 7.1e-73)
* secondary, significantly worse: oscillations vs hlsjs: +3.615 (p 2e-120)
* secondary, significantly worse: oscillations vs festive: +3.527 (p 3.4e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.565 (p 1e-91)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.452 (p 5.2e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.200 (p 0.0015)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.231 (p 2e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.691 (p 6.9e-45)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.030 (p 0.00029)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.062 (p 0.47)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.229 (p 0.19)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.003 (p 0.71)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.11)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.016 (p 0.13)

### all / ow1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.004
* scenario norway_3g:train: -1.404 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs bola: +0.032 (p 0.02)
* secondary, significantly worse: sessions with a stall vs festive: +0.086 (p 2.7e-08)
* secondary, significantly worse: longest stall s vs bola: +0.274 (p 0.00098)
* secondary, significantly worse: longest stall s vs festive: +0.443 (p 0.00098)
* secondary, significantly worse: switches vs dashjs_throughput: +3.287 (p 5.4e-84)
* secondary, significantly worse: switches vs hlsjs: +7.902 (p 4.5e-131)
* secondary, significantly worse: switches vs festive: +6.727 (p 1.6e-135)
* secondary, significantly worse: switches vs robustmpc: +2.978 (p 8.3e-65)
* secondary, significantly worse: switches vs pensieve_v12: +1.621 (p 4.4e-25)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.363 (p 7.3e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.182 (p 1.2e-76)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.417 (p 4.3e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.506 (p 1.6e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.193 (p 5.2e-77)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.175 (p 1.8e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.161 (p 8.7e-48)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.152 (p 5.5e-72)
* secondary, significantly worse: oscillations vs hlsjs: +3.602 (p 2.9e-120)
* secondary, significantly worse: oscillations vs festive: +3.513 (p 9.3e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.552 (p 2.4e-91)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.438 (p 8.4e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.187 (p 0.0019)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.234 (p 1.6e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.694 (p 6.9e-45)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.031 (p 0.00046)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.157 (p 0.25)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.006 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.11)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.016 (p 0.17)

### all / or2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.111
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.196
* scenario norway_3g:train: -1.439 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.089 vs best competitor 11.464
* scenario belgium_4g:train: 6.833 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.461 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.074 (p 1.9e-06)
* secondary, significantly worse: longest stall s vs bola: +0.232 (p 0.015)
* secondary, significantly worse: longest stall s vs festive: +0.401 (p 0.0069)
* secondary, significantly worse: switches vs dashjs_throughput: +2.861 (p 5.5e-72)
* secondary, significantly worse: switches vs hlsjs: +7.477 (p 3e-132)
* secondary, significantly worse: switches vs festive: +6.301 (p 4.1e-136)
* secondary, significantly worse: switches vs robustmpc: +2.553 (p 2.5e-52)
* secondary, significantly worse: switches vs pensieve_v12: +1.196 (p 8e-16)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.937 (p 2.1e-10)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.156 (p 2.1e-66)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.391 (p 1.6e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.480 (p 1.5e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.167 (p 1.1e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.149 (p 1.2e-52)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.135 (p 1.4e-39)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.909 (p 9.5e-64)
* secondary, significantly worse: oscillations vs hlsjs: +3.358 (p 8.9e-122)
* secondary, significantly worse: oscillations vs festive: +3.270 (p 4.3e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.308 (p 2.5e-86)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.195 (p 0.0049)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.369 (p 5e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.830 (p 2.5e-56)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.072 (p 3.7e-12)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.058 (p 5.8e-07)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.131 (p 0.82)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.019 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.011 (p 0.47)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.002 (p 0.64)

### all / or2_ow05: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.111
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.196
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.013 vs best competitor 11.464
* scenario belgium_4g:train: 6.840 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.432 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.073 (p 2.9e-06)
* secondary, significantly worse: longest stall s vs bola: +0.226 (p 0.021)
* secondary, significantly worse: longest stall s vs festive: +0.395 (p 0.0099)
* secondary, significantly worse: switches vs dashjs_throughput: +2.834 (p 5.6e-71)
* secondary, significantly worse: switches vs hlsjs: +7.449 (p 3.4e-132)
* secondary, significantly worse: switches vs festive: +6.274 (p 2.8e-136)
* secondary, significantly worse: switches vs robustmpc: +2.526 (p 6.8e-52)
* secondary, significantly worse: switches vs pensieve_v12: +1.168 (p 3.4e-15)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.910 (p 6.5e-10)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.156 (p 4.2e-66)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.391 (p 2.4e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.480 (p 9.4e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.167 (p 1.5e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.149 (p 2.1e-52)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.134 (p 2.7e-39)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.889 (p 1.5e-62)
* secondary, significantly worse: oscillations vs hlsjs: +3.338 (p 1.7e-120)
* secondary, significantly worse: oscillations vs festive: +3.249 (p 6.7e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.288 (p 5.8e-86)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.174 (p 0.0076)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.380 (p 3.1e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.840 (p 1e-56)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.073 (p 3.5e-12)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.059 (p 6.4e-07)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.122 (p 0.87)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.018 (p 0.19)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.010 (p 0.53)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.013 (p 0.77)

### all / or3_ow05: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.116
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.025
* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.007
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.012
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario norway_3g:train: -1.421 vs best competitor -1.244
* scenario belgium_4g:bicycle: 10.891 vs best competitor 11.464
* scenario belgium_4g:train: 6.866 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.452 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.050 (p 0.00093)
* secondary, significantly worse: switches vs dashjs_throughput: +2.394 (p 3e-57)
* secondary, significantly worse: switches vs hlsjs: +7.009 (p 1.4e-132)
* secondary, significantly worse: switches vs festive: +5.834 (p 7.5e-136)
* secondary, significantly worse: switches vs robustmpc: +2.085 (p 4.8e-40)
* secondary, significantly worse: switches vs pensieve_v12: +0.728 (p 1.1e-07)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.470 (p 0.00015)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.126 (p 1.2e-51)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.361 (p 5.1e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.450 (p 1e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.137 (p 6e-60)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.119 (p 6.7e-42)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.104 (p 2e-29)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.606 (p 6.3e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.056 (p 9.7e-118)
* secondary, significantly worse: oscillations vs festive: +2.967 (p 5.5e-117)
* secondary, significantly worse: oscillations vs robustmpc: +2.006 (p 1.1e-74)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.516 (p 1.5e-36)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.150 (p 2.3e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.977 (p 1.8e-67)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.125 (p 8.3e-05)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.107 (p 2.4e-21)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.093 (p 1.2e-14)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.030 (p 0.51)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.199 (p 0.22)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.032 (p 0.14)
* secondary, worse mean (n.s.): log QoE vs bola: -0.008 (p 1)

### all / ow05_ff14: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:train: 7.162 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs bola: +0.027 (p 0.043)
* secondary, significantly worse: sessions with a stall vs festive: +0.082 (p 1e-07)
* secondary, significantly worse: longest stall s vs bola: +0.283 (p 0.0009)
* secondary, significantly worse: longest stall s vs festive: +0.452 (p 0.00095)
* secondary, significantly worse: switches vs dashjs_throughput: +3.342 (p 1.7e-86)
* secondary, significantly worse: switches vs hlsjs: +7.958 (p 2.3e-131)
* secondary, significantly worse: switches vs festive: +6.783 (p 1.2e-135)
* secondary, significantly worse: switches vs robustmpc: +3.034 (p 1.3e-67)
* secondary, significantly worse: switches vs pensieve_v12: +1.677 (p 2e-26)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.419 (p 4.8e-20)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.186 (p 6.4e-81)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.421 (p 1.2e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.510 (p 8.3e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.197 (p 1.1e-80)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.179 (p 9.7e-65)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.165 (p 8e-49)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.179 (p 8.6e-74)
* secondary, significantly worse: oscillations vs hlsjs: +3.628 (p 4.4e-121)
* secondary, significantly worse: oscillations vs festive: +3.539 (p 1.1e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.578 (p 2.2e-92)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.464 (p 2.4e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.213 (p 0.001)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.244 (p 1.1e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.704 (p 1.2e-46)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.029 (p 0.00046)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.039 (p 0.64)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.206 (p 0.32)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.001 (p 0.81)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.019 (p 0.2)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.014 (p 0.18)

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

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| o3_t2 | 4.035 | 11.101 | 5.440 | 1.391 | 10/10 | 2 | 30 | 2 |
| ow02 | 4.043 | 11.101 | 5.450 | 1.396 | 10/10 | 2 | 30 | 2 |
| ow05 | 4.030 | 11.101 | 5.439 | 1.379 | 10/10 | 2 | 30 | 2 |
| ow1 | 4.060 | 11.101 | 5.441 | 1.449 | 10/10 | 2 | 29 | 3 |
| or2 | 3.950 | 11.101 | 5.313 | 1.350 | 9/10 | 4 | 27 | 5 |
| or2_ow05 | 3.938 | 11.101 | 5.299 | 1.342 | 9/10 | 4 | 28 | 5 |
| or3_ow05 | 3.877 | 11.021 | 5.246 | 1.272 | 9/10 | 4 | 24 | 7 |
| ow05_ff14 | 4.018 | 11.080 | 5.423 | 1.374 | 10/10 | 2 | 29 | 3 |
| ow05_ff12 | 4.047 | 11.177 | 5.464 | 1.379 | 10/10 | 1 | 31 | 2 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | o3_t2 | ow02 | ow05 | ow1 | or2 | or2_ow05 | or3_ow05 | ow05_ff14 | ow05_ff12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 4.099 | 4.084 | 4.098 | 3.998 | 3.956 | 3.945 | 3.742 | 4.091 | 4.113 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.615 | 0.619 | 0.615 | 0.620 | 0.588 | 0.586 | 0.544 | 0.608 | 0.627 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.339 | 0.339 | 0.339 | 0.339 | 0.324 | 0.322 | 0.290 | 0.332 | 0.349 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 3.381 | 3.364 | 3.381 | 3.339 | 3.279 | 3.270 | 3.114 | 3.374 | 3.393 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 10.700 | 10.727 | 10.724 | 10.697 | 10.025 | 10.019 | 9.451 | 10.751 | 10.698 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.658 | 0.659 | 0.659 | 0.658 | 0.619 | 0.618 | 0.579 | 0.662 | 0.659 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 3.766 | 3.763 | 3.761 | 3.747 | 3.386 | 3.371 | 3.012 | 3.769 | 3.771 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 6.528 | 6.532 | 6.524 | 6.520 | 6.356 | 6.341 | 6.175 | 6.512 | 6.545 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 3.000 | 3.002 | 3.000 | 2.999 | 2.947 | 2.944 | 2.906 | 3.003 | 2.996 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | 0.137 | 0.155 | 0.132 | 0.232 | 0.151 | 0.147 | 0.227 | 0.126 | 0.139 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.249 | 2.251 | 2.246 | 2.252 | 2.219 | 2.214 | 2.197 | 2.246 | 2.245 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.377 | 3.384 | 3.371 | 3.402 | 3.331 | 3.320 | 3.298 | 3.356 | 3.389 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 2.060 | 2.066 | 2.053 | 2.086 | 2.092 | 2.084 | 2.139 | 2.033 | 2.072 |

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

### irish4g / o3_t2: failed checks

* mean easy vs bba0: tie (+0.473, p 0.055)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* secondary, significantly worse: rebuffer s vs bola: +0.207 (p 0.023)
* secondary, significantly worse: rebuffer s vs festive: +0.109 (p 0.047)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.286 (p 0.022)
* secondary, significantly worse: sessions with a stall vs bola: +0.069 (p 4.5e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.144 (p 3.7e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.056 (p 0.0022)
* secondary, significantly worse: longest stall s vs bola: +0.452 (p 6.3e-05)
* secondary, significantly worse: longest stall s vs festive: +0.608 (p 8e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.185 (p 4.6e-55)
* secondary, significantly worse: switches vs hlsjs: +8.422 (p 4.4e-90)
* secondary, significantly worse: switches vs festive: +7.295 (p 3.1e-93)
* secondary, significantly worse: switches vs robustmpc: +3.037 (p 6.7e-45)
* secondary, significantly worse: switches vs pensieve_v12: +1.934 (p 3.7e-23)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.329 (p 6.8e-34)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.213 (p 2.5e-51)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.506 (p 2.8e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.604 (p 1.5e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.228 (p 2.3e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.231 (p 7.7e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.245 (p 7.6e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.063 (p 1e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.647 (p 6.1e-84)
* secondary, significantly worse: oscillations vs festive: +3.576 (p 5.8e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.580 (p 3.7e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.700 (p 1.3e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.785 (p 1.8e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.299 (p 9.8e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.821 (p 3.8e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.051 (p 6.3e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.040 (p 0.00011)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.049 (p 0.081)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.46)

### irish4g / ow02: failed checks

* mean easy vs bba0: tie (+0.473, p 0.055)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* secondary, significantly worse: rebuffer s vs bola: +0.192 (p 0.028)
* secondary, significantly worse: rebuffer s vs festive: +0.094 (p 0.047)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.272 (p 0.023)
* secondary, significantly worse: sessions with a stall vs bola: +0.069 (p 4.5e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.144 (p 3.7e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.056 (p 0.0022)
* secondary, significantly worse: longest stall s vs bola: +0.435 (p 8.6e-05)
* secondary, significantly worse: longest stall s vs festive: +0.590 (p 1.8e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.212 (p 3.5e-56)
* secondary, significantly worse: switches vs hlsjs: +8.449 (p 3.1e-90)
* secondary, significantly worse: switches vs festive: +7.322 (p 2.5e-93)
* secondary, significantly worse: switches vs robustmpc: +3.064 (p 2.3e-45)
* secondary, significantly worse: switches vs pensieve_v12: +1.961 (p 8.5e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.356 (p 1.2e-34)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.213 (p 1.4e-51)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.507 (p 3e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.604 (p 1.2e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.228 (p 9.5e-59)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.232 (p 2.5e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.246 (p 3.6e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.059 (p 1.4e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.644 (p 1.3e-83)
* secondary, significantly worse: oscillations vs festive: +3.573 (p 1.2e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.576 (p 3.2e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.697 (p 1.4e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.781 (p 2.4e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.296 (p 1.1e-17)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.817 (p 3.7e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.050 (p 1.5e-06)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.038 (p 0.00023)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.053 (p 0.063)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.46)

### irish4g / ow05: failed checks

* mean easy vs bba0: tie (+0.473, p 0.055)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* secondary, significantly worse: rebuffer s vs bola: +0.206 (p 0.023)
* secondary, significantly worse: rebuffer s vs festive: +0.109 (p 0.047)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.286 (p 0.023)
* secondary, significantly worse: sessions with a stall vs bola: +0.069 (p 4.5e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.144 (p 3.7e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.056 (p 0.0022)
* secondary, significantly worse: longest stall s vs bola: +0.452 (p 6.3e-05)
* secondary, significantly worse: longest stall s vs festive: +0.608 (p 8e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.208 (p 4.6e-56)
* secondary, significantly worse: switches vs hlsjs: +8.446 (p 3.3e-90)
* secondary, significantly worse: switches vs festive: +7.319 (p 3.2e-93)
* secondary, significantly worse: switches vs robustmpc: +3.061 (p 1e-45)
* secondary, significantly worse: switches vs pensieve_v12: +1.958 (p 1.2e-23)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.353 (p 2.2e-34)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.214 (p 1.5e-51)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.507 (p 3.3e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.604 (p 1.1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.228 (p 7.7e-59)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.232 (p 2.4e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.246 (p 2.3e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.058 (p 1e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.642 (p 1.9e-83)
* secondary, significantly worse: oscillations vs festive: +3.571 (p 1.8e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.575 (p 2.3e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.695 (p 1.3e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.780 (p 3.3e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.304 (p 9.2e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.825 (p 3.5e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.051 (p 9e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.040 (p 0.00013)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.049 (p 0.081)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.46)

### irish4g / ow1: failed checks

* mean easy vs bba0: tie (+0.473, p 0.055)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* secondary, significantly worse: rebuffer s vs bola: +0.106 (p 0.036)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.186 (p 0.03)
* secondary, significantly worse: sessions with a stall vs bola: +0.069 (p 4.5e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.144 (p 3.7e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.056 (p 0.0022)
* secondary, significantly worse: longest stall s vs bola: +0.409 (p 0.00017)
* secondary, significantly worse: longest stall s vs festive: +0.565 (p 1.9e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.181 (p 1.7e-55)
* secondary, significantly worse: switches vs hlsjs: +8.419 (p 4.5e-90)
* secondary, significantly worse: switches vs festive: +7.292 (p 3.6e-93)
* secondary, significantly worse: switches vs robustmpc: +3.034 (p 7.6e-45)
* secondary, significantly worse: switches vs pensieve_v12: +1.931 (p 4.4e-23)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.325 (p 1.1e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.213 (p 3e-51)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.506 (p 2.9e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.603 (p 1.6e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.227 (p 4.4e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.231 (p 6.4e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.245 (p 5.9e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.044 (p 5.4e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.629 (p 3e-83)
* secondary, significantly worse: oscillations vs festive: +3.558 (p 3.6e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.561 (p 4.8e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.681 (p 2.9e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.766 (p 4.3e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.308 (p 8.9e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.829 (p 3.6e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.052 (p 1.5e-06)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.041 (p 0.00022)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.009 (p 0.053)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.054 (p 0.055)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.46)

### irish4g / or2: failed checks

* mean easy vs bba0: tie (+0.473, p 0.055)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.196
* scenario ireland_4g:bus_A: 2.461 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.054 (p 0.0012)
* secondary, significantly worse: sessions with a stall vs festive: +0.129 (p 9.6e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.041 (p 0.026)
* secondary, significantly worse: longest stall s vs bola: +0.350 (p 0.0046)
* secondary, significantly worse: longest stall s vs festive: +0.505 (p 0.00028)
* secondary, significantly worse: switches vs dashjs_throughput: +2.510 (p 4.4e-42)
* secondary, significantly worse: switches vs hlsjs: +7.747 (p 3.1e-90)
* secondary, significantly worse: switches vs festive: +6.620 (p 1.3e-92)
* secondary, significantly worse: switches vs robustmpc: +2.363 (p 6.9e-31)
* secondary, significantly worse: switches vs pensieve_v12: +1.259 (p 3.3e-12)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.654 (p 6.9e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.174 (p 2.8e-41)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.467 (p 2.3e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.564 (p 1.7e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.188 (p 2.2e-48)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.192 (p 3.2e-42)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.206 (p 6.8e-46)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.683 (p 1.3e-37)
* secondary, significantly worse: oscillations vs hlsjs: +3.268 (p 1.3e-83)
* secondary, significantly worse: oscillations vs festive: +3.197 (p 2.5e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.200 (p 3.5e-57)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.320 (p 0.00039)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.405 (p 0.00011)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.471 (p 1.6e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.992 (p 5.8e-40)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.104 (p 7.6e-17)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.093 (p 5.3e-13)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.063 (p 0.31)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.143 (p 0.31)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.022 (p 0.52)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.052 (p 0.55)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.029 (p 0.42)

### irish4g / or2_ow05: failed checks

* mean easy vs bba0: tie (+0.473, p 0.055)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.196
* scenario ireland_4g:bus_A: 2.432 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.053 (p 0.0017)
* secondary, significantly worse: sessions with a stall vs festive: +0.127 (p 2e-10)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.039 (p 0.034)
* secondary, significantly worse: longest stall s vs bola: +0.341 (p 0.0064)
* secondary, significantly worse: longest stall s vs festive: +0.496 (p 0.00047)
* secondary, significantly worse: switches vs dashjs_throughput: +2.503 (p 1.1e-41)
* secondary, significantly worse: switches vs hlsjs: +7.741 (p 2.6e-90)
* secondary, significantly worse: switches vs festive: +6.614 (p 6.2e-93)
* secondary, significantly worse: switches vs robustmpc: +2.356 (p 7.1e-31)
* secondary, significantly worse: switches vs pensieve_v12: +1.253 (p 5e-12)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.647 (p 9.8e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.173 (p 7.7e-41)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.466 (p 2.6e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.563 (p 1.3e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.188 (p 1.9e-48)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.191 (p 5.8e-42)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.205 (p 8.8e-46)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.668 (p 1.1e-36)
* secondary, significantly worse: oscillations vs hlsjs: +3.253 (p 1.2e-82)
* secondary, significantly worse: oscillations vs festive: +3.181 (p 2.3e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.185 (p 3.5e-57)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.305 (p 0.00056)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.390 (p 0.00021)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.487 (p 1.3e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.008 (p 2.7e-40)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.002 (p 0.0016)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.107 (p 6.8e-17)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.096 (p 6.2e-13)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.053 (p 0.38)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.133 (p 0.31)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.020 (p 0.57)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_dynamic: -0.067 (p 0.45)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.032 (p 0.43)

### irish4g / or3_ow05: failed checks

* mean easy vs bba0: tie (+0.393, p 0.13)
* per-session easy vs bba0: won 18/26, median +0.265, p 0.14
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario ireland_4g:bus_A: 2.452 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.095 (p 8.1e-07)
* secondary, significantly worse: longest stall s vs festive: +0.340 (p 0.013)
* secondary, significantly worse: switches vs dashjs_throughput: +1.936 (p 4e-30)
* secondary, significantly worse: switches vs hlsjs: +7.173 (p 1.2e-90)
* secondary, significantly worse: switches vs festive: +6.046 (p 1.6e-92)
* secondary, significantly worse: switches vs robustmpc: +1.788 (p 9.8e-21)
* secondary, significantly worse: switches vs pensieve_v12: +0.685 (p 4e-05)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.080 (p 3.4e-10)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 2.4e-30)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.427 (p 1.2e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.525 (p 1.3e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.149 (p 5.8e-40)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.152 (p 6.9e-33)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.167 (p 7.6e-36)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.308 (p 6.3e-26)
* secondary, significantly worse: oscillations vs hlsjs: +2.893 (p 5.4e-80)
* secondary, significantly worse: oscillations vs festive: +2.822 (p 1.5e-79)
* secondary, significantly worse: oscillations vs robustmpc: +1.825 (p 1.2e-46)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.653 (p 2.9e-34)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.234 (p 1.1e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.174 (p 1e-47)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.145 (p 1.5e-25)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.070 (p 0.041)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.134 (p 4.7e-21)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.020 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.007 (p 0.75)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.184 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs pensieve_ctrl13: +0.031 (p 0.52)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.168 (p 0.2)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.014 (p 0.97)
* secondary, worse mean (n.s.): log QoE vs bola: -0.016 (p 0.91)

### irish4g / ow05_ff14: failed checks

* mean easy vs bba0: tie (+0.452, p 0.053)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.067
* secondary, significantly worse: rebuffer s vs bola: +0.199 (p 0.031)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.278 (p 0.032)
* secondary, significantly worse: sessions with a stall vs bola: +0.063 (p 0.00017)
* secondary, significantly worse: sessions with a stall vs festive: +0.137 (p 2.1e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.049 (p 0.0072)
* secondary, significantly worse: longest stall s vs bola: +0.444 (p 0.00011)
* secondary, significantly worse: longest stall s vs festive: +0.600 (p 1.4e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.236 (p 2.4e-57)
* secondary, significantly worse: switches vs hlsjs: +8.473 (p 4.8e-90)
* secondary, significantly worse: switches vs festive: +7.346 (p 2.8e-93)
* secondary, significantly worse: switches vs robustmpc: +3.088 (p 2.7e-47)
* secondary, significantly worse: switches vs pensieve_v12: +1.985 (p 3.1e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.380 (p 5.4e-35)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.216 (p 3.7e-54)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.510 (p 1.3e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.607 (p 1.1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.231 (p 7e-61)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.235 (p 3.1e-54)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.249 (p 9.1e-57)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.066 (p 1.5e-47)
* secondary, significantly worse: oscillations vs hlsjs: +3.651 (p 5.2e-84)
* secondary, significantly worse: oscillations vs festive: +3.580 (p 6.1e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.583 (p 5.2e-64)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.703 (p 4.8e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.788 (p 2.3e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.315 (p 1.3e-19)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.837 (p 3.2e-33)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.048 (p 2e-06)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.037 (p 0.00032)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.101 (p 0.063)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.042 (p 0.14)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.007 (p 0.72)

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

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| o3_t2 | 3.142 | 14.330 | 3.685 | 0.769 | 12/14 | 5 | 16 | 8 |
| ow02 | 3.142 | 14.330 | 3.682 | 0.775 | 12/14 | 5 | 16 | 8 |
| ow05 | 3.143 | 14.330 | 3.683 | 0.777 | 12/14 | 5 | 16 | 8 |
| ow1 | 3.149 | 14.330 | 3.692 | 0.778 | 12/14 | 6 | 16 | 7 |
| or2 | 3.067 | 14.330 | 3.602 | 0.703 | 11/14 | 7 | 17 | 7 |
| or2_ow05 | 3.067 | 14.330 | 3.597 | 0.713 | 11/14 | 7 | 17 | 7 |
| or3_ow05 | 3.058 | 14.330 | 3.614 | 0.651 | 11/14 | 10 | 19 | 4 |
| ow05_ff14 | 3.143 | 14.330 | 3.683 | 0.777 | 12/14 | 5 | 17 | 6 |
| ow05_ff12 | 3.157 | 14.353 | 3.698 | 0.787 | 12/14 | 3 | 16 | 7 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | o3_t2 | ow02 | ow05 | ow1 | or2 | or2_ow05 | or3_ow05 | ow05_ff14 | ow05_ff12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 3.093 | 3.087 | 3.087 | 3.072 | 3.080 | 3.074 | 2.905 | 3.030 | 3.089 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.581 | 0.578 | 0.578 | 0.574 | 0.574 | 0.571 | 0.585 | 0.585 | 0.581 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.256 | 0.256 | 0.256 | 0.256 | 0.249 | 0.249 | 0.246 | 0.256 | 0.256 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.466 | 3.465 | 3.465 | 3.463 | 3.457 | 3.455 | 3.179 | 3.419 | 3.465 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.135 | 9.114 | 9.066 | 9.042 | 9.118 | 9.048 | 8.869 | 9.100 | 9.017 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.346 | 0.346 | 0.347 | 0.346 | 0.346 | 0.348 | 0.336 | 0.350 | 0.344 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.699 | 3.678 | 3.657 | 3.644 | 3.640 | 3.609 | 3.484 | 3.678 | 3.633 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.143 | 5.142 | 5.143 | 5.143 | 5.065 | 5.064 | 4.988 | 5.128 | 5.154 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.634 | 2.634 | 2.636 | 2.636 | 2.617 | 2.620 | 2.594 | 2.634 | 2.637 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.376 | -0.372 | -0.371 | -0.355 | -0.442 | -0.437 | -0.330 | -0.331 | -0.359 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.592 | 1.592 | 1.592 | 1.592 | 1.579 | 1.579 | 1.572 | 1.592 | 1.592 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.796 | 2.796 | 2.796 | 2.803 | 2.721 | 2.720 | 2.722 | 2.793 | 2.813 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.104 | 2.104 | 2.103 | 2.111 | 2.028 | 2.025 | 2.051 | 2.093 | 2.126 |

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

### v3pool / o3_t2: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.439 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.595 (p 1.7e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.014 (p 0.0032)
* secondary, significantly worse: switches vs hlsjs: +6.941 (p 7.4e-41)
* secondary, significantly worse: switches vs festive: +5.668 (p 1.1e-42)
* secondary, significantly worse: switches vs robustmpc: +2.958 (p 7.4e-22)
* secondary, significantly worse: switches vs pensieve_v12: +1.083 (p 8e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.120 (p 3.1e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.237 (p 7.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.307 (p 1.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.124 (p 2.1e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.061 (p 1.8e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.429 (p 8.8e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.602 (p 1.8e-38)
* secondary, significantly worse: oscillations vs festive: +3.478 (p 3.7e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.588 (p 5e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.419 (p 2.6e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.120 (p 0.36)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.003 (p 1)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.199 (p 0.72)
* secondary, worse mean (n.s.): switches vs bola: +0.100 (p 0.45)
* secondary, worse mean (n.s.): oscillations vs bola: +0.128 (p 0.28)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.315 (p 0.1)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.083 (p 0.099)

### v3pool / ow02: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.407 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.574 (p 4.6e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.993 (p 0.0038)
* secondary, significantly worse: switches vs hlsjs: +6.920 (p 1.1e-40)
* secondary, significantly worse: switches vs festive: +5.647 (p 2.1e-42)
* secondary, significantly worse: switches vs robustmpc: +2.938 (p 1.7e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.062 (p 0.00014)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.120 (p 5.4e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.237 (p 7.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.307 (p 2.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.124 (p 3.4e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.061 (p 2.9e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.408 (p 2.2e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.581 (p 3.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.457 (p 6e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.567 (p 1.3e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.420 (p 2.5e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.114 (p 0.3)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.001 (p 0.99)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.197 (p 0.7)
* secondary, worse mean (n.s.): switches vs bola: +0.080 (p 0.48)
* secondary, worse mean (n.s.): oscillations vs bola: +0.107 (p 0.3)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.294 (p 0.12)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.084 (p 0.091)

### v3pool / ow05: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.526 (p 8.5e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.945 (p 0.0052)
* secondary, significantly worse: switches vs hlsjs: +6.872 (p 1.1e-40)
* secondary, significantly worse: switches vs festive: +5.599 (p 2.3e-42)
* secondary, significantly worse: switches vs robustmpc: +2.889 (p 2e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.014 (p 0.00024)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.121 (p 1e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.238 (p 6.7e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.308 (p 2.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.124 (p 3.7e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.062 (p 3.6e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.388 (p 1.9e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.561 (p 3.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.436 (p 6e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.547 (p 1.4e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.418 (p 2.4e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.114 (p 0.3)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.001 (p 0.99)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.197 (p 0.7)
* secondary, worse mean (n.s.): switches vs bola: +0.031 (p 0.55)
* secondary, worse mean (n.s.): oscillations vs bola: +0.087 (p 0.33)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.273 (p 0.13)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.082 (p 0.071)

### v3pool / ow1: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.004
* scenario norway_3g:train: -1.404 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.502 (p 1.2e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.920 (p 0.0065)
* secondary, significantly worse: switches vs hlsjs: +6.848 (p 1.3e-40)
* secondary, significantly worse: switches vs festive: +5.574 (p 1.7e-42)
* secondary, significantly worse: switches vs robustmpc: +2.865 (p 3.1e-21)
* secondary, significantly worse: switches vs pensieve_v12: +0.990 (p 0.0003)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.120 (p 3.5e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.237 (p 7.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.307 (p 2e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.123 (p 3e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.061 (p 4.5e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.374 (p 2.9e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.547 (p 3.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.422 (p 8.3e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.533 (p 1.6e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.418 (p 2.4e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.099 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.195 (p 0.7)
* secondary, worse mean (n.s.): switches vs bola: +0.007 (p 0.59)
* secondary, worse mean (n.s.): oscillations vs bola: +0.073 (p 0.35)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.260 (p 0.14)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.083 (p 0.058)

### v3pool / or2: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.111
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.010
* scenario norway_3g:train: -1.439 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.089 vs best competitor 11.464
* scenario belgium_4g:train: 6.833 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.578 (p 2.2e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.997 (p 0.0054)
* secondary, significantly worse: switches vs hlsjs: +6.924 (p 8.5e-42)
* secondary, significantly worse: switches vs festive: +5.651 (p 1e-43)
* secondary, significantly worse: switches vs robustmpc: +2.941 (p 1.3e-22)
* secondary, significantly worse: switches vs pensieve_v12: +1.066 (p 6.7e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.121 (p 3.2e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.237 (p 2.1e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.307 (p 1.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.124 (p 1.6e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.061 (p 1.9e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.370 (p 2.2e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.543 (p 3e-39)
* secondary, significantly worse: oscillations vs festive: +3.419 (p 6.5e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.529 (p 3.9e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.161 (p 0.01)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.497 (p 2.2e-20)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.107 (p 0.28)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.010 (p 0.69)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.189 (p 0.64)
* secondary, worse mean (n.s.): switches vs bola: +0.083 (p 0.6)
* secondary, worse mean (n.s.): oscillations vs bola: +0.069 (p 0.4)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.256 (p 0.15)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.38)

### v3pool / or2_ow05: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.111
* scenario ireland_5g:driving per-session vs bba0: won 18/37, median -0.010
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.013 vs best competitor 11.464
* scenario belgium_4g:train: 6.840 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.509 (p 9.7e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.927 (p 0.0082)
* secondary, significantly worse: switches vs hlsjs: +6.855 (p 1.3e-41)
* secondary, significantly worse: switches vs festive: +5.581 (p 2e-43)
* secondary, significantly worse: switches vs robustmpc: +2.872 (p 3.1e-22)
* secondary, significantly worse: switches vs pensieve_v12: +0.997 (p 0.00017)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.122 (p 1.1e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.239 (p 2.1e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.309 (p 2.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.125 (p 2.9e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.062 (p 3.7e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.339 (p 3.1e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.512 (p 5.6e-39)
* secondary, significantly worse: oscillations vs festive: +3.388 (p 1.1e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.498 (p 9.7e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.161 (p 0.0071)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.497 (p 1.6e-20)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.101 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.010 (p 0.7)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.187 (p 0.63)
* secondary, worse mean (n.s.): switches vs bola: +0.014 (p 0.7)
* secondary, worse mean (n.s.): oscillations vs bola: +0.038 (p 0.43)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.225 (p 0.17)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.39)

### v3pool / or3_ow05: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs dashjs_throughput: won 20/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.116
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.025
* scenario norway_3g:metro per-session vs bola: won 7/14, median -0.007
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.012
* scenario norway_3g:train: -1.421 vs best competitor -1.244
* scenario belgium_4g:bicycle: 10.891 vs best competitor 11.464
* scenario belgium_4g:train: 6.866 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.329 (p 5.8e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.747 (p 0.024)
* secondary, significantly worse: switches vs hlsjs: +6.675 (p 7.6e-42)
* secondary, significantly worse: switches vs festive: +5.401 (p 2.3e-43)
* secondary, significantly worse: switches vs robustmpc: +2.692 (p 5e-21)
* secondary, significantly worse: switches vs pensieve_v12: +0.817 (p 0.00086)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.110 (p 1.3e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.227 (p 1.9e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.297 (p 2.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.113 (p 3.6e-25)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.050 (p 1.7e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.215 (p 1e-24)
* secondary, significantly worse: oscillations vs hlsjs: +3.388 (p 8.4e-39)
* secondary, significantly worse: oscillations vs festive: +3.263 (p 1.5e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.374 (p 9.9e-29)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.238 (p 1.6e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.574 (p 4.2e-24)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.019 (p 1.1e-12)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.035 (p 7.9e-11)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.007 (p 0.81)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.100 (p 0.31)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.029 (p 0.8)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.009 (p 0.22)

### v3pool / ow05_ff14: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.409 vs best competitor -1.244
* scenario belgium_4g:train: 7.162 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.561 (p 3.3e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.979 (p 0.004)
* secondary, significantly worse: switches vs hlsjs: +6.907 (p 8.9e-41)
* secondary, significantly worse: switches vs festive: +5.633 (p 2.2e-42)
* secondary, significantly worse: switches vs robustmpc: +2.924 (p 1.2e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.048 (p 0.00017)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.124 (p 5e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.241 (p 6.6e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.311 (p 2.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.128 (p 7.2e-23)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.065 (p 2.9e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.408 (p 1.5e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.581 (p 3.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.457 (p 6e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.567 (p 1.2e-29)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.098 (p 0.037)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.433 (p 4.2e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.057 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.151 (p 0.56)
* secondary, worse mean (n.s.): switches vs bola: +0.066 (p 0.49)
* secondary, worse mean (n.s.): oscillations vs bola: +0.107 (p 0.29)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.294 (p 0.11)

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
