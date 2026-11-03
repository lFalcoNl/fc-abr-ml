# T1: real-browser trigger recalibration on the burned RP13 data — ANALYSIS + PLAN, no training

Read pipeline/r14f/briefs/resume/COMMON_R.md first. Tag: t1trig. Output: pipeline/r14f/T1_trigger_analysis.md plus any
dataset-building code under pipeline/r14/trigger_recal14.py (new file; may be run) and a LEDGER hypothesis DRAFT (in the report,
not appended: the coordinator appends it before any training run).

Why: the ML (r11c) wins in the simulator but in the real browser its learned abandonment trigger fires about twice as often as in
the simulator (AUDIT_R14F.md:1146: 1.031 vs 0.471 abandons per window in the pilot; LEDGER:389 "4x more abandonments"), which costs
P.1203/bitrate (refetch at rung 0) and leaves stall margins thin. RP13 (registered look, FAIL 58/60 on 4900 windows: failed
p1203 vs BBA +0.0032 p 0.209 and stall_count vs RobustMPC +0.0033 p 0.074) confirmed the weakness. The owner burned RP13's data
so that the trigger can be recalibrated or retrained on real-browser behaviour. The earlier attempt pipeline/r14/fix_real_trigger.md
(fine-tune on r10b_obs's 10,207 real downloads with per-second checks) was NOT viable: no better frontier than r11c's trigger at
equal false alarms. Read it: do not repeat it, build on it.

Data now open: pipeline/p13_runs/sealed_rp13/shards/m*.jsonl (rows: per window i, per policy 'real' and 'sim' metrics),
m*.logs.jsonl.gz (per window: logs[policy] = {log: per-chunk entries k, decided, rung, bytes, fetch_s, final_s, ttfb_s, abandoned,
abandoned_info, buffer_before_s, decide_s, request_t, end_t; stalls; startup_s; t_end; dropped; server: per-segment TCP_INFO at
arrival (cwnd, rtt, delivery_rate, bytes_acked); link}), rows_final.jsonl (4900 windows x 7 policies real+sim). Also
realplayer11/runs/r10b_obs* (per-second observe-only checks) and pipeline/r14/results_real_trigger/* (its dataset, offline grids).
First establish EXACTLY what the RP13 logs contain (is there per-second progress anywhere, e.g. in abandoned_info or server
entries? if not, say so plainly: then per-chunk outcomes are what we have).

Do:
1. Inventory and schema (file:line of the writer in realplayer/realplayer14 harness/session.py/play.py for each field).
2. Measure, per window, the ML's real vs simulated abandons (rows 'real' vs 'sim' 'abandons' and the logs), stalls, p1203, bitrate:
   the browser-vs-simulator shrinkage per metric for ML and for each comparator (paired by window), and where the ML's extra real
   abandons happen (chunk index, rung, buffer_before_s, ttfb_s, fetch_s/expected, TCP_INFO at arrival). Classify each real ML
   abandon as useful (the continued download would have stalled: estimate from the comparators' downloads of the SAME chunk in the
   same window and link, since all 7 policies play the same window) or false alarm. Report the false-alarm share and its cost.
3. Candidate recalibrations, cheapest first: (a) threshold/persist re-fit on real outcomes with window-level CV (the x1.5 thr_scale,
   persist, min_k, guard in abr_v2/src/abr/eval/abandon11.py condition11; spec pipeline/p11_specs/cand_r11c.json); (b) adding
   TCP_INFO features at request time (the D4 experiment pipeline/r14/exp_tcpinfo_planner.py is the coordinator's; do not rerun it,
   read its design); (c) a per-chunk "outcome" model trained on the 4900x6 comparator downloads (real continue outcomes) + ML
   abandons; (d) the planner's buffer policy if the evidence says stalls come from thin buffers rather than from the trigger.
   For each: what data trains it, the exact offline evaluation (window-level CV on RP13 AND on r10b_obs/realplayer11 pilots), the
   expected effect size on RP13's failed tests, hours of work and CPU.
4. Write the LEDGER hypothesis DRAFT for the first candidate: run, data, hypothesis, acceptance rule that is decidable BEFORE any
   result (offline: cross-validated real stall catches at equal or fewer false alarms vs r11c's trigger, with the numeric bar; sim:
   no R14 primary test lost on rp9 vs the pool; browser: a pilot bar), and what happens on a fail (r11c stays).
5. Build (and run, it is data preparation, not a development run) the dataset builder pipeline/r14/trigger_recal14.py that
   extracts the per-chunk table from the RP13 logs into pipeline/r14/results_trigger_recal/rp13_chunks.parquet or .npz with a schema
   note; counts in the report. nice 19, <= 2 processes.
Do not train, do not run the simulator, do not touch RP13's result files. Cite file:line everywhere.
