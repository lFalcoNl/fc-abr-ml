# R18 pre-registration: full, powered, blind re-test of frozen R15 against all four comparators

Status: REVISED DRAFT v3 (pre-data), incl. the owner's candidate policy (21:50Z), the screen (21:47Z entries) and the 02:25Z order. Nothing here is informed by any R18 outcome: no R18 window has been drawn,
downloaded or played. **Registration = the FREEZE commit**. The DECISIONS "R18 FREEZE" entry records that commit's
SHA and commit time. The first draft (main ef454716, 20:42Z) has no standing as a registration. v2 adds the review
fixes: R16-V2 CHECKS2 §R18-1/2 (B1–B3, S1–S8) and pipeline/r18/REVIEW_R18_DRAFT_workflow.txt, as resolved in
HANDOFF_R18.md §4.

## 0. Owner decision and what this look is

- **Owner (2026-11-06, ~20:40Z, verbatim):** "R15 re-test on never-read data and wrapping up with the final report
  and paper"; "Run full tests for r15 agains everyone"; "test must be long and full".
- **What the owner decided.** R16 A12 (DECISIONS 17:50Z) reads verbatim: "Whether R15 itself may be re-tested on
  never-read data is an owner decision. The default is no." The owner took that reserved decision and reversed its
  default. This is a **disclosed deviation from the earlier registered plan**. It reverses two things from the 08:41Z
  entry (R15 reserve_fresh look FAILS): "No re-pick and no re-look", and "The time-fit N, draw, build week and final
  run do not happen for R15".
- **What R18 is.** R18 is R15's **second registered real-browser confirmation look**, plus a simulator CONF on the
  same windows. It stands in for R15's registered final run.
  - Look 1 (reserve_fresh, N = 297, 9/10, Thr rebuffer z 0.33) stands as FAILED. Every write-up reports it next to
    R18, whatever R18 shows.
  - Items registered for R15's final run (DECISIONS 2026-11-04 17:20Z):
    - The natural-mix column is INCLUDED (§6).
    - The fastSwitch-off descriptive replicate is OMITTED, for compute reasons. This is a disclosed omission.
- **Sealed data stays sealed.** holdout500 and stageB500 (played by R15, never unsealed) are not read, merged or
  scored.
- **Model: the R18 arm "R18c" is decided by the registered do-no-harm screen (DECISIONS 21:47Z–22:20Z, 02:25Z).**
  - R18c = frozen R15 + the buffer-floor fix F1 (`..._batch_bf0.15_g1.5`, tree 423c7f63…) if F1 passed the screen. Otherwise R18c = frozen R15 unchanged. Candidate A (browser-calibrated map) was killed by its simulator rule.
  - The freeze entry names R18c's config and tree hash, and the identity table is fixed there.
  - Where this file says "the R15 arm", read R18c. Frozen R15 itself (config below, tree b92fedba…) is a second ML arm only when R18c ≠ R15.
- **Frozen R15 = N3c-B3:**
  - fcabr config `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`;
  - tree_sha256 b92fedba…;
  - forecaster R15-0, K = 76;
  - served through the dash.js custom rule and the local decision service (decider14, which resolves the ML through
    fcabr.variants.named.build_named).
- **Disclosed path change.** The decider's ML path differs in code from the R15 look kit (dff65713). The frozen
  manifest check (tree_sha256, frozen_verified) ties the ML to the same tree.

## 1. Hypotheses (unchanged from R15's registration)

The 10 primaries are the one-sided superiority tests of DECISIONS 2026-11-05 14:10Z. Estimands, directions and
estimator are unchanged: analysis14 at sha 19fbb188, recording-clustered paired bootstrap.

| Comparator | Yin QoE | Rebuffer ratio | Mean VMAF |
|---|---|---|---|
| dash.js ThroughputRule (Thr) | P1 | P2 | P3 |
| dash.js BOLA | P4 | — (descriptive) | P5 |
| RobustMPC | P6 | P7 | P8 |
| Fugu | P9 | P10 | — (descriptive) |

