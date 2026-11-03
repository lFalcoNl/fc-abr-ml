# Verifier (reproduce lens) for audit section 1, Fairness of the comparison

Scratch: /tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/vfrep2/ (f1_grid.py, f1_boot.py, f3_sizes.py, f4.py, f9.py, f10.py,
probe_rp9.py/.out, probe_ttp_dr.py/.out, dl/ = dash.js v4.7.4 AbandonRequestsRule.js, BolaRule.js, Settings.js fetched from raw.githubusercontent).
Only allowed paths were read (p8_runs tune8*, p9_runs/r9i dev6, p11_runs/t15_rp9 + p10_runs/comps_f0.5 rp9 week (burned), look.json of confirm13/test13, code, reports, LEDGER).
No sealed rows opened. Simulator runs: 20 windows each (rp9 burned week).

## fairness-1: reproduced (severity high -> medium: narrowed)
- Recomputed every dev6 grid mean from the 7 tune8* jsonl files (1500 windows each): robustmpc h3/mu16/lowest stalled 2.73% (3rd most of 18; only h3 mu16/mu24 "own" higher), h8/mu16/own 1.20%;
  mpc h3/mu32/lowest 11.93% (QoE 12.039, the max QoE) vs h8/mu24/lowest 4.60%; bola bt6 2.40% (most of 10), bt12 2.00%, bt15 1.53%. Max-QoE rule: tune8.py:76-81 and comparators8.json labels match.
- Bootstrap: common.clustered_bootstrap, seed 13050, 1238 recording clusters, r9i 5-seed mean (p9_runs/r9i/dev6) vs the grid rows (same window names asserted):
  vs robustmpc h3/mu16/lowest (frozen): all six superiority tests p 0.0001, 0/30 per-seed misses.
  vs robustmpc h8/mu16/own: qoe +1.5048; rebuffer_s +0.0116 p0.0473; stall_count +0.0035 p0.1483 MISS; stalled +0.0029 p0.1686 MISS; longest_stall p0.031; 15/30 per-seed misses.
  vs h8/mu16/lowest: 10/30 misses (stall_count p0.111, stalled p0.125); h5/mu16/own: 9/30 misses. All numbers equal the finding.
- Narrowing found: vs MPC h8/mu24 and vs BOLA bt12/bt15 every stall test still passes (bt15 stall_count p0.0117, stalled p0.0224); vs mpc h3 all pass. Only RobustMPC (h5/h8) breaks.
  So "holds for RobustMPC/BOLA/MPC only at QoE-tuned settings" is true for RobustMPC only. Also the ML used is r9i under physics v4 (the only 5-seed rows on dev6), not registered r11c/v5: not verified for r11c.
- test13 look.json (seed_13050): weakest test s3 robustmpc stall_count p 0.0313 (diff 0.0093); next s0 robustmpc stall_count 0.0104. Reproduced.

## fairness-2: reproduced (high)
- abr_v2/src/abr/eval/abandon.py:89-97: `if projected > ABANDON_MULTIPLIER * seg_s and projected - k > left:`, refetch `sizes[r] / (SAFETY * est) <= room`; realplayer13/player.html:75-77 identical.
- dash.js v4.7.4 AbandonRequestsRule.js (own fetch): line 84 `if ( bufferLevel > stableBufferTime )` return; 116 `estimatedTimeOfDownload < segmentDuration * abandonMultiplier || ...quality === 0`;
  123 `getQualityForBitrate(mediaInfo, measuredBandwidthInKbps * bandwidthSafetyFactor)`; 128 `if (bytesRemaining > estimateOtherBytesTotal)`; no `projected - k > left` buffer-stall test. Settings.js: stableBufferTime 12, abandonMultiplier 1.8, minLengthToAverage 5, graceTimeThreshold 500, bandwidthSafetyFactor 0.9.
- Wording claims: PREREG4.md:65 "dash.js's AbandonRequestsRule semantics", abandon.py:1, FINAL_REPORT_2026.md:71,107, PARTB8_REPORT.md:440 ("dash.js AbandonRequestsRule") confirmed.
  AUDIT_2026-10-20.md:177, R13_DESIGN.md:27-28, PREREG_R13.md:30 say only "rule A1"/"player's standard abandonment rule", not "dash.js": the "every protocol and report says as in dash.js" is slightly overstated. PREREG4.md:66-71 specifies the actual rule exactly, so the deviation is documented, only the label is loose.
- Direction of the net effect unmeasured (not verified).

