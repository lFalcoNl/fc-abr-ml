# RC-ABR v3 test: verdicts against the pre-registered RULE.md

Scored once on the fresh Irish 4G LTE set (590 windows: easy 26, medium 323, hard 241), CI run
37574373080, report in test/report.md, rows in test/rows.json. Nothing was changed after the lock.

| hypothesis | verdict | evidence |
|---|---|---|
| H1 pooled mean vs all 7 | **confirmed** | 4.001 vs RobustMPC 3.159 (+0.842, p_adj 4.6e-11) and BOLA 3.132 (+0.870, p_adj 3.5e-10); BETTER vs all 7 |
| H2 every level | **not confirmed** | easy and medium BETTER vs all 7; hard BETTER vs 6, **tie vs BOLA** (+0.261, CI [-0.146, +0.627], p_adj 0.19) |
| H3 per session, pooled and every level | **confirmed** | median difference > 0 and Wilcoxon p_adj < 0.05 vs all 7 in all 4 scopes; hard vs BOLA 168/241 sessions won, p_adj 4.6e-8 |
| H4 all 5 ensembles | **not confirmed** | all 5 BETTER vs all 7 pooled, easy and medium; on hard, g1, g3, g4 BETTER vs all 7, rcabr_v3 and g2 tie BOLA |
| H5 over v2 | **not confirmed** | +0.055, CI [-0.153, +0.339], p_adj 0.89 (tie; Wilcoxon 344/590 sessions, p 7e-5) |
| H6 no stall or startup weak spot | **not confirmed** | startup is the best of all (1.519 s); but stalls are significantly worse: sessions with a stall 53.9% vs BOLA 26.9%, RobustMPC 28.3%; rebuffer 6.56 s vs 3.81 s (RobustMPC); longest stall 4.75 s vs BOLA 2.93 s; QoE mu 50 worse than BOLA and RobustMPC; QoE with the switch term x4 worse than RobustMPC (-0.090) |
| H7 stall budget | **confirmed** | one-client stream: 2.16% of segments stalled, bound 3.19%; every cell within its bound; x2_v3 3.11% within 3.25% |

## What the ablations show

* **The v3 planner made stalls worse on 4G.** Without recourse (v3_open_loop) the share of sessions
  with a stall is 31.5% (rcabr_v3 53.9%), rebuffer 4.67 s (6.56 s), and the QoE is not significantly
  different (3.933 vs 4.001). The recourse was chosen on a development pool dominated by 3G links, where
  it fixed sessions lost to BOLA; on 4G it spends the buffer on bitrate (7.38 vs 6.58 Mb/s) and stalls
  more often. Each stall is short, so the linear QoE (mu 16) still rises slightly, but QoE mu 50 falls.
* **The ensemble adds nothing measurable** on this set (vs v3_single: -0.025, tie).
* **v3 is not better than v1 or v2** here (ties). v1_locked: 3.975, 29.5% sessions with a stall.
* **The gated recalibration is confirmed again** under a 2x over-optimistic forecast: +4.667, p 2.8e-73.
* The per-segment stall budget (3%) holds, but it does not bound how many SESSIONS stall: 2% of
  segments stalled while 54% of sessions had at least one stall.

## Honest summary

On data never used before, RC-ABR v3 beats all 7 real-world algorithms on the mean QoE pooled, on easy
and medium, and per session at every level. It does not beat BOLA on the hard level in the mean, it is
not better than v1 or v2, and it stalls in about twice as many sessions as BOLA and RobustMPC. The
"no weak spots" goal is **not met** on the fresh set.
