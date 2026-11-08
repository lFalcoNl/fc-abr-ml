# R19 pre-freeze independent review

Reviewer: independent session (no part in writing the kit). Kit reviewed: `claude/r19-kit` @ `6bfd58fd`; DECISIONS.md on `origin/main`, entries 2026-11-08 (09:20 … 13:50).
Rules kept: no sealed or protected data read (I listed paths only, never opened `reserve_fresh`, `holdout14b`, `stageB14`, `windows4_test`, `*stage*`); no draw run; no Puffer download; kit not modified (only this file is added, on `claude/r19-review`). Test runs created and I deleted `pipeline/r14/w3/gate14/analysis14_from_git.py`; `results_standin/` is git-ignored.

## VERDICT: NOT READY

1 blocker, 8 majors. Every one is cheap to fix before the freeze. After the fixes the arm identity, harness parity, bar arithmetic and power numbers are in good shape (section 3).

---

## BLOCKER

### B1. Sealed-named lists are in the kit tree, and the prereg says they are not
- `pipeline/r14/w3/browser14/lists/reserve_fresh.json`, `pipeline/r14/w3/devweek14/lists/holdout14b.json` and `pipeline/r14/w3/devweek14/lists/stageB14.json` are tracked at `6bfd58fd`. They are in neither `main` nor r18-kit `68a550b0`; they came in with the W3 merge (`50295640`). Every worker that clones the kit carries them.
- `R19_PREREG.md:14` and `FRESH_DATA.md:4` say sealed lists are "not read, merged or scored". That statement is false for the merged tree.
- `realdash14/sealed_guard.py:7` (`SEALED`) does not list them, so the guard passes. `harness_check` pins that file as byte-identical to R18, so the guard cannot be edited without breaking the identity check.
- `draw19.py:102-106` reads recording names from these files when it builds the exclusion set. It globs `W3/browser14/lists/*.json`, `W3/devweek14/lists/*.json` and `$R15_MAIN/datasets/puffer/windows*.npz`. The last glob includes `windows4_test.npz` on the coordinator's checkout, because `main` has it. The prereg (§4) calls the exclusion "redundant with month-level disjointness". The code is therefore reading sealed lists for a check it does not need.
- Confirmed OK: `datasets/puffer/windows4_test.*` is absent from the tree, so that merge exclusion was right. `pipeline/r14/w3/round1/runs/stage1.log` and `results/STAGE1_TABLE.md` match your "runs/stage" and "results/stage" substrings. They look like R14 round-1 logs, not the R15/R16 stage data. I did not open them. Say so in the freeze entry or delete them.
- **Fix:**
  1. `git rm` the three lists from the kit before the freeze.
  2. Add a kit-level check (a new file, not `sealed_guard.py`) that refuses these names plus the `stage` name patterns. Call it from `r19_run.sh` and put it in the manifest.
  3. In `draw19.py:102-106`, either drop the sealed-name sources (the pool-month assert at `draw19.py:310-314` already guarantees disjointness) or state in prereg §0 and §4 that the draw reads recording names only from them. I recommend dropping.

---

## MAJOR

### M1. `FREEZE_MANIFEST.json --check` cannot pass on any clone, and it crashes instead of reporting
- `python3 pipeline/r19/make_freeze_manifest.py --check` ends with `FileNotFoundError: pipeline/r14/w3/progF/lc/models/r150/rc8_lc_s0.pt` (`make_freeze_manifest.py:26`, `:37-39`).
- The manifest and `W3_COPY_MANIFEST.json` list 6 files that are not tracked at HEAD because `.gitignore:36` ignores `*.pt`: `rc8_lc_s0..s4.pt` and `progF/n1p_pool.npz`. They exist at the source commit `633b6d66`. All 135 W3-copied files match their source shas; those 6 just were never committed.
- Consequences: no checker or worker can verify the manifest, and `conf_r19.py:35` (`M = …/r150`) cannot run the simulator from the kit.
- **Fix:** `git add -f` the 6 files (or LFS them) and re-run `--check`. Also make `sha()` report a missing file under `missing_or_changed` instead of raising.

