# R19 browser kit (claude/r19-kit)

Modelled on `claude/r18-kit` 68a550b0. **The harness is byte-identical to R18's** (`realdash14/r19_harness_check.py` → `pipeline/r19/HARNESS_IDENTITY.json`: 27 files, sha256 equal to the same files at 68a550b0: page, arm rules, decision service, session proxy, driver, scorer path, setup scripts, pinned dash.js, `ml_env.sh`, ...). Nothing in `realdash14/` that existed in the R18 kit was changed; the R18 scripts are untouched and still present.

| R19 file | ported from | difference |
|---|---|---|
| `pipeline/r19/IDENTITY_R19.json` | `pipeline/r18/IDENTITY_R18.json` | one ML slot `ml` = R19n (config `r19n`, tree `4c6f982e…`), byte-copied from `pipeline/r19/freeze/r19n/IDENTITY_r19n.json`; no R15 browser slot |
| `realdash14/r19_identity.py` | `r18_identity.py` | accepts exactly the slot `ml`; refuses an R15 `ml` or any other slot |
| `pipeline/realdash14/r19_run.sh` | `r18_run.sh` | arms `ml,dashjs_throughput,dashjs_bola,robustmpc,fugu`; slice count N is the 2nd argument (60 planned); `--tag r19<R19_TAGX>_K`, order prefix `19:`, `--order-seed 19`, branches `claude/r19-K` (`R19_BR` = r19H re-plays, r19R reassigned), `RowSync` push every 4 windows (play14 unchanged), `R19_REPLAY_LIST`, launch-line sha checks `R19_DRAW19_*_SHA256`; TIERDIR default `pipeline/r19/draw` |
| `pipeline/realdash14/materialize_r19.sh` | `materialize_r17.sh` | extracts only the four `draw19.*` / `DRAW19.json` names (K2); the old R13/R9/dev4 window files are not fetched |
| `realdash14/r19_tier_convert.py` | `r18_tier_convert.py` | draw19 names, same checks |
| `realdash14/r19_report.py` | `r18_report.py` | prefixes r19/r19R/r19H, `realdash14/runs/r19/…`, identity table `IDENTITY_R19.json`, defaults `--n 60 --expect 6000`, verified-pair rule and `R19_DUP_POLICY` kept word for word |
| `realdash14/tests/test_r19_e2e.py`, `test_r19_tier_convert.py` | the R18 tests | report/identity/failure-class tests on a synthetic 40-window × 5-arm run behind a fake git source |

## Interface for the verdict code (written on claude/r19-prereg)
`python3 -I realdash14/r19_report.py --out DIR --n 60 --expect 6000 --draw-dir <dir with draw19.json + DRAW19.json + draw19_windows.sha256>` writes, in DIR: `windows.json` (per window: `i, name, recording, slice, source, stratum, month, arms{slot:{status, first_rung | cause,error,attempts}}`), `scores.jsonl.gz` (per window `{i, name, arms{slot: score}}`), `provenance.json` (the report provenance: `verdict_input` OK|REFUSED + `refusal_reasons`, `arms`, `identity_table`, `identity_table_sha256`, `draw_files_sha256`, `natural_slow_share`, `input_hashes`, `tips`, `row_sha256`, `env_values`, `classes`, `per_arm`, `causes`, `ml_first_rung`, `replay_sessions`, …) and `replay_sessions.json`. Same formats as R18 (`r18_verdict.py` reads these); `r19_verdict.py` is added to `input_hashes` automatically once it exists in the tree.

## Not done here (by design)
No draw exists and none was created: `pipeline/r19/draw/` is absent; `r19_run.sh` refuses until the four draw files are committed there at the freeze. The kit still carries the R18 draw (`pipeline/r18/draw`, development data) as in r18-kit. Verdict code, simulator, freeze commit and launch line are other steps (R19_PREREG §7).

## Tests
`cd realdash14 && python3 -I -m pytest -q tests/test_r19_e2e.py tests/test_r19_tier_convert.py` (synthetic, no browser). Browser e2e on a 2-window synthetic draw (two constant traces, `tests/make_synth_draw19.py`): `RD17_DATA=/tmp/d R19_SYNTHETIC=1 R19_SYNTHETIC_SRC=<synthetic dir> R19_PLAY_S=20 sh pipeline/realdash14/r19_run.sh 0 1` (no push; output `realdash14/runs/r19synth`).
