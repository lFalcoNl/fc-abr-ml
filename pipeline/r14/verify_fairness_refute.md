# Verifier (refute lens) for audit section 1, Fairness of the comparison

Scratch: /tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/vfr/ (boot1.py, probe_rp9.out, abandon.js).
All reads were on allowed paths (p8_runs, p9_runs/r9i dev6, look.json, code, reports). Nothing sealed opened.

## fairness-1  (auditor: high) -> holds=true, re-rated MEDIUM, narrowed to RobustMPC
Ran: re-derived every grid point of tune8 (p8_runs/tune8*/dev6_0_1500.jsonl): RobustMPC h3/mu16/lowest stalled 2.73%, h8/mu16/own 1.20%;
MPC h3/mu32 11.93% vs h8/mu24 4.60%; BOLA bt6 2.40%, bt12 2.00%, bt15 1.53% (QoE 11.46 / 10.94 / 6.28). Numbers match.
Re-ran the project's bootstrap (common.clustered_bootstrap, seed 13050, 1238 clusters, r9i 5-seed mean vs the grid points):
- vs robustmpc h3 (frozen): all pass p0.0001.
- vs robustmpc h8/mu16/own: stall_count +0.0035 p0.148, stalled +0.0029 p0.169 (miss), rebuffer p0.047. Reproduced exactly.
- vs bola bt12 and bt15: ALL stall tests pass (bt15 stalled p0.022, stall_count p0.012). vs mpc h8/mu24: all pass p0.0001.
Counter-evidence: (a) the claim is false for BOLA and MPC (finding says "RobustMPC/BOLA/MPC"); only RobustMPC h5/h8 is a problem.
(b) The ML is r9i under physics v4, NOT the registered r11c under v5; the finding extrapolates (not verified for r11c).
(c) Tuning criterion is disclosed: tune8.py:2, PARTB8_REPORT.md:84 "tuned on dev6 by pooled linear QoE", FINAL_REPORT_2026.md:107-108 "their
standard player, not their best possible configuration", LEDGER P8-A-audit (line 175) "BOLA and RobustMPC (tuned on QoE) have about half the ML's stalls at -0.85 QoE".
(d) The stall-conservative RobustMPC loses 0.65 QoE (10.76-10.82 vs 11.41) and the ML beats it by +1.5 QoE: it is a different operating point,
the ML Pareto-dominates; tuning on the primary metric is the standard choice.
Residual real point: the stall tests vs RobustMPC are configuration-dependent; the paper must say "at QoE-tuned settings".

## fairness-2  (auditor: high) -> holds=true, re-rated MEDIUM
Fetched dash.js v4.7.4 AbandonRequestsRule.js (raw.githubusercontent, saved as scratchpad vfr/abandon.js). Confirmed: line `if ( bufferLevel > stableBufferTime ) return switchRequest;`,
the test `estimatedTimeOfDownload < segmentDuration * abandonMultiplier || quality === 0`, minLengthToAverage + graceTimeThreshold gates, refetch quality from
`measuredBandwidthInKbps * bandwidthSafetyFactor`, and `if (bytesRemaining > estimateOtherBytesTotal)`. dash.js has NO "projected - k > left" buffer test.
abandon.py:89-97 has it (`if projected > ABANDON_MULTIPLIER * seg_s and projected - k > left:`), refetch by `sizes[r] / (SAFETY * est) <= room`.
Counter-evidence: the rule as implemented is specified exactly (stall-projection condition included) in PREREG4.md:60-71 section 3.6 and the abandon.py docstring
(lines 5-8), so the deviation is not hidden, only the label "dash.js AbandonRequestsRule semantics" is loose. Direction is mixed, not "more lenient":
dash.js skips above 12 s buffer (A1 can abandon there) but abandons at 7.2-12 s buffer where A1 waits; unmeasured. Wording defect real; effect unknown.

