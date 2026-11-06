# AUDIT R15: is N3c-B3 the most advanced we can make?

Refs: main 6ddddfdb, W3 20386852 (L = `pipeline/LEDGER.jsonl`), X1 55e07d52, X2 c76308a2 (and 6806cf93 for `pipeline/r15/paper/ABLATION.md`), X3 0c9098c0, W6 ba7aae4c. Sign convention: + means ML is better. No protected data was opened.

## 1. Verdict

**Most advanced we can make: YES, with a qualification.**

N3c-B3 with forecaster R15-0 is as far as decision logic can go on the R15-0 forecaster, using causal client-side inputs, under the registered gate. It passed CONF 10/10 with min z 7.93. Against Fugu it ties on VMAF (+0.0003 [−0.18, +0.16]) and halves the switch part (0.158 vs 0.315) (`GATE.md`:71,121).

- **Decision logic is capped.** With a clairvoyant forecast and the same rules, N3c gains only +0.44 VMAF [+0.35, +0.54] and +134 Yin (`DIAG_R15`:54).
- **The errors are information, not modelling.** 80–85% of slow regret is information the model did not have, and modelling or bug error is 0% (`MISTAKES`:12,114).
- **Every policy-class alternative was run and died.** This covers DAgger, learned value, scenario copulas, and every risk, hysteresis, startup and κ variant.

Two things stop this being an unqualified YES:
- **Forecaster scaling was never tested.** Every data run kept `bank_max` at 4M rows and hidden size 256 (L:450). The X3 sweep stopped before any comparison existed (LEDGER_X3:35-53,85).
- **The headroom was measured on the wrong policy.** DIAG measured N3c κ5.59, not the frozen B3 (LEDGER_X2:191-194).

So the claim should be scoped as "most advanced decision logic for the R15-0 forecaster". It should not be "best achievable forecaster".

## 2. Completeness map

| Family | Levers tried | Outcome | Evidence | Status |
|---|---|---|---|---|
| Forecaster: data | R15-0, 3.6× positions | pinball 0.06101 vs 0.06106; slow 4% worse | L:450 | Confounded: row cap and width not scaled |
| Forecaster: inputs | TCP_INFO B0; N4 progress inputs | B0 slow pinball −4.03% offline, B1 never ran; N4 VMAF −0.036 at D300 | LEDGER_X1:93-103,142,173 | Killed (B1 untried) |
| Forecaster: training | N5 on-policy; N6 weighting | N5 −0.030 [−0.162, +0.094]; N6 slow pinball 4–6% worse | LEDGER_X2:179-187; X3:102-106 | Killed |
| Forecaster: sweep | X3 Bq1/2, C2/C4, D128/512, E1, F1, G14 | no comparison exists | LEDGER_X3:35-53,85 | **Untried** |
| Calibration | RQ op/ope; out-of-fold rq | calibration error 0.032→0.016 but S −0.15/−0.29 | LEDGER_X2:98-113 | Only out-of-fold rq kept |
| Scenarios | N1, N1′, N1′+N3c | rebuffer −0.0045 / −0.0033 | L:424,431,437 | Killed |
| Learned value / imitation | N2, N2′, DAgger | Yin −359; +2.04 J regret | L:441,449; LEDGER_X2:37 | Killed |
| Risk | lam 40/80/160, rw-soft, hysteresis, sc1/sc3 | all on one frontier | L:409,415; LEDGER_X2:120,138-147 | Exhausted |
| Switch cost | N3c κ5.59, N7a′, N8 κ9.7 | κ9.7 kept: VMAF +0.43, switch part +0.049 | L:451; LEDGER_X2:247-281 | **Adopted** |
| Startup | N7b (waives κ) | switch part −0.040 | LEDGER_X2:228 | Killed; startup forecast fix untried |
| Mechanics | N3 replace; abandonment; partial replacement; horizon K76 | N3 kept as base; abandonment fails in the browser; dash.js cannot do partial replacement | L:409,411,425,445 | Done; depth H6+ untried |
| Data cost | rdk v1/v2, tbk B2, B3 p*=0.000126 | B3 holds the gate | L:455-469 | **Adopted** |
| Confidence fallback | registered "screen only" | no run in any ledger | `AUDIT_RELEASES_R9_R14.md` #5 | **Untried** |
| Idea round 2 (9 ideas) | none | no record in fetched refs | none | Unverified |

