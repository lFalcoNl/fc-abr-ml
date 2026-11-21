# RC-ABR v2 test: verdicts against the pre-registered rule (RULE.md)

Scored once by CI run 37530887610 (commit 7afe0fc), report in test/report.md, numbers in test/rows.json.
Primary data: 126 windows from 4 external scenarios no model saw (all level "medium"). Secondary: the 90
v1 test windows.

| hypothesis | verdict | evidence (external unless stated) |
|---|---|---|
| H1: rcabr_v2 better than each of 7 competitors, pooled | **confirmed** | BETTER against all 7 (BH t-test). Best competitor BOLA 0.529 vs 0.893 (+0.364, CI [+0.183, +0.562], p_adj 0.0003); RobustMPC +0.479 (p_adj 1.5e-6) |
| H2: every one of 5 seeds better than all 7 | **confirmed** | 5/5 seeds (0.882 to 0.913) |
| H3: rcabr_v2 better than v1 | **not confirmed** | +0.003, CI [-0.071, +0.056], tie; secondary -0.055, tie |
| H4: gated recalibration repairs a miscalibrated forecast | **x2 confirmed, x1.5 not** | x2: +0.365 (p_adj 0.003); x1.5: +0.021, tie |
| H5: stall budget within its bound, globally and per cell | **confirmed** | every cell on both streams, for rcabr_v2 and x2_v2 |
| H6 (secondary): better than all 7 on v1 test windows, pooled, medium, hard | **confirmed** | pooled 5.268 vs RobustMPC 4.020; easy also BETTER (4/4 windows) |

## Caveats that must be stated with the result

* Against BOLA on the external set, rcabr_v2 wins only 45 of 126 sessions and the Wilcoxon check is not
  significant (p_adj 0.68); BOLA has the higher median (-0.304 vs -0.470). The mean win comes from fewer
  and shorter stalls (sessions with a stall, stall events, P.1203 stalling score all better), and the tail
  is better (CVaR10 -3.818 vs -4.604).
* norway_3g:tram holds 107 of 126 windows; rcabr_v2 is above the best competitor in all 4 scenarios.
* v2 equals v1 on the test. The forecaster gain seen on validation (+0.09) did not transfer, cells and
  allocation are inert (v2_cells_off identical), and the gate fired in 13/126 external sessions and
  0/90 secondary sessions without changing QoE (v2_no_recal identical). What v2 adds over v1 is
  robustness to an over-optimistic forecaster: under x2 it recovers +0.365 (external) and +1.776
  (secondary, p_adj 9.4e-7). Always-on recalibration costs a little (-0.045, tie by t-test; Wilcoxon
  significant), which is why the gate exists.
* Decision time is about 14 to 20 ms per segment against under 0.03 ms for heuristics and 2 ms for
  RobustMPC: well within a 4 s segment, but reported.
