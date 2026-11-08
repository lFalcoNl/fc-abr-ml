# R19 pre-registration: blind, powered test of the frozen arm R19n against four comparators, with R15 as a descriptive slot

Status: **DRAFT v0, not frozen, not reviewed.** Written 2026-11-08 (DECISIONS 13:30 "Next: confirmatory phase", step 1). Registration = the FREEZE commit (to be recorded in a DECISIONS "R19 FREEZE" entry; nothing in this draft has standing before it).
Modelled on `pipeline/r18/R18_PREREG.md` v5. Where this file says "as R18", the R18 text applies word for word with the substitutions R18→R19, R15→R19n, seed 18→19, `draw18`→`draw19`.
Nothing here is informed by any R19 outcome: no R19 window has been drawn, downloaded or played. It IS informed by R18 outcomes and by 14 development iterations on R18's windows (§9, mandatory reading).
Items in [brackets] are open: placeholders filled at freeze, or owner questions (§12).

## 0. What this look is

- **Owner chain.** DECISIONS 2026-11-08 09:20 (0.5 VMAF dev tolerance), 10:40 (confirmatory bar), 10:55 (clarification; the bar replaces the R18 80-cell rule), 12:30 (R19n), 13:30 (R19n selected; the steps this file starts).
- **What R19 is.** A new pre-registered confirmatory look of a NEW frozen arm, R19n, a minimal-lever descendant of R15, on fresh never-read Puffer data (`FRESH_DATA.md`: 21 months of 2025-26 as the pool), in the real browser and in the simulator.
  It is not a re-test of R15. R15's two looks (look 1 FAILED, N=297, 9/10, Thr rebuffer z 0.33; R18 FAILED on the gate, startup) stand as reported and are not re-opened.
- **Why a new arm instead of R15 again.** R18 failed R15 on 40-70 ms of pooled startup time against ThroughputRule and BOLA. R19n was developed on R18's windows (now dev data) to be at least R15 on the primaries and not worse on the key secondaries; the confirmatory bar is the owner's 10:40 bar.
- **Sealed data stays sealed.** Not read, merged or scored: reserve_fresh, holdout500/holdout14b, stageB500/stageB14, windows4_test, and every stagedata / results/stage / runs/stage path. The R18 draw windows are development data (DECISIONS 2026-11-08 first entry), not sealed.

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

