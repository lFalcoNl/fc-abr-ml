# R14F re-audit: rp13risk (browser risk)

Date: 2026-11-03. Branch claude/r14-fable (HEAD 14681047). Reviewer: independent finder (Opus 5.5), read-only except this note.
Scratch: /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/rp13risk/

## Commands run (all short, no simulation, no browser)
- `git fetch origin main` -> origin/main 8b6fae73; `git ls-tree origin/main pipeline/p13_runs/sealed_rp13/ --name-only` -> `pipeline/p13_runs/sealed_rp13/shards` only.
- `python3 pipeline/lock_r13.py check` / `lock_rp10.py check` / `lock_s11.py check` -> `R13.lock OK`, `RP10.lock OK`, `S11.lock OK`.
- Re-ran the four `pipeline/r14/rp13risk_*.py` in scratch after rewriting hard-coded paths (`/home/user/fc-abr/`, `/home/user/fc-abr-r14/`) and extracting `pipeline/p11_runs/t15_rp9/rp9.jsonl` with `git show HEAD:` (tracked but absent from the working tree): all four outputs byte-identical to the committed `.out` files (`diff` empty).
- Closed-form P(pass) recomputations (python, the audit's model, `rp13risk_risk.py:6`), DerSimonian-Laird tau from committed look.json CIs, per-ML-seed margins from `sealed_test13/look.json` units s0..s4, seed counts of the RP13-2 sample, `gate_r14.protocol_problems(50,3000,6000)`, `owner14` seed coverage for M=50.
- `FCABR_REPO=/home/user/fc-abr-ml python3 -m pytest -q pipeline/r14/realplayer14/tests/test_control14_arms.py` (from abr_v2) -> `20 passed in 13.56s`.
- Read: AUDIT_R14.md section 5 (lines 744-867), AMENDMENT_RP13_2.md, gate_r13.py, gate_r14.py, from_findings14.py, realplayer14/{control,play,decider,pilot14}.py, realplayer13/pilot13.py, realplayer11/pilot11.py, PREREG_R14.md, PIPELINE_R14.md (grep), results_from_findings/full/score.txt, LEDGER lines 372-398.
- Nothing under sealed_rp13, sealed_test13/confirm13 rows, sealed_rp10/s11 rows, sealed9, windows6_{rp13,...} or the forbidden Puffer months was opened. RP9 (2024-07) rows (`p9_runs/sealed_rp9/rows_look3.jsonl`) are burned development data.

## RP13 result
Not there yet: `origin/main` (8b6fae73) has no `pipeline/p13_runs/sealed_rp13/final.json`; the last RP13 lines of LEDGER/TEST_LOOKS on origin/main are the amendment (R13-amend-2) and lock events (14:16:10Z) and the `logged` rp13 event; no `result` line for rp13.

## Existing findings

### rp13risk-1: P.1203 vs BBA near coin flip in the browser -- still_true, HIGH for R14
Evidence: gap script re-run identical: `p1203 real 4.1900 | v4 4.2574 | v5 unit 4.2529`; `ML P.1203 real-v5: all -0.0628; windows with extra real abandons -0.3322 (n 258); others -0.0375`; `abandons real 0.3023 | v5 unit 0.1763 (1.71x)` (r10b). Closed form recomputed: P = 0.639 at 6000, **0.626 at 4900** (SE 0.00575). LEDGER:389 pilot2: "P.1203 ML-BBA +0.024 (p 0.20) ... Pooled with pilot1 ... about +0.006". No fix accepted: real-progress trigger and outage forecast gates failed (AUDIT 8.1/8.4; `results_real_trigger/`, `results_outage_forecast/`), D2 no SSIM-bounded arm feasible; PREREG_R14.md:44-48 keeps r11c as default candidate, so the rung-0 refetch after false abandonments is unchanged. On RP9's week the v5 margin is ML 4.2461 (5-seed mean) - a1_bba 4.2075 = +0.0386 (`score.txt:3-9`); with the pilot1 shift (-0.054 vs -0.009 = -0.045) the browser margin is about -0.006, i.e. the pooled pilot value.
Recommendation: treat as the primary R14 browser risk; see decision proposals 1-3 (test form, P.1203 input, pilot acceptance).

### rp13risk-2: development evidence behind the freeze absent -- still_true, MEDIUM
Evidence: `ls realplayer13/runs pipeline/p13_runs/rp9` -> no such directory; `git ls-files | grep -c realplayer13/runs` -> 0; `git log --all -- 'realplayer13/runs/*' 'pipeline/p13_runs/rp9/*'` -> empty. PIPELINE_R14.md:116 now says pilot rows are "committed", but no such pilot has been run; D7 (PREREG_R14.md:26) depends on exactly that pilot.
Recommendation: run and commit a full-pool browser pilot before the freeze (see F-rp13risk-4: it must use the R14 harness and pool).

### rp13risk-3: RobustMPC stall-count "one in five" -- refuted (stands), LOW
Evidence: weeks from `rp13risk_risk.json` [0.0126, 0.0212, 0.00967]; SEs from look.json 90% CIs (test13 [0.0040,0.0213], confirm13 [0.0118,0.0312]) 0.0053/0.0059 and rp9 0.0030 -> Q 3.05 on 2 df, DL tau 0.0033 (audit: Q 4.0, tau 0.004). P(pass): tau 0.0033 -> 0.888 (6000) / 0.865 (4900); draft tau 0.006 -> 0.805 / 0.785. Risk about 11-14%, not 20%.
Recommendation for R14: the thin family becomes a real loss if D4 registers a dash.js or stall-conservative RobustMPC/BOLA: D1 `score.txt:45-47,51` `dj_robustmpc lost 5 of 12 ... stall_count +0.004 p0.100`, `cons_robustmpc_h8 lost 7 of 12`. Keep those arms secondary/disclosed, or register an NI form for them.

### rp13risk-4: mean-SSIM NI vs BBA headroom -- needs_registration, LOW
Evidence: test13 seed units s0..s4 `ssim_db` -0.1439..-0.1478 (look.json), margin 0.2 dB; P recomputed 0.803 (6000) / 0.797 (4900). D1 rp9 v5: ML 20.789 vs a1_bba 20.893 = -0.104 dB (`score.txt:3-9`). D2: no SSIM-bounded arm passed F2 (`results_ssim_bounded/full/summary.txt`), so no code fix exists.
Recommendation: disclose as a forecast risk in PREREG_R14 limits; no protocol change.

### rp13risk-5: comparators' browser gap largest and unexplained -- still_true, LOW
Evidence: re-run identical: `robustmpc qoe_lin real 11.2704 | v4 12.8329 | v5 12.7810`, `robustmpc p1203 real 3.9317 | v5 4.1583`, `bola p1203 real 4.0215 | v5 4.1926`; ML QoE margin over RobustMPC browser +2.0471 vs v5 +0.9148. `realplayer14/decider.py:90-96` logs each /decide and /progress body and reply (inputs and decision) under RP14_CHECKLOG, so a controller replay could explain it offline, but no analysis script exists and the planner's internal throughput estimate is not logged.
Recommendation: disclosure (PREREG_R14.md:124-126 lists it); optional: log the estimate in the R14 pilot.

### rp13risk-6: "simulator on the same windows" is v4 -- needs_registration, LOW
Evidence: re-run `ML stalled share` v4 0.0037 vs v5 0.0083 vs real 0.0090 (`rp13risk_gap_v5.out`). R14 code labels v5: `realplayer14/play.py:10,34` "physics v5". The report labelling is a placeholder only (`PREREG_R14.md:124` "the physics label of each simulator column" inside [[...]]).
Recommendation: fill the PREREG_R14 limits text; label every simulator column with its physics in reports.

## New findings

### F-rp13risk-1: D7's proposed P.1203 input makes the BBA (and MPC/BOLA/Pensieve) P.1203 test fail already in the simulator -- needs_registration, HIGH
Evidence: `from_findings14.py:362` `p1203_14` = 1080p display, study-ladder resolutions, audio 5.0, which is D7's recommended input (`PREREG_R14.md:26`). D1 rp9 1500 windows (`score.txt:34`): `vs a1_bba lost 2 of 12: p1203_14 -0.076 p1.000, p1203_1080 -0.066 p1.000`; also `a1_bola p1203_14 -0.021 p1.000`, `a1_pensieve_puffer -0.023 p0.999`, `a1_mpc -0.007 p0.911`, `cons_robustmpc_h8 -0.037 p1.000`. Adding the browser shift (-0.035 +- 0.020) gives P(pass) about 0.0000 for BBA (closed form). With the registered 4K input on an RP9-like week: mu = 0.0386 - 0.035 -> P 0.43.
Recommendation: D7 cannot be chosen in isolation: under the study-ladder input, the ML does not beat BBA on P.1203 at all. PREREG_R14 must either keep the registered input as primary (with the study-ladder input a disclosed secondary), or register P.1203 vs BBA (and the other comparators it loses to) as non-inferiority with a stated margin, or drop P.1203 from the superiority family; decided before any R14 week is drawn, and stated with the D1 evidence.

### F-rp13risk-2: browser P.1203-vs-BBA risk is not a power problem; RP13-2's 4900 changes little -- needs_registration, HIGH
Evidence: closed form (tau 0.0179, se_shift 0.020, SE 0.0052 at 6000): n 4900 -> 0.626, 6000 -> 0.639, 9000 -> 0.661, 12000 -> 0.674, infinite -> 0.752. Margin needed for P >= 0.9 at 6000: 0.045 (vs projected 0.0183). NI with margin 0.02 -> 0.862, 0.05 -> 0.986. RP13-2 seed counts (`Counter(i%5 for i<6000 if i%60 not in {7,8,51..59})`) -> {0:1100, 1:1000, 4:1000, 2:900, 3:900}; seed-weighted test13 margins: bba p1203 0.0532 vs mean 0.0533, ssim -0.1454 vs -0.1455, robustmpc stall_count 0.0126 vs 0.0126: the imbalance is immaterial. The approximate all-60 product drops from 0.314 to about 0.30 at 4900 (scaling the three thin tests; not a full recomputation).
Recommendation: R14's 6000 windows (M=50) does not buy robustness on this test; only a larger true browser margin (fix the false abandonments) or a different registered test form does. State the pre-run P(pass) per thin test in PREREG_R14.

### F-rp13risk-3: the R14 browser harness computes only the registered P.1203 input -- still_true, MEDIUM
Evidence: `realplayer14/play.py:43-48` `_real_metrics` = `p4.metrics4` + `metrics13.session_ssim`; `_sim_metrics` = `r13.play_one` (`r13.py:115` keys include only `p1203`). `grep -n p1203 realplayer14/*.py gate_r14.py` -> no hits; `claim14.py:48` scores key `p1203`. `p1203_variants`/`p1203_input14` (`from_findings14.py:321-362`) are used only by the development scripts.
Recommendation: whatever D7 chooses must be wired into realplayer14 rows (real and sim), gate_r14 sim looks and claim14 under one key, with a self-test, before the lock; otherwise the registered text and the scored metric differ.

### F-rp13risk-4: no drafted pilot measures the R14 pool in the R14 harness; the ablation pilot is outcome-selected and has no BBA -- still_true, HIGH
Evidence: `realplayer13/pilot13.py:42` slots `fugu,bba,mpc,robustmpc,bola,pensieve_puffer` (no TTP-MPC, R13 harness). `realplayer14/pilot14.py:38-44` slots ml, a1, ttpt, ttpa, rmpct, rmpc only (no BBA, no Fugu), on `r10b_extra.indices.json` + every 37th window: 160 of 238 windows chosen by `realplayer11/pilot11.py:31-33` `r["real"]["ml"]["abandons"] > r["sim"]["ml"]["abandons"]` (r10b's browser outcome). PIPELINE_R14.md:88: realplayer14 "has never run in a real browser". control.py resolves trig:/a1: arms (20 tests pass), and `make_policy` supports `trig:bba|fugu` (`control.py:149`) but no pilot uses them. The rp13risk-1 acceptance rule ("browser ML-minus-BBA P.1203 shift within 0.02 on a committed pilot", AUDIT 5.1) cannot be evaluated with any drafted R14 tool.
Recommendation: before the freeze, one committed full-pool pilot (R14 pool incl. TTP-MPC, BBA, Fugu; candidate) in `realplayer14` on unselected RP9-week windows (e.g. step5 = 600 windows); report ablation contrasts on the 160 selected windows separately from the 78 ordinary ones (or reweight), never pooled as a week estimate.

### F-rp13risk-5: gate_r14 and PREREG_R14 contradict the owner's M=50 layout -- still_true, HIGH
Evidence: `gate_r14.py:83` `MACHINES = 12`, `:93` `SEGMENT = 50`, `:124-127` require 120 % M == 0 and PUSH_EVERY == 50 M. `protocol_problems(50,3000,6000)` -> `['MACHINES 50 does not divide 120: ...', 'PUSH_EVERY 3000 != 50 x MACHINES (2500): ...']`; with 2500: `RP_WINDOWS 6000 is not a multiple of PUSH_EVERY 2500`. `PREREG_R14.md:28,100`, `RP14_WORKER.md:15`, `launch_checklist_r14.md:37`, `PIPELINE_R14.md:43,331` say the coordinator plays nothing; the owner's layout has the coordinator play machine 0. The owner rule itself is good for M=50: `seed_coverage(50,6000)` every machine has 5 seeds; every (machine, seed) cell has 24 windows, so a lost machine removes seeds equally (unlike RP13: owner i % 60 with seed i % 5 ties each machine to one seed, `gate_r13.py:252-253,279`, which produced RP13-2's 1100/900 imbalance).
Recommendation: amend the constants check to SEGMENT = 60 (or 6000 / M / segments) and update the four documents for "coordinator plays machine 0" before the lock; add the coordinator's no-CPU-heavy rule to the protocol.

### F-rp13risk-6: session-capacity edge: M=50 equals RP13's observed concurrency -- needs_registration, MEDIUM
Evidence: `LEDGER.jsonl:398` (R13-ops-1): "11 of the 60 RP13 worker sessions (K=49..59) never started (pending ...; platform concurrency)" while K=0..48 plus the coordinator ran, i.e. 50 concurrent sessions; RP13-2 then cut the look to 4900 ad hoc (AMENDMENT_RP13_2.md). R14 = coordinator + 49 workers = 50 sessions, with D3/D4 runner sessions still live on another machine.
Recommendation: PREREG_R14 must state in advance the rule for a machine that never starts or stops (take-over by another worker vs exclusion, minimum analysed n), so no RP13-2-type amendment is needed; archive every other session (incl. D3/D4 runners) and verify the 49 workers are running before the first window.

### F-rp13risk-7: rp13risk scripts and pilot14 are not reproducible from this checkout -- still_true, LOW
Evidence: `grep -c` hard-coded paths: rp13risk_gap_v5.py 4, risk 3, pilots 2, rp9_gap 1 (`/home/user/fc-abr/`, `/home/user/fc-abr-r14/`); `ls -d /home/user/fc-abr` -> no such file. `pipeline/p11_runs/t15_rp9/rp9.jsonl` is in `git ls-files` but absent from the working tree. `pilot14.py:22` `ROOT = ... or "/home/user/fc-abr"`. After path rewrite and `git show`, all four outputs are byte-identical.
Recommendation: use repo-relative paths (`Path(__file__).parents[...]`) in R14 analysis scripts; restore rp9.jsonl in the checkout.

## Not verified
- RP13's result (final.json not on origin/main at 8b6fae73).
- The r11c "4x more abandonments in the real player" (LEDGER:389) and BBA's -0.009 real-minus-sim (LEDGER:387): pilot files absent; only r10b's 1.71x was re-derived.
- tau and shift priors for the RP13/R14 weeks (model inputs, not measurements); the 0.30 all-60 product at 4900 is a scaling, not a full rerun of rp13risk_risk.py.
- Whether realplayer14 runs in a real browser (not run, by rule); whether the platform cap is exactly 50 sessions (inferred from R13-ops-1).
- D3/D4 results (not on this machine).
- The time per window (25 min/lane) behind the M=50 wall-time plan.

## Decision proposals for PREREG_R14
1. P.1203 vs BBA: keep the registered 4K input as the primary P.1203 metric, or register P.1203 vs BBA as non-inferiority (margin 0.02-0.05 states P 0.86-0.99 under the audit model) with the reason stated before any R14 data; do not adopt D7's study-ladder input as primary superiority metric (D1: -0.076 vs BBA, p 1.000, already in the simulator).
2. Whatever P.1203 input is registered is computed by realplayer14 rows, gate_r14 and claim14 under one key, with a self-test (F-rp13risk-3).
3. Acceptance gate before freeze: one committed full-pool pilot in realplayer14 on unselected RP9-week windows (step5, 600) reporting ML-minus-BBA browser P.1203 shift; the candidate is frozen only if it is within 0.02 of the simulator (AUDIT 5.1's rule), else D1/D7 change (F-rp13risk-4, rp13risk-2).
4. D10: M = 50, SEGMENT = 60, PUSH_EVERY = 3000, owner (i // 5) % 50, coordinator plays machine 0; gate_r14 constants check and the four documents updated before the lock (F-rp13risk-5).
5. Pre-stated lost-machine rule (take-over first; exclusion only of whole machines; minimum analysed windows; seed balance preserved by the owner rule) (F-rp13risk-6).
6. Disclose pre-run P(pass) for the thin tests (BBA P.1203 about 0.64, BBA SSIM NI about 0.80, RobustMPC stall count about 0.87) and the physics label of every simulator column (rp13risk-4, -6, F-rp13risk-2).
7. If D4 registers dash.js or stall-conservative comparators, register their stall tests as secondary or NI (D1: dj_robustmpc and cons_robustmpc_h8 lose 5 and 7 of 12) (rp13risk-3).
