# R19 pre-registration: blind, powered test of the frozen arm R19n against four comparators, with R15 as a descriptive slot

Status: **DRAFT v4, not frozen; v3 was reviewed (NOT READY, `claude/r19-review` a733bec1) and v4 applies DECISIONS 2026-11-08 14:20 (B1, M1-M8, minors); a re-review follows.** v0 = 4cdeaf7c, v2 = 6b6f194b; v3 adds the analysis/verdict and simulator code (§7.4) and the completed schema reads. **v4 (review fixes, summary in §13):** sealed-name lists removed from the kit and a kit-level check (B1); pinned in-tree draw inputs and a month-disjointness assert replace the old exclusion set (M3); six model/pool files committed (M1); launch-line shas mandatory (M2); NI inputs must be complete (M4); unseal control on origin (M5); stopping rule (M6); simulator preflight inputs committed and a one-day dry run (M7, FRESH_DATA §8); real-report test (M8). v2 applies the coordinator decisions of DECISIONS 2026-11-08 13:50 (N = 6,000 in both runs; R15 slot simulator-only; NI cells binding in both runs; 2025-26 pool accepted; schema read allowed; Q5/Q6 as drafted). Written 2026-11-08 (DECISIONS 13:30 "Next: confirmatory phase", step 1). Registration = the FREEZE commit (to be recorded in a DECISIONS "R19 FREEZE" entry; nothing in this draft has standing before it).
Modelled on `pipeline/r18/R18_PREREG.md` v5. Where this file says "as R18", the R18 text applies word for word with the substitutions R18→R19, R15→R19n, seed 18→19, `draw18`→`draw19`.
Nothing here is informed by any R19 outcome: no R19 window has been drawn, downloaded or played. It IS informed by R18 outcomes and by 13 development iterations run on R18's windows (§9, mandatory reading).
Items listed in §12 are open: placeholders filled at freeze, or remaining questions.

## 0. What this look is

- **Owner chain.** DECISIONS 2026-11-08 09:20 (0.5 VMAF dev tolerance), 10:40 (confirmatory bar), 10:55 (clarification; the bar replaces the R18 80-cell rule), 12:30 (R19n), 13:30 (R19n selected; the steps this file starts).
- **What R19 is.** A new pre-registered confirmatory look of a NEW frozen arm, R19n, a minimal-lever descendant of R15, on fresh never-read Puffer data (`FRESH_DATA.md`: 21 months of 2025-26 as the pool), in the real browser and in the simulator, N = 6,000 windows each.
  It is not a re-test of R15. R15's two looks (look 1 FAILED, N=297, 9/10, Thr rebuffer z 0.33; R18 FAILED on the gate, startup) stand as reported and are not re-opened.
- **Why a new arm instead of R15 again.** R18 failed R15 on 40-70 ms of pooled startup time against ThroughputRule and BOLA. R19n was developed on R18's windows (now dev data) to be at least R15 on the primaries and not worse on the key secondaries; the confirmatory bar is the owner's 10:40 bar.
- **Sealed data stays sealed.** Not read, merged or scored: reserve_fresh, holdout500/holdout14b, stageB500/stageB14, windows4_test, and every stagedata / results/stage / runs/stage path. **v4 (B1):** the W3 merge had carried three of these lists (`reserve_fresh.json`, `holdout14b.json`, `stageB14.json`) into the kit tree; they were removed with `git rm` without being opened, together with three R14 round-1 files whose paths match the substrings (`round1/results/STAGE1_TABLE.md`, `round1/runs/stage1.log`, `stage2.log`; never opened; R14 round-1 logs, not R15/R16 stage data). `realdash14/r19_sealed_check.py` (a NEW file; `sealed_guard.py` stays byte-identical to R18) refuses to start `r19_run.sh` and `r19_verdict.py` if any path in the tree carries those names, and is pinned in FREEZE_MANIFEST.json. No draw or verdict code reads any of them. The R18 draw windows are development data (DECISIONS 2026-11-08 first entry), not sealed.

## 1. Frozen arm, comparators, slots

**Tested arm: slot `ml` = R19n.**
- Variant of the frozen R15 config `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch` (R15 tree_sha256 b92fedba…, unchanged, `R15_UNCHANGED.json`).
- R19n tree_sha256 = `4c6f982ecdcc8a99330939899b80acb277128995a89a6f8f9666ae1e4b026a93` (4c6f982e). Package: `pipeline/r19/freeze/r19n/` on claude/r19-sim (tip e4379287): `PACKAGE.json`, `variant_config.json`, `IDENTITY_r19n.json`, `R15_UNCHANGED.json`.
  Overlay `configs/startcapk2/r19n.json` sha256 f1eed437…; family module `startup_capacity_k2.py` sha256 457a3d70….
- Levers (no free parameter left): ramp scenario weights (0.2, 0.3, 0.5) for decisions 2 ≤ k ≤ 8; first-step switch cost multiplier 0 on the start rung; both active only while the session is still on the start rung and the trigger fires.
  Trigger, evaluated at k=2 on the warm segment-1 download: segment-1 goodput > 1.5 × top-rung mean bitrate, OR forecaster capacity after two downloads > 3 × top rung with segment-1 goodput ≥ 6000 kbps. Abandonment stays "never" (R15). No fix A, no fix B.
- Served through the same dash.js custom rule and decision service as R15 in R18 (decider14 → `fcabr.variants.named.build_named`). `RD14_ML=fcabr`, `RD14_FCABR_CONFIG=r19n`.
- Frozen at the freeze commit by byte-copy of the package into the kit with sha256 checks (§7); any later change = a different arm = void.

**Comparators (unchanged builds, as R18):** dash.js ThroughputRule (Thr), dash.js BOLA, RobustMPC, Fugu. Fugu, BOLA, RobustMPC builds are those the R18 kit hashes.

**Additional DESCRIPTIVE slot `ml_r15` = frozen R15, SIMULATOR RUN ONLY** (DECISIONS 13:50, Q3: dropped from the browser to save cost; kept in the simulator per the rule to compare with R15 in every simulation).
- Identity: config `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`, tree_sha256 b92fedba…, frozen_verified True (simulator identity table; the browser identity table has the single slot `ml`).
- **Role.** Descriptive only. It enters no test, no Holm family, no bar and no imputation. It gives the paired R19n − R15 comparison on the same fresh windows (every metric, pooled / slow / normal, recording-clustered paired bootstrap, B 10000, seed 19050).
- **Cost (simulator only).** One more cheap ML arm: ≈0.4-0.9 CPU-h per 1,000 windows, i.e. ≈2.4-5.4 CPU-h at N = 6,000, on 4+ shards. No browser cost.
- **Consequence of dropping it from the browser.** There is no browser R19n − R15 on the fresh windows; R15's R18 browser numbers (different windows and era) are the only browser reference, shown side by side, never pooled or paired.

## 2. Hypotheses (as R18 §1; the R18 estimator unchanged)

