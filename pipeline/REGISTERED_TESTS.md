# Registered tests of the FC-ABR programme: every look, from the committed records

Generated 2026-11-02 20:00 UTC by `pipeline/report_tables.py` from `TEST_LOOKS.jsonl` (40 rows), `LEDGER.jsonl` (398 rows), the committed look files and draw files named in the generation log, and the seed and look constants of the gate and claim scripts. No row of sealed data was read. Fields the records do not hold are marked `not recorded` / `not in records`; nothing is inferred. **RP13 (PREREG_R13's browser test) is running and has no result: its row is `pending`, and no value is given for it anywhere in this document.**

Columns: *windows* is `n_windows` of the scored look (the first n windows of the week in hash order); *tests passed* is `passed of of` as the gate logged it (the second bootstrap seed in brackets); *weakest test* is the test with the largest p-value in the deciding analysis of the look file (positive differences favour the ML; for a non-inferiority test the pass condition is diff > -margin with p below the level); *commit* is the commit that appended the line to `TEST_LOOKS.jsonl` (`git blame`).

## 0. Summary by registration

| protocol | environment | week(s) | tests passed by look | status of the last look |
|---|---|---|---|---|
| PREREG2 | simulator | not in records | run: pooled QoE pass; Amendment-1 tests 4 of 5; scenarios 4 of 10 (secondary); confirm: pooled QoE pass; Amendment-1 tests 4 of 5; scenarios 4 of 10 (secondary) | FAIL |
| PREREG4 | simulator | not in records | dev-confirm: 21 of 21 (counted from look file); test: 21 of 21 (counted from look file) | PASS |
| PREREG5 | simulator | 2022-04-01..07 (LEDGER result text), 2022-09-01..07 (LEDGER result text) | dev-confirm5: 126 of 126 (counted from look file); test5: 126 of 126 (counted from look file) | PASS |
| PREREG6 | simulator | 2022-11-01..07 (LEDGER result text), 2023-01-01..07 (LEDGER result text) | confirm6: 168 of 168 (counted from look file); test6: 168 of 168 (counted from look file) | PASS |
| PREREG7 | simulator | 2023-03-01..07 (LEDGER result text) | test7: 168 of 168 (counted from look file) | PASS |
| RP1 | real browser | 2023-08-01..07 (LEDGER result text) | rp1: not recorded | FAIL |
| PREREG8C | simulator | 2023-10-01..07 (LEDGER result text) | confirm8: 165 of 192 | FAIL |
| PREREG8D | simulator | 2024-01-01..07 (LEDGER result text) | test8: 133 of 137 | FAIL |
| PREREG9 | simulator | 2023-05-01 (draw file), 2024-06-01 (draw file) | confirm9: 288 of 288; test9: 288 of 288 | PASS |
| RP9 | real browser | 2024-07-01 | rp9, look 1: 36 of 48 (2nd seed 36 of 48); rp9, look 2: 46 of 48 (2nd seed 46 of 48); rp9, look 3: 47 of 48 (2nd seed 47 of 48) | FAIL (final look) |
| RP10 | real browser | 2024-04-01 | rp10, look 1: 43 of 48 (2nd seed 43 of 48); rp10, look 2: 48 of 48 (2nd seed 48 of 48) | PASS (final look) |
| PREREG_S11 | simulator | 2024-08-01 | - | abandoned unseen |
| PREREG_R13 | real browser, simulator | 2023-11-01, 2023-02-01, 2023-12-01 | confirm13: 360 of 360 (2nd seed 360); test13: 360 of 360 (2nd seed 360) | pending (running; no result recorded) |

## 1. Every registered look, in chronological order

| # | protocol | kind / look | environment | candidate | week (first day, as recorded) | windows | ML units; bootstrap seeds | logged (UTC, commit) | scored (UTC, commit) | decision | tests passed | weakest test | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | PREREG2 | run | simulator | c9_ens67 (0986be05) | not in records | 660 | ML units: not recorded in the look file; bootstrap 2000 (TEST_LOOKS) | 2026-10-13 19:07 0606282 | 2026-10-13 19:28 1f7b9f4 | FAIL | pooled QoE pass; Amendment-1 tests 4 of 5; scenarios 4 of 10 (secondary) | amendment1 / p1203:pooled: diff -0.1984, 95% CI [-0.2106, -0.1859], p 1.0000, margin 0, pass False | FAIL |
| 2 | PREREG2 | confirm | simulator | c9_ens67 (0986be05) | not in records | 660 | ML units: not recorded in the look file; bootstrap 2001 (TEST_LOOKS) | 2026-10-13 19:07 0606282 | 2026-10-13 19:48 0a14dcc | FAIL | pooled QoE pass; Amendment-1 tests 4 of 5; scenarios 4 of 10 (secondary) | amendment1 / p1203:pooled: diff -0.1984, 95% CI [-0.2108, -0.1863], p 1.0000, margin 0, pass False | FAIL |
| 3 | PREREG4 | dev-confirm | simulator | c2 (2befaa30) | not in records | 1500 | ML units: not recorded in the look file; bootstrap 3000 decides, 3001 second (gate4.py) | 2026-10-16 22:57 918cbad | 2026-10-16 23:34 0a53092 | PASS (2nd seed PASS) | 21 of 21 (counted from look file) | TTP-MPC / longest_stall_s_sup (sup): diff +0.0290, 95% CI [+0.0047, +0.0528], p 0.0093, boundary 0, pass True; alpha 0.05 | PASS |
| 4 | PREREG4 | test | simulator | c2 (2befaa30) | not in records | 3000 | ML units: not recorded in the look file; bootstrap 4000 decides, 4001 second (gate4.py) | 2026-10-17 10:59 0c5803c | 2026-10-17 12:21 f117f49 | PASS (2nd seed PASS) | 21 of 21 (counted from look file) | TTP-MPC / rebuffer_ratio_sup (sup): diff +0.00025, 95% CI [+0.00014, +0.00036], p 0.0001, boundary 0, pass True; alpha 0.05 | PASS |
| 5 | PREREG5 | dev-confirm5 | simulator | c2r (ee7ca747) | 2022-04-01..07 (LEDGER result text) | 1500 | ML units: mean, ml_s0, ml_s1, ml_s2, ml_s3, ml_s4; bootstrap 5000 decides, 5001 second (gate5.py) | 2026-10-17 22:01 34fa513 | 2026-10-17 22:36 da8b11a | PASS (2nd seed PASS) | 126 of 126 (counted from look file) | ml_s4 / TTP-MPC / rebuffer_s_sup (sup): diff +0.0293, 95% CI [+0.0074, +0.0511], p 0.0063, boundary 0, pass True | PASS |
| 6 | PREREG5 | test5 | simulator | c2r (ee7ca747) | 2022-09-01..07 (LEDGER result text) | 3000 | ML units: mean, ml_s0, ml_s1, ml_s2, ml_s3, ml_s4; bootstrap 6000 decides, 6001 second (gate5.py) | 2026-10-17 22:54 a9ba9aa | 2026-10-18 00:09 1a2c214 | PASS (2nd seed PASS) | 126 of 126 (counted from look file) | ml_s3 / Pensieve-Puffer / longest_stall_s_sup (sup): diff +0.0549, 95% CI [+0.0326, +0.0755], p 0.0002, boundary 0, pass True | PASS |
| 7 | PREREG6 | confirm6 | simulator | h1 (d6d5cb10) | 2022-11-01..07 (LEDGER result text) | 1500 | ML units: mean, ml_s0, ml_s1, ml_s2, ml_s3, ml_s4; bootstrap 8000 decides, 8001 second (gate6.py) | 2026-10-18 21:27 2137993 | 2026-10-18 21:54 bb9811e | PASS (2nd seed PASS) | 168 of 168 (counted from look file) | ml_s0 / TTP-MPC6 / rebuffer_ratio (NI): diff +1.4e-05, 95% CI [-3.62e-05, +6.28e-05], p 0.0480, boundary -2.82e-05, pass True | PASS |
| 8 | PREREG6 | test6 | simulator | h1 (d6d5cb10) | 2023-01-01..07 (LEDGER result text) | 3000 | ML units: mean, ml_s0, ml_s1, ml_s2, ml_s3, ml_s4; bootstrap 9000 decides, 9001 second (gate6.py) | 2026-10-18 21:55 910ebbb | 2026-10-18 22:37 e024f37 | PASS (2nd seed PASS) | 168 of 168 (counted from look file) | ml_s3 / TTP-MPC6 / qoe_lin (sup): diff +0.0179, 95% CI [+0.0055, +0.0315], p 0.0015, boundary 0, pass True | PASS |
| 9 | PREREG7 | test7 | simulator | h1 (d6d5cb10) | 2023-03-01..07 (LEDGER result text) | 3000 | ML units: mean, ml_s0, ml_s1, ml_s2, ml_s3, ml_s4; bootstrap 9500 decides, 9501 second (gate7.py) | 2026-10-19 06:38 e233924 | 2026-10-19 07:29 7dea739 | PASS (2nd seed PASS) | 168 of 168 (counted from look file) | ml_s0 / TTP-MPC / longest_stall_s (sup): diff +0.0148, 95% CI [-0.0027, +0.0308], p 0.0468, boundary 0, pass True | PASS |
| 10 | RP1 | rp1 | real browser | h1 (d6d5cb10) | 2023-08-01..07 (LEDGER result text) | 600 | ML h1 (see PREREG_RP1.md); bootstrap 9700 decides, 9701 second (gate_rp1.py) | 2026-10-19 17:48 6bf4cdc | 2026-10-20 05:30 da6a0de | FAIL (2nd seed FAIL) | not recorded | no look file | FAIL |
| 11 | PREREG8C | confirm8 | simulator | final8c.json (48b44dc5) | 2023-10-01..07 (LEDGER result text) | 1500 | ML units: mean, s0, s1, s2, s3, s4; bootstrap 8800 decides, 8801 second (gate8.py) | 2026-10-22 10:14 e94705b | 2026-10-22 10:43 ca18d82 | FAIL (2nd seed FAIL) | 165 of 192 | s4 / RobustMPC / longest_stall_s: diff -0.000558, CI not recorded, p 0.5460, pass False | FAIL |
| 12 | PREREG8D | test8 | simulator | final8c.json (48b44dc5) | 2024-01-01..07 (LEDGER result text) | 3000 | ML units: mean, s0, s1, s2, s3, s4; bootstrap 8810 decides, 8811 second (gate8d.py) | 2026-10-22 11:18 c5f8df3 | 2026-10-22 12:05 a390392 | FAIL (2nd seed FAIL) | 133 of 137 | mean / BOLA / longest_stall_s: diff +5.57e-05, CI not recorded, p 0.4749, pass False | FAIL |
| 13 | PREREG9 | confirm9 | simulator | final9.json (8281ba4b) | 2023-05-01 (draw file) | 1500 | ML units: mean, s0, s1, s2, s3, s4; bootstrap 9900 decides, 9901 second (gate9.py) | 2026-10-23 21:01 8fa493d | 2026-10-23 21:27 4b94f97 | PASS (2nd seed PASS) | 288 of 288 | s4 / BOLA / rebuffer_s: diff +0.0274, CI not recorded, p 0.0069, pass True | PASS |
| 14 | PREREG9 | test9 | simulator | final9.json (8281ba4b) | 2024-06-01 (draw file) | 3000 | ML units: mean, s0, s1, s2, s3, s4; bootstrap 9900 decides, 9901 second (gate9.py) | 2026-10-23 21:27 e37c3a4 | 2026-10-23 22:20 bdfa81e | PASS (2nd seed PASS) | 288 of 288 | s0 / BOLA / stalled: diff +0.0053, CI not recorded, p 0.0025, pass True | PASS |
| 15 | RP9 | rp9, look 1 | real browser | cand_r10b.json (25dcb7e3) | 2024-07-01 | 1000 | ML slot: window i plays seed i mod 5; bootstrap 9950 decides, 9951 second (gate_rp9.py) | 2026-10-24 19:11 fdad732 | 2026-10-26 22:55 a409079 | CONTINUE (2nd seed CONTINUE) | 36 of 48 (2nd seed 36 of 48) | TTP-MPC / qoe_lin (sup): diff +0.0057, 95% CI [-0.0565, +0.0735], p 0.3829, margin 0, pass False; nominal level 0.00068 | interim look: CONTINUE (not a result) |
| 16 | RP9 | rp9, look 2 | real browser | cand_r10b.json (25dcb7e3) | 2024-07-01 | 2000 | ML slot: window i plays seed i mod 5; bootstrap 9950 decides, 9951 second (gate_rp9.py) | 2026-10-24 19:11 fdad732 | 2026-10-28 09:50 1ef3748 | CONTINUE (2nd seed CONTINUE) | 46 of 48 (2nd seed 46 of 48) | TTP-MPC / qoe_lin (sup): diff -0.0020, 95% CI [-0.0322, +0.0284], p 0.5606, margin 0, pass False; nominal level 0.01609 | interim look: CONTINUE (not a result) |
| 17 | RP9 | rp9, look 3 | real browser | cand_r10b.json (25dcb7e3) | 2024-07-01 | 3000 | ML slot: window i plays seed i mod 5; bootstrap 9950 decides, 9951 second (gate_rp9.py) | 2026-10-24 19:11 fdad732 | 2026-10-28 14:08 3558fa5 | FAIL (2nd seed FAIL) | 47 of 48 (2nd seed 47 of 48) | TTP-MPC / qoe_lin (sup): diff +0.0130, 95% CI [-0.0083, +0.0351], p 0.1068, margin 0, pass False; nominal level 0.04518 | FAIL (final look) |
| 18 | RP10 | rp10, look 1 | real browser | cand_r11c.json (12e335a7) | 2024-04-01 | 2000; 10 machines (logged) | ML slot: window i plays seed i mod 5; bootstrap 10050 decides, 10051 second (gate_rp10.py) | 2026-10-29 13:44 3174e50 | 2026-10-30 06:49 c73da64 | CONTINUE (2nd seed CONTINUE) | 43 of 48 (2nd seed 43 of 48) | RobustMPC / rebuffer_s (sup): diff +0.0181, 95% CI [-0.0317, +0.0623], p 0.0924, margin 0, pass False; nominal level 0.00068 | interim look: CONTINUE (not a result) |
| 19 | RP10 | rp10, look 2 | real browser | cand_r11c.json (12e335a7) | 2024-04-01 | 4000; 10 machines (logged) | ML slot: window i plays seed i mod 5; bootstrap 10050 decides, 10051 second (gate_rp10.py) | 2026-10-29 13:44 3174e50 | 2026-10-30 22:51 e80428b | PASS (2nd seed PASS) | 48 of 48 (2nd seed 48 of 48) | RobustMPC / rebuffer_s (sup): diff +0.0348, 95% CI [+0.0058, +0.0691], p 0.0025, margin 0, pass True; nominal level 0.01609 | PASS (final look) |
| 20 | PREREG_S11 | s11 | simulator | cand_r11c.json (12e335a7) | 2024-08-01 | 3000 logged | bootstrap 11050 decides, 11051 second (gate_s11.py) | 2026-10-30 23:45 e393d56 | - | abandoned before any result | - | - | abandoned unseen |
| 21 | PREREG_R13 | confirm13 | simulator | cand_r11c.json (12e335a7) | 2023-11-01 | 1500 | ML units: mean, s0, s1, s2, s3, s4; bootstrap 13050 decides, 13051 second (claim13.py) | 2026-10-31 16:43 77b00a9 | 2026-10-31 17:25 8020f56 | PASS (2nd seed PASS) | 360 of 360 (2nd seed 360) | s1 / BOLA / stalled (sup): diff +0.0133, 95% CI [+0.0066, +0.0207], p 0.0003, margin 0, pass True; alpha 0.05 (claim13.py) | PASS |
| 22 | PREREG_R13 | test13 | simulator | cand_r11c.json (12e335a7) | 2023-02-01 | 3000 | ML units: mean, s0, s1, s2, s3, s4; bootstrap 13050 decides, 13051 second (claim13.py) | 2026-10-31 17:26 7f08957 | 2026-10-31 18:36 b88888b | PASS (2nd seed PASS) | 360 of 360 (2nd seed 360) | s3 / RobustMPC / stall_count (sup): diff +0.0093, 95% CI [-0.000331, +0.0187], p 0.0313, margin 0, pass True; alpha 0.05 (claim13.py) | PASS |
| 23 | PREREG_R13 | rp13 | real browser | cand_r11c.json (12e335a7) | 2023-12-01 | 6000 logged; 10 machines (logged) | ML slot: window i plays seed i mod 5; bootstrap 13050 decides, 13051 second (claim13.py) | 2026-10-31 18:37 ece3bff | - | none yet | - | - | pending (running; no result recorded) |

### 1b. Flags and notes per look (as recorded)

| # | look | flags in the result row | notes |
|---|---|---|---|
| 1 | PREREG2 run | primary_pass=False | logged row has no 'kind' field (matched by protocol only); statistics inline in TEST_LOOKS ('gate': primary parts pool, amendment1); n_windows read from gate.pool (no top-level field in the result row) |
| 2 | PREREG2 confirm | primary_pass=False | logged row has no 'kind' field (matched by protocol only); statistics inline in TEST_LOOKS ('gate': primary parts pool, amendment1); n_windows read from gate.pool (no top-level field in the result row) |
| 3 | PREREG4 dev-confirm | PASS=True, confirm_PASS=True | passed/of not in TEST_LOOKS; counted from the look file's tests |
| 4 | PREREG4 test | PASS=True, confirm_PASS=True | passed/of not in TEST_LOOKS; counted from the look file's tests |
| 5 | PREREG5 dev-confirm5 | PASS=True, confirm_PASS=True, PASS_mean_only=True | passed/of not in TEST_LOOKS; counted from the look file's tests |
| 6 | PREREG5 test5 | PASS=True, confirm_PASS=True, PASS_mean_only=True | passed/of not in TEST_LOOKS; counted from the look file's tests |
| 7 | PREREG6 confirm6 | PASS=True, confirm_PASS=True, PASS_mean_only=True | passed/of not in TEST_LOOKS; counted from the look file's tests |
| 8 | PREREG6 test6 | PASS=True, confirm_PASS=True, PASS_mean_only=True | passed/of not in TEST_LOOKS; counted from the look file's tests |
| 9 | PREREG7 test7 | PASS=True, confirm_PASS=True, PASS_mean_only=True, secondary_PASS=False | secondary claim (claim/secondary, not decisive): PASS=False, 27 of 42 tests counted; passed/of not in TEST_LOOKS; counted from the look file's tests |
| 10 | RP1 rp1 | PASS=False, confirm_PASS=False, secondary_PASS=False | - |
| 11 | PREREG8C confirm8 | PASS=False, second_seed_PASS=False | - |
| 12 | PREREG8D test8 | PASS=False, second_seed_PASS=False | - |
| 13 | PREREG9 confirm9 | PASS=True, second_seed_PASS=True | - |
| 14 | PREREG9 test9 | PASS=True, second_seed_PASS=True | - |
| 15 | RP9 rp9, look 1 | final=False, PASS=False, second_seed_decision=CONTINUE, wrong_side=none | simulator on the same windows (not registered): CONTINUE 38 of 48 |
| 16 | RP9 rp9, look 2 | final=False, PASS=False, second_seed_decision=CONTINUE, wrong_side=none | simulator on the same windows (not registered): CONTINUE 45 of 48 |
| 17 | RP9 rp9, look 3 | final=True, PASS=False, second_seed_decision=FAIL, wrong_side=none | simulator on the same windows (not registered): PASS 48 of 48 |
| 18 | RP10 rp10, look 1 | final=False, PASS=False, second_seed_decision=CONTINUE, wrong_side=none | simulator on the same windows (not registered): CONTINUE 47 of 48 |
| 19 | RP10 rp10, look 2 | final=True, PASS=True, second_seed_decision=PASS, wrong_side=none | simulator on the same windows (not registered): PASS 48 of 48 |
| 20 | PREREG_S11 s11 | - | - |
| 21 | PREREG_R13 confirm13 | final=True, PASS=True, second_seed_PASS=True | - |
| 22 | PREREG_R13 test13 | final=True, PASS=True, second_seed_PASS=True | - |
| 23 | PREREG_R13 rp13 | - | - |

## 2. Per-test tables

Read from the committed look files. *kind*: `sup` = one-sided superiority (margin 0), `NI` = non-inferiority (the ML may be worse by at most the margin). *p*: one-sided recording-clustered paired bootstrap, 10,000 resamples, deciding bootstrap seed; the second seed's p and CI are reported beside it. *wrong side*: the non-binding futility flag of the sequential designs (difference beyond the boundary and p above the futility level).

### 2.1 RP10, real browser (r11c against six comparators; looks at 2000 and 4000 windows)

**RP10 rp10 look 1** (real browser; 2000 windows; nominal level 0.00068; decision CONTINUE, 43 of 48; wrong-side tests: 0; second seed: CONTINUE, 43 of 48; simulator on the same windows, not registered: CONTINUE, 47 of 48; file `p11_runs/sealed_rp10/look1.json`)

| comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | 95% CI (2nd seed) | pass (2nd seed) | wrong side |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TTP-MPC | qoe_lin | sup | +0.0604 | [+0.0168, +0.1072] | 0.0001 | 0 | yes | 0.0001 | [+0.0149, +0.1084] | yes | no |
| TTP-MPC | rebuffer_s | sup | +0.1853 | [+0.1089, +0.2879] | 0.0001 | 0 | yes | 0.0001 | [+0.1069, +0.2799] | yes | no |
| TTP-MPC | rebuffer_ratio | sup | +0.000892 | [+0.000533, +0.0014] | 0.0001 | 0 | yes | 0.0001 | [+0.000524, +0.0013] | yes | no |
| TTP-MPC | stall_count | sup | +0.0880 | [+0.0605, +0.1209] | 0.0001 | 0 | yes | 0.0001 | [+0.0604, +0.1203] | yes | no |
| TTP-MPC | longest_stall_s | sup | +0.1627 | [+0.0915, +0.2618] | 0.0001 | 0 | yes | 0.0001 | [+0.0921, +0.2494] | yes | no |
| TTP-MPC | stalled | sup | +0.0625 | [+0.0445, +0.0835] | 0.0001 | 0 | yes | 0.0001 | [+0.0434, +0.0833] | yes | no |
| TTP-MPC | startup_s | NI | +0.0036 | [-0.0077, +0.0146] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.0080, +0.0167] | yes | no |
| TTP-MPC | bitrate_mbps | NI | -0.0484 | [-0.0728, -0.0233] | 0.0001 | 0.2755 | yes | 0.0001 | [-0.0748, -0.0229] | yes | no |
| TTP-MPC6 | qoe_lin | sup | +0.1121 | [+0.0669, +0.1595] | 0.0001 | 0 | yes | 0.0001 | [+0.0677, +0.1584] | yes | no |
| TTP-MPC6 | rebuffer_s | sup | +0.1719 | [+0.0929, +0.2767] | 0.0001 | 0 | yes | 0.0001 | [+0.0910, +0.2771] | yes | no |
| TTP-MPC6 | rebuffer_ratio | sup | +0.000821 | [+0.000444, +0.0013] | 0.0001 | 0 | yes | 0.0001 | [+0.000434, +0.0013] | yes | no |
| TTP-MPC6 | stall_count | sup | +0.0520 | [+0.0312, +0.0750] | 0.0001 | 0 | yes | 0.0001 | [+0.0325, +0.0733] | yes | no |
| TTP-MPC6 | longest_stall_s | sup | +0.1498 | [+0.0801, +0.2473] | 0.0001 | 0 | yes | 0.0001 | [+0.0787, +0.2444] | yes | no |
| TTP-MPC6 | stalled | sup | +0.0435 | [+0.0271, +0.0613] | 0.0001 | 0 | yes | 0.0001 | [+0.0281, +0.0608] | yes | no |
| TTP-MPC6 | startup_s | NI | +0.0089 | [-0.0038, +0.0211] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.0038, +0.0210] | yes | no |
| TTP-MPC6 | bitrate_mbps | NI | -0.0030 | [-0.0248, +0.0213] | 0.0001 | 0.2746 | yes | 0.0001 | [-0.0258, +0.0220] | yes | no |
| MPC | qoe_lin | sup | +0.9862 | [+0.9226, +1.0588] | 0.0001 | 0 | yes | 0.0001 | [+0.9175, +1.0581] | yes | no |
| MPC | rebuffer_s | sup | +0.2055 | [+0.1365, +0.2939] | 0.0001 | 0 | yes | 0.0001 | [+0.1362, +0.2940] | yes | no |
| MPC | rebuffer_ratio | sup | +0.000998 | [+0.00067, +0.0014] | 0.0001 | 0 | yes | 0.0001 | [+0.000672, +0.0014] | yes | no |
| MPC | stall_count | sup | +0.1480 | [+0.1051, +0.1952] | 0.0001 | 0 | yes | 0.0001 | [+0.1080, +0.1935] | yes | no |
| MPC | longest_stall_s | sup | +0.1572 | [+0.0998, +0.2388] | 0.0001 | 0 | yes | 0.0001 | [+0.1000, +0.2285] | yes | no |
| MPC | stalled | sup | +0.0875 | [+0.0660, +0.1105] | 0.0001 | 0 | yes | 0.0001 | [+0.0663, +0.1113] | yes | no |
| MPC | startup_s | NI | +0.0062 | [-0.0041, +0.0165] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.0046, +0.0168] | yes | no |
| MPC | bitrate_mbps | NI | +0.9167 | [+0.8579, +0.9789] | 0.0001 | 0.2562 | yes | 0.0001 | [+0.8597, +0.9741] | yes | no |
| RobustMPC | qoe_lin | sup | +2.1619 | [+2.0462, +2.2835] | 0.0001 | 0 | yes | 0.0001 | [+2.0434, +2.2936] | yes | no |
| RobustMPC | rebuffer_s | sup | +0.0181 | [-0.0317, +0.0623] | 0.0924 | 0 | no | 0.0978 | [-0.0301, +0.0639] | no | no |
| RobustMPC | rebuffer_ratio | sup | +9.34e-05 | [-0.000146, +0.00031] | 0.0784 | 0 | no | 0.0822 | [-0.000136, +0.000314] | no | no |
| RobustMPC | stall_count | sup | +0.0075 | [-0.0065, +0.0198] | 0.0342 | 0 | no | 0.0389 | [-0.0059, +0.0207] | no | no |
| RobustMPC | longest_stall_s | sup | +0.0328 | [-0.0067, +0.0725] | 0.0019 | 0 | no | 0.0015 | [-0.0017, +0.0730] | no | no |
| RobustMPC | stalled | sup | +0.0130 | [+0.0030, +0.0242] | 0.0001 | 0 | yes | 0.0001 | [+0.0022, +0.0246] | yes | no |
| RobustMPC | startup_s | NI | +0.0083 | [-0.0032, +0.0206] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.0033, +0.0201] | yes | no |
| RobustMPC | bitrate_mbps | NI | +2.2791 | [+2.1580, +2.4030] | 0.0001 | 0.2290 | yes | 0.0001 | [+2.1570, +2.4101] | yes | no |
| BOLA | qoe_lin | sup | +1.3235 | [+1.2280, +1.4268] | 0.0001 | 0 | yes | 0.0001 | [+1.2353, +1.4269] | yes | no |
| BOLA | rebuffer_s | sup | +0.0534 | [+0.0047, +0.1130] | 0.0001 | 0 | yes | 0.0001 | [+0.0046, +0.1140] | yes | no |
| BOLA | rebuffer_ratio | sup | +0.000252 | [+2.28e-05, +0.00053] | 0.0002 | 0 | yes | 0.0001 | [+2.42e-05, +0.000535] | yes | no |
| BOLA | stall_count | sup | +0.0115 | [-0.0010, +0.0243] | 0.0015 | 0 | no | 0.0010 | [-0.000298, +0.0250] | no | no |
| BOLA | longest_stall_s | sup | +0.0579 | [+0.0064, +0.1240] | 0.0001 | 0 | yes | 0.0001 | [+0.0046, +0.1297] | yes | no |
| BOLA | stalled | sup | +0.0120 | [+0.0012, +0.0236] | 0.0001 | 0 | yes | 0.0002 | [+0.000701, +0.0232] | yes | no |
| BOLA | startup_s | NI | +0.0038 | [-0.0074, +0.0151] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.0073, +0.0154] | yes | no |
| BOLA | bitrate_mbps | NI | +1.3777 | [+1.2873, +1.4759] | 0.0001 | 0.2470 | yes | 0.0001 | [+1.2913, +1.4747] | yes | no |
| Pensieve-Puffer | qoe_lin | sup | +0.5779 | [+0.5056, +0.6540] | 0.0001 | 0 | yes | 0.0001 | [+0.5067, +0.6541] | yes | no |
| Pensieve-Puffer | rebuffer_s | sup | +0.3293 | [+0.2109, +0.4679] | 0.0001 | 0 | yes | 0.0001 | [+0.2161, +0.4776] | yes | no |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0016 | [+0.0010, +0.0022] | 0.0001 | 0 | yes | 0.0001 | [+0.0011, +0.0023] | yes | no |
| Pensieve-Puffer | stall_count | sup | +0.2850 | [+0.1685, +0.4337] | 0.0001 | 0 | yes | 0.0001 | [+0.1770, +0.4224] | yes | no |
| Pensieve-Puffer | longest_stall_s | sup | +0.1746 | [+0.1095, +0.2630] | 0.0001 | 0 | yes | 0.0001 | [+0.1057, +0.2582] | yes | no |
| Pensieve-Puffer | stalled | sup | +0.0735 | [+0.0530, +0.0929] | 0.0001 | 0 | yes | 0.0001 | [+0.0542, +0.0947] | yes | no |
| Pensieve-Puffer | startup_s | NI | +0.0135 | [+0.0020, +0.0266] | 0.0001 | 0.2500 | yes | 0.0001 | [+0.0012, +0.0266] | yes | no |
| Pensieve-Puffer | bitrate_mbps | NI | +0.4517 | [+0.4041, +0.5018] | 0.0001 | 0.2655 | yes | 0.0001 | [+0.4050, +0.5034] | yes | no |

