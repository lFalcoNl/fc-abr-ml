# W3 baseline: r11c vs released comparators, rp9 P (n=2092), physics v5, simulator only

## Per-arm means

| arm | qoe_lin | rebuffer_s | rebuffer_ratio | stall_count | longest_stall_s | stalled | p1203 | startup_s | bitrate_mbps | ssim_db | ssim_qoe | abandons |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| r11c_5seed_mean | 13.9980 | 0.0128 | 0.0001 | 0.0078 | 0.0077 | 0.0040 | 4.2912 | 0.2885 | 14.5086 | 20.8282 | 18.7617 | 0.1201 |
| released_fugu | 2.6200 | 7.6850 | 0.0136 | 0.5038 | 1.5977 | 0.0803 | 3.2753 | 0.9998 | 11.0981 | 20.5324 | 16.2386 | 0.0000 |
| released_bba | 11.7023 | 4.2300 | 0.0079 | 0.6601 | 0.5754 | 0.0516 | 4.2600 | 0.5930 | 14.0845 | 20.9687 | 17.2338 | 0.0000 |
| released_mpc | 4.7642 | 0.2336 | 0.0011 | 0.1095 | 0.1502 | 0.0531 | 3.0976 | 0.9421 | 10.8643 | 20.4624 | 19.2742 | 0.0000 |
| released_robustmpc | 3.9630 | 0.0502 | 0.0002 | 0.0239 | 0.0448 | 0.0186 | 2.8319 | 0.9421 | 9.6829 | 20.2881 | 19.1937 | 0.0000 |

## claim13 sim_target: 240 of 240 tests pass (all units)

### unit mean (5-seed mean)

| comparator | metric | diff | p | pass |
|---|---|---|---|---|
| fugu | qoe_lin | +11.3781 | 9.999e-05 | True |
| fugu | rebuffer_s | +7.6722 | 9.999e-05 | True |
| fugu | rebuffer_ratio | +0.0135 | 9.999e-05 | True |
| fugu | stall_count | +0.4960 | 9.999e-05 | True |
| fugu | longest_stall_s | +1.5900 | 9.999e-05 | True |
| fugu | stalled | +0.0763 | 9.999e-05 | True |
| fugu | p1203 | +1.0159 | 9.999e-05 | True |
| fugu | startup_s | +0.7112 | 9.999e-05 | True |
| fugu | bitrate_mbps | +3.4106 | 9.999e-05 | True |
| fugu | ssim_db | +0.2958 | 9.999e-05 | True |
| fugu | ssim_qoe (secondary) | +2.5230 | 9.999e-05 | - |
| fugu | ssim_var_db (secondary) | -0.9231 | 1 | - |
| bba | qoe_lin | +2.2957 | 9.999e-05 | True |
| bba | rebuffer_s | +4.2172 | 9.999e-05 | True |
| bba | rebuffer_ratio | +0.0078 | 9.999e-05 | True |
| bba | stall_count | +0.6523 | 9.999e-05 | True |
| bba | longest_stall_s | +0.5676 | 9.999e-05 | True |
| bba | stalled | +0.0476 | 9.999e-05 | True |
| bba | p1203 | +0.0312 | 9.999e-05 | True |
| bba | startup_s | +0.3045 | 9.999e-05 | True |
| bba | bitrate_mbps | +0.4241 | 9.999e-05 | True |
| bba | ssim_db | -0.1405 | 9.999e-05 | True |
| bba | ssim_qoe (secondary) | +1.5279 | 9.999e-05 | - |
| bba | ssim_var_db (secondary) | -0.0540 | 1 | - |
| mpc | qoe_lin | +9.2338 | 9.999e-05 | True |
| mpc | rebuffer_s | +0.2208 | 9.999e-05 | True |
| mpc | rebuffer_ratio | +0.0010 | 9.999e-05 | True |
| mpc | stall_count | +0.1016 | 9.999e-05 | True |
| mpc | longest_stall_s | +0.1424 | 9.999e-05 | True |
| mpc | stalled | +0.0490 | 9.999e-05 | True |
| mpc | p1203 | +1.1936 | 9.999e-05 | True |
| mpc | startup_s | +0.6536 | 9.999e-05 | True |
| mpc | bitrate_mbps | +3.6444 | 9.999e-05 | True |
| mpc | ssim_db | +0.3658 | 9.999e-05 | True |
| mpc | ssim_qoe (secondary) | -0.5126 | 1 | - |
| mpc | ssim_var_db (secondary) | -0.9887 | 1 | - |
| robustmpc | qoe_lin | +10.0350 | 9.999e-05 | True |
| robustmpc | rebuffer_s | +0.0374 | 9.999e-05 | True |
| robustmpc | rebuffer_ratio | +0.0002 | 9.999e-05 | True |
| robustmpc | stall_count | +0.0161 | 9.999e-05 | True |
| robustmpc | longest_stall_s | +0.0370 | 9.999e-05 | True |
| robustmpc | stalled | +0.0146 | 9.999e-05 | True |
| robustmpc | p1203 | +1.4594 | 9.999e-05 | True |
| robustmpc | startup_s | +0.6536 | 9.999e-05 | True |
| robustmpc | bitrate_mbps | +4.8258 | 9.999e-05 | True |
| robustmpc | ssim_db | +0.5401 | 9.999e-05 | True |
| robustmpc | ssim_qoe (secondary) | -0.4320 | 1 | - |
| robustmpc | ssim_var_db (secondary) | -1.0079 | 1 | - |

