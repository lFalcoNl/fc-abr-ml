# R20 pilot 3 result (development data, already-used R19 windows)
Kit claude/r20-kit (analyzer pipeline/r20/ops/pilot2_analyze.py --round p3, B=10000, seed 20052, sim gain 7.79 %). Rows: claude/r20p3-0..18 (kit_sha d8b4014d5043ff1e1a2d58e9164ade2aafb81d18).
Pre-registered readings: S1 = 0 harness errors only (arm errors on S1b); S2 on exact-input replay of the pilot's own ml rows (exact_replay.py: 31738 decisions, 560 sessions, 0 mismatches; ml tree = R19n tree); R19-log replay (17 mismatches of 143097) reported, no pass role. S3 simulator share recomputed for the 40 pilot-3 smoke windows (sim_activity.py r20b_5).
Simulator rows: Pensieve pensieve_A, ml desc_work/sim r19n.s0-3of4 (any_stall/over5 derived).

## Verdict: PILOT FAIL (P7)
Smoke S1-S6 all PASS. Pilot P1-P6 PASS, P7 FAIL (normal 4.2 margins at the point estimate: p1203, any_stall, stall_count, switches).

## Full analyzer output
```
== smoke: PASS
  PASS  S1 0 harness errors: harness errors 0 of 320 planned sessions
  n/a   S1b arm errors, missing and unscored sessions (reported, not a pass condition): arm errors 0 ([]), missing 0, unscored 0 of 320
  PASS  S2 identity: offline ml vs logged R19n mismatches 0 of 31738; trees ml ['4c6f982ecdcc8a99330939899b80acb277128995a89a6f8f9666ae1e4b026a93'] r20b ['2b4143159d57914193e1b1fba0cd0ac2c0e8e6d7f7ab2b9ecd821031dbad4333']
  PASS  S3 lever activity within x1.5 of the simulator: share a>0: browser 0.9135593220338983, simulator 0.8954081632653061 (same 40 windows), ratio 1.0202713795934135; low-capacity gate: not part of R20b (n/a)
  PASS  S4 no lever active -> decisions equal R19n: sessions never in force 0, identical 0; decisions before the first in-force one 80, identical 80
  PASS  S5 decision latency p99 <= 50 ms (candidate; other arms reported): {"r20b_decider_p50": 17.15, "r20b_decider_p99": 47.39559999999997, "ml_decider_p99": 45.95, "r20b_roundtrip_p99": 72.3999999999546, "r20b_roundtrip_p99_k_ge_2": 72.40000000000117, "n": 2360, "other_arms_decider_p99": {"fugu": 61.03739999999994, "pensieve": 1.635999999999999, "r15": 47.92820000000005, "robustmpc": 29.087000000000046}}
  PASS  S6 normal: no new stall, VMAF not lower: new stalls 0; VMAF diff 0.0 [0.0, 0.0]
  slow: 25 windows, 25 recordings, 25 replay pairs; r20 - ml [95% CI]
    any_stall    ml     0.3200  r20     0.3600  diff +0.0400 [+0.0000, +0.1200]
    stall_count  ml     0.6400  r20     0.6000  diff -0.0400 [-0.3200, +0.1600]
    stall_s      ml     0.6669  r20     0.5229  diff -0.1440 [-0.5151, +0.1646]
    over5        ml     0.0400  r20     0.0400  diff +0.0000 [-0.1200, +0.1200]
    startup_s    ml     2.0577  r20     2.0596  diff +0.0019 [-0.0065, +0.0104]
    vmaf_mean    ml    89.4558  r20    89.7755  diff +0.3197 [+0.0898, +0.5922]
    vmaf_p5      ml    72.6992  r20    73.8451  diff +1.1459 [-0.6237, +3.1141]
    p1203        ml     3.5705  r20     3.5834  diff +0.0129 [-0.0228, +0.0533]
    switches     ml     7.4400  r20     7.4000  diff -0.0400 [-1.4400, +1.2800]
    yin_qoe      ml  2407.2905  r20  2542.7985  diff +135.5080 [+48.3687, +237.4397]
  normal: 15 windows, 15 recordings, 15 replay pairs; r20 - ml [95% CI]
    any_stall    ml     0.0000  r20     0.0000  diff +0.0000 [+0.0000, +0.0000]
    stall_count  ml     0.0000  r20     0.0000  diff +0.0000 [+0.0000, +0.0000]
    stall_s      ml     0.0000  r20     0.0000  diff +0.0000 [+0.0000, +0.0000]
    over5        ml     0.0000  r20     0.0000  diff +0.0000 [+0.0000, +0.0000]
    startup_s    ml     0.5056  r20     0.5047  diff -0.0009 [-0.0096, +0.0077]
    vmaf_mean    ml    97.3855  r20    97.3855  diff +0.0000 [+0.0000, +0.0000]
    vmaf_p5      ml    95.5500  r20    95.5500  diff +0.0000 [+0.0000, +0.0000]
    p1203        ml     4.4995  r20     4.4995  diff +0.0000 [-0.0001, +0.0001]
    switches     ml     1.0000  r20     1.0000  diff +0.0000 [+0.0000, +0.0000]
    yin_qoe      ml  5763.5918  r20  5763.6475  diff +0.0557 [-0.4506, +0.5620]
== pilot: NOT PASSED
  PASS  P1 slow VMAF diff > 0: 0.12197323529411669
  PASS  P2 slow Yin QoE gain >= half the simulator's (3.895 %): 202.2 = 10.18 % (absolute reading >= 98.75: True)
  PASS  P3 slow stalls/session CI high <= +0.10: -0.120 [-0.242, -0.003]
  PASS  P4 slow share with a stall <= +2.0 pt: -0.01
  PASS  P5 slow share over 5 s of stall <= +1.0 pt: 0.0075
  PASS  P6 slow start-up diff <= +0.03 s: 0.0027282499999882396
  FAIL  P7 normal 4.2 margins at the point estimate: {'vmaf_mean': [0.10645947712418197, True], 'p1203': [-0.011758592269809014, False], 'any_stall': [0.041666666666666664, False], 'stall_count': [0.05, False], 'startup_s': [-0.0003975000000180307, True], 'switches': [0.10833333333333334, False], 'yin_qoe': [115.37408496732154, True]}
  slow: 200 windows, 200 recordings, 400 replay pairs; r20 - ml [95% CI]
    any_stall    ml     0.3575  r20     0.3475  diff -0.0100 [-0.0375, +0.0150]
    stall_count  ml     1.3650  r20     1.2450  diff -0.1200 [-0.2425, -0.0025]
    stall_s      ml     1.0974  r20     1.0647  diff -0.0327 [-0.1400, +0.0700]
    over5        ml     0.0575  r20     0.0650  diff +0.0075 [-0.0100, +0.0250]
    startup_s    ml     1.9839  r20     1.9866  diff +0.0027 [-0.0006, +0.0065]
    vmaf_mean    ml    86.1336  r20    86.2555  diff +0.1220 [+0.0437, +0.1990]
    vmaf_p5      ml    70.4876  r20    69.9550  diff -0.5326 [-1.0198, -0.0673]
    p1203        ml     3.4077  r20     3.4306  diff +0.0230 [+0.0077, +0.0390]
    switches     ml     7.3475  r20     7.9300  diff +0.5825 [+0.2700, +0.9000]
    yin_qoe      ml  1985.4011  r20  2187.5587  diff +202.1576 [+156.7332, +251.6391]
  normal: 60 windows, 60 recordings, 120 replay pairs; r20 - ml [95% CI]
    any_stall    ml     0.0000  r20     0.0417  diff +0.0417 [+0.0000, +0.1000]
    stall_count  ml     0.0000  r20     0.0500  diff +0.0500 [+0.0000, +0.1167]
    stall_s      ml     0.0000  r20     0.1126  diff +0.1126 [+0.0000, +0.3296]
    over5        ml     0.0000  r20     0.0167  diff +0.0167 [+0.0000, +0.0500]
    startup_s    ml     0.8679  r20     0.8675  diff -0.0004 [-0.0046, +0.0037]
    vmaf_mean    ml    96.7060  r20    96.8125  diff +0.1065 [+0.0302, +0.1948]
    vmaf_p5      ml    92.7934  r20    92.7151  diff -0.0783 [-0.3809, +0.1889]
    p1203        ml     4.4408  r20     4.4291  diff -0.0118 [-0.0369, +0.0071]
    switches     ml     2.1750  r20     2.2833  diff +0.1083 [-0.2333, +0.5250]
    yin_qoe      ml  5312.3822  r20  5427.7563  diff +115.3741 [+45.3406, +202.2172]
== Pensieve browser check (descriptive): {"E1 health": {"planned": 300, "played": 300, "errors": 0, "decider_ms_p50": 0.62, "decider_ms_p99": 1.56, "warmup_ms_median": 4.33}, "E2 pensieve browser vs simulator": {"windows": 300, "metrics": {"any_stall": {"n": 300, "browser": 0.3, "sim": 0.3433333333333333, "ratio": 0.8737864077669902, "diff": -0.043333333333333335, "lo": -0.09333333333333334, "hi": 0.006666666666666667, "spearman": 0.3576244180490894}, "stall_count": {"n": 300, "browser": 1.4866666666666666, "sim": 2.13, "ratio": 0.6979655712050078, "diff": -0.6433333333333333, "lo": -1.0, "hi": -0.32, "spearman": 0.4195579950888343}, "stall_s": {"n": 300, "browser": 2.113837000000004, "sim": 2.7338303433333326, "ratio": 0.7732144041618264, "diff": -0.6199933433333288, "lo": -1.2616433465833146, "hi": -0.05105525724998248, "spearman": 0.457798864431827}, "over5": {"n": 300, "browser": 0.13333333333333333, "sim": 0.16333333333333333, "ratio": 0.8163265306122449, "diff": -0.03, "lo": -0.06666666666666667, "hi": 0.0033333333333333335, "spearman": 0.8111481238680429}, "startup_s": {"n": 300, "browser": 1.6780416666666575, "sim": 0.9782887466666667, "ratio": 1.7152826017719884, "diff": 0.699752919999991, "lo": 0.6503888726666623, "hi": 0.7515166071666661, "spearman": 0.8624806942299358}, "vmaf_mean": {"n": 300, "browser": 73.14681065359477, "sim": 82.11975173333332, "ratio": 0.8907334607041155, "diff": -8.972941079738563, "lo": -11.196165080588237, "hi": -6.853835719215688, "spearman": 0.8096632184802054}, "vmaf_p5": {"n": 300, "browser": 60.480920000000005, "sim": 70.56081999999999, "ratio": 0.8571459345285388, "diff": -10.079899999999999, "lo": -12.926456583333332, "hi": -7.366849750000004, "spearman": 0.7903621151346126}, "p1203": {"n": 300, "browser": 3.112383924257995, "sim": 3.400394752563426, "ratio": 0.9153007667452989, "diff": -0.28801082830543173, "lo": -0.37420523694103053, "hi": -0.20700674645989448, "spearman": 0.8745692729919221}, "switches": {"n": 300, "browser": 2.45, "sim": 2.4133333333333336, "ratio": 1.0151933701657458, "diff": 0.03666666666666667, "lo": -0.25666666666666665, "hi": 0.3466666666666667, "spearman": 0.6218220202446694}, "yin_qoe": {"n": 300, "browser": 2397.930339869281, "sim": 2973.0858546, "ratio": 0.8065459449007063, "diff": -575.1555147307188, "lo": -720.9495148756531, "hi": -437.6066040056859, "spearman": 0.9027989199879998}}}, "E2 ml browser vs simulator": {"windows": 300, "metrics": {"any_stall": {"n": 300, "browser": 0.27
```