**RP10 rp10 look 2** (real browser; 4000 windows; nominal level 0.01609; decision PASS, 48 of 48; wrong-side tests: 0; second seed: PASS, 48 of 48; simulator on the same windows, not registered: PASS, 48 of 48; file `p11_runs/sealed_rp10/look2.json`)

| comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | 95% CI (2nd seed) | pass (2nd seed) | wrong side |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TTP-MPC | qoe_lin | sup | +0.0683 | [+0.0444, +0.0949] | 0.0001 | 0 | yes | 0.0001 | [+0.0432, +0.0947] | yes | no |
| TTP-MPC | rebuffer_s | sup | +0.1992 | [+0.1504, +0.2526] | 0.0001 | 0 | yes | 0.0001 | [+0.1492, +0.2552] | yes | no |
| TTP-MPC | rebuffer_ratio | sup | +0.000957 | [+0.000734, +0.0012] | 0.0001 | 0 | yes | 0.0001 | [+0.000727, +0.0012] | yes | no |
| TTP-MPC | stall_count | sup | +0.0930 | [+0.0759, +0.1115] | 0.0001 | 0 | yes | 0.0001 | [+0.0758, +0.1109] | yes | no |
| TTP-MPC | longest_stall_s | sup | +0.1693 | [+0.1242, +0.2191] | 0.0001 | 0 | yes | 0.0001 | [+0.1239, +0.2207] | yes | no |
| TTP-MPC | stalled | sup | +0.0600 | [+0.0500, +0.0706] | 0.0001 | 0 | yes | 0.0001 | [+0.0499, +0.0706] | yes | no |
| TTP-MPC | startup_s | NI | +0.0049 | [-0.000721, +0.0107] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.000856, +0.0108] | yes | no |
| TTP-MPC | bitrate_mbps | NI | -0.0467 | [-0.0606, -0.0318] | 0.0001 | 0.2762 | yes | 0.0001 | [-0.0605, -0.0321] | yes | no |
| TTP-MPC6 | qoe_lin | sup | +0.1089 | [+0.0854, +0.1330] | 0.0001 | 0 | yes | 0.0001 | [+0.0846, +0.1337] | yes | no |
| TTP-MPC6 | rebuffer_s | sup | +0.1742 | [+0.1294, +0.2273] | 0.0001 | 0 | yes | 0.0001 | [+0.1281, +0.2272] | yes | no |
| TTP-MPC6 | rebuffer_ratio | sup | +0.000831 | [+0.000626, +0.0011] | 0.0001 | 0 | yes | 0.0001 | [+0.000617, +0.0011] | yes | no |
| TTP-MPC6 | stall_count | sup | +0.0517 | [+0.0409, +0.0630] | 0.0001 | 0 | yes | 0.0001 | [+0.0410, +0.0632] | yes | no |
| TTP-MPC6 | longest_stall_s | sup | +0.1534 | [+0.1124, +0.2015] | 0.0001 | 0 | yes | 0.0001 | [+0.1125, +0.2010] | yes | no |
| TTP-MPC6 | stalled | sup | +0.0423 | [+0.0339, +0.0509] | 0.0001 | 0 | yes | 0.0001 | [+0.0340, +0.0508] | yes | no |
| TTP-MPC6 | startup_s | NI | +0.0049 | [-0.000917, +0.0106] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.00081, +0.0107] | yes | no |
| TTP-MPC6 | bitrate_mbps | NI | -0.0049 | [-0.0167, +0.0074] | 0.0001 | 0.2754 | yes | 0.0001 | [-0.0167, +0.0068] | yes | no |
| MPC | qoe_lin | sup | +0.9943 | [+0.9534, +1.0355] | 0.0001 | 0 | yes | 0.0001 | [+0.9537, +1.0360] | yes | no |
| MPC | rebuffer_s | sup | +0.2163 | [+0.1697, +0.2674] | 0.0001 | 0 | yes | 0.0001 | [+0.1702, +0.2682] | yes | no |
| MPC | rebuffer_ratio | sup | +0.0011 | [+0.000832, +0.0013] | 0.0001 | 0 | yes | 0.0001 | [+0.000834, +0.0013] | yes | no |
| MPC | stall_count | sup | +0.1520 | [+0.1267, +0.1782] | 0.0001 | 0 | yes | 0.0001 | [+0.1272, +0.1784] | yes | no |
| MPC | longest_stall_s | sup | +0.1662 | [+0.1282, +0.2092] | 0.0001 | 0 | yes | 0.0001 | [+0.1282, +0.2099] | yes | no |
| MPC | stalled | sup | +0.0835 | [+0.0716, +0.0956] | 0.0001 | 0 | yes | 0.0001 | [+0.0716, +0.0959] | yes | no |
| MPC | startup_s | NI | +0.0041 | [-0.0015, +0.0097] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.0017, +0.0097] | yes | no |
| MPC | bitrate_mbps | NI | +0.9244 | [+0.8902, +0.9587] | 0.0001 | 0.2568 | yes | 0.0001 | [+0.8921, +0.9585] | yes | no |
| RobustMPC | qoe_lin | sup | +2.1608 | [+2.0944, +2.2300] | 0.0001 | 0 | yes | 0.0001 | [+2.0935, +2.2284] | yes | no |
| RobustMPC | rebuffer_s | sup | +0.0348 | [+0.0058, +0.0691] | 0.0025 | 0 | yes | 0.0018 | [+0.0054, +0.0704] | yes | no |
| RobustMPC | rebuffer_ratio | sup | +0.000167 | [+3.5e-05, +0.000318] | 0.0015 | 0 | yes | 0.0010 | [+3.29e-05, +0.000325] | yes | no |
| RobustMPC | stall_count | sup | +0.0090 | [+0.0020, +0.0160] | 0.0006 | 0 | yes | 0.0010 | [+0.0020, +0.0161] | yes | no |
| RobustMPC | longest_stall_s | sup | +0.0421 | [+0.0167, +0.0743] | 0.0001 | 0 | yes | 0.0001 | [+0.0164, +0.0760] | yes | no |
| RobustMPC | stalled | sup | +0.0115 | [+0.0057, +0.0174] | 0.0001 | 0 | yes | 0.0001 | [+0.0055, +0.0176] | yes | no |
| RobustMPC | startup_s | NI | +0.0053 | [-0.000598, +0.0110] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.000334, +0.0111] | yes | no |
| RobustMPC | bitrate_mbps | NI | +2.2771 | [+2.2081, +2.3474] | 0.0001 | 0.2297 | yes | 0.0001 | [+2.2080, +2.3464] | yes | no |
| BOLA | qoe_lin | sup | +1.3225 | [+1.2674, +1.3801] | 0.0001 | 0 | yes | 0.0001 | [+1.2697, +1.3790] | yes | no |
| BOLA | rebuffer_s | sup | +0.0563 | [+0.0291, +0.0868] | 0.0001 | 0 | yes | 0.0001 | [+0.0291, +0.0873] | yes | no |
| BOLA | rebuffer_ratio | sup | +0.000268 | [+0.000142, +0.000409] | 0.0001 | 0 | yes | 0.0001 | [+0.000141, +0.000409] | yes | no |
| BOLA | stall_count | sup | +0.0123 | [+0.0053, +0.0195] | 0.0001 | 0 | yes | 0.0001 | [+0.0055, +0.0192] | yes | no |
| BOLA | longest_stall_s | sup | +0.0575 | [+0.0309, +0.0892] | 0.0001 | 0 | yes | 0.0001 | [+0.0303, +0.0901] | yes | no |
| BOLA | stalled | sup | +0.0115 | [+0.0057, +0.0175] | 0.0001 | 0 | yes | 0.0001 | [+0.0058, +0.0175] | yes | no |
| BOLA | startup_s | NI | +0.0047 | [-0.000966, +0.0102] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.000961, +0.0103] | yes | no |
| BOLA | bitrate_mbps | NI | +1.3768 | [+1.3210, +1.4352] | 0.0001 | 0.2477 | yes | 0.0001 | [+1.3242, +1.4346] | yes | no |
| Pensieve-Puffer | qoe_lin | sup | +0.5598 | [+0.5225, +0.5979] | 0.0001 | 0 | yes | 0.0001 | [+0.5235, +0.5990] | yes | no |
| Pensieve-Puffer | rebuffer_s | sup | +0.3120 | [+0.2501, +0.3763] | 0.0001 | 0 | yes | 0.0001 | [+0.2504, +0.3807] | yes | no |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0015 | [+0.0012, +0.0018] | 0.0001 | 0 | yes | 0.0001 | [+0.0012, +0.0018] | yes | no |
| Pensieve-Puffer | stall_count | sup | +0.2515 | [+0.1983, +0.3099] | 0.0001 | 0 | yes | 0.0001 | [+0.1978, +0.3135] | yes | no |
| Pensieve-Puffer | longest_stall_s | sup | +0.1813 | [+0.1409, +0.2253] | 0.0001 | 0 | yes | 0.0001 | [+0.1399, +0.2286] | yes | no |
| Pensieve-Puffer | stalled | sup | +0.0688 | [+0.0578, +0.0800] | 0.0001 | 0 | yes | 0.0001 | [+0.0579, +0.0802] | yes | no |
| Pensieve-Puffer | startup_s | NI | +0.0141 | [+0.0076, +0.0208] | 0.0001 | 0.2500 | yes | 0.0001 | [+0.0076, +0.0208] | yes | no |
| Pensieve-Puffer | bitrate_mbps | NI | +0.4448 | [+0.4191, +0.4718] | 0.0001 | 0.2664 | yes | 0.0001 | [+0.4193, +0.4720] | yes | no |

### 2.2 confirm13, simulator (r11c against R13's pool; 10 primary tests x 6 comparators x 6 units)

**PREREG_R13 confirm13** (simulator; 1500 windows; alpha 0.05; PASS True, 360 of 360; second seed PASS True, 360 of 360; file `p13_runs/sealed_confirm13/look.json`)

Unit `mean` (the 5-seed mean): 60 of 60 tests pass.

| unit | comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | pass (2nd seed) |
|---|---|---|---|---|---|---|---|---|---|---|
| mean | Fugu | qoe_lin | sup | +8.8911 | [+8.7823, +8.9981] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | rebuffer_s | sup | +0.2095 | [+0.1332, +0.3180] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | rebuffer_ratio | sup | +0.000988 | [+0.000661, +0.0014] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | stall_count | sup | +0.1405 | [+0.1023, +0.1875] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | longest_stall_s | sup | +0.1369 | [+0.0991, +0.1790] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | stalled | sup | +0.0639 | [+0.0513, +0.0771] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | p1203 | sup | +1.2584 | [+1.2426, +1.2738] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | startup_s | NI | -3.61e-19 | [-2.08e-18, +1.03e-18] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| mean | Fugu | bitrate_mbps | NI | +3.7100 | [+3.6456, +3.7730] | 0.0001 | 0.2089 | yes | 0.0001 | yes |
| mean | Fugu | ssim_db | NI | +0.5557 | [+0.5436, +0.5672] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| mean | BBA | qoe_lin | sup | +1.3047 | [+1.1978, +1.4273] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | rebuffer_s | sup | +0.3865 | [+0.2094, +0.6299] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | rebuffer_ratio | sup | +0.0017 | [+0.000991, +0.0026] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | stall_count | sup | +0.2865 | [+0.1743, +0.4272] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | longest_stall_s | sup | +0.1260 | [+0.0866, +0.1700] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | stalled | sup | +0.0439 | [+0.0331, +0.0554] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | p1203 | sup | +0.0280 | [+0.0167, +0.0397] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | startup_s | NI | +0.3104 | [+0.2650, +0.3649] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| mean | BBA | bitrate_mbps | NI | +0.5372 | [+0.5011, +0.5746] | 0.0001 | 0.2723 | yes | 0.0001 | yes |
| mean | BBA | ssim_db | NI | -0.1069 | [-0.1162, -0.0983] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| mean | MPC | qoe_lin | sup | +0.3232 | [+0.2886, +0.3606] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | rebuffer_s | sup | +0.1961 | [+0.1439, +0.2574] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | rebuffer_ratio | sup | +0.000957 | [+0.000711, +0.0012] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | stall_count | sup | +0.1625 | [+0.1266, +0.2029] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | longest_stall_s | sup | +0.1315 | [+0.0986, +0.1677] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | stalled | sup | +0.0745 | [+0.0608, +0.0888] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | p1203 | sup | +0.0309 | [+0.0233, +0.0389] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | startup_s | NI | -3.61e-19 | [-2.08e-18, +1.03e-18] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| mean | MPC | bitrate_mbps | NI | +0.2438 | [+0.2172, +0.2719] | 0.0001 | 0.2782 | yes | 0.0001 | yes |
| mean | MPC | ssim_db | NI | +0.0174 | [+0.0088, +0.0257] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| mean | RobustMPC | qoe_lin | sup | +0.9369 | [+0.8676, +1.0096] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | RobustMPC | rebuffer_s | sup | +0.0311 | [+0.0153, +0.0493] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | RobustMPC | rebuffer_ratio | sup | +0.000155 | [+7.66e-05, +0.000245] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | RobustMPC | stall_count | sup | +0.0212 | [+0.0118, +0.0312] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | RobustMPC | longest_stall_s | sup | +0.0294 | [+0.0141, +0.0471] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | RobustMPC | stalled | sup | +0.0172 | [+0.0097, +0.0251] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | RobustMPC | p1203 | sup | +0.0907 | [+0.0784, +0.1030] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | RobustMPC | startup_s | NI | -3.61e-19 | [-2.08e-18, +1.03e-18] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| mean | RobustMPC | bitrate_mbps | NI | +1.0042 | [+0.9300, +1.0811] | 0.0001 | 0.2630 | yes | 0.0001 | yes |
| mean | RobustMPC | ssim_db | NI | +0.1743 | [+0.1566, +0.1924] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| mean | BOLA | qoe_lin | sup | +0.8066 | [+0.7494, +0.8665] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BOLA | rebuffer_s | sup | +0.0402 | [+0.0211, +0.0632] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BOLA | rebuffer_ratio | sup | +0.000194 | [+0.000104, +0.000301] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BOLA | stall_count | sup | +0.0185 | [+0.0094, +0.0294] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BOLA | longest_stall_s | sup | +0.0345 | [+0.0180, +0.0530] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BOLA | stalled | sup | +0.0145 | [+0.0079, +0.0215] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BOLA | p1203 | sup | +0.0596 | [+0.0511, +0.0684] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BOLA | startup_s | NI | -3.61e-19 | [-2.08e-18, +1.03e-18] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| mean | BOLA | bitrate_mbps | NI | +0.8503 | [+0.7912, +0.9138] | 0.0001 | 0.2661 | yes | 0.0001 | yes |
| mean | BOLA | ssim_db | NI | +0.1311 | [+0.1192, +0.1435] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | qoe_lin | sup | +0.4347 | [+0.3840, +0.4873] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | rebuffer_s | sup | +0.2605 | [+0.1921, +0.3350] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | rebuffer_ratio | sup | +0.0013 | [+0.000946, +0.0016] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | stall_count | sup | +0.2379 | [+0.1690, +0.3159] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | longest_stall_s | sup | +0.1362 | [+0.1021, +0.1737] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | stalled | sup | +0.0645 | [+0.0518, +0.0774] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | p1203 | sup | +0.0825 | [+0.0679, +0.0978] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | startup_s | NI | +0.1057 | [+0.0999, +0.1116] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | bitrate_mbps | NI | +0.2704 | [+0.2356, +0.3059] | 0.0001 | 0.2777 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | ssim_db | NI | -0.0199 | [-0.0347, -0.0042] | 0.0001 | 0.2000 | yes | 0.0001 | yes |

<details>
<summary>Unit `s0`: 60 of 60 tests pass (click to expand)</summary>

