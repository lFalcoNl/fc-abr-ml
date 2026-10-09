# Amendment 1: five headline metrics (chosen by the project owner, FalcoN)

Adopted 2026-10-09 by the local session on the user's Mac (CLOUD_LOOP_PROMPT.md section 3), in the first
session that found no pipeline/AMENDMENT_1.md.

**State of knowledge when written.** No dev result of THIS pipeline (pipeline/dev_runs) and no test window
had been read: pipeline/dev_runs did not exist and TEST_LOOKS.jsonl was empty. Results of the earlier v4
development work (abr_v2/evidence/real10/v4, a different pipeline whose development pool overlaps this
dev split) had been read by this session. The five metrics and their thresholds below were chosen by
FalcoN in CLOUD_LOOP_PROMPT.md, not by this session, and are copied from it unchanged. The amendment only
ADDS conditions to the PREREG.md section 7 gate; it relaxes nothing.

A win must hold on all five metrics, not on QoE alone.

| # | Metric | Better | Required (5 seeds' mean) |
|---|---|---|---|
| 1 | QoE: faithful linear, mu 16, startup priced (PREREG section 3) | higher | the PREREG section 7 gate, unchanged |
| 2 | ITU-T P.1203 mode 0 MOS (O46) | higher | significant win over the best baseline, pooled |
| 3 | Rebuffer time per session, startup wait included (s) | lower | non-inferior to the best baseline, pooled and on the hard scenarios L6 to L10 together |
| 4 | Mean video bitrate (Mb/s) | higher | non-inferior to the best baseline, pooled |
| 5 | Bitrate switches per session | lower | non-inferior to the best baseline, pooled |

* Best baseline: the same single baseline the PREREG gate picks (highest pool mean QoE). Never chosen per
  metric.
* Tests: the same recording-clustered paired bootstrap as PREREG section 7 (10,000 resamples, one-sided).
  Benjamini-Hochberg runs over the added tests (P.1203 pooled; rebuffer pooled and on L6 to L10; bitrate
  pooled; switches pooled: five p-values for the four added metrics). Thresholds: alpha 0.01 on dev,
  alpha_look 0.0125 on a test look. Significant win: mean difference above 0. Non-inferior: the mean
  difference in the metric's good direction is above minus the margin.
* Margins: rebuffer, the larger of 10% of the best baseline's mean and 0.5 s; bitrate, 5% of the best
  baseline's mean; switches, the larger of 20% of the best baseline's mean and 1 switch.
* Definitions in code (pipeline/common.py, session_metrics of abr.eval.extra_metrics): P.1203 = O46 of the
  pinned itu-p1203 package; rebuffer = sum of per-segment rebuffer + startup wait (the simulator records
  the startup wait separately, so nothing is counted twice); bitrate = mean segment bitrate in Mb/s;
  switches = number of rung changes.
* Reporting: all five metrics are reported for every baseline, every scenario and every look, whatever
  they show, together with the stall share (sessions with any stall), longest stall and startup delay.
* If a test look has already happened, this amendment is not adopted on that test set. (None had.)