### unit s0

| comparator | metric | diff | p | pass |
|---|---|---|---|---|
| fugu | qoe_lin | +11.3787 | 9.999e-05 | True |
| fugu | rebuffer_s | +7.6702 | 9.999e-05 | True |
| fugu | rebuffer_ratio | +0.0135 | 9.999e-05 | True |
| fugu | stall_count | +0.4952 | 9.999e-05 | True |
| fugu | longest_stall_s | +1.5880 | 9.999e-05 | True |
| fugu | stalled | +0.0755 | 9.999e-05 | True |
| fugu | p1203 | +1.0145 | 9.999e-05 | True |
| fugu | startup_s | +0.7112 | 9.999e-05 | True |
| fugu | bitrate_mbps | +3.4110 | 9.999e-05 | True |
| fugu | ssim_db | +0.2956 | 9.999e-05 | True |
| fugu | ssim_qoe (secondary) | +2.5223 | 9.999e-05 | - |
| fugu | ssim_var_db (secondary) | -0.9229 | 1 | - |
| bba | qoe_lin | +2.2963 | 9.999e-05 | True |
| bba | rebuffer_s | +4.2152 | 9.999e-05 | True |
| bba | rebuffer_ratio | +0.0078 | 9.999e-05 | True |
| bba | stall_count | +0.6515 | 9.999e-05 | True |
| bba | longest_stall_s | +0.5656 | 9.999e-05 | True |
| bba | stalled | +0.0468 | 9.999e-05 | True |
| bba | p1203 | +0.0298 | 9.999e-05 | True |
| bba | startup_s | +0.3045 | 9.999e-05 | True |
| bba | bitrate_mbps | +0.4245 | 9.999e-05 | True |
| bba | ssim_db | -0.1407 | 9.999e-05 | True |
| bba | ssim_qoe (secondary) | +1.5271 | 9.999e-05 | - |
| bba | ssim_var_db (secondary) | -0.0538 | 1 | - |
| mpc | qoe_lin | +9.2344 | 9.999e-05 | True |
| mpc | rebuffer_s | +0.2188 | 9.999e-05 | True |
| mpc | rebuffer_ratio | +0.0010 | 9.999e-05 | True |
| mpc | stall_count | +0.1009 | 9.999e-05 | True |
| mpc | longest_stall_s | +0.1404 | 9.999e-05 | True |
| mpc | stalled | +0.0483 | 9.999e-05 | True |
| mpc | p1203 | +1.1922 | 9.999e-05 | True |
| mpc | startup_s | +0.6536 | 9.999e-05 | True |
| mpc | bitrate_mbps | +3.6448 | 9.999e-05 | True |
| mpc | ssim_db | +0.3656 | 9.999e-05 | True |
| mpc | ssim_qoe (secondary) | -0.5133 | 1 | - |
| mpc | ssim_var_db (secondary) | -0.9885 | 1 | - |
| robustmpc | qoe_lin | +10.0356 | 9.999e-05 | True |
| robustmpc | rebuffer_s | +0.0354 | 9.999e-05 | True |
| robustmpc | rebuffer_ratio | +0.0002 | 9.999e-05 | True |
| robustmpc | stall_count | +0.0153 | 9.999e-05 | True |
| robustmpc | longest_stall_s | +0.0350 | 9.999e-05 | True |
| robustmpc | stalled | +0.0139 | 0.0002 | True |
| robustmpc | p1203 | +1.4580 | 9.999e-05 | True |
| robustmpc | startup_s | +0.6536 | 9.999e-05 | True |
| robustmpc | bitrate_mbps | +4.8261 | 9.999e-05 | True |
| robustmpc | ssim_db | +0.5399 | 9.999e-05 | True |
| robustmpc | ssim_qoe (secondary) | -0.4328 | 1 | - |
| robustmpc | ssim_var_db (secondary) | -1.0077 | 1 | - |

