# Real-scenario TEST: verdicts under RULE.md (CI run 37482957275, scored once)

Full report: test/report.md; rows: test/rows.json. 90 test windows of 240 s from recordings never used
in training or validation (easy 4, medium 37, hard 49). QoE: faithful linear, mu = 16, startup priced.

| hypothesis | verdict | evidence |
|---|---|---|
| H1: pooled, ML better than each of 7 competitors | **confirmed** | BETTER vs all 7 after BH-FDR; diffs +1.30 (RobustMPC) to +8.88 (BBA-0); pooled QoE 5.32 vs 4.02 for the best competitor; Wilcoxon agrees |
| H2: within easy / medium / hard | **confirmed** | BETTER vs all 7 in each level by the pre-registered t-test with BH; easy has 4 windows, so its Wilcoxon p_adj is 0.12 (minimum attainable with n = 4) |
| H3: above the best competitor in >= 8/10 scenarios | **confirmed** | 8/10; loses norway_3g:bus (0.58 vs BOLA 0.91, 5 windows) and norway_3g:car (0.29 vs BOLA 0.67, 2 windows). Seeds 1 and 2 also 8/10 |
| H4: stall bound per stream and per regime | **holds everywhere** | 90-window stream: 1.23% stalls vs bound 4.26%; per regime within bound; floor stalls 2 (after stall) and 3 (low buffer) |
| H5a: x2 forecast, regime budgets within bound | **confirmed** | 3.33% vs bound 4.26%; after stall 11.1% (bound 11.5%), low buffer 12.4% (12.6%) |
| H5b: x2 forecast, fixed level exceeds | **confirmed** | 10.85% vs 4.26% |
| H5c: regime budgets lower stalls where they cluster | **confirmed** | after stall 11.1% vs 22.2% (global level only), low buffer 12.4% vs 30.6%; global level only breaks the per-regime bound it does not carry. Cost: stream QoE 4.36 vs 4.64 |

Where the ML is NOT better (reported, not hidden), pooled vs the competitor with the highest pooled QoE
on secondary metrics (dash.js throughput rule, Wilcoxon with BH over metrics): more quality switches
(8.4 vs 5.3 per session) and a larger smoothness penalty; lower bitrate (7.64 vs 7.86 Mb/s), lower
bandwidth utilisation and HD share; ties on QoE with mu = 4.3, log QoE, HD QoE and P.1203 MOS (3.02 vs
3.05, p_adj 0.095). The advantage comes from less rebuffering (4.30 s vs 7.13 s per session, 4.98 s for
RobustMPC), fewer stall events and faster start (1.33 s vs 4.28 s).

Attribution (ablations on the same windows): classical forecast instead of the learned one: 4.31 pooled
QoE and 5/10 scenarios (the learned forecaster is the main source of the gain); quantile planner instead of
the chance constraint: 5.11 (the planner adds +0.21); online control off: identical per session (as
pre-stated, the online control acts over a client's stream, H4 and H5).
