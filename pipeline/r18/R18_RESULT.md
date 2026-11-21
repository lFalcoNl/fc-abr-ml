# R18 result: blind re-test of frozen R15 (tree b92fedba…) on 4,000 never-read windows

Pre-registration: pipeline/r18/R18_PREREG.md, frozen at main b6f3f981 (2026-11-07T07:25:41Z). Arm: frozen R15 unchanged (the do-no-harm screen rejected both candidate fixes; DECISIONS 04:20Z). Draw: seed 18, one draw, 4,000 windows (2,000 slow + 2,000 normal) from 10 never-read months, 3,625 recordings. Comparators: dash.js ThroughputRule, BOLA, RobustMPC, Fugu. All numbers below are from the single registered scoring of each run (browser: DECISIONS 17:20Z; simulator: claude/r18-simscore afe3fcdf). Nothing was re-run, re-scored or re-analysed with other parameters.

## Verdict

**R15 does not qualify (browser look 1 failed P2, z 0.33, N=297; R18 passed all 10 registered primaries but failed gate_holds on pooled startup time against ThroughputRule and BOLA, in the browser and in the simulator).**

## Browser (5 arms, 20,000 sessions, 4,000 windows)

All 10 registered primaries are won by R15 (one-sided, recording-clustered paired bootstrap, B 10,000, seed 14050; bar z ≥ 2.81). Minimum z 6.22.

| Comparator | Metric | R15 advantage | 95% CI | z |
|---|---|---|---|---|
| ThroughputRule | Yin QoE | +241.6 | [221.5, 262.1] | 23.46 |
| ThroughputRule | rebuffer ratio | −0.00184 (lower is better) | [0.00125, 0.00240] | 6.22 |
| ThroughputRule | mean VMAF | +2.90 | [2.74, 3.07] | 33.88 |
| BOLA | Yin QoE | +297.3 | [275.0, 319.9] | 26.11 |
| BOLA | mean VMAF | +4.08 | [3.87, 4.30] | 37.28 |
| RobustMPC | Yin QoE | +536.9 | [517.5, 556.7] | 53.90 |
| RobustMPC | rebuffer ratio | −0.01936 | [0.01823, 0.02049] | 33.73 |
| RobustMPC | mean VMAF | +2.64 | [2.48, 2.80] | 32.68 |
| Fugu | Yin QoE | +407.0 | [385.6, 428.8] | 37.08 |
| Fugu | rebuffer ratio | −0.03500 | [0.03336, 0.03668] | 41.55 |

The look-1 tie against ThroughputRule on stalls (z 0.33, N=297) did not recur: z 6.22 at N=4,000.

**gate_holds = False.** The registered gate also requires secondary_ok (no comparator significantly better than R15 in any of the 80 secondary cells, Holm, family-wise 0.05). Two cells fail, both pooled startup time: ThroughputRule is faster by 0.070 s (p_holm 1.6e-05) and BOLA by 0.072 s (p_holm 2.5e-07). The p90 and p99 startup tails against both are not Holm-rejected.

Accounting (denominator 4,000 windows): 30 ARM-class sessions, imputed before analysis14 (R15 2 → worst value; RobustMPC 1 and Fugu 27 → best value, i.e. against R15); HARNESS_PERSIST 0; 0 windows dropped. Sensitivities (symmetric worst-arm imputation, complete case, look-1 Fugu rule) give min z 6.22–7.46 and the same gate_holds = False.

## Simulator CONF on the same windows (plain evaluator, R15 + 4 comparators)

Bar (gate_holds and z ≥ 4 on all 10): FAIL. primary_all_rejected = True, min z 7.13 (≥ 4). secondary_ok = False on two pooled startup-time cells (ThroughputRule, BOLA: R15 slower by 0.040 s, Holm 8.8e-05).
Primary z: Thr Yin 26.97, Thr rebuffer 7.13, Thr VMAF 33.32; BOLA Yin 29.06, BOLA VMAF 40.81; RobustMPC Yin 54.06, rebuffer 32.47, VMAF 34.44; Fugu Yin 12.61, rebuffer 38.55.

## What may be claimed (registered wording)

- R15 won every one of the 10 registered primaries in the real browser and in the simulator on fresh data, including stalls against ThroughputRule (z 6.22).
- R15 does not meet the registered qualification bar, because ThroughputRule and BOLA start playback about 40 ms (simulator) to 70 ms (browser) faster. Startup time was not a primary; it is one of the 80 secondary cells that the gate protects.
- No superiority claim is made on VMAF vs Fugu, on stalls vs BOLA, or on startup time. Those cells were never registered primaries; the excluded cells are descriptive (gate_ml.json). In the browser R15's pooled delivered bitrate is 61.7 kbps below Fugu's (descriptive).

## Disclosures

R18 is R15's second browser look and reverses the earlier registered default of no re-look (owner decision). The draw used a 13,817-recording exclusion set instead of the original 28,202 (training lists lost with the previous account's machine; month-level disjointness argument, DECISIONS 07:40Z). Operations: 2-hour tool cap on workers (jobs resumed from pushed rows), duplicated window rows resolved by the verified-pair rule, 348 windows re-played on claude/r18H-K, kit commit 68a550b0. The screen candidates A (killed in the simulator) and F1 (failed the browser gate on VMAF/QoE) are reported with R16/R17. The independent recompute is recorded in DECISIONS.
