# GATE reserve_fresh: FAIL

N=297 windows x 5 arms, ML tree_sha256 `b92fedbae67c7104e1af5d9d061db5de11461ef9659fff5360b2a16de9b2adb1`

Drop rule (PREREG s7 / DECISIONS 17:20Z item 10): a (window, arm) session may be absent only if recorded failed after 3 attempts with its cause; analysis14 drops that window. Failed-after-3 sessions: {33: {'fugu': {'attempts': 3, 'cause': 'player error in w33-fugu: session w33-fugu did not finish in 1100.0 s'}}, 50: {'fugu': {'attempts': 3, 'cause': 'player error in w50-fugu: session w50-fugu did not finish in 1100.0 s'}}, 118: {'fugu': {'attempts': 3, 'cause': 'player error in w118-fugu: session w118-fugu did not finish in 1100.0 s'}}}; analysis14 drops: {'n_windows_dropped': 3, 'by_arm_and_cause': {'fugu': {'missing_arm': 3}}}; windows analysed: 297; drop deviation >2%: False

analysis14 gate_holds: False; primaries rejected 9/10; min z 0.33 (rule z >= 2.5 on all 10)

| primary test | z |
|---|---|
| dashjs_throughput:yin_qoe_bitrate | 6.92 |
| dashjs_throughput:rebuffer_ratio | 0.33 |
| dashjs_throughput:vmaf_mean | 9.46 |
| dashjs_bola:yin_qoe_bitrate | 7.33 |
| dashjs_bola:vmaf_mean | 10.52 |
| robustmpc:yin_qoe_bitrate | 16.10 |
| robustmpc:rebuffer_ratio | 10.53 |
| robustmpc:vmaf_mean | 9.00 |
| fugu:yin_qoe_bitrate | 11.59 |
| fugu:rebuffer_ratio | 11.52 |
