# R17 pre-registration: targeted buffer-floor fix, browser screen, one powered blind confirmation

Registered 2026-11-06 ~19:00Z, BEFORE any R17 variant, simulator or browser result exists. Owner approvals were given in chat ("start", after the fast-and-clean plan): Option A data, the ~2,000 strict-slow cap, the two-tier confirmation and the plan below. The registration may be completed, but not changed, by the commits named in §7, each committed before the data it governs. Every amendment is a new DECISIONS line with its commit time.

## 1. Target (from R16)
R15's browser stall excess vs ThroughputRule (Thr) is ML-specific (realdash14/results/r16/STALL_DIAG.md):
- **Thin buffer.** Chrome stalls with about 0.11 s still buffered.
- **Low-rung starvation** on very slow links.
- **Concentration.** The excess sits in about 10 windows.

The simulator cannot see this, and global tweaks do not fix it (R16_RESULT.md).

## 2. Step 0: sanity replay (stop rule)
- **What.** Replay R15 and Thr in the browser on the ~10 windows that carry the excess in STALL_DIAG (burned calib300 windows), 5 replays per window per arm.
- **Rule.** The excess REPRODUCES if the pooled replay R15−Thr rebuffer on those windows is > 0, with the one-sided 80% bootstrap bound (clustered by window) > 0.
- **Stop.** If it does not reproduce, R17 stops: the target is noise.
- **Use.** Descriptive only for everything else.

## 3. Candidates (W6, fcabr variants, off by default, base = frozen R15 B, tree b92fedba)
**Buffer-floor rule (one family):**
- **Rule.** The planner counts any predicted buffer below a floor b_f as stall time. This applies only when the forecaster's low quantile of throughput is below g × (the bitrate of rung 1). In that same condition the planner may drop to the lowest rung on the next decision.
- **Two strengths:** F1 (b_f = 0.15 s, g = 1.5) and F2 (b_f = 0.30 s, g = 2.0).
- **Identity.** W6 registers the exact names, code commit and tree_sha256 of both before any run (§7).

**Simulator kill rule** (as C1_kill/LEDGER_C4; members 0+2, final profile, SEL 1200, analysis14 19fbb188). A candidate is KILLED if:
- its pooled SEL vmaf_mean is lower than R15's by > 0.1, OR
- any of the other 9 primaries is not Holm-rejected, OR
- secondary_ok is False.

The simulator's stall change is reported but never used (the sim is untrusted for stalls).

## 4. Browser screen (burned data, observe-only)
- **Windows.** The 416 strict-slow windows of the R16 PRIMARY (rp13/rp9 strict-slow and windows4_dev strict-slow). No window is in any protected list.
- **Arms.** R15, F1, F2, Thr. **Interleaved**: in one play14 invocation per window, in a seeded random order per window (seed 17). The run is blind (RD14_BLIND=1).
- **Analysis.** Paired, recording-clustered bootstrap, B = 4000, seed 17. The R16 rules A1–A3 and A8, with the 17:59Z/18:06Z clarifications, apply unchanged: completeness, one source per window, HARNESS/ARM classification with worst-of-arms imputation, ARM-fail ≤ R15, identity table.
- **PASS** requires all three:
  - (a) the pooled candidate−R15 rebuffer 95% CI < 0;
  - (b) the candidate is not killed by §3;
  - (c) N_req ≤ 2,000. N_req is the strict-slow window count needed for 90% power at one-sided z ≥ 2.5, using the A4 formula (R16 17:59Z) on the candidate's ML−Thr effect: lower 80% bound, SE_boot.
- **Selection.** Among passers, the largest pooled gain. If none passes, R17 stops NEGATIVE; no confirmation is drawn.

## 5. Confirmation (one look, never-read data)
**Data:**
- A seeded draw (seed 17) over W3's Option A never-read months (CONF_SOURCES16.md a3fa477c; R16-V verified), slow-stratified using trace metadata only.
- Recordings must be disjoint from every list used before.

**Tier S:**
- N_S strict-slow windows, where N_S = min(2,000, max(1,000, N_req of the frozen winner)).
- Arms: winner and Thr, interleaved, blind.
- Primary 1: winner−Thr rebuffer, recording-clustered bootstrap.

**Tier G:**
- 500 windows, a seeded stratified random sample of the same draw, disjoint from Tier S.
- Arms: winner, Thr, BOLA, RobustMPC, Fugu, interleaved, blind.
- Primaries 2–10: the remaining R15 browser primaries, same definitions and directions as R15's browser looks.

**Browser bar:** EACH of the 10 primaries must reach z ≥ 2.5 in the registered direction. Fugu runs under R15's 3-attempt rule; more than 2% windows dropped is a reported deviation.

