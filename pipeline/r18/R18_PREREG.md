# R18 pre-registration: full, powered, blind re-test of frozen R15 against all four comparators

Status: DRAFT (pre-data). Nothing in this document is informed by any R18 outcome; no R18 window has been drawn,
downloaded or played. Commit time of this file is its registration time (DECISIONS header).

## 0. Owner decision and what this look is

- **Owner decision** (2026-11-06 ~20:40Z, verbatim): "R15 re-test on never-read data and wrapping up with the final
  report and paper"; "Run full tests for r15 agains everyone"; "test must be long and full".
- This overrides R16's registered default A12 ("R15 itself may not be re-tested; default no") and R15's registered
  consequence of 08:41Z ("no re-pick and no re-look"). **Disclosed deviation.** R18 is R15's **second registered
  real-browser confirmation look**. The first look (reserve_fresh, 297 windows, 9/10, Thr rebuffer z 0.33) stands as
  FAILED and is reported in every write-up next to R18, whatever R18 shows.
- holdout500 and stageB500 (R15-played, never unsealed) **stay sealed**. R18 does not read, merge or score them.
- Model: **no change**. The arm is frozen R15 = N3c-B3, fcabr config
  `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`, tree_sha256 b92fedba…,
  forecaster R15-0, K=76, served through the same dash.js custom rule + local decision service as in the R15 looks.
  Every ML row must carry tree_sha256 b92fedba (frozen_verified) or the session is a HARNESS failure.

## 1. Hypotheses (unchanged from R15's registration)

The 10 one-sided superiority primaries of DECISIONS 14:10Z (2026-11-05), same estimands, directions and estimator
(analysis14 at 19fbb188, recording-clustered paired bootstrap):

| Comparator | Yin QoE | Rebuffer ratio | Mean VMAF |
|---|---|---|---|
| dash.js ThroughputRule (Thr) | P1 | P2 | P3 |
| dash.js BOLA | P4 | — (descriptive) | P5 |
| RobustMPC | P6 | P7 | P8 |
| Fugu | P9 | P10 | — (descriptive) |

The two excluded cells (BOLA rebuffer, Fugu VMAF) are reported descriptively with the same estimator, outside the
family, exactly as before. The 80 secondary cells are analysis14's, unchanged.

## 2. Bar (stricter than R15's first look, because this is a second look)

- **Browser QUALIFIES** iff analysis14's gate_holds (all 10 primaries Holm-rejected at its family-wise 0.05 AND
  secondary_ok) **and every one of the 10 primaries has z ≥ 2.81** in the registered direction.