| unit | comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | pass (2nd seed) |
|---|---|---|---|---|---|---|---|---|---|---|
| s0 | Fugu | qoe_lin | sup | +8.8937 | [+8.7853, +8.9999] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | rebuffer_s | sup | +0.2104 | [+0.1338, +0.3194] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | rebuffer_ratio | sup | +0.000992 | [+0.000663, +0.0014] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | stall_count | sup | +0.1413 | [+0.1030, +0.1887] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | longest_stall_s | sup | +0.1377 | [+0.0996, +0.1803] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | stalled | sup | +0.0647 | [+0.0518, +0.0782] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | p1203 | sup | +1.2591 | [+1.2429, +1.2747] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s0 | Fugu | bitrate_mbps | NI | +3.7107 | [+3.6460, +3.7741] | 0.0001 | 0.2089 | yes | 0.0001 | yes |
| s0 | Fugu | ssim_db | NI | +0.5560 | [+0.5438, +0.5675] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s0 | BBA | qoe_lin | sup | +1.3072 | [+1.2005, +1.4307] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | rebuffer_s | sup | +0.3874 | [+0.2104, +0.6306] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | rebuffer_ratio | sup | +0.0017 | [+0.000996, +0.0026] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | stall_count | sup | +0.2873 | [+0.1750, +0.4277] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | longest_stall_s | sup | +0.1267 | [+0.0875, +0.1711] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | stalled | sup | +0.0447 | [+0.0337, +0.0563] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | p1203 | sup | +0.0287 | [+0.0169, +0.0407] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | startup_s | NI | +0.3104 | [+0.2650, +0.3649] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s0 | BBA | bitrate_mbps | NI | +0.5379 | [+0.5017, +0.5759] | 0.0001 | 0.2723 | yes | 0.0001 | yes |
| s0 | BBA | ssim_db | NI | -0.1066 | [-0.1160, -0.0979] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s0 | MPC | qoe_lin | sup | +0.3258 | [+0.2907, +0.3637] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | rebuffer_s | sup | +0.1970 | [+0.1447, +0.2587] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | rebuffer_ratio | sup | +0.000961 | [+0.000714, +0.0012] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | stall_count | sup | +0.1633 | [+0.1274, +0.2045] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | longest_stall_s | sup | +0.1323 | [+0.0987, +0.1687] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | stalled | sup | +0.0753 | [+0.0613, +0.0898] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | p1203 | sup | +0.0316 | [+0.0238, +0.0398] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s0 | MPC | bitrate_mbps | NI | +0.2446 | [+0.2174, +0.2731] | 0.0001 | 0.2782 | yes | 0.0001 | yes |
| s0 | MPC | ssim_db | NI | +0.0177 | [+0.0091, +0.0260] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s0 | RobustMPC | qoe_lin | sup | +0.9394 | [+0.8694, +1.0131] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | RobustMPC | rebuffer_s | sup | +0.0320 | [+0.0161, +0.0506] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | RobustMPC | rebuffer_ratio | sup | +0.000159 | [+8.04e-05, +0.000251] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | RobustMPC | stall_count | sup | +0.0220 | [+0.0124, +0.0323] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | RobustMPC | longest_stall_s | sup | +0.0301 | [+0.0146, +0.0481] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | RobustMPC | stalled | sup | +0.0180 | [+0.0102, +0.0262] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | RobustMPC | p1203 | sup | +0.0914 | [+0.0790, +0.1040] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | RobustMPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s0 | RobustMPC | bitrate_mbps | NI | +1.0049 | [+0.9307, +1.0819] | 0.0001 | 0.2630 | yes | 0.0001 | yes |
| s0 | RobustMPC | ssim_db | NI | +0.1746 | [+0.1570, +0.1928] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s0 | BOLA | qoe_lin | sup | +0.8092 | [+0.7523, +0.8697] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BOLA | rebuffer_s | sup | +0.0411 | [+0.0214, +0.0643] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BOLA | rebuffer_ratio | sup | +0.000199 | [+0.000106, +0.000306] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BOLA | stall_count | sup | +0.0193 | [+0.0098, +0.0303] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BOLA | longest_stall_s | sup | +0.0353 | [+0.0183, +0.0542] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BOLA | stalled | sup | +0.0153 | [+0.0081, +0.0228] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BOLA | p1203 | sup | +0.0603 | [+0.0513, +0.0694] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BOLA | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s0 | BOLA | bitrate_mbps | NI | +0.8510 | [+0.7917, +0.9143] | 0.0001 | 0.2661 | yes | 0.0001 | yes |
| s0 | BOLA | ssim_db | NI | +0.1314 | [+0.1195, +0.1439] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | qoe_lin | sup | +0.4372 | [+0.3865, +0.4901] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | rebuffer_s | sup | +0.2614 | [+0.1933, +0.3356] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | rebuffer_ratio | sup | +0.0013 | [+0.000952, +0.0016] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | stall_count | sup | +0.2387 | [+0.1702, +0.3170] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | longest_stall_s | sup | +0.1370 | [+0.1027, +0.1745] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | stalled | sup | +0.0653 | [+0.0526, +0.0783] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | p1203 | sup | +0.0832 | [+0.0681, +0.0990] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | startup_s | NI | +0.1057 | [+0.0999, +0.1116] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | bitrate_mbps | NI | +0.2711 | [+0.2363, +0.3067] | 0.0001 | 0.2777 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | ssim_db | NI | -0.0196 | [-0.0344, -0.0037] | 0.0001 | 0.2000 | yes | 0.0001 | yes |

</details>

<details>
<summary>Unit `s1`: 60 of 60 tests pass (click to expand)</summary>

| unit | comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | pass (2nd seed) |
|---|---|---|---|---|---|---|---|---|---|---|
| s1 | Fugu | qoe_lin | sup | +8.8927 | [+8.7830, +9.0002] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | rebuffer_s | sup | +0.2092 | [+0.1330, +0.3172] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | rebuffer_ratio | sup | +0.000986 | [+0.000659, +0.0014] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | stall_count | sup | +0.1393 | [+0.1013, +0.1860] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | longest_stall_s | sup | +0.1365 | [+0.0986, +0.1789] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | stalled | sup | +0.0627 | [+0.0501, +0.0759] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | p1203 | sup | +1.2578 | [+1.2418, +1.2733] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s1 | Fugu | bitrate_mbps | NI | +3.7093 | [+3.6442, +3.7725] | 0.0001 | 0.2089 | yes | 0.0001 | yes |
| s1 | Fugu | ssim_db | NI | +0.5546 | [+0.5418, +0.5666] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s1 | BBA | qoe_lin | sup | +1.3063 | [+1.1992, +1.4291] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | rebuffer_s | sup | +0.3862 | [+0.2091, +0.6300] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | rebuffer_ratio | sup | +0.0017 | [+0.000988, +0.0026] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | stall_count | sup | +0.2853 | [+0.1728, +0.4261] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | longest_stall_s | sup | +0.1255 | [+0.0864, +0.1695] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | stalled | sup | +0.0427 | [+0.0316, +0.0544] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | p1203 | sup | +0.0273 | [+0.0157, +0.0395] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | startup_s | NI | +0.3104 | [+0.2650, +0.3649] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s1 | BBA | bitrate_mbps | NI | +0.5364 | [+0.5003, +0.5741] | 0.0001 | 0.2723 | yes | 0.0001 | yes |
| s1 | BBA | ssim_db | NI | -0.1080 | [-0.1183, -0.0988] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s1 | MPC | qoe_lin | sup | +0.3248 | [+0.2894, +0.3626] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | rebuffer_s | sup | +0.1958 | [+0.1435, +0.2574] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | rebuffer_ratio | sup | +0.000955 | [+0.00071, +0.0012] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | stall_count | sup | +0.1613 | [+0.1256, +0.2018] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | longest_stall_s | sup | +0.1311 | [+0.0980, +0.1673] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | stalled | sup | +0.0733 | [+0.0595, +0.0878] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | p1203 | sup | +0.0303 | [+0.0219, +0.0390] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s1 | MPC | bitrate_mbps | NI | +0.2431 | [+0.2159, +0.2714] | 0.0001 | 0.2782 | yes | 0.0001 | yes |
| s1 | MPC | ssim_db | NI | +0.0163 | [+0.0072, +0.0250] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s1 | RobustMPC | qoe_lin | sup | +0.9385 | [+0.8688, +1.0109] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | RobustMPC | rebuffer_s | sup | +0.0308 | [+0.0150, +0.0489] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | RobustMPC | rebuffer_ratio | sup | +0.000153 | [+7.49e-05, +0.000243] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | RobustMPC | stall_count | sup | +0.0200 | [+0.0105, +0.0302] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | RobustMPC | longest_stall_s | sup | +0.0289 | [+0.0137, +0.0466] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | RobustMPC | stalled | sup | +0.0160 | [+0.0080, +0.0244] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | RobustMPC | p1203 | sup | +0.0900 | [+0.0772, +0.1027] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | RobustMPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s1 | RobustMPC | bitrate_mbps | NI | +1.0034 | [+0.9296, +1.0801] | 0.0001 | 0.2630 | yes | 0.0001 | yes |
| s1 | RobustMPC | ssim_db | NI | +0.1731 | [+0.1552, +0.1916] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s1 | BOLA | qoe_lin | sup | +0.8082 | [+0.7509, +0.8677] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BOLA | rebuffer_s | sup | +0.0399 | [+0.0208, +0.0626] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BOLA | rebuffer_ratio | sup | +0.000193 | [+0.000103, +0.000298] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BOLA | stall_count | sup | +0.0173 | [+0.0079, +0.0285] | 0.0002 | 0 | yes | 0.0002 | yes |
| s1 | BOLA | longest_stall_s | sup | +0.0341 | [+0.0177, +0.0526] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BOLA | stalled | sup | +0.0133 | [+0.0066, +0.0207] | 0.0003 | 0 | yes | 0.0001 | yes |
| s1 | BOLA | p1203 | sup | +0.0589 | [+0.0499, +0.0683] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BOLA | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s1 | BOLA | bitrate_mbps | NI | +0.8495 | [+0.7899, +0.9125] | 0.0001 | 0.2661 | yes | 0.0001 | yes |
| s1 | BOLA | ssim_db | NI | +0.1300 | [+0.1176, +0.1426] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | qoe_lin | sup | +0.4363 | [+0.3853, +0.4886] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | rebuffer_s | sup | +0.2602 | [+0.1915, +0.3351] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | rebuffer_ratio | sup | +0.0013 | [+0.000944, +0.0016] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | stall_count | sup | +0.2367 | [+0.1680, +0.3150] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | longest_stall_s | sup | +0.1358 | [+0.1015, +0.1734] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | stalled | sup | +0.0633 | [+0.0503, +0.0766] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | p1203 | sup | +0.0819 | [+0.0668, +0.0972] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | startup_s | NI | +0.1057 | [+0.0999, +0.1116] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | bitrate_mbps | NI | +0.2696 | [+0.2344, +0.3055] | 0.0001 | 0.2777 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | ssim_db | NI | -0.0210 | [-0.0360, -0.0052] | 0.0001 | 0.2000 | yes | 0.0001 | yes |

</details>

<details>
<summary>Unit `s2`: 60 of 60 tests pass (click to expand)</summary>

| unit | comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | pass (2nd seed) |
|---|---|---|---|---|---|---|---|---|---|---|
| s2 | Fugu | qoe_lin | sup | +8.8922 | [+8.7832, +8.9983] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | rebuffer_s | sup | +0.2085 | [+0.1323, +0.3167] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | rebuffer_ratio | sup | +0.000983 | [+0.000656, +0.0014] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | stall_count | sup | +0.1393 | [+0.1012, +0.1858] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | longest_stall_s | sup | +0.1358 | [+0.0981, +0.1780] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | stalled | sup | +0.0627 | [+0.0499, +0.0760] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | p1203 | sup | +1.2595 | [+1.2436, +1.2752] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s2 | Fugu | bitrate_mbps | NI | +3.7135 | [+3.6497, +3.7767] | 0.0001 | 0.2089 | yes | 0.0001 | yes |
| s2 | Fugu | ssim_db | NI | +0.5570 | [+0.5447, +0.5686] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s2 | BBA | qoe_lin | sup | +1.3058 | [+1.1992, +1.4291] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | rebuffer_s | sup | +0.3855 | [+0.2085, +0.6301] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | rebuffer_ratio | sup | +0.0017 | [+0.000988, +0.0026] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | stall_count | sup | +0.2853 | [+0.1728, +0.4257] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | longest_stall_s | sup | +0.1248 | [+0.0856, +0.1686] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | stalled | sup | +0.0427 | [+0.0318, +0.0542] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | p1203 | sup | +0.0290 | [+0.0177, +0.0411] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | startup_s | NI | +0.3104 | [+0.2650, +0.3649] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s2 | BBA | bitrate_mbps | NI | +0.5407 | [+0.5045, +0.5781] | 0.0001 | 0.2723 | yes | 0.0001 | yes |
| s2 | BBA | ssim_db | NI | -0.1056 | [-0.1149, -0.0970] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s2 | MPC | qoe_lin | sup | +0.3243 | [+0.2895, +0.3619] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | rebuffer_s | sup | +0.1951 | [+0.1432, +0.2565] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | rebuffer_ratio | sup | +0.000951 | [+0.000709, +0.0012] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | stall_count | sup | +0.1613 | [+0.1256, +0.2015] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | longest_stall_s | sup | +0.1304 | [+0.0977, +0.1664] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | stalled | sup | +0.0733 | [+0.0597, +0.0876] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | p1203 | sup | +0.0320 | [+0.0240, +0.0403] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s2 | MPC | bitrate_mbps | NI | +0.2473 | [+0.2210, +0.2750] | 0.0001 | 0.2782 | yes | 0.0001 | yes |
| s2 | MPC | ssim_db | NI | +0.0187 | [+0.0102, +0.0268] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s2 | RobustMPC | qoe_lin | sup | +0.9379 | [+0.8681, +1.0104] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | RobustMPC | rebuffer_s | sup | +0.0301 | [+0.0149, +0.0476] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | RobustMPC | rebuffer_ratio | sup | +0.00015 | [+7.42e-05, +0.000236] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | RobustMPC | stall_count | sup | +0.0200 | [+0.0106, +0.0299] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | RobustMPC | longest_stall_s | sup | +0.0282 | [+0.0135, +0.0453] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | RobustMPC | stalled | sup | +0.0160 | [+0.0081, +0.0240] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | RobustMPC | p1203 | sup | +0.0917 | [+0.0792, +0.1043] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | RobustMPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s2 | RobustMPC | bitrate_mbps | NI | +1.0076 | [+0.9335, +1.0845] | 0.0001 | 0.2630 | yes | 0.0001 | yes |
| s2 | RobustMPC | ssim_db | NI | +0.1755 | [+0.1578, +0.1938] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s2 | BOLA | qoe_lin | sup | +0.8077 | [+0.7500, +0.8681] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BOLA | rebuffer_s | sup | +0.0392 | [+0.0201, +0.0622] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BOLA | rebuffer_ratio | sup | +0.000189 | [+9.91e-05, +0.000295] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BOLA | stall_count | sup | +0.0173 | [+0.0079, +0.0285] | 0.0002 | 0 | yes | 0.0002 | yes |
| s2 | BOLA | longest_stall_s | sup | +0.0334 | [+0.0169, +0.0518] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BOLA | stalled | sup | +0.0133 | [+0.0065, +0.0207] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BOLA | p1203 | sup | +0.0606 | [+0.0518, +0.0699] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BOLA | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s2 | BOLA | bitrate_mbps | NI | +0.8538 | [+0.7940, +0.9172] | 0.0001 | 0.2661 | yes | 0.0001 | yes |
| s2 | BOLA | ssim_db | NI | +0.1324 | [+0.1205, +0.1449] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | qoe_lin | sup | +0.4357 | [+0.3854, +0.4880] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | rebuffer_s | sup | +0.2595 | [+0.1908, +0.3344] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | rebuffer_ratio | sup | +0.0013 | [+0.00094, +0.0016] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | stall_count | sup | +0.2367 | [+0.1680, +0.3147] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | longest_stall_s | sup | +0.1351 | [+0.1013, +0.1722] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | stalled | sup | +0.0633 | [+0.0505, +0.0763] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | p1203 | sup | +0.0836 | [+0.0685, +0.0992] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | startup_s | NI | +0.1057 | [+0.0999, +0.1116] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | bitrate_mbps | NI | +0.2738 | [+0.2388, +0.3101] | 0.0001 | 0.2777 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | ssim_db | NI | -0.0186 | [-0.0334, -0.0032] | 0.0001 | 0.2000 | yes | 0.0001 | yes |

</details>

<details>
<summary>Unit `s3`: 60 of 60 tests pass (click to expand)</summary>

| unit | comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | pass (2nd seed) |
|---|---|---|---|---|---|---|---|---|---|---|
| s3 | Fugu | qoe_lin | sup | +8.8861 | [+8.7778, +8.9924] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | rebuffer_s | sup | +0.2089 | [+0.1325, +0.3170] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | rebuffer_ratio | sup | +0.000985 | [+0.000657, +0.0014] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | stall_count | sup | +0.1400 | [+0.1018, +0.1868] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | longest_stall_s | sup | +0.1367 | [+0.0988, +0.1788] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | stalled | sup | +0.0633 | [+0.0507, +0.0768] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | p1203 | sup | +1.2566 | [+1.2407, +1.2722] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s3 | Fugu | bitrate_mbps | NI | +3.7003 | [+3.6348, +3.7639] | 0.0001 | 0.2089 | yes | 0.0001 | yes |
| s3 | Fugu | ssim_db | NI | +0.5540 | [+0.5416, +0.5659] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s3 | BBA | qoe_lin | sup | +1.2996 | [+1.1923, +1.4223] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | rebuffer_s | sup | +0.3859 | [+0.2089, +0.6296] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | rebuffer_ratio | sup | +0.0017 | [+0.000986, +0.0026] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | stall_count | sup | +0.2860 | [+0.1738, +0.4269] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | longest_stall_s | sup | +0.1258 | [+0.0864, +0.1702] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | stalled | sup | +0.0433 | [+0.0323, +0.0551] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | p1203 | sup | +0.0261 | [+0.0147, +0.0380] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | startup_s | NI | +0.3104 | [+0.2650, +0.3649] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s3 | BBA | bitrate_mbps | NI | +0.5275 | [+0.4917, +0.5649] | 0.0001 | 0.2723 | yes | 0.0001 | yes |
| s3 | BBA | ssim_db | NI | -0.1086 | [-0.1182, -0.0998] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s3 | MPC | qoe_lin | sup | +0.3182 | [+0.2824, +0.3566] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | rebuffer_s | sup | +0.1955 | [+0.1434, +0.2570] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | rebuffer_ratio | sup | +0.000954 | [+0.000709, +0.0012] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | stall_count | sup | +0.1620 | [+0.1259, +0.2026] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | longest_stall_s | sup | +0.1314 | [+0.0980, +0.1678] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | stalled | sup | +0.0740 | [+0.0601, +0.0883] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | p1203 | sup | +0.0291 | [+0.0212, +0.0373] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s3 | MPC | bitrate_mbps | NI | +0.2341 | [+0.2074, +0.2624] | 0.0001 | 0.2782 | yes | 0.0001 | yes |
| s3 | MPC | ssim_db | NI | +0.0157 | [+0.0064, +0.0245] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s3 | RobustMPC | qoe_lin | sup | +0.9318 | [+0.8627, +1.0043] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | RobustMPC | rebuffer_s | sup | +0.0305 | [+0.0146, +0.0490] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | RobustMPC | rebuffer_ratio | sup | +0.000152 | [+7.26e-05, +0.000243] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | RobustMPC | stall_count | sup | +0.0207 | [+0.0112, +0.0308] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | RobustMPC | longest_stall_s | sup | +0.0292 | [+0.0134, +0.0474] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | RobustMPC | stalled | sup | +0.0167 | [+0.0091, +0.0247] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | RobustMPC | p1203 | sup | +0.0889 | [+0.0765, +0.1013] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | RobustMPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s3 | RobustMPC | bitrate_mbps | NI | +0.9944 | [+0.9212, +1.0703] | 0.0001 | 0.2630 | yes | 0.0001 | yes |
| s3 | RobustMPC | ssim_db | NI | +0.1725 | [+0.1547, +0.1910] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s3 | BOLA | qoe_lin | sup | +0.8016 | [+0.7442, +0.8621] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BOLA | rebuffer_s | sup | +0.0396 | [+0.0204, +0.0626] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BOLA | rebuffer_ratio | sup | +0.000191 | [+0.000101, +0.000297] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BOLA | stall_count | sup | +0.0180 | [+0.0087, +0.0289] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BOLA | longest_stall_s | sup | +0.0343 | [+0.0176, +0.0532] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BOLA | stalled | sup | +0.0140 | [+0.0073, +0.0210] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BOLA | p1203 | sup | +0.0578 | [+0.0488, +0.0671] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BOLA | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s3 | BOLA | bitrate_mbps | NI | +0.8406 | [+0.7823, +0.9032] | 0.0001 | 0.2661 | yes | 0.0001 | yes |
| s3 | BOLA | ssim_db | NI | +0.1294 | [+0.1173, +0.1420] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | qoe_lin | sup | +0.4296 | [+0.3788, +0.4830] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | rebuffer_s | sup | +0.2599 | [+0.1918, +0.3343] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | rebuffer_ratio | sup | +0.0013 | [+0.000944, +0.0016] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | stall_count | sup | +0.2373 | [+0.1685, +0.3155] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | longest_stall_s | sup | +0.1361 | [+0.1018, +0.1735] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | stalled | sup | +0.0640 | [+0.0510, +0.0771] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | p1203 | sup | +0.0807 | [+0.0661, +0.0962] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | startup_s | NI | +0.1057 | [+0.0999, +0.1116] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | bitrate_mbps | NI | +0.2606 | [+0.2258, +0.2959] | 0.0001 | 0.2777 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | ssim_db | NI | -0.0216 | [-0.0371, -0.0056] | 0.0001 | 0.2000 | yes | 0.0001 | yes |

</details>

<details>
<summary>Unit `s4`: 60 of 60 tests pass (click to expand)</summary>

