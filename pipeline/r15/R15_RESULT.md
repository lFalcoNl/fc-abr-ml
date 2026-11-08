# R15 result: passed the simulator confirmation, failed the first real-browser look

Date: 2026-11-06. Frozen R15 = N3c-B3 (fcabr config `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`, tree_sha256 b92fedba…, forecaster R15-0, K=76). Decision log: DECISIONS 02:55Z (freeze), 03:19Z (CONF), 05:50Z (calibration slice), 06:14Z (stage launch), 08:20Z (failure rule), 08:41Z (verdict).

## Verdict

R15 does **not** qualify. It passed the simulator confirmation (CONF, single look, 10/10 primaries, min z 7.93). It failed the first registered real-browser look (reserve_fresh, 297 windows): 9/10 primaries, with rebuffer ratio vs dash.js ThroughputRule a tie (z 0.33). As registered, the browser phase stopped at that look. The dev-week holdout (500) and stage B (500) were played blind and **never unsealed**. The final run did not happen.

## Evidence

| Look | Data | N | Primaries Holm-rejected | Weakest cell | Secondary |
|---|---|---|---|---|---|
| SEL Stage 2-D (dev) | SEL | 1200 | 10/10 | min z 4.35 | ok |
| CONF (sim, single look) | CONF | 600 | 10/10 | Thr rebuffer z 7.93 | 0/80 |
| calib300 (browser, burned, observe-only) | burned rp13/rp9 | 300 | n/a | ML−Thr rebuffer, slow, z −3.14 | n/a |
| **reserve_fresh (browser, protected)** | reserve_fresh | 297 | **9/10** | **Thr rebuffer z 0.33** | 0/80 |

reserve_fresh primary z (analysis14 19fbb188, B=10000): Thr Yin 6.92, Thr rebuffer **0.33**, Thr VMAF 9.46; BOLA Yin 7.33, BOLA VMAF 10.52; RMPC Yin 16.10, RMPC rebuffer 10.53, RMPC VMAF 9.00; Fugu Yin 11.59, Fugu rebuffer 11.52.

## Why the stall test failed

- The simulator rebuffer advantage over ThroughputRule (CONF z 7.93) did not carry over to the browser on fresh windows. The audit projected this risk before the browser phase (AUDIT_R15_MOST_ADVANCED must-fix 2: projected browser z ≈ 2.0 < 2.5).
- In the browser the ML stalls about 1.5× more than in the simulator (calib300 slow: r_ml 1.49 [1.19, 2.47]), more than ThroughputRule (1.38) and BOLA (1.16).
- reserve_fresh, rebuffer ratio mean per window. Slow (n=147): ML .00797, Thr .00854, BOLA .00646, RMPC .0507, Fugu .0893. Normal (n=150): ML 0, Thr .00005. The ML−Thr difference on slow windows is −.00058 (CI [−.0031, +.0041]). On calib300's slow windows, ThroughputRule stalled more (.0130), which gave z −3.1 there. On fresh windows the ML only matches ThroughputRule on stalls and is slightly worse than BOLA.
- Everything else held in the browser: the ML is better than all four comparators on QoE (Yin) and VMAF, and better than RobustMPC and Fugu on stalls.

## Disclosures

- Fugu sessions on ultra-slow windows (~100 kbps) hang deterministically in the browser (1100 s harness timeout; decider idle, page stops requesting): calib300 3/300, reserve_fresh 3/300, stage B 2/500. Handled by the registered 3-attempt rule; reserve_fresh analysed N = 297 (1.0% dropped).
- Kit fix before the protected looks (logging only): ML meta / tree hash was sent at k=0, which dash.js never requests. It now rides on the first /decide (dff65713). The unseal tool passes recorded failed-after-3 gaps to analysis14 (9c6f88a7); the first unseal attempt was refused before any statistic was computed.
- The full e2e rehearsal had stalled on a container restart. For the protected looks it was replaced by a 20-window blind smoke test on burned windows (PASS); the full e2e later passed too (ALL PASS, dff65713).
- The calibration slice reused 118 already-played slow windows; 28 of its windows (36 on CONF recordings) overlap the already-read R15 conf.json; none overlap R14 confirm14b (corrected 14:40Z).
- About 20 candidates were screened on SEL during R15; CONF is the window-level guard.
- Workers: the auto-mode safety check blocked some workers from running the kit script. A narrow allow rule (owner-approved) did not take effect. Retries were stopped after the safety-monitor flags, and 45 workers ran the looks.

## What R16 needs (from this result)

1. **Browser stall margin vs ThroughputRule is the binding gap**, not simulator QoE. Candidate levers: an in-situ rebuffer/rq refit on burned browser logs (calib300 is now burned browser data); a browser-calibrated stall penalty in the planner; the startup prior (first decisions are slow: ~680 ms at k=1).
2. Forecaster scaling and a capacity-dependent byte price (AUDIT_R15 upgrades 1–2).
3. Any R16 confirmatory look needs new, never-read data. The R15-played holdout500 and stageB500 rows stay sealed, and their windows were played by R15. Using them for R16 needs an owner decision.
