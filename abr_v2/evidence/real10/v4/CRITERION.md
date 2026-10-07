# v4 acceptance criterion: "no weakness" (adopted 2026-10-08 by FalcoN, committed before d6 is read)

Applied to a development run (rows.json) on all sessions and on each part (irish4g, v3pool), and later,
unchanged, to the one-shot test. Script: `scripts_real10_v4_criterion.py`.

A variant has NO WEAKNESS when all three hold:

**A. QoE, against all 7 competitors.**
1. Every QoE check of the dev report passes (`weak_spots[part][variant].fails` is empty): pooled and
   per-level means, per-scenario means, and per-scenario per-session checks (median difference and
   Wilcoxon) on the primary QoE (faithful linear, mu 16, startup priced).
2. On each QoE variant it is not significantly worse than any competitor, pooled: QoE mu 4.3, QoE mu 50,
   log QoE (Pensieve QoE_log), ITU-T P.1203 O46, and the primary QoE with the switch term weighted x2 and
   x4 (qoe - 1 x and - 3 x the smoothness penalty).

**B. Stalls, against every competitor with good QoE.** "Good QoE" = a competitor whose pooled primary QoE
is not significantly lower than that of the best competitor on the same data (paired Wilcoxon, p < 0.05;
the best competitor always counts). Against each of them it is not significantly worse on rebuffer
seconds, stall events, sessions with a stall, longest stall, or startup delay.

**C. Reported trade-offs, never hidden, not pass/fail:** bitrate, raw switches, smoothness, oscillations,
and stall metrics against competitors whose QoE is significantly below the best (on development data:
BBA-0, which stalls 20 to 83 s per session, and FESTIVE, which has the lowest QoE of all 7).

"Significantly worse" everywhere = paired two-sided Wilcoxon signed-rank, Benjamini-Hochberg over the
competitors within the metric, p_adj < 0.05, mean difference in the metric's bad direction.

Why: every classical algorithm is significantly worse than some other classical algorithm on 13 to 46
metric comparisons (competitor_weakspots_d5.md), because bitrate, stalls and switches trade off. Beating
all 7 on every single metric is a bar none of them meets.

## Amendment 1 (2026-10-08, FalcoN; before any run with these competitors is read)

* **Pensieve is a competitor.** Two learned competitors join the 7 real-world ones in every check of A,
  B and C: pensieve_v12 (A2C, retrained in the fixed physics, 3 seeds, released seed 123, plateaued) and
  pensieve_ctrl13 (pensieve_v12 trained further with the same data and schedule; the stronger one in the
  v13 study). Neither saw a real10 development or test window. Files: evidence/real10/models/pensieve_*.pt.
  A variant must beat all 9.
* **Hard scenarios: a significant win is required.** A1 already demands, at every level and so at the
  hard level, a significant mean win (paired t-test, BH, verdict BETTER) and significant per-session
  dominance (Wilcoxon, BH, positive median difference) over every competitor, Pensieve included. This is
  restated here as a headline requirement: no variant counts as winning unless the hard level passes
  both against all 9.