### unit s1

| comparator | metric | diff | p | pass |
|---|---|---|---|---|
| fugu | qoe_lin | +11.3794 | 9.999e-05 | True |
| fugu | rebuffer_s | +7.6732 | 9.999e-05 | True |
| fugu | rebuffer_ratio | +0.0135 | 9.999e-05 | True |
| fugu | stall_count | +0.4967 | 9.999e-05 | True |
| fugu | longest_stall_s | +1.5910 | 9.999e-05 | True |
| fugu | stalled | +0.0770 | 9.999e-05 | True |
| fugu | p1203 | +1.0154 | 9.999e-05 | True |
| fugu | startup_s | +0.7112 | 9.999e-05 | True |
| fugu | bitrate_mbps | +3.4106 | 9.999e-05 | True |
| fugu | ssim_db | +0.2961 | 9.999e-05 | True |
| fugu | ssim_qoe (secondary) | +2.5233 | 9.999e-05 | - |
| fugu | ssim_var_db (secondary) | -0.9235 | 1 | - |
| bba | qoe_lin | +2.2971 | 9.999e-05 | True |
| bba | rebuffer_s | +4.2182 | 9.999e-05 | True |
| bba | rebuffer_ratio | +0.0078 | 9.999e-05 | True |
| bba | stall_count | +0.6530 | 9.999e-05 | True |
| bba | longest_stall_s | +0.5686 | 9.999e-05 | True |
| bba | stalled | +0.0483 | 9.999e-05 | True |
| bba | p1203 | +0.0307 | 9.999e-05 | True |
| bba | startup_s | +0.3045 | 9.999e-05 | True |
| bba | bitrate_mbps | +0.4241 | 9.999e-05 | True |
| bba | ssim_db | -0.1402 | 9.999e-05 | True |
| bba | ssim_qoe (secondary) | +1.5282 | 9.999e-05 | - |
| bba | ssim_var_db (secondary) | -0.0545 | 1 | - |
| mpc | qoe_lin | +9.2352 | 9.999e-05 | True |
| mpc | rebuffer_s | +0.2218 | 9.999e-05 | True |
| mpc | rebuffer_ratio | +0.0010 | 9.999e-05 | True |
| mpc | stall_count | +0.1023 | 9.999e-05 | True |
| mpc | longest_stall_s | +0.1434 | 9.999e-05 | True |
| mpc | stalled | +0.0497 | 9.999e-05 | True |
| mpc | p1203 | +1.1931 | 9.999e-05 | True |
| mpc | startup_s | +0.6536 | 9.999e-05 | True |
| mpc | bitrate_mbps | +3.6444 | 9.999e-05 | True |
| mpc | ssim_db | +0.3661 | 9.999e-05 | True |
| mpc | ssim_qoe (secondary) | -0.5123 | 1 | - |
| mpc | ssim_var_db (secondary) | -0.9891 | 1 | - |
| robustmpc | qoe_lin | +10.0364 | 9.999e-05 | True |
| robustmpc | rebuffer_s | +0.0384 | 9.999e-05 | True |
| robustmpc | rebuffer_ratio | +0.0002 | 9.999e-05 | True |
| robustmpc | stall_count | +0.0167 | 9.999e-05 | True |
| robustmpc | longest_stall_s | +0.0380 | 9.999e-05 | True |
| robustmpc | stalled | +0.0153 | 9.999e-05 | True |
| robustmpc | p1203 | +1.4589 | 9.999e-05 | True |
| robustmpc | startup_s | +0.6536 | 9.999e-05 | True |
| robustmpc | bitrate_mbps | +4.8258 | 9.999e-05 | True |
| robustmpc | ssim_db | +0.5404 | 9.999e-05 | True |
| robustmpc | ssim_qoe (secondary) | -0.4317 | 1 | - |
| robustmpc | ssim_var_db (secondary) | -1.0083 | 1 | - |