| unit | comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | pass (2nd seed) |
|---|---|---|---|---|---|---|---|---|---|---|
| s4 | Fugu | qoe_lin | sup | +8.8910 | [+8.7816, +8.9979] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | rebuffer_s | sup | +0.2105 | [+0.1342, +0.3189] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | rebuffer_ratio | sup | +0.000993 | [+0.000664, +0.0014] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | stall_count | sup | +0.1427 | [+0.1043, +0.1895] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | longest_stall_s | sup | +0.1378 | [+0.1001, +0.1800] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | stalled | sup | +0.0660 | [+0.0532, +0.0795] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | p1203 | sup | +1.2592 | [+1.2430, +1.2747] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s4 | Fugu | bitrate_mbps | NI | +3.7163 | [+3.6523, +3.7791] | 0.0001 | 0.2089 | yes | 0.0001 | yes |
| s4 | Fugu | ssim_db | NI | +0.5571 | [+0.5449, +0.5686] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s4 | BBA | qoe_lin | sup | +1.3045 | [+1.1976, +1.4278] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | rebuffer_s | sup | +0.3875 | [+0.2100, +0.6311] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | rebuffer_ratio | sup | +0.0017 | [+0.000995, +0.0026] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | stall_count | sup | +0.2887 | [+0.1760, +0.4291] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | longest_stall_s | sup | +0.1269 | [+0.0877, +0.1710] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | stalled | sup | +0.0460 | [+0.0352, +0.0576] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | p1203 | sup | +0.0287 | [+0.0174, +0.0405] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | startup_s | NI | +0.3104 | [+0.2650, +0.3649] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s4 | BBA | bitrate_mbps | NI | +0.5434 | [+0.5071, +0.5811] | 0.0001 | 0.2723 | yes | 0.0001 | yes |
| s4 | BBA | ssim_db | NI | -0.1055 | [-0.1148, -0.0968] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s4 | MPC | qoe_lin | sup | +0.3231 | [+0.2877, +0.3605] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | rebuffer_s | sup | +0.1971 | [+0.1448, +0.2588] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | rebuffer_ratio | sup | +0.000962 | [+0.000716, +0.0012] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | stall_count | sup | +0.1647 | [+0.1285, +0.2056] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | longest_stall_s | sup | +0.1324 | [+0.0991, +0.1688] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | stalled | sup | +0.0767 | [+0.0627, +0.0910] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | p1203 | sup | +0.0316 | [+0.0237, +0.0399] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s4 | MPC | bitrate_mbps | NI | +0.2501 | [+0.2233, +0.2785] | 0.0001 | 0.2782 | yes | 0.0001 | yes |
| s4 | MPC | ssim_db | NI | +0.0188 | [+0.0100, +0.0272] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s4 | RobustMPC | qoe_lin | sup | +0.9367 | [+0.8677, +1.0093] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | RobustMPC | rebuffer_s | sup | +0.0321 | [+0.0160, +0.0508] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | RobustMPC | rebuffer_ratio | sup | +0.00016 | [+7.99e-05, +0.000253] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | RobustMPC | stall_count | sup | +0.0233 | [+0.0140, +0.0333] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | RobustMPC | longest_stall_s | sup | +0.0303 | [+0.0147, +0.0483] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | RobustMPC | stalled | sup | +0.0193 | [+0.0119, +0.0272] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | RobustMPC | p1203 | sup | +0.0914 | [+0.0788, +0.1040] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | RobustMPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s4 | RobustMPC | bitrate_mbps | NI | +1.0104 | [+0.9361, +1.0879] | 0.0001 | 0.2630 | yes | 0.0001 | yes |
| s4 | RobustMPC | ssim_db | NI | +0.1756 | [+0.1580, +0.1940] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s4 | BOLA | qoe_lin | sup | +0.8065 | [+0.7490, +0.8669] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | rebuffer_s | sup | +0.0412 | [+0.0219, +0.0643] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | rebuffer_ratio | sup | +0.000199 | [+0.000108, +0.000306] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | stall_count | sup | +0.0207 | [+0.0113, +0.0317] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | longest_stall_s | sup | +0.0354 | [+0.0187, +0.0541] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | stalled | sup | +0.0167 | [+0.0099, +0.0238] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | p1203 | sup | +0.0603 | [+0.0512, +0.0696] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s4 | BOLA | bitrate_mbps | NI | +0.8565 | [+0.7970, +0.9204] | 0.0001 | 0.2661 | yes | 0.0001 | yes |
| s4 | BOLA | ssim_db | NI | +0.1325 | [+0.1205, +0.1451] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | qoe_lin | sup | +0.4345 | [+0.3839, +0.4875] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | rebuffer_s | sup | +0.2615 | [+0.1929, +0.3363] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | rebuffer_ratio | sup | +0.0013 | [+0.000951, +0.0016] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | stall_count | sup | +0.2400 | [+0.1713, +0.3177] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | longest_stall_s | sup | +0.1371 | [+0.1027, +0.1748] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | stalled | sup | +0.0667 | [+0.0539, +0.0797] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | p1203 | sup | +0.0832 | [+0.0685, +0.0988] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | startup_s | NI | +0.1057 | [+0.0999, +0.1116] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | bitrate_mbps | NI | +0.2766 | [+0.2415, +0.3128] | 0.0001 | 0.2777 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | ssim_db | NI | -0.0185 | [-0.0338, -0.0026] | 0.0001 | 0.2000 | yes | 0.0001 | yes |

</details>

Secondary metrics (reported in full, not decisive; positive = ML better): Puffer's SSIM-QoE (`ssim_qoe`) and SSIM variation (`ssim_var_db`).

| unit | comparator | metric | diff (ML better > 0) | 95% CI | one-sided p |
|---|---|---|---|---|---|
| mean | Fugu | ssim_qoe | -0.2934 | [-0.3262, -0.2484] | 1.0000 |
| mean | Fugu | ssim_var_db | -0.9541 | [-0.9660, -0.9411] | 1.0000 |
| mean | BBA | ssim_qoe | -0.0039 | [-0.0767, +0.0973] | 0.5699 |
| mean | BBA | ssim_var_db | -0.0559 | [-0.0636, -0.0482] | 1.0000 |
| mean | MPC | ssim_qoe | +0.0478 | [+0.0262, +0.0725] | 0.0001 |
| mean | MPC | ssim_var_db | -0.0507 | [-0.0575, -0.0442] | 1.0000 |
| mean | RobustMPC | ssim_qoe | +0.0864 | [+0.0704, +0.1026] | 0.0001 |
| mean | RobustMPC | ssim_var_db | -0.1027 | [-0.1139, -0.0922] | 1.0000 |
| mean | BOLA | ssim_qoe | +0.0634 | [+0.0497, +0.0777] | 0.0001 |
| mean | BOLA | ssim_var_db | -0.0858 | [-0.0944, -0.0776] | 1.0000 |
| mean | Pensieve-Puffer | ssim_qoe | +0.0315 | [-0.0018, +0.0678] | 0.0320 |
| mean | Pensieve-Puffer | ssim_var_db | -0.0561 | [-0.0646, -0.0480] | 1.0000 |
| s0 | Fugu | ssim_qoe | -0.2935 | [-0.3265, -0.2479] | 1.0000 |
| s0 | Fugu | ssim_var_db | -0.9549 | [-0.9671, -0.9418] | 1.0000 |
| s0 | BBA | ssim_qoe | -0.0040 | [-0.0773, +0.0977] | 0.5718 |
| s0 | BBA | ssim_var_db | -0.0567 | [-0.0648, -0.0487] | 1.0000 |
| s0 | MPC | ssim_qoe | +0.0476 | [+0.0259, +0.0728] | 0.0001 |
| s0 | MPC | ssim_var_db | -0.0515 | [-0.0589, -0.0445] | 1.0000 |
| s0 | RobustMPC | ssim_qoe | +0.0862 | [+0.0700, +0.1030] | 0.0001 |
| s0 | RobustMPC | ssim_var_db | -0.1035 | [-0.1152, -0.0926] | 1.0000 |
| s0 | BOLA | ssim_qoe | +0.0633 | [+0.0490, +0.0779] | 0.0001 |
| s0 | BOLA | ssim_var_db | -0.0867 | [-0.0958, -0.0781] | 1.0000 |
| s0 | Pensieve-Puffer | ssim_qoe | +0.0313 | [-0.0022, +0.0675] | 0.0342 |
| s0 | Pensieve-Puffer | ssim_var_db | -0.0570 | [-0.0659, -0.0484] | 1.0000 |
| s1 | Fugu | ssim_qoe | -0.2929 | [-0.3257, -0.2474] | 1.0000 |
| s1 | Fugu | ssim_var_db | -0.9523 | [-0.9646, -0.9392] | 1.0000 |
| s1 | BBA | ssim_qoe | -0.0034 | [-0.0766, +0.0978] | 0.5640 |
| s1 | BBA | ssim_var_db | -0.0540 | [-0.0620, -0.0462] | 1.0000 |
| s1 | MPC | ssim_qoe | +0.0483 | [+0.0266, +0.0734] | 0.0001 |
| s1 | MPC | ssim_var_db | -0.0489 | [-0.0560, -0.0421] | 1.0000 |
| s1 | RobustMPC | ssim_qoe | +0.0869 | [+0.0703, +0.1035] | 0.0001 |
| s1 | RobustMPC | ssim_var_db | -0.1009 | [-0.1120, -0.0904] | 1.0000 |
| s1 | BOLA | ssim_qoe | +0.0639 | [+0.0495, +0.0788] | 0.0001 |
| s1 | BOLA | ssim_var_db | -0.0840 | [-0.0927, -0.0757] | 1.0000 |
| s1 | Pensieve-Puffer | ssim_qoe | +0.0320 | [-0.0017, +0.0684] | 0.0311 |
| s1 | Pensieve-Puffer | ssim_var_db | -0.0543 | [-0.0627, -0.0461] | 1.0000 |
| s2 | Fugu | ssim_qoe | -0.2910 | [-0.3240, -0.2457] | 1.0000 |
| s2 | Fugu | ssim_var_db | -0.9525 | [-0.9646, -0.9396] | 1.0000 |
| s2 | BBA | ssim_qoe | -0.0015 | [-0.0746, +0.0997] | 0.5524 |
| s2 | BBA | ssim_var_db | -0.0543 | [-0.0621, -0.0466] | 1.0000 |
| s2 | MPC | ssim_qoe | +0.0502 | [+0.0285, +0.0749] | 0.0001 |
| s2 | MPC | ssim_var_db | -0.0491 | [-0.0561, -0.0425] | 1.0000 |
| s2 | RobustMPC | ssim_qoe | +0.0887 | [+0.0729, +0.1051] | 0.0001 |
| s2 | RobustMPC | ssim_var_db | -0.1012 | [-0.1123, -0.0906] | 1.0000 |
| s2 | BOLA | ssim_qoe | +0.0658 | [+0.0519, +0.0800] | 0.0001 |
| s2 | BOLA | ssim_var_db | -0.0843 | [-0.0929, -0.0759] | 1.0000 |
| s2 | Pensieve-Puffer | ssim_qoe | +0.0338 | [+0.000762, +0.0698] | 0.0226 |
| s2 | Pensieve-Puffer | ssim_var_db | -0.0546 | [-0.0630, -0.0464] | 1.0000 |
| s3 | Fugu | ssim_qoe | -0.2950 | [-0.3284, -0.2499] | 1.0000 |
| s3 | Fugu | ssim_var_db | -0.9537 | [-0.9661, -0.9404] | 1.0000 |
| s3 | BBA | ssim_qoe | -0.0055 | [-0.0788, +0.0962] | 0.5830 |
| s3 | BBA | ssim_var_db | -0.0555 | [-0.0638, -0.0473] | 1.0000 |
| s3 | MPC | ssim_qoe | +0.0462 | [+0.0241, +0.0711] | 0.0001 |
| s3 | MPC | ssim_var_db | -0.0503 | [-0.0576, -0.0433] | 1.0000 |
| s3 | RobustMPC | ssim_qoe | +0.0848 | [+0.0680, +0.1017] | 0.0001 |
| s3 | RobustMPC | ssim_var_db | -0.1023 | [-0.1138, -0.0916] | 1.0000 |
| s3 | BOLA | ssim_qoe | +0.0618 | [+0.0472, +0.0769] | 0.0001 |
| s3 | BOLA | ssim_var_db | -0.0855 | [-0.0946, -0.0769] | 1.0000 |
| s3 | Pensieve-Puffer | ssim_qoe | +0.0299 | [-0.0037, +0.0663] | 0.0406 |
| s3 | Pensieve-Puffer | ssim_var_db | -0.0558 | [-0.0645, -0.0475] | 1.0000 |
| s4 | Fugu | ssim_qoe | -0.2944 | [-0.3276, -0.2493] | 1.0000 |
| s4 | Fugu | ssim_var_db | -0.9570 | [-0.9694, -0.9439] | 1.0000 |
| s4 | BBA | ssim_qoe | -0.0049 | [-0.0783, +0.0966] | 0.5780 |
| s4 | BBA | ssim_var_db | -0.0587 | [-0.0668, -0.0508] | 1.0000 |
| s4 | MPC | ssim_qoe | +0.0467 | [+0.0250, +0.0718] | 0.0001 |
| s4 | MPC | ssim_var_db | -0.0536 | [-0.0608, -0.0467] | 1.0000 |
| s4 | RobustMPC | ssim_qoe | +0.0853 | [+0.0689, +0.1021] | 0.0001 |
| s4 | RobustMPC | ssim_var_db | -0.1056 | [-0.1171, -0.0947] | 1.0000 |
| s4 | BOLA | ssim_qoe | +0.0624 | [+0.0481, +0.0774] | 0.0001 |
| s4 | BOLA | ssim_var_db | -0.0887 | [-0.0980, -0.0798] | 1.0000 |
| s4 | Pensieve-Puffer | ssim_qoe | +0.0304 | [-0.0034, +0.0673] | 0.0403 |
| s4 | Pensieve-Puffer | ssim_var_db | -0.0590 | [-0.0679, -0.0503] | 1.0000 |

### 2.3 test13, simulator

**PREREG_R13 test13** (simulator; 3000 windows; alpha 0.05; PASS True, 360 of 360; second seed PASS True, 360 of 360; file `p13_runs/sealed_test13/look.json`)

Unit `mean` (the 5-seed mean): 60 of 60 tests pass.

| unit | comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | pass (2nd seed) |
|---|---|---|---|---|---|---|---|---|---|---|
| mean | Fugu | qoe_lin | sup | +8.5176 | [+8.4114, +8.6211] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | rebuffer_s | sup | +0.6433 | [+0.4967, +0.8142] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | rebuffer_ratio | sup | +0.0028 | [+0.0023, +0.0034] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | stall_count | sup | +0.2713 | [+0.2226, +0.3248] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | longest_stall_s | sup | +0.3518 | [+0.2799, +0.4344] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | stalled | sup | +0.0944 | [+0.0826, +0.1061] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | p1203 | sup | +1.2420 | [+1.2268, +1.2574] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Fugu | startup_s | NI | -4.48e-19 | [-3.62e-18, +2.01e-18] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| mean | Fugu | bitrate_mbps | NI | +3.4521 | [+3.3881, +3.5126] | 0.0001 | 0.1992 | yes | 0.0001 | yes |
| mean | Fugu | ssim_db | NI | +0.4931 | [+0.4796, +0.5060] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| mean | BBA | qoe_lin | sup | +1.7180 | [+1.6056, +1.8404] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | rebuffer_s | sup | +0.9943 | [+0.7722, +1.2412] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | rebuffer_ratio | sup | +0.0042 | [+0.0034, +0.0051] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | stall_count | sup | +0.5533 | [+0.4467, +0.6672] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | longest_stall_s | sup | +0.3586 | [+0.2865, +0.4479] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | stalled | sup | +0.0761 | [+0.0659, +0.0868] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | p1203 | sup | +0.0533 | [+0.0426, +0.0648] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BBA | startup_s | NI | +0.5366 | [+0.4718, +0.6077] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| mean | BBA | bitrate_mbps | NI | +0.5503 | [+0.5171, +0.5853] | 0.0001 | 0.2573 | yes | 0.0001 | yes |
| mean | BBA | ssim_db | NI | -0.1455 | [-0.1557, -0.1355] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| mean | MPC | qoe_lin | sup | +0.4631 | [+0.4266, +0.5027] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | rebuffer_s | sup | +0.4071 | [+0.3371, +0.4890] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | rebuffer_ratio | sup | +0.0019 | [+0.0016, +0.0023] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | stall_count | sup | +0.2389 | [+0.2060, +0.2738] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | longest_stall_s | sup | +0.2785 | [+0.2309, +0.3320] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | stalled | sup | +0.0974 | [+0.0857, +0.1091] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | p1203 | sup | +0.0435 | [+0.0361, +0.0508] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | MPC | startup_s | NI | -4.48e-19 | [-3.62e-18, +2.01e-18] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| mean | MPC | bitrate_mbps | NI | +0.3121 | [+0.2876, +0.3373] | 0.0001 | 0.2620 | yes | 0.0001 | yes |
| mean | MPC | ssim_db | NI | +0.0027 | [-0.0066, +0.0121] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| mean | RobustMPC | qoe_lin | sup | +1.1405 | [+1.0814, +1.2014] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | RobustMPC | rebuffer_s | sup | +0.0807 | [+0.0454, +0.1221] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | RobustMPC | rebuffer_ratio | sup | +0.000378 | [+0.000214, +0.000564] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | RobustMPC | stall_count | sup | +0.0126 | [+0.0040, +0.0213] | 0.0030 | 0 | yes | 0.0024 | yes |
| mean | RobustMPC | longest_stall_s | sup | +0.0870 | [+0.0522, +0.1288] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | RobustMPC | stalled | sup | +0.0137 | [+0.0077, +0.0198] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | RobustMPC | p1203 | sup | +0.1264 | [+0.1156, +0.1377] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | RobustMPC | startup_s | NI | -4.48e-19 | [-3.62e-18, +2.01e-18] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| mean | RobustMPC | bitrate_mbps | NI | +1.2452 | [+1.1829, +1.3090] | 0.0001 | 0.2434 | yes | 0.0001 | yes |
| mean | RobustMPC | ssim_db | NI | +0.2215 | [+0.2050, +0.2382] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| mean | BOLA | qoe_lin | sup | +0.9825 | [+0.9298, +1.0385] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BOLA | rebuffer_s | sup | +0.0945 | [+0.0579, +0.1353] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BOLA | rebuffer_ratio | sup | +0.000439 | [+0.000271, +0.000622] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BOLA | stall_count | sup | +0.0153 | [+0.0062, +0.0248] | 0.0005 | 0 | yes | 0.0001 | yes |
| mean | BOLA | longest_stall_s | sup | +0.0867 | [+0.0528, +0.1251] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BOLA | stalled | sup | +0.0111 | [+0.0055, +0.0167] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BOLA | p1203 | sup | +0.0747 | [+0.0658, +0.0840] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | BOLA | startup_s | NI | -4.48e-19 | [-3.62e-18, +2.01e-18] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| mean | BOLA | bitrate_mbps | NI | +1.0517 | [+0.9957, +1.1103] | 0.0001 | 0.2473 | yes | 0.0001 | yes |
| mean | BOLA | ssim_db | NI | +0.1504 | [+0.1392, +0.1620] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | qoe_lin | sup | +0.5410 | [+0.4950, +0.5894] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | rebuffer_s | sup | +0.5403 | [+0.4480, +0.6399] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | rebuffer_ratio | sup | +0.0026 | [+0.0022, +0.0030] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | stall_count | sup | +0.4323 | [+0.3490, +0.5226] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | longest_stall_s | sup | +0.2671 | [+0.2172, +0.3232] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | stalled | sup | +0.0864 | [+0.0745, +0.0985] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | p1203 | sup | +0.1171 | [+0.1019, +0.1328] | 0.0001 | 0 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | startup_s | NI | +0.1058 | [+0.1012, +0.1107] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | bitrate_mbps | NI | +0.3012 | [+0.2713, +0.3326] | 0.0001 | 0.2623 | yes | 0.0001 | yes |
| mean | Pensieve-Puffer | ssim_db | NI | +0.0069 | [-0.0077, +0.0217] | 0.0001 | 0.2000 | yes | 0.0001 | yes |

<details>
<summary>Unit `s0`: 60 of 60 tests pass (click to expand)</summary>

| unit | comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | pass (2nd seed) |
|---|---|---|---|---|---|---|---|---|---|---|
| s0 | Fugu | qoe_lin | sup | +8.5191 | [+8.4120, +8.6226] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | rebuffer_s | sup | +0.6453 | [+0.4976, +0.8159] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | rebuffer_ratio | sup | +0.0028 | [+0.0023, +0.0035] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | stall_count | sup | +0.2697 | [+0.2205, +0.3232] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | longest_stall_s | sup | +0.3523 | [+0.2804, +0.4348] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | stalled | sup | +0.0933 | [+0.0812, +0.1054] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | p1203 | sup | +1.2404 | [+1.2247, +1.2561] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Fugu | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s0 | Fugu | bitrate_mbps | NI | +3.4549 | [+3.3916, +3.5155] | 0.0001 | 0.1992 | yes | 0.0001 | yes |
| s0 | Fugu | ssim_db | NI | +0.4939 | [+0.4802, +0.5070] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s0 | BBA | qoe_lin | sup | +1.7195 | [+1.6059, +1.8428] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | rebuffer_s | sup | +0.9963 | [+0.7742, +1.2436] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | rebuffer_ratio | sup | +0.0042 | [+0.0034, +0.0051] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | stall_count | sup | +0.5517 | [+0.4446, +0.6654] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | longest_stall_s | sup | +0.3591 | [+0.2875, +0.4483] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | stalled | sup | +0.0750 | [+0.0648, +0.0860] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | p1203 | sup | +0.0517 | [+0.0405, +0.0633] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BBA | startup_s | NI | +0.5366 | [+0.4718, +0.6077] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s0 | BBA | bitrate_mbps | NI | +0.5531 | [+0.5196, +0.5885] | 0.0001 | 0.2573 | yes | 0.0001 | yes |
| s0 | BBA | ssim_db | NI | -0.1447 | [-0.1552, -0.1345] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s0 | MPC | qoe_lin | sup | +0.4646 | [+0.4275, +0.5050] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | rebuffer_s | sup | +0.4091 | [+0.3391, +0.4903] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | rebuffer_ratio | sup | +0.0020 | [+0.0016, +0.0023] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | stall_count | sup | +0.2373 | [+0.2047, +0.2721] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | longest_stall_s | sup | +0.2790 | [+0.2317, +0.3322] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | stalled | sup | +0.0963 | [+0.0844, +0.1080] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | p1203 | sup | +0.0418 | [+0.0337, +0.0498] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | MPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s0 | MPC | bitrate_mbps | NI | +0.3150 | [+0.2902, +0.3406] | 0.0001 | 0.2620 | yes | 0.0001 | yes |
| s0 | MPC | ssim_db | NI | +0.0035 | [-0.0060, +0.0131] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s0 | RobustMPC | qoe_lin | sup | +1.1420 | [+1.0833, +1.2033] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | RobustMPC | rebuffer_s | sup | +0.0828 | [+0.0493, +0.1220] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | RobustMPC | rebuffer_ratio | sup | +0.000386 | [+0.000232, +0.000563] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | RobustMPC | stall_count | sup | +0.0110 | [+0.0020, +0.0202] | 0.0104 | 0 | yes | 0.0114 | yes |
| s0 | RobustMPC | longest_stall_s | sup | +0.0875 | [+0.0539, +0.1282] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | RobustMPC | stalled | sup | +0.0127 | [+0.0066, +0.0188] | 0.0003 | 0 | yes | 0.0002 | yes |
| s0 | RobustMPC | p1203 | sup | +0.1248 | [+0.1135, +0.1365] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | RobustMPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s0 | RobustMPC | bitrate_mbps | NI | +1.2481 | [+1.1854, +1.3123] | 0.0001 | 0.2434 | yes | 0.0001 | yes |
| s0 | RobustMPC | ssim_db | NI | +0.2223 | [+0.2058, +0.2392] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s0 | BOLA | qoe_lin | sup | +0.9840 | [+0.9305, +1.0402] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BOLA | rebuffer_s | sup | +0.0965 | [+0.0615, +0.1363] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BOLA | rebuffer_ratio | sup | +0.000448 | [+0.000288, +0.000627] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BOLA | stall_count | sup | +0.0137 | [+0.0043, +0.0234] | 0.0015 | 0 | yes | 0.0014 | yes |
| s0 | BOLA | longest_stall_s | sup | +0.0872 | [+0.0545, +0.1248] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BOLA | stalled | sup | +0.0100 | [+0.0043, +0.0158] | 0.0003 | 0 | yes | 0.0006 | yes |
| s0 | BOLA | p1203 | sup | +0.0731 | [+0.0637, +0.0828] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | BOLA | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s0 | BOLA | bitrate_mbps | NI | +1.0546 | [+0.9984, +1.1135] | 0.0001 | 0.2473 | yes | 0.0001 | yes |
| s0 | BOLA | ssim_db | NI | +0.1512 | [+0.1399, +0.1629] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | qoe_lin | sup | +0.5425 | [+0.4955, +0.5917] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | rebuffer_s | sup | +0.5424 | [+0.4502, +0.6416] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | rebuffer_ratio | sup | +0.0026 | [+0.0022, +0.0031] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | stall_count | sup | +0.4307 | [+0.3477, +0.5212] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | longest_stall_s | sup | +0.2676 | [+0.2176, +0.3237] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | stalled | sup | +0.0853 | [+0.0733, +0.0975] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | p1203 | sup | +0.1155 | [+0.1001, +0.1314] | 0.0001 | 0 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | startup_s | NI | +0.1058 | [+0.1012, +0.1107] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | bitrate_mbps | NI | +0.3041 | [+0.2737, +0.3359] | 0.0001 | 0.2623 | yes | 0.0001 | yes |
| s0 | Pensieve-Puffer | ssim_db | NI | +0.0077 | [-0.0069, +0.0227] | 0.0001 | 0.2000 | yes | 0.0001 | yes |

</details>

