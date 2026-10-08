# v4 development run v4_d16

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
| o3_z0_t2 | 12.049 | 4.781 | 1.213 | 3.727 |
| E | **12.546** | 4.905 | 1.122 | 3.785 |
| c_rb8 | 12.084 | 4.774 | 1.208 | 3.722 |
| o3 | 12.084 | 4.789 | **1.234** | 3.741 |
| o3_z0 | 12.070 | 4.784 | 1.226 | 3.735 |
| o3_t2 | 12.082 | 4.785 | 1.216 | 3.732 |
| o5_z0_t2 | 12.049 | 4.769 | 1.133 | 3.690 |
| bsf5 | 12.091 | 4.773 | 1.214 | 3.724 |
| o3_z0_t2_bsf5 | 12.049 | 4.779 | 1.218 | 3.728 |
| E_o3_z0_t2 | 12.492 | **4.956** | 1.233 | **3.855** |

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
| o3_z0_t2 | 14.427 | 14.214 | 11.595 | 11.887 | 0.327 | -1.388 | 5.951 | -1.969 | -5.859 | 0.632 | 11.691 | 12.842 | 7.438 | -0.898 | 14.761 | 9.450 | 7.040 | 8.894 | 4.243 | 2.869 | 2.033 | 1.126 | 3.296 | -5.059 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| c_rb8 | 14.427 | 14.214 | 11.595 | 11.912 | 0.326 | -1.504 | 6.086 | -1.940 | -5.850 | 0.632 | 11.691 | 12.842 | 7.438 | -0.913 | 14.761 | 9.522 | 7.040 | 8.974 | 4.203 | 2.874 | 2.042 | -0.227 | 3.417 | -4.942 |
| o3 | 14.427 | 14.214 | 11.595 | 11.906 | 0.327 | -1.478 | 6.057 | -1.954 | -5.857 | 0.632 | 11.691 | 12.842 | 7.438 | -0.907 | 14.761 | 9.522 | 7.040 | 8.959 | 4.240 | 2.871 | 2.042 | 0.157 | 3.437 | -4.929 |
| o3_z0 | 14.427 | 14.214 | 11.595 | 11.902 | 0.327 | -1.428 | 6.009 | -1.961 | -5.858 | 0.632 | 11.691 | 12.842 | 7.438 | -0.894 | 14.761 | 9.493 | 7.040 | 8.939 | 4.229 | 2.871 | 2.039 | 0.141 | 3.428 | -4.939 |
| o3_t2 | 14.427 | 14.214 | 11.595 | 11.886 | 0.327 | -1.439 | 5.984 | -1.962 | -5.858 | 0.632 | 11.691 | 12.842 | 7.438 | -0.909 | 14.761 | 9.518 | 7.040 | 8.915 | 4.248 | 2.869 | 2.033 | 1.109 | 3.301 | -5.053 |
| o5_z0_t2 | 14.427 | 14.214 | 11.595 | 11.812 | 0.309 | -1.432 | 5.677 | -1.855 | -5.890 | 0.632 | 11.026 | 12.842 | 7.438 | -0.877 | 14.761 | 9.450 | 7.040 | 8.891 | 4.232 | 2.510 | 2.032 | 1.087 | 3.269 | -5.245 |
| bsf5 | 14.427 | 14.214 | 11.595 | 11.925 | 0.331 | -1.504 | 6.088 | -1.937 | -5.850 | 0.632 | 11.691 | 12.842 | 7.438 | -0.913 | 14.761 | 9.535 | 7.061 | 8.974 | 4.197 | 2.874 | 2.057 | -0.227 | 3.416 | -4.917 |
| o3_z0_t2_bsf5 | 14.427 | 14.214 | 11.595 | 11.900 | 0.332 | -1.388 | 5.954 | -1.966 | -5.859 | 0.632 | 11.691 | 12.842 | 7.438 | -0.898 | 14.761 | 9.450 | 7.061 | 8.897 | 4.233 | 2.869 | 2.048 | 1.126 | 3.296 | -5.034 |
| E_o3_z0_t2 | 14.594 | 14.439 | 12.044 | 12.279 | 0.591 | -1.373 | 6.661 | -1.898 | -5.859 | 0.668 | 10.852 | 12.850 | 8.762 | -0.897 | 14.822 | 10.216 | 7.641 | 9.452 | 4.298 | 2.677 | 2.014 | 1.196 | 3.530 | -6.133 |

o3_z0_t2: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
c_rb8: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
o3: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
o3_z0: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
o3_t2: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
o5_z0_t2: above the best competitor in 19/24 scenarios (not in: norway_3g:train, norway_3g:metro, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A)
bsf5: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
o3_z0_t2_bsf5: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
E_o3_z0_t2: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_A)

## o3_z0_t2 minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.691 | [+1.520, +1.877] | 735/879 | 8.1e-65 | 4.3e-103 | BETTER |
| pooled | bola | +0.867 | [+0.747, +0.989] | 621/879 | 2.5e-40 | 4.6e-55 | BETTER |
| pooled | dashjs_dynamic | +2.171 | [+2.022, +2.330] | 804/879 | 5.2e-122 | 7.3e-126 | BETTER |
| pooled | bba0 | +9.223 | [+8.316, +10.163] | 722/879 | 1.6e-70 | 3.7e-95 | BETTER |
| pooled | hlsjs | +3.909 | [+3.402, +4.450] | 724/879 | 6.2e-43 | 2.5e-97 | BETTER |
| pooled | festive | +4.716 | [+4.354, +5.069] | 762/879 | 3.3e-109 | 9.9e-113 | BETTER |
| pooled | robustmpc | +0.844 | [+0.745, +0.940] | 723/879 | 9.4e-56 | 5.3e-81 | BETTER |
| pooled | pensieve_v12 | +1.679 | [+1.412, +1.969] | 675/879 | 1.4e-29 | 2.2e-55 | BETTER |
| pooled | pensieve_ctrl13 | +1.721 | [+1.444, +2.020] | 670/879 | 2e-29 | 5.9e-52 | BETTER |
| easy | dashjs_throughput | +1.125 | [+0.813, +1.428] | 31/37 | 1.5e-08 | 4.1e-08 | BETTER |
| easy | bola | +2.029 | [+1.612, +2.475] | 37/37 | 6.1e-11 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.510 | [+2.034, +2.990] | 36/37 | 3.7e-12 | 5.6e-11 | BETTER |
| easy | bba0 | +0.547 | [+0.194, +0.908] | 28/37 | 0.0053 | 0.0069 | BETTER |
| easy | hlsjs | +2.235 | [+1.416, +3.113] | 27/37 | 1.5e-05 | 3.7e-05 | BETTER |
| easy | festive | +11.811 | [+10.763, +12.797] | 37/37 | 3.1e-22 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.530 | [+1.223, +1.847] | 36/37 | 2.5e-11 | 9e-11 | BETTER |
| easy | pensieve_v12 | +1.584 | [+0.719, +2.590] | 32/37 | 0.0028 | 0.00016 | BETTER |
| easy | pensieve_ctrl13 | +1.437 | [+0.588, +2.389] | 31/37 | 0.004 | 0.0014 | BETTER |
| medium | dashjs_throughput | +1.692 | [+1.463, +1.963] | 426/507 | 1.9e-34 | 8e-59 | BETTER |
| medium | bola | +0.974 | [+0.829, +1.118] | 368/507 | 3e-33 | 9.5e-37 | BETTER |
| medium | dashjs_dynamic | +2.291 | [+2.100, +2.496] | 471/507 | 1.8e-78 | 2.5e-74 | BETTER |
| medium | bba0 | +9.565 | [+8.354, +10.829] | 414/507 | 1.2e-42 | 7.2e-55 | BETTER |
| medium | hlsjs | +3.960 | [+3.350, +4.624] | 413/507 | 1.7e-29 | 5.5e-55 | BETTER |
| medium | festive | +5.351 | [+4.879, +5.824] | 445/507 | 9e-76 | 1.1e-68 | BETTER |
| medium | robustmpc | +0.851 | [+0.723, +0.974] | 421/507 | 7.4e-34 | 1.2e-46 | BETTER |
| medium | pensieve_v12 | +1.792 | [+1.406, +2.222] | 373/507 | 1.8e-16 | 7.5e-27 | BETTER |
| medium | pensieve_ctrl13 | +1.801 | [+1.403, +2.238] | 370/507 | 5.4e-16 | 9.1e-24 | BETTER |
| hard | dashjs_throughput | +1.752 | [+1.488, +2.033] | 278/335 | 1.2e-29 | 2.9e-41 | BETTER |
| hard | bola | +0.576 | [+0.360, +0.791] | 216/335 | 2.6e-07 | 8.3e-13 | BETTER |
| hard | dashjs_dynamic | +1.951 | [+1.694, +2.214] | 297/335 | 6.6e-38 | 1.6e-47 | BETTER |
| hard | bba0 | +9.664 | [+8.201, +11.181] | 280/335 | 1.2e-29 | 7.7e-41 | BETTER |
| hard | hlsjs | +4.017 | [+3.125, +5.077] | 284/335 | 1.1e-14 | 7.7e-41 | BETTER |
| hard | festive | +2.972 | [+2.480, +3.468] | 280/335 | 1.3e-26 | 7.3e-39 | BETTER |
| hard | robustmpc | +0.756 | [+0.596, +0.917] | 266/335 | 1.1e-17 | 4.1e-30 | BETTER |
| hard | pensieve_v12 | +1.518 | [+1.157, +1.917] | 270/335 | 5e-14 | 5.6e-28 | BETTER |
| hard | pensieve_ctrl13 | +1.632 | [+1.247, +2.048] | 269/335 | 1.6e-14 | 1.1e-28 | BETTER |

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
| o3_z0_t2 | 3.727 | 2.447 | -1.801 | -10.226 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| c_rb8 | 3.722 | 2.480 | -1.692 | -10.688 |
| o3 | 3.741 | 2.470 | -1.712 | -10.512 |
| o3_z0 | 3.735 | 2.470 | -1.690 | -10.491 |
| o3_t2 | 3.732 | 2.455 | -1.801 | -10.247 |
| o5_z0_t2 | 3.690 | 2.305 | -1.791 | -10.087 |
| bsf5 | 3.724 | 2.480 | -1.692 | -10.687 |
| o3_z0_t2_bsf5 | 3.728 | 2.455 | -1.801 | -10.226 |
| E_o3_z0_t2 | 3.855 | 2.343 | -2.034 | -10.825 |

