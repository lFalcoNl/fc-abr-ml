# R15 paper results package (X2)

Descriptive. Built only from committed rows and gate outputs on the branch (SEL, D300, the single CONF look); nothing new was simulated or looked at.

| file | content | made by |
|---|---|---|
| MAIN_TABLE.md | R15 (N3c-B3 @ R15-0) vs the 4 comparators on the 10 registered primaries + the 2 excluded cells, with means, advantage, 95% CI, z, Holm, plus selected secondary cells. CONF (600) and SEL (1200) | make_tables.py |
| ABLATION.md | chain R14 pick → R15-0 forecaster → N3 → N3c → N3c-B → N8 → N3c-B3, per-step and cumulative paired deltas (D300; SEL where rows exist) | make_tables.py |
| REL_COMPARE_R15.md | release comparison R9..R14 vs R15 (levels, stall tails, paired deltas vs the R14 pick, advancement check) | W3's cand15/rel15_table.py, re-run by make_tables.py |
| tables.json | the numbers behind the tables | make_tables.py |
| figures/fig1_regime_advantage.png/.csv | R15 advantage vs each comparator by network regime (SEL) | make_figures.py |
| figures/fig2_frontier.png/.csv | rebuffer vs VMAF per arm (SEL with releases, CONF) | make_figures.py |
| figures/fig3_instance_stability.png/.csv | R15 advantage per ML instance 0..4 (SEL; imod + held-out-instance rows) | make_figures.py |
| WHAT_WORKED.md | one page: what worked, what failed (all killed candidates), lessons | written from the LEDGERs |

Reproduce (from this directory; needs numpy, matplotlib and the SEL window file /home/user/data/sel_windows.npz = branch r14-w3-data2 sel_windows.npz for figure 1):

    python3 -I make_tables.py
    python3 -I make_figures.py

Notes:
- Regimes (figure 1) are computed on SEL traces only. CONF traces were not reopened.
- The D300 N3c-B3 row in ABLATION.md uses the calA ∪ verB halves; calA was the calibration half of its byte price (disclosed).
- The SEL ablation has no 'pick @ R15-0' or 'N3' rows (never run on SEL); those steps are D300-only.
