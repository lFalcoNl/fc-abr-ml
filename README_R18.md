# R18 browser kit (PRE-FREEZE, NOT REGISTERED; registration = the freeze commit)

> **FROZEN DESIGN (supersedes any F1 / six-arm / two-slot text below):** the screen's CHOICE is frozen R15 unchanged. `IDENTITY_R18.json` has one slot `ml` (R15, tree b92fedba…), so the run has **5 arms and 20,000 sessions** (N=40 workers: 100 windows, 500 sessions per slice), and the verdict makes one binding `FG.gate` call. The `ml_r15` slot and the paired tables are inactive and are exercised only by the test fixture.


Five-arm (six-arm when R18c != R15) single-tier blind browser run of 4,000 windows, assembly, and the browser-bar verdict. Branch `claude/r18-kit` = `claude/r18-screen` + this kit. Spec: `pipeline/r18/R18_PREREG.md` v3 §3, §4, §4b, §6, §7 (main), `pipeline/r18/HANDOFF_R18.md` §4.

## Arm identities: ONE file, edited only at freeze
`pipeline/r18/IDENTITY_R18.json` = slot `ml` (R18c) and optional slot `ml_r15` (frozen R15 b92fedba..., a second tested ML arm only when R18c != R15). Each slot: `config`, `tree_sha256`, `frozen_verified: true`.
`r18_run.sh`, `r18_report.py`, `r18_verdict.py` read it through `realdash14/r18_identity.py`; nothing is hard-coded. Shipped with **R18c = F1** (`..._batch_bf0.15_g1.5`, tree 423c7f63...) + `ml_r15` = frozen R15.

**One-line change if R18c = R15:** in `IDENTITY_R18.json` set `slots.ml` to the R15 config/tree (`srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`, `b92fedbae67c7104e1af5d9d061db5de11461ef9659fff5360b2a16de9b2adb1`) and delete the `ml_r15` block. The loader refuses an inconsistent table (e.g. `ml` == R15 together with `ml_r15`). Arms/sessions then become 5 / 20,000 (otherwise 6 / 24,000). That file is the only thing the coordinator edits at freeze.

## Worker (one slice)
```
RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r18_run.sh K N pipeline/r18/draw      # K = slice 0..N-1, N fixed in the launch line; last arg = repo-relative dir holding the four draw18 files
```
Steps: `sealed_guard` -> identity table + frozen-base verify and `named.tree_sha256` == table for EVERY configured ML slot (as `r18_screen_run.sh`) -> `RD14_FCABR_CONFIG` = slot `ml`, `RD14_ML_CONFIGS` = other ML slots (`ml_r15` -> label `r15`) -> `materialize_r17.sh` extracts only the pinned inputs and the whitelisted `draw18.json draw18_windows.npz draw18_windows.sha256 DRAW18.json` -> optional launch-line sha checks (`R18_DRAW18_JSON_SHA256`, `R18_DRAW18_NPZ_SHA256`) -> `r18_tier_convert.py` (refuses unless `npz_sha256` and `n` are in `draw18.json` and match the npz and the `.sha256` file, ids = 0..n-1, name/set/pos per row, json stratum == `draw14.is_slow(cap)`, DRAW18.json agrees) -> one `play14` invocation: `--slice K/N` (strided, list id % N == K), `--arms <table arms>`, `--order-hash17 --order-hash-prefix 18: --id-offset 0` (arm order = permutation seeded sha256("18:"+id), all arms of a window consecutive on one lane), `RD14_BLIND=1`, rows pushed to `claude/r18-K`. Do not edit scripts during a run; a rerun resumes.
Prefix overrides: `R18_BR=r18R` (reassigned slice), `R18_BR=r18H` + `R18_REPLAY_LIST=replay_sessions.json` (re-play of the listed windows, whole windows, no slicing).

Expected sessions per slice: windows(K) x arms, windows(K) = 4000/N (N=40: 100 windows -> 600 sessions with 6 arms, 500 with 5; N=45: 88 or 89 windows -> 528/534 or 440/445). About 40 s per session per worker at 4 lanes (measured).

