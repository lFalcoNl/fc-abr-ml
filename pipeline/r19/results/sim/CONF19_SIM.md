# R19 simulator CONF (none_j0, N=6000)

## slot r19n [TESTED (binding)]  sim bar: **PASS** (primaries True, NI True); min z 11.423

| comparator | metric | margin | advantage | lower 95% | headroom | Holm p | NI |
|---|---|---|---|---|---|---|---|
| dashjs_throughput | startup_time_s | 0.25 | -0.0264 | -0.03497 | 0.215 | 0.0012 | True |
| dashjs_throughput | stall_count | 0.05 | 0.3347 | 0.2944 | 0.3444 | 0.0012 | True |
| dashjs_throughput | vmaf_p5 | 1.0 | 5.924 | 5.636 | 6.636 | 0.0012 | True |
| dashjs_bola | startup_time_s | 0.25 | -0.0264 | -0.03497 | 0.215 | 0.0012 | True |
| dashjs_bola | stall_count | 0.05 | 0.1668 | 0.13 | 0.18 | 0.0012 | True |
| dashjs_bola | vmaf_p5 | 1.0 | 15.06 | 14.6 | 15.6 | 0.0012 | True |
| robustmpc | startup_time_s | 0.25 | 0 | 0 | 0.25 | 0.0012 | True |
| robustmpc | stall_count | 0.05 | 1.242 | 1.185 | 1.235 | 0.0012 | True |
| robustmpc | vmaf_p5 | 1.0 | 5.413 | 5.163 | 6.163 | 0.0012 | True |
| fugu | startup_time_s | 0.25 | 0 | 0 | 0.25 | 0.0012 | True |
| fugu | stall_count | 0.05 | 3.023 | 2.926 | 2.976 | 0.0012 | True |
| fugu | vmaf_p5 | 1.0 | -0.4294 | -0.5651 | 0.4349 | 0.0012 | True |

## slot r15 [DESCRIPTIVE (decides nothing)]  sim bar: **PASS** (primaries True, NI True); min z 10.997

| comparator | metric | margin | advantage | lower 95% | headroom | Holm p | NI |
|---|---|---|---|---|---|---|---|
| dashjs_throughput | startup_time_s | 0.25 | -0.0264 | -0.03497 | 0.215 | 0.0012 | True |
| dashjs_throughput | stall_count | 0.05 | 0.3347 | 0.2947 | 0.3447 | 0.0012 | True |
| dashjs_throughput | vmaf_p5 | 1.0 | 5.738 | 5.449 | 6.449 | 0.0012 | True |
| dashjs_bola | startup_time_s | 0.25 | -0.0264 | -0.03497 | 0.215 | 0.0012 | True |
| dashjs_bola | stall_count | 0.05 | 0.1668 | 0.1302 | 0.1802 | 0.0012 | True |
| dashjs_bola | vmaf_p5 | 1.0 | 14.88 | 14.41 | 15.41 | 0.0012 | True |
| robustmpc | startup_time_s | 0.25 | 0 | 0 | 0.25 | 0.0012 | True |
| robustmpc | stall_count | 0.05 | 1.242 | 1.185 | 1.235 | 0.0012 | True |
| robustmpc | vmaf_p5 | 1.0 | 5.227 | 4.976 | 5.976 | 0.0012 | True |
| fugu | startup_time_s | 0.25 | 0 | 0 | 0.25 | 0.0012 | True |
| fugu | stall_count | 0.05 | 3.023 | 2.925 | 2.975 | 0.0012 | True |
| fugu | vmaf_p5 | 1.0 | -0.6157 | -0.7525 | 0.2475 | 0.0012 | True |

## paired R19n - R15, pooled (n=6000, recordings=5139), all metrics (descriptive)

| metric | mean diff | 95% CI | p (R19n worse) |
|---|---|---|---|
| yin_qoe_bitrate | 29.1225 | [27.2137, 31.0641] | 1.0000 |
| rebuffer_ratio | -3.66354e-05 | [-9.8822e-05, 1.13188e-05] | 0.9168 |
| vmaf_mean | 0.0605468 | [0.0563852, 0.0648566] | 1.0000 |
| p1203_o46 | 0.00538168 | [0.00478755, 0.00601752] | 1.0000 |
| stall_count | 0 | [-0.00216667, 0.00200671] | 0.5171 |
| stall_duration_s | -0.0048125 | [-0.0132661, 0.00119097] | 0.9222 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 28.0586 | [26.2857, 29.8318] | 1.0000 |
| switch_count | -0.2035 | [-0.217304, -0.189715] | 1.0000 |
| switch_magnitude_rungs | 0.0065 | [-0.00650011, 0.0190243] | 0.1594 |
| switch_magnitude_kbps | 9.92667 | [-4.15366, 23.9844] | 0.0849 |
| yin_qoe_vmaf | 0.0791087 | [0.0661666, 0.0962417] | 1.0000 |
| worst_stall_s | -0.00434167 | [-0.012987, 0.00194228] | 0.8850 |
| worst_segment_vmaf | 0.0010885 | [-0.00122182, 0.00452228] | 0.7678 |
| vmaf_p5 | 0.186239 | [0.16263, 0.212056] | 1.0000 |
| worst_segment_bitrate_kbps | 0.0552993 | [-0.133676, 0.246792] | 0.7252 |
| worst_switch_step_rungs | 0.215667 | [0.203172, 0.228449] | 0.0001 |
| redownload_bytes | -155882 | [-163034, -148922] | 1.0000 |
| total_bytes | 185465 | [167246, 203484] | 0.0001 |
| ssim_db_mean | 0.0326799 | [0.0307536, 0.0346457] | 1.0000 |
| ssim_db_abs_change | -0.00166005 | [-0.00195109, -0.00135765] | 1.0000 |
| puffer_objective | 0.0362318 | [0.0330365, 0.0400817] | 1.0000 |
| ssim_db_switch_part | 0.000999943 | [0.000716621, 0.00129704] | 0.0001 |

