# R20 candidate dev runs: ledger (/home/user/r20_work/cand20)

Every run is appended here BEFORE its score/comparison is read. Work tree: cand20/tree (copy of simrun/tree + variants/r20.py, configs/r20c, 2 lines in variants/named.py;
configs/r20/r20_off.json and r20_same.json of the r20_params family moved to cand20/removed_from_tree so that the names r20_off / r20_same resolve to the merged module).
R19n identity tree hash in this tree: 4c6f982e (checked with named.tree_sha256 after the merge). Times are UTC of this machine.
Id lists drawn with python random.Random(20050): ids_ident400.txt (100 slow + 100 normal per half), ids_port_fc100.txt (60 slow + 40 normal, half A, from the
forecast author's stored rows), ids_port_rb100.txt (100 slow half A, from design_robust/runs/As), ids_port_qbw100.txt (100 from design_planner/runs/devA).

| # | time | config (tree hash) | ids | command | purpose |
|---|---|---|---|---|---|
| 1 | 2026-11-12 08:02:56 | r20_off (e7891910) | @ids_ident400.txt | `./run_variant.sh r20_off @ids_ident400.txt runs/ident_off 4` | identity: no lever |
| 2 | 2026-11-12 08:04:40 | r20_same (75630a62) | @ids_ident400.txt | `./run_variant.sh r20_same @ids_ident400.txt runs/ident_same 4` | identity: R19n values through set+bufw+lowcap paths |
| 3 | 2026-11-12 08:06:24 | r20a (8fec44b9) | @ids_port_fc100.txt | `./run_variant.sh r20a @ids_port_fc100.txt runs/port_p80 4` | port check vs design_forecast fc_bufw_p80_A |
| 4 | 2026-11-12 08:06:54 | r20b_5 (2b414315) | @ids_port_fc100.txt | `./run_variant.sh r20b_5 @ids_port_fc100.txt runs/port_bufw5 4` | port check vs design_forecast fc_bufw5_A |
| 5 | 2026-11-12 08:07:24 | pc_evt15_l700 (27f0a5ce) | @ids_port_rb100.txt | `./run_variant.sh pc_evt15_l700 @ids_port_rb100.txt runs/port_evt 4` | port check vs design_robust As/rb_evt15_l700 |
| 6 | 2026-11-12 08:08:00 | pc_q_bw (c9a08f9a) | @ids_port_qbw100.txt | `./run_variant.sh pc_q_bw @ids_port_qbw100.txt runs/port_qbw 4` | port check vs design_planner devA/q_bw |
| 7 | 2026-11-12 08:08:48 | r19n, r20a, r20b_5, pc_evt15_l700 (timing only, no rows) | first 2000 decisions on @ids_port_fc100.txt | `cd $W3 && $PY -I tools/latency.py ids_port_fc100.txt 2000 r19n r20a r20b_5 pc_evt15_l700 r19n` | decision latency (3 vs 4 scenarios); r19n repeated last as a drift check |
| 8 | 2026-11-12 08:13:00 | r20a (8fec44b9) | A | `./run_variant.sh r20a A runs/r20a_A 4` | step 2: half A full |
| 9 | 2026-11-12 08:24:18 | r20b_4 (af003a6e) | A | `./run_variant.sh r20b_4 A runs/r20b_4_A 4` | step 2: half A full |
| 10 | 2026-11-12 08:35:45 | r20b_5 (2b414315) | A | `./run_variant.sh r20b_5 A runs/r20b_5_A 4` | step 2: half A full |
| 11 | 2026-11-12 08:48:10 | r20b_5h (34885793) | A | `./run_variant.sh r20b_5h A runs/r20b_5h_A 4` | step 2: half A full |

**Step 2 read-out (2026-11-12 ~09:00 UTC), half A, slow stratum, candidate - R19n (tails.json; 4 settings tried on half A so far: r20a, r20b_4, r20b_5, r20b_5h):**
r20a QoE +6.43%, stalls/session +0.015, any-stall +0.52 pt, VMAF p5 +0.01; r20b_4 QoE +6.44%, stalls -0.077, any-stall -1.17 pt, p5 -0.27;
r20b_5 QoE +8.25%, stalls -0.051, any-stall -0.26 pt, p5 -0.23; r20b_5h QoE +8.26%, stalls +0.034, any-stall +1.43 pt, p5 -0.01.
R20b selection rule (plan section 3): qualifying = stalls <= 0, any-stall <= +0.5 pt, p5 loss < 0.3 -> r20b_4 and r20b_5 qualify, r20b_5h does not (stalls +0.034,
any-stall +1.43 pt); largest slow QoE gain among qualifiers -> **R20b = r20b_5**.
Weights for R20c ("chosen weights (a or b)"; the plan gives no explicit half-A rule, so I apply the R20b-vs-R20a comparison of the R20b kill rule on half A):
r20b_5 is better than r20a by +1.82 points of slow QoE (>= +1%) and by -0.066 stalls per slow session (<= -0.02) -> **R20c is built on the r20b_5 weights**.
Overlays r20c_s (lc_s: hm3 < 1000 kbps, 120 per stall second) and r20c_e (lc_e: level8 < 700 kbps, 15 per stall event) written now.

| # | time | config (tree hash) | ids | command | purpose |
|---|---|---|---|---|---|
| 12 | 2026-11-12 09:04:24 | r20c_s (d0dc3dfa) | A:slow | `./run_variant.sh r20c_s A:slow runs/r20c_s_As 4` | step 3: R20c form, slow half A |
| 13 | 2026-11-12 09:11:02 | r20c_e (1260e49f) | A:slow | `./run_variant.sh r20c_e A:slow runs/r20c_e_As 4` | step 3: R20c form, slow half A |

**Step 3 read-out (2026-11-12 ~09:20 UTC), half A slow (1537), R20c form - weights-only (r20b_5), tails_vs_w.json (6 settings tried on half A so far):**
r20c_s: any-stall -5.20 pt, stalls -0.277, stall time -0.161 s, mean VMAF -0.203, VMAF p5 -1.10 -> NOT eligible (p5 loss >= 0.4 and VMAF loss >= 0.10).
r20c_e: any-stall -1.24 pt, stalls -0.161, stall time -0.087 s, mean VMAF -0.082, VMAF p5 -0.334 -> eligible.
R20c selection rule (larger any-stall reduction among forms with p5 loss < 0.4 and VMAF loss < 0.10) -> **R20c = r20c_e**. R20d is not run (needs the owner's signature).

| # | time | config (tree hash) | ids | command | purpose |
|---|---|---|---|---|---|
| 14 | 2026-11-12 09:18:34 | r20c_e (1260e49f) | A | `./run_variant.sh r20c_e A runs/r20c_e_A 4` | step 3: R20c selected form, half A full |

**R20c full half-A check (2026-11-12 ~09:40 UTC):** slow rows of the full run equal the slow-only run (0 of 1537 differ); normal rows equal the weights-only
candidate r20b_5 (0 of 1463 differ). R20c - R19n, half A slow: QoE +8.39%, VMAF +0.137, any-stall -1.50 pt, stalls -0.212, VMAF p5 -0.56.

## FROZEN SETTINGS for the half-B check (written 2026-11-12 before any half-B run of these candidates; 7 settings were tried on half A: r20a, r20b_4, r20b_5,
## r20b_5h, r20c_s, r20c_e [slow only] and r20c_e [full])

Overlay files in tree/pipeline/r14/fcabr/fcabr/variants/configs/r20c/, base = srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch, under = r19n:
- **R20a = r20a** (tree hash 8fec44b9): bufw b0 6, b1 11, w_lo [0.5,0.3,0.2,0.0], w_hi [0.15,0.25,0.35,0.25], min_k 3, extra_q [0.8].
- **R20b = r20b_5** (2b414315): bufw b0 4, b1 10, w_lo [0.65,0.25,0.1,0.0], w_hi [0.1,0.2,0.3,0.4], min_k 3, extra_q [0.8].
- **R20c = r20c_e** (see ledger row for the hash): r20b_5's bufw + lowcap gate level8, kbps 700, form event, price 15.
- R20d: not run (owner's signature required). Half-A kill rules: none of R20a, R20b fired on half A (see R20_DEV_RESULT.md); all three go to half B.
Module sha256 at freeze: see `sha256sum tree/pipeline/r14/fcabr/fcabr/variants/r20.py` recorded below.

a1a453ae0554a456c2da14c7e564772ca27aab5ab1c3f0911706bdc7febd950d  r20.py
f09887b8f87ae69f7f22416f3aa38b3f15eb4278be9856aaad07f54d9dc44af5  configs/r20c/r20a.json
88a0298f2a8a528251b9d872369378e57ce48005a276134c065c2b5db5f1824d  configs/r20c/r20b_5.json
55f537d2335fbb495e3bf1540c35e8d5e48c247c4aa548ec1f888c03b6249543  configs/r20c/r20c_e.json

| # | time | config (tree hash) | ids | command | purpose |
|---|---|---|---|---|---|
| 15 | 2026-11-12 09:31:59 | r20a (8fec44b9) | B | `./run_variant.sh r20a B runs/r20a_B 4` | step 4: half B check (one run, scored once) |
| 16 | 2026-11-12 09:43:00 | r20b_5 (2b414315) | B | `./run_variant.sh r20b_5 B runs/r20b_5_B 4` | step 4: half B check (one run, scored once) |
| 17 | 2026-11-12 09:54:33 | r20c_e (1260e49f) | B | `./run_variant.sh r20c_e B runs/r20c_e_B 4` | step 4: half B check (one run, scored once) |

Half-B runs 15-17 complete (3000 rows each, checked 10:52:03). Scoring once now: sc.sh (score_variant + tails) per candidate, plus tails on B-unseen, R20b vs R20a, R20c vs r20b_5.
Half-B read-out (scored once, 2026-11-12): R20a fails 4.2 (slow stall share +1.23 pt, stalls +0.027); R20b (r20b_5) passes every line; R20c fails 4.2 (slow VMAF p5 -0.614).
No kill rule fired. Choice under 4.4: R20b, provisional, no second passer. Details: R20_DEV_RESULT.md, dev_result.json.