## Assembly and verdict (fresh checkout of the kit + the r18 row branches; `sealed_guard` runs first)
```
python realdash14/r18_report.py --out OUT --n N --draw-dir pipeline/r18/draw        # fetches claude/r18-K, r18R-K, r18H-K; writes windows.json scores.jsonl.gz provenance.json replay_sessions.json
python realdash14/r18_verdict.py --report OUT --mode verify --out VOUT              # prints NO outcome value; refuses on any open item
python realdash14/r18_verdict.py --report OUT --mode unseal --out VOUT              # ONCE (marker VOUT/UNSEAL_ONCE_MARKER.json and ~/.r18_unsealed); only after "R18 verdict unblocked"
```
`replay_sessions.json` (HARNESS < 3 attempts, MISSING, and the whole slice of a branch with an IDENTITY_FAIL) is fed to `r18_run.sh` as `R18_REPLAY_LIST` with `R18_BR=r18H`. Provenance is single-source per window: the first of r18-K, r18R-K, r18H-K on which no arm still needs a re-play.

### What the report does (PREREG §4)
Classes per (window, arm): ok | HARNESS (exact pre-playback message or a log with zero media requests, < 3 attempts: re-play) | HARNESS_PERSIST (3 attempts: final, complete case) | ARM (never re-played) | UNCLASSIFIED (refuse) | IDENTITY_FAIL (an ML row whose (config, tree_sha256, frozen_verified) differs from its table entry, or a decider refusal of the frozen manifest: never ARM, never imputed, voids that branch's slice) | MISSING (re-play). Applies to both ML slots. Refuses on: missing session, identity, Chrome/torch env not single-valued, row_sha256 mismatch, ML first-rung deviation > 2% of windows (per ML slot, and between the two ML slots), unclassified, pending re-plays.

### What the verdict does
- ONE `FG.gate` call PER TESTED ML ARM (`ml` = R18c, `ml_r15` = R15, each presented to analysis14 as `ml`, same four comparator row sets, same seed): analysis14 19fbb188 (sha-checked by `fcabr.analysis.scorer()`), B 10000, seed 14050, `frozen_n` 4000, `natural_slow_share` from DRAW18.json (via the report), never `allow_incomplete`, default tests, no `regime` key. **Bar per ML arm = `gate_holds` AND all 10 primary `z` >= 2.81.** No claim for an arm that misses its bar.
- Failed sessions BEFORE analysis14 (unmodified): ARM failure of an ML slot -> window's WORST over all arms that played it; of a comparator -> BEST; per metric, direction from `analysis14.LOWER_BETTER`, applied to every metric analysis14 reads (PRIMARY + SECONDARY + YIN_SENSITIVITY). HARNESS_PERSIST -> complete case (recorded as 3-attempt failure so `check_frozen` passes).
- Accounting computed by the script (denominator 4000, per arm and cause; windows dropped per gate call, > 2% = deviation); analysis14's `drop_deviation` flag is not used.
- Descriptive, never binding: paired R18c - R15 (mean, 95% CI, one-sided 95% upper bound; all/slow/normal), per-stratum and per-month tables (month from draw18.json by list id), natural-mix column, achieved power for P2 (`Phi(effect/SE_boot - 2.81)` at +0.00301 and +0.00058; no observed-effect power), sensitivities (symmetric worst-arm imputation, look-1 Fugu whole-window drop, complete case, P2 on windows where ML and Thr are both complete; these use `allow_incomplete` and are labelled non-binding).
Outputs in VOUT: `r18_verdict.json`, `gate_ml.json`, `gate_ml_r15.json`.

## Tests (synthetic, single process, no browser)
`cd realdash14 && python3 -m pytest -q tests/test_r18_e2e.py tests/test_r18_tier_convert.py tests/test_r18_verdict.py` (40 windows x 6 arms through a fake git source in the exact row/log formats; refusals, imputation directions, bar logic, once-only unseal, determinism).
Known pre-existing failures when the whole `tests/` directory runs in one process (env leak between `test_fcabr_session.py` and `test_ml_slots.py`; `test_vendor_dashjs.py` needs `third_party/`): unrelated to R18.

## Deviations / open points to check before freeze
- A re-play re-plays WHOLE windows (all arms, single source per window), not only the listed (window, arm) pairs: play14 requires a full arm permutation. Provenance stays single-source (K1).
- draw18.py as committed on claude/r14-w3 does not write `n`/`npz_sha256` into draw18.json nor `natural_slow_share` into DRAW18.json: the converter refuses without the former; the latter falls back to the pooled first-week share `sum eligible_slow_all / sum(eligible_slow_all + eligible_normal_all)` over the non-extension months. Confirm with W3.
- A window in which no arm has a score cannot be imputed or analysed: the verdict refuses.
- Sparse worktree: this branch was built in a sparse checkout (disk); the sparse patterns are local only.
