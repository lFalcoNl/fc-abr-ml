# Step 4c: GPS route-map feasibility (train+val recordings only) - GATE FAILED, idea dropped

Script: scripts_gps_fade_feasibility.py. Norway HSDPA, 81 train+val recordings (held-out excluded
by name). Decisions from a healthy link (last 3 s >= 2 Mb/s); map = other trips of the same
route at the nearest point (<= 150 m), leave-one-recording-out; logistic regression grouped by
recording.

| label | onsets | AUC level | AUC map | AUC level+map | gate (>= 0.80 and >= level+0.07) |
|---|---|---|---|---|---|
| block: a 4 s segment-length mean below 0.2 Mb/s within 12 s | 111 | 0.611 | 0.699 | 0.734 | FAIL |
| second: any second below 0.2 Mb/s within 12 s | 943 | 0.557 | 0.556 | 0.586 | FAIL |

The map adds real information (block label +0.12; ferry 0.46 -> 0.72, train vestby-oslo 0.83 ->
0.97, tram ljabru 0.86 -> 1.00) but misses the absolute gate fixed in V12_PLAN.md, so it is not
pursued. Side finding: only 111 segment-scale collapses from a healthy link in ~24 h of travel;
most QoE loss comes from sustained poor regions that throughput history already reveals.

Known imprecision: scripts_gps_scenarios.py (_hsdpa_like) zero-fills seconds that a log line
spans, which inflates the "dead_pct" column used only to RANK the 10 frozen GPS scenarios. The
ranking is frozen (eb0711a) and scoring always uses the project loader, so no score is affected.
This script holds the rate across those seconds instead.
