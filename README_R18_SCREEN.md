# R18 do-no-harm browser screen (kit)

Registered in DECISIONS.md 2026-11-06 21:52Z (+ 21:48Z correction) and 22:03Z. Candidates: A = `..._batch_brcal`, B = `..._batch_bf0.15_g1.5`; base R15 = `..._batch`.
Windows: `realdash14/lists/r18_screen200.json` = `random.Random(18).sample(<416 strict-slow windows of R16 PRIMARY>, 200)`, sorted by (week, i). The 416 are the 24 rp13 windows of
`screen_primary_meta.json` plus the 392 dev4 windows of `screen_primary_w4dev.json` (rp9 has none), in that order. Per-week list ids (raw, as `r17_screen_*`): `r18_screen200_{rp13,dev4}.json`
(id offsets for the order hash and the report: rp13 0, dev4 200000). Window ids in `r18_screen200.json`: `i` = raw list id, `gid` = i + offset.

## Worker (one line per slice and replay)
    RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r18_screen_run.sh SLICE NSLICES REP
SLICE in 0..NSLICES-1, REP in {0,1}. Arms ml (R15), ml_brcal (A), ml_f1 (B), dashjs_throughput, interleaved per window in the seeded order sha256("18s:<week>:<id+offset>:<REP>"), blind, `--lanes 4 --play-s 100`.
Pushes `claude/r18s-r<REP>-<SLICE>`; rows in `realdash14/runs/r18screen/r18s_<week>_r<REP>_<SLICE>.jsonl(.logs.jsonl.gz)`. A rerun of the same line resumes. Prints `R18S_DONE <week> ...` / `R18S_FAILED ...` per week.
`R18S_ARMS=ml,ml_f1,dashjs_throughput` (comma list) drops a candidate killed by the sim gate: only the labels in the list are configured and verified (frozen base + registered tree hash), and the
verdict must be given the same list with `--arms`.
Expected sessions: 200 windows x 4 arms x 2 reps = 1,600 in total (800 per replay); per slice about 1,600 / NSLICES (windows are assigned j % NSLICES within each week list; rp13 has 6 windows, dev4 194).
Run the same NSLICES for both replays (the verdict needs one value).

## Verdict (coordinator, after all rows are pushed)
    python3 realdash14/r18_screen_verdict.py --mode verify --nslices NSLICES --out /tmp/r18s_verify [--arms ...]
verify fetches every branch individually, records the tips, checks row_sha256, ML identity (config, tree_sha256, frozen_verified), failure classes and completeness; it prints NO outcome value.
It refuses on a missing (window, arm, rep), UNCLASSIFIED failure, identity failure, HARNESS failure with < 3 attempts (re-play pending), or > 2% ML first-rung mismatch.
    python3 realdash14/r18_screen_verdict.py --mode unseal --nslices NSLICES --out /tmp/r18s_final [--arms ...]
unseal is once-only (marker in OUT and ~/.r18s_unsealed), applies the registered statistics and prints per candidate PASS/FAIL and the CHOICE (largest rebuffer gain among passers, ties B then A, else frozen R15).

## Implementation notes / choices where the registration is silent
- HARNESS_PERSIST (>= 3 attempts) = complete case: that window-replay is dropped for that arm only; the per-window arm mean uses the remaining replay.
- ARM failure imputation uses the arms that played OK in that same window-replay: candidate -> worst per metric, R15 / Thr -> best per metric.
- Window-replays with an ML first-rung mismatch (<= 2% allowed) are left out of all arms.
- The Yin margin is 0.5% of |mean Yin of R15| (absolute value, so a negative mean cannot turn the tolerance into a required gain); the literal signed value is stored as `yin_margin_literal_signed`.
- Metrics: `rebuffer_ratio`, `vmaf_mean`, `yin_qoe_bitrate` of `score_rows.score_window`. One bootstrap draw matrix (B 4000, seed 18, recording-clustered) is shared by all metrics and candidates.
- Tests (synthetic, single process): `python3 -m pytest -c realdash14/pytest.ini realdash14/tests/test_r18_screen.py realdash14/tests/test_order_hash_suffix.py`. The git/log loader (`load_sessions`) is untested without real logs.