## 3. Headroom and its limits

- **Information is the binding limit.** The clairvoyant gain is concentrated in 2–6 Mb/s and variable/outage windows (VMAF +0.4 to +1.1). At ≥20 Mb/s it is VMAF 0.00 and Yin +3.8 (`DIAG_R15`:59-75). Logic or calibration fixes can reach at most 15–20% of slow regret (`MISTAKES` §5).
  - The biggest bucket is capacity outside the forecast band, at 37% of slow regret (`MISTAKES` §2).
  - TCP_INFO adds the equivalent of 0.043 of the truth. About 0.5 would be needed for a +0.22 VMAF win over Fugu (LEDGER_X1:93-95).
- **The Fugu VMAF tie is an operating-point choice, not a capability ceiling.** N8 at κ4.85 instead of κ9.7 gives +0.275 VMAF, about z 3 at CONF's sd (LEDGER_X2:271-280). It costs:
  - BOLA bytes: +1.77 vs +0.90 MB, which fails that cell;
  - about 1/3 of the rebuffer margin vs Throughput.
- **The total-kbit price costs VMAF.** On SEL: VMAF −0.113 [−0.128, −0.098] and Yin −76.7 (ABLATION.md). L:466 gives −0.09 / −62 on calA.
- **The frozen policy's real headroom is unknown.** Given that cost, it is probably larger than +0.44.
- **Startup.** The first 4 decisions hold 16.5% of slow regret. Clairvoyant rungs are 2.18/2.62/3.65/4.38 vs 2.02/2.12/3.17/3.86 (`DIAG_R15`:82-94). The upper bound is about +0.07 pooled VMAF.
- **Normal windows are saturated.** Yin vs Throughput is −34 [−69, +11] (`GATE.md`:92). All of the advantage comes from slow windows.

## 4. Untried upgrades, ranked (R16 only; R15 is frozen)

| # | Upgrade | Expected gain | Cost | P(survives) | Fairness / browser |
|---|---|---|---|---|---|
| 1 | True forecaster scaling: lift the 4M cap, D512, slow-enriched train15x from the ~97% unused windows, plus the X3 tail-pinball Bq1/Bq2 | Fugu VMAF +0.1–0.2; slow rebuffer | Runner hours, then D300 | ~15% | Fair; same inputs |
| 2 | Byte price that depends on forecast capacity (cheap where VMAF headroom is about 0, i.e. ≥20 Mb/s) | Recovers part of the −0.11 VMAF price | Low (D300) | ~20% (untested hypothesis) | Fair; browser-feasible |
| 3 | Startup prior or per-session adaptive conformal correction | ≤ +0.07 VMAF; small startup stall cut | Low–medium | ~15% (the static startup rq refit was killed, LEDGER_X2:109) | Fair |
| 4 | Memento-style rare-sample selection for training | Slow rebuffer −0.0005 to −0.001 | Low–medium | ~20% | Fair |
| 5 | Search depth beyond H6 (batch p99 29.5 of 50 ms, `LATENCY_LOAD4.json`) | ≤ +0.1 VMAF | Small | ~10% | Fair |
| 6 | TCP_INFO decision test B1 | ≤ +0.05 VMAF | Rebank + retrain | ~10% | Needs a server-side path to the decider |
| 7 | Confidence-aware fallback | Likely negative | Small | <10% | Fair |
| 8 | New information sources (cross-session or per-client priors) | Only route past +0.2 VMAF | High | Low–medium | Fugu needs the same inputs; needs server-side state |

**Total expected gain is about +0.05–0.15 VMAF.** No item is likely to clear z 2.5 against Fugu.

**Not worth reopening:**
- abandonment, which failed in the browser;
- partial replacement, because fastSwitch is one on/off setting in dash.js;
- RL policies (Pensieve, Genet, MERINA): sim-trained Pensieve lost to Fugu on Puffer;
- LLM-based ABR, which cannot fit the latency budget;
- κ≈5 under an amended bytes rule. It is fragile on the weakest cell, and a post-look rule change was already drafted and reverted (0d613d86 → 5114aa4b).