The two excluded cells (BOLA rebuffer, Fugu VMAF) are reported descriptively with the same estimator, outside the
family. The 80 secondary cells are analysis14's, unchanged.

## 2. Bar

**Browser.** Each tested ML arm QUALIFIES on its own (separate claims, §6) iff both of these hold:
- analysis14's gate_holds is true (all 10 primaries Holm-rejected AND secondary_ok);
- each of the 10 primaries has analysis14 **z ≥ 2.81** in the registered direction.

The bar applies to analysis14's per-test `z` field (advantage / bootstrap SD), not to its bootstrap p.
- **Why 2.81.** Under a normal approximation, z ≥ 2.81 is one-sided p ≈ 0.0025.
- **Error bound.** QUALIFIES needs all 10 primaries in the same look (an intersection-union test). So the chance
  that an arm passes the browser bar in R18 when any one of its primaries is null is at most ≈ 0.0025.
  - For frozen R15, which also had look 1 (z ≥ 2.5, ≈ 0.0062), the bound over its two looks is ≈ 0.0087.
  - When R18c ≠ R15 there are two tested arms. The chance that either passes in R18 with a null primary is at most
    ≈ 0.005. Claims are made per arm and are worded per arm.
- The bar is stricter than look 1's 2.5 because this is a second look.

**Simulator.** The simulator CONF on the R18 draw passes iff gate_holds is true and each of the 10 primaries has
z ≥ 4. This is R15's registered simulator bar, under R15's registered CONF procedure (§5).

**An arm QUALIFIES (R18)** only if both its browser and its simulator verdicts pass; the claim names that arm
(R18c, and frozen R15 when R18c ≠ R15).
- One look each. No re-run, no extension, no re-draw, and no subset re-analysis promoted to a claim.
- **Disclosed effect of the larger N.** At N = 4,000, secondary_ok (Holm over 80 one-sided "comparator better"
  cells) can detect much smaller comparator edges than at 297, so it is stricter. A fixed simulator z ≥ 4 is looser
  in effect size at 4,000 than at CONF's 600.

**Claim wording (fixed now, applied whatever R18 shows).**
- **Pass:** "R15 qualifies on all 10 registered primaries in R18 (browser + simulator), after a failed first browser
  look (disclosed)".
- **Failure:** "R15 does not qualify (browser look 1 failed P2, z 0.33, N=297; R18 failed <cells and/or the
  simulator bar>)".
  - Every per-cell result of both looks and of the simulator CONF goes in descriptive tables.
  - No superiority wording is used outside the 10 primaries, or for any primary that R18 failed.
- **Never claimed:** VMAF vs Fugu, or stalls vs BOLA.

## 3. Data (never-read; one algorithm = draw18.py as committed before FROZEN)

**Pool.** The 10 complete Option A never-read months of CONF_SOURCES16.md (claude/r14-w3 a3fa477c): 2022-05,
2022-08, 2022-10, 2022-12, 2023-04, 2023-06, 2024-02, 2024-03, 2024-09, 2024-11.
- Not used:
  - the 3 months with a missing first-week day (2023-07, 2024-10, 2024-12);
  - 2023-09 (its status was never documented).
- R17 drew nothing. The draw script asserts that pipeline/r14/w3/r17/draw/DRAW17.json is absent (added by the pre-FROZEN amendment of §7 item 3).

**Population (disclosed).** The windows have the same 50/50 slow/normal mix and the same slow rule (draw14.is_slow,
sha256 426a8a1d per HASHES14; ≡ W4b) as SEL, CONF and reserve_fresh. But they are a **different population**: 10
never-read months from 2022–2024, equally weighted. R15's earlier looks came from 2023-12 (rp13) and 2024-07 (rp9),
plus 2022-01 for reserve_fresh, and were drawn by build_selconf.py / build_reserve.py with one window per recording.
Look-1 and R18 results are therefore not directly comparable.

