# R20g (design fix G1) simulator check: rules and run ledger (/home/user/r20_work/cand20)

Written 2026-11-13 06:16:04 UTC (machine clock), BEFORE any run of an r20g overlay. Basis: DECISIONS.md 2026-11-13 08:09 (G1 definition),
/home/user/r20_work/pilot2/NORMAL_STALL_DIAG.md section 6, plan /home/user/main-wt/pipeline/r20/R20_CANDIDATE_PLAN.md section 4.2 (unchanged).

## Rules
1. G1 is a new off-by-default lever in a new module `variants/r20g.py` (family R20g, overlays `variants/configs/r20g/`), built on the unchanged
   `variants/r20.py` (sha256 a1a453ae...). R19n (4c6f982e), R15 (b92fedba) and r20b_5 (2b414315) are unchanged (checked after adding r20g).
2. The only G1 value is f = 0.9 (dash.js abr.bandwidthSafetyFactor of the harness). No other value is run.
3. Identity overlays (not settings): `gi_off` (r20b_5 keys, no g1) and `gi_dry` (g1 f 0.9, apply false: counters only) must give 0 differing
   rows against round-1 r20b_5_A on the 200 ids of ids_identA200.txt (tools2/cmp2.py) before the r20g runs.
4. r20g: one full run on half A and one on half B (2 processes). Each run is logged here (row appended by go3.sh) before its score is read.
5. Pass (fixed now): every line of plan 4.2 against R19n on half B (tools/crit.py, registered p99 form), and the same-sign condition of 4.1 on
   half A. R20b stays the candidate unless R20g passes. Reported alongside: paired comparison vs r20b_5 (round-1 rows), B-unseen, vs R15.
6. Estimator: score_variant.py --b 10000 --seed 20050 and tools/tails.py (sc.sh).

Module hashes at the time of writing: r20g.py 01648eaa41d479d4d6882808ee27b5a7b32b1bca83b84d0a36eaca69d3e55bb6, named.py (1 import + 1 tuple entry
added for r20g) 54a579fb5a7644462287a061e902d92fd0289ba7c779ac55bfb510828e3735ae. Tree hashes: r20g 7c18f251, gi_off 59b3bee1, gi_dry 9880dff6.
Runner: run_variant3.sh = run_variant2.sh with tools3/run_ml_g.py (same rows; writes G1 counters per window to OUTDIR/g1stats/).
Pre-run diagnostic (not a scored run, no metric read): tools3/replay_g1.py on window 3900 only (the pilot-2 stall window, half A) to check that
the lever runs; the 3-path value rows equal the 4-path rows at all 196 checked calls.

## Ledger

| # | time (UTC) | config (tree hash) | ids | command | purpose |
|---|---|---|---|---|---|
| 1 | 2026-11-13 06:16:12 | gi_off (59b3bee1) | @ids_identA200.txt | `./run_variant3.sh gi_off @ids_identA200.txt runs3/ident_gi_off 2` | identity: r20g module, no g1 key, must equal r20b_5 |
| 2 | 2026-11-13 06:17:46 | gi_dry (9880dff6) | @ids_identA200.txt | `./run_variant3.sh gi_dry @ids_identA200.txt runs3/ident_gi_dry 2` | identity: g1 f 0.9 apply false (dry), must equal r20b_5 |
Identity rows 1-2 (not settings): 0 of 200 half-A rows differ from round-1 r20b_5_A rows for both gi_off and gi_dry (tools2/cmp2.py); gi_dry wrote G1 counters for 200 of 200 sessions.
| 3 | 2026-11-13 06:19:29 | r20g (7c18f251) | A | `./run_variant3.sh r20g A runs3/r20g_A 2` | R20g half A: one full run (fit half; same-sign check) |
| 4 | 2026-11-13 06:40:56 | r20g (7c18f251) | B | `./run_variant3.sh r20g B runs3/r20g_B 2` | R20g half B: one full run (check against plan 4.2) |

**Read-out (scored after rows 3-4 had finished; 2026-11-13).** r20g half B: plan 4.2 fails one line, slow mean VMAF +0.088 [+0.064, +0.112] (needs >= +0.15);
every other line, the 16 comparator guards and the half-A same-sign condition pass (slow QoE +4.15 %, share -0.48 pt, stalls -0.038, VMAF p5 -0.340,
switches +0.33; normal stalls +0). Under rule 5 **R20b stays the candidate**. G1 binds at 4.1 % of in-force slow decisions and 0.04 % of normal decisions (half B).
Result file: R20G_RESULT.md. Chunk work files rv_dc8665f089, rv_783ca60e99, rv_4bf843fbdc, rv_ec2641a7b8 kept (about 17 MB).
