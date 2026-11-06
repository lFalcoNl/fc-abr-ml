# R18 kit — WORK IN PROGRESS: PRE-FREEZE, NOT REGISTERED
Branch `claude/r18-kit-wip` = r17-kit ba8ff586 + the R18 pieces below. Code only: no draw, no rows, no sealed data. Not a frozen kit; do not run for the verdict until a freeze commit exists.

## Plan
(a) One tier, 4,000 windows (2,000 slow + 2,000 normal, 10 Option A months, seed 18, W3's draw18); all five arms (R15 ML = frozen config `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`, tree b92fedba…, Thr, BOLA, RMPC, Fugu) on every window, blind, interleaved; per-window arm order = permutation seeded by sha256("18:"+list id); slicing strided (`id % N == K`).
(b) Failure rules: HARNESS (exact pre-playback messages or zero-media log) retried in-lane 3x, then HARNESS_PERSIST (complete case, >2% = deviation); ARM failures never re-played: ML -> window's worst of 5 per metric, comparator (incl. Fugu 1100 s) -> best of 5 per metric; UNCLASSIFIED -> refuse; ML identity ≠ (R15 config, tree, frozen_verified=True) = IDENTITY_FAIL (voids slice).
(c) Never-played sessions (worker reclaimed) are re-played on `r18H-<slice>` (only the listed window/arm pairs, `R18_REPLAY_LIST`); verdict refuses unless all 20,000 (window, arm) pairs are a row or a classified failure.
(d) Verdict = ONE `FG.gate` call (B=10000, seed 14050, frozen_n=4000, natural_slow_share from the draw record, no allow_incomplete); bar = gate_holds AND all 10 primary z ≥ 2.81.

## Done / not done
Done: `play14.py --order-hash-prefix` (default "17:" keeps R17 behavior); `materialize_r17.sh` whitelist for tierR files; `pipeline/realdash14/r18_run.sh` (one worker, one slice); `realdash14/r18_tier_convert.py` (+ test, W3 draw schema, npz sha check); `realdash14/r18_report.py` (assembly, classification, accounting, replay list, env single-value, ML first-rung ≤2%, row_sha256); `realdash14/r18_verdict.py` (verify / once-only unseal, asymmetric imputation, single gate call) + test.
NOT done / untested: r18_report.py and r18_verdict.py have only been syntax-checked + unit-tested on helpers, NOT run end to end (needs a smoke run on a small fake tier); tierR file names must be aligned with draw18 outputs (TODO in materialize); sensitivities (R17 symmetric worst-arm, look-1 Fugu rule, complete case, ML&Thr complete) not coded; analysis14 metric list for imputation uses `SECONDARY` + the 3 primaries — verify against the metric table; `stratum` passed as None to the gate (check `_stratum`); handoff §4 changes (main 6eb88b37, pipeline/r18/HANDOFF_R18.md) NOT folded in — all TODO; Chrome binary hash equality with R15 looks not checked here; draw18 npz_sha256/n in tier json relied on, not produced here; simulator CONF is separate.

## Measured timings
~121–126 s per session (ML 121, Thr 121, BOLA 121, RMPC 124, Fugu 126; strict-slow up to ~190 s). ~40 s per session per worker at 4 lanes (32–52). 20,000 sessions ≈ 222 worker-hours ≈ 2.5 h on 90 workers (2.0–3.2 h) + ~20 min setup + re-plays; ~44 windows × 5 arms per worker.

## Worker setup
Requirements: network to github.com (git fetch/push of the kit and per-worker branches), the dash.js 4.7.4 bundle already in the repo, Chromium (same binary/hash as R15's looks) with Playwright, mahimahi (`mm-delay`/`mm-link`), python3 + torch for `fcabr`, ≥ 6 GB disk. Clones are blob-limited: large data blobs are absent.
1. Clone the kit branch (blob-limited), `git checkout` the frozen R18 kit commit.
2. `pipeline/realdash14/materialize_r17.sh` fetches the pinned data files via `git cat-file -p HEAD:<path>` into `/home/user/r17data` (no index/worktree change); includes `tierR.json` + `tierR_windows.npz` and sha checks.
3. `realdash14/sealed_guard.py` runs first and aborts if any sealed stage path or `windows4_test` is present.
4. Verify frozen ML base (identity hashes) — done inside r18_run.sh.
## One worker, one slice
`bash pipeline/realdash14/r18_run.sh K N TIERDIR` (K = slice, N = workers, e.g. 45): sealed_guard → materialize → convert tier → play14 with `--slice K/N --lanes 4 --arms ml,dashjs_throughput,dashjs_bola,robustmpc,fugu --order-seed 18 --order-hash17 --order-hash-prefix 18: --push-branch claude/r18-K` (blind: RD14_BLIND=1; rows force-pushed by RowSync). Re-play: `R18_BR=r18H R18_REPLAY_LIST=replay_sessions.json bash ...`. Do not edit scripts during a run.
## Assembly / verdict
`python realdash14/r18_report.py --out DIR --n 45` (writes windows.json, scores.jsonl.gz, provenance.json, replay_sessions.json), then `r18_verdict.py --mode verify`, then `--mode unseal` once.