<details>
<summary>Unit `s1`: 60 of 60 tests pass (click to expand)</summary>

| unit | comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | pass (2nd seed) |
|---|---|---|---|---|---|---|---|---|---|---|
| s1 | Fugu | qoe_lin | sup | +8.5182 | [+8.4114, +8.6224] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | rebuffer_s | sup | +0.6461 | [+0.4983, +0.8177] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | rebuffer_ratio | sup | +0.0028 | [+0.0023, +0.0035] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | stall_count | sup | +0.2740 | [+0.2252, +0.3280] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | longest_stall_s | sup | +0.3537 | [+0.2808, +0.4376] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | stalled | sup | +0.0960 | [+0.0839, +0.1080] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | p1203 | sup | +1.2395 | [+1.2240, +1.2551] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Fugu | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s1 | Fugu | bitrate_mbps | NI | +3.4490 | [+3.3845, +3.5096] | 0.0001 | 0.1992 | yes | 0.0001 | yes |
| s1 | Fugu | ssim_db | NI | +0.4908 | [+0.4770, +0.5039] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s1 | BBA | qoe_lin | sup | +1.7187 | [+1.6052, +1.8412] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | rebuffer_s | sup | +0.9971 | [+0.7722, +1.2454] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | rebuffer_ratio | sup | +0.0042 | [+0.0034, +0.0051] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | stall_count | sup | +0.5560 | [+0.4489, +0.6706] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | longest_stall_s | sup | +0.3605 | [+0.2881, +0.4499] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | stalled | sup | +0.0777 | [+0.0674, +0.0886] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | p1203 | sup | +0.0508 | [+0.0395, +0.0626] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BBA | startup_s | NI | +0.5366 | [+0.4718, +0.6077] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s1 | BBA | bitrate_mbps | NI | +0.5471 | [+0.5137, +0.5822] | 0.0001 | 0.2573 | yes | 0.0001 | yes |
| s1 | BBA | ssim_db | NI | -0.1478 | [-0.1585, -0.1377] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s1 | MPC | qoe_lin | sup | +0.4638 | [+0.4267, +0.5036] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | rebuffer_s | sup | +0.4099 | [+0.3389, +0.4923] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | rebuffer_ratio | sup | +0.0020 | [+0.0016, +0.0023] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | stall_count | sup | +0.2417 | [+0.2083, +0.2773] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | longest_stall_s | sup | +0.2804 | [+0.2313, +0.3356] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | stalled | sup | +0.0990 | [+0.0869, +0.1111] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | p1203 | sup | +0.0410 | [+0.0332, +0.0488] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | MPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s1 | MPC | bitrate_mbps | NI | +0.3090 | [+0.2843, +0.3344] | 0.0001 | 0.2620 | yes | 0.0001 | yes |
| s1 | MPC | ssim_db | NI | +0.000366 | [-0.0092, +0.0100] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s1 | RobustMPC | qoe_lin | sup | +1.1412 | [+1.0818, +1.2023] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | RobustMPC | rebuffer_s | sup | +0.0835 | [+0.0464, +0.1263] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | RobustMPC | rebuffer_ratio | sup | +0.000391 | [+0.00022, +0.000585] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | RobustMPC | stall_count | sup | +0.0153 | [+0.0058, +0.0248] | 0.0011 | 0 | yes | 0.0013 | yes |
| s1 | RobustMPC | longest_stall_s | sup | +0.0889 | [+0.0528, +0.1316] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | RobustMPC | stalled | sup | +0.0153 | [+0.0087, +0.0220] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | RobustMPC | p1203 | sup | +0.1239 | [+0.1128, +0.1355] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | RobustMPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s1 | RobustMPC | bitrate_mbps | NI | +1.2421 | [+1.1800, +1.3061] | 0.0001 | 0.2434 | yes | 0.0001 | yes |
| s1 | RobustMPC | ssim_db | NI | +0.2192 | [+0.2026, +0.2362] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s1 | BOLA | qoe_lin | sup | +0.9831 | [+0.9302, +1.0397] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BOLA | rebuffer_s | sup | +0.0973 | [+0.0590, +0.1392] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BOLA | rebuffer_ratio | sup | +0.000453 | [+0.000277, +0.000644] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BOLA | stall_count | sup | +0.0180 | [+0.0084, +0.0282] | 0.0003 | 0 | yes | 0.0001 | yes |
| s1 | BOLA | longest_stall_s | sup | +0.0886 | [+0.0534, +0.1287] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BOLA | stalled | sup | +0.0127 | [+0.0065, +0.0190] | 0.0002 | 0 | yes | 0.0001 | yes |
| s1 | BOLA | p1203 | sup | +0.0722 | [+0.0631, +0.0818] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | BOLA | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s1 | BOLA | bitrate_mbps | NI | +1.0486 | [+0.9927, +1.1069] | 0.0001 | 0.2473 | yes | 0.0001 | yes |
| s1 | BOLA | ssim_db | NI | +0.1481 | [+0.1367, +0.1598] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | qoe_lin | sup | +0.5417 | [+0.4951, +0.5902] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | rebuffer_s | sup | +0.5431 | [+0.4509, +0.6431] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | rebuffer_ratio | sup | +0.0026 | [+0.0022, +0.0031] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | stall_count | sup | +0.4350 | [+0.3516, +0.5249] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | longest_stall_s | sup | +0.2690 | [+0.2183, +0.3256] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | stalled | sup | +0.0880 | [+0.0759, +0.1003] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | p1203 | sup | +0.1146 | [+0.0993, +0.1304] | 0.0001 | 0 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | startup_s | NI | +0.1058 | [+0.1012, +0.1107] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | bitrate_mbps | NI | +0.2981 | [+0.2683, +0.3292] | 0.0001 | 0.2623 | yes | 0.0001 | yes |
| s1 | Pensieve-Puffer | ssim_db | NI | +0.0046 | [-0.0101, +0.0196] | 0.0001 | 0.2000 | yes | 0.0001 | yes |

</details>

<details>
<summary>Unit `s2`: 60 of 60 tests pass (click to expand)</summary>

| unit | comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | pass (2nd seed) |
|---|---|---|---|---|---|---|---|---|---|---|
| s2 | Fugu | qoe_lin | sup | +8.5122 | [+8.4051, +8.6160] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | rebuffer_s | sup | +0.6456 | [+0.4985, +0.8168] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | rebuffer_ratio | sup | +0.0028 | [+0.0023, +0.0035] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | stall_count | sup | +0.2727 | [+0.2240, +0.3263] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | longest_stall_s | sup | +0.3542 | [+0.2818, +0.4382] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | stalled | sup | +0.0943 | [+0.0824, +0.1065] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | p1203 | sup | +1.2415 | [+1.2260, +1.2569] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Fugu | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s2 | Fugu | bitrate_mbps | NI | +3.4521 | [+3.3883, +3.5130] | 0.0001 | 0.1992 | yes | 0.0001 | yes |
| s2 | Fugu | ssim_db | NI | +0.4919 | [+0.4782, +0.5048] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s2 | BBA | qoe_lin | sup | +1.7127 | [+1.5994, +1.8353] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | rebuffer_s | sup | +0.9966 | [+0.7748, +1.2445] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | rebuffer_ratio | sup | +0.0042 | [+0.0034, +0.0051] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | stall_count | sup | +0.5547 | [+0.4478, +0.6682] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | longest_stall_s | sup | +0.3610 | [+0.2883, +0.4513] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | stalled | sup | +0.0760 | [+0.0655, +0.0870] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | p1203 | sup | +0.0528 | [+0.0417, +0.0645] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BBA | startup_s | NI | +0.5366 | [+0.4718, +0.6077] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s2 | BBA | bitrate_mbps | NI | +0.5502 | [+0.5167, +0.5856] | 0.0001 | 0.2573 | yes | 0.0001 | yes |
| s2 | BBA | ssim_db | NI | -0.1467 | [-0.1575, -0.1365] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s2 | MPC | qoe_lin | sup | +0.4578 | [+0.4211, +0.4976] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | rebuffer_s | sup | +0.4094 | [+0.3384, +0.4917] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | rebuffer_ratio | sup | +0.0020 | [+0.0016, +0.0023] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | stall_count | sup | +0.2403 | [+0.2067, +0.2756] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | longest_stall_s | sup | +0.2809 | [+0.2326, +0.3355] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | stalled | sup | +0.0973 | [+0.0854, +0.1092] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | p1203 | sup | +0.0430 | [+0.0350, +0.0507] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | MPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s2 | MPC | bitrate_mbps | NI | +0.3121 | [+0.2875, +0.3375] | 0.0001 | 0.2620 | yes | 0.0001 | yes |
| s2 | MPC | ssim_db | NI | +0.0014 | [-0.0080, +0.0109] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s2 | RobustMPC | qoe_lin | sup | +1.1351 | [+1.0759, +1.1962] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | RobustMPC | rebuffer_s | sup | +0.0830 | [+0.0454, +0.1261] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | RobustMPC | rebuffer_ratio | sup | +0.00039 | [+0.000217, +0.000584] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | RobustMPC | stall_count | sup | +0.0140 | [+0.0047, +0.0231] | 0.0027 | 0 | yes | 0.0016 | yes |
| s2 | RobustMPC | longest_stall_s | sup | +0.0894 | [+0.0533, +0.1328] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | RobustMPC | stalled | sup | +0.0137 | [+0.0073, +0.0202] | 0.0002 | 0 | yes | 0.0001 | yes |
| s2 | RobustMPC | p1203 | sup | +0.1259 | [+0.1147, +0.1374] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | RobustMPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s2 | RobustMPC | bitrate_mbps | NI | +1.2452 | [+1.1826, +1.3096] | 0.0001 | 0.2434 | yes | 0.0001 | yes |
| s2 | RobustMPC | ssim_db | NI | +0.2203 | [+0.2035, +0.2372] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s2 | BOLA | qoe_lin | sup | +0.9771 | [+0.9238, +1.0333] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BOLA | rebuffer_s | sup | +0.0968 | [+0.0578, +0.1392] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BOLA | rebuffer_ratio | sup | +0.000452 | [+0.000274, +0.000644] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BOLA | stall_count | sup | +0.0167 | [+0.0069, +0.0270] | 0.0005 | 0 | yes | 0.0002 | yes |
| s2 | BOLA | longest_stall_s | sup | +0.0891 | [+0.0546, +0.1289] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BOLA | stalled | sup | +0.0110 | [+0.0051, +0.0171] | 0.0002 | 0 | yes | 0.0002 | yes |
| s2 | BOLA | p1203 | sup | +0.0742 | [+0.0650, +0.0837] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | BOLA | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s2 | BOLA | bitrate_mbps | NI | +1.0517 | [+0.9955, +1.1105] | 0.0001 | 0.2473 | yes | 0.0001 | yes |
| s2 | BOLA | ssim_db | NI | +0.1491 | [+0.1377, +0.1608] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | qoe_lin | sup | +0.5356 | [+0.4891, +0.5839] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | rebuffer_s | sup | +0.5426 | [+0.4503, +0.6418] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | rebuffer_ratio | sup | +0.0026 | [+0.0022, +0.0031] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | stall_count | sup | +0.4337 | [+0.3505, +0.5239] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | longest_stall_s | sup | +0.2696 | [+0.2190, +0.3262] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | stalled | sup | +0.0863 | [+0.0744, +0.0986] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | p1203 | sup | +0.1166 | [+0.1013, +0.1323] | 0.0001 | 0 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | startup_s | NI | +0.1058 | [+0.1012, +0.1107] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | bitrate_mbps | NI | +0.3012 | [+0.2712, +0.3327] | 0.0001 | 0.2623 | yes | 0.0001 | yes |
| s2 | Pensieve-Puffer | ssim_db | NI | +0.0056 | [-0.0087, +0.0203] | 0.0001 | 0.2000 | yes | 0.0001 | yes |

</details>

<details>
<summary>Unit `s3`: 60 of 60 tests pass (click to expand)</summary>

| unit | comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | pass (2nd seed) |
|---|---|---|---|---|---|---|---|---|---|---|
| s3 | Fugu | qoe_lin | sup | +8.5172 | [+8.4113, +8.6204] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | rebuffer_s | sup | +0.6398 | [+0.4942, +0.8093] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | rebuffer_ratio | sup | +0.0028 | [+0.0022, +0.0034] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | stall_count | sup | +0.2680 | [+0.2194, +0.3211] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | longest_stall_s | sup | +0.3504 | [+0.2793, +0.4318] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | stalled | sup | +0.0930 | [+0.0809, +0.1050] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | p1203 | sup | +1.2445 | [+1.2292, +1.2599] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Fugu | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s3 | Fugu | bitrate_mbps | NI | +3.4469 | [+3.3830, +3.5072] | 0.0001 | 0.1992 | yes | 0.0001 | yes |
| s3 | Fugu | ssim_db | NI | +0.4944 | [+0.4807, +0.5071] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s3 | BBA | qoe_lin | sup | +1.7177 | [+1.6045, +1.8410] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | rebuffer_s | sup | +0.9908 | [+0.7703, +1.2372] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | rebuffer_ratio | sup | +0.0042 | [+0.0034, +0.0051] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | stall_count | sup | +0.5500 | [+0.4435, +0.6629] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | longest_stall_s | sup | +0.3572 | [+0.2852, +0.4465] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | stalled | sup | +0.0747 | [+0.0641, +0.0857] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | p1203 | sup | +0.0558 | [+0.0449, +0.0673] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BBA | startup_s | NI | +0.5366 | [+0.4718, +0.6077] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s3 | BBA | bitrate_mbps | NI | +0.5450 | [+0.5117, +0.5799] | 0.0001 | 0.2573 | yes | 0.0001 | yes |
| s3 | BBA | ssim_db | NI | -0.1442 | [-0.1545, -0.1342] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s3 | MPC | qoe_lin | sup | +0.4627 | [+0.4265, +0.5023] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | rebuffer_s | sup | +0.4036 | [+0.3338, +0.4839] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | rebuffer_ratio | sup | +0.0019 | [+0.0016, +0.0023] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | stall_count | sup | +0.2357 | [+0.2030, +0.2701] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | longest_stall_s | sup | +0.2772 | [+0.2295, +0.3315] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | stalled | sup | +0.0960 | [+0.0842, +0.1078] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | p1203 | sup | +0.0459 | [+0.0384, +0.0536] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | MPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s3 | MPC | bitrate_mbps | NI | +0.3069 | [+0.2821, +0.3323] | 0.0001 | 0.2620 | yes | 0.0001 | yes |
| s3 | MPC | ssim_db | NI | +0.0039 | [-0.0057, +0.0137] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s3 | RobustMPC | qoe_lin | sup | +1.1401 | [+1.0808, +1.2009] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | RobustMPC | rebuffer_s | sup | +0.0772 | [+0.0400, +0.1195] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | RobustMPC | rebuffer_ratio | sup | +0.000361 | [+0.000189, +0.000553] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | RobustMPC | stall_count | sup | +0.0093 | [-0.000331, +0.0187] | 0.0313 | 0 | yes | 0.0301 | yes |
| s3 | RobustMPC | longest_stall_s | sup | +0.0856 | [+0.0495, +0.1286] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | RobustMPC | stalled | sup | +0.0123 | [+0.0059, +0.0190] | 0.0003 | 0 | yes | 0.0002 | yes |
| s3 | RobustMPC | p1203 | sup | +0.1289 | [+0.1178, +0.1403] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | RobustMPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s3 | RobustMPC | bitrate_mbps | NI | +1.2400 | [+1.1779, +1.3037] | 0.0001 | 0.2434 | yes | 0.0001 | yes |
| s3 | RobustMPC | ssim_db | NI | +0.2228 | [+0.2061, +0.2397] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s3 | BOLA | qoe_lin | sup | +0.9821 | [+0.9288, +1.0384] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BOLA | rebuffer_s | sup | +0.0910 | [+0.0534, +0.1325] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BOLA | rebuffer_ratio | sup | +0.000422 | [+0.00025, +0.000609] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BOLA | stall_count | sup | +0.0120 | [+0.0023, +0.0219] | 0.0077 | 0 | yes | 0.0053 | yes |
| s3 | BOLA | longest_stall_s | sup | +0.0853 | [+0.0508, +0.1247] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BOLA | stalled | sup | +0.0097 | [+0.0036, +0.0160] | 0.0009 | 0 | yes | 0.0009 | yes |
| s3 | BOLA | p1203 | sup | +0.0772 | [+0.0680, +0.0866] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | BOLA | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s3 | BOLA | bitrate_mbps | NI | +1.0465 | [+0.9907, +1.1049] | 0.0001 | 0.2473 | yes | 0.0001 | yes |
| s3 | BOLA | ssim_db | NI | +0.1516 | [+0.1402, +0.1635] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | qoe_lin | sup | +0.5406 | [+0.4935, +0.5898] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | rebuffer_s | sup | +0.5368 | [+0.4437, +0.6367] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | rebuffer_ratio | sup | +0.0026 | [+0.0021, +0.0030] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | stall_count | sup | +0.4290 | [+0.3455, +0.5188] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | longest_stall_s | sup | +0.2658 | [+0.2144, +0.3229] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | stalled | sup | +0.0850 | [+0.0727, +0.0974] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | p1203 | sup | +0.1196 | [+0.1044, +0.1355] | 0.0001 | 0 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | startup_s | NI | +0.1058 | [+0.1012, +0.1107] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | bitrate_mbps | NI | +0.2960 | [+0.2659, +0.3275] | 0.0001 | 0.2623 | yes | 0.0001 | yes |
| s3 | Pensieve-Puffer | ssim_db | NI | +0.0081 | [-0.0069, +0.0233] | 0.0001 | 0.2000 | yes | 0.0001 | yes |

</details>

<details>
<summary>Unit `s4`: 60 of 60 tests pass (click to expand)</summary>

| unit | comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | pass (2nd seed) |
|---|---|---|---|---|---|---|---|---|---|---|
| s4 | Fugu | qoe_lin | sup | +8.5211 | [+8.4145, +8.6249] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | rebuffer_s | sup | +0.6397 | [+0.4927, +0.8107] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | rebuffer_ratio | sup | +0.0028 | [+0.0022, +0.0034] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | stall_count | sup | +0.2720 | [+0.2230, +0.3256] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | longest_stall_s | sup | +0.3482 | [+0.2764, +0.4305] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | stalled | sup | +0.0953 | [+0.0833, +0.1073] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | p1203 | sup | +1.2442 | [+1.2287, +1.2598] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Fugu | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s4 | Fugu | bitrate_mbps | NI | +3.4575 | [+3.3942, +3.5182] | 0.0001 | 0.1992 | yes | 0.0001 | yes |
| s4 | Fugu | ssim_db | NI | +0.4947 | [+0.4810, +0.5076] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s4 | BBA | qoe_lin | sup | +1.7216 | [+1.6096, +1.8438] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | rebuffer_s | sup | +0.9907 | [+0.7688, +1.2380] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | rebuffer_ratio | sup | +0.0042 | [+0.0034, +0.0051] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | stall_count | sup | +0.5540 | [+0.4471, +0.6679] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | longest_stall_s | sup | +0.3551 | [+0.2837, +0.4445] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | stalled | sup | +0.0770 | [+0.0666, +0.0878] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | p1203 | sup | +0.0555 | [+0.0443, +0.0674] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BBA | startup_s | NI | +0.5366 | [+0.4718, +0.6077] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s4 | BBA | bitrate_mbps | NI | +0.5557 | [+0.5224, +0.5910] | 0.0001 | 0.2573 | yes | 0.0001 | yes |
| s4 | BBA | ssim_db | NI | -0.1439 | [-0.1544, -0.1338] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s4 | MPC | qoe_lin | sup | +0.4667 | [+0.4302, +0.5059] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | rebuffer_s | sup | +0.4035 | [+0.3338, +0.4845] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | rebuffer_ratio | sup | +0.0019 | [+0.0016, +0.0023] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | stall_count | sup | +0.2397 | [+0.2066, +0.2747] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | longest_stall_s | sup | +0.2750 | [+0.2280, +0.3282] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | stalled | sup | +0.0983 | [+0.0864, +0.1103] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | p1203 | sup | +0.0457 | [+0.0380, +0.0534] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | MPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s4 | MPC | bitrate_mbps | NI | +0.3176 | [+0.2930, +0.3430] | 0.0001 | 0.2620 | yes | 0.0001 | yes |
| s4 | MPC | ssim_db | NI | +0.0042 | [-0.0052, +0.0137] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s4 | RobustMPC | qoe_lin | sup | +1.1440 | [+1.0846, +1.2057] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | RobustMPC | rebuffer_s | sup | +0.0771 | [+0.0420, +0.1178] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | RobustMPC | rebuffer_ratio | sup | +0.00036 | [+0.000199, +0.000546] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | RobustMPC | stall_count | sup | +0.0133 | [+0.0046, +0.0223] | 0.0027 | 0 | yes | 0.0019 | yes |
| s4 | RobustMPC | longest_stall_s | sup | +0.0834 | [+0.0487, +0.1246] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | RobustMPC | stalled | sup | +0.0147 | [+0.0086, +0.0209] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | RobustMPC | p1203 | sup | +0.1286 | [+0.1173, +0.1402] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | RobustMPC | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s4 | RobustMPC | bitrate_mbps | NI | +1.2507 | [+1.1883, +1.3150] | 0.0001 | 0.2434 | yes | 0.0001 | yes |
| s4 | RobustMPC | ssim_db | NI | +0.2231 | [+0.2065, +0.2397] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s4 | BOLA | qoe_lin | sup | +0.9860 | [+0.9330, +1.0419] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | rebuffer_s | sup | +0.0909 | [+0.0545, +0.1309] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | rebuffer_ratio | sup | +0.000422 | [+0.000256, +0.000603] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | stall_count | sup | +0.0160 | [+0.0069, +0.0259] | 0.0005 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | longest_stall_s | sup | +0.0831 | [+0.0492, +0.1212] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | stalled | sup | +0.0120 | [+0.0062, +0.0182] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | p1203 | sup | +0.0769 | [+0.0675, +0.0864] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | BOLA | startup_s | NI | 0 | [0, 0] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s4 | BOLA | bitrate_mbps | NI | +1.0572 | [+1.0009, +1.1157] | 0.0001 | 0.2473 | yes | 0.0001 | yes |
| s4 | BOLA | ssim_db | NI | +0.1519 | [+0.1406, +0.1636] | 0.0001 | 0.2000 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | qoe_lin | sup | +0.5445 | [+0.4982, +0.5931] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | rebuffer_s | sup | +0.5367 | [+0.4449, +0.6363] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | rebuffer_ratio | sup | +0.0026 | [+0.0021, +0.0030] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | stall_count | sup | +0.4330 | [+0.3500, +0.5232] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | longest_stall_s | sup | +0.2636 | [+0.2137, +0.3197] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | stalled | sup | +0.0873 | [+0.0755, +0.0996] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | p1203 | sup | +0.1193 | [+0.1039, +0.1353] | 0.0001 | 0 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | startup_s | NI | +0.1058 | [+0.1012, +0.1107] | 0.0001 | 0.2500 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | bitrate_mbps | NI | +0.3067 | [+0.2766, +0.3380] | 0.0001 | 0.2623 | yes | 0.0001 | yes |
| s4 | Pensieve-Puffer | ssim_db | NI | +0.0084 | [-0.0062, +0.0235] | 0.0001 | 0.2000 | yes | 0.0001 | yes |

</details>

Secondary metrics (reported in full, not decisive; positive = ML better): Puffer's SSIM-QoE (`ssim_qoe`) and SSIM variation (`ssim_var_db`).