o3_z0_t2 CVaR10 minus each competitor's: dashjs_throughput +4.777, bola +0.732, dashjs_dynamic +4.080, bba0 +37.841, hlsjs +14.163, festive +2.018, robustmpc +0.153, pensieve_v12 +5.331, pensieve_ctrl13 +5.862

## Every benchmark metric, pooled (mean per session; last columns: o3_z0_t2 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | o3_z0_t2 | E | c_rb8 | o3 | o3_z0 | o3_t2 | o5_z0_t2 | bsf5 | o3_z0_t2_bsf5 | E_o3_z0_t2 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.727 | 3.785 | 3.722 | 3.741 | 3.735 | 3.732 | 3.690 | 3.724 | 3.728 | 3.855 | +0.844 | 2.5e-81 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 5.019 | 5.497 | 5.076 | 5.075 | 5.066 | 5.026 | 4.958 | 5.079 | 5.023 | 5.427 | +0.730 | 6e-90 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -0.027 | -1.189 | -0.210 | -0.135 | -0.133 | -0.031 | 0.005 | -0.212 | -0.034 | -0.715 | +1.173 | 3.9e-63 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.031 | 2.073 | 2.049 | 2.048 | 2.044 | 2.034 | 2.006 | 2.050 | 2.032 | 2.065 | +0.082 | 4.2e-29 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.416 | 8.862 | 8.530 | 8.532 | 8.520 | 8.422 | 8.302 | 8.536 | 8.425 | 8.754 | +0.653 | 2.8e-66 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.882 | 2.916 | 2.901 | 2.901 | 2.900 | 2.883 | 2.865 | 2.902 | 2.882 | 2.896 | +0.108 | 5.4e-49 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.054 | 6.741 | 6.156 | 6.147 | 6.139 | 6.061 | 5.964 | 6.160 | 6.058 | 6.590 | +0.887 | 1.3e-108 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.552 | 0.641 | 0.575 | 0.570 | 0.568 | 0.553 | 0.532 | 0.575 | 0.553 | 0.611 | +0.076 | 1.7e-98 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 54.0% | 58.6% | 55.4% | 55.3% | 55.3% | 53.9% | 52.8% | 55.4% | 54.0% | 56.9% | +0.037 | 2.8e-26 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 3.740 | 5.499 | 3.998 | 3.917 | 3.904 | 3.753 | 3.641 | 4.003 | 3.752 | 4.915 | +0.204 | 0.33 | tie |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.596 | 0.999 | 0.633 | 0.614 | 0.611 | 0.595 | 0.570 | 0.636 | 0.600 | 0.924 | -0.003 | 0.95 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 30.0% | 46.8% | 31.3% | 30.7% | 30.5% | 30.0% | 28.0% | 31.3% | 30.0% | 44.5% | +0.013 | 0.41 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.014 | 0.021 | 0.015 | 0.014 | 0.014 | 0.014 | 0.013 | 0.015 | 0.014 | 0.019 | +0.001 | 0.32 | tie |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 8.3e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.264 | 10.453 | 10.669 | 10.623 | 10.697 | 10.201 | 9.912 | 10.654 | 10.246 | 10.063 | +3.090 | 1.3e-69 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.560 | 0.615 | 0.583 | 0.581 | 0.584 | 0.559 | 0.540 | 0.583 | 0.560 | 0.585 | +0.198 | 5.1e-84 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.054 | 6.741 | 6.156 | 6.147 | 6.139 | 6.061 | 5.964 | 6.160 | 6.058 | 6.590 | +0.887 | 1.3e-108 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.767 | 2.341 | 1.851 | 1.824 | 1.820 | 1.771 | 1.734 | 1.852 | 1.770 | 2.150 | -0.155 | 1.1e-36 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.560 | 0.615 | 0.583 | 0.581 | 0.584 | 0.559 | 0.540 | 0.583 | 0.560 | 0.585 | +0.198 | 5.1e-84 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.131 | 3.251 | 3.158 | 3.155 | 3.154 | 3.132 | 3.108 | 3.159 | 3.132 | 3.218 | +0.128 | 4e-51 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.353 | 4.197 | 4.340 | 4.346 | 4.348 | 4.353 | 4.365 | 4.339 | 4.353 | 4.224 | +0.002 | 7.9e-17 | better |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.182 | 0.305 | 0.193 | 0.188 | 0.187 | 0.182 | 0.174 | 0.194 | 0.183 | 0.283 | -0.001 | 0.85 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.388 | 4.324 | 3.558 | 3.532 | 3.529 | 3.398 | 3.308 | 3.562 | 3.398 | 4.126 | -0.342 | 2.4e-38 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.111 | 3.533 | 3.124 | 3.116 | 3.120 | 3.113 | 3.091 | 3.132 | 3.114 | 3.506 | +0.808 | 7.4e-15 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 14.0% | 13.0% | 13.7% | 13.8% | 14.0% | 13.9% | 14.3% | 13.7% | 14.0% | 13.4% | +0.022 | 1.6e-29 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.774 | 1.849 | 1.784 | 1.776 | 1.774 | 1.775 | 1.765 | 1.783 | 1.774 | 1.835 | +0.382 | 1.1e-77 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.807 | 3.785 | 3.948 | 3.937 | 3.991 | 3.770 | 3.673 | 3.923 | 3.778 | 3.652 | +2.645 | 3.3e-94 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 148.477 | 165.317 | 150.983 | 150.746 | 150.544 | 148.641 | 146.253 | 151.065 | 148.580 | 161.610 | +21.752 | 1.3e-108 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.450 | 10.756 | 11.351 | 11.373 | 11.387 | 11.443 | 11.555 | 11.345 | 11.443 | 10.898 | -0.319 | 5.7e-69 | worse |
| decision time ms | 0.018 | 0.022 | 0.025 | 0.018 | 0.020 | 0.023 | 1.992 | 0.507 | 0.505 | 22.509 | 22.886 | 22.507 | 22.550 | 22.510 | 22.556 | 22.532 | 22.506 | 22.477 | 22.948 | +20.517 | 5.6e-144 | worse |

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
| c_rb8 | 4.657 / 0.288 / 3.42 | 0.868 / 0.278 / 1.50 | 5.056 / 0.300 / 5.31 | 4.013 / 0.325 / 4.40 |
| o3 | 4.654 / 0.288 / 3.39 | 0.872 / 0.254 / 1.46 | 5.045 / 0.289 / 5.30 | 4.042 / 0.324 / 4.29 |
| o3_z0 | 4.644 / 0.274 / 3.38 | 0.883 / 0.246 / 1.42 | 5.041 / 0.289 / 5.27 | 4.032 / 0.324 / 4.29 |
| o3_t2 | 4.638 / 0.274 / 3.32 | 0.871 / 0.246 / 1.45 | 5.026 / 0.278 / 5.30 | 4.033 / 0.319 / 4.06 |
| o3_z0_t2 | 4.630 / 0.274 / 3.32 | 0.880 / 0.246 / 1.42 | 5.028 / 0.278 / 5.26 | 4.025 / 0.319 / 4.06 |
| o5_z0_t2 | 4.481 / 0.247 / 3.30 | 0.877 / 0.206 / 1.30 | 5.012 / 0.256 / 5.12 | 3.991 / 0.303 / 3.96 |
| bsf5 | 4.665 / 0.288 / 3.42 | 0.868 / 0.278 / 1.50 | 5.058 / 0.300 / 5.31 | 4.015 / 0.325 / 4.41 |
| o3_z0_t2_bsf5 | 4.638 / 0.274 / 3.32 | 0.880 / 0.246 / 1.42 | 5.030 / 0.278 / 5.26 | 4.025 / 0.319 / 4.07 |
| E_o3_z0_t2 | 5.036 / 0.356 / 3.40 | 0.918 / 0.246 / 1.56 | 5.276 / 0.322 / 5.40 | 4.119 / 0.517 / 5.74 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| c_rb8 | 3.722 | 12.084 | 4.774 | 1.208 | 21/24 | 4 | 27 | 4 |
| o3 | 3.741 | 12.084 | 4.789 | 1.234 | 21/24 | 4 | 26 | 5 |
| o3_z0 | 3.735 | 12.070 | 4.784 | 1.226 | 21/24 | 6 | 26 | 5 |
| o3_t2 | 3.732 | 12.082 | 4.785 | 1.216 | 22/24 | 4 | 24 | 5 |
| o3_z0_t2 | 3.727 | 12.049 | 4.781 | 1.213 | 22/24 | 5 | 24 | 5 |
| o5_z0_t2 | 3.690 | 12.049 | 4.769 | 1.133 | 19/24 | 11 | 25 | 1 |
| bsf5 | 3.724 | 12.091 | 4.773 | 1.214 | 21/24 | 4 | 27 | 4 |
| o3_z0_t2_bsf5 | 3.728 | 12.049 | 4.779 | 1.218 | 22/24 | 5 | 24 | 5 |
| E_o3_z0_t2 | 3.855 | 12.492 | 4.956 | 1.233 | 19/24 | 6 | 36 | 1 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | c_rb8 | o3 | o3_z0 | o3_t2 | o3_z0_t2 | o5_z0_t2 | bsf5 | o3_z0_t2_bsf5 | E_o3_z0_t2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 3.998 | 3.917 | 3.904 | 3.753 | 3.740 | 3.641 | 4.003 | 3.752 | 4.915 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.633 | 0.614 | 0.611 | 0.595 | 0.596 | 0.570 | 0.636 | 0.600 | 0.924 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.313 | 0.307 | 0.305 | 0.300 | 0.300 | 0.280 | 0.313 | 0.300 | 0.445 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 3.558 | 3.532 | 3.529 | 3.398 | 3.388 | 3.308 | 3.562 | 3.398 | 4.126 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.669 | 10.623 | 10.697 | 10.201 | 10.264 | 9.912 | 10.654 | 10.246 | 10.063 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.583 | 0.581 | 0.584 | 0.559 | 0.560 | 0.540 | 0.583 | 0.560 | 0.585 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.948 | 3.937 | 3.991 | 3.770 | 3.807 | 3.673 | 3.923 | 3.778 | 3.652 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.156 | 6.147 | 6.139 | 6.061 | 6.054 | 5.964 | 6.160 | 6.058 | 6.590 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.901 | 2.901 | 2.900 | 2.883 | 2.882 | 2.865 | 2.902 | 2.882 | 2.896 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.210 | -0.135 | -0.133 | -0.031 | -0.027 | 0.005 | -0.212 | -0.034 | -0.715 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.049 | 2.048 | 2.044 | 2.034 | 2.031 | 2.006 | 2.050 | 2.032 | 2.065 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.139 | 3.160 | 3.151 | 3.173 | 3.167 | 3.150 | 3.141 | 3.168 | 3.269 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 1.973 | 1.999 | 1.983 | 2.056 | 2.046 | 2.069 | 1.976 | 2.048 | 2.099 |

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