**Simulator CONF:**
- The frozen winner and the 4 comparators on the full draw (Tier S ∪ Tier G), analysis14 19fbb188.
- Holm over the 10 primaries; gate_holds and secondary_ok required.

**QUALIFIES** only if both the simulator CONF and the browser bar pass. Single look; no re-run, no extension.

## 6. Hygiene and operations
- **Fresh worker containers** cloned from claude/r17-kit, a branch with realdash14/stagedata/, results/stage/ and runs/stage/ removed from the tree. Workers assert those paths are absent.
- **Blind run.** Nobody reads an outcome value of the screen or the confirmation before its run is complete and its verdict is unblocked. W1 runs the frozen verdict script, and the blind checker recomputes independently with its own code within a tolerance it registers in advance.
- **Commit times count.** DECISIONS headers state commit times.

## 7. Completion commits (each before the data it governs)
- **W6:** F1/F2 names, code commit, tree_sha256 (before §3 runs).
- **W1:** the claude/r17-kit commit (interleave, blind, lists, verdict script with the §4/§5 rules), signed off by the blind checker before §4 launches.
- **W1:** the Step 0 window list (the ~10 windows named from STALL_DIAG) before Step 0 runs.
- **W3:** the Option A draw script and its seed before any draw. The Tier S/G lists are committed before any confirmation session runs.

## 8. Amendment 1 (pre-data, from R16-V2's review CHECKS2 §R17-0..2, f64109ee). No R17 variant, sim or browser result exists yet.
- **G1.** The 2,000 N_req/N_S cap is OUTCOME-INFORMED: it was set after R16 showed N_req for R15 = 1444, c2a = 1862 and c1a = 2209 on these windows. Disclosed. Justification: budget (Tier S 2,000 × 2 arms ≈ 4,000 sessions ≈ 1.2 h on 45 workers) and the browser per-window variance seen in R16. R15 is only a reference arm in R17, never a candidate, so the cap cannot advance R15.
- **G2.** The browser VMAF result in the screen is REPORT-ONLY. Picture quality is protected by the §3 sim kill (pooled ΔVMAF ≥ −0.1) and by the confirmation's VMAF primaries in Tier G (z ≥ 2.5 vs Thr, BOLA and RMPC).
- **G3.** N_req is defined only if the ML−Thr mean < 0 AND ub80 < 0. Both are computed on all 416 windows with A2 imputation. Otherwise (c) fails.
- **G4 (Step 0).**
  - Statistic: for each window, the mean over replays of R15 rebuffer minus the mean over replays of Thr rebuffer, then pooled over windows.
  - REPRODUCES iff the 20th percentile of the window-clustered bootstrap (B = 4000, seed 17) is > 0.
  - Interleaved and blind.
  - A HARNESS failure is re-run up to 3 attempts. An ARM failure is imputed as the worst of the 2 arms on that window.
  - W1 commits the analysis code before Step 0 runs.
- **G5 (§3 precise).**
  - The "low quantile" is the forecaster's P20.
  - The condition is P20 < g × (bitrate of ladder rung index 1, 0-based, i.e. the second-lowest rung).
  - The drop: while the condition holds, rung 0 is in the action set with no downswitch limit or hold, for every decision after segment 0. Segment 0 stays the frozen base's fixed rung.
  - W6 confirms this maps onto the fcabr code, or states the exact equivalent, in the identity commit before any run.
- **G6 (§3 sim kill).** Pooled 50/50 slow/normal; evaluator = final, with none reported alongside. Run on the committed SEL comparator rows. Members 0+2, averaged recursively. Scorer score_gate14 as pinned in HASHES14 (analysis14 19fbb188).
- **G7 (§4 carried rules).**
  - ML-only first-rung check, with the 2% refusal.
  - A2 imputation = worst of the 4 screen arms.
  - HARNESS_PERSIST at attempts ≥ 3 (complete case).
  - Re-play branch r17H-<slice>.
  - Per-window arm order = a seeded permutation, seed = sha256("17:" + window_id).
  - The F1/F2 identity table is registered by R16-V2 from W6's identity commit, and enforced like A8.
