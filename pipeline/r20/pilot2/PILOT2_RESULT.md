# R20 pilot 2 result (R19 windows already used; development data, not blind)

Kit: 24baf89861d66d5cda258f0b96324b3461856aca (claude/r20-kit). Rows: branches claude/r20p2-0..18. Analyzer: pipeline/r20/ops/pilot2_analyze.py (B=10000, seed 20052). Full output: out.txt, pilot2.json.
Simulator rows: Pensieve = r20_work/pensieve/runs/pensieve_A/pensieve.jsonl (3000 rows), ml = desc_work/sim r19n.s0-3of4 (6000 rows), converted with any_stall/over5 derived from stall_count/stall_duration_s (--sim-map used for the other names). r20 lever activity from pipeline/r20/pilot/sim_activity_r20b_5.json.
Note: S2 not evaluable (pipeline/r20/pilot/IDENTITY_REPLAY.json absent, no --identity). Tree hashes: ml 4c6f982e... (= R19n tree), r20 2b414315..., 40 sessions each.

## Verdict: PILOT FAIL. Failing lines: S1 (2 arm errors, smoke), S5 (decision latency p99 53.04 ms > 50), P7 (normal: stall margin at point estimate, +1 stalled session in 60 normal windows).

## Smoke (40 windows, 25 slow + 15 normal, 320 sessions planned) - NOT PASSED
- S1 FAIL: harness errors 0, missing 0, unscored 0, arm errors 2 of 320 (w578 rep0: fugu and pensieve, both "did not finish in 1100.0 s").
- S2 n/a (no identity file).
- S3 PASS: share a>0 browser 0.895 vs simulator 0.890 (same 40 windows), ratio 1.006 (limit x1.5). In force 96.6% of decisions (2249/2329).
- S4 PASS: no lever active -> decisions equal R19n: 80/80 decisions before first in-force one identical; sessions never in force 0.
- S5 FAIL: r20 decider p50 20.83 ms, p99 53.04 ms (limit 50); ml p99 50.89, fugu 51.88, r15 47.23, robustmpc 27.18, pensieve 1.26; r20 round trip p99 78.0 ms (k>=2: 78.2). n=2329.
- S6 PASS (normal): new stalls 0; VMAF diff +0.0038 [0.000, +0.0113].

Smoke r20-ml: slow (25 win) yin_qoe +204 [+59,+362], vmaf +0.20 [-0.14,+0.55], switches +1.32 [+0.24,+2.36], stall share 0.32 vs 0.32. Normal (15): no stalls either arm, vmaf +0.0038, switches -0.07.

## Pilot (rep 0/1, 1300 sessions planned; 200 slow + 60 normal windows) - NOT PASSED
Slow (200 windows, 397 replay pairs), r20 minus ml [95% CI, recording-clustered bootstrap]:
- P1 PASS slow VMAF diff > 0: +0.0757 [-0.034, +0.183]
- P2 PASS slow Yin QoE gain >= half sim (3.895%): +171.0 = 9.40% [+114.4, +223.6] (absolute reading >= 98.75 True)
- P3 PASS stalls/session CI high <= +0.10: -0.240 [-0.430, -0.062]
- P4 PASS share with a stall <= +2.0 pt: +2.0 pt (0.400 vs 0.380) [-0.75, +4.75] pt (point estimate 0.02, at the limit; passes as registered)
- P5 PASS share over 5 s <= +1.0 pt: -1.25 pt [-3.0, +0.5]
- P6 PASS start-up <= +0.03 s: -0.0027 s [-0.0086, +0.0018]
- Other slow: QoE 1991.3 vs 1820.2; VMAF mean 85.22 vs 85.15; VMAF p5 68.11 vs 68.81, diff -0.706 [-1.038, -0.385] (significantly lower, not a registered line); stall_s +0.092 [-0.29,+0.69]; P1203 +0.0168 [+0.0001,+0.0334]; switches 8.195 vs 7.643, +0.553 [+0.238,+0.865].
Normal (60 windows, 119 pairs):
- P7 FAIL 4.2 margins at point estimate: vmaf_mean +0.099 ok, p1203 +0.0003 ok, startup +0.0029 ok, switches -0.19 ok, yin_qoe +121.8 ok; any_stall +0.0167 FAIL, stall_count +0.0167 FAIL (one stalled normal session for r20, none for ml: 1/60; CI [0, +0.042]; stall_s +0.0127 [0,+0.038]).
- Other normal: vmaf p5 +0.072 [-0.19,+0.33]; over5 0.

## Lever activity browser vs simulator
S3 (smoke): browser share a>0 0.895 vs simulator 0.890, ratio 1.006: lever behaves as in the simulator. Low-capacity gate not part of R20b.

## E1 Pensieve browser health
300 planned, 297 played, 3 errors (the pilot arm errors below). Decider latency p50 0.57 ms, p99 1.30 ms; warm-up median 3.56 ms.

## E2 browser vs simulator agreement (294 windows; browser minus simulator [CI]; Spearman across windows)
Pensieve: any_stall 0.327 vs 0.398 (ratio 0.82, -0.071 [-0.119,-0.024], rho 0.42); stall_count 2.33 vs 2.71 (0.86); stall_s 2.68 vs 3.87 (0.69); over5 0.167 vs 0.184 (0.91, rho 0.76); startup 1.84 vs 1.14 (1.62, +0.70, rho 0.85); VMAF 74.50 vs 82.20 (-7.70 [-9.75,-5.76], rho 0.85); VMAF p5 62.07 vs 69.92 (-7.85); P1203 3.095 vs 3.348 (-0.253); switches 2.38 vs 2.43 (0.98, rho 0.62); QoE 2432 vs 2888 (0.84, -455 [-604,-295], rho 0.91).
R19n (ml) reference: any_stall 0.269 vs 0.238 (1.13); stall_count 1.57 vs 1.17 (1.34); stall_s 1.49 vs 1.02 (1.45); startup 1.86 vs 1.14 (1.63); VMAF 88.47 vs 88.90 (rho 0.98); P1203 3.649 vs 3.711 (rho 0.99); switches 6.13 vs 5.81; QoE 2792 vs 2979 (0.94, rho 0.985). So ml tracks the simulator closely (stalls ~1.3-1.5x more in browser, as in R16); Pensieve does not: its VMAF and QoE are much lower in the browser and its stall metrics are lower, with weak stall rank agreement (rho 0.42-0.48).
Rung-0 issue: in the browser Pensieve chooses rung 0 for 36.5% of decisions (mean per-session share 38%; ml 3.8%, r20 4.1%); rung 7 33%, rung 5 26%, rungs 1,3,6 almost unused (bimodal 0/5/7). In the simulator the first-copy rung share of Pensieve at rung 0 is about 13% (rung 7 56%); the browser dwells at rung 0 about 2.7x more than the simulator, which explains the VMAF gap (-7.7) and the lower stall counts. (Browser share from decision logs, simulator from first request copies; indicative, not the same measure.)

## Arm errors: 4 sessions, 5 arm errors (all slow windows, all "player error ... did not finish in 1100.0 s", harness_error none)
- slice 7 (smoke) w578 rep0: fugu and pensieve (same session)
- slice 14 (pilot) w278 rep0: pensieve
- slice 15 (pilot) w3616 rep0: pensieve
- slice 15 (pilot) w3616 rep1: ml
Pensieve is involved in 3 of the 4 sessions (3 of 300 Pensieve sessions timed out). No candidate (r20) arm errors. Errored arms are excluded; windows pair on arms both played (r20 vs ml unaffected except w3616 rep1).