### M2. The prereg's launch-line refusal is not implemented, and the launch-line shas are optional
- Prereg §10 adds the refusal "a mismatch between the draw files' shas and the launch line". `r19_verdict.py:141-164` (`check_report`) never compares `prov["draw_files_sha256"]` to anything. It only copies it into the output at `:196`.
- `r19_run.sh:16-17` checks `R19_DRAW19_JSON_SHA256` and `R19_DRAW19_NPZ_SHA256` only "when set". A worker started without them plays whatever the materialised files are.
- **Fix:**
  - Make the two env vars mandatory in `r19_run.sh`.
  - Add a `--launch-shas FILE` input to `r19_verdict.py` and refuse on any mismatch.
  - Test both.

### M3. The draw depends on unpinned, out-of-tree code and data, so "one algorithm = draw19.py as committed" does not hold
- `draw19.py:200-202` imports `puffer.chunks_of_day`, `_order_key`, `puffer4._stream_rows`, `session_windows4`, `BUCKET` and `CACHE` from `$R15_MAIN/pipeline` (`:67`, default `/home/user/fc-abr`).
- `R18_DRAW` (`:64`, `W3/r18/draw/draw18.json`) and the `claude/r14-w1` branch (`:109-113`) are also not pinned. None of these is in `FREEZE_MANIFEST.json` (checked: 0 `puffer` entries) or in the prereg shas (§12).
- `pipeline/r18/draw/` and `W3/r18/` are absent from the kit tree, although `README_R19.md:19` says the kit "still carries the R18 draw". So `draw19.py --check` and `--go` refuse in the kit as committed.
- I could not verify the "13,817 + 3,625 recordings" exclusion count, because the inputs are not in the tree.
- **Fix:**
  - Record the `R15_MAIN` commit, plus the sha256 of `puffer.py`, `puffer4.py`, `puffer6.py` and `draw18.json`, in the freeze entry.
  - Assert those shas at the `--go` guard (`draw19.py:330`).
  - Or drop the exclusion set (see B1).

### M4. `ni_bar` passes silently on a missing metric
- `r19_bar.py:35,39-41` builds `p_inferior` from `bm + mg <= 0`. `analysis14.Boot.means_many` skips NaN windows and divides by `max(count, 1e-300)`, so an all-missing metric gives a bootstrap mean of exactly 0.
- Demonstrated with synthetic rows: ML `vmaf_p5` missing in every window gives `advantage=nan`, `lower95=0.0`, `p_holm=0.006`, `noninferior_holm=True`.
- Partially missing windows (missing-not-at-random) are dropped from the cell without notice.
- `r19_report.py:86` requires only the 3 primary metrics to be non-null, so this is latent, not expected. No test covers it (`test_r19_verdict.py` has no NaN case).
- **Fix:** in `ni_bar`, assert that all 12 vectors are finite on `ids` (n_valid == len(ids)), and make a cell with n_valid < len(ids) fail or refuse. Add a test. Call the same assert from `score_r19_sim.score_slot` (`score_r19_sim.py:100-101`).

### M5. The unseal and blindness controls do not enforce what prereg §10 states
- `r19_verdict.py` never checks the DECISIONS "R19 verdict unblocked" line (grep: none). Only `score_r19_sim.py:36-47` does. Prereg §10: "Nobody reads an outcome value … until the coordinator writes the unblock line."
- Once-only is a marker in `--out` plus `~/.r19_unsealed` (`:222-224`). Workers are ephemeral and `R19_HOME_MARKER` can be overridden. A fresh container and a new `--out` unseals again. Prereg §10 says "once `r19_verdict.json` exists there is no second unseal", but the code never tests that file.
- The simulator scorer has no once-only at all. It overwrites `CONF19_SIM.json` and `.md` (`score_r19_sim.py:148-149`).
- **Fix:**
  - Gate `--mode unseal` on the same `unblocked_line()` check.
  - Refuse if `r19_verdict.json` or `CONF19_SIM.json` exists anywhere in `--out` or the repo.
  - Record the unseal in git: commit and push a marker (for example a DECISIONS "R19 unseal started" line or a `claude/r19-unsealed` branch) and refuse if it already exists on origin.
  - Add a marker for the simulator scorer too.