**Algorithm.** draw18.py (claude/r14-w3 30da1848, plus any pre-FROZEN amendments named in the freeze entry), seed 18:
1. **Month order.** order = random.Random(18).shuffle(sorted(MONTHS)). It is written to DRAW18.json before any
   download.
2. **Stream each month.** Each month's first week (days 01–07) is streamed with the PREREG4/puffer6 trace rule, in
   puffer6 hash order. Only the first **KEEP_M = 20,000** windows of the week in hash order are kept. Every window of
   the week is classified by draw14.is_slow (trace metadata only), so the week's full slow count is recorded.
3. **Eligibility.**
   - A window is eligible iff its recording is in no earlier list (exclusion set below).
   - **Several windows per recording are allowed.** There is no one-per-recording rule. This is valid because the
     bootstrap is recording-clustered.
4. **Per-month quota.** Each month gives the first 200 eligible slow and the first 200 eligible normal windows in hash
   order. This is cross-checked against draw14.enrich_select with n = 400 on the eligible prefix.
5. **Shortfall.** A month with fewer than 200 eligible slow windows gives all it has, plus its 200 normal.
   - The deficit is filled, in the seeded month order, from the other months' first weeks: the next eligible slow
     windows in hash order after their own 200.
   - If that is still short, it is filled from their full months (days 08–end, set "r18_YYYY-MMx"), by the same
     rule.
   - If it is still short, the draw exits. That is reported as a deviation, and there is no smaller look.
   - Draw restart rule (one draw only): DRAW18.json (the month order) is written before any download. If the process
     crashes before draw18.json exists, the same command is re-run and must reproduce the identical month order and
     reuse the written DRAW18.json (a restart, not a second draw). Once draw18.json exists, no re-run is possible.
   - The realised per-month counts are reported.
6. **Analysis order and list id.** The 4,000 selected windows are sorted by (seeded month order, hash position).
   Then random.Random("18:enrich").shuffle is applied. List id = the position in that order, 0..3999.
7. **Outputs.** draw18.json (with npz_sha256 and n inside), draw18_windows.npz, draw18_windows.sha256 and DRAW18.json
   (order, per-month counts, shortfall log, exclusion sources and their sizes, shas).

**Size.** N = 4,000 windows = 2,000 slow + 2,000 normal (400 per month nominal; the realised per-month counts differ
only through the shortfall rule, which draws extra slow windows from other months' first weeks, then from their full
months including the short month's own days 08–end).
- 4,000 is larger than R15's planned final-run cap of 3,000 (owner: "long and full").
- Size is FULL, fixed by the owner (DECISIONS 02:25Z) before any R18 data exists.

**Disjointness, by recording.** The exclusion set is the R17 G11 list set:
- train6, train15x, SEL, D300;
- conf.json, confirm14b, holdout14b, holdout500, stageB14, stageB500, reserve_fresh;
- calib300, smoke20/smoke20b, the rp13/rp9 lists, dev14/dev14x;
- windows4_dev, windows4_test;
- the R16 screen lists, the R17 screen lists (never created), and the R17 Step 0 list;
- W1's index-only lists, resolved through their parent npz (d1).

The check uses recording names only and prints only counts; no outcome is read. Every pool month is also asserted to
be outside every used month. R16-V2 re-checks after the draw.

**Power, registered before the draw.** P2 (rebuffer vs Thr) is the binding cell. Normal windows add about 0 mean and
0 variance, so P2 is in effect a slow-only test on 2,000 windows.
- **Under R16's burned strict-slow estimate** (−0.00301; outcome-informed): N_req = 1,444 × ((2.81 + 1.2816) /
  (2.5 + 1.2816))² ≈ 1,690 slow windows, so power ≈ 0.95 at 2,000 (stated for each tested arm separately; the burned estimate is for R15).
- **Under R15's fresh look-1 estimate** (reserve_fresh slow difference −0.00058): the projected z at N = 4,000 is
  ≈ 1.21, so power ≈ 0.05. 90% power would need ~22,800 slow windows.
