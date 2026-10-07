# RC-ABR v4 development log (development pool only; the v4 test set is never loaded here)

Every run and every variant tried is listed, including those that lost. Each run's report is in
dev/<run>/summary.md, the spec in real10_specs/<run>.json.

**Development pool (879 windows, 24 scenarios).** The v3 pool (v1 validation 73, v2 external 126,
v1 test 90) plus the 590 Irish 4G windows scored once by the v3 test. All were seen by earlier reports.

**Goal (from the v3 verdicts).** Keep v3's QoE wins and remove its stall weak spot: on Irish 4G 54% of
v3 sessions had a stall (BOLA 27%, RobustMPC 28%), although the per-segment budget held (2.2% of
segments). The per-segment budget alpha = 3% allows about two stalled segments in a 60-segment session,
and every cell starts at level 14 (the 0.9 forecast quantile).

**Controls (src/abr/policy/riskctl4.py, all off = v3 exactly, unit-tested).** clean_z: a level cap until
the session's first stall; event_w / clean_event_w: a planning cost per stall onset; recourse_min_buf:
recourse only above a buffer floor; clean_open_loop (from d2): no recourse until the first stall.

## d1: first sweep

| variant | QoE all | QoE Irish | sessions with a stall, Irish | QoE fails (all) |
|---|---|---|---|---|
| E (v3) | 3.785 | 4.001 | 0.539 | 3 |
| E without recourse | 3.703 | 3.933 | 0.315 | 21 |
| clean_z 10 / 7 / 5 | 3.785 / 3.787 / 3.808 | 4.001 / 4.004 / 4.024 | 0.539 / 0.525 / 0.493 | 3 / 4 / 3 |
| event_w 4 / 16 | 3.815 / 3.803 | 4.034 / 4.044 | 0.527 / 0.485 | 4 / 3 |
| clean_z 7 + event_w 8 | 3.811 | 4.044 | 0.508 | 4 |
| recourse only at buffer >= 10 s | 3.725 | 3.953 | 0.405 | 11 |

Competitors on Irish 4G: BOLA 0.269, RobustMPC 0.283, FESTIVE 0.195 sessions with a stall.
The level cap does not bind at the 0.5 quantile (identical to v3): the stalls do not come from the
chance constraint but from the planning objective and the recourse. The onset cost lowers stalled
sessions slightly and raises QoE. Every variant is still significantly worse than BOLA, FESTIVE and
RobustMPC on sessions with a stall, stall events, rebuffering and longest stall.

## d2: stronger levers

| variant | QoE all | QoE Irish | stalled sessions, Irish | QoE fails (all) | secondary worse (all) |
|---|---|---|---|---|---|
| E (v3) | 3.785 | 4.001 | 0.539 | 3 | 30 |
| clean_z 0 (1% quantile) | 3.423 | 3.714 | 0.275 | 23 | 21 |
| clean_z -4 | 0.835 | 0.874 | 0.076 | 133 | 43 |
| event_w 48 | 3.801 | 4.069 | 0.446 | 4 | 27 |
| terminal_rel 0.5 / 1.0 | 3.789 / 3.816 | 3.997 / 4.076 | 0.478 / 0.415 | 4 / 7 | 26 / 25 |
| no recourse until the first stall | 3.660 | 3.872 | 0.315 | 24 | 22 |
| same + event_w 16 | 3.538 | 3.734 | 0.231 | 28 | 23 |
| clean_z 2 + event_w 16 | 3.637 | 3.878 | 0.371 | 8 | 27 |
| clean_z 0 + event_w 16 + terminal_rel 0.5 | 3.423 | 3.710 | 0.249 | 25 | 20 |

clean_z 0 removes nearly every stall weak spot (left: sessions with a stall and longest stall vs FESTIVE,
small) but loses QoE where stalls are unlikely anyway: 5G static and driving, Belgian 4G (bitrate lower
than dash.js Throughput and BBA-0). A single cap is too blunt; the cap should bind only in the risky
states. terminal_rel 1 and event_w 48 raise QoE and cut stalls a little.