### unit s2

| comparator | metric | diff | p | pass |
|---|---|---|---|---|
| fugu | qoe_lin | +11.3751 | 9.999e-05 | True |
| fugu | rebuffer_s | +7.6734 | 9.999e-05 | True |
| fugu | rebuffer_ratio | +0.0135 | 9.999e-05 | True |
| fugu | stall_count | +0.4967 | 9.999e-05 | True |
| fugu | longest_stall_s | +1.5912 | 9.999e-05 | True |
| fugu | stalled | +0.0770 | 9.999e-05 | True |
| fugu | p1203 | +1.0168 | 9.999e-05 | True |
| fugu | startup_s | +0.7112 | 9.999e-05 | True |
| fugu | bitrate_mbps | +3.4116 | 9.999e-05 | True |
| fugu | ssim_db | +0.2948 | 9.999e-05 | True |
| fugu | ssim_qoe (secondary) | +2.5227 | 9.999e-05 | - |
| fugu | ssim_var_db (secondary) | -0.9229 | 1 | - |
| bba | qoe_lin | +2.2928 | 9.999e-05 | True |
| bba | rebuffer_s | +4.2184 | 9.999e-05 | True |
| bba | rebuffer_ratio | +0.0078 | 9.999e-05 | True |
| bba | stall_count | +0.6530 | 9.999e-05 | True |
| bba | longest_stall_s | +0.5688 | 9.999e-05 | True |
| bba | stalled | +0.0483 | 9.999e-05 | True |
| bba | p1203 | +0.0320 | 9.999e-05 | True |
| bba | startup_s | +0.3045 | 9.999e-05 | True |
| bba | bitrate_mbps | +0.4251 | 9.999e-05 | True |
| bba | ssim_db | -0.1414 | 9.999e-05 | True |
| bba | ssim_qoe (secondary) | +1.5276 | 9.999e-05 | - |
| bba | ssim_var_db (secondary) | -0.0539 | 1 | - |
| mpc | qoe_lin | +9.2309 | 9.999e-05 | True |
| mpc | rebuffer_s | +0.2220 | 9.999e-05 | True |
| mpc | rebuffer_ratio | +0.0010 | 9.999e-05 | True |
| mpc | stall_count | +0.1023 | 9.999e-05 | True |
| mpc | longest_stall_s | +0.1436 | 9.999e-05 | True |
| mpc | stalled | +0.0497 | 9.999e-05 | True |
| mpc | p1203 | +1.1945 | 9.999e-05 | True |
| mpc | startup_s | +0.6536 | 9.999e-05 | True |
| mpc | bitrate_mbps | +3.6454 | 9.999e-05 | True |
| mpc | ssim_db | +0.3649 | 9.999e-05 | True |
| mpc | ssim_qoe (secondary) | -0.5129 | 1 | - |
| mpc | ssim_var_db (secondary) | -0.9885 | 1 | - |
| robustmpc | qoe_lin | +10.0321 | 9.999e-05 | True |
| robustmpc | rebuffer_s | +0.0386 | 9.999e-05 | True |
| robustmpc | rebuffer_ratio | +0.0002 | 9.999e-05 | True |
| robustmpc | stall_count | +0.0167 | 9.999e-05 | True |
| robustmpc | longest_stall_s | +0.0382 | 9.999e-05 | True |
| robustmpc | stalled | +0.0153 | 9.999e-05 | True |
| robustmpc | p1203 | +1.4602 | 9.999e-05 | True |
| robustmpc | startup_s | +0.6536 | 9.999e-05 | True |
| robustmpc | bitrate_mbps | +4.8268 | 9.999e-05 | True |
| robustmpc | ssim_db | +0.5391 | 9.999e-05 | True |
| robustmpc | ssim_qoe (secondary) | -0.4323 | 1 | - |
| robustmpc | ssim_var_db (secondary) | -1.0077 | 1 | - |