The 10 primaries are the one-sided superiority tests of DECISIONS 2026-11-05 14:10Z, estimator analysis14 at sha 19fbb188 (recording-clustered paired bootstrap), with R19n in place of R15:

| Comparator | Yin QoE | Rebuffer ratio | Mean VMAF |
|---|---|---|---|
| dash.js ThroughputRule (Thr) | P1 | P2 | P3 |
| dash.js BOLA | P4 | — (descriptive) | P5 |
| RobustMPC | P6 | P7 | P8 |
| Fugu | P9 | P10 | — (descriptive) |

Excluded cells (BOLA rebuffer, Fugu VMAF) are reported descriptively. The 80 analysis14 secondary cells are reported in full, unchanged, outside the bar.

## 3. Bar (DECISIONS 2026-11-08 10:40 and 10:55, exactly)

The bar is applied to the browser run and to the simulator run separately. R19n QUALIFIES iff BOTH runs meet their bar.

**3.1 Primaries (10 one-sided superiority cells, Holm over 10, as R18).**
- Browser: all 10 Holm-rejected AND analysis14 `z ≥ 2.81` on every one (z = advantage / bootstrap SD, the per-test `z` field).
- Simulator: all 10 Holm-rejected AND `z ≥ 4` on every one.

**3.2 Key secondaries: non-inferiority, 12 cells, pooled.**
- Cells: for each of the 4 comparators, 3 metrics: `startup_time_s` (R19n at most 0.25 s worse), `stall_count` (at most 0.05 per session worse), `vmaf_p5` (at most 1.0 VMAF worse).
- Test: one-sided 95%: the lower bound of the recording-clustered bootstrap distribution of the R19n advantage must exceed −margin; the decision uses Holm over the 12 cells at 0.05 (`score_r19.ni_bar`: p = (1 + #{bootstrap mean + margin ≤ 0}) / (B + 1)). Margins as written; pooled over strata; both strata reported descriptively.
- **The Holm-adjusted p is the binding NI decision** (the stricter reading of DECISIONS 10:40 "one-sided 95%, Holm over the 12"). The unadjusted one-sided 95% lower-bound flags (`noninferior_95`, `all_noninferior_95`) are computed and printed as **informational only** and are never cited as meeting the bar. Confirmed by the owner (DECISIONS 2026-11-08 17:50, ruling 5).
- **Complete inputs (M4).** `ni_bar` raises (the verdict / the scorer REFUSES) unless every one of the 12 cells' two vectors is finite on every window of the NI window set (n_valid == number of windows). A missing metric can no longer pass as an all-zero bootstrap.
- Binding in BOTH runs (DECISIONS 13:50, Q4), each run with its own Holm over 12.

**3.3 Everything else** (the other 76 secondary cells incl. startup tails, delivered bitrate, vmaf_p5 etc. beyond the 12, total_bytes, ssim, the two excluded cells): reported in full with wins and losses, **no pass/fail role**. `gate_holds` and `secondary_ok` of analysis14 are still computed and printed as informational output; per DECISIONS 10:55 the NI bar replaces the zero-margin 80-cell rule, it does not sit on top.

**Bootstrap.** analysis14 sha 19fbb188 (unmodified), B = 10,000, **bootstrap seed 19050** (new; chosen now, not tuned; R18 used 14050). The seed enters the verdict script's command line, pinned by sha in the launch line.

**Error-rate reasoning.** The primaries form an intersection-union test: under any one null primary, P(pass) ≤ one cell's level, one-sided p ≈ 0.0025 (z ≥ 2.81) in the browser. The NI family has familywise level 0.05 against a violation of any margin. R19n is a new arm, so this is its first look; as a descendant of R15 the cumulative browser-look count of the family is three (look 1 at z ≥ 2.5, R18 at 2.81, R19 at 2.81), a union bound of ≈ 0.0062 + 0.0025 + 0.0025 ≈ 0.011 per null primary (disclosed, conservative).

**Claim wording (fixed now, applied whatever R19 shows).**
- **Pass:** "R19n, a controller derived from R15 after R15 failed two registered looks (browser look 1; R18 on the startup gate), qualifies on the R19 bar: all 10 registered primaries (browser z ≥ 2.81, simulator z ≥ 4) and non-inferiority within the registered margins on startup time, stall count and VMAF 5th percentile against all four comparators, on fresh 2025-26 data. The arm was designed on R18's windows after R18 and 13 iterations (disclosed)."
- **Failure:** "R19n does not qualify (R19: <list of failed primaries / NI cells / run>)". All per-cell results of both runs go in descriptive tables. No superiority wording outside the 10 primaries; non-inferiority is stated as non-inferiority, never as a win.
- **Never claimed:** VMAF vs Fugu superiority, stalls vs BOLA superiority, any startup superiority.

## 4. Data (never-read; one algorithm = draw19.py as committed before FROZEN)

Evidence and discussion: `pipeline/r19/FRESH_DATA.md` (incl. the schema read of §6 there).

**Pool.** The 21 complete Puffer months 2025-01 … 2026-10 excluding 2025-12 (header-only days 2025-12-26..30). Month-disjoint from every used month, from the R18 months and from R19's development windows (R18's). Availability is pinned by `LISTING19.json` (every day of every pool month, `video_sent` and `video_acked`, > 1 MB; 1,276 objects; sha256 recorded at freeze).

**Algorithm (`pipeline/r14/w3/r19/draw19.py` = draw18.py + the changes of §7.3), seed 19:**
1. **Month sample and order.** `order = random.Random(19).sample(sorted(POOL), 12)`; months 1-10 are the draw months, 11-12 are reserves. Written to DRAW19.json BEFORE any download. A reserve replaces a draw month (same position, next reserve in order) only if that month's first week has a hard stream failure (a day with no chunks) before any window of that month is selected; each substitution is logged. No other substitution. Reserves exhausted = the draw exits (DRAW19.json remains).
2.-6. **As R18 §3 steps 2-6, with 300 + 300 per month:** each drawn month's first week (days 01-07), PREREG4/puffer6 trace rule in puffer6 hash order, first KEEP_M = 20,000 windows kept, every window classified by `draw14.is_slow` (sha256 426a8a1d per HASHES14); eligibility = recording not among the recordings of the R18 draw; several windows per recording allowed; per month the first 300 eligible slow and first 300 eligible normal windows in hash order (cross-checked against `draw14.enrich_select`, n = 600); shortfall pass 1 (next slow windows of the other months' first weeks, seeded order) and pass 2 (days 08-end of drawn months, sets `r19_YYYY-MMx`); still short = exit, reported, no smaller look. Analysis order = sort by (month position, extension flag, hash position), then `random.Random("19:enrich").shuffle`; list id = position 0..5999; seed = i % 5.
7. **Outputs:** `draw19.json` (with `npz_sha256`, `n`), `draw19_windows.npz`, `draw19_windows.sha256`, `DRAW19.json` (order incl. reserves, `draw_months`, substitutions, per-month counts, shortfall log, listing sha256, exclusion sources, shas, `natural_slow_share` = slow fraction of the first 20,000 windows of each drawn month's first week, summed).
- **One draw only. Restart rule (as R18):** DRAW19.json is written before any download. If the process dies before draw19.json exists, the same command is re-run; it must reproduce the identical 12-month order (asserted) and reuses DRAW19.json (a restart, not a second draw; `restarts` log appended). Once draw19.json exists no re-run is possible. `--go` also refuses unless the live bucket listing equals the pinned LISTING19.json.
  A data defect found during the draw is handled only by the reserve rule; if it exhausts the reserves the draw exits and the look is void unless the owner pre-authorises a documented re-plan before any further download.

**Size.** N = 6,000 windows = 3,000 slow + 3,000 normal (300 + 300 per month), browser and simulator on the same windows (DECISIONS 13:50). Not chosen from any R19 data. Power in §8.

**Population (disclosed).** Same 50/50 slow/normal mix and slow rule as R18 and earlier looks, but a different population again: 10 of 21 months of 2025-26 equally weighted, an era after all training, dev and earlier test data (≤ 2024-12). Results are not directly comparable with R18's.

**Disjointness (v4: B1/M3).** By MONTH: every pool month is 2025-01..2026-10 and every month ever used (training, dev, SEL, CONF, sealed, R18) is ≤ 2024-12; `draw19.py` asserts `min(POOL) > "2024-12"`, POOL ∩ (USED_MONTHS ∪ R18 months ∪ 2023-09) = ∅, and that no month of `EXCLUDED_MONTHS.json` (the M7 dry-run month, below) is in the seed-19 order. The ONLY recording exclusion is the recordings of the R18 draw, taken from a sha-pinned copy of `draw18.json` committed to the kit (`pipeline/r14/w3/r18/draw/draw18.json`, sha256 3539befe…8ac7d). The old exclusion set (R18's 13,817-recording rebuild and the R17 Step 0 list, which read `windows*.npz` incl. `windows4_test`, the sealed-named W3 lists and the `claude/r14-w1` branch) is DROPPED: it was redundant with month-level disjointness and the draw no longer reads any sealed or protected source. `--also` is removed. **No input outside the kit tree:** `puffer.py`, `puffer4.py`, `draw14.py` (= HASHES14 `426a8a1d…`) and `draw18.json` are in the kit tree and sha256-pinned in `draw19.PINS`, checked at `--check` and before `--go` writes anything; nothing is read from `R15_MAIN`, from `origin/main` or from another branch at draw time. The freeze entry records the pins.

**Dry run of the stream code (M7; FRESH_DATA §8).** Before the freeze, `stream()` / `session_windows4` were run on ONE day (2025-08-10) of 2025-08, a pool month chosen to lie OUTSIDE the seed-19 sample of 12 (a pure function of the seed; the sample was not printed). Counts only: 42,943 windows, 240-sample traces, 0 non-finite or non-positive values. **Disclosure:** the dry-run month was chosen AFTER computing the seed-19 order, to pick a month outside it; only membership (which months are inside) was used, the order and positions were not printed or kept. 2025-08 is recorded as a USED month in `EXCLUDED_MONTHS.json`; the sample is still taken over the registered 21-month pool, so the draw months are unchanged.

## 5. Browser run (blind, interleaved, 5 arms on every window)

As R18 §4, with these substitutions: arms = R19n (`ml`), Thr, BOLA, RobustMPC, Fugu = 5 × 6,000 = **30,000 sessions** (R18: 20,000). Order per window = permutation of the sorted slot names, seeded by sha256("19:" + str(list_id)) (`play14 --order-hash-prefix 19: --id-offset 0`); 4 lanes; slices `list_id % N == K`. No R15 slot in the browser.
- **Time and workers** (R18 hand-off: ≈40 s per session per worker at 4 lanes; ≈121-126 s per session wall, 4 lanes; R18 ran 40 slices × 500 sessions = 5.6 h of play per worker, or 2.5 h on 90 workers):

  | workers | slices × windows | sessions per worker | play time per worker |
  |---|---|---|---|
  | 40 | 40 × 150 | 750 | 8.3 h |
  | 60 | 60 × 100 | 500 | 5.6 h (R18's per-worker load) |
  | 75 | 75 × 80 | 400 | 4.4 h |
  | 90 | 90 × 66.7 → 90 slices of 66-67 | 333 | 3.7 h |

  Plus ≈0.7 h setup, and an expected re-play fraction like R18's (348 of 4,000 windows = 8.7% re-played on r18H; at 6,000 windows ≈ 520 windows ≈ 2,600 sessions ≈ +0.4 h on 90 workers). The tool cap of 2 h per background job (R18) means jobs resume from pushed rows; plan for ≥ 60 workers.
- **Kit:** claude/r19-kit = claude/r18-kit 68a550b0 + the changes of §7.2. Harness behaviour unchanged (same page, service, dash.js 4.7.4, Chrome for Testing 141.0.7390.37, media, mahimahi f1346c38); environment values single-valued (G12), rows blind (`RD14_BLIND=1`) with `row_sha256`, `sealed_guard` first.
- **Failure classes: as R18 §4 verbatim:** HARNESS (≤ 3 attempts; persist = complete case; >2% reported), ARM (never re-played), UNCLASSIFIED (report refuses), IDENTITY_FAIL (the ML slot refused by the frozen-manifest check, or a row's (config, tree_sha256, frozen_verified) ≠ the slot's identity: voids the worker's slice, re-played), never-played windows (re-played whole, one source per (window, arm), branch r19H-<slice>), first-rung mismatches of `ml` > 2% of windows refuse the verdict.
- **Stopping rule (M6; registered now).** N is fixed: 6,000 windows × 5 arms. **No partial or reduced-N analysis exists.** Never-played sessions are re-played whole as above (outcome-blind) and run time may be extended, but N is not changed after progress is seen. If, after the re-plays, fewer than 6,000 windows × 5 arms are accounted for (every pair a row or a classified final failure), the verdict code refuses and **the browser bar is NOT met** (the look is void for the browser; a simulator-only result does not qualify R19n). If, after the re-plays, HARNESS_PERSIST affects more than 2% of the 6,000 windows, the browser bar is likewise **NOT met**: `r19_verdict.py` prints the notice and forces `browser_bar_pass = false` in the binding result (the unforced value is kept in the file for the record).
- **Launch line (M2).** `R19_DRAW19_JSON_SHA256` and `R19_DRAW19_NPZ_SHA256` are MANDATORY in `r19_run.sh` (only the test-only synthetic mode may omit them); `r19_verdict.py` takes `--launch-shas FILE` (`{"draw19.json": sha, "draw19_windows.npz": sha}`, required) and refuses on any mismatch with the draw-file shas in the report provenance.
- **Player settings (not identical across arms; disclosed).** As in R18, the ML slot sets dash.js `fastSwitchEnabled` per decision and adds a 1-second custom abandon rule (`arms.js`); the comparators run dash.js defaults. This is inherited byte-identically from R18's harness; "identical player settings" is NOT claimed. The fastSwitch-off replicate is omitted (§9 item 11).
- **Imputation, before analysis14.** A failed `ml` (R19n) session gets that window's worst value across the arms that played it; a failed comparator session gets the best value (both work against R19n).
- **Sensitivities (reported, never binding):** symmetric worst-arm imputation; the look-1 Fugu rule; complete case; P2 on all windows where R19n and Thr are both complete; the same three for the 12 NI cells.
- **Workers:** fresh containers cloned from the r19-kit, setup + sealed_guard passing; no container that ever held R15 or R19 stage data plays R19.
- **Descriptive extras (registered):** per-stratum and per-month tables (month from draw19.json by list id), the natural-mix column, the NI cells by stratum, trigger firing rate (k=2) replayed from the recorded calls (expected ≈ 46% simulator-wide, 12/40 in the smoke; no bar), R15's R18 browser numbers side by side, and achieved power at the pre-named effects of §8.

## 6. Simulator CONF on the same draw

R15's registered CONF procedure as parameterised for R18 (`conf_r18.py`, evaluator `none_j0`), parameterised again as `conf_r19.py`: `run_screen2` with fidelity none, one run, imod seeds (seed = i % 5); plan-k 76; R15-0 fc-dir / rq-map; BOLA `--bola-fix`; Fugu mode-c.
- Sim `ml` = R19n via the fcabr runner (`run_fcabr_fid.py`, empty "none" profile, config `r19n`); sim `ml_r15` (descriptive, §1) = frozen R15 via the same runner. Comparators are run on the R19 windows (the R18 rows are not reusable). Preflight (`conf_r19.py preflight`): (1) frozen R15 through fcabr on 8 SEL windows equals the committed SEL rows (as R18); (2) R15 and R19n re-run on the first 20 windows of the R18 draw equal the committed dev rows, bit-identical, as REPRO20 did.
- Scoring: `score_gate14 --expect-n 6000 --b 10000 --seed 19050`, analysis14 asserted at 19fbb188, then the §3.2 NI cells (`pipeline/r19/r19_bar.py` `ni_bar`, a port of claude/r19-sim `score_r19.ni_bar`, sha pinned), B 10,000, seed 19050. Bar = `r19_bar.run_bar('simulator', …)` = §3 simulator column. The binding gate call is the five-arm set (R19n + 4 comparators); `ml_r15` is scored in a separate descriptive call whose `sim_bar_pass` is labelled DESCRIPTIVE and decides nothing. Code: `pipeline/r14/w3/r19/conf_r19.py` (runner, lists, preflight, count) and `score_r19_sim.py` (sealed scorer; refuses without `--unblocked` and a DECISIONS header "R19 verdict unblocked"); the paired R19n − R15 table covers every analysis14 metric (pooled / slow / normal).
- The final profile (members 0+2) is descriptive and may be omitted for compute, with the omission reported (as R18).
- Simulator incomplete or refused = the simulator bar is NOT met.

## 7. Completion commits (each before the data it governs)

1. **Freeze commit of this file** + DECISIONS "R19 FREEZE" entry (header = commit time), after an independent review, before any draw. Records: the R19n package shas, the kit commit, draw19.py commit, the exact draw command, `--check` and `--check-listing` output with LISTING19.json sha256.
2. **claude/r19-kit** = r18-kit 68a550b0 +
   - a five-arm tier (`ml` = r19n only) and `IDENTITY_R19.json` (the `ml` slot of `freeze/r19n/IDENTITY_r19n.json`; the simulator identity table keeps both slots; shas pinned), `r18_identity.py --check-frozen` run for both;
   - `r19_report.py` (the R18 report format at N = 6,000, five arms; written with the kit) and `realdash14/r19_verdict.py` (written, §7.4): the §3 bar (primaries, 12-cell NI via the pinned `pipeline/r19/r19_bar.py`), the five-arm binding gate call, sensitivities, seed 19050, N = 6,000;
   - the once-only unseal marker and refusal list of R18 §6, unchanged;
   - synthetic end-to-end test and burned-window smoke (R18-draw windows, not R19 windows); independent checker sign-off.
3. **draw19.py** (claude/r19-draw), `conf_r19.py`, `score_r19_sim.py`, simulator preflight; checker sign-off. Written and tested synthetically on claude/r19-prereg (§7.3, §7.4).
4. **FROZEN, then the draw,** a data-only commit of the draw files onto the kit branch, the disjointness re-check, byte-identical copy of the draw directory into the kit tier with sha256 check.
5. **Launch line in DECISIONS** before the first session: kit commit; sha256 of IDENTITY_R19.json and the four draw files; slice count N and the slice→worker map; report and verdict command lines pinned by sha; simulator shard count and conf_r19 commit; recompute tolerance.

### 7.3 draw19.py (implemented; `pipeline/r14/w3/r19/draw19.py` + `test_draw19.py`, parameterised copy of pipeline/r14/w3/r18/draw18.py; draw18.py is not modified)

Placed at `pipeline/r14/w3/r19/` so that the relative layout of draw18.py (W3 lists, `r18/draw/draw18.json`, repo root for git) holds when the file is merged into the W3 tree at freeze. No draw was run; `--go` cannot run here (no FROZEN, no w3 lists).
1. Constants: `SEED = 19`; `POOL` (the 21 months, computed from a literal rule: 2025-01..2026-10 minus 2025-12); `R18_MONTHS`; `USED_MONTHS` += R18 months + 2023-09; `N_MONTHS = 10`, `N_RESERVE = 2`; `PER_SLOW = PER_NORMAL = 300`; `N_TOTAL = 6000`; `KEEP_M = 20000`; stream temp `_stream19`; files `DRAW19.json`, `draw19.json`, `draw19_windows.npz/.sha256`; set names `r19_YYYY-MM` / `…x`; guard file `r19/FROZEN`; draw14 module name `draw14_r19`.
2. Month selection: `month_order() = random.Random(SEED).sample(sorted(POOL), 12)`; draw months = first 10, reserves = last 2. The restart check compares the full 12-month `order`. Shortfall passes and the sort key use the (possibly substituted) draw-month list.
3. Reserve rule: `stream()` raises `NoChunks` (was `SystemExit`) on a day with no chunks; `main` catches it only for a first week, before anything is selected from that month, substitutes the next reserve in place, logs `{"substituted", "by", "reason"}` in `rec["substitutions"]`, and exits (DRAW19.json remains, no draw19.json) if no reserve is left. A `NoChunks` in a pass-2 extension is a hard exit.
4. Exclusion (v4): `exclude_recordings` requires the pinned `r18/draw/draw18.json` and returns only its recordings (`r18:draw18.json`); R18's other sources, `index_lists_check` (d1) and `--also` are REMOVED (B1/M3); `PINS` (sha256 of `puffer.py`, `puffer4.py`, `draw14.py`, `draw18.json`) is checked by `pins_check()`; `excluded_months()` reads `EXCLUDED_MONTHS.json`. `pool_asserts()`: 21 distinct months, `min(POOL) > "2024-12"`, POOL ∩ USED_MONTHS = ∅.
5. **Guards:** `--go` is required AND `r19/FROZEN` must exist (written only by the coordinator) AND a pinned `LISTING19.json` must exist AND the live listing must equal it, else it refuses before writing anything (v4: `OUT.mkdir` and the `draw14` import no longer write anything before the guards pass); it refuses once `draw19.json` exists.
6. **`--check-listing`** (no FROZEN needed): reads only the bucket LISTING (storage JSON API `…/b/puffer-data-release/o?prefix=YYYY-MM-&fields=nextPageToken,items(name,size,updated)`; the URL builder asserts no `alt=media`), asserts every day of every pool month has `video_sent` and `video_acked` with size > 1,000,000 bytes, and writes `LISTING19.json` (sorted keys; name → size, updated) printing its sha256; if the file exists it compares and exits non-zero on any difference, never overwriting. Run on the real bucket 2026-11-08: 1,276 objects, sha256 928c698c…e292fa, repeat run MATCH (the committed `LISTING19.json`). CA bundle from `R19_CA_BUNDLE` / `SSL_CERT_FILE`.
7. Unchanged from draw18.py: `is_slow_fn` (now the kit-tree draw14, sha-pinned), `days_of`, the streaming and window rule, the `enrich_select` cross-check, the N and stratum asserts, the disjointness assert, `natural_slow_share`, output formats.
8. `test_draw19.py` (synthetic, scratch dirs, real sha-checked draw14; prints `TEST_DRAW19_OK`; ≈13 s): pool constants and 12-month order; guards (no `--go`, no FROZEN, no pinned listing, a changed live listing — nothing written); R18 draw absent refuses; a changed pin refuses; `--also` refuses; an excluded month inside the order refuses; the source names no sealed list and no `R15_MAIN`/git read; n = 6,000 / 3,000 slow and `npz_sha256`; shortfall pass 1; shortfall pass 2 (extension sets `…x`); crash-restart byte-identical to an uninterrupted run, tampered order refuses, re-run after draw19.json refuses; reserve rule (1 and 2 failures substitute in order, 3 exit); listing (no `alt=media`, header-only day refused, WRITTEN / MATCH / DIFFER, never overwrites, `--check-listing` never calls `stream`).

### 7.4 Analysis, verdict and simulator code (implemented on claude/r19-prereg; synthetic tests only; the browser kit runner and report are claude/r19-kit)

| file | what | test |
|---|---|---|
| `pipeline/r19/r19_bar.py` | the ONE bar module: `ZBAR` (browser 2.81, simulator 4.0), `ni_bar` (12 cells, margins 0.25 s / 0.05 / 1.0, one-sided 95% lower bound, Holm 12, p = (1 + #{bootstrap mean + margin ≤ 0}) / (B + 1)), `primaries_ok`, `run_bar` (primaries AND NI), `ni_power` | `test_r19_verdict.py` |
| `realdash14/r19_verdict.py` | browser verdict, port of r18_verdict.py: one five-arm `FG.gate` call (analysis14 19fbb188, B 10,000, seed 19050, frozen_n 6,000) + `ni_bar` on the windows where all five arms have a value; bar = `run_bar('browser', …)`; R18 imputation (ML ARM failure → worst, comparator → best, HARNESS_PERSIST → complete case), refusals, sensitivities and the once-only unseal marker (`UNSEAL_ONCE_MARKER.json` in the out dir AND `~/.r19_unsealed`, env `R19_HOME_MARKER`, recorded in the output like `dup_policy`; v4: `--launch-shas`, the unblock-line / output-exists / pushed-marker control of `pipeline/r19/r19_unseal.py` (§10), the HARNESS_PERSIST rule of §5; second unseal exits 3); output `r19_verdict.json`; refuses an identity table with `ml_r15` | `realdash14/tests/test_r19_verdict.py` (pytest, 8 tests) |
| `pipeline/r14/w3/r19/conf_r19.py` | simulator runner (lists, preflight incl. dev-row bit-identity, rows, count); slots from `IDENTITY_R19_SIM.json` | `test_score_r19_sim.py` |
| `pipeline/r14/w3/r19/score_r19_sim.py` | sealed simulator scorer; per slot a five-arm `score_gate14` call + `ni_bar` + `run_bar('simulator', …)`; r19n binding, r15 descriptive; paired R19n − R15 on every metric | `test_score_r19_sim.py` (prints `TEST_SCORE_R19_OK`) |
| `pipeline/r19/IDENTITY_R19.json`, `IDENTITY_R19_SIM.json` | browser table (slot `ml` = r19n only) and simulator table (`ml` = r19n, `ml_r15` = frozen R15), from `freeze/r19n/IDENTITY_r19n.json` | loaded by both tests |

- **What the tests show (synthetic rows, B 1,000; no real or R18/R19 data):** z bar per run (2.80 fails and 2.81 passes at the browser bar, 3.0 passes the browser and fails the simulator bar; 9 cells or a missing z fails); NI Holm over exactly 12 cells; an ML arm with startup 0.6 s worse fails all four startup NI cells while the primaries still pass, and `gate_holds` is only informational; no rebuffer advantage fails the primaries; a bad R15 descriptive slot leaves the simulator bar unchanged; `ni_power` reproduces §8's table (0.77 / 0.36 / 0.19 at SE 0.0388; 0.90 at 6,000); imputation directions; every refusal listed in §10; the once-only marker.
- **v4 tests added (kit):** `test_r19_verdict.py`: NaN / missing NI metric refuses (M4), launch-line mismatch and mandatory `--launch-shas` (M2), `r19_run.sh` refuses without the shas, sealed-name check on the kit tree and on scratch trees (B1), HARNESS_PERSIST > 2% forces the bar to fail (M6), unseal guard on scratch git remotes (no DECISIONS line, earlier output, pushed marker, second unseal from a fresh clone, simulator marker) (M5), and **a real `r19_report.main` output (synthetic sessions behind the fake git source) through `check_report` and `run_unseal` (M8)**. `test_draw19.py`: pins, `--also`, excluded-month and no-sealed-source checks. `test_score_r19_sim.py`: missing NI metric refuses.
- **Not tested here:** a real browser session, the real fcabr runs, the preflights against real rows (inputs committed, §7.5), `score_gate14` on real rows. The verdict tests run in an r18-kit checkout (they need `realdash14/`, `pipeline/r14/fcabr`, `pipeline/r14/w4`); `torch` is stubbed when absent (analysis never runs it).
- **Pre-named effects for the report's achieved power (registered now):** P2 (rebuffer ratio vs Thr, browser): R15's R18 advantage 0.00184 and half of it, 0.00092 (Φ(effect/SE − 2.81)); NI cell `stall_count` vs BOLA: true advantages +0.042, +0.020, 0.000, −0.020 (§8 table), with this run's bootstrap SE.

### 7.5 Simulator preflight inputs (v4, M7) and the pinned model files (M1)
- `conf_r19.py preflight` needs: the committed dev rows of R15 on the R18 draw (`cand15/runs/m/conf_r18_none_j0/<R15 config>.s*of4.jsonl`, from `claude/r18-simscore`) and of R19n (`cand15/runs/m/conf_r19_r19n/r19n.s*of4.jsonl`, from `claude/r19-sim`), `cand15/lists/draw18.json` + `draw18_windows.sha256`, `r18/draw/draw18_windows.npz`, the committed R15 SEL rows (`cand15/runs/m/sel_s2d_r150k76`), and the SEL windows `cand15/lists/sel_windows.npz` (sha16 `adbffa00cd9f9e8a`, from `r14-w3-data2`; the default of `R19_SEL_NPZ` is now this committed file). All are development data (R18's windows and the SEL set), committed to the kit and pinned file by file in FREEZE_MANIFEST.json (`sim_preflight_inputs`, `sim_preflight_dev_rows`).
- The six files that `.gitignore` (`*.pt`, `*.npz`) had kept out of the kit (`progF/lc/models/r150/rc8_lc_s0..s4.pt`, `progF/n1p_pool.npz`) are force-added; their sha256 equal the entries of `W3_COPY_MANIFEST.json` (checked against the source commit 633b6d66). `make_freeze_manifest.py` reports a missing file in `missing_or_changed` instead of crashing; `--check` prints MATCH only if nothing is missing.
- Running the preflight from the kit for the first time showed two more files missing from the W3 copy (`cand15/stage0.py`, `sim15/score_main.py`, loaded by path by `fcabr/pipeline/scoring.py`, invisible to the static import closure); both were byte-copied from 633b6d66 and added to `W3_COPY_MANIFEST.json`. The preflight also needs `torch`, `itu-p1203` and `abr_v2/src` + `pipeline/` on the interpreter path (site `.pth`; `-I` ignores `PYTHONPATH`): environment, not kit content.
- The preflight result of the freeze checkout is recorded in the freeze entry (this file does not claim it).

## 8. Size and power

**Size.** N = 6,000 browser + 6,000 simulator windows on the same draw (DECISIONS 13:50; R18: 4,000). 30,000 browser sessions (time in §5).

**Tightest NI cell: `stall_count` vs BOLA, browser.** Inputs (R15 on the R18 browser data, `BROWSER_NI_R15.md`): advantage +0.042, one-sided lower bound −0.0218, margin −0.05, bootstrap SD ≈ 0.039-0.040 at N = 4,000, hence SE ≈ 0.032 at N = 6,000. It is the last cell in the Holm order (all others have p ≈ 1e-4), so it is tested at the full 0.05 (z_crit = 1.645). Power = Φ((a + 0.05)/SE − 1.645):

| true R19n advantage on stall_count vs BOLA, browser | N = 4,000 (R18 size, for reference) | **N = 6,000** |
|---|---|---|
| +0.042 (= R15's) | 0.77 | **0.90** |
| +0.020 | 0.56 | **0.71** |
| 0.000 (parity) | 0.36 | **0.47** |
| −0.020 | 0.19 | **0.24** |
| true advantage for 80% power | ≥ 0.046 | **≥ 0.029** |

(With the Holm-p-implied SD 0.0404 the +0.042 row is 0.74 / 0.87.)
- **Plainly:** if R19n is exactly as stall-safe as R15 against BOLA in the browser, this cell passes with ≈ 90% probability at N = 6,000, so the overall browser bar passes with at most that probability. At parity the cell passes with 47%. If R19n adds stalls (the 40-window smoke showed +0.125 stalls/window, mostly noise in windows with identical decisions; both arms had 0 stalls in the normal windows (DECISIONS 13:30), so the difference sits in the slow windows alone), the bar is more likely failed than passed. A failure of this cell would reflect the margin (0.05) being close to R15's measured headroom (0.028), not necessarily a worse controller.
- **Simulator** (R19n dev, 4,000 windows): stall_count vs BOLA advantage +0.127, lower bound +0.078; implied SE ≈ 0.030 at 4,000, ≈ 0.024 at 6,000: power ≈ 1.00 if the dev effect holds, ≈ 0.66 at parity. The dev numbers are optimistic (R19n is the best of 12 full dev evaluations on the same windows).
- **Primaries.** Binding cell P2 (rebuffer ratio vs Thr). R15's R18 browser z was 6.22 at N = 4,000 (bar 2.81); z scales with √N, so ≈ 7.6 at 6,000 if the effect equals R15's: power ≈ 1.00; at half the effect (z ≈ 3.8) ≈ 0.84. Simulator: R19n dev min z 6.96 at 4,000 (bar 4) ≈ 8.5 at 6,000: ≈ 1.00; at half the effect (4.3) ≈ 0.62. On the dev halves of 2,000 simulator min z was 6.44 (A) and 3.69 (B): half B is below 4, which scales to ≈ 6.4 at 6,000.

## 9. Disclosure: full design history (reported in every write-up, whatever R19 shows)

1. **Look 1 (R15, reserve_fresh):** N = 297, 9/10 primaries, ThroughputRule rebuffer ratio z 0.33: FAILED. Stands.
2. **R18 (R15's second look, owner-reversed default of no re-look):** 4,000 browser + 4,000 simulator windows, seed 18, 10 never-read 2022-24 months, bar z ≥ 2.81 / 4 and gate_holds. All 10 primaries won in both runs (browser min z 6.22; simulator min z 7.13); gate_holds FALSE on pooled startup time vs ThroughputRule and BOLA (browser R15 slower by 0.070 / 0.072 s; simulator by 0.040 s). R15 does not qualify. Recorded as a FAIL under its own bar (`R18_RESULT.md`). The independent recompute agreed.
3. **R19 development (DECISIONS 2026-11-08), all on R18's 4,000 windows, which became development data:** **13 iterations run (a–i and k–n; j was registered but never run)**, named R19a … R19n, 31 variant configs in the repository (including tuning-grid candidates).
   - a: R15 + fix A (dash.js AbandonRequestsRule on segment 0). Dev FAIL (VMAF −0.120 vs R15, strict).
   - b: a + fix C (throughput history records the refetch only). FAIL (−0.119).
   - c: b + ABANDON_LOAD lock mirror. FAIL (−0.108).
   - d: c + ramp risk weights (candidates 1.5, 2, 3, 4; 1.5 chosen on half A). FAIL strict (−0.098).
   - e: restricted fix A (thresholds 0.5, 1, 2, 4 s; 2 s chosen on half A). FAIL strict (−0.114).
   - f: R15 + ramp 1.5, no fix A. Do-no-harm held; gate failed on the known startup cells.
   - g: f + first-step switch cost waived on the start rung (m ∈ {0, 0.25, 0.5, 0.75}; m = 0 chosen). Same.
   - h: g + fix A + C + mirror. Gate and startup fixed; strict do-no-harm failed (−0.073).
   - i: g + jump limit 4: bit-identical to g (inert). j: registered, never run.
   - k: capacity-read trigger (x ∈ {1, 1.5, 2, 3}): no candidate passed the half-A rule; half B / full not run.
   - m: k + regime guard (x = 3 chosen on half A). l: m + fix A/C/mirror. Full dev PASS but half B z 3.61.
   - n: the m levers with the trigger moved to k = 2 (§1).
   Of these, 12 (a, b, c, d, e, f, g, h, i, l, m, n) had a full 4,000-window dev check; the tuning grids were chosen on half A (even list ids) and confirmed on half B (odd ids). The dev check is NOT evidence. R19n is the best of 12 on the same windows: its dev numbers carry selection bias, and R19 is the only evidence.
4. **Post-hoc 0.5 VMAF tolerance (owner, 09:20).** Set after seeing R19a-h dev results (all fix-A variants had failed the zero-margin do-no-harm vs R15 by 0.05-0.12 VMAF). It applies to the dev-stage do-no-harm screen only; it has no role in the R19 bar. All earlier variants were re-scored under it and reported; the strict results are kept.
5. **Bar change motivated by R18 (owner, 10:40, 10:55).** R18 failed on 40-70 ms of startup under a zero-margin rule over 80 secondaries. The R19 bar keeps R18's primaries unchanged, replaces the 80-cell rule with 12 non-inferiority cells with practical margins (0.25 s, 0.05 stalls, 1.0 VMAF), and gives all other secondaries no pass/fail role. The margins were chosen after R18's gaps were known and the NI scores of R15 and the variants were computed on dev; the 10:55 clarification that the NI bar replaces (not supplements) gate_holds was written after the NI scores were seen. R18 remains a FAIL under its own bar.
6. **Dev-readiness rule and variant selection.** Rule fixed 10:55: all 10 primaries Holm-rejected with z ≥ 4 on the full dev 4,000, do-no-harm vs R15 (with the tolerance), and the 12-cell NI bar met. Selection rule of 09:20 (most R19 target conditions, then fewer informational losses, then fewer levers) picked R19f; R19m_c3 was named as an owner-override option. Both were frozen as packages. Fix A was dropped (it cost ≈ 0.05-0.12 VMAF and the vmaf_p5-vs-Fugu NI cell). The vmaf_p5-tail lever was not run.
7. **The trigger transfer problem and its fix (12:30, 13:00, 13:30).** The k=1 ramp trigger of R19f/R19m_c3 (first-download goodput > 1.5 × top rung) fired in ≈ 69% of normal simulator windows but in 1/40 browser windows (0/15 normal), because the simulator runs with `first_dl=False` (no TCP slow start or time to first byte on segment 0) and the browser's first download is cold-connection-limited. Both frozen candidates would therefore have acted almost exactly like R15 in the browser and their simulator gains would not have transferred. R19n evaluates the trigger at k = 2 on a warm download. Browser smoke on the same 40 dev windows: the trigger fired in 12/40 (normal 12/15, slow 0/25), equal to the simulator's 12/40; identity OK; 0 harness errors; in the 28 non-trigger windows decisions were identical to R15. Normal windows: VMAF +0.32, delivered bitrate +167 kbps, 0 stalls in both, startup +0.05 s mean. R19n was chosen after seeing that smoke.
8. **The dev windows are R18's.** R19's development data (4,000 simulator windows; the 40 smoke windows, selected from R18's draw by the simulator R19a rows and a seeded pick) are the same windows on which R15 lost its gate. The R15 R18 browser data (unsealed) was used to score R15 under the NI bar and to learn that `stall_count` vs BOLA is the tightest browser cell (R15 lower bound −0.022 vs −0.05, headroom 0.028), after R18 was unsealed.
9. **R19n dev facts as known at freeze:** simulator full dev: 10/10 primaries, min z 6.96 (half A 6.44, half B 3.69); do-no-harm holds (0 cells, also strict); NI bar met, tightest cell stall_count vs BOLA lower bound +0.078 (margin −0.05), vmaf_p5 vs Fugu −0.38 (margin −1.0); informational 80-cell family: 3 violations (startup vs Thr and BOLA −0.040 s; total_bytes vs BOLA). R19n delivers 31.7 kbps less than Fugu and 0.22 lower vmaf_p5 (sim). These stay reported cells.
10. **Schema reads.** With coordinator permission (DECISIONS 13:50 and its follow-up), header-only range reads (first 1,024 bytes, gzip prefix, decompressed in memory, only the header line printed, no row used or stored) of FOUR objects on 2026-11-08: `video_sent` 2025-03-01 (twice, the first attempt printed unreadable gzip bytes), `video_acked` 2025-03-01, `video_sent` 2026-10-01 and `video_acked` 2026-10-01 (FRESH_DATA.md §7). These are the only object contents read by the R19 preparation.
11. **Further disclosures carried over from R18:** 2-hour tool caps and resumed jobs, duplicated rows resolved by the verified-pair rule, the reduced exclusion set (13,817 vs 28,202 recordings, now immaterial for a 2025-26 pool), sealed blobs in r17-kit history, the fastSwitch-off replicate omitted. New: the draw months are a seeded sample of 21 months, a different Puffer era from all earlier data (FRESH_DATA.md); N = 6,000; the R15 slot is simulator-only.

## 10. Verdict, unseal, recompute

As R18 §6, with: "R18" → "R19", `r18_verdict.py` → `r19_verdict.py`, the DECISIONS line "R19 verdict unblocked", the once-only unseal marker written before scoring (crash rule unchanged: only a rule-free code defect may be fixed, the coordinator removes the marker only with the checker's written agreement; once r19_verdict.json exists there is no second unseal). **v4 (M5), enforced by `pipeline/r19/r19_unseal.py` for BOTH `r19_verdict.py --mode unseal` and `score_r19_sim.py`, before any value is computed:** (1) the DECISIONS header "R19 verdict unblocked" must be on origin/main; (2) no `r19_verdict.json` / `UNSEAL_ONCE_MARKER.json` (resp. `CONF19_SIM.json` / `.md`) may exist in `--out` or anywhere in the repo; (3) origin must not have the branch `claude/r19-unsealed-verdict` (resp. `-sim`); then the marker `pipeline/r19/unseal/<kind>.json` is committed and pushed (never forced) to that branch, and a failed push refuses the unseal. A fresh container and a new `--out` therefore cannot unseal a second time.
- **Blindness.** Nobody reads an outcome value of either run until BOTH are complete and the coordinator writes the unblock line. Progress by row counts and `row_sha256` only.
- **One binding call per run**, the five-arm set (R19n + 4 comparators), seed 19050; sensitivities are separate and non-binding; the simulator R15 descriptive tables are separate calls.
- **Verdict output:** QUALIFIES (browser) = all 10 primaries Holm-rejected with z ≥ 2.81 AND all 12 NI cells Holm-met; QUALIFIES (simulator) = the same with z ≥ 4; **R19n QUALIFIES** = both. Drop / imputation accounting by the script, denominator 6,000; analysis14's `drop_deviation` is not used.
- **Refusals (as R18):** report not OK; `row_sha256` or identity-table mismatch; pending HARNESS failure or a window with no scored arm; a missing session; an unreplayed IDENTITY_FAIL; a non-single-valued environment value; `ml` first-rung mismatches > 2% of windows; UNCLASSIFIED failure. Plus: a mismatch between the draw files' shas and the launch line (`--launch-shas`, implemented and tested); incomplete NI inputs (M4); a sealed or protected name in the tree (`r19_sealed_check.py`); fewer than 6,000 × 5 accounted pairs or HARNESS_PERSIST > 2% (§5: bar NOT met).
- **Independent recompute.** A blind checker recomputes with its own code. Tolerance fixed now: per-window metrics ≤ 1e-6 relative; same-draw bootstrap (seed 19050) ≤ 1e-9, including the 12 NI lower bounds and Holm p; primary z within 0.05 for any other draw; identical reject / NI / qualify booleans. A disagreement beyond tolerance = no verdict until resolved and disclosed.
- **Report (registered, whatever the result):** all 10 primaries with z and 95% CI; the 12 NI cells (advantage, lower bound, margin, headroom, Holm p) pooled and by stratum; the two excluded cells and the 80 secondaries in full; per-stratum and per-month tables; natural-mix column; achieved power at the §8 pre-named effects (no observed-effect power); failures and imputations per arm and cause; sensitivities; R19n − R15 paired on all metrics (simulator only); R19 against R18 side by side (R15's R18 numbers and R19n's R19 numbers, not pooled); trigger firing rates.

## 11. Then

Final report and paper (Ukrainian first) report, whatever R19 shows: R15's simulator CONF (pass), browser look 1 (fail), R18 (fail on startup gate), the full R19 design history of §9, and R19 (both runs).

## 12. Decisions taken and what remains

Decided (DECISIONS 13:50): N = 6,000 in both runs (10 months × 300 + 300); 2025-26 pool accepted; schema header read allowed; R15 slot simulator-only; NI cells binding in both runs; 10-of-21 sample plus 2 reserves; bootstrap seed 19050 and arm-order prefix "19:". Follow-up approval: header reads of `video_acked` and of a 2026 `video_sent`/`video_acked` (done, §9 item 10).

Schema: `video_sent` (2025-03, 2026-10) and `video_acked` (2025-03, 2026-10) have every column `chunks_of_day` reads. Not checked: other days and months, and any row content.

File shas (v4): `pipeline/r19/FREEZE_MANIFEST.json` (regenerated by `make_freeze_manifest.py`, `--check` prints MATCH) is the authoritative list: the sha256 of every registered kit file (harness group, scripts, identity tables, arm code, bar, draw and simulator code, pinned draw inputs, committed preflight inputs and dev rows, tests, this file) plus the 60-slice worker map. This file is listed in it, so its own sha is recorded there, not here. Fixed here: `LISTING19.json` sha256 `928c698cf78f…` (re-run `--check-listing` at freeze: must MATCH); `draw18.json` sha256 `3539befe64f5…`; `draw14.py` `426a8a1df21c…`; `puffer.py` `7325875fc138…`; `puffer4.py` `dae19b7804ce…`.

Placeholders that belong to others or to the freeze moment: freeze commit SHA and time; claude/r19-kit commit (browser runner, `r19_report.py`, `r19_run.sh`); slice count and slice→worker map; R19n package file shas (from `freeze/r19n/PACKAGE.json`); the independent review.
Remaining work: the re-review of v4 and all code; the freeze. (Done in v4: the real-format check of `r19_verdict.py` against `r19_report.py` output, §7.4; the W3-tree files are merged into the kit.)
- FRESH_DATA.md §3 carries v0 numbers (N = 4,000 / 200+200); superseded by §4 of this file (300 + 300, N = 6,000).

## 13. v4: what changed since v3 and why (review `claude/r19-review` a733bec1, DECISIONS 2026-11-08 14:20)

| item | fix | where |
|---|---|---|
| B1 | three sealed-named lists + three round-1 `stage*` files removed unopened; kit-level check; the draw reads no sealed source | §0, §4, `r19_sealed_check.py` |
| M1 | six `.pt` / `.npz` files committed; manifest reports missing files | §7.5, `make_freeze_manifest.py` |
| M2 | launch-line shas mandatory in `r19_run.sh`; `--launch-shas` in the verdict | §5, §10 |
| M3 | draw inputs in the tree and sha-pinned; month-disjointness assert + pinned `draw18.json` replace the exclusion set | §4, §7.3 |
| M4 | `ni_bar` refuses missing / non-finite inputs (verdict and scorer) | §3.2 |
| M5 | unblock line, no-earlier-output, pushed marker for both unseals | §10, `r19_unseal.py` |
| M6 | no reduced-N / partial analysis; HARNESS_PERSIST > 2% = bar not met | §5 |
| M7 | preflight inputs committed; one-day dry run of the stream code on 2025-08 (outside the sample); 2025-08 marked used | §4, §7.5, FRESH_DATA §8 |
| M8 | real `r19_report` output through the verdict in a test; README_R19 corrected | §7.4, `README_R19.md` |
| minor 1-8 | Holm binding / `noninferior_95` informational (§3.2); 13 iterations run, j not run (§9); player-setting asymmetry stated (§5); `row_sha256` counter replaced by `unmatched_logs_ignored` and the dead refusal removed (`r19_report.py`); `OUT.mkdir` after the guards (`draw19.py`); tests to be run in a scratch copy at the freeze (README_R19); §8 smoke sentence reconciled with DECISIONS 13:30; `R19_HOME_MARKER` recorded in the verdict output |

**Deviation from the wording of DECISIONS 14:20 (B1):** "extend sealed_guard" is done as a NEW kit-level check, because `sealed_guard.py` is pinned byte-identical to R18 by `r19_harness_check` (the rule that the browser harness stays identical to R18's); the new file does what the decision asks (refuses these names and the `stage` patterns) and `r19_run.sh` calls it right after `sealed_guard.py`.
**Settled / open:** the Holm-binding reading of §3.2 is CONFIRMED by DECISIONS 2026-11-08 17:50 ruling 5 (the Holm-adjusted decision over the 12 NI cells is binding; the unadjusted lower-bound check is informational). `BROWSER_NI_R15.md` (from `claude/r19-sim`) is now in the kit. The full preflight is re-run by the r19-sim session (it has itu-p1203) and recorded at the freeze.