- **G8 (§5 sim CONF).** Profile final, members 0+2 averaged recursively, analysis14 19fbb188 / score_gate14 per HASHES14. Holm over 10, gate_holds, secondary_ok. Plain (none) is reported as descriptive.
- **G9 (§5 data).**
  - The strict-slow definition is the one used for the R16 screen lists (W1's rule, as committed in realdash14/lists/screen_primary_meta.json).
  - Trace-bandwidth metadata may be read for stratification only.
  - SHORTFALL rule: if the complete first weeks of the 10 Option A months yield fewer than N_S strict-slow windows, extend in seeded order to the full months (still never-read). If still short, N_S = what is available. If that is below 1,000, there is NO confirmation and R17 stops (reported as a deviation).
- **G10 (Tier G).**
  - Strata: 50% strict-slow and 50% other windows, seeded.
  - The 9 primaries:
    - Thr: Yin, VMAF
    - BOLA: Yin, VMAF
    - RMPC: Yin, rebuffer, VMAF
    - Fugu: Yin, rebuffer
  - Thr rebuffer is Tier S only.
  - Both tiers: B = 4000, seed 17, recording-clustered.
  - A2 imputation and the ARM rule apply. Fugu windows dropped under R15's 3-attempt rule are complete-case for the Fugu primaries; > 2% dropped is a reported deviation.
  - POWER RULE, decided before freeze: W1 projects each of the 9 z values to n = 500 from the already-unsealed R15 reserve_fresh browser look (z × √(500/297)). If any projected z < 3.0, Tier G is enlarged to the smallest n giving all projected z ≥ 3.0, capped at 1,000.
- **G11 (§5 disjointness).** Recordings must be disjoint from:
  - train6, train15x, SEL, D300
  - conf.json, confirm14b, holdout14b, holdout500, stageB14, stageB500, reserve_fresh
  - calib300, smoke20, rp13/rp9 lists, dev14/dev14x
  - windows4_dev, windows4_test
  - the R16 screen lists (screen_primary_*, screen200_*)
  - the R17 Step 0 list

  W3 verifies this by recording, as for dev4. R16-V2 re-checks.
- **G12.**
  - The kit logs Chrome version/binary sha256 and torch version/build per session, and asserts a single value of each per run.
  - The confirmation runner and verdict script are part of claude/r17-kit and are signed off by R16-V2 before the confirmation launches.
  - The F1/F2 identity table: see G7.
- **G13.** Neither the browser confirmation result nor the sim CONF result is read by anyone until BOTH runs are complete and the coordinator unblocks the verdict.

## 9. Amendment 2 (pre-data completion commits and checker notes n1–n3; no R17 outcome exists yet)
- §7 completion commits, each committed before the data it governs:
  - **F1/F2 identities (W6):** claude/r17-variants 7a0b510a, identity note eeb959f4 (fcabr/variants/configs/floor/IDENTITY_R17.md).
    - F1 = `…_batch_bf0.15_g1.5`, tree 423c7f63…
    - F2 = `…_batch_bf0.3_g2.0`, tree a6d971d5…
    - Base verifies (b92fedba).
    - Mapping to G5: P20 of the 2-s horizon capacity forecast < g × ladder_kbps[1] (365 kb/s), i.e. 547.5 kb/s for F1 and 730 kb/s for F2. While it holds, stall terms use max(0, buf − b_f). Rung 0 is already in the action set; segment 0 keeps first_rung = 2. Inert (bit-identical to the base) when the condition is false.
  - **Step 0 list (W1):** claude/r17-kit 3781ef26 (realdash14/lists/r17_step0.json). It holds the 10 calib300 slow windows with the largest R15 browser-minus-sim stall seconds; rp13 ids are 4704, 3153, 3864, 4563, 1826, 5105, 523, 3208, 4351, 2998. Runner step0_run.sh REP (REP = 0..4, order seed 17 + REP).
  - **Draw script (W3):** claude/r14-w3 219c4166 (pipeline/r14/w3/r17/draw17.py; supersedes f57252c5; NOT run).
    - Strict-slow = draw14.is_slow, sha-checked against HASHES14 (426a8a1d). It agrees with the w4b flag on all 3,000 windows4_dev windows.
    - The draw refuses without --go and r17/FROZEN, and allows only one draw.
- **n1 (Tier G power rule).** The projected z for each of the 9 Tier G primaries = the R15 reserve_fresh z, scaled by √(n/297), and SHIFTED by the frozen winner's winner−R15 difference in Yin and VMAF measured on the screen (strict-slow windows, vs R15; this is disclosed as a slow-window estimate). If a projected z is still < 3.0 at the 1,000 cap, Tier G proceeds at 1,000 and the shortfall is reported.
- **n2.** The draw uses draw14.is_slow, as above.
- **n3.** The identity table, frozen_verified and the ML first-rung check are enforced in the confirmation runner (Tier S and Tier G) as well as in the screen.
- **Step 0 and the screen run only on the fresh claude/r17-kit containers (§6).** W3's dev-box cleanup to free disk for the draw may delete only W3-generated files that are already pushed or re-downloadable; W3 lists them in its LEDGER.