### unit s3

| comparator | metric | diff | p | pass |
|---|---|---|---|---|
| fugu | qoe_lin | +11.3758 | 9.999e-05 | True |
| fugu | rebuffer_s | +7.6731 | 9.999e-05 | True |
| fugu | rebuffer_ratio | +0.0135 | 9.999e-05 | True |
| fugu | stall_count | +0.4957 | 9.999e-05 | True |
| fugu | longest_stall_s | +1.5909 | 9.999e-05 | True |
| fugu | stalled | +0.0760 | 9.999e-05 | True |
| fugu | p1203 | +1.0169 | 9.999e-05 | True |
| fugu | startup_s | +0.7112 | 9.999e-05 | True |
| fugu | bitrate_mbps | +3.4055 | 9.999e-05 | True |
| fugu | ssim_db | +0.2959 | 9.999e-05 | True |
| fugu | ssim_qoe (secondary) | +2.5249 | 9.999e-05 | - |
| fugu | ssim_var_db (secondary) | -0.9217 | 1 | - |
| bba | qoe_lin | +2.2935 | 9.999e-05 | True |
| bba | rebuffer_s | +4.2181 | 9.999e-05 | True |
| bba | rebuffer_ratio | +0.0078 | 9.999e-05 | True |
| bba | stall_count | +0.6520 | 9.999e-05 | True |
| bba | longest_stall_s | +0.5685 | 9.999e-05 | True |
| bba | stalled | +0.0473 | 9.999e-05 | True |
| bba | p1203 | +0.0321 | 9.999e-05 | True |
| bba | startup_s | +0.3045 | 9.999e-05 | True |
| bba | bitrate_mbps | +0.4190 | 9.999e-05 | True |
| bba | ssim_db | -0.1404 | 9.999e-05 | True |
| bba | ssim_qoe (secondary) | +1.5297 | 9.999e-05 | - |
| bba | ssim_var_db (secondary) | -0.0526 | 1 | - |
| mpc | qoe_lin | +9.2316 | 9.999e-05 | True |
| mpc | rebuffer_s | +0.2217 | 9.999e-05 | True |
| mpc | rebuffer_ratio | +0.0010 | 9.999e-05 | True |
| mpc | stall_count | +0.1013 | 9.999e-05 | True |
| mpc | longest_stall_s | +0.1433 | 9.999e-05 | True |
| mpc | stalled | +0.0488 | 9.999e-05 | True |
| mpc | p1203 | +1.1946 | 9.999e-05 | True |
| mpc | startup_s | +0.6536 | 9.999e-05 | True |
| mpc | bitrate_mbps | +3.6393 | 9.999e-05 | True |
| mpc | ssim_db | +0.3659 | 9.999e-05 | True |
| mpc | ssim_qoe (secondary) | -0.5107 | 1 | - |
| mpc | ssim_var_db (secondary) | -0.9873 | 1 | - |
| robustmpc | qoe_lin | +10.0328 | 9.999e-05 | True |
| robustmpc | rebuffer_s | +0.0383 | 9.999e-05 | True |
| robustmpc | rebuffer_ratio | +0.0002 | 9.999e-05 | True |
| robustmpc | stall_count | +0.0158 | 9.999e-05 | True |
| robustmpc | longest_stall_s | +0.0379 | 9.999e-05 | True |
| robustmpc | stalled | +0.0143 | 9.999e-05 | True |
| robustmpc | p1203 | +1.4603 | 9.999e-05 | True |
| robustmpc | startup_s | +0.6536 | 9.999e-05 | True |
| robustmpc | bitrate_mbps | +4.8207 | 9.999e-05 | True |
| robustmpc | ssim_db | +0.5402 | 9.999e-05 | True |
| robustmpc | ssim_qoe (secondary) | -0.4301 | 1 | - |
| robustmpc | ssim_var_db (secondary) | -1.0065 | 1 | - |