## fairness-3  (auditor: high) -> holds=true, re-rated MEDIUM
Re-ran probe_rp9.py 20 fugu (20 windows, allowed): TTP pred/actual 0.987 / 0.875 / 0.781 / 0.797 (n 148/129/117/497), identical to the finding.
Re-ran probe_ttp_dr.py 20: 1.028 / 0.986 / 0.780 / 0.856. p13/tcp_stats.json size_pkts q99 2163.3, max 6924.5; fugu_ttp.meta.json data "Puffer TRAIN 2022-01-01..14".
look.json: stalled diff vs fugu +0.0639 (confirm13), +0.0944 (test13), qoe +8.89/+8.52: verified.
Counter-evidence: R13_DESIGN.md:55-58 and LEDGER line 384 already disclose the 25% under-prediction on chunks >3000 packets and the training data (14 days Jan 2022), so
it is not hidden. Fugu in the probe stalls in 10% of windows, the same as BBA, and its QoE loss (4.43 vs 12.1) is dominated by 30 switches/window of its SSIM objective, so the share of the
stall/P.1203 wins attributable to the TTP bias is not shown (20 windows, rung choice is conditional on the bias: selection effect). "Will persist in the browser" is inference, not verified.
Real residual: ladder mismatch (top rungs outside Puffer's chunk-size range), no retraining on this ladder, and the "mostly a data mismatch" attribution rests on one alternative (goodput delivery rate).

## fairness-4  (auditor: high) -> holds=true, re-rated MEDIUM
look.json (allowed): qoe_lin vs mpc +0.3232 (confirm13), +0.4631 (test13); vs fugu +8.89/+8.52. p11_runs/t15_rp9/full_rp9.json units.mean.comparators.ttp_mpc qoe_lin +0.0697 p0.0001. PARTB8:1064 +0.068; :812-814 RP9 +0.0130 p0.107.
Counter-evidence: the exclusion is stated with reason before any data (R13_DESIGN.md:14-16 "stand-ins for Fugu", owner's LEDGER decision 2026-10-30); the same candidate r11c was
tested against TTP-MPC in registered RP10 and PASSED (QoE +0.068, FINAL_REPORT_2026.md:86), so "no longer tested" is wrong for the project record; it is only absent from RP13/R13 looks.
Real residual: the R13 primary QoE test is much easier than RP10's (nearest comparator +0.32/+0.46 vs +0.068) and no linear-objective Fugu-like planner is in the R13 pool; Fugu's QoE loss is the objective conflict, not a QoE win.

## fairness-5  (auditor: medium) -> holds=true, re-rated LOW
PARTB8_REPORT.md:660-689 has the dev6 ablation table (comparators + ML trigger) and states "most of PREREG9's win comes from the abandonment rule... fair statement"; FINAL_REPORT_2026.md:71 and 103-108 (section 5, "The ML is a system") repeat it.
`ls p9_runs p10_runs p11_runs p13_runs | grep -i abl|trig` -> abl9i, fb_p0_otrig*, trigeval_abandon10.log only (no v5/R13 arm). claim13.py:31 SECONDARY = {ssim_qoe, ssim_var_db}: confirmed.
The asymmetry is not in the title/line 1 but is in a dedicated section 5 and in the PARTB8 text; the missing piece is a registered arm, a design choice (task 6 of the audit covers the ablation).

## fairness-6  (auditor: medium) -> holds=true, re-rated LOW (direction is conservative for the ML)
player.html:134-139 "decide first, then wait"; fugu13.py:233-236 min(buffer, cap-segment) for Fugu's DP; fugu13.py:286-288 BBA `buf = min(max(state.buffer_s,0), cap)` (raw); classics.py:144 BOLA `n_buf = state.buffer_s / segment`. Confirmed.
Re-ran probe: BBA decision-time buffer qoe 12.1093 bitrate 13.4036 switches 10.75 p1203 4.1004 stalled 0.10 abandons 1.30; send-time buffer qoe 8.1603 bitrate 8.9791 switches 6.95 p1203 4.0798 stalled 0.10 abandons 1.25. Exact.
But rebuffer_s is identical (0.4511) and stalled identical (0.10): the probe does NOT show the decision-time BBA is "more stall-prone"; it shows a higher-QoE, higher-P.1203, higher-SSIM BBA, i.e. a harder opponent
for the ML's QoE/P.1203/SSIM-NI tests. The choice therefore does not flatter the ML. Whether Puffer's BBA sees up to 13 s at send is not verified (no Puffer client source read). Undisclosed, fidelity issue only.

## fairness-7  (auditor: medium) -> holds=false (largely handled), severity LOW
pensieve.py:1-8 and pensieve4_train.py:2-9 confirm re-implementation, 5000x4, TRAIN positions. But AUDIT_2026-10-20 A4/A6 already flagged the A1 mismatch and pipeline retrained Pensieve under A1
(abr/training/pensieve8.py, 5 seeds); p8_runs/comparators8.json pooled_qoe_lin: pensieve8 s0..s4 = 11.42/11.34/11.10/11.19/11.19 vs PREREG4 checkpoint 11.825, and the pre-stated rule
(comparators8.json "rule": max pooled linear QoE on dev6) kept the checkpoint. So the A1-trained variant was tried and was weaker. R13_DESIGN.md:20 says "the PREREG4 checkpoint trained on Puffer traces", an accurate provenance. Only v5 retraining is untried.

## fairness-8  (auditor: low) -> holds=true, LOW
dash.js v4.7.4 BolaRule.js: line 463 `if (quality > bolaState.lastQuality && quality > qualityForThroughput)`; 99 `bufferTime = Math.max(stableBufferTime, MINIMUM_BUFFER_S + MINIMUM_BUFFER_PER_BITRATE_LEVEL_S * bitrates.length)`; classics.py:151-154 unconditional min(best_r, cap) with an in-code rationale. The
deviation is partly documented in the code comment; the paper wording "as dash.js runs it" is loose. Direction (conservative for BOLA) agrees with the auditor.

## fairness-9  (auditor: low) -> holds=true on the docstring, risk REFUTED, severity LOW
No tests/test_tcpinfo.py exists (realplayer13/tests has only two parity tests); tcpinfo.py:4 cites it. I ran a 5 MB loopback transfer with a drain thread: bytes_acked 5000000.0 exactly (offset 120), delivery_rate_Bps 676183152 (offset 160), cwnd 28, rtt_us 1079.
Offsets match linux/tcp.h struct tcp_info (unacked 24, sacked 28, lost 32, retrans 36, rtt 68, snd_cwnd 80, bytes_acked 120, min_rtt 148, delivery_rate 160). rp13_machine_setup.sh:18 does a loopback check asserting cwnd>0. So the feared silent garbage is not supported; only a dangling docstring reference.

## fairness-10  (auditor: low) -> holds=true on sample size, the "contradicted" part is weak, severity LOW
LEDGER line 384 "QoE 4.56 vs 4.36 own (30 windows)" and R13_DESIGN.md:83-84 confirmed. R13_DESIGN.md:78-79 "can only flatter Fugu's predictor" concerns information quality of the estimate; the probe's bias is predictor/data mismatch and persists with
a goodput-based delivery rate, which does not contradict "flatter" (a real app-limited TCP would be no better). Fugu's QoE (~4.4 vs ML 13) makes the startup choice immaterial to any test outcome.