| unit | comparator | metric | diff (ML better > 0) | 95% CI | one-sided p |
|---|---|---|---|---|---|
| mean | Fugu | ssim_qoe | -0.1442 | [-0.2049, -0.0740] | 1.0000 |
| mean | Fugu | ssim_var_db | -0.9187 | [-0.9313, -0.9056] | 1.0000 |
| mean | BBA | ssim_qoe | +0.2059 | [+0.1145, +0.3085] | 0.0001 |
| mean | BBA | ssim_var_db | -0.0556 | [-0.0634, -0.0479] | 1.0000 |
| mean | MPC | ssim_qoe | +0.0990 | [+0.0707, +0.1311] | 0.0001 |
| mean | MPC | ssim_var_db | -0.0713 | [-0.0785, -0.0648] | 1.0000 |
| mean | RobustMPC | ssim_qoe | +0.1115 | [+0.0925, +0.1324] | 0.0001 |
| mean | RobustMPC | ssim_var_db | -0.1459 | [-0.1567, -0.1358] | 1.0000 |
| mean | BOLA | ssim_qoe | +0.0705 | [+0.0525, +0.0893] | 0.0001 |
| mean | BOLA | ssim_var_db | -0.1209 | [-0.1298, -0.1126] | 1.0000 |
| mean | Pensieve-Puffer | ssim_qoe | +0.1560 | [+0.1157, +0.1984] | 0.0001 |
| mean | Pensieve-Puffer | ssim_var_db | -0.0729 | [-0.0814, -0.0644] | 1.0000 |
| s0 | Fugu | ssim_qoe | -0.1420 | [-0.2027, -0.0716] | 1.0000 |
| s0 | Fugu | ssim_var_db | -0.9180 | [-0.9309, -0.9046] | 1.0000 |
| s0 | BBA | ssim_qoe | +0.2081 | [+0.1165, +0.3113] | 0.0001 |
| s0 | BBA | ssim_var_db | -0.0550 | [-0.0631, -0.0469] | 1.0000 |
| s0 | MPC | ssim_qoe | +0.1012 | [+0.0724, +0.1337] | 0.0001 |
| s0 | MPC | ssim_var_db | -0.0707 | [-0.0780, -0.0639] | 1.0000 |
| s0 | RobustMPC | ssim_qoe | +0.1138 | [+0.0949, +0.1346] | 0.0001 |
| s0 | RobustMPC | ssim_var_db | -0.1453 | [-0.1561, -0.1348] | 1.0000 |
| s0 | BOLA | ssim_qoe | +0.0728 | [+0.0547, +0.0919] | 0.0001 |
| s0 | BOLA | ssim_var_db | -0.1203 | [-0.1293, -0.1119] | 1.0000 |
| s0 | Pensieve-Puffer | ssim_qoe | +0.1583 | [+0.1179, +0.2014] | 0.0001 |
| s0 | Pensieve-Puffer | ssim_var_db | -0.0723 | [-0.0810, -0.0636] | 1.0000 |
| s1 | Fugu | ssim_qoe | -0.1455 | [-0.2062, -0.0757] | 0.9999 |
| s1 | Fugu | ssim_var_db | -0.9187 | [-0.9315, -0.9056] | 1.0000 |
| s1 | BBA | ssim_qoe | +0.2046 | [+0.1132, +0.3074] | 0.0001 |
| s1 | BBA | ssim_var_db | -0.0557 | [-0.0635, -0.0478] | 1.0000 |
| s1 | MPC | ssim_qoe | +0.0977 | [+0.0690, +0.1304] | 0.0001 |
| s1 | MPC | ssim_var_db | -0.0714 | [-0.0786, -0.0645] | 1.0000 |
| s1 | RobustMPC | ssim_qoe | +0.1103 | [+0.0907, +0.1316] | 0.0001 |
| s1 | RobustMPC | ssim_var_db | -0.1460 | [-0.1567, -0.1357] | 1.0000 |
| s1 | BOLA | ssim_qoe | +0.0693 | [+0.0508, +0.0886] | 0.0001 |
| s1 | BOLA | ssim_var_db | -0.1210 | [-0.1299, -0.1125] | 1.0000 |
| s1 | Pensieve-Puffer | ssim_qoe | +0.1548 | [+0.1142, +0.1977] | 0.0001 |
| s1 | Pensieve-Puffer | ssim_var_db | -0.0730 | [-0.0817, -0.0643] | 1.0000 |
| s2 | Fugu | ssim_qoe | -0.1446 | [-0.2056, -0.0750] | 1.0000 |
| s2 | Fugu | ssim_var_db | -0.9187 | [-0.9317, -0.9055] | 1.0000 |
| s2 | BBA | ssim_qoe | +0.2055 | [+0.1135, +0.3082] | 0.0001 |
| s2 | BBA | ssim_var_db | -0.0557 | [-0.0637, -0.0477] | 1.0000 |
| s2 | MPC | ssim_qoe | +0.0986 | [+0.0697, +0.1311] | 0.0001 |
| s2 | MPC | ssim_var_db | -0.0714 | [-0.0789, -0.0645] | 1.0000 |
| s2 | RobustMPC | ssim_qoe | +0.1112 | [+0.0913, +0.1325] | 0.0001 |
| s2 | RobustMPC | ssim_var_db | -0.1460 | [-0.1571, -0.1356] | 1.0000 |
| s2 | BOLA | ssim_qoe | +0.0701 | [+0.0511, +0.0901] | 0.0001 |
| s2 | BOLA | ssim_var_db | -0.1210 | [-0.1303, -0.1124] | 1.0000 |
| s2 | Pensieve-Puffer | ssim_qoe | +0.1556 | [+0.1149, +0.1984] | 0.0001 |
| s2 | Pensieve-Puffer | ssim_var_db | -0.0730 | [-0.0819, -0.0642] | 1.0000 |
| s3 | Fugu | ssim_qoe | -0.1430 | [-0.2032, -0.0731] | 1.0000 |
| s3 | Fugu | ssim_var_db | -0.9172 | [-0.9300, -0.9041] | 1.0000 |
| s3 | BBA | ssim_qoe | +0.2071 | [+0.1161, +0.3097] | 0.0001 |
| s3 | BBA | ssim_var_db | -0.0542 | [-0.0620, -0.0464] | 1.0000 |
| s3 | MPC | ssim_qoe | +0.1002 | [+0.0721, +0.1323] | 0.0001 |
| s3 | MPC | ssim_var_db | -0.0699 | [-0.0771, -0.0631] | 1.0000 |
| s3 | RobustMPC | ssim_qoe | +0.1128 | [+0.0931, +0.1343] | 0.0001 |
| s3 | RobustMPC | ssim_var_db | -0.1444 | [-0.1553, -0.1342] | 1.0000 |
| s3 | BOLA | ssim_qoe | +0.0718 | [+0.0534, +0.0912] | 0.0001 |
| s3 | BOLA | ssim_var_db | -0.1194 | [-0.1285, -0.1109] | 1.0000 |
| s3 | Pensieve-Puffer | ssim_qoe | +0.1572 | [+0.1164, +0.2002] | 0.0001 |
| s3 | Pensieve-Puffer | ssim_var_db | -0.0714 | [-0.0800, -0.0629] | 1.0000 |
| s4 | Fugu | ssim_qoe | -0.1461 | [-0.2067, -0.0766] | 1.0000 |
| s4 | Fugu | ssim_var_db | -0.9206 | [-0.9336, -0.9073] | 1.0000 |
| s4 | BBA | ssim_qoe | +0.2041 | [+0.1129, +0.3064] | 0.0001 |
| s4 | BBA | ssim_var_db | -0.0576 | [-0.0656, -0.0496] | 1.0000 |
| s4 | MPC | ssim_qoe | +0.0971 | [+0.0690, +0.1292] | 0.0001 |
| s4 | MPC | ssim_var_db | -0.0733 | [-0.0807, -0.0665] | 1.0000 |
| s4 | RobustMPC | ssim_qoe | +0.1097 | [+0.0906, +0.1302] | 0.0001 |
| s4 | RobustMPC | ssim_var_db | -0.1479 | [-0.1587, -0.1375] | 1.0000 |
| s4 | BOLA | ssim_qoe | +0.0687 | [+0.0505, +0.0874] | 0.0001 |
| s4 | BOLA | ssim_var_db | -0.1229 | [-0.1321, -0.1143] | 1.0000 |
| s4 | Pensieve-Puffer | ssim_qoe | +0.1542 | [+0.1142, +0.1969] | 0.0001 |
| s4 | Pensieve-Puffer | ssim_var_db | -0.0749 | [-0.0836, -0.0662] | 1.0000 |

### 2.4 RP9, real browser, final look (the registered FAIL, 47 of 48)

**RP9 rp9 look 3** (real browser; 3000 windows; nominal level 0.04518; decision FAIL, 47 of 48; wrong-side tests: 0; second seed: FAIL, 47 of 48; simulator on the same windows, not registered: PASS, 48 of 48; file `p9_runs/sealed_rp9/look3.json`)

| comparator | test | kind | diff (ML better > 0) | 95% CI | p | margin | pass | p (2nd seed) | 95% CI (2nd seed) | pass (2nd seed) | wrong side |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TTP-MPC | qoe_lin | sup | +0.0130 | [-0.0083, +0.0351] | 0.1068 | 0 | no | 0.1121 | [-0.0090, +0.0348] | no | no |
| TTP-MPC | rebuffer_s | sup | +0.1159 | [+0.0863, +0.1496] | 0.0001 | 0 | yes | 0.0001 | [+0.0862, +0.1489] | yes | no |
| TTP-MPC | rebuffer_ratio | sup | +0.00057 | [+0.000427, +0.000732] | 0.0001 | 0 | yes | 0.0001 | [+0.000426, +0.000728] | yes | no |
| TTP-MPC | stall_count | sup | +0.0683 | [+0.0561, +0.0819] | 0.0001 | 0 | yes | 0.0001 | [+0.0557, +0.0815] | yes | no |
| TTP-MPC | longest_stall_s | sup | +0.0936 | [+0.0696, +0.1213] | 0.0001 | 0 | yes | 0.0001 | [+0.0691, +0.1206] | yes | no |
| TTP-MPC | stalled | sup | +0.0453 | [+0.0375, +0.0538] | 0.0001 | 0 | yes | 0.0001 | [+0.0373, +0.0536] | yes | no |
| TTP-MPC | startup_s | NI | +0.0048 | [-0.00039, +0.0098] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.000465, +0.0099] | yes | no |
| TTP-MPC | bitrate_mbps | NI | -0.0631 | [-0.0746, -0.0518] | 0.0001 | 0.2827 | yes | 0.0001 | [-0.0747, -0.0520] | yes | no |
| TTP-MPC6 | qoe_lin | sup | +0.0455 | [+0.0245, +0.0670] | 0.0001 | 0 | yes | 0.0001 | [+0.0242, +0.0669] | yes | no |
| TTP-MPC6 | rebuffer_s | sup | +0.0936 | [+0.0651, +0.1258] | 0.0001 | 0 | yes | 0.0001 | [+0.0647, +0.1264] | yes | no |
| TTP-MPC6 | rebuffer_ratio | sup | +0.000457 | [+0.000321, +0.00061] | 0.0001 | 0 | yes | 0.0001 | [+0.000318, +0.000612] | yes | no |
| TTP-MPC6 | stall_count | sup | +0.0337 | [+0.0257, +0.0422] | 0.0001 | 0 | yes | 0.0001 | [+0.0257, +0.0420] | yes | no |
| TTP-MPC6 | longest_stall_s | sup | +0.0807 | [+0.0567, +0.1081] | 0.0001 | 0 | yes | 0.0001 | [+0.0562, +0.1086] | yes | no |
| TTP-MPC6 | stalled | sup | +0.0250 | [+0.0193, +0.0312] | 0.0001 | 0 | yes | 0.0001 | [+0.0193, +0.0311] | yes | no |
| TTP-MPC6 | startup_s | NI | +0.0039 | [-0.0013, +0.0090] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.0014, +0.0090] | yes | no |
| TTP-MPC6 | bitrate_mbps | NI | -0.0231 | [-0.0343, -0.0121] | 0.0001 | 0.2819 | yes | 0.0001 | [-0.0344, -0.0123] | yes | no |
| MPC | qoe_lin | sup | +0.9407 | [+0.9083, +0.9749] | 0.0001 | 0 | yes | 0.0001 | [+0.9085, +0.9740] | yes | no |
| MPC | rebuffer_s | sup | +0.1308 | [+0.1024, +0.1623] | 0.0001 | 0 | yes | 0.0001 | [+0.1021, +0.1610] | yes | no |
| MPC | rebuffer_ratio | sup | +0.000649 | [+0.00051, +0.000803] | 0.0001 | 0 | yes | 0.0001 | [+0.000508, +0.000797] | yes | no |
| MPC | stall_count | sup | +0.1197 | [+0.1000, +0.1405] | 0.0001 | 0 | yes | 0.0001 | [+0.0997, +0.1402] | yes | no |
| MPC | longest_stall_s | sup | +0.0956 | [+0.0731, +0.1206] | 0.0001 | 0 | yes | 0.0001 | [+0.0731, +0.1201] | yes | no |
| MPC | stalled | sup | +0.0623 | [+0.0529, +0.0724] | 0.0001 | 0 | yes | 0.0001 | [+0.0526, +0.0722] | yes | no |
| MPC | startup_s | NI | +0.0016 | [-0.0037, +0.0068] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.0036, +0.0069] | yes | no |
| MPC | bitrate_mbps | NI | +0.9002 | [+0.8737, +0.9268] | 0.0001 | 0.2635 | yes | 0.0001 | [+0.8743, +0.9270] | yes | no |
| RobustMPC | qoe_lin | sup | +2.0471 | [+1.9931, +2.1025] | 0.0001 | 0 | yes | 0.0001 | [+1.9938, +2.1013] | yes | no |
| RobustMPC | rebuffer_s | sup | +0.0253 | [+0.0129, +0.0390] | 0.0001 | 0 | yes | 0.0001 | [+0.0132, +0.0389] | yes | no |
| RobustMPC | rebuffer_ratio | sup | +0.000126 | [+6.42e-05, +0.000193] | 0.0001 | 0 | yes | 0.0001 | [+6.55e-05, +0.000193] | yes | no |
| RobustMPC | stall_count | sup | +0.0080 | [+0.0037, +0.0124] | 0.0003 | 0 | yes | 0.0003 | [+0.0037, +0.0126] | yes | no |
| RobustMPC | longest_stall_s | sup | +0.0253 | [+0.0129, +0.0390] | 0.0001 | 0 | yes | 0.0001 | [+0.0131, +0.0388] | yes | no |
| RobustMPC | stalled | sup | +0.0087 | [+0.0044, +0.0130] | 0.0001 | 0 | yes | 0.0002 | [+0.0046, +0.0131] | yes | no |
| RobustMPC | startup_s | NI | -0.0014 | [-0.0066, +0.0038] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.0067, +0.0040] | yes | no |
| RobustMPC | bitrate_mbps | NI | +2.1317 | [+2.0790, +2.1858] | 0.0001 | 0.2388 | yes | 0.0001 | [+2.0784, +2.1852] | yes | no |
| BOLA | qoe_lin | sup | +1.2117 | [+1.1714, +1.2529] | 0.0001 | 0 | yes | 0.0001 | [+1.1721, +1.2522] | yes | no |
| BOLA | rebuffer_s | sup | +0.0357 | [+0.0209, +0.0528] | 0.0001 | 0 | yes | 0.0001 | [+0.0208, +0.0524] | yes | no |
| BOLA | rebuffer_ratio | sup | +0.000175 | [+0.000103, +0.000258] | 0.0001 | 0 | yes | 0.0001 | [+0.000102, +0.000257] | yes | no |
| BOLA | stall_count | sup | +0.0087 | [+0.0043, +0.0132] | 0.0002 | 0 | yes | 0.0001 | [+0.0043, +0.0133] | yes | no |
| BOLA | longest_stall_s | sup | +0.0327 | [+0.0191, +0.0483] | 0.0001 | 0 | yes | 0.0001 | [+0.0190, +0.0484] | yes | no |
| BOLA | stalled | sup | +0.0077 | [+0.0037, +0.0117] | 0.0001 | 0 | yes | 0.0001 | [+0.0039, +0.0116] | yes | no |
| BOLA | startup_s | NI | +0.0024 | [-0.0026, +0.0075] | 0.0001 | 0.2500 | yes | 0.0001 | [-0.0026, +0.0075] | yes | no |
| BOLA | bitrate_mbps | NI | +1.2558 | [+1.2169, +1.2953] | 0.0001 | 0.2563 | yes | 0.0001 | [+1.2172, +1.2955] | yes | no |
| Pensieve-Puffer | qoe_lin | sup | +0.5274 | [+0.4903, +0.5664] | 0.0001 | 0 | yes | 0.0001 | [+0.4903, +0.5665] | yes | no |
| Pensieve-Puffer | rebuffer_s | sup | +0.2236 | [+0.1757, +0.2755] | 0.0001 | 0 | yes | 0.0001 | [+0.1765, +0.2754] | yes | no |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0011 | [+0.000864, +0.0013] | 0.0001 | 0 | yes | 0.0001 | [+0.000867, +0.0013] | yes | no |
| Pensieve-Puffer | stall_count | sup | +0.1953 | [+0.1534, +0.2418] | 0.0001 | 0 | yes | 0.0001 | [+0.1537, +0.2418] | yes | no |
| Pensieve-Puffer | longest_stall_s | sup | +0.1152 | [+0.0902, +0.1432] | 0.0001 | 0 | yes | 0.0001 | [+0.0899, +0.1428] | yes | no |
| Pensieve-Puffer | stalled | sup | +0.0573 | [+0.0481, +0.0668] | 0.0001 | 0 | yes | 0.0001 | [+0.0480, +0.0668] | yes | no |
| Pensieve-Puffer | startup_s | NI | +0.0080 | [+0.0027, +0.0135] | 0.0001 | 0.2500 | yes | 0.0001 | [+0.0026, +0.0135] | yes | no |
| Pensieve-Puffer | bitrate_mbps | NI | +0.4167 | [+0.3939, +0.4402] | 0.0001 | 0.2731 | yes | 0.0001 | [+0.3941, +0.4399] | yes | no |

Sensitivity analysis recorded beside look 3 (`look3_without_moved.json`): the 160 windows moved between machines under Amendment 5 left out, 2840 windows used, same tests and level (0.04518): 47 of 48, decision "not all pass"; weakest: TTP-MPC / qoe_lin (sup): diff +0.0133, 95% CI [-0.0087, +0.0363], p 0.1143, margin 0, pass False.

### 2.5 RP13, real browser

Pending. The single final analysis of all 6000 windows has not been run; no per-test value exists. The table will be read from `p13_runs/sealed_rp13/look.json` by this script once the gate commits it.

## 3. Window flow per registration (drawn -> logged -> played -> analysed)

Every registered week was drawn from the never-read months after the protocol's lock, reading file metadata only; a look analyses the first n windows of the week in hash order. The fields below are those the records hold; where a look file records no exclusion field, none is reported.

### PREREG2