- **Stated plainly:** if the fresh estimate is right, P2 will very probably fail. N was not chosen from any R18 data.

## 4. Browser run (blind, interleaved, all five arms on every window)

**Arms and sessions.**
- All five arms play every window: R18c (slot `ml`), Thr, BOLA, RobustMPC, Fugu. When R18c ≠ frozen R15, frozen R15 also plays EVERY window as slot `ml_r15` (6 arms, 24,000 sessions), and the browser bar of §2 is applied to R15 as its own claim, separately from R18c's (owner 03:00Z: as much proof for R15 as possible). Each arm's claim is its own intersection-union test; no claim is made for an arm that misses the bar. Fugu, BOLA and RobustMPC builds are as in
  R15's looks; the kit hashes them.
- 4,000 × 5 = 20,000 sessions.

**Arm order and slicing.**
- The per-window arm order is a permutation of the sorted arms, seeded by sha256("18:" + str(list_id)), where
  list_id is the decimal list id 0..3999 (play14 --order-hash-prefix 18: --id-offset 0).
- All arms of a window (5 or 6) play consecutively on the same worker. The order is a permutation of the sorted slot names of the frozen arm set (IDENTITY_R18.json), seeded as above. play14 uses 4 lanes.
- Slice K of N = the windows with list_id % N == K (play14 --slice K/N). N and the slice→worker map are fixed in the
  launch line (§7).

**Kit.** claude/r18-kit = claude/r17-kit ba8ff586 plus the changes below. The diff is signed off by the blind
checker before launch.
- one five-arm tier;
- R16-V2's R17-8 C1–C4 fixes (retry only HARNESS; the draw→runner npz/ids/stratum interface; a once-only unseal
  guard);
- restored ML identity collection (formerly 0696442f:realdash14/r17_confirm_verdict.py:57);
- the rules below.

Kit identity and blindness:
- The Chrome for Testing 141.0.7390.37 binary sha256, dash.js 4.7.4, the media, mahimahi f1346c38 and the torch
  build are logged per row and must be single-valued (G12).
- Rows are blind (RD14_BLIND=1) and carry row_sha256.
- sealed_guard runs first and asserts that no stagedata / results/stage / runs/stage / windows4_test path is
  present.
- **Disclosed:** sealed blobs remain in r17-kit history. materialize extracts only its pinned files and the named
  draw files, each sha256-checked against the launch line.

**Failure classes** (R16 A2 / DECISIONS 18:06Z classification, R17 C1, tightened as confirmed by R16-V2 CHECKS2
§R18-2):

- **HARNESS.** Only exact pre-playback messages, or a log proving zero media requests.
  - play14 retries a HARNESS failure in the lane with a fresh Chromium, up to 3 attempts in total.
  - If attempts reach 3, the failure is final (HARNESS_PERSIST). It is complete case: analysis14 drops that window.
    It is counted, and a share above 2% is a reported deviation.
- **ARM.** "player error…", "produced no result" (unless the log proves zero requests), Fugu "did not finish in
  1100 s", and any other started-but-unfinished or unscorable session.
  - ARM failures are **never re-played**.
  - **Imputation, applied before analysis14.** analysis14 stays unmodified at 19fbb188. The imputation is applied to
    every metric analysis14 reads (primary and secondary metrics), each in its own direction (rebuffer: lower is
    better; VMAF and Yin: higher is better).
    - A failed **ML** session gets that window's **worst** value across the arms that played it.
    - A failed **comparator** session gets that window's **best** value across those arms.
  - Both imputations work against R15.
- **UNCLASSIFIED.** The report refuses.
- **IDENTITY_FAIL.** Either the ML session is refused by the frozen-manifest check, or an ML row's (config,
  tree_sha256, frozen_verified) ≠ (R15 config, b92fedba…, True).
  - Never ARM, never imputed.
  - It voids that worker's whole slice, which is re-played on another worker.
