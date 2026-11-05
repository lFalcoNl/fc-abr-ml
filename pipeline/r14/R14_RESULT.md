# R14 result: candidate did not qualify (stopped before CONF)

Date: 2026-11-05. Decision rule (DECISIONS 14:10Z, audit R3, 14:54Z): a candidate goes to CONF only if, on SEL 1200 (imod estimator, clean f100 forecaster, K=76, mode-c Fugu emulation), the full gate holds (all 10 registered primaries Holm-rejected AND no comparator significantly better on the secondary/regime/tail family), selected by max of the minimum raw z over the 10. No cell held the gate, so R14 stops before any confirmatory look. CONF, reserve_fresh, the dev-week holdout, stage B and the final draw were never read.

## Gate table (W3 claude/r14-w3 fa558a87, gate14/results_standin/E1_GATE_f100.md)

| cell | 10 primaries (Holm) | min raw z (binding test) | gate blocked by |
|---|---|---|---|
| rw-soft a0.5 | 10/10 | 3.67 | ssim_db_abs_change vs Fugu |
| rw-soft a0.25 | 10/10 | 3.65 | ssim_db_abs_change vs Fugu |
| lam 80 | 10/10 | 3.64 | ssim_db_abs_change vs Fugu, vs RobustMPC |
| rw-soft b6 | 10/10 | 3.61 | ssim_db_abs_change vs Fugu |
| lam 160 | 10/10 | 3.60 | ssim_db_abs_change vs Fugu, vs RobustMPC |
| no-j2 + rw | 10/10 | 3.53 | ssim_db_abs_change vs Fugu |
| pick (lam 40) | 10/10 | 3.39 (rebuffer vs ThroughputRule) | ssim_db_abs_change vs Fugu, vs RobustMPC |
| hysteresis 5 (reported only) | 10/10 | 3.25 | ssim_db_abs_change vs Fugu |

ML disadvantage on quality-switch smoothness (ssim_db_abs_change) vs Fugu: −0.040 to −0.061 dB; vs RobustMPC −0.014 to −0.018 dB. Binding primaries: Yin QoE vs Fugu (z 3.53–3.71) or rebuffer vs ThroughputRule.

## What the ML wins (development data, simulator)
All 10 registered primaries are significant after Holm in every cell: Yin QoE vs dash.js ThroughputRule, BOLA, RobustMPC and Fugu; rebuffer ratio vs ThroughputRule, RobustMPC and Fugu; mean VMAF vs ThroughputRule, BOLA and RobustMPC. It does not reach the freeze bar (z >= 4 on all 10) and it does not pass the secondary gate.

## Where and why it loses
- Picture quality vs Fugu (−0.44 VMAF), stalls vs BOLA (tie), quality-switch smoothness vs Fugu: all trace to slow-network forecast information. Mistake audit (X2, 58,800 decisions): 0 code bugs, 0 player-model errors; 80–85% of slow-window regret is unknowable-future information; every avoidable-mistake fix (calibration, hysteresis, switch cost, outage hazard, imitation of the clairvoyant oracle) was screened and failed. Diagnostic D1: halving slow-window log forecast error would pass all 12 cells.
- Smoothing toward Fugu's switching costs the Yin QoE primaries (X2 GATE).

## Validity work in R14 (all on main / named branches)
Clean training pool (CONF/SEL recordings removed from forecaster training); K=76 horizon for every planner; Fugu sim TCP clock fixed (mode c); 10-test family, excluded cells and same-dimension secondaries registered before any confirmatory data; fcabr clean package bit-identical to the experimental stack (6000/6000 SEL K76) and browser parity 0 mismatches; browser ML arm hard-pinned to the frozen package; three audits (R1, R2, R3) plus the mistake census.

## Disclosed limitations
r_ml (browser rebuffer calibration) unmeasured; slow P05 coverage 0.0606 on 42 held-out slow windows; ttp_mpc behaviour policy used to build training banks was trained on train6 including SEL/CONF recordings (B4); on-policy forecaster and learned terminal value untried; last green browser-kit e2e is 26b57c63 (the D5 kit was not re-run after the stop).

## Next
R15 (owner): same registered design, forecaster trained on the clean pool plus train15x (2021-07..12, 2022-01-15..31), out-of-fold calibration. The unread confirmatory data remain available to R15.