- **Candidate (logged):** c9_ens67 (0986be05).
- **Lock sha256 recorded in the logged row(s):** b882f2f711bc (no separate lock event in LEDGER.jsonl).
- **Draw:** no draw file for this protocol in the records (the week is named in the protocol's PREREG document and in the LEDGER result text quoted below).
- **PREREG2 run:** logged 2026-10-13 19:07 UTC (window count not in the logged row); played and analysed 660 windows (simulator), scored 2026-10-13 19:28 UTC; decision FAIL; pooled QoE pass; Amendment-1 tests 4 of 5; scenarios 4 of 10 (secondary).
- **PREREG2 confirm:** logged 2026-10-13 19:07 UTC (window count not in the logged row); played and analysed 660 windows (simulator), scored 2026-10-13 19:48 UTC; decision FAIL; pooled QoE pass; Amendment-1 tests 4 of 5; scenarios 4 of 10 (secondary).

### PREREG4

- **Candidate (logged):** c2 (2befaa30).
- **Lock sha256 recorded in the logged row(s):** 5a6cf91a20f6 (no separate lock event in LEDGER.jsonl).
- **Draw:** no draw file for this protocol in the records (the week is named in the protocol's PREREG document and in the LEDGER result text quoted below).
- **PREREG4 dev-confirm:** logged 2026-10-16 22:57 UTC (window count not in the logged row); played and analysed 1500 windows (simulator), scored 2026-10-16 23:34 UTC; decision PASS (2nd seed PASS); 21 of 21 (counted from look file).
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- **PREREG4 test:** logged 2026-10-17 10:59 UTC (window count not in the logged row); played and analysed 3000 windows (simulator), scored 2026-10-17 12:21 UTC; decision PASS (2nd seed PASS); 21 of 21 (counted from look file).
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).

### PREREG5

- **Candidate (logged):** c2r (ee7ca747).
- **Lock sha256 recorded in the logged row(s):** 47af1145838b (no separate lock event in LEDGER.jsonl).
- **Draw:** no draw file for this protocol in the records (the week is named in the protocol's PREREG document and in the LEDGER result text quoted below).
- **PREREG5 dev-confirm5:** logged 2026-10-17 22:01 UTC (window count not in the logged row); played and analysed 1500 windows (simulator), scored 2026-10-17 22:36 UTC; decision PASS (2nd seed PASS); 126 of 126 (counted from look file).
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- **PREREG5 test5:** logged 2026-10-17 22:54 UTC (window count not in the logged row); played and analysed 3000 windows (simulator), scored 2026-10-18 00:09 UTC; decision PASS (2nd seed PASS); 126 of 126 (counted from look file).
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- LEDGER `P5-devselect` 2026-10-17 21:59 UTC: PASS for the 5-seed mean and for each of the 5 seeds against all 3 comparators (6 units x 3 comparators x 7 tests), bootstrap seed 7000; confirm seed 7001 PASS. 5-seed mean differences: ttp_mpc: qoe_lin_NI -0.0525, rebuffer_s_sup +0.0884, rebuffer_ratio_sup +0.0004, stall_count_sup +0.0619, longest_stall_s_sup +0.0644, stalled_sup +0.0380, startup_NI +0.0000 | mpc: qoe_lin_sup +0.1773, rebuffer_s_sup +0.2321, rebuffer_ratio_sup +0.0011, stall_count_sup +0.2679, longest_stall_s_sup +0.1410, stalled_sup +0.1220, startup_NI +0.0000 | pensieve_puffer: qoe_lin_sup +0.3399, rebuffer_s_sup +0.2920, rebuffer_ratio_sup +0.0014, stall_count_sup +0.3559, longest_stall_s_sup +0.0899, stalled_sup +0.0613 [...]
- LEDGER `P5-devconfirm` 2026-10-17 22:54 UTC: PASS (5-seed mean and each of ml_s0..4 vs all 3 comparators), confirm bootstrap seed PASS. mean QoE diff: TTP-MPC -0.063 (NI), MPC +0.147 (sup), Pensieve-Puffer +0.337 (sup); all five stall metrics superior vs all three, p<=1e-4
- LEDGER `P5-test` 2026-10-18 00:09 UTC: PASS (5-seed mean and each of ml_s0..4 vs all 3 comparators, all 126 tests), confirm bootstrap seed PASS. 5-seed mean diff in the good direction: TTP-MPC QoE -0.063 (NI, boundary -0.25), rebuffer_s +0.038, ratio +0.0002, count +0.045, longest +0.031, stalled +0.027, startup 0.0 (NI); MPC QoE +0.149 (sup), rebuffer_s +0.105, ratio +0.0005, count +0.169, longest +0.064, stalled +0.068; Pensieve-Puffer QoE +0.264 (sup), rebuffer_s +0.253, ratio +0.0012, count +0.345, longest +0.053, stalled +0.045, startup +0.109. Every p <= 2e-4. Tables: pipeline/p4_runs/p5/test5_c2r/TABLES.md

### PREREG6

- **Candidate (logged):** h1 (d6d5cb10).
- **Candidate frozen** (2026-10-19 17:00 UTC, LEDGER `P6-freeze`): hybrid with the ML's own transmission-time networks (candidate h1: g4 forecasters + ml_ttp_s1..5, dp horizon 12, risk 0.1, stall weight 16, mix 0.5) on dev-select-6 vs the four comparators; claim6.PREREG6_SPEC set from this evidence
- **Lock sha256 recorded in the logged row(s):** 37e626f64cc9 (no separate lock event in LEDGER.jsonl).
- **Draw:** no draw file for this protocol in the records (the week is named in the protocol's PREREG document and in the LEDGER result text quoted below).
- **PREREG6 confirm6:** logged 2026-10-18 21:27 UTC (window count not in the logged row); played and analysed 1500 windows (simulator), scored 2026-10-18 21:54 UTC; decision PASS (2nd seed PASS); 168 of 168 (counted from look file).
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- **PREREG6 test6:** logged 2026-10-18 21:55 UTC (window count not in the logged row); played and analysed 3000 windows (simulator), scored 2026-10-18 22:37 UTC; decision PASS (2nd seed PASS); 168 of 168 (counted from look file).
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- LEDGER `P6-ref` 2026-10-18 02:30 UTC: strict claim FAILS as expected: QoE vs TTP-MPC -0.077 (p=1.0); vs MPC +0.165, vs Pensieve +0.376; stalls better than all (longest stall vs TTP-MPC +0.029 p=0.059, vs Pensieve p=0.081 at n=500). Same picture as the PREREG5 sealed test
- LEDGER `P6-g1` 2026-10-18 05:40 UTC: 5 seeds, risk 0.10: QoE vs TTP-MPC -0.070 (stalled 2.1% vs 5.8%). Seed 0 sweeps: risk 0.2/0.3/0.5/0.7 -> QoE -0.034 plateau, stalls rise toward TTP-MPC; horizon 3 -> QoE -0.016 with stalls equal to TTP-MPC. Gap concentrated on 10..20 Mb/s links (-0.255 QoE/window, -0.53 Mb/s): the path planner holds 10 Mb/s where TTP-MPC holds 16
- LEDGER `P6-g1-dp` 2026-10-18 06:10 UTC: risk 0.1: QoE vs TTP-MPC +0.009 (p 0.21), stall metrics +0.007..+0.012 better (p 0.11..0.31); risk 0.3: QoE +0.007, stalls about equal
- LEDGER `P6-g1-dp-persist` 2026-10-18 06:50 UTC: QoE vs TTP-MPC +0.005/+0.010/+0.016 (best p 0.088 at rho 0.9); stall metrics about equal to TTP-MPC (-0.008..+0.012, all n.s.)
- LEDGER `P6-g2-and-h8` 2026-10-18 08:30 UTC: g2 dp risk 0.1: QoE +0.003, stalls ~equal; g2 dp rho 0.9: QoE +0.011, stalls ~equal. g1 dp rho 0.9 horizon 8: QoE +0.022 (significant), rebuffer +0.010, stall count +0.013, longest +0.011, stalled share +0.012 (p 0.06..0.22), fewer switches
- LEDGER `P6-select-g1` 2026-10-18 10:30 UTC: mu 24: 5-seed mean PASSES all 21 strict-dominance tests (vs TTP-MPC QoE +0.010 p .041, rebuffer +0.023, stall count +0.036, longest +0.016, stalled +0.020); per seed: s2, s3 pass; s1, s4 fail QoE vs TTP-MPC (+0.0095 p .062, +0.0078 p .106), s0 fails longest stall vs TTP-MPC (p .134). mu 32: stalls better, QoE vs TTP-MPC +0.002 (n.s.) for the mean and every seed
- LEDGER `P6-g3-h12` 2026-10-18 12:20 UTC: vs TTP-MPC, 5-seed mean: QoE +0.019 (p .0002), rebuffer +0.019 (p .020), longest stall +0.013 (p .059, fails); per seed QoE +0.014..+0.022 (all significant); s2, s3 pass everything; s0, s4 fail rebuffer/longest vs TTP-MPC; s1 fails longest. MPC and Pensieve-Puffer: every test passes
- LEDGER `P6-g3-frontier` 2026-10-18 15:00 UTC: h8 mu24: QoE vs TTP-MPC +0.007 (p .10), stalls strong. h12 mu32: 5-seed mean PASSES all 21 tests (vs TTP-MPC QoE +0.012 p .024, rebuffer +0.022 p .012, longest +0.017 p .020); seeds s1, s3 pass; s0 fails rebuffer/longest (p .07/.08), s2, s4 fail QoE (p .10). h12 mu40: stalls strongly better (p <= .02 for every seed), QoE vs TTP-MPC +0.004 (n.s.)
- LEDGER `P6-g4-mu32` 2026-10-18 21:30 UTC: PASS for the 5-seed mean and for each of the 5 seeds alone: all 126 strict-dominance tests. vs TTP-MPC per seed: QoE +0.012..+0.017 (p .004..028), rebuffer +0.023..+0.028 (p .001..011), longest stall +0.014..+0.018 (p .015..049)
- LEDGER `P6-confirm6` 2026-10-18 21:54 UTC: PASS (5-seed mean and each of ml_s0..4, all 168 tests), confirm bootstrap seed PASS. 5-seed mean, good direction: vs TTP-MPC QoE +0.028 (registered NI), stall count +0.037, stalled +0.023, rebuffer +0.036, longest +0.031; vs TTP-MPC6 QoE +0.030, stall count +0.014, stalled +0.009; vs MPC QoE +0.253; vs Pensieve-Puffer QoE +0.398
- LEDGER `P6-select-g4` 2026-10-18 22:10 UTC: mu 24: QoE vs TTP-MPC +0.019..+0.025 (all p<=.002), longest stall fails for the mean (p .059) and 4 of 5 seeds; mu 32: all 126 tests pass
- LEDGER `P6-test6` 2026-10-18 22:37 UTC: PASS (5-seed mean and each of ml_s0..4: all 168 registered tests; largest p 0.0015), confirm bootstrap seed PASS. 5-seed mean, good direction: vs TTP-MPC QoE +0.018 [0.006, 0.033] (registered as non-inferior), stall count +0.038, stalled share +0.026 (2.5% vs 5.1%), rebuffer +0.049 s, longest stall +0.043 s; vs TTP-MPC6 QoE +0.022 [0.010, 0.035] (superior), stall count +0.022, stalled +0.017; vs MPC QoE +0.224; vs Pensieve-Puffer QoE +0.392. Tables: pipeline/p6_runs/test6_h1/TABLES.md
- LEDGER `P6-dev6-g4` 2026-10-19 01:30 UTC: strict claim FAILS. vs TTP-MPC: QoE +0.006 (p .21), rebuffer +0.010 (p .20), longest +0.007 (p .25), stall count +0.039 and stalled share +0.024 significant; vs TTP-MPC6: QoE +0.036 significant, rebuffer +0.022 (p .051), longest +0.019 (p .053); vs MPC and Pensieve-Puffer every test passes. Seeds agree (QoE vs TTP-MPC +0.004..+0.010)
- LEDGER `P6-dev6-g5s-h16` 2026-10-19 04:00 UTC: vs TTP-MPC: QoE +0.002 (p .37; seeds -0.004..+0.010), rebuffer +0.006 (p .33), longest +0.008 (p .23), stall count +0.039 and stalled share +0.025 significant; vs TTP-MPC6: QoE +0.033 significant, rebuffer/longest p .11/.05; MPC and Pensieve-Puffer: every test passes
- LEDGER `P6-dev6-hybrid-mu32` 2026-10-19 07:30 UTC: vs TTP-MPC: all five stall metrics significantly better for the mean (rebuffer +0.025, count +0.059, longest +0.019, stalled 4.1% vs 8.1%), QoE -0.017 (worse); vs TTP-MPC6: stalls all better, QoE +0.013 (p .051); MPC and Pensieve-Puffer: everything passes
- LEDGER `P6-dev6-hybrid-mu` 2026-10-19 09:40 UTC: mu 16: 5-seed mean strictly dominates TTP-MPC6 (QoE +0.038, all five stall metrics significant), MPC and Pensieve-Puffer; vs TTP-MPC: QoE +0.008 (p .13), rebuffer +0.016 (p .13), longest +0.012 (p .16), stall count +0.047 and stalled share +0.032 significant. mu 22: QoE vs TTP-MPC -0.003, stalls not more significant

### PREREG7

- **Candidate (logged):** h1 (d6d5cb10).
- **Candidate frozen** (2026-10-19 00:30 UTC, LEDGER `P7-freeze`): owner: a win over Fugu with legit clean ML, then a real player after an audit of the player code. Post-hoc (disclosed): the strict claim on PREREG6's committed look rows holds vs TTP-MPC, MPC and Pensieve-Puffer on both looks for every seed; vs TTP-MPC6 strict holds on test-6 but not dev-confirm-6 (durations)
- **Lock sha256 recorded in the logged row(s):** f50920a95b5d (no separate lock event in LEDGER.jsonl).
- **Draw:** no draw file for this protocol in the records (the week is named in the protocol's PREREG document and in the LEDGER result text quoted below).
- **PREREG7 test7:** logged 2026-10-19 06:38 UTC (window count not in the logged row); played and analysed 3000 windows (simulator), scored 2026-10-19 07:29 UTC; decision PASS (2nd seed PASS); 168 of 168 (counted from look file).
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- LEDGER `P7-test` 2026-10-19 07:29 UTC: PRIMARY PASS on both bootstrap seeds for the 5-seed mean and every seed: strictly better than TTP-MPC (Fugu approximation), MPC and Pensieve-Puffer on QoE and all five stall metrics (startup non-inferior); PREREG6 tier vs TTP-MPC6 passes. SECONDARY (strict vs TTP-MPC6) FAIL: QoE, stall count and stalled share superior, rebuffer time, ratio and longest stall not significant. Effect vs TTP-MPC is small: QoE +0.027 (12.867 vs 12.840), stalled sessions 3.6% vs 6.1%, stalls per session 0.071 vs 0.116.

### RP1

- **Candidate (logged):** h1 (d6d5cb10).
- **Candidate frozen** (2026-10-19 18:20 UTC, LEDGER `RP1-freeze`): owner: win over Fugu with legit clean ML; if it wins in simulation (PREREG7 PASS), run a real player after an audit of the player code (PLAYER_AUDIT.md). Harness rebuilt and checked on synthetic traces and a 30-window dev pilot (mahimahi link, real Chromium MSE player, exact controllers).
- **Lock sha256 recorded in the logged row(s):** 92a8376a5f12 (no separate lock event in LEDGER.jsonl).
- **Draw:** no draw file for this protocol in the records (the week is named in the protocol's PREREG document and in the LEDGER result text quoted below).
- **RP1 rp1:** logged 2026-10-19 17:48 UTC (window count not in the logged row); played and analysed 600 windows (real browser), scored 2026-10-20 05:30 UTC; decision FAIL (2nd seed FAIL); not recorded.
- LEDGER `RP1-test` 2026-10-20 05:30 UTC: PRIMARY FAIL (confirm FAIL): 6 of 7 tests pass - QoE NI (+0.067), stall count superior (p=0.028), stalled share superior (p=0.024; 3.8% vs 5.5%), rebuffer time NI, longest stall NI, startup NI - but rebuffer ratio NI fails (margin 10% of TTP-MPC's 0.0004 with no floor, p=0.37; mean diff -0.00000). Secondary strict FAIL, though QoE superiority itself is significant (+0.067, p=0.0003). The same windows scored in the simulator pass the primary. Reported as registered; no rerun.

### PREREG8C

- **Candidate (logged):** final8c.json (48b44dc5).
- **Lock** 2026-10-22 10:14 UTC, sha256 `80906814814e`, 83 file(s) hashed anew: PREREG8C: claim8c and the frozen candidate bsp9 (final8c.json), before any confirm8 or test8 window is read
- **Draw:** no draw file for this protocol in the records (the week is named in the protocol's PREREG document and in the LEDGER result text quoted below).
- **PREREG8C confirm8:** logged 2026-10-22 10:14 UTC (window count not in the logged row); played and analysed 1500 windows (simulator), scored 2026-10-22 10:43 UTC; decision FAIL (2nd seed FAIL); 165 of 192.
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- LEDGER `P8-C-confirm8` 2026-10-22 10:44 UTC: FAIL: 165 of 192 tests (second bootstrap seed also FAIL). Every unit misses RobustMPC on rebuffer, ratio and longest stall (ML better by +23% to +49% for seeds 0-3 and the mean, p 0.12-0.23; seed 4 worse by 6-8%), and seeds 0, 1, 3, 4 also miss RobustMPC stall count and stalled share (+36% to +50%, p 0.058-0.131); seed 4 misses BOLA longest stall (+27.7%, p 0.188). Everything else passes: the 5-seed mean beats BOLA on QoE (+1.6%) and all five stall metrics (+50% to +55%, p <= 0.002), and every unit beats TTP-MPC, TTP-MPC6, MPC and Pensieve-Puffer on every stall metric (+78% to +98%). Descriptive QoE: ML 12.920 vs TTP-MPC 13.462, TTP-MPC6 13.465, MPC 13.211, Pensieve 13.112, BOLA 12.719, Robu [...]

### PREREG8D

- **Candidate (logged):** final8c.json (48b44dc5).
- **Lock** 2026-10-22 11:18 UTC, sha256 `64b30062de41`, 89 file(s) hashed anew: PREREG8D: claim8d and the unchanged candidate final8c, before any test8 window is read
- **Draw:** no draw file for this protocol in the records (the week is named in the protocol's PREREG document and in the LEDGER result text quoted below).
- **PREREG8D test8:** logged 2026-10-22 11:18 UTC (window count not in the logged row); played and analysed 3000 windows (simulator), scored 2026-10-22 12:05 UTC; decision FAIL (2nd seed FAIL); 133 of 137.
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- LEDGER `P8-D-test8` 2026-10-22 12:06 UTC: FAIL: 133 of 137 tests (second bootstrap seed also FAIL). Every test of every single seed passed. The four misses are the 5-seed mean's stall tests against BOLA: rebuffer +4.4% (p 0.365), rebuffer ratio +4.7% (p 0.367), longest stall +0.5% (p 0.475), stalled share +21.9% (p 0.061); stall count +13.5% passed (p 0.034). Stalls were rare that week for the low-stall controllers (rebuffer 0.024 vs 0.025 s a window, stalled 0.5% vs 0.7% of windows). Passed: every unit stalls less than TTP-MPC, TTP-MPC6, MPC and Pensieve-Puffer on every metric (57-96%, p < 0.001) and has higher QoE than BOLA (+1.7%) and RobustMPC (+1.9%, p < 0.001). Descriptive QoE: ML 12.896 vs TTP-MPC 13.444, TTP-MPC6 13.437, MPC [...]

### PREREG9

- **Candidate (logged):** final9.json (8281ba4b).
- **Lock** 2026-10-23 21:01 UTC, sha256 `fb82e43c40ab`, 108 file(s) hashed anew: PREREG9: candidate r9i frozen, weeks drawn (confirm9 2023-05-01..07, test9 2024-06-01..07)
- **Draw** (`p9_runs/draw9.json`, seed 20261022): 22 never-read months; shuffled order position of each drawn week: confirm9 = 2023-05-01 (position 1), test9 = 2024-06-01 (position 2); no month skipped as incomplete.
- **PREREG9 confirm9:** logged 2026-10-23 21:01 UTC (window count not in the logged row); played and analysed 1500 windows (simulator), scored 2026-10-23 21:27 UTC; decision PASS (2nd seed PASS); 288 of 288.
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- **PREREG9 test9:** logged 2026-10-23 21:27 UTC (window count not in the logged row); played and analysed 3000 windows (simulator), scored 2026-10-23 22:20 UTC; decision PASS (2nd seed PASS); 288 of 288.
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).

### RP9

- **Candidate (logged):** cand_r10b.json (25dcb7e3).
- **Lock** 2026-10-24 19:10 UTC, sha256 `7a0b7c04700c`, 139 file(s) hashed anew: RP9 frozen: real-player sequential test of R10 candidate r10b vs PREREG9's six comparators on 2024-07-01..07 (3000 windows, looks 1000/2000/3000, O'Brien-Fleming, futility p > 0.9), before the look
- **Lock** 2026-10-27 13:38 UTC, sha256 `59eb409447fb`, 1 file(s) hashed anew: Amendment 1 (pipeline/AMENDMENT_RP9_1.md, owner-approved 2026-10-27): the locked media were lost with the original container and media.py is not byte-reproducible; media digest replaced by the rebuild's (archived in realplayer/media_rp9_archive); nothing else changes
- **Lock** 2026-10-27 16:19 UTC, sha256 `b3d09115e0b5`, 1 file(s) hashed anew: Amendment 2 (pipeline/AMENDMENT_RP9_2.md, owner-approved 2026-10-27): realplayer9/harness.py writes the mahimahi downlink trace one second at a time (byte-identical trace files; a fast sealed window's in-memory trace ran past 6 GB and the lane was OOM-killed); nothing else changes
- **Lock** 2026-10-27 18:57 UTC, sha256 `1435d113118b`, 2 file(s) hashed anew: Amendment 3 (pipeline/AMENDMENT_RP9_3.md, owner-approved 2026-10-27): five machines play the windows left after the 1024-row switch-over (window i on machine i mod 5); gate_rp9.py gains shard and look (scoring code shared with run), play.py an optional window filter
- **Lock** 2026-10-27 22:02 UTC, sha256 `98704987009a`, 1 file(s) hashed anew: Amendment 3 correction (pipeline/AMENDMENT_RP9_3.md): the shard's player-log reader steps past gzip members left unfinished by killed runs (machine 0's first push crashed); rows, scoring and assignment unchanged
- **Lock** 2026-10-28 02:18 UTC, sha256 `584072c07478`, 1 file(s) hashed anew: Amendment 4 (pipeline/AMENDMENT_RP9_4.md, owner-requested 2026-10-28): windows from 2000 on are played by machine i mod 10 (machines 5-9 new); below 2000 unchanged (i mod 5)
- **Lock** 2026-10-28 02:39 UTC, sha256 `416e0c9acc11`, 1 file(s) hashed anew: Amendment 4 revised before use (pipeline/AMENDMENT_RP9_4.md): from window 2000 on, q = i mod 25 -> machine q if q < 5 else 5 + q mod 5 (old machines 20%, new machines 80%); no machine had run the even split and no window >= 2000 had been played
- **Lock** 2026-10-28 10:49 UTC, sha256 `d013d0c15c80`, 1 file(s) hashed anew: Amendment 5 (AMENDMENT_RP9_5.md): the plan's moves (machine 6 and 7 windows from 2750, machine 9 windows from 2500) go in turn to machines 0,1,2,3,4,5,6,8,9,0; gate + shard tests 17/17
- **Lock** 2026-10-28 10:57 UTC, sha256 `d34b32bdaf9a`, 1 file(s) hashed anew: Amendment 5 revision (AMENDMENT_RP9_5.md): machines 7, 8, 9 did not switch; receivers 0,1,2,3,4,5,6,6,0,0 (only the 32 windows of the places that named 8 and 9 change owner) and a moved window's old-machine row is set aside (moved_away); gate + shard tests 18/18
- **Draw** (`p9_runs/draw_rp9.json`, seed 20261024): 20 never-read months; shuffled order position of each drawn week: rp9 = 2024-07-01 (position 1); no month skipped as incomplete.
- **Planned looks** (`claim_rp9.py`): 1000, 2000, 3000 windows; nominal levels 0.00068, 0.01609, 0.04518; futility p > 0.9.
- **RP9 rp9 look 1:** logged 2026-10-24 19:11 UTC (window count not in the logged row); played and analysed 1000 windows (real browser), scored 2026-10-26 22:55 UTC; decision CONTINUE (2nd seed CONTINUE); 36 of 48 (2nd seed 36 of 48).
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- **RP9 rp9 look 2:** logged 2026-10-24 19:11 UTC (window count not in the logged row); played and analysed 2000 windows (real browser), scored 2026-10-28 09:50 UTC; decision CONTINUE (2nd seed CONTINUE); 46 of 48 (2nd seed 46 of 48).
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- **RP9 rp9 look 3:** logged 2026-10-24 19:11 UTC (window count not in the logged row); played and analysed 3000 windows (real browser), scored 2026-10-28 14:08 UTC; decision FAIL (2nd seed FAIL); 47 of 48 (2nd seed 47 of 48).
  - exclusion-related fields recorded: `look3_descriptive.json:amendment5_moved_windows_scored` = 160; `look3_without_moved.json:n_windows_used` = 2840; `look3_without_moved.json:moved_left_out` = 160; `look3_without_moved.json:passed/of/decision` = 47 of 48, not all pass
- LEDGER `RP9-look2` 2026-10-28 09:51 UTC: CONTINUE, 46 of 48 (second seed CONTINUE 46/48; simulator score of the same windows, not registered: CONTINUE 45/48). Misses: QoE vs TTP-MPC diff -0.0020 p 0.561 (look 1: +0.006 p 0.38); stall count vs RobustMPC diff +0.0055 p 0.0224 (look 1 p 0.103). No wrong-side test, so no futility. Now passing (were short at look 1): QoE vs TTP-MPC6 p 0.0087; the other stall tests vs RobustMPC p 0.0016-0.0053; all five stall tests vs BOLA p 0.0001-0.0123. Descriptive (look2_descriptive.json): the ML's real-minus-simulated QoE gap is -0.36 (windows 0-999, original media/host) and -0.38 (1000-1999, rebuilt media, new hosts), -0.36 to -0.43 by machine; browser hiccups (not counted as stalls) rose from 0.02 [...]
- LEDGER `RP9-final` 2026-10-28 14:14 UTC: FAIL, 47 of 48 (second seed FAIL 47/48). The one miss: QoE vs TTP-MPC +0.0130, 95% CI [-0.0083, +0.0351], p 0.107 (look 1 +0.006 p 0.38; look 2 -0.002 p 0.56). Every stall test against all six comparators passes (ML sessions stalled 0.9% vs BOLA 1.7%, RobustMPC 1.8%, TTP-MPC 5.4%), as does QoE against the other five. Not registered: the simulator on the same windows PASSES 48/48 (QoE vs TTP-MPC +0.049, p 0.0001); the real link costs the ML 0.375 QoE and TTP-MPC 0.338. Without Amendment 5's 160 moved windows: 47/48, same single miss (+0.0133, p 0.114); 0 rows set aside. Descriptive checks in look3_descriptive.json; every interruption and amendment in PARTB8_REPORT.md section 10e
- **Amendments recorded for this protocol:** 6 (section 4).

### RP10

- **Candidate (logged):** cand_r11c.json (12e335a7).
- **Lock** 2026-10-29 13:43 UTC, sha256 `18cbaebe6b80`, 158 file(s) hashed anew: RP10 frozen (PREREG_RP10.md): r11c on 6000 windows of 2024-04-01..07, looks 2000/4000/6000, 10 machines (window i on machine i mod 10); gate + claim tests 8/8, rule parity 4/4
- **Draw** (`p11_runs/draw_rp10.json`, seed 20261028): 19 never-read months; shuffled order position of each drawn week: rp10 = 2024-04-01 (position 1); no month skipped as incomplete.
- **Planned looks** (`claim_rp10.py`): 2000, 4000, 6000 windows; nominal levels 0.00068, 0.01609, 0.04518; futility p > 0.9.
- **RP10 rp10 look 1:** logged 2026-10-29 13:44 UTC (window count not in the logged row); played and analysed 2000 windows (real browser), scored 2026-10-30 06:49 UTC; decision CONTINUE (2nd seed CONTINUE); 43 of 48 (2nd seed 43 of 48).
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- **RP10 rp10 look 2:** logged 2026-10-29 13:44 UTC (window count not in the logged row); played and analysed 4000 windows (real browser), scored 2026-10-30 22:51 UTC; decision PASS (2nd seed PASS); 48 of 48 (2nd seed 48 of 48).
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- **Not analysed:** windows 4000..5999 of the 6000 drawn (look 2 was final; look 3 not run).
- LEDGER `look 1` 2026-10-30 06:50 UTC: CONTINUE, 43 of 48 at nominal 0.00068 (2000 windows); no test on the wrong side, so no futility; second seed CONTINUE 43; simulator on the same windows (not registered) CONTINUE 47
- LEDGER `look 2` 2026-10-30 22:51 UTC (commit e80428b): PASS, 48 of 48 at nominal 0.01609 (4000 windows of 2024-04-01..07); second seed PASS 48; simulator on the same windows (not registered) PASS 48; look 3 not run

### PREREG_S11

- **Candidate (logged):** cand_r11c.json (12e335a7).
- **Lock** 2026-10-30 23:45 UTC, sha256 `3ca79263a1e5`, 164 file(s) hashed anew: PREREG_S11 frozen: r11c, simulator v5, Part B full target, week drawn by draw_s11.py
- **Draw** (`p11_runs/draw_s11.json`, seed 20261031): 18 never-read months; shuffled order position of each drawn week: s11 = 2024-08-01 (position 2); skipped as incomplete: ['2024-12']
- **PREREG_S11 s11:** logged 2026-10-30 23:45 UTC (3000 windows); **abandoned unseen** 2026-10-31 00:26 UTC by owner: owner stopped the r11c simulator look before it finished; no result was computed or seen; partial rows in p11_runs/sealed_s11 were not inspected. The 2024-08 week counts as read (burned). Work moves to R13 (a successor that must beat real Fugu)..

### PREREG_R13

- **Candidate (logged):** cand_r11c.json (12e335a7).
- **Candidate frozen** (2026-10-31 16:20 UTC, LEDGER `R13-freeze`): candidate frozen: r11c unchanged (p11_specs/cand_r11c.json). No R13 variant beat it on development data (R13-ssimobj, R13-maxup, R13-refetch/pilot3). Weakest expected browser test: P.1203 vs BBA (real pilots: +0.024 on 81 windows twice; -0.029 on 40 windows with one -0.70 outlier). Simulator rp9: 360 of 360, weakest stall tests vs BOLA (p <= 0.0065).
- **Lock** 2026-10-31 16:42 UTC, sha256 `26778c77991c`, 196 file(s) hashed anew: PREREG_R13 frozen: r11c vs R13 pool (Fugu port, BBA, MPC, RobustMPC, BOLA, Pensieve-Puffer); claim13 primary list (7 sup + 3 NI); confirm13 1500 -> test13 3000 (sim), rp13 6000 (browser, one analysis); before any week is drawn
- **Lock** 2026-11-02 18:42 UTC, sha256 `f5bef5dce30a`, 1 file(s) hashed anew: Amendment RP13-1 (before any RP13 window was played; 0 rows): 60 worker machines, window i on worker i mod 60, 2 segments of 50 per machine (PUSH_EVERY 3000), the coordinating session does not play; gate_r13.py MACHINES/PUSH_EVERY only; see pipeline/AMENDMENT_RP13_1.md
- **Draw** (`p13_runs/draw_r13.json`, seed 20261113): 17 never-read months; shuffled order position of each drawn week: confirm13 = 2023-11-01 (position 1), test13 = 2023-02-01 (position 2), rp13 = 2023-12-01 (position 3); no month skipped as incomplete.
- **Planned browser analysis** (`gate_r13.py`): one analysis of all 6000 windows at alpha 0.05; no early stopping.
- **PREREG_R13 confirm13:** logged 2026-10-31 16:43 UTC (1500 windows); played and analysed 1500 windows (simulator), scored 2026-10-31 17:25 UTC; decision PASS (2nd seed PASS); 360 of 360 (2nd seed 360).
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- **PREREG_R13 test13:** logged 2026-10-31 17:26 UTC (3000 windows); played and analysed 3000 windows (simulator), scored 2026-10-31 18:36 UTC; decision PASS (2nd seed PASS); 360 of 360 (2nd seed 360).
  - no exclusion field in the look file (every analysed window is one of the first n in hash order).
- **PREREG_R13 rp13:** logged 2026-10-31 18:37 UTC (6000 windows); **pending**: no result in TEST_LOOKS.jsonl (the look has not been scored); nothing of its sealed directory is read by this script.
- LEDGER `look confirm13` 2026-10-31 17:25 UTC (commit 8020f56f): PASS, 360 of 360 (1500 windows of 2023-11-01..07); second seed PASS 360
- LEDGER `look test13` 2026-10-31 18:36 UTC (commit b88888b9): PASS, 360 of 360 (3000 windows of 2023-02-01..07); second seed PASS 360; weakest stall_count vs RobustMPC (seed 3) p 0.031
- **Amendments recorded for this protocol:** 1 (section 4).

## 4. Deviations and amendments recorded in LEDGER.jsonl

Every LEDGER event of type `amendment`, `amendment1_adopted`, `lock` (with its reason and the files it re-hashed), `abandoned`, `override`, `stopped` and `stop`, in order. The text is the record's own.

| UTC | protocol | event | reason / what | other recorded fields | lock sha256 | files re-hashed |
|---|---|---|---|---|---|---|
| 2026-10-09 16:58 | - | amendment1_adopted | AMENDMENT_1.md written (four added metrics, relaxes nothing); common.py stores the five metrics per row and gates them; sealed_eval.py also checks AMENDMENT_1.md; PREREG.md and SPLITS.json unchanged; no dev result of this pipeline and no test window read before this | - | a5190239af07 | - |
| 2026-10-12 23:23 | - | stopped | futility (PREREG section 9): 8 iterations in a row (2 to 9) without a dev improvement over c1 | - | - | - |
| 2026-10-13 10:32 | - | override | the PREREG section 9 futility stop that fired after iteration 9 is overridden; STOPPED removed; the loop continues under the same PREREG and Amendment 1 | unchanged: splits, scenarios, metric, baselines and grids, gate, K_MAX 4 looks, alpha, time cap 2026-10-30, all prohibitions. FINAL_REPORT.md of 2026-10-12 stays as the record of the stop. ; by: project owner (FalcoN), in this session: chose 'Override and continue' after the futility stop ; note: every iteration after this point is post-futility tuning on the same dev set; any dev pass is to be read with that in mind, and only a passed test look counts as a win | - | - |
| 2026-10-13 19:49 | - | stopped | PREREG2 single confirmatory run made: primary FAIL (pooled QoE +0.160 p 0.0021 pass; P.1203 -0.198 fail); confirm run identical. Lumos5G spent; no further candidate may be tested on it. | - | - | - |
| 2026-10-22 01:30 | PREREG8 | stop | Part B stop rule (CLOUD_AUDIT_WIN_PROMPT.md): 20 iterations without a new best | iteration: P8-B-stop ; result: best B36: 216 of 288 on dev6 and on devcheck; target not reached (fails in every unit: QoE vs TTP-MPC and TTP-MPC6, the five stall metrics vs RobustMPC and BOLA). Bound analysis in pipeline/PARTB8_REPORT.md ; verdict: Part B ends without reaching the target; Part C (pre-registration, confirm8, test8) is not run; the sealed splits were never read | - | - |
| 2026-10-22 10:14 | PREREG8C | lock | PREREG8C: claim8c and the frozen candidate bsp9 (final8c.json), before any confirm8 or test8 window is read | - | 80906814814e | 83 file(s): abr_v2/src/abr/config.py, abr_v2/src/abr/eval/abandon.py, abr_v2/src/abr/eval/clustered.py, ... |
| 2026-10-22 11:18 | PREREG8D | lock | PREREG8D: claim8d and the unchanged candidate final8c, before any test8 window is read | - | 64b30062de41 | 89 file(s): abr_v2/src/abr/config.py, abr_v2/src/abr/eval/abandon.py, abr_v2/src/abr/eval/clustered.py, ... |
| 2026-10-23 21:01 | PREREG9 | lock | PREREG9: candidate r9i frozen, weeks drawn (confirm9 2023-05-01..07, test9 2024-06-01..07) | - | fb82e43c40ab | 108 file(s): abr_v2/src/abr/config.py, abr_v2/src/abr/eval/abandon.py, abr_v2/src/abr/eval/abandon9.py, ... |
| 2026-10-24 19:10 | RP9 | lock | RP9 frozen: real-player sequential test of R10 candidate r10b vs PREREG9's six comparators on 2024-07-01..07 (3000 windows, looks 1000/2000/3000, O'Brien-Fleming, futility p > 0.9), before the look | - | 7a0b7c04700c | 139 file(s): abr_v2/src/abr/config.py, abr_v2/src/abr/eval/abandon.py, abr_v2/src/abr/eval/abandon10.py, ... |
| 2026-10-27 13:38 | RP9 | lock | Amendment 1 (pipeline/AMENDMENT_RP9_1.md, owner-approved 2026-10-27): the locked media were lost with the original container and media.py is not byte-reproducible; media digest replaced by the rebuild's (archived in realplayer/media_rp9_archive); nothing else changes | - | 59eb409447fb | 1 file(s): realplayer/media/* |
| 2026-10-27 13:39 | RP9 | amendment | Amendment 1 (pipeline/AMENDMENT_RP9_1.md), owner-approved: original container lost after look 1; locked media not reproducible; media digest replaced (80af4d2a...), rebuilt media archived in realplayer/media_rp9_archive; new container: mahimahi f1346c3 built from source (setuid), user rp, chromium-1194, torch 2.14.1, numpy 2.5.3, scipy 1.18.1 | iteration: RP9-A1 ; result: environment checks before the resume: realplayer9 tests + test_gate_rp9 31/31 pass (decision parity 16/16, abandonment port parities 5/5 + 5/5, gate 5/5); all locks OK; mahimahi smoke test OK ; verdict: RP9 resumes from window 1000 (windows 0..999 kept; windows past 999 replay from scratch); claim and decision rule unchanged | - | - |
| 2026-10-27 16:19 | RP9 | lock | Amendment 2 (pipeline/AMENDMENT_RP9_2.md, owner-approved 2026-10-27): realplayer9/harness.py writes the mahimahi downlink trace one second at a time (byte-identical trace files; a fast sealed window's in-memory trace ran past 6 GB and the lane was OOM-killed); nothing else changes | - | b3d09115e0b5 | 1 file(s): realplayer9/harness.py |
| 2026-10-27 16:20 | RP9 | amendment | Amendment 2 (pipeline/AMENDMENT_RP9_2.md), owner-approved: realplayer9/harness.py streams the mahimahi downlink trace (one fast sealed window's in-memory trace exceeded 6 GB; three lane OOM kills, traced with py-spy without reading sealed data) | iteration: RP9-A2 ; result: byte-identical trace files: 2000/2000 TRAIN-select + 46/46 synthetic (scratch writer vs locked), 28/28 regression test after the edit; full realplayer9 + gate suite 59/59; peak writer memory 32 MB for a 120 s 1 Gbit/s window; RP9.lock b3d09115e0b5 (changed: realplayer9/harness.py only) ; verdict: RP9 resumes from window 1000 under Amendments 1 and 2; claim and decision rule unchanged | - | - |
| 2026-10-27 18:57 | RP9 | lock | Amendment 3 (pipeline/AMENDMENT_RP9_3.md, owner-approved 2026-10-27): five machines play the windows left after the 1024-row switch-over (window i on machine i mod 5); gate_rp9.py gains shard and look (scoring code shared with run), play.py an optional window filter | - | 1435d113118b | 2 file(s): pipeline/gate_rp9.py, realplayer9/play.py |
| 2026-10-27 18:57 | RP9 | amendment | Amendment 3 (pipeline/AMENDMENT_RP9_3.md), owner-approved: the windows left after the 1024-row switch-over (rows_switchover.jsonl) are played on 5 machines, window i on machine i mod 5 (p9_runs/rp9_shards.json sha256 edc64fe25f84); gate shard/look, play() filter, pushes every 250 window positions, takeover restore | iteration: RP9-A3 ; result: tests: full harness + gate suite 66/66 on the idle machine; gate + Amendment 3 tests 13/13 after the takeover restore; RP9.lock 1435d113118b (changed: pipeline/gate_rp9.py, realplayer9/play.py) ; verdict: machine 0 (this container) starts now; machines 1-4 start after their setup; claim and decision rule unchanged | - | - |
| 2026-10-27 22:02 | RP9 | lock | Amendment 3 correction (pipeline/AMENDMENT_RP9_3.md): the shard's player-log reader steps past gzip members left unfinished by killed runs (machine 0's first push crashed); rows, scoring and assignment unchanged | - | 98704987009a | 1 file(s): pipeline/gate_rp9.py |
| 2026-10-28 02:18 | RP9 | lock | Amendment 4 (pipeline/AMENDMENT_RP9_4.md, owner-requested 2026-10-28): windows from 2000 on are played by machine i mod 10 (machines 5-9 new); below 2000 unchanged (i mod 5) | - | 584072c07478 | 1 file(s): pipeline/gate_rp9.py |
| 2026-10-28 02:18 | RP9 | amendment | Amendment 4 (pipeline/AMENDMENT_RP9_4.md), owner-requested: windows from 2000 on are played by machine i mod 10 (machines 5-9 new cloud sessions); below 2000 unchanged (i mod 5); decided before any window >= 2000 was played | iteration: RP9-A4 ; result: gate + shard tests 16/16; RP9.lock 584072c07478 (changed: pipeline/gate_rp9.py) ; verdict: machines 5-9 start on look 3's windows; machines 0-4 restart onto the new code after their next push | - | - |
| 2026-10-28 02:39 | RP9 | lock | Amendment 4 revised before use (pipeline/AMENDMENT_RP9_4.md): from window 2000 on, q = i mod 25 -> machine q if q < 5 else 5 + q mod 5 (old machines 20%, new machines 80%); no machine had run the even split and no window >= 2000 had been played | - | 416e0c9acc11 | 1 file(s): pipeline/gate_rp9.py |
| 2026-10-28 10:49 | RP9 | lock | Amendment 5 (AMENDMENT_RP9_5.md): the plan's moves (machine 6 and 7 windows from 2750, machine 9 windows from 2500) go in turn to machines 0,1,2,3,4,5,6,8,9,0; gate + shard tests 17/17 | - | d013d0c15c80 | 1 file(s): pipeline/gate_rp9.py |
| 2026-10-28 10:49 | RP9 | amendment | Amendment 5 (pipeline/AMENDMENT_RP9_5.md), owner-requested speed-up ('optimize to get faster results'), after look 2: machine 6's and 7's windows from 2750 on and machine 9's from 2500 on (160 windows, none played or pushed) go in index order, in turn, to machines 0,1,2,3,4,5,6,8,9,0; every other window keeps its machine; decided from window indices and machine progress only, no row inspected | iteration: RP9-A5 ; result: gate + shard tests 17/17; no pushed window changes owner (checked on indices of every shard); RP9.lock d013d0c15c80 (changed: pipeline/gate_rp9.py) ; verdict: each machine switches to the new code at its next push (pipeline/rp9_switch.sh K); look 3 expected ~13:30-14:00 UTC instead of ~16:30 UTC | - | - |
| 2026-10-28 10:57 | RP9 | lock | Amendment 5 revision (AMENDMENT_RP9_5.md): machines 7, 8, 9 did not switch; receivers 0,1,2,3,4,5,6,6,0,0 (only the 32 windows of the places that named 8 and 9 change owner) and a moved window's old-machine row is set aside (moved_away); gate + shard tests 18/18 | - | d34b32bdaf9a | 1 file(s): pipeline/gate_rp9.py |
| 2026-10-28 10:57 | RP9 | amendment | Amendment 5 revised before use (AMENDMENT_RP9_5.md, Revision): machines 7, 8 and 9 declined to run the switch script (their session instructions cover only setup/keeper/health checks), so the receiver list becomes 0,1,2,3,4,5,6,6,0,0 (the 32 windows at the places that named machines 8 and 9 go to machines 6 and 0; every other moved window keeps its machine) and a row of a moved window pushed by its old machine (machine 7's or 9's old code) is set aside, never merged or scored; the new machine's row is scored | iteration: RP9-A5-revision ; result: gate + shard tests 18/18; no pushed window changes owner; changed owners vs first rule: 16 windows 8->6, 16 windows 9->0; RP9.lock rewritten (changed: pipeline/gate_rp9.py) ; verdict: machine 0 restarted onto the revision at once (2 windows in flight lost unseen, replay); machine 6 switches at its 2750 push onto the revision; machines 7, 8, 9 run Amendment 4's code to its end | - | - |
| 2026-10-29 13:43 | RP10 | lock | RP10 frozen (PREREG_RP10.md): r11c on 6000 windows of 2024-04-01..07, looks 2000/4000/6000, 10 machines (window i on machine i mod 10); gate + claim tests 8/8, rule parity 4/4 | - | 18cbaebe6b80 | 158 file(s): abr_v2/src/abr/config.py, abr_v2/src/abr/eval/abandon.py, abr_v2/src/abr/eval/abandon10.py, ... |
| 2026-10-30 23:45 | PREREG_S11 | lock | PREREG_S11 frozen: r11c, simulator v5, Part B full target, week drawn by draw_s11.py | - | 3ca79263a1e5 | 164 file(s): abr_v2/src/abr/config.py, abr_v2/src/abr/eval/abandon.py, abr_v2/src/abr/eval/abandon10.py, ... |
| 2026-10-31 00:26 | PREREG_S11 | abandoned | owner stopped the r11c simulator look before it finished; no result was computed or seen; partial rows in p11_runs/sealed_s11 were not inspected. The 2024-08 week counts as read (burned). Work moves to R13 (a successor that must beat real Fugu). | by: owner | - | - |
| 2026-10-31 16:42 | PREREG_R13 | lock | PREREG_R13 frozen: r11c vs R13 pool (Fugu port, BBA, MPC, RobustMPC, BOLA, Pensieve-Puffer); claim13 primary list (7 sup + 3 NI); confirm13 1500 -> test13 3000 (sim), rp13 6000 (browser, one analysis); before any week is drawn | - | 26778c77991c | 196 file(s): abr_v2/src/abr/config.py, abr_v2/src/abr/eval/abandon.py, abr_v2/src/abr/eval/abandon10.py, ... |
| 2026-11-02 18:42 | PREREG_R13 | lock | Amendment RP13-1 (before any RP13 window was played; 0 rows): 60 worker machines, window i on worker i mod 60, 2 segments of 50 per machine (PUSH_EVERY 3000), the coordinating session does not play; gate_r13.py MACHINES/PUSH_EVERY only; see pipeline/AMENDMENT_RP13_1.md | - | f5bef5dce30a | 1 file(s): pipeline/gate_r13.py |
| 2026-11-02 18:44 | PREREG_R13 | amendment | owner: finish the browser test in hours, not days; first launch (10 sessions) lost to the weekly usage limit with 0 windows | id: R13-amend-1 ; state: 0 RP13 rows played or pushed; the coordinating machine's shard stopped at 0 rows 2026-11-02T18:21:51Z ; change: execution only: 60 worker sessions K=0..59 (created 18:25-18:40Z), window i on worker i mod 60 (100 each), 2 segments of 50 per machine (PUSH_EVERY 3000), coordinator plays nothing; gate_r13.py MACHINES 10->60, PUSH_EVERY 500->3000; R13.lock rewritten (f5bef5dce30a) ; unchanged: week 2023-12-01..07, 6000 windows, candidate cand_r11c.json 12e335a7, pool, metrics, claim13, alpha 0.05, one final analysis, no early stopping, 8 lanes ; file: pipeline/AMENDMENT_RP13_1.md | - | - |

## 5. Flow figures

`figs/flow_programme.svg` (the whole programme) and `figs/flow_r13.svg` (the R13 programme) are hand-written SVGs; this script checks that the counts, window numbers and weeks of the table appear in them:

- `flow_programme.svg`: 25 of 25 expected strings found
- `flow_r13.svg`: 7 of 7 expected strings found

## Generation log

Console output of the run that wrote this file (everything read; everything not found).

```text
report_tables.py started 2026-11-02T20:00:52+00:00; root /home/user/fc-abr/pipeline; out /home/user/fc-abr-r14/pipeline/REGISTERED_TESTS.md
read TEST_LOOKS.jsonl: 40 rows; LEDGER.jsonl: 398 rows
git blame: commits for 40 TEST_LOOKS lines
registered looks: 23 (21 with a result, 2 without)
NOT FOUND: PREREG2 run: no gate/claim script registered for its constants
NOT FOUND: PREREG2 run: 'week' (not in TEST_LOOKS, no draw file for PREREG2, not in a LEDGER result text; the protocol's PREREG document names it)
NOT FOUND: PREREG2 confirm: no gate/claim script registered for its constants
NOT FOUND: PREREG2 confirm: 'week' (not in TEST_LOOKS, no draw file for PREREG2, not in a LEDGER result text; the protocol's PREREG document names it)
read p4_runs/dev-confirm_c2/result.json
NOT FOUND: PREREG4 dev-confirm: 'week' (not in TEST_LOOKS, no draw file for PREREG4, not in a LEDGER result text; the protocol's PREREG document names it)
read p4_runs/test_c2/result.json
NOT FOUND: PREREG4 test: 'week' (not in TEST_LOOKS, no draw file for PREREG4, not in a LEDGER result text; the protocol's PREREG document names it)
read p4_runs/p5/dev-confirm5_c2r/result.json
read p4_runs/p5/test5_c2r/result.json
read p6_runs/confirm6_h1/result.json
read p6_runs/test6_h1/result.json
read p7_runs/test7_h1/result.json
NOT FOUND: RP1 rp1: no committed look file is known for this look; TEST_LOOKS/LEDGER fields only
NOT FOUND: RP1 rp1: 'passed'/'of' (not in TEST_LOOKS and no test list in a look file)
read p8_runs/sealed8/confirm8_result.json
read p8_runs/sealed8/test8_result.json
read p9_runs/sealed9/confirm9_result.json
read p9_runs/sealed9/test9_result.json
read p9_runs/sealed_rp9/look1.json
read p9_runs/sealed_rp9/look2.json + 1 descriptive file(s)
read p9_runs/sealed_rp9/look3.json + 2 descriptive file(s)
read p11_runs/sealed_rp10/look1.json
read p11_runs/sealed_rp10/look2.json
read p13_runs/sealed_confirm13/look.json
read p13_runs/sealed_test13/look.json
deviations and amendments: 29 LEDGER events of types amendment, amendment1_adopted, lock, abandoned, override, stopped, stop
figure check flow_programme.svg: 25/25 strings present
figure check flow_r13.svg: 7/7 strings present
8 item(s) not found (listed above as NOT FOUND)
report_tables.py finished 2026-11-02T20:00:52+00:00; wrote /home/user/fc-abr-r14/pipeline/REGISTERED_TESTS.md
```