**Additional DESCRIPTIVE slot `ml_r15` = frozen R15** (IDENTITY: config above, tree_sha256 b92fedba…, frozen_verified True).
- **Role.** Descriptive only. It enters no test, no Holm family, no bar and no imputation (§4). It gives the paired R19n − R15 comparison on the same fresh windows (every metric, pooled / slow / normal, recording-clustered paired bootstrap, B 10000, same seed), and the fresh-data analogue of R18's R15 numbers.
- **Cost.** 6 arms per window: 24,000 browser sessions (N = 4,000) versus 20,000 in R18 (+20%). From the R18 hand-off (≈40 s per session per worker at 4 lanes): ≈3.0 h on 90 workers (R18's 5 arms: 2.5 h) or ≈6.7 h on 40 workers (5 arms: 5.6 h). Simulator: one more cheap ML arm (≈0.4-0.9 CPU-h per 1,000 windows). Arm-order space grows from 120 to 720 permutations; the kit already supports a second ML slot `ml_r15`.
- **Option to drop it.** Remove `ml_r15` from IDENTITY_R19 and from the arm set: 5 arms as R18, −4,000 sessions; nothing binding changes (the bar never reads it). What is lost: the only paired, same-window evidence that R19n's levers do not hurt relative to R15, and an interpretation-free check on whether a bad result is the fresh data or the arm. **Recommendation: keep.** Owner decision Q3.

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
- Applied in BOTH runs (interpretation of 10:40's "vs each of the 4 comparators, pooled", Q4).

**3.3 Everything else** (the other 76 secondary cells incl. startup tails, delivered bitrate, vmaf_p5 etc. beyond the 12, total_bytes, ssim, the two excluded cells): reported in full with wins and losses, **no pass/fail role**. `gate_holds` and `secondary_ok` of analysis14 are still computed and printed as informational output; per DECISIONS 10:55 the NI bar replaces the zero-margin 80-cell rule, it does not sit on top.

**Bootstrap.** analysis14 sha 19fbb188 (unmodified), B = 10,000, **bootstrap seed 19050** (new; chosen now, not tuned; R18 used 14050). The seed enters the verdict script's command line, pinned by sha in the launch line.

**Error-rate reasoning.** The primaries form an intersection-union test: under any one null primary, P(pass) ≤ one cell's level, one-sided p ≈ 0.0025 (z ≥ 2.81) in the browser. The NI family has familywise level 0.05 against a violation of any margin. R19n is a new arm, so this is its first look; as a descendant of R15 the cumulative browser-look count of the family is three (look 1 at z ≥ 2.5, R18 at 2.81, R19 at 2.81), a union bound of ≈ 0.0062 + 0.0025 + 0.0025 ≈ 0.011 per null primary (disclosed, conservative).

**Claim wording (fixed now, applied whatever R19 shows).**
- **Pass:** "R19n, a controller derived from R15 after R15 failed two registered looks (browser look 1; R18 on the startup gate), qualifies on the R19 bar: all 10 registered primaries (browser z ≥ 2.81, simulator z ≥ 4) and non-inferiority within the registered margins on startup time, stall count and VMAF 5th percentile against all four comparators, on fresh 2025-26 data. The arm was designed on R18's windows after R18 and 14 iterations (disclosed)."
- **Failure:** "R19n does not qualify (R19: <list of failed primaries / NI cells / run>)". All per-cell results of both runs go in descriptive tables. No superiority wording outside the 10 primaries; non-inferiority is stated as non-inferiority, never as a win.
- **Never claimed:** VMAF vs Fugu superiority, stalls vs BOLA superiority, any startup superiority.

## 4. Data (never-read; one algorithm = draw19.py as committed before FROZEN)

Evidence and discussion: `pipeline/r19/FRESH_DATA.md`.

**Pool.** The 21 complete Puffer months 2025-01 … 2026-10 excluding 2025-12 (header-only days 2025-12-26..30). Month-disjoint from every used month, from the R18 months and from R19's development windows (R18's).

**Algorithm (draw19.py = draw18.py + the changes of §7.3), seed 19:**
1. **Month sample and order.** `order = random.Random(19).sample(sorted(POOL), 12)`; months 1-10 are the draw months, 11-12 are reserves. Written to DRAW19.json BEFORE any download. The reserves are used only if a draw month's first week has a hard stream failure (a day with no chunks) before any window of that month is selected; then the next reserve replaces it (in order) and the substitution is logged. No other substitution is allowed.
2.-6. **As R18 §3 steps 2-6:** each drawn month's first week (days 01-07), PREREG4/puffer6 trace rule in puffer6 hash order, first KEEP_M = 20,000 windows kept, every window classified by `draw14.is_slow` (sha256 426a8a1d per HASHES14); eligibility = recording not in the exclusion set; several windows per recording allowed; per month the first 200 eligible slow and first 200 eligible normal windows in hash order (cross-checked against `draw14.enrich_select`, n = 400); shortfall passes 1 (first weeks, seeded order) and 2 (days 08-end of drawn months, sets `r19_YYYY-MMx`); still short = exit, reported, no smaller look. Analysis order = sort by (seeded month order, extension flag, hash position), then `random.Random("19:enrich").shuffle`; list id = position 0..N−1.
7. **Outputs:** `draw19.json` (with `npz_sha256`, `n`), `draw19_windows.npz`, `draw19_windows.sha256`, `DRAW19.json` (order incl. reserves, per-month counts, shortfall log, substitutions, exclusion sources, shas, `natural_slow_share` = slow fraction of the first 20,000 windows of each drawn month's first week, summed).
- **One draw only. Restart rule (as R18):** DRAW19.json is written before any download. If the process dies before draw19.json exists, the same command is re-run; it must reproduce the identical order (asserted) and reuses DRAW19.json (a restart, not a second draw; `restarts` log appended). Once draw19.json exists no re-run is possible.
  A schema break or data defect discovered during the draw is handled only by the reserve rule above; if it exhausts the reserves the draw exits and the look is void unless the owner pre-authorises a documented re-plan before any further download (Q2).

**Size.** N = 4,000 windows = 2,000 slow + 2,000 normal (400 per month nominal), browser and simulator on the same windows, as R18. Size is not chosen from any R19 data. See §8 for the power of the tightest cell and the larger-N option.

**Population (disclosed).** Same 50/50 slow/normal mix and slow rule as R18 and earlier looks, but a different population again: 10 of 21 months of 2025-26 equally weighted, an era after all training, dev and earlier test data (≤ 2024-12). Results are not directly comparable with R18's.

**Disjointness.** Exclusion set = the R18 set (13,817 recordings, rebuilt by the same code from the same sources; R18 disclosed the loss of the original 28,202-recording lists) plus the 3,625 recordings of the R18 draw plus the R17 Step 0 list. Redundant with month-level disjointness: every recording of every earlier list dates from ≤ 2024-12. The draw script asserts `min(POOL) > "2024-12"` and POOL ∩ (USED_MONTHS ∪ R18 months ∪ {2023-09}) = ∅. The check prints counts only. A re-check follows the draw.

## 5. Browser run (blind, interleaved, 6 arms on every window)

As R18 §4, with these substitutions: arms = R19n (`ml`), Thr, BOLA, RobustMPC, Fugu (binding) + frozen R15 (`ml_r15`, descriptive) = 6 × 4,000 = 24,000 sessions. Order per window = permutation of the sorted slot names, seeded by sha256("19:" + str(list_id)) (`play14 --order-hash-prefix 19: --id-offset 0`); 4 lanes; slices `list_id % N == K`.
- **Kit:** claude/r19-kit = claude/r18-kit 68a550b0 + the changes of §7.2. Harness behaviour unchanged (same page, service, dash.js 4.7.4, Chrome for Testing 141.0.7390.37, media, mahimahi f1346c38); environment values single-valued (G12), rows blind (`RD14_BLIND=1`) with `row_sha256`, `sealed_guard` first.
- **Failure classes: as R18 §4 verbatim:** HARNESS (≤ 3 attempts; persist = complete case; >2% reported), ARM (never re-played), UNCLASSIFIED (report refuses), IDENTITY_FAIL (either ML slot refused by the frozen-manifest check, or a row's (config, tree_sha256, frozen_verified) ≠ the slot's identity: voids the worker's slice, re-played), never-played windows (re-played whole, one source per (window, arm), branch r19H-<slice>), first-rung mismatches of `ml` > 2% of windows refuse the verdict.
- **Imputation, before analysis14 (binding five-arm set only).** A failed `ml` (R19n) session gets that window's worst value across the arms that played it; a failed comparator session gets the best value. "Arms that played" EXCLUDES `ml_r15`, so the descriptive slot can never change a binding number. A failed `ml_r15` session is simply missing from the R19n − R15 table (no imputation).
- **Sensitivities (reported, never binding):** symmetric worst-arm imputation; the look-1 Fugu rule; complete case; P2 on all windows where R19n and Thr are both complete; the same three for the 12 NI cells.
- **Workers:** fresh containers cloned from the r19-kit, setup + sealed_guard passing; no container that ever held R15 or R19 stage data plays R19.
- **Descriptive extras (registered):** per-stratum and per-month tables (month from draw19.json by list id), the natural-mix column, the NI cells by stratum, R19n − R15 paired on all metrics, trigger firing rate (k=2) replayed from the recorded calls (expected ≈ 46% simulator-wide, 12/40 in the smoke; no bar), and achieved power at the pre-named effects of §8.

## 6. Simulator CONF on the same draw

R15's registered CONF procedure as parameterised for R18 (`conf_r18.py`, evaluator `none_j0`), parameterised again as `conf_r19.py`: `run_screen2` with fidelity none, one run, imod seeds (seed = i % 5); plan-k 76; R15-0 fc-dir / rq-map; BOLA `--bola-fix`; Fugu mode-c.
- Sim `ml` = R19n via the fcabr runner (`run_fcabr_fid.py`, empty "none" profile, config `r19n`); sim `ml_r15` = frozen R15 via the same runner. Comparators are run on the R19 windows (the R18 rows are not reusable). Preflight: bit-identical to the committed dev rows on 20 windows per arm, as REPRO20 did.
- Scoring: `score_gate14 --expect-n 4000 --b 10000 --seed 19050`, analysis14 asserted at 19fbb188, then the §3.2 NI cells (`score_r19.ni_bar`, sha pinned). Bar = §3 simulator column.
- The final profile (members 0+2) is descriptive and may be omitted for compute, with the omission reported (as R18).
- Simulator incomplete or refused = the simulator bar is NOT met.

## 7. Completion commits (each before the data it governs)

1. **Freeze commit of this file** + DECISIONS "R19 FREEZE" entry (header = commit time), after an independent review, before any draw. Records: the R19n package shas, the kit commit, draw19.py commit, the exact draw command, `--check` and `--check-listing` output with LISTING19.json sha256.
2. **claude/r19-kit** = r18-kit 68a550b0 +
   - a six-arm tier (`ml` = r19n, `ml_r15`) and `IDENTITY_R19.json` (= `freeze/r19n/IDENTITY_r19n.json`, sha pinned), `r18_identity.py --check-frozen` run for both slots;
   - `r19_report.py` / `r19_verdict.py`: the §3 bar (primaries, 12-cell NI via the pinned `score_r19.ni_bar`), the five-arm binding gate call that excludes `ml_r15`, `ml_r15` descriptive tables, sensitivities, seed 19050;
   - the once-only unseal marker and refusal list of R18 §6, unchanged;
   - synthetic end-to-end test and burned-window smoke (R18-draw windows, not R19 windows); independent checker sign-off.
3. **draw19.py** (claude/r19-draw), `conf_r19.py`, `score_r19_sim.py`, simulator preflight; checker sign-off. Required changes to draw18.py are in §7.3.
4. **FROZEN, then the draw,** a data-only commit of the draw files onto the kit branch, the disjointness re-check, byte-identical copy of the draw directory into the kit tier with sha256 check.
5. **Launch line in DECISIONS** before the first session: kit commit; sha256 of IDENTITY_R19.json and the four draw files; slice count N and the slice→worker map; report and verdict command lines pinned by sha; simulator shard count and conf_r19 commit; recompute tolerance.

### 7.3 Code changes for draw19.py (parameterised copy of pipeline/r14/w3/r18/draw18.py; draw18.py itself is not modified)

1. Constants: `SEED = 19`; `MONTHS`→`POOL` (the 21 months, listed literally); `USED_MONTHS` += R18's ten months + 2023-09; `CACHE/"_stream18"`→`"_stream19"`; output dir `r19/draw`, files `DRAW19.json`, `draw19.json`, `draw19_windows.npz/.sha256`; set names `r19_YYYY-MM` / `…x`; guard file `r19/FROZEN`.
2. Month selection (new): `order = random.Random(SEED).sample(sorted(POOL), 12)`; `draw_months = order[:10]`, `reserves = order[10:]`. Restart check compares the whole 12-month `order`. All `for month in order` loops iterate `draw_months`; sort key uses `draw_months.index`.
3. Reserve rule (new): in `eligible(month, 0)` catch the "no chunks" SystemExit of `stream()` for a first-week day before any selection from that month, substitute the next reserve, append `{"substituted": month, "by": reserve, "reason": …}` to `rec["substitutions"]`; rewrite `order`-dependent fields; hard-fail (exit, DRAW19.json remains) if reserves run out.
4. Replace the `DRAW17` absence assert with: `r18/draw/draw18.json` present; its recordings (3,625) added to the exclusion set via `add("r18:draw18.json", …)`; `assert min(POOL) > "2024-12"`; assert POOL ∩ (USED_MONTHS ∪ R18 months) = ∅.
5. `--check-listing` (new): read ONLY the bucket listing (`storage/v1/b/puffer-data-release/o?fields=…size,updated`), assert the 14 first-week objects of every pool month are present with size > 1 MB, write `LISTING19.json` (name → size, updated) and print its sha256. No object content is read. Run at freeze and again immediately before the draw; the draw refuses if the second differs from the first on any pool object.
6. `natural_slow_share`, shortfall passes, `enrich_select` cross-check, N = 4,000 / 2,000 asserts, the `index_lists_check` (d1) path and the exclusion-source reading: unchanged.
7. `test_draw19.py`: copy of test_draw18.py with (a) R18 draw absent refuses, (b) order has 12 distinct pool months and restart reproduces it byte-identically, (c) a stream failure in a draw month triggers exactly the next reserve, (d) the pass-2 extension path (not covered by the R18 test) with a synthetic short month, (e) `--check-listing` against a recorded listing fixture. Uses synthetic data only.

## 8. Size and power

**Size.** N = 4,000 browser + 4,000 simulator windows on the same draw (parity with R18; DECISIONS 13:30 default). I do not argue for a different N in this draft, but the tightest cell is not comfortably powered at 4,000; the alternative is stated for the owner (Q1).

**Tightest NI cell: `stall_count` vs BOLA, browser.** Inputs (R15 on the R18 browser data, `BROWSER_NI_R15.md`): advantage +0.042, one-sided lower bound −0.0218, margin −0.05, bootstrap SD ≈ 0.039-0.040 at N = 4,000 (implied by the lower bound and by the Holm p of 0.0114). It is the last cell in the Holm order (all others have p ≈ 1e-4), so it is tested at the full 0.05 (z_crit = 1.645). Power = Φ((a + 0.05)/SE − 1.645), SE scaling as 1/√N:

| true R19n advantage on stall_count vs BOLA, browser | N = 4,000 (SE 0.039) | N = 6,000 | N = 8,000 |
|---|---|---|---|
| +0.042 (= R15's) | 0.77 | 0.90 | 0.96 |
| +0.020 | 0.56 | 0.71 | 0.82 |
| 0.000 (parity) | 0.36 | 0.47 | 0.57 |
| −0.020 | 0.19 | 0.24 | 0.29 |
| true advantage for 80% power | ≥ 0.046 | ≥ 0.029 | ≥ 0.018 |

(Using the Holm-p-implied SD 0.0404 instead lowers the +0.042 row to 0.74 / 0.87 / 0.94.)
- **Plainly:** if R19n is exactly as stall-safe as R15 against BOLA in the browser, the NI bar passes this cell with ≈ 75% probability at N = 4,000, so the overall browser bar passes with at most that probability. If R19n adds stalls (the 40-window smoke showed +0.125 stalls/window, mostly noise in windows with identical decisions), power is 36% or lower. A failure of this cell would reflect the margin (0.05) being close to R15's measured headroom (0.028), not necessarily a worse controller.
- **Simulator** (R19n dev, 4,000 windows): stall_count vs BOLA advantage +0.127, lower bound +0.078; implied SE ≈ 0.030; power ≈ 1.00 if the dev effect holds, 0.51 at parity. The sim dev numbers are optimistic (R19n is the best of 12 full dev evaluations on the same windows).
- **Primaries.** Binding cell P2 (rebuffer ratio vs Thr). R15's R18 browser z was 6.22 (bar 2.81): power ≈ 0.9997 if R19n's true effect equals R15's; ≈ 0.62 at half the effect. Simulator: R19n dev min z 6.96 (bar 4): ≈ 0.998; ≈ 0.30 at half the effect. On the dev halves of 2,000, simulator min z was 6.44 (A) and 3.69 (B): half B is below 4, which scales to ≈ 5.2 at 4,000.
- **Larger-N option (Q1).** N = 6,000 (600 per month) gives 0.90 at R15's stall advantage; N = 8,000 gives 0.96. Browser sessions for 6 arms: 36,000 / 48,000 → ≈ 4.4 h / 5.9 h on 90 workers (3.0 h at 4,000). Fresh data is not the limit (the 21-month pool holds ≥ 220k windows per first week); download and worker time are. If chosen, the draw changes only `N_TOTAL`, `PER_SLOW`, `PER_NORMAL`; the analysis and bar do not.

## 9. Disclosure: full design history (reported in every write-up, whatever R19 shows)

1. **Look 1 (R15, reserve_fresh):** N = 297, 9/10 primaries, ThroughputRule rebuffer ratio z 0.33: FAILED. Stands.
2. **R18 (R15's second look, owner-reversed default of no re-look):** 4,000 browser + 4,000 simulator windows, seed 18, 10 never-read 2022-24 months, bar z ≥ 2.81 / 4 and gate_holds. All 10 primaries won in both runs (browser min z 6.22; simulator min z 7.13); gate_holds FALSE on pooled startup time vs ThroughputRule and BOLA (browser R15 slower by 0.070 / 0.072 s; simulator by 0.040 s). R15 does not qualify. Recorded as a FAIL under its own bar (`R18_RESULT.md`). The independent recompute agreed.
3. **R19 development (DECISIONS 2026-11-08), all on R18's 4,000 windows, which became development data:** 14 named iterations **R19a … R19n**, 31 variant configs in the repository (including tuning-grid candidates).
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
10. **Further disclosures carried over from R18:** 2-hour tool caps and resumed jobs, duplicated rows resolved by the verified-pair rule, the reduced exclusion set (13,817 vs 28,202 recordings, now immaterial for a 2025-26 pool), sealed blobs in r17-kit history, the fastSwitch-off replicate omitted. New: the draw months are a seeded sample of 21 months, a different Puffer era from all earlier data (FRESH_DATA.md, Q1/Q2).

## 10. Verdict, unseal, recompute

As R18 §6, with: "R18" → "R19", `r18_verdict.py` → `r19_verdict.py`, the DECISIONS line "R19 verdict unblocked", the once-only unseal marker written before scoring (crash rule unchanged: only a rule-free code defect may be fixed, the coordinator removes the marker only with the checker's written agreement; once r19_verdict.json exists there is no second unseal).
- **Blindness.** Nobody reads an outcome value of either run until BOTH are complete and the coordinator writes the unblock line. Progress by row counts and `row_sha256` only.
- **One binding call per run**, the five-arm set (R19n + 4 comparators), seed 19050; sensitivities are separate and non-binding; R15 descriptive tables are separate calls.
- **Verdict output:** QUALIFIES (browser) = all 10 primaries Holm-rejected with z ≥ 2.81 AND all 12 NI cells Holm-met; QUALIFIES (simulator) = the same with z ≥ 4; **R19n QUALIFIES** = both. Drop / imputation accounting by the script, denominator 4,000; analysis14's `drop_deviation` is not used.
- **Refusals (as R18):** report not OK; `row_sha256` or identity-table mismatch; pending HARNESS failure or a window with no scored arm; a missing session; an unreplayed IDENTITY_FAIL; a non-single-valued environment value; `ml` first-rung mismatches > 2% of windows; UNCLASSIFIED failure. Plus: a mismatch between the draw files' shas and the launch line.
- **Independent recompute.** A blind checker recomputes with its own code. Tolerance fixed now: per-window metrics ≤ 1e-6 relative; same-draw bootstrap (seed 19050) ≤ 1e-9, including the 12 NI lower bounds and Holm p; primary z within 0.05 for any other draw; identical reject / NI / qualify booleans. A disagreement beyond tolerance = no verdict until resolved and disclosed.
- **Report (registered, whatever the result):** all 10 primaries with z and 95% CI; the 12 NI cells (advantage, lower bound, margin, headroom, Holm p) pooled and by stratum; the two excluded cells and the 80 secondaries in full; per-stratum and per-month tables; natural-mix column; achieved power at the §8 pre-named effects (no observed-effect power); failures and imputations per arm and cause; sensitivities; R19n − R15 paired on all metrics; R19 against R18 side by side (R15's R18 numbers and R19n's R19 numbers, not pooled); trigger firing rates.

## 11. Then

Final report and paper (Ukrainian first) report, whatever R19 shows: R15's simulator CONF (pass), browser look 1 (fail), R18 (fail on startup gate), the full R19 design history of §9, and R19 (both runs).

## 12. Open items / owner questions (answer before the freeze)

- **Q1. N.** Keep 4,000 + 4,000 (parity), or raise to 6,000 / 8,000? Tightest-cell power 0.77 at 4,000 (if R19n = R15 on stalls) vs 0.90 / 0.96; cost 3.0 h → 4.4 h / 5.9 h on 90 workers for 6 arms (§8). Recommended: 6,000 if workers and limits allow, otherwise 4,000 with the power stated as above.
- **Q2. Pool and schema.** Accept the 2025-26 pool (FRESH_DATA.md)? Permit one header-only range read (first 1-2 KB, no rows used) of one first-week file of one pool month to confirm the CSV schema before freezing? (puffer.stanford.edu is blocked in this environment.) If a schema break shows during the draw there is no second draw under this text.
- **Q3. R15 slot.** Keep as `ml_r15` (+20% sessions) or drop (§1)? Recommended: keep.
- **Q4. NI cells in both runs.** I read 10:40 as applying the 12 cells in the browser AND the simulator (each Holm over 12). If the owner meant browser-only for NI, the simulator bar reduces to primaries z ≥ 4.
- **Q5. Pool details.** Seeded 10-of-21 sample with 2 reserves (proposed) vs all 21 months at ≈ 190 windows each (2× download) vs adding the 3 defective-week 2022-24 months.
- **Q6. Bootstrap seed 19050 and arm-order prefix "19:"** (new, proposed here).
- **Placeholders at freeze:** freeze commit SHA and time; r19-kit commit; draw19.py and conf_r19 commits; LISTING19.json sha256; IDENTITY_R19.json sha256; slice count and slice→worker map; R19n package file shas (copied from `freeze/r19n/PACKAGE.json`).