### all / c_rb8: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.504 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.227 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.295 (p 0.014)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.462 (p 0.0038)
* secondary, significantly worse: sessions with a stall vs bola: +0.033 (p 0.009)
* secondary, significantly worse: sessions with a stall vs festive: +0.088 (p 9.3e-09)
* secondary, significantly worse: longest stall s vs bola: +0.453 (p 1.3e-05)
* secondary, significantly worse: longest stall s vs festive: +0.622 (p 0.00013)
* secondary, significantly worse: switches vs dashjs_throughput: +3.803 (p 1.8e-106)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.380 (p 0.016)
* secondary, significantly worse: switches vs hlsjs: +8.419 (p 1.3e-132)
* secondary, significantly worse: switches vs festive: +7.243 (p 1.9e-138)
* secondary, significantly worse: switches vs robustmpc: +3.495 (p 2.1e-78)
* secondary, significantly worse: switches vs pensieve_v12: +2.138 (p 5.2e-40)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.879 (p 1.5e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.210 (p 2.9e-105)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.445 (p 3.2e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.534 (p 7.5e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.221 (p 1e-97)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.203 (p 3.8e-79)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.188 (p 1.1e-63)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.387 (p 2.1e-83)
* secondary, significantly worse: oscillations vs hlsjs: +3.836 (p 3.1e-123)
* secondary, significantly worse: oscillations vs festive: +3.747 (p 4.9e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.786 (p 1.8e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.672 (p 8.5e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.421 (p 1.7e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.145 (p 3.8e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.605 (p 2.1e-43)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.191 (p 0.11)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.033 (p 0.14)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.025 (p 0.086)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.16)

### all / o3: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.157 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.381 (p 0.02)
* secondary, significantly worse: sessions with a stall vs bola: +0.027 (p 0.031)
* secondary, significantly worse: sessions with a stall vs festive: +0.082 (p 6.1e-08)
* secondary, significantly worse: longest stall s vs bola: +0.427 (p 5.6e-05)
* secondary, significantly worse: longest stall s vs festive: +0.596 (p 0.00034)
* secondary, significantly worse: switches vs dashjs_throughput: +3.758 (p 1.3e-105)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.334 (p 0.025)
* secondary, significantly worse: switches vs hlsjs: +8.373 (p 2e-132)
* secondary, significantly worse: switches vs festive: +7.198 (p 2.8e-138)
* secondary, significantly worse: switches vs robustmpc: +3.449 (p 5.8e-78)
* secondary, significantly worse: switches vs pensieve_v12: +2.092 (p 9.6e-39)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.834 (p 1.3e-30)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.208 (p 5.3e-105)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.443 (p 3.4e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.531 (p 1.1e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.219 (p 4e-97)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.201 (p 3.4e-78)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.186 (p 2.9e-62)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.377 (p 1.1e-82)
* secondary, significantly worse: oscillations vs hlsjs: +3.826 (p 3.6e-123)
* secondary, significantly worse: oscillations vs festive: +3.737 (p 4e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.776 (p 2.4e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.662 (p 4.4e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.411 (p 2.6e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.154 (p 1.5e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.615 (p 4.6e-44)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.214 (p 0.078)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.110 (p 0.33)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.015 (p 0.46)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.019 (p 0.19)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.010 (p 0.16)

### all / o3_z0: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.000
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.047
* scenario norway_3g:train: -1.428 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.141 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.368 (p 0.042)
* secondary, significantly worse: sessions with a stall vs bola: +0.025 (p 0.05)
* secondary, significantly worse: sessions with a stall vs festive: +0.080 (p 1.2e-07)
* secondary, significantly worse: longest stall s vs bola: +0.424 (p 9.7e-05)
* secondary, significantly worse: longest stall s vs festive: +0.593 (p 0.00044)
* secondary, significantly worse: switches vs dashjs_throughput: +3.832 (p 3.9e-107)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.408 (p 0.01)
* secondary, significantly worse: switches vs hlsjs: +8.447 (p 1.7e-132)
* secondary, significantly worse: switches vs festive: +7.272 (p 1.6e-138)
* secondary, significantly worse: switches vs robustmpc: +3.523 (p 1.8e-79)
* secondary, significantly worse: switches vs pensieve_v12: +2.166 (p 1e-40)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.908 (p 5.1e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.211 (p 3.5e-106)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.446 (p 4.5e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.534 (p 1.5e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.222 (p 1.7e-97)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.204 (p 2.4e-79)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.189 (p 2e-63)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.430 (p 3.3e-84)
* secondary, significantly worse: oscillations vs hlsjs: +3.879 (p 2.4e-123)
* secondary, significantly worse: oscillations vs festive: +3.791 (p 2.1e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.829 (p 4e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.716 (p 1.4e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.464 (p 3.3e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.162 (p 3.1e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.623 (p 1e-44)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.200 (p 0.11)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.097 (p 0.4)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.011 (p 0.55)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.24)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.011 (p 0.12)

### all / o3_t2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* scenario norway_3g:train: -1.439 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs festive: +0.075 (p 6e-07)
* secondary, significantly worse: longest stall s vs bola: +0.292 (p 0.00092)
* secondary, significantly worse: longest stall s vs festive: +0.461 (p 0.0009)
* secondary, significantly worse: switches vs dashjs_throughput: +3.336 (p 2.2e-87)
* secondary, significantly worse: switches vs hlsjs: +7.951 (p 3.3e-132)
* secondary, significantly worse: switches vs festive: +6.776 (p 2.1e-136)
* secondary, significantly worse: switches vs robustmpc: +3.027 (p 4.4e-67)
* secondary, significantly worse: switches vs pensieve_v12: +1.670 (p 7.2e-27)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.412 (p 4.2e-20)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.185 (p 1.6e-80)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.421 (p 1.3e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.509 (p 1.7e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.196 (p 4.5e-83)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.178 (p 5.6e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.164 (p 1.2e-48)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.209 (p 3.9e-75)
* secondary, significantly worse: oscillations vs hlsjs: +3.659 (p 1.1e-121)
* secondary, significantly worse: oscillations vs festive: +3.570 (p 2.4e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.609 (p 6e-93)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.495 (p 6.9e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.243 (p 0.00037)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.240 (p 2.8e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.700 (p 4e-46)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.028 (p 0.00029)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.050 (p 0.55)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.217 (p 0.25)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.020 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.013 (p 0.4)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.013 (p 0.16)

### all / o3_z0_t2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* scenario norway_3g:train: -1.388 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs festive: +0.075 (p 6.1e-07)
* secondary, significantly worse: longest stall s vs bola: +0.283 (p 0.0013)
* secondary, significantly worse: longest stall s vs festive: +0.452 (p 0.001)
* secondary, significantly worse: switches vs dashjs_throughput: +3.398 (p 4.1e-90)
* secondary, significantly worse: switches vs hlsjs: +8.014 (p 2.2e-132)
* secondary, significantly worse: switches vs festive: +6.838 (p 1.2e-136)
* secondary, significantly worse: switches vs robustmpc: +3.090 (p 1.5e-69)
* secondary, significantly worse: switches vs pensieve_v12: +1.733 (p 8.7e-29)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.474 (p 1.2e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.187 (p 3.5e-82)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.422 (p 1.2e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.511 (p 7.4e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.198 (p 5.3e-84)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.180 (p 4.8e-65)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.166 (p 8.3e-50)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.246 (p 4.1e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.695 (p 5.4e-122)
* secondary, significantly worse: oscillations vs festive: +3.606 (p 7.7e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.645 (p 2.9e-94)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.531 (p 9.9e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.280 (p 0.00012)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.247 (p 4.4e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.707 (p 2.2e-46)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.029 (p 0.00022)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.037 (p 0.59)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.204 (p 0.31)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.020 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.013 (p 0.4)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.015 (p 0.13)

### all / o5_z0_t2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.012
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.085
* scenario norway_3g:tram per-session vs bola: won 42/107, median -0.029
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* scenario norway_3g:train: -1.432 vs best competitor -1.244
* scenario norway_3g:metro: -5.890 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.026 vs best competitor 11.464
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.510 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs festive: +0.055 (p 0.0003)
* secondary, significantly worse: longest stall s vs bola: +0.203 (p 0.02)
* secondary, significantly worse: longest stall s vs festive: +0.372 (p 0.0064)
* secondary, significantly worse: switches vs dashjs_throughput: +3.047 (p 3.3e-77)
* secondary, significantly worse: switches vs hlsjs: +7.662 (p 7.1e-132)
* secondary, significantly worse: switches vs festive: +6.487 (p 7.2e-134)
* secondary, significantly worse: switches vs robustmpc: +2.738 (p 2.4e-59)
* secondary, significantly worse: switches vs pensieve_v12: +1.381 (p 1.9e-19)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.123 (p 8.2e-14)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.167 (p 2.3e-65)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.402 (p 7.6e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.490 (p 4.8e-140)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.178 (p 1.5e-71)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.160 (p 5.8e-55)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.145 (p 1.9e-38)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.113 (p 2.8e-69)
* secondary, significantly worse: oscillations vs hlsjs: +3.562 (p 5.2e-121)
* secondary, significantly worse: oscillations vs festive: +3.473 (p 4.1e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.512 (p 3.2e-89)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.398 (p 8.5e-06)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.147 (p 0.016)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.337 (p 2.4e-35)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.798 (p 1e-49)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.046 (p 1.2e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.031 (p 0.00023)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.104 (p 0.9)

### all / bsf5: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.504 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.227 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.300 (p 0.011)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.467 (p 0.0026)
* secondary, significantly worse: sessions with a stall vs bola: +0.033 (p 0.009)
* secondary, significantly worse: sessions with a stall vs festive: +0.088 (p 9.3e-09)
* secondary, significantly worse: longest stall s vs bola: +0.457 (p 8.6e-06)
* secondary, significantly worse: longest stall s vs festive: +0.626 (p 9.6e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.788 (p 4.7e-106)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.365 (p 0.019)
* secondary, significantly worse: switches vs hlsjs: +8.404 (p 1.4e-132)
* secondary, significantly worse: switches vs festive: +7.229 (p 1.4e-138)
* secondary, significantly worse: switches vs robustmpc: +3.480 (p 6.6e-78)
* secondary, significantly worse: switches vs pensieve_v12: +2.123 (p 1.6e-39)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.865 (p 1.8e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.210 (p 2.5e-105)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.445 (p 3.3e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.533 (p 1.1e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.221 (p 3.3e-97)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.203 (p 6.6e-79)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.188 (p 1.7e-63)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.362 (p 7.7e-83)
* secondary, significantly worse: oscillations vs hlsjs: +3.811 (p 9.8e-123)
* secondary, significantly worse: oscillations vs festive: +3.722 (p 1.3e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.761 (p 9.8e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.647 (p 4.2e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.396 (p 3.5e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.141 (p 1.1e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.602 (p 4e-43)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.196 (p 0.087)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.036 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.025 (p 0.086)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.17)

### all / o3_z0_t2_bsf5: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* scenario norway_3g:train: -1.388 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs festive: +0.075 (p 6e-07)
* secondary, significantly worse: longest stall s vs bola: +0.293 (p 0.00079)
* secondary, significantly worse: longest stall s vs festive: +0.462 (p 0.00053)
* secondary, significantly worse: switches vs dashjs_throughput: +3.380 (p 1.3e-89)
* secondary, significantly worse: switches vs hlsjs: +7.995 (p 2.6e-132)
* secondary, significantly worse: switches vs festive: +6.820 (p 1.2e-136)
* secondary, significantly worse: switches vs robustmpc: +3.072 (p 6e-69)
* secondary, significantly worse: switches vs pensieve_v12: +1.714 (p 3.2e-28)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.456 (p 1.8e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.187 (p 6.3e-82)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.422 (p 1.3e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.510 (p 1.1e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.198 (p 1e-83)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.180 (p 8.3e-65)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.165 (p 8.6e-50)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.217 (p 3.6e-75)
* secondary, significantly worse: oscillations vs hlsjs: +3.667 (p 1.7e-121)
* secondary, significantly worse: oscillations vs festive: +3.578 (p 2.1e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.617 (p 1.9e-93)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.503 (p 4.3e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.251 (p 0.00024)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.243 (p 2.1e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.703 (p 4.1e-46)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.028 (p 0.00032)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.048 (p 0.5)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.215 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.020 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.013 (p 0.4)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.014 (p 0.17)

### all / E_o3_z0_t2: failed checks

* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* scenario norway_3g:train: -1.373 vs best competitor -1.244
* scenario belgium_4g:bicycle: 10.852 vs best competitor 11.464
* scenario belgium_4g:train: 8.762 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.677 vs best competitor 2.701
* scenario ireland_4g:train_A: -6.133 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.212 (p 3e-20)
* secondary, significantly worse: rebuffer s vs festive: +1.108 (p 5.7e-13)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.379 (p 5.3e-22)
* secondary, significantly worse: stall events vs bola: +0.258 (p 1.2e-15)
* secondary, significantly worse: stall events vs festive: +0.184 (p 6.4e-09)
* secondary, significantly worse: stall events vs robustmpc: +0.324 (p 3.3e-23)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.033 (p 0.03)
* secondary, significantly worse: sessions with a stall vs bola: +0.165 (p 2.3e-21)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.125 (p 1.7e-13)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.060 (p 0.00038)
* secondary, significantly worse: sessions with a stall vs festive: +0.220 (p 1.8e-31)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.157 (p 2.8e-19)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.104 (p 6.9e-10)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.055 (p 0.00059)
* secondary, significantly worse: longest stall s vs bola: +1.021 (p 4.4e-24)
* secondary, significantly worse: longest stall s vs festive: +1.190 (p 2.3e-19)
* secondary, significantly worse: longest stall s vs robustmpc: +0.396 (p 8.7e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.197 (p 2.6e-75)
* secondary, significantly worse: switches vs hlsjs: +7.812 (p 2.6e-129)
* secondary, significantly worse: switches vs festive: +6.637 (p 1.9e-135)
* secondary, significantly worse: switches vs robustmpc: +2.889 (p 1.7e-58)
* secondary, significantly worse: switches vs pensieve_v12: +1.531 (p 1e-19)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.273 (p 2.1e-17)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.212 (p 2e-80)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.447 (p 2.1e-129)
* secondary, significantly worse: smoothness penalty vs festive: +0.535 (p 4.9e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.223 (p 2.4e-79)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.205 (p 2.8e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.190 (p 1.2e-53)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.091 (p 3.3e-69)
* secondary, significantly worse: oscillations vs hlsjs: +3.540 (p 6.5e-119)
* secondary, significantly worse: oscillations vs festive: +3.452 (p 1.2e-118)
* secondary, significantly worse: oscillations vs robustmpc: +2.490 (p 1.5e-90)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.377 (p 6e-05)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.125 (p 0.0086)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.172 (p 2.7e-05)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.014 (p 0.37)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| c_rb8 | 4.013 | 11.134 | 5.416 | 1.364 | 9/10 | 1 | 29 | 3 |
| o3 | 4.042 | 11.134 | 5.440 | 1.405 | 9/10 | 1 | 29 | 2 |
| o3_z0 | 4.032 | 11.114 | 5.427 | 1.397 | 9/10 | 2 | 29 | 2 |
| o3_t2 | 4.033 | 11.131 | 5.435 | 1.388 | 10/10 | 1 | 27 | 4 |
| o3_z0_t2 | 4.025 | 11.084 | 5.427 | 1.386 | 10/10 | 3 | 27 | 4 |
| o5_z0_t2 | 3.991 | 11.084 | 5.418 | 1.312 | 9/10 | 5 | 26 | 4 |
| bsf5 | 4.015 | 11.143 | 5.413 | 1.372 | 9/10 | 1 | 30 | 2 |
| o3_z0_t2_bsf5 | 4.025 | 11.084 | 5.421 | 1.393 | 10/10 | 3 | 29 | 2 |
| E_o3_z0_t2 | 4.119 | 11.633 | 5.619 | 1.297 | 8/10 | 2 | 37 | 3 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | c_rb8 | o3 | o3_z0 | o3_t2 | o3_z0_t2 | o5_z0_t2 | bsf5 | o3_z0_t2_bsf5 | E_o3_z0_t2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 4.403 | 4.295 | 4.292 | 4.062 | 4.055 | 3.956 | 4.411 | 4.072 | 5.745 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.625 | 0.617 | 0.617 | 0.595 | 0.598 | 0.578 | 0.631 | 0.603 | 1.041 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.325 | 0.324 | 0.324 | 0.319 | 0.319 | 0.303 | 0.325 | 0.319 | 0.517 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 3.592 | 3.550 | 3.548 | 3.351 | 3.339 | 3.250 | 3.598 | 3.354 | 4.452 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 11.253 | 11.242 | 11.312 | 10.703 | 10.759 | 10.346 | 11.241 | 10.742 | 10.554 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.693 | 0.691 | 0.694 | 0.661 | 0.663 | 0.641 | 0.692 | 0.663 | 0.701 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 4.008 | 4.007 | 4.053 | 3.790 | 3.814 | 3.629 | 3.978 | 3.778 | 3.654 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 6.639 | 6.632 | 6.623 | 6.516 | 6.508 | 6.419 | 6.643 | 6.514 | 7.191 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 3.031 | 3.030 | 3.028 | 3.006 | 3.004 | 2.984 | 3.032 | 3.005 | 3.016 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | -0.096 | 0.008 | -0.000 | 0.161 | 0.157 | 0.191 | -0.100 | 0.146 | -0.921 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.267 | 2.269 | 2.265 | 2.253 | 2.249 | 2.229 | 2.268 | 2.251 | 2.281 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.320 | 3.352 | 3.338 | 3.372 | 3.362 | 3.350 | 3.322 | 3.363 | 3.418 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 1.935 | 1.970 | 1.950 | 2.050 | 2.036 | 2.068 | 1.937 | 2.037 | 2.017 |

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

### irish4g / c_rb8: failed checks

* scenario ireland_4g:train_B: -0.227 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.510 (p 0.00027)
* secondary, significantly worse: rebuffer s vs festive: +0.413 (p 0.0019)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.590 (p 0.00048)
* secondary, significantly worse: sessions with a stall vs bola: +0.056 (p 0.0004)
* secondary, significantly worse: sessions with a stall vs festive: +0.131 (p 7.9e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.042 (p 0.016)
* secondary, significantly worse: longest stall s vs bola: +0.662 (p 8.9e-07)
* secondary, significantly worse: longest stall s vs festive: +0.818 (p 2.7e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.737 (p 1.4e-73)
* secondary, significantly worse: switches vs hlsjs: +8.975 (p 3.5e-91)
* secondary, significantly worse: switches vs festive: +7.847 (p 1.8e-94)
* secondary, significantly worse: switches vs robustmpc: +3.590 (p 5.2e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.486 (p 5.9e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.881 (p 6.7e-46)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.247 (p 2e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.540 (p 2.5e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.638 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.262 (p 8.3e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.266 (p 4e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.280 (p 8.6e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.305 (p 2e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.890 (p 2.5e-85)
* secondary, significantly worse: oscillations vs festive: +3.819 (p 2.6e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.822 (p 9.8e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.942 (p 8.9e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.027 (p 5.1e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.188 (p 4.8e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.710 (p 1.2e-31)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.020 (p 0.029)
* secondary, worse mean (n.s.): stall events vs bola: +0.002 (p 0.67)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.059 (p 0.053)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.009 (p 0.53)

### irish4g / o3: failed checks

* scenario ireland_4g:train_B: 0.157 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.403 (p 0.0016)
* secondary, significantly worse: rebuffer s vs festive: +0.305 (p 0.011)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.482 (p 0.0018)
* secondary, significantly worse: sessions with a stall vs bola: +0.054 (p 0.00057)
* secondary, significantly worse: sessions with a stall vs festive: +0.129 (p 1.2e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.041 (p 0.021)
* secondary, significantly worse: longest stall s vs bola: +0.621 (p 5.6e-06)
* secondary, significantly worse: longest stall s vs festive: +0.776 (p 1e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.727 (p 3.9e-73)
* secondary, significantly worse: switches vs hlsjs: +8.964 (p 4.7e-91)
* secondary, significantly worse: switches vs festive: +7.837 (p 1.5e-94)
* secondary, significantly worse: switches vs robustmpc: +3.580 (p 4.8e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.476 (p 8.3e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.871 (p 3.4e-46)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.245 (p 2.4e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.538 (p 2.4e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.636 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.260 (p 1.3e-72)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.264 (p 8.7e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.278 (p 1.5e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.303 (p 5.2e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.888 (p 2e-85)
* secondary, significantly worse: oscillations vs festive: +3.817 (p 1.7e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.820 (p 1.2e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.941 (p 3.6e-15)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.025 (p 2.8e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.196 (p 3.1e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.717 (p 7e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.021 (p 0.021)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.051 (p 0.084)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.010 (p 0.45)

### irish4g / o3_z0: failed checks

* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.047
* scenario ireland_4g:train_B: 0.141 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.399 (p 0.0017)
* secondary, significantly worse: rebuffer s vs festive: +0.302 (p 0.012)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.479 (p 0.0025)
* secondary, significantly worse: sessions with a stall vs bola: +0.054 (p 0.00057)
* secondary, significantly worse: sessions with a stall vs festive: +0.129 (p 1.2e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.041 (p 0.02)
* secondary, significantly worse: longest stall s vs bola: +0.618 (p 8.1e-06)
* secondary, significantly worse: longest stall s vs festive: +0.774 (p 1.3e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.797 (p 4.8e-74)
* secondary, significantly worse: switches vs hlsjs: +9.034 (p 3.7e-91)
* secondary, significantly worse: switches vs festive: +7.907 (p 1e-94)
* secondary, significantly worse: switches vs robustmpc: +3.649 (p 6.8e-56)
* secondary, significantly worse: switches vs pensieve_v12: +2.546 (p 7.3e-36)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.941 (p 2.2e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.248 (p 2.1e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.542 (p 2.4e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.639 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.263 (p 5.7e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.267 (p 3e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.281 (p 3.4e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.349 (p 6.8e-56)
* secondary, significantly worse: oscillations vs hlsjs: +3.934 (p 1.5e-85)
* secondary, significantly worse: oscillations vs festive: +3.863 (p 1.2e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.866 (p 5.6e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.986 (p 6.1e-16)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.071 (p 4.6e-18)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.204 (p 2.3e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.726 (p 3.1e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.023 (p 0.012)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.051 (p 0.084)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.012 (p 0.3)

### irish4g / o3_t2: failed checks

* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* secondary, significantly worse: sessions with a stall vs bola: +0.049 (p 0.0021)
* secondary, significantly worse: sessions with a stall vs festive: +0.124 (p 9e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.036 (p 0.041)
* secondary, significantly worse: longest stall s vs bola: +0.422 (p 0.00019)
* secondary, significantly worse: longest stall s vs festive: +0.577 (p 3.6e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.188 (p 5.7e-57)
* secondary, significantly worse: switches vs hlsjs: +8.425 (p 9.9e-91)
* secondary, significantly worse: switches vs festive: +7.298 (p 2.8e-93)
* secondary, significantly worse: switches vs robustmpc: +3.041 (p 1.7e-45)
* secondary, significantly worse: switches vs pensieve_v12: +1.937 (p 1.4e-23)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.332 (p 1.1e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.215 (p 1.3e-53)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.509 (p 8.9e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.606 (p 2.1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.230 (p 2.6e-61)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.234 (p 2.8e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.248 (p 1.5e-55)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.086 (p 2.3e-48)
* secondary, significantly worse: oscillations vs hlsjs: +3.671 (p 4.2e-84)
* secondary, significantly worse: oscillations vs festive: +3.600 (p 4.2e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.603 (p 1.2e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.724 (p 3.1e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.808 (p 1e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.311 (p 1.6e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.833 (p 1.1e-33)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.045 (p 3.8e-06)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.034 (p 0.00068)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.169 (p 0.052)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.072 (p 0.12)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.249 (p 0.073)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.029 (p 0.32)

### irish4g / o3_z0_t2: failed checks

* mean easy vs bba0: tie (+0.456, p 0.055)
* per-session easy vs bba0: won 18/26, median +0.362, p 0.069
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* secondary, significantly worse: sessions with a stall vs bola: +0.049 (p 0.0021)
* secondary, significantly worse: sessions with a stall vs festive: +0.124 (p 9e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.036 (p 0.041)
* secondary, significantly worse: longest stall s vs bola: +0.410 (p 0.00023)
* secondary, significantly worse: longest stall s vs festive: +0.565 (p 3.9e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.244 (p 4.6e-59)
* secondary, significantly worse: switches vs hlsjs: +8.481 (p 8.3e-91)
* secondary, significantly worse: switches vs festive: +7.354 (p 2e-93)
* secondary, significantly worse: switches vs robustmpc: +3.097 (p 3.9e-47)
* secondary, significantly worse: switches vs pensieve_v12: +1.993 (p 8.1e-25)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.388 (p 3.1e-35)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.217 (p 4.8e-55)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.511 (p 8.3e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.608 (p 1.6e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.232 (p 4e-62)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.236 (p 6.9e-54)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.250 (p 2.7e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.110 (p 6.7e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.695 (p 2.9e-84)
* secondary, significantly worse: oscillations vs festive: +3.624 (p 2.9e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.627 (p 1.8e-64)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.747 (p 1.5e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.832 (p 3.6e-12)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.319 (p 6.2e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.840 (p 7.7e-34)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.047 (p 2.6e-06)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.036 (p 0.00044)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.163 (p 0.052)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.066 (p 0.12)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.243 (p 0.078)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.032 (p 0.26)

### irish4g / o5_z0_t2: failed checks

* mean easy vs bba0: tie (+0.456, p 0.055)
* per-session easy vs bba0: won 18/26, median +0.362, p 0.069
* scenario ireland_4g:bus_A per-session vs bola: won 6/17, median -0.378
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* scenario ireland_4g:bus_A: 2.510 vs best competitor 2.701
* secondary, significantly worse: sessions with a stall vs bola: +0.034 (p 0.04)
* secondary, significantly worse: sessions with a stall vs festive: +0.108 (p 1.6e-08)
* secondary, significantly worse: longest stall s vs bola: +0.321 (p 0.0038)
* secondary, significantly worse: longest stall s vs festive: +0.476 (p 0.00043)
* secondary, significantly worse: switches vs dashjs_throughput: +2.831 (p 7.4e-49)
* secondary, significantly worse: switches vs hlsjs: +8.068 (p 2.1e-90)
* secondary, significantly worse: switches vs festive: +6.941 (p 2.2e-91)
* secondary, significantly worse: switches vs robustmpc: +2.683 (p 2.8e-39)
* secondary, significantly worse: switches vs pensieve_v12: +1.580 (p 1.3e-16)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.975 (p 1.2e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.195 (p 3.9e-44)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.489 (p 2.1e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.586 (p 1.6e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.210 (p 4.1e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.214 (p 3.7e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.228 (p 1.1e-47)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.925 (p 6.5e-44)
* secondary, significantly worse: oscillations vs hlsjs: +3.510 (p 2.4e-83)
* secondary, significantly worse: oscillations vs festive: +3.439 (p 5.7e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.442 (p 3.7e-61)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.563 (p 8.2e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.647 (p 5.3e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.408 (p 2.3e-28)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.929 (p 3.6e-35)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.067 (p 4.4e-11)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.056 (p 3.1e-08)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.064 (p 0.26)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.144 (p 0.39)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.012 (p 0.76)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.020 (p 0.26)

### irish4g / bsf5: failed checks

* scenario ireland_4g:train_B: -0.227 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.518 (p 0.00017)
* secondary, significantly worse: rebuffer s vs festive: +0.421 (p 0.0013)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.598 (p 0.00029)
* secondary, significantly worse: stall events vs robustmpc: +0.064 (p 0.041)
* secondary, significantly worse: sessions with a stall vs bola: +0.056 (p 0.0004)
* secondary, significantly worse: sessions with a stall vs festive: +0.131 (p 7.9e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.042 (p 0.016)
* secondary, significantly worse: longest stall s vs bola: +0.668 (p 5.4e-07)
* secondary, significantly worse: longest stall s vs festive: +0.824 (p 1.7e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.725 (p 2e-73)
* secondary, significantly worse: switches vs hlsjs: +8.963 (p 3.8e-91)
* secondary, significantly worse: switches vs festive: +7.836 (p 1.3e-94)
* secondary, significantly worse: switches vs robustmpc: +3.578 (p 8.5e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.475 (p 1.2e-34)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.869 (p 3.9e-46)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.247 (p 2e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.540 (p 2.5e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.638 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.262 (p 1.5e-72)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.265 (p 5.2e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.280 (p 1.1e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.275 (p 3.8e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.859 (p 5.3e-85)
* secondary, significantly worse: oscillations vs festive: +3.788 (p 5.5e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.792 (p 2.8e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.912 (p 4.2e-15)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.997 (p 9.8e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.184 (p 1.4e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.706 (p 1.9e-31)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.019 (p 0.032)
* secondary, worse mean (n.s.): stall events vs bola: +0.007 (p 0.6)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.008 (p 0.58)

### irish4g / o3_z0_t2_bsf5: failed checks

* mean easy vs bba0: tie (+0.456, p 0.055)
* per-session easy vs bba0: won 18/26, median +0.362, p 0.069
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.094
* secondary, significantly worse: rebuffer s vs bola: +0.180 (p 0.036)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.260 (p 0.048)
* secondary, significantly worse: sessions with a stall vs bola: +0.049 (p 0.0021)
* secondary, significantly worse: sessions with a stall vs festive: +0.124 (p 9e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.036 (p 0.041)
* secondary, significantly worse: longest stall s vs bola: +0.424 (p 0.00012)
* secondary, significantly worse: longest stall s vs festive: +0.580 (p 1.4e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.227 (p 7.7e-59)
* secondary, significantly worse: switches vs hlsjs: +8.464 (p 8.7e-91)
* secondary, significantly worse: switches vs festive: +7.337 (p 2e-93)
* secondary, significantly worse: switches vs robustmpc: +3.080 (p 8e-47)
* secondary, significantly worse: switches vs pensieve_v12: +1.976 (p 2.1e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.371 (p 2.9e-35)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.217 (p 7.8e-55)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.510 (p 8.6e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.608 (p 1.6e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.232 (p 5e-62)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.236 (p 8.7e-54)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.250 (p 2.5e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.075 (p 3e-48)
* secondary, significantly worse: oscillations vs hlsjs: +3.659 (p 6.2e-84)
* secondary, significantly worse: oscillations vs festive: +3.588 (p 6.2e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.592 (p 6.3e-64)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.712 (p 6.8e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.797 (p 8.8e-12)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.314 (p 2.7e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.835 (p 1.1e-33)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.046 (p 4.2e-06)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.035 (p 0.00074)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.083 (p 0.074)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.037 (p 0.19)

### irish4g / E_o3_z0_t2: failed checks

* scenario ireland_4g:bus_A: 2.677 vs best competitor 2.701
* scenario ireland_4g:train_A: -6.133 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.852 (p 1.4e-25)
* secondary, significantly worse: rebuffer s vs festive: +1.755 (p 2e-19)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.932 (p 1.9e-26)
* secondary, significantly worse: stall events vs bola: +0.417 (p 6.5e-23)
* secondary, significantly worse: stall events vs festive: +0.368 (p 9.4e-16)
* secondary, significantly worse: stall events vs robustmpc: +0.475 (p 8.8e-28)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.066 (p 0.00056)
* secondary, significantly worse: sessions with a stall vs bola: +0.247 (p 5.7e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.192 (p 3.5e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.125 (p 9.3e-10)
* secondary, significantly worse: sessions with a stall vs festive: +0.322 (p 7.9e-38)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.234 (p 4.4e-25)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.125 (p 2.1e-08)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.068 (p 0.0015)
* secondary, significantly worse: longest stall s vs bola: +1.522 (p 1.1e-26)
* secondary, significantly worse: longest stall s vs festive: +1.678 (p 3.1e-24)
* secondary, significantly worse: switches vs dashjs_throughput: +3.039 (p 3.7e-48)
* secondary, significantly worse: switches vs hlsjs: +8.276 (p 2.5e-89)
* secondary, significantly worse: switches vs festive: +7.149 (p 1.6e-93)
* secondary, significantly worse: switches vs robustmpc: +2.892 (p 3.1e-39)
* secondary, significantly worse: switches vs pensieve_v12: +1.788 (p 1.2e-17)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.183 (p 5e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.255 (p 3.7e-56)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.548 (p 4.7e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.646 (p 1.1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.270 (p 4e-60)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.274 (p 5.2e-57)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.288 (p 1.4e-60)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.951 (p 6.1e-44)
* secondary, significantly worse: oscillations vs hlsjs: +3.536 (p 1.1e-81)
* secondary, significantly worse: oscillations vs festive: +3.464 (p 1.1e-81)
* secondary, significantly worse: oscillations vs robustmpc: +2.468 (p 1.4e-61)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.588 (p 5.5e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.673 (p 3.6e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.158 (p 0.023)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.035 (p 0.009)
* secondary, significantly worse: QoE mu 50 vs bola: -0.299 (p 0.0016)
* secondary, worse mean (n.s.): stall events vs dashjs_dynamic: +0.005 (p 0.33)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +0.772 (p 0.98)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.024 (p 0.06)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| c_rb8 | 3.129 | 14.330 | 3.646 | 0.807 | 12/14 | 5 | 18 | 9 |
| o3 | 3.127 | 14.330 | 3.648 | 0.797 | 12/14 | 5 | 16 | 10 |
| o3_z0 | 3.128 | 14.330 | 3.655 | 0.786 | 12/14 | 6 | 18 | 8 |
| o3_t2 | 3.116 | 14.330 | 3.643 | 0.774 | 12/14 | 5 | 17 | 8 |
| o3_z0_t2 | 3.119 | 14.330 | 3.649 | 0.770 | 12/14 | 6 | 17 | 8 |
| o5_z0_t2 | 3.075 | 14.330 | 3.629 | 0.673 | 10/14 | 10 | 17 | 8 |
| bsf5 | 3.132 | 14.330 | 3.649 | 0.808 | 12/14 | 5 | 17 | 10 |
| o3_z0_t2_bsf5 | 3.121 | 14.330 | 3.652 | 0.771 | 12/14 | 6 | 17 | 8 |
| E_o3_z0_t2 | 3.315 | 14.523 | 3.793 | 1.069 | 11/14 | 4 | 17 | 8 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | c_rb8 | o3 | o3_z0 | o3_t2 | o3_z0_t2 | o5_z0_t2 | bsf5 | o3_z0_t2_bsf5 | E_o3_z0_t2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 3.172 | 3.147 | 3.112 | 3.124 | 3.097 | 2.996 | 3.172 | 3.097 | 3.222 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.647 | 0.609 | 0.599 | 0.595 | 0.592 | 0.554 | 0.647 | 0.592 | 0.685 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.287 | 0.273 | 0.266 | 0.263 | 0.263 | 0.232 | 0.287 | 0.263 | 0.298 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.490 | 3.495 | 3.490 | 3.492 | 3.488 | 3.427 | 3.490 | 3.488 | 3.462 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.478 | 9.360 | 9.443 | 9.176 | 9.253 | 9.028 | 9.457 | 9.232 | 9.059 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.360 | 0.357 | 0.359 | 0.349 | 0.351 | 0.334 | 0.359 | 0.350 | 0.349 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.824 | 3.796 | 3.865 | 3.730 | 3.792 | 3.765 | 3.810 | 3.779 | 3.647 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.171 | 5.157 | 5.149 | 5.131 | 5.127 | 5.033 | 5.173 | 5.129 | 5.362 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.636 | 2.637 | 2.638 | 2.631 | 2.632 | 2.621 | 2.636 | 2.632 | 2.651 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.444 | -0.428 | -0.403 | -0.423 | -0.402 | -0.376 | -0.441 | -0.400 | -0.292 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.605 | 1.597 | 1.592 | 1.589 | 1.584 | 1.551 | 1.605 | 1.585 | 1.622 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.770 | 2.770 | 2.769 | 2.767 | 2.768 | 2.741 | 2.773 | 2.771 | 2.966 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.050 | 2.057 | 2.051 | 2.068 | 2.066 | 2.073 | 2.054 | 2.070 | 2.268 |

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

### v3pool / c_rb8: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.504 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.938 (p 4.7e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.356 (p 0.00033)
* secondary, significantly worse: switches vs hlsjs: +7.284 (p 2.2e-41)
* secondary, significantly worse: switches vs festive: +6.010 (p 1.1e-43)
* secondary, significantly worse: switches vs robustmpc: +3.301 (p 1e-24)
* secondary, significantly worse: switches vs pensieve_v12: +1.426 (p 2.6e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 1.2e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.251 (p 3.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.321 (p 8.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.137 (p 1.2e-26)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.075 (p 1.4e-16)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.002 (p 0.0028)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.554 (p 2.8e-29)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.439 (p 0.048)
* secondary, significantly worse: oscillations vs hlsjs: +3.727 (p 5.4e-39)
* secondary, significantly worse: oscillations vs festive: +3.602 (p 7.1e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.713 (p 4.7e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.391 (p 1.3e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.200 (p 1)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.048 (p 0.061)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.017 (p 0.52)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.026 (p 0.98)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.222 (p 0.89)
* secondary, worse mean (n.s.): switches vs bola: +0.443 (p 0.16)
* secondary, worse mean (n.s.): oscillations vs bola: +0.253 (p 0.14)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.121 (p 0.37)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.055 (p 0.98)

### v3pool / o3: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.820 (p 1.1e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.239 (p 0.00063)
* secondary, significantly worse: switches vs hlsjs: +7.166 (p 2.4e-41)
* secondary, significantly worse: switches vs festive: +5.893 (p 1.4e-43)
* secondary, significantly worse: switches vs robustmpc: +3.183 (p 3.2e-24)
* secondary, significantly worse: switches vs pensieve_v12: +1.308 (p 2.1e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.131 (p 2.3e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.248 (p 4e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.318 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.134 (p 3e-26)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.072 (p 8.7e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.526 (p 5.4e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.699 (p 6.5e-39)
* secondary, significantly worse: oscillations vs festive: +3.574 (p 8.7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.685 (p 5.7e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.405 (p 3.9e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.174 (p 0.64)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.035 (p 0.17)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.003 (p 0.92)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.031 (p 0.96)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.227 (p 0.89)
* secondary, worse mean (n.s.): switches vs bola: +0.325 (p 0.2)
* secondary, worse mean (n.s.): oscillations vs bola: +0.225 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.412 (p 0.058)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.093 (p 0.44)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.069 (p 0.18)

### v3pool / o3_z0: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.000
* scenario norway_3g:train: -1.428 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.903 (p 3.1e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.322 (p 0.00031)
* secondary, significantly worse: switches vs hlsjs: +7.249 (p 2.4e-41)
* secondary, significantly worse: switches vs festive: +5.976 (p 1.3e-43)
* secondary, significantly worse: switches vs robustmpc: +3.266 (p 7.2e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.391 (p 3.6e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.133 (p 1.8e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.250 (p 4.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.320 (p 1.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.137 (p 2.9e-26)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.074 (p 2e-16)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.001 (p 0.012)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.595 (p 1.4e-29)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.481 (p 0.033)
* secondary, significantly worse: oscillations vs hlsjs: +3.768 (p 6.3e-39)
* secondary, significantly worse: oscillations vs festive: +3.644 (p 6.3e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.754 (p 2.1e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.413 (p 2.3e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.140 (p 0.39)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.028 (p 0.26)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.027 (p 1)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.222 (p 0.84)
* secondary, worse mean (n.s.): switches vs bola: +0.408 (p 0.15)
* secondary, worse mean (n.s.): oscillations vs bola: +0.294 (p 0.12)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.163 (p 0.24)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.077 (p 0.071)

### v3pool / o3_t2: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.439 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.637 (p 1.7e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.055 (p 0.0031)
* secondary, significantly worse: switches vs hlsjs: +6.983 (p 2.9e-41)
* secondary, significantly worse: switches vs festive: +5.709 (p 3.4e-43)
* secondary, significantly worse: switches vs robustmpc: +3.000 (p 9.2e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.125 (p 3.3e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.124 (p 1.6e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.240 (p 5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.310 (p 1.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.127 (p 3e-25)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.064 (p 2e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.460 (p 4.8e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.633 (p 9.5e-39)
* secondary, significantly worse: oscillations vs festive: +3.509 (p 1.7e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.619 (p 1.6e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.095 (p 0.019)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.430 (p 1.8e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.151 (p 0.56)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.024 (p 0.33)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.029 (p 0.98)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.224 (p 0.86)
* secondary, worse mean (n.s.): switches vs bola: +0.142 (p 0.44)
* secondary, worse mean (n.s.): oscillations vs bola: +0.159 (p 0.24)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.346 (p 0.084)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.028 (p 0.71)

### v3pool / o3_z0_t2: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* scenario norway_3g:train: -1.388 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.713 (p 4.1e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.131 (p 0.0018)
* secondary, significantly worse: switches vs hlsjs: +7.059 (p 2.3e-41)
* secondary, significantly worse: switches vs festive: +5.785 (p 2.6e-43)
* secondary, significantly worse: switches vs robustmpc: +3.076 (p 1.5e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.201 (p 8.2e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.125 (p 1.1e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.242 (p 5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.312 (p 1.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.129 (p 2.4e-25)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.066 (p 1e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.522 (p 1.8e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.696 (p 6.6e-39)
* secondary, significantly worse: oscillations vs festive: +3.571 (p 8.7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.682 (p 5.6e-31)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.099 (p 0.0084)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.435 (p 1.4e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.125 (p 0.41)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.024 (p 0.33)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.024 (p 0.99)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.220 (p 0.81)
* secondary, worse mean (n.s.): switches vs bola: +0.218 (p 0.36)
* secondary, worse mean (n.s.): oscillations vs bola: +0.221 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.408 (p 0.057)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.090 (p 0.46)

### v3pool / o5_z0_t2: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.012
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.085
* scenario norway_3g:tram per-session vs bola: won 42/107, median -0.029
* scenario norway_3g:train: -1.432 vs best competitor -1.244
* scenario norway_3g:metro: -5.890 vs best competitor -5.879
* scenario belgium_4g:bicycle: 11.026 vs best competitor 11.464
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.488 (p 1.7e-29)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.907 (p 0.0089)
* secondary, significantly worse: switches vs hlsjs: +6.834 (p 3.4e-41)
* secondary, significantly worse: switches vs festive: +5.561 (p 1.2e-42)
* secondary, significantly worse: switches vs robustmpc: +2.851 (p 4.2e-21)
* secondary, significantly worse: switches vs pensieve_v12: +0.976 (p 0.0002)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.108 (p 9e-29)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.225 (p 1.2e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.295 (p 2.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.112 (p 2.9e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.049 (p 6.4e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.495 (p 1.5e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.668 (p 1e-38)
* secondary, significantly worse: oscillations vs festive: +3.543 (p 2.7e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.654 (p 1.9e-29)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.193 (p 8.4e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.529 (p 3.2e-19)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.024 (p 0.091)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.160 (p 0.71)
* secondary, worse mean (n.s.): oscillations vs bola: +0.194 (p 0.27)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.381 (p 0.082)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.062 (p 0.54)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.58)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.013 (p 0.27)
* secondary, worse mean (n.s.): log QoE vs bola: -0.014 (p 0.42)

### v3pool / bsf5: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:train: -1.504 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.917 (p 7.9e-34)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.336 (p 0.00043)
* secondary, significantly worse: switches vs hlsjs: +7.263 (p 2.4e-41)
* secondary, significantly worse: switches vs festive: +5.990 (p 1.1e-43)
* secondary, significantly worse: switches vs robustmpc: +3.280 (p 2e-24)
* secondary, significantly worse: switches vs pensieve_v12: +1.405 (p 3.9e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.133 (p 1.2e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.250 (p 3.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.320 (p 8.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.137 (p 2e-26)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.074 (p 1.4e-16)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.001 (p 0.003)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.540 (p 5.8e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.713 (p 7.9e-39)
* secondary, significantly worse: oscillations vs festive: +3.588 (p 8.8e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.699 (p 8.9e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.389 (p 1.3e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.200 (p 1)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.048 (p 0.061)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.017 (p 0.52)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.026 (p 0.99)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.222 (p 0.89)
* secondary, worse mean (n.s.): switches vs bola: +0.422 (p 0.18)
* secondary, worse mean (n.s.): oscillations vs bola: +0.239 (p 0.16)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.426 (p 0.054)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.107 (p 0.43)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.053 (p 1)

### v3pool / o3_z0_t2_bsf5: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.111
* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* scenario norway_3g:train: -1.388 vs best competitor -1.244
* scenario belgium_4g:train: 7.438 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.692 (p 7.4e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.111 (p 0.0023)
* secondary, significantly worse: switches vs hlsjs: +7.038 (p 2.8e-41)
* secondary, significantly worse: switches vs festive: +5.765 (p 2.7e-43)
* secondary, significantly worse: switches vs robustmpc: +3.055 (p 2.9e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.180 (p 1.2e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.125 (p 1.2e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.241 (p 5.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.311 (p 1.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.128 (p 4.2e-25)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.065 (p 1e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.509 (p 3.6e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.682 (p 9.6e-39)
* secondary, significantly worse: oscillations vs festive: +3.557 (p 1.1e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.668 (p 1.1e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.097 (p 0.0095)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.433 (p 1.5e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.125 (p 0.41)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.024 (p 0.33)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.024 (p 0.99)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.220 (p 0.81)
* secondary, worse mean (n.s.): switches vs bola: +0.197 (p 0.38)
* secondary, worse mean (n.s.): oscillations vs bola: +0.208 (p 0.22)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.394 (p 0.064)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.076 (p 0.53)

### v3pool / E_o3_z0_t2: failed checks

* scenario norway_3g:tram per-session vs bola: won 52/107, median -0.002
* scenario norway_3g:train: -1.373 vs best competitor -1.244
* scenario belgium_4g:bicycle: 10.852 vs best competitor 11.464
* scenario belgium_4g:train: 8.762 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.059 (p 0.013)
* secondary, significantly worse: switches vs dashjs_throughput: +3.519 (p 1.9e-28)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.938 (p 0.0072)
* secondary, significantly worse: switches vs hlsjs: +6.865 (p 6.1e-40)
* secondary, significantly worse: switches vs festive: +5.592 (p 4.6e-42)
* secondary, significantly worse: switches vs robustmpc: +2.882 (p 1.2e-20)
* secondary, significantly worse: switches vs pensieve_v12: +1.007 (p 0.00056)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.123 (p 1.1e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.240 (p 9.2e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.310 (p 1.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.127 (p 4.7e-23)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.064 (p 3.9e-15)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.377 (p 2e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.550 (p 2.6e-38)
* secondary, significantly worse: oscillations vs festive: +3.426 (p 4.5e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.536 (p 4.1e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.200 (p 3.8e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.249 (p 0.94)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.017 (p 0.62)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.010 (p 0.74)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.028 (p 0.22)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.194 (p 0.99)
* secondary, worse mean (n.s.): switches vs bola: +0.024 (p 0.54)
* secondary, worse mean (n.s.): oscillations vs bola: +0.076 (p 0.41)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.263 (p 0.18)