- z ≥ 2.81 ⇔ one-sided p ≤ 0.0025 = 0.05 / (10 primaries × 2 looks): Bonferroni over the 10 primaries and over R15's
  two browser looks, which keeps the family-wise error of "R15 passes the browser bar on some look" ≤ 0.05.
  (The first look's bar was 2.5.)
- **Simulator CONF on the R18 draw** (frozen R15 + the 4 comparators, the R15 CONF procedure, analysis14 19fbb188):
  gate_holds with z ≥ 4 on all 10 primaries (R15's registered simulator bar).
- **R15 QUALIFIES (R18)** only if both pass. Single look each. No re-run, no extension, no re-draw, no subset
  re-analysis promoted to a claim. Any failure → R18 is reported as negative and R15's claim stays
  "best QoE and VMAF against all four; stalls better than RobustMPC and Fugu; not shown better than ThroughputRule".

## 3. Data (never-read; "long and full")

- **Pool:** Option A never-read months of CONF_SOURCES16.md (claude/r14-w3 a3fa477c), restricted as W3 recommended
  to the 10 complete months: 2022-05, 2022-08, 2022-10, 2022-12, 2023-04, 2023-06, 2024-02, 2024-03, 2024-09, 2024-11.
  The 3 months with a missing first-week day (2023-07, 2024-10, 2024-12) are not used.
- **Size: N = 4,000 windows = 2,000 slow + 2,000 normal**, slow = draw14.is_slow (sha-checked against HASHES14,
  426a8a1d), the same 50/50 enrichment rule as SEL/CONF/reserve_fresh (draw14.enrich_select, first n/2 slow and first
  n/2 normal in hash order), so every estimand has the same population as R15's earlier looks.
  - Split evenly over the 10 months: 400 windows per month (200 slow + 200 normal), first week (days 01–07) of each.
    If a month's first week has < 200 slow windows, the shortfall is taken in seeded order from the remaining months'
    first weeks (then their full months); the realised per-month counts are reported.
  - Why 2,000 slow: the binding cell is P2 (Thr rebuffer; ~0 contribution from normal windows). Its N_req for 90%
    power at z ≥ 2.81 from R16's burned strict-slow estimate (N_req 1,444 at 2.5 × ((2.81+1.2816)/(2.5+1.2816))²)
    is ≈ 1,690 slow windows. **Disclosed:** that estimate is OUTCOME-INFORMED (burned windows) and R15's fresh
    reserve_fresh slow estimate was much smaller (−0.00058); under it R18 has low power for P2. Power is reported,
    not used to pick N after data. 4,000 > R15's planned final-run cap of 3,000 (owner: "long and full").
- **Seed:** 18. One draw only. The draw script (W3, a parameterised copy of draw17.py → draw18.py) refuses without
  `--go` and `r18/FROZEN`, and allows one draw.
- **Disjointness (by recording):** all lists of R17 G11 (train6, train15x, SEL, D300, conf.json, confirm14b,
  holdout14b, holdout500, stageB14, stageB500, reserve_fresh, calib300, smoke20/smoke20b, rp13/rp9 lists,
  dev14/dev14x, windows4_dev, windows4_test, R16 screen lists, R17 Step 0 list) — and, since all are in other months,
  this is a month-level guarantee plus W3's per-recording assert. R16-V2 re-checks.
- Trace bandwidth metadata may be read for stratification only (is_slow). No outcome of any arm on these windows
  exists before the run.

## 4. Browser run (blind, interleaved, all five arms on every window)

- Arms on **every** window: R15, Thr, BOLA, RobustMPC, Fugu (Fugu mode as in R15's looks). 4,000 × 5 = 20,000
  sessions. Per-window arm order = seeded permutation, seed = sha256("18:" + window_id); all five arms of a window are
  played consecutively on the same worker. Slices are contiguous blocks of the draw's analysis order (which mixes
  strata and months), assigned round-robin to workers.
- Kit: claude/r18-kit = claude/r17-kit ba8ff586 + only the changes needed for one five-arm tier (W1). Same play code,
  same media, same Chrome/torch identity per row with single-value assert (G12), sealed paths removed and asserted
  absent, blind rows with row_sha256, ML first-rung check (n3), frozen_verified.
- **Failures (carried rules):**
  - HARNESS failure (harness/container/network, no outcome-bearing row) → re-play up to 3 attempts in total, on the
    same window and arm order, on any worker (branch r18H-<slice>).
  - Fugu "did not finish in 1100 s" after 3 attempts → that window is dropped for analysis14 as in R15 (complete
    case); > 2% dropped is a reported deviation.
  - Any other ARM failure after 3 attempts (an arm produced a row that fails validation for an arm-caused reason) →
    the window is dropped from analysis14 (its fixed rule), the count is reported per arm; > 2% for any arm is a
    reported deviation. (analysis14 at 19fbb188 is not modified; worst-arm imputation is reported as a sensitivity.)
- Workers: the 44 ready R17 workers plus up to 46 fresh workers cloned from claude/r18-kit (same setup and
  sealed-path asserts). No worker that ever held R15 stage data (R16 pool) plays R18.
- Chrome binary, dash.js, media, mahimahi and decision-service code are those of the R15 looks; any difference is a
  reported deviation and must be committed in the kit before launch.

## 5. Simulator CONF on the same draw

- W3 runs frozen R15 + Thr, BOLA, RobustMPC, Fugu (mode-c) on the 4,000 windows in the simulator, exactly the R15 CONF
  procedure (gate14/conf_r15.py as registered, evaluator final, members 0+2 averaged recursively, score_gate14 per
  HASHES14), blind; rows are committed and not scored until §6.

## 6. Blindness, verdict and checks

- Nobody (coordinator, W1, W3, R16-V2, workers) reads an outcome value of either run until BOTH runs are complete and
  the coordinator writes "R18 verdict unblocked" in DECISIONS (G13). Progress is tracked by row counts and
  row_sha256 only.
- Verdict: W1 runs the frozen R18 verdict script (committed in claude/r18-kit before launch: analysis14 19fbb188,
  B = 10,000, the §2 bar, the drop accounting). R16-V2 recomputes independently with its own code and a tolerance it
  registers before unblinding. Disagreement beyond tolerance → no verdict until resolved and disclosed.
- Report (registered, whatever the result): all 10 primaries with z and 95% CI, both excluded cells, the 80
  secondaries, per-stratum (slow/normal) and per-month descriptive tables, achieved power for P2, drops per arm,
  both R15 looks side by side.

## 7. Completion commits (each before the data it governs)

1. This pre-registration + DECISIONS line (before any draw).
2. W1: claude/r18-kit commit (five-arm runner, slices, verdict script); R16-V2 sign-off.
3. W3: draw18.py + seed 18 committed; r18/FROZEN written by the coordinator only after 1–2; then the single draw;
   W3 commits the list + window npz + manifest; R16-V2 disjointness re-check.
4. Coordinator launch line (kit commit, list sha256, worker count) before the first R18 session.

## 8. Then

Final report and paper (owner): whatever R18 shows, the write-up reports R15's simulator CONF (pass), browser look 1
(fail, 9/10), and R18 (both runs), with R16/R17 as negative attempts to close the stall gap.