## fairness-3: reproduced (high)
- p13/tcp_stats.json size_pkts_q50_q99_max [439.9, 2163.3, 6924.5]. Real ladder sizes from Config().ladder.real_sizes (8 rungs x 60 segments), /1500 B: rung 5 1948-2161 (all <= 2163), rung 6 3232-3591, rung 7 5211-5772 pkts. Matches.
- Ran probe_rp9.py 20 fugu (physics v5 + A1, SimTCP; 891 chunks): pred/actual 0.987 (n148), 0.875 (n129), 0.781 (n117, rung 6), 0.797 (n497, rung 7); no chunks in 2200-3000. Fugu: qoe 4.4272, switches 30.2, p1203 2.918, stalled 0.10, abandons 1.45. Identical.
- Ran probe_ttp_dr.py 20 (goodput delivery_rate; 890 chunks): 1.028, 0.986, 0.780, 0.856. Bias persists but rung 7 is -14%, not -20%: the "20-22%" holds for SimTCP; with goodput it is 22% and 14%.
- fugu_ttp.meta.json data "Puffer TRAIN 2022-01-01..14"; puffer13.py:41 PER_DAY = 72000; upstream ttp.py:33-35 (copy in scratchpad fairness/upstream) CL_MAX_DATA_SIZE 1e6, CL_DISCOUNT 0.9, CL_MAX_DAYS 14 (the repo has no ttp.py; the finding's "ttp.py:33-35" is the upstream file).
  grep of fugu13.py/specs13.py for bias/correct/calib: no correction. LEDGER line 384 and R13_DESIGN.md:51-53 disclose the ~25% under-prediction (1.30 vs 1.66 s), so disclosed, not corrected.
- look.json stalled diff vs fugu +0.0639 (confirm13), +0.0944 (test13): reproduced. "Will persist in the browser" and "mostly data mismatch" are inference (not verified).

## fairness-4: reproduced (high)
- Re-derived from rows: p11_runs/t15_rp9/rp9.jsonl (ML = r11c per cand_r11c.json, 5-seed mean) vs p10_runs/comps_f0.5/rp9_0_3000.jsonl, 3000 windows, 2309 clusters, clustered_bootstrap: ttp_mpc +0.0697 p0.0001; ttp_mpc6 +0.0745; mpc +0.3188; robustmpc +0.9151; bola +0.7592; pensieve +0.4532. ML mean 13.696. Equals full_rp9.json.
- PARTB8_REPORT.md:785,811 (+0.0130, p 0.1068) and :1064 (+0.068) reproduced. R13_DESIGN.md:14-15 "TTP-MPC and TTP-MPC6 leave the pool" confirmed.
- look.json mean unit: qoe_lin vs mpc +0.3232/+0.4631 (nearest; pensieve +0.4347/+0.541), vs fugu +8.8911/+8.5176; bitrate vs fugu +3.71/+3.45; ssim_qoe vs fugu -0.2934/-0.1442 p 1.0. LEDGER line 385 Fugu QoE 4.71 vs 13.70. p13/ssim_ladder.json top-rung steps 0.50, 0.47 dB. Fugu switches 30.2 of ~49 chunks (probe).
- "An order of magnitude easier" is 4.6-6.8x vs RP10's +0.068 (and ~25x vs RP9's +0.013); direction and size otherwise right.

## fairness-5: reproduced (medium)
- PARTB8_REPORT.md:660-689: ablation on dev6 (r9i, trigger threshold 0.24, "193 of 288"). `ls p10_runs p11_runs p13_runs | grep -i abl|trig` -> trigeval_abandon10.log only; p9_runs has abl9i, fb_p0_otrig0/05 (v4, r9i). claim13.py:31 `SECONDARY = {"ssim_qoe": True, "ssim_var_db": False}`; control.py:77-79 `if "abandon" not in spec: return None`; player.html:148 `d.rule === "ml"`.
- FINAL_REPORT_2026.md:1 title "beats six ABR algorithms..." has no asymmetry clause; :71 and :103-108 disclose it. PREREG_R13.md has no A1/own-rule mention in sections 3-5 (grep: only lines 16, 24, 30). Confirmed.

## fairness-6: reproduced (medium); one parenthetical not supported
- Code: player.html:134 "decide first, then wait"; simulator.py:154-160 wait after decide; comparators8.py:33-37 start_buffer; fugu13.py:233-236 min(buf, cap - segment) for the DP, :286-287 BBA `buf = min(max(state.buffer_s, 0.0), cap)` raw; classics.py:145 BOLA raw buffer; linear_bba.cc:21-22 and 55-59; linear_bba.hh reservoirs 0.2/0.8; ws_client.hh MAX_BUFFER_S 15.
- Ran probe_rp9.py 20: BBA decision-time buffer qoe 12.1093 bitrate 13.4036 switches 10.75 p1203 4.1004 stalled 0.10 abandons 1.30; send-time buffer qoe 8.1603 bitrate 8.9791 switches 6.95 p1203 4.0798 stalled 0.10 abandons 1.25. Exact.
- Not supported: "more stall-prone on stalls": rebuffer_s 0.4511 and stalled 0.10 identical in both arms; the decision-time BBA is the stronger (higher QoE/SSIM) opponent. Whether Puffer's server decides at send with <= 11 s buffer: not verified (send condition not in the upstream files I have).
- test13 ssim_db vs BBA -0.1455 (NI margin 0.2), p1203 vs BBA +0.0533 (test13), +0.028 (confirm13). R13_DESIGN.md has no mention of which buffer BBA sees (grep): undisclosed.