- **Never played** (container reclaimed, usage-limit pause, etc.).
  - Only the listed (window, arm) sessions are re-played, on any eligible worker, on branch r18H-<slice>.
  - Each (window, arm) row comes from ONE source (R17 K1): the original slice branch if that session is complete
    there, else r18H.
  - Provenance is recorded per (window, arm).
  - The verdict refuses unless every one of the 20,000 (window, arm) pairs is either a row or a classified failure.
    An incomplete run is void.
- **ML first-rung mismatches** are counted. The verdict refuses if they exceed 2% of windows.

**Sensitivities** (reported, never binding):
- symmetric worst-arm imputation (R17 C1);
- the look-1 rule (a Fugu ARM failure → whole-window drop, as in look 1; other ARM failures as C1);
- complete case;
- P2 on all windows where ML and Thr are both complete.

**Workers.**
- Fresh containers cloned from claude/r18-kit, set up with runner_setup.sh, with sealed_guard passing.
- No container that ever held R15 stage data plays R18.

## 4b. Arms, order and what "better than R15" means (owner 02:25Z and 03:00Z; this version replaces the 02:25Z sim-first reading)

1. The tested ML arms are fixed at the freeze by IDENTITY_R18.json (config name, full tree_sha256, frozen_verified):
   - slot `ml` = R18c (R15 + F1 if F1 passed the screen, otherwise R15 unchanged);
   - slot `ml_r15` = frozen R15 (tree b92fedba…), present iff R18c ≠ R15.
2. The browser run and the simulator CONF run in parallel after the draw, both blind (§6). There is NO simulator-first
   read: the browser plays every arm on every window whatever the simulator shows ("anyway run long test", owner).
3. "R18c better than R15" is a DESCRIPTIVE label, computed after unblinding and not used for any decision. It is true
   iff, in the simulator on the draw (paired R18c − R15, recording-clustered bootstrap B 10000 seed 14050):
   R18c passes the simulator bar; the slow-window rebuffer difference is < 0 with its one-sided 95% upper bound < 0;
   pooled ΔVMAF ≥ −0.05; the 95% lower bound of pooled ΔYin ≥ −0.5% of R15's mean Yin. The browser paired R18c − R15
   is reported the same way, descriptively.
4. The browser bar (§2) and the failure rules (§4) are identical for both arms. No result changes them.
5. Disclosure: R18c was selected on burned data after R15's failed look 1 and after R16/R17; the screen candidates
   and their outcomes are listed in the report (A killed in the simulator; F1 passed/failed the screen as recorded).

## 5. Simulator CONF on the same draw

**Binding evaluator.** R15's registered CONF procedure (gate14/conf_r15.py), parameterised for the R18 list
(conf_r18.py, evaluator none_j0):
- run_screen2 with fidelity none, one run, imod seeds (seed = i % 5);
- plan-k 76, R15-0 fc-dir / rq-map;
- BOLA --bola-fix; Fugu mode-c (r16/run_fugu_c.py).

The final profile (members 0+2) is descriptive only. If compute runs out it may be omitted, and the omission is
reported.

**Sim ML (both ML arms through the same code path).** R18c and frozen R15 are both run through the fcabr
simulator runner (fcabr fast-sel / run_fcabr_fid.py with the empty "none" profile, one run, imod seeds), so the
paired R18c − R15 comparison is not confounded by implementation. R15's rows are thereby checked against the cand15
path: the equivalence evidence is
(the cand15 port is not used for the draw):
- W3 LEDGER 2026-11-06T04:02:26Z / audit 7a585c0b §5.1: fcabr fast_sel at the frozen config reproduces R15's CONF
  rows 600/600 (st_sha256 04574ca9) and the N3c-B3 held-out rows 4800/4800 (baf4d2aa);
- the R16/R17 fcabr preflights (bit-identical on 8 SEL windows).

**Scoring and blindness.**
- Scorer: score_gate14 --expect-n 4000 --b 10000, analysis14 asserted at 19fbb188, one scoring per tested ML arm
  against the same four comparator rows.