### unit s4

| comparator | metric | diff | p | pass |
|---|---|---|---|---|
| fugu | qoe_lin | +11.3813 | 9.999e-05 | True |
| fugu | rebuffer_s | +7.6712 | 9.999e-05 | True |
| fugu | rebuffer_ratio | +0.0135 | 9.999e-05 | True |
| fugu | stall_count | +0.4957 | 9.999e-05 | True |
| fugu | longest_stall_s | +1.5890 | 9.999e-05 | True |
| fugu | stalled | +0.0760 | 9.999e-05 | True |
| fugu | p1203 | +1.0160 | 9.999e-05 | True |
| fugu | startup_s | +0.7112 | 9.999e-05 | True |
| fugu | bitrate_mbps | +3.4143 | 9.999e-05 | True |
| fugu | ssim_db | +0.2965 | 9.999e-05 | True |
| fugu | ssim_qoe (secondary) | +2.5220 | 9.999e-05 | - |
| fugu | ssim_var_db (secondary) | -0.9245 | 1 | - |
| bba | qoe_lin | +2.2989 | 9.999e-05 | True |
| bba | rebuffer_s | +4.2162 | 9.999e-05 | True |
| bba | rebuffer_ratio | +0.0078 | 9.999e-05 | True |
| bba | stall_count | +0.6520 | 9.999e-05 | True |
| bba | longest_stall_s | +0.5666 | 9.999e-05 | True |
| bba | stalled | +0.0473 | 9.999e-05 | True |
| bba | p1203 | +0.0313 | 9.999e-05 | True |
| bba | startup_s | +0.3045 | 9.999e-05 | True |
| bba | bitrate_mbps | +0.4278 | 9.999e-05 | True |
| bba | ssim_db | -0.1398 | 9.999e-05 | True |
| bba | ssim_qoe (secondary) | +1.5268 | 9.999e-05 | - |
| bba | ssim_var_db (secondary) | -0.0554 | 1 | - |
| mpc | qoe_lin | +9.2371 | 9.999e-05 | True |
| mpc | rebuffer_s | +0.2198 | 9.999e-05 | True |
| mpc | rebuffer_ratio | +0.0010 | 9.999e-05 | True |
| mpc | stall_count | +0.1013 | 9.999e-05 | True |
| mpc | longest_stall_s | +0.1414 | 9.999e-05 | True |
| mpc | stalled | +0.0488 | 9.999e-05 | True |
| mpc | p1203 | +1.1938 | 9.999e-05 | True |
| mpc | startup_s | +0.6536 | 9.999e-05 | True |
| mpc | bitrate_mbps | +3.6481 | 9.999e-05 | True |
| mpc | ssim_db | +0.3665 | 9.999e-05 | True |
| mpc | ssim_qoe (secondary) | -0.5136 | 1 | - |
| mpc | ssim_var_db (secondary) | -0.9901 | 1 | - |
| robustmpc | qoe_lin | +10.0382 | 9.999e-05 | True |
| robustmpc | rebuffer_s | +0.0363 | 9.999e-05 | True |
| robustmpc | rebuffer_ratio | +0.0002 | 9.999e-05 | True |
| robustmpc | stall_count | +0.0158 | 9.999e-05 | True |
| robustmpc | longest_stall_s | +0.0360 | 9.999e-05 | True |
| robustmpc | stalled | +0.0143 | 9.999e-05 | True |
| robustmpc | p1203 | +1.4595 | 9.999e-05 | True |
| robustmpc | startup_s | +0.6536 | 9.999e-05 | True |
| robustmpc | bitrate_mbps | +4.8295 | 9.999e-05 | True |
| robustmpc | ssim_db | +0.5408 | 9.999e-05 | True |
| robustmpc | ssim_qoe (secondary) | -0.4331 | 1 | - |
| robustmpc | ssim_var_db (secondary) | -1.0093 | 1 | - |