## fairness-7: key facts reproduced (medium -> low)
- pensieve.py:1-8 ("faithful re-implementation trained IN THIS substrate"); pensieve4_train.py:2-9 (physics v4, 5000 updates x 4 episodes, TRAIN positions 0..8999, val 9000..9499); p4_models/pensieve_puffer.json physics v4, best_update 3000; pensieve_rl.py:81,100 simulate without abandon (AUDIT_2026-10-20.md A4:101-116 says the same). TRAIN = 2022-01-01..14 (puffer.py:43). comparators8.json "pensieve": "p4".
- dev6 recomputed: pensieve_p4 qoe 11.825 stalled 10.20%; pensieve8 (A1-trained) s0-s4 qoe 11.10-11.42, stalled 17.7-21.9%. Reproduced.
- Not reproduced as stated: "stalls 2-4x more than MPC in every look". Stalled-window share: Pensieve is BELOW MPC (dev6 10.2 vs 11.93%; rp9 5.5 vs 5.9%; confirm13 0.0645 vs 0.0745 diff; test13 0.0864 vs 0.0974). Stall_count: Pensieve/MPC = 2.3x (rp9 0.269 vs 0.115), 2.1x (test9 0.274 vs 0.131), about 1.4x (confirm13) and 1.8x (test13) using ML-diffs. QoE below MPC: true in all (rp9 13.243 vs 13.377; confirm13 +0.4347 vs +0.3232 ML margins; test13 +0.541 vs +0.463).
  Also an A1-trained variant was tried and was weaker on QoE (kept p4 by the pre-stated rule): the hardening arm is partly done; only v5 retraining untried.

## fairness-8: reproduced (low)
- classics.py:151-154 `return min(best_r, self._throughput_cap(state))` with comment "applied unconditionally as the deployed rule does"; classics.py:113-118 gp/vp from n_target = buffer_target_s/seg (bt6).
- dash.js v4.7.4 BolaRule.js (own fetch): 462-467 `if (quality > bolaState.lastQuality && quality > qualityForThroughput) { quality = Math.max(qualityForThroughput, bolaState.lastQuality)`; :99 `bufferTime = Math.max(stableBufferTime, MINIMUM_BUFFER_S + MINIMUM_BUFFER_PER_BITRATE_LEVEL_S * bitrates.length)`; :106-107 gp, Vp; 10 + 2 x 8 = 26 > stableBufferTime 12 (Settings.js). Reproduced. Direction (conservative for BOLA) is judgement.

## fairness-9: reproduced (low)
- tcpinfo.py:4 cites tests/test_tcpinfo.py; `find /home/user/fc-abr -name 'test_tcpinfo*'` -> nothing; realplayer13/tests = test_abandon11_parity.py, test_abandon13_parity.py only.
- My own loopback (8 MB with drain thread, f9.py): cwnd 30, rtt_us 326, min_rtt_us 9, delivery_rate_Bps 1.77e9, bytes_acked 8000000.0 == bytes sent: the 64-bit offsets 120 and 160 are right on this kernel (6.18.44). So the missing test is real, the feared garbage is not supported here (workers' kernels not verified). rp13_machine_setup.sh:18 asserts only cwnd > 0.

## fairness-10: reproduced (low)
- LEDGER line 384 "(30 windows)", "60 rp9 windows"; R13_DESIGN.md:79 "can only flatter Fugu's predictor", :83 "4.56 against 4.36 ... 30 RP9-week windows"; tcp_stats.json inflight_zero_share 0.972, inflight_over_cwnd 0.0.
- My 20-window re-run (f10.py): Fugu own-startup qoe 4.234 (se 0.478) vs lowest 4.427 (se 0.445): same sign, difference 0.19 well inside one SE of a window mean. Probe ratios 0.78/0.80 (SimTCP) and 0.78/0.86 (goodput) for rungs 6-7: the "0.78-0.80 under both" is 0.78-0.86 for goodput. Whether the browser's real TCP_INFO helps or hurts: not verified (judgement; sign unknown).