- Reported with every simulator result: frozen R15 as its own arm and the paired R18c − R15 differences (ΔVMAF, ΔYin,
  Δrebuffer pooled and on slow windows, with recording-clustered 95% CIs), owner 22:08Z.
- The rows are committed and are not scored until §6 unblocks them.

## 6. Blindness, verdict and checks

**Blindness.** Nobody reads an outcome value of either run until BOTH runs are complete and the coordinator writes
"R18 verdict unblocked" in DECISIONS.
- Coordinator, kit author, draw/sim operator, checker and workers are all bound by this.
- Progress is tracked by row counts and row_sha256 only.

**Verdict.** The frozen R18 verdict script, committed in claude/r18-kit before launch, runs in a fresh checkout with
sealed_guard. It makes ONE FG.gate call per tested ML arm (one call when R18c = R15), each on that arm's five-arm set (the ML arm and the four comparators):
- analysis14 19fbb188, B = 10,000, bootstrap seed 14050 (as R15's looks), tests = default_tests();
- rows without a 'regime' key;
- frozen_n = 4,000 and natural_slow_share from DRAW18.json (defined there as the slow fraction of the kept 20,000 windows over the ten first weeks), never allow_incomplete;
- if the check_frozen id convention refuses list ids, the script asserts the equivalent completeness itself and
  states it.

Failed-session imputation (§4) uses, for each call, only the arms of that call's five-arm set, so one ML arm never
influences the other's verdict. A window where no arm of a set played is MISSING and refuses the verdict.

The verdict output:
- QUALIFIES (browser), per ML arm = gate_holds AND min z over the 10 ≥ 2.81;
- drop and imputation accounting is computed by the script itself, per arm and cause, with denominator 4,000;
  analysis14's drop_deviation flag is not used.

The verdict refuses on any of these:
- a missing session;
- an IDENTITY_FAIL that has not been re-played;
- a non-single-valued environment value;
- ML first-rung mismatches above 2% of windows (first rung of an ML session differing from that slot's modal first rung);
- an UNCLASSIFIED failure.

**Independent recompute.** The blind checker recomputes with its own code (the same seed, for bit-level
reproduction), within a tolerance it registers before unblinding. A disagreement beyond tolerance means no verdict
until it is resolved and disclosed.

**Report (registered, whatever the result):**
- all 10 primaries with z and 95% CI;
- both excluded cells and the 80 secondaries;
- per-stratum (slow/normal) and per-month descriptive tables, with month taken from draw18.json by list id;
- the natural-mix column;
- achieved power for P2: the A4 formula at bar 2.81, with R18's P2 SE_boot, at the two pre-named effects −0.00301
  and −0.00058 (no observed-effect power);
- failures and imputations per arm and cause;
- the sensitivities;
- both R15 browser looks side by side, and the simulator CONF.

## 7. Completion commits (each before the data it governs)

1. **The freeze commit of this file** and the DECISIONS "R18 FREEZE" entry (header = commit time), before any draw.
2. **claude/r18-kit.**
   - Contents: five-arm runner, converter (refuses without npz_sha256), report, verdict script with the §2 bar,
     sensitivities, identity checks.
   - Synthetic end-to-end test and a burned-window smoke.
   - Independent checker sign-off.
3. **draw18.py and conf_r18.py** (runner + scorer for N = 4,000) committed, with the checker's sign-off on draw18.
4. **FROZEN, then the draw.** pipeline/r14/w3/r18/FROZEN is written by the coordinator only after 1–3. Then:
   - the single draw;
   - a data-only commit of draw18.json + draw18_windows.npz + sha256 onto the kit branch (the checker confirms the
     diff is data-only);
   - the disjointness re-check.
5. **Launch line in DECISIONS** before the first R18 session: kit commit, sha256 of both draw files, slice count N
   and the slice→worker map.

## 8. Then

The final report and the paper (Ukrainian first) report, whatever R18 shows:
- R15's simulator CONF (pass);
- browser look 1 (fail, 9/10);
- R18 (both runs);
- R16 and R17 as negative attempts to close the stall gap.
