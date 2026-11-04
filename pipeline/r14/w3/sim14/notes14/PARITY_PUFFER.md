# Released Puffer arms (released_fugu, released_robustmpc) in sim14 vs W1's browser (development only)

Tolerance: fixed in pipeline/LEDGER.jsonl (line "parity of the released Puffer arms in sim14 vs W1's browser"), read before any browser row.
Code: parity_puffer14.py; results/parity_puffer_summary.json, results/parity_puffer_rows.jsonl (per-window rows). sim14, first-download model OFF.

## Inputs identical (checked against origin/claude/r14-w1-pilot-3, the sim's base worktree = fc-abr-fable 87099187)
git tree ids equal: third_party/puffer-models (TTP bbr-20220115-1) 023c4d02; third_party/StanfordSNR (puffer@7694567) 323ff9b3; third_party/puffer_shim
8622803d; pipeline/r14/released14.py (adapter, sha256 f97020c7..) 6ccc61ea; third_party/manifest14.json 9f599bf8; abr_v2/src acfd58b7.
SSIM: released_l14/ssim_table.json sha256 fe90b2f6.. == W1's pipeline/r14/media/ssim_table.json. W1's browser feeds media_spec.json["ssim"] (index) and the sim
feeds 1-10^(-ssim_db/10) of the table: max |diff| 1.6e-6 (rounding of the dB table). Sizes: media_spec.json sizes_bytes == ladder14.SIZES_BYTES (max diff 0 B), 76 segments.
Not checked: the compiled shim binary of W1's runner (same sources, W1's replay parity reports 0 disagreements for its own offline replay).

## Window rule
First 40 RP13 windows in branch order (K = 0..13) then position order of pilot_rp13_K.jsonl, not in the first dash.js set (all rows of branches 8-12), the calibration
set, or the second (first-download) set, both slots present. Only pilot_rp13 files opened; no rp9 row read (branch 6 holds only an rp9 file, branch 1 does not exist).
RESULT: only 10 such windows exist now (branch 3: 150, 850, 1550, 2250, 2950, 3650, 4350, 5050, 5750; branch 7: 5950), NOT 40. The parity is therefore underpowered; rerun
the script on a LOGDIR with more branches when W1 delivers (resumable, same rule).

## Result (10 windows, 490 decisions k=1..49 per arm; browser/sim rung of the first request of k = extra.decisions)
| arm | first rung | agreement (>= 90%) | Yin QoE sim [browser CI] | rebuffer | mean VMAF | startup sim / browser (desc.) |
| robustmpc | 100% (rung 0) pass | 85.7% FAIL | 4634.6 [4589.4, 4764.1] in | 0 / degenerate (0,0) | 95.81 [95.82, 96.12] out (by 0.02) | 0.06 / 0.62 s |
| fugu | 100% (rung 0) pass | 98.2% pass | 4852.9 [4799.1, 4823.9] OUT | 0 / degenerate | 96.29 [96.27, 96.29] in | 0.06 / 0.62 s |
Overall: FAIL for both arms against the fixed tolerance (robustmpc: agreement and VMAF; fugu: Yin QoE).  Window-bootstrap CIs on 10 windows (percentile, seed 14).

## Where they diverge and why
Sim and browser diverge at decision k=1 in 9/10 windows (robustmpc) and 8/10 (fugu); after that Fugu re-agrees (7 from k=2); RobustMPC stays below the sim until about k=4-7.
Cause = first-download physics (sim first-download model is OFF by the instruction): the browser's chunk 0 (29 kB, rung 0) is sent on a cold connection (cwnd 12, TCP slow
start): its measured throughput is far below the link's. RobustMPC's harmonic mean over the last 5 samples carries this low sample for ~5 decisions, browser picks 1-5, sim 4-7
(sim - browser = +1..+4: 65 of 70 disagreements; -4..-1: 5). Same effect as the dash.js k=1 divergence in PARITY.md.
Fugu TCP_INFO inputs differ (likely cause of its k=1 miss): the browser's Fugu reads the server socket's real TCP_INFO (RealTCP: server log 'tcp', reading taken when chunk k's
request arrived; live/latest for the chunk being chosen); sim14 gives SimTCP (trace-derived). For chunk 0 the browser's reading is delivery_rate 9-90 pkts/s, cwnd 12 (cold),
the sim's 1.8k-28k pkts/s, cwnd 200-4000; at k=1 the browser's delivery_rate 150-4600 pkts/s. Median sim/browser over all 500 readings: delivery_rate 1.04, cwnd 1.38,
min_rtt 0.92, rtt 0.78; in_flight is 0 in every browser reading and 0 in the sim at the first chunks (sim in_flight = ratio x cwnd, nonzero later: not compared by ratio).
Browser picks rung 3-6 at k=1 where the sim picks 7 (sim - browser +1,+2,+4: 9 diffs). So Fugu's disagreement is input mismatch at the cold start, not logic.
Metrics: Fugu's Yin miss is startup: browser 0.62 s (first frame after play request; incl. page overhead) vs sim 0.06 s; with the browser's startup substituted the sim's Yin
mean is 4819.0 (inside [4799.1, 4823.9]). RobustMPC with browser startup: 4600.8 (below its CI). Played rung also differs by dash.js fast-switch re-downloads (browser_redownloads: 73 robustmpc,
9 fugu); the sim has none. Decision == first request in all browser rows (0 mismatches).

## Rerun on claude/r14-w1 0d72ff58 (realdash14/results/pilot, 12 branches, 102 RP13 windows)
Identical files to the pilot-branch copies (cmp equal for K=0,3,7,13): 92 of the 102 windows lie in earlier sets; the same 10 are eligible, results identical
(results/parity_puffer_v2_summary.json). Still FAIL; still 10 < 40 windows.

## Fresh 40-window batch (claude/r14-w1 62ab8a4e realdash14/results/parity40/parity40_{0..3}; positions 25+50j, notes14/puffer_parity_batch40.json)
Results: results/parity_puffer_b40_summary.json / _rows.jsonl.  40 windows, 1960 decisions per arm, first 50 indices, sim14 first-download model off, no tuning.
robustmpc: first rung 100% pass; agreement 81.9% FAIL; Yin 4315.9 [3986.6, 4640.8] in; rebuffer 0.0 [0.0, 0.0067] in; VMAF 93.97 [91.66, 95.67] in; startup sim 0.10 / browser 0.73 [0.64, 0.82].
fugu: first rung 100% pass; agreement 95.3% pass; Yin 4616.8 [4098.3, 4799.2] in; rebuffer 0.0008 [0.0, 0.0159] in; VMAF 95.06 [92.83, 96.25] in; startup 0.10 / 0.77 [0.68, 0.86].
Divergence: decision k=1 in 37/40 (robustmpc) and 32/40 (fugu) windows; sim higher (+1..+7) in 91% of RobustMPC disagreements; cause as above (cold chunk 0, SimTCP vs real TCP_INFO).