## paired R19n - R15, slow (n=3000, recordings=2313), all metrics (descriptive)

| metric | mean diff | 95% CI | p (R19n worse) |
|---|---|---|---|
| yin_qoe_bitrate | 11.3673 | [9.14149, 13.7497] | 1.0000 |
| rebuffer_ratio | -7.75353e-05 | [-0.000202088, 1.71665e-05] | 0.9335 |
| vmaf_mean | 0.0222854 | [0.017766, 0.0271276] | 1.0000 |
| p1203_o46 | 0.00173087 | [0.000813682, 0.00282614] | 1.0000 |
| stall_count | -0.001 | [-0.00528419, 0.00268917] | 0.7151 |
| stall_duration_s | -0.0100543 | [-0.027148, 0.0018847] | 0.9336 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 10.651 | [8.72244, 12.6619] | 1.0000 |
| switch_count | -0.0666667 | [-0.085456, -0.0491801] | 1.0000 |
| switch_magnitude_rungs | 0.006 | [-0.0201212, 0.030665] | 0.3217 |
| switch_magnitude_kbps | 9.02 | [-18.3148, 36.3469] | 0.2539 |
| yin_qoe_vmaf | 0.0439716 | [0.0193731, 0.0774013] | 1.0000 |
| worst_stall_s | -0.00898213 | [-0.0265403, 0.00349124] | 0.8919 |
| worst_segment_vmaf | 0.002177 | [-0.00245393, 0.00901155] | 0.7661 |
| vmaf_p5 | 0.0821237 | [0.0459098, 0.123789] | 1.0000 |
| worst_segment_bitrate_kbps | 0.110599 | [-0.256325, 0.490724] | 0.7241 |
| worst_switch_step_rungs | 0.0736667 | [0.0619351, 0.0859351] | 0.0001 |
| redownload_bytes | -33004.7 | [-39384.6, -27090.2] | 1.0000 |
| total_bytes | 96727.5 | [75250.4, 118943] | 0.0001 |
| ssim_db_mean | 0.0115679 | [0.00960501, 0.013585] | 1.0000 |
| ssim_db_abs_change | 0.000182755 | [-0.000270261, 0.000666752] | 0.2198 |
| puffer_objective | 0.0154106 | [0.0101135, 0.022277] | 1.0000 |
| ssim_db_switch_part | 0.0010356 | [0.00052267, 0.00156787] | 0.0001 |

## paired R19n - R15, normal (n=3000, recordings=2870), all metrics (descriptive)

| metric | mean diff | 95% CI | p (R19n worse) |
|---|---|---|---|
| yin_qoe_bitrate | 46.8776 | [44.0836, 49.715] | 1.0000 |
| rebuffer_ratio | 4.26439e-06 | [0, 1.11928e-05] | 0.1337 |
| vmaf_mean | 0.0988082 | [0.0922473, 0.105586] | 1.0000 |
| p1203_o46 | 0.0090325 | [0.00829971, 0.00974635] | 1.0000 |
| stall_count | 0.001 | [0, 0.00267201] | 0.1337 |
| stall_duration_s | 0.00042934 | [0, 0.00112721] | 0.1337 |
| startup_time_s | 0 | [0, 0] | 1.0000 |
| delivered_bitrate_kbps | 45.4662 | [42.7832, 48.1854] | 1.0000 |
| switch_count | -0.340333 | [-0.359626, -0.321321] | 1.0000 |
| switch_magnitude_rungs | 0.007 | [0.00200267, 0.0129698] | 0.0026 |
| switch_magnitude_kbps | 10.8333 | [3.32003, 19.8203] | 0.0021 |
| yin_qoe_vmaf | 0.114246 | [0.106561, 0.122198] | 1.0000 |
| worst_stall_s | 0.000298781 | [0, 0.000762528] | 0.1337 |
| worst_segment_vmaf | 0 | [0, 0] | 1.0000 |
| vmaf_p5 | 0.290354 | [0.261567, 0.322028] | 1.0000 |
| worst_segment_bitrate_kbps | 0 | [0, 0] | 1.0000 |
| worst_switch_step_rungs | 0.357667 | [0.337891, 0.377534] | 0.0001 |
| redownload_bytes | -278759 | [-288778, -268848] | 1.0000 |
| total_bytes | 274203 | [245624, 303414] | 0.0001 |
| ssim_db_mean | 0.053792 | [0.0507454, 0.0568398] | 1.0000 |
| ssim_db_abs_change | -0.00350285 | [-0.00386161, -0.00314305] | 1.0000 |
| puffer_objective | 0.057053 | [0.0537697, 0.0603288] | 1.0000 |
| ssim_db_switch_part | 0.000964282 | [0.000704254, 0.00123269] | 0.0001 |