## 5. Code quality and validity findings

Must-fix before the browser phase and the paper:

1. **The CONF rows were not produced by fcabr.** The CONF ML arm came from W3 `run_screen2` at 75a9c734 (L:476-477).
   - fcabr matches W3 bit for bit only on SEL Stage 2-D (1200/1200, st_sha 51b74930).
   - W6 HEAD (03:00Z) is earlier than CONF (03:19Z).
   - **Fix:** run the frozen `_batch` over the 600 CONF rows and the 4800 held-out rows and check identity. That is about 1 core-hour and reads no new data.
2. **The browser rebuffer risk is unmodelled.**
   - r_ml has never been measured (`AUDIT_RELEASES`:118).
   - Chrome stalls with 0.10–0.12 s still buffered, and ML stalls in the browser come from replacement bursts (`MISTAKES`:97).
   - Projected browser z for rebuffer vs Throughput is about 7.93 × √(500/600) × 0.27 ≈ 2.0, below the bar of 2.5. This is an estimate, but it has to be planned for.
   - **Fix:** measure r_ml on burned windows, observe-only.
3. **Parity is proven only on an emulator.** The check is a Python replay through realplayer13, not dash.js: 45 sessions, 0 mismatches, and 0 abandons, so the abandon path never runs. `trigger_s0-4` are dead weight in the manifest.
   - **Fix:** after the browser phase, replay the logged /decide inputs through fcabr.
4. **A fresh clone does not run the tests green.**
   - In a clean archive: 57 passed, 9 failed, 40 errors, 5 skipped. The cause is gitignored `*.npz` files (f100, traj_pool_n1p, g8c; `.gitignore`:31).
   - `freeze --check` passes, and ruff, black and mypy --strict are clean.
   - **Fix:** pin-download the files or skip when they are missing, and add a fresh-clone CI job.
5. **Docs are stale.**
   - `pyproject.toml` and README:3,32 still name the R14 `srch_abm` candidate.
   - `GATE.md:1` titles are wrong: CONF reads "R14 dev-holdout gate", and SEL `s2d_r150` reads "STAND-IN PLUMBING TEST".
   - DECISIONS:399 cites a 01:08Z entry that does not exist.
6. **Gate integrity should be disclosed.**
   - Four SEL rounds ran in sequence (L:453,458,464,469), and each new lever was aimed at the cell that had just blocked. With R14's 8, that makes about 14 cells on SEL.
   - p* was bisected so bytes land just under BOLA on calA (L:465). This was pre-registered as split-half (L:461).
   - The SEL z values are selection-biased. CONF, a single independent look, absorbs this.
   - **Report CONF and browser numbers, not SEL.**
7. **These are clean:** data hygiene (0 protected recordings, `DATA_R15.md`:17-20), latency (p99 29.5 ms) and the frozen manifest.

## 6. Recommendation after R15 (English/Scopus version)

- **Freeze R15 as is.** Scope the claim: "most advanced decision logic for a quantile-forecast MPC with causal client-side inputs." It ties Fugu on VMAF, halves its switch part, and beats it on Yin (CONF z 12.47).
  - Present the VMAF tie as a disclosed operating point: the κ / bytes trade-off curve, from N8 and ABLATION.md.
  - Include the clairvoyant ceiling.
- **Before submission:**
  1. the fcabr bit-identity check on CONF and the held-out rows;
  2. re-run DIAG D1–D3 on the frozen N3c-B3, descriptive only, to report the true headroom;
  3. measure r_ml, model the stall floor and the replacement-burst margin, and report browser z per cell;
  4. the doc fixes and full look-count disclosure;
  5. the Fugu mode-c fairness note: its emulation stalls a lot on slow windows (rebuffer 0.078, `REL_COMPARE_R15` §1). Also disclose the informational losses vs Fugu: vmaf_p5 −1.54 and ssim_db_mean −0.097.
- **R16 queue,** which needs fresh confirmatory data:
  1. true forecaster scaling plus the X3 tail-pinball sweep;
  2. a byte price that depends on forecast capacity;
  3. a startup prior or adaptive conformal correction;
  4. an in-situ rq refit on browser logs from burned windows. Real observe-only data is the only thing that ever turned a browser FAIL into a PASS (R11).