### M6. No stopping or partial-run rule (the main post-hoc freedom)
- DECISIONS 13:50 and 13:30 say "full browser + simulator run, if usage limits allow". Prereg §5 estimates 30,000 sessions at 3.7-8.3 h per worker with 2 h tool caps.
- The verdict refuses when `n != 6000` (`r19_verdict.py:147`), but the prereg never says what a short run means: no reduced-N analysis, no subset of slices, no new N after seeing progress.
- `HARNESS_PERSIST > 2%` is printed as "DEVIATION" (`:220`) and carries no consequence in prereg §5.
- **Fix:** add to §5 and §10: "No partial or reduced-N analysis. If fewer than 6,000 windows × 5 arms are accounted for, the browser bar is NOT met and the look is void for the browser; run time may be extended but N is fixed." State the consequence of >2% HARNESS_PERSIST (refuse, or report only).

### M7. The simulator preflight cannot run from the kit, and the draw path has no row-level test on 2025-26 data
- `conf_r19.py:54-56` and `:136-192` need `cand15/runs/m/conf_r18_none_j0` and `conf_r19_r19n` (committed dev rows), `cand15/lists/draw18*.json`, `W3/r18/draw/draw18_windows.npz` and `/home/user/sel_windows.npz`. None is in the tree (`cand15/runs/` is absent). I could not run `preflight`; its bit-identity claims rest on the prereg and DECISIONS only.
- The 2025-26 CSV schema was checked by header names only (FRESH_DATA §7). Nothing exercises `session_windows4` on 2025-26 row values, and the draw is one-shot. A parse or unit defect found mid-draw "is handled only by the reserve rule" and otherwise voids the look (prereg §4).
- **Fix:**
  - Commit the dev rows or the exact pointers to them, plus the missing lists, with shas in the manifest.
  - Run the dry run of `stream()` on one day of a month that is NOT among the 12 chosen by `month_order()`. That is a pure function of seed 19, no data needed. Those months are outside the test, so reading one day cannot contaminate it.
  - Do not read the selected months.

### M8. `README_R19.md:19` and the prereg describe a tree the repo does not contain
- Besides the R18 draw (M3), the prereg's §7.4 "not tested here" list is longer than it says. `r19_verdict.py` was tested only against a synthetic report. `test_clean_report_interface_for_the_verdict` checks `r19_report` output keys, not a verdict run on real `r19_report` output. Prereg §12 lists this as "remaining work".
- **Fix:** add one end-to-end test that feeds `r19_report.assemble` output into `r19_verdict.check_report` and `run_unseal`.

---

## MINOR

