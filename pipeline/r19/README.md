# pipeline/r19: R19 startup fix, simulator development check

Spec: DECISIONS.md "2026-11-08 R19 startup fix" and "R19 development loop policy". Data: the R18 draw (development data). Nothing here is evidence.

| file | what |
|---|---|
| `../r14/fcabr/fcabr/variants/startup_abandon.py`, `configs/startabn/r19a.json` | variant r19a = R15 + dash.js AbandonRequestsRule on segment 0 only (tree sha in `R15_UNCHANGED.json`) |
| `../r14/fcabr/tests/test_startup_abandon.py` | unit tests (segment 0 equals the dashjs14 rule; later requests and decisions equal R15's) |
| `r19_sim.py` | `windows`, `repro` (20-window bit-identity check of R15 and the 4 comparators against the R18 rows), `ml VARIANT` (4000 windows, 4 shards) |
| `score_r19.py VARIANT` | analysis14 gate (B 10000, seed 14050), 80-cell cross-check, paired variant-R15, PASS criterion; writes `SIMCHECK_R19<x>.md/.json` |
| `diagnose_r19.py VARIANT` | loss decomposition on the changed windows |
| `REPRO20.json`, `R15_UNCHANGED.json`, `SIMCHECK_R19a.*`, `DIAGNOSIS_R19a.json`, `results/r19a/` | outputs of iteration R19a |
| `FIXB_NOTES.md` | browser first-frame latency (code investigation) and the browser form of fix A |

Next iteration (new variant `r19b` registered in `fcabr/variants/named.py`): `python3 -I r19_sim.py ml r19b && python3 -I score_r19.py r19b && python3 -I diagnose_r19.py r19b`. Comparator and R15 rows are the R18 rows
(branches `r18-sim-s0..s3`, extract `pipeline/r14/w3/cand15/runs/m/conf_r18_none_j0` to `R19_R18ROWS`).

Environment used (the dev box's pins): python 3.13.18, numpy 2.5.3, scipy 1.18.1, pandas 3.0.5, torch 2.15.0+cpu, itu-p1203 @124b07dc, apt `libyaml-cpp-dev nlohmann-json3-dev` (Puffer adapter build),
sparse worktrees of c505f86f at `/home/user/fc-abr` and 87099187 at `/home/user/fc-abr-fable` (without the `*_runs` dirs; `pipeline/p9_runs/draw_rp9.json` added), `r16/puffer_models16.py /home/user/fc-abr-fable`,
`python3 pipeline/r14/released14.py build` in the fable tree, `pipeline/r14/x1/` from `claude/r18-simscore`, `pipeline/r14/w3` from `claude/r18-simscore`, `FCABR_PATH` = this checkout's `pipeline/r14/fcabr`.
