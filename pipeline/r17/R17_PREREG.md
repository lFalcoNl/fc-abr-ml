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