1. **NI decision wording.** DECISIONS 10:40 says "one-sided 95% (lower bound … > −margin), Holm over the 12". The prereg (§3.2) binds the Holm-adjusted p. That is the stricter, defensible reading, but `r19_bar.py:44-46` also computes `noninferior_95` and `all_noninferior_95`, and the verdict JSON prints them. After a near miss someone could cite the unadjusted flag. Add one sentence to §3.2: Holm is binding, `noninferior_95` is informational; and ask the owner to confirm this reading.
2. **Iteration count.** `R19_PREREG.md:180` says "14 named iterations a…n". Letters a-n are 14, but j was never run (and k stopped at half A). Say "13 variants run (a-i, k-n), j registered but not run; 12 full dev checks". The disclosure is otherwise complete and honest (look 1, R18 FAIL, 0.5 VMAF post-hoc, bar change, trigger-transfer problem, dev windows are R18's, smoke-then-pick R19n, owner-override option).
3. **Player-setting asymmetry not stated.** `arms.js:88-90` lets the ML slot set dash.js `fastSwitchEnabled` per decision (the "fs" in R15's name) and adds a 1-second custom abandon rule. Comparators run defaults. This is inherited from R18 and is byte-identical, but the R19 prereg only mentions "the fastSwitch-off replicate omitted" (§9.11). State it in §5 so "identical player settings" is not over-claimed.
4. **`r19_report.py:57,91`.** `bad` is initialised to 0 and never incremented, so `row_sha256.mismatch` is always 0 and the "row_sha256 mismatch" refusal at `:182` is dead. The effect is covered because an unmatched log leaves the window MISSING and refused (`:75`), so no wrong result is possible, but fix the counter or delete the claim.
5. **`draw19.py:330-333`.** `OUT.mkdir` runs before the listing check, and `is_slow_fn` writes `draw/draw14_from_git.py`. "Refuses before writing anything" is slightly off. Move `mkdir` after the guards.
6. **Tests write into the tree.** `test_score_r19_sim.py` writes `gate14/results_standin/` and `analysis14_from_git.py`. Both are harmless and untracked, but run tests in a scratch copy at freeze so the manifest check stays clean.
7. **Prereg §8 sentence.** "The 40-window smoke showed +0.125 stalls/window" sits next to DECISIONS 13:30 "0 stalls in both" for normal windows. Add "(all in slow windows with identical decisions)" if that is the fact, so the two statements agree.
8. **`R19_DUP_POLICY` and `R19_HOME_MARKER`** are environment switches in binding code (`r19_report.py:19`, `r19_verdict.py:27`). `dup_policy` is recorded in provenance, which is good; record `R19_HOME_MARKER` the same way.

---

## What I checked and found sound

### 1. Prereg versus DECISIONS
- Bar matches DECISIONS 10:40, 10:55 and 13:50:
  - 10 primaries, browser z ≥ 2.81 and simulator z ≥ 4, Holm over 10 (`r19_bar.py:18,49-54`).
  - 12 NI cells: startup 0.25 s, stall_count 0.05, vmaf_p5 1.0, each vs 4 comparators (`:19-21`). Directions come from `analysis14.LOWER_BETTER`: startup and stalls lower-better, vmaf_p5 higher-better (`analysis14.py:132-135`).
  - The remaining secondaries are informational. `gate_holds` and `secondary_ok` are computed and printed but excluded from the bar.
  - R15 is a simulator-only descriptive slot and a bad R15 slot leaves the simulator bar unchanged (tested).
- Browser and simulator both binding; QUALIFIES requires both.

### 2. Power numbers
Recomputed from the stated inputs. Power = Φ((a+0.05)/SE − 1.645), with SE = 0.0388·√(4/6) = 0.0317:

| true advantage | N=4,000 | N=6,000 |
|---|---|---|
| +0.042 | 0.77 | 0.90 |
| 0 | 0.36 | 0.47 |

- With SD 0.0404: 0.74 and 0.87.
- Simulator at parity ≈ 0.67 (prereg: 0.66).
- The statement that the overall browser pass probability is at most the tightest cell's power is correct. The "all other cells p ≈ 1e-4" claim for Holm is plausible but not shown; it rests on `BROWSER_NI_R15.md`, which I did not have. Show the other 11 cells' Holm p there.

### 3. Identity and parity
- R15 tree reproduced independently from the files: `b92fedba…adb1`. R19n recomputed with the `named.tree_sha256` recipe: `4c6f982ecdcc8a99330939899b80acb277128995a89a6f8f9666ae1e4b026a93`. Both match `IDENTITY_*` and `PACKAGE.json`. (`--check-frozen` itself needs torch, which this container lacks; I replicated its hash arithmetic.)
- R15 base unchanged: the only modified R15-package file vs the base is `variants/named.py`, a dispatch edit. The R19n tree hash does not cover `named.py`; the FREEZE_MANIFEST does (`arm_code_r19n` group). Keep it there.
- `r19_harness_check.py`: HARNESS IDENTICAL, 27 files vs `68a550b0`. A full tree diff against r18-kit shows only added files under `realdash14`, `realplayer13`, `abr_v2`, `third_party`, `pipeline/r14/{metrics,media,browser}`, except `media/aggregate_vmaf.py` (new, unused by sessions). Not byte-identical to r18-kit: `DECISIONS.md`, `PLAN_REALWORLD.md`, `STATE.json`, `pipeline/LEDGER.jsonl`, `fcabr/variants/named.py` and `sim14/dashjs14.py`. The last is the simulator BOLA-fix version, taken from `claude/r18-draw` as `W3_COPY_MANIFEST.json` says.
- W3 copy: all 135 files match their shas at `633b6d66` (6 of them not committed, see M1).
- R19n trigger (`startup_capacity_k2.py:72-85`): evaluated at k=2 from `obs.last` (goodput of segment 1, size, rtt), `obs.k`, `obs.last_rung`, the config's guard constant and the forecaster fed with the two downloads. No clock, no cross-arm state, no outside data. Every arm's decision service gets the same observation type. The per-window trigger depends on that arm's own segment-1 goodput, which is how the ML arm is meant to work.
- Imputation directions (`r19_verdict.py:37-45`): ML worst, comparator best, correct for both lower- and higher-better metrics.
- Report verified-pair rule (`r19_report.py:67-76`): first copy whose `row_sha256` verifies wins, a torn copy is skipped, an unverified window is MISSING and re-played (outcome-blind).
- `draw19.py`: seed 19; `random.Random(19).sample(sorted(POOL), 12)` → 10 months + 2 reserves; reserve rule substitutes in place only on `NoChunks` before any selection from that month; restart asserts the full 12-month order, `draw19.json` existence blocks any re-run; `--go` needs FROZEN, pinned listing and live-equals-pinned. `draw14.py` sha-checked. `exclude_recordings` adds `draw18.json` (R18 draw recordings).
- Tests: `pytest` 29 passed (`test_r19_verdict`, `test_r19_tier_convert`, `test_r19_e2e`); `test_draw19.py` prints `TEST_DRAW19_OK`; `test_score_r19_sim.py` prints `TEST_SCORE_R19_OK`. They test what they claim: z bar edge (2.80/2.81), Holm over exactly 12, imputation, refusals, once-only marker, reserve rule, restart, listing guards. Gaps: M4 (NaN), M2 (launch-line), no real-report round trip (M8).

### 4. Data
- `LISTING19.json` sha256 `928c698cf78f56b77dc65fc6dc46337e0e4068eb9fb66c8ddb3d926857e292fa` matches the prereg (the other sha printed by `test_draw19.py` is its synthetic listing).
- Pool is 2025-01..2026-10 minus 2025-12; `pool_asserts()` (`draw19.py:310-314`) requires `min(POOL) > "2024-12"` and no overlap with the used months. 2025-12 is excluded for header-only days; 2026-11 is partial.
- The 4 header-only reads compromise nothing: column names only, no rows, and the days read (2025-03-01, 2026-10-01) are first-week days inside the pool but no content was kept. They are disclosed (§9.10). They cover names, not value formats (see M7).
- Not verifiable here: the "never read outside this repository" caveat (FRESH_DATA §2.3 already says so).

### 5. Re-interpretation after unsealing
Covered by the fixed claim wording (prereg §3), sensitivities marked non-binding, descriptive-only R15 slot, `R19 vs R18` side-by-side that is "not pooled". Open vectors are M2, M5, M6 and minor 1.

---

## Not verified
- `r19_identity.py --check-frozen` and the full `r19_verdict` unseal path on torch-dependent code (no torch here).
- `conf_r19.py preflight` (inputs absent, M7) and any `score_gate14` run on real rows.
- The `13,817`-recording exclusion count (inputs outside the tree, M3).
- `BROWSER_NI_R15.md` (not in the kit).

Environment note: I installed `pytest`, `numpy` and `scipy` with pip to run the tests; nothing under the repo changed except this file.
