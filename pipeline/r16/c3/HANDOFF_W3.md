# R16 C3 -> W3: cells 13-14 (startup feasibility cap)

Registered before any run: `pipeline/r16/c3/LEDGER_C3.jsonl` (564d3c81). Diagnosis: `STARTUP_DIAG.md`.

## Cells (fcabr configs, same browser-proxy screen as cells 11-12: `r16/run_fcabr_fid.py --fidelity PROFILE screen --config NAME`)

| cell | fcabr --config | beta | k_max |
|---|---|---|---|
| c13_C3a_scap1_k3 | `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch_scap1_k3` | 1.0 | 3 |
| c14_C3b_scap0.8_k3 | `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch_scap0.8_k3` | 0.8 | 3 |

Reference cell: c01 (frozen R15, `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`).

## Mechanism
Decisions k = 1..3 only: rho_min = min over completed downloads of size_kbit / time_s; the new segment's rung is
capped at max{r : size_kbit(r, k) <= beta * rho_min * buffer_s} (0 if none) by masking the batch planner's value
table (fastSwitch on and off). Forecaster, risk, search, fastSwitch record and k > 3 unchanged.

## Code (fcabr, on claude/r16-c3)
- `pipeline/r14/fcabr/fcabr/variants/startup_cap.py` (subpackage: the frozen manifest hashes only top-level fcabr/*.py, so tree b92fedba is unchanged; `frozen.verify(base) == []`).
- overlays: `fcabr/variants/configs/startup_cap/<name>.json` (own subdirectory, so C2's `configs/*.json` glob/tests are untouched).
- `variants/__init__.py` is byte-identical to C2's (clean merge).
- off (beta null or k_max 0) builds the plain BatchSearch controller; the wrapped path with a cap that never binds is decision- and value-identical (tests).
- tests: `tests/test_startup_cap.py` (7 tests). On W6's tree 6aed3a6f + C3: 110 passed / 27 skipped (unpublished weights). On C2's cbeea939 tree + C3: browser_risk + startup_cap tests 12/12 pass (the other failures there are missing f100 weights, identical without C3).

## Hooking into the screen
C2's `fcabr/pipeline/screen.py` (cbeea939) imports `fcabr.variants.browser_risk.build_named`. Change that one import to
`from fcabr.variants.startup_cap import build_named`: it resolves C3 names and hands every other name to
browser_risk.build_named (C2 names, plain names unchanged). `startup_cap.tree_sha256(name)` follows C2's identity rule.

## Kill rule (as registered; judged on calib300 half B vs c01, each cell separately)
(i) paired mean startup stall s per slow window (stalls with playhead < 8 s) C3 - R15 >= 0 -> kill;
(ii) pooled mean VMAF (B, slow+normal) loss > 0.05 -> kill; guard: total slow rebuffer ratio on B worse than R15 by more
than its paired SE -> kill. Please report A too (C3 fits nothing on A).

## Descriptive only (not a kill input): where the cap binds on R15's own logged browser decisions (`results/cap_binding.json`)
| half/stratum | beta | decisions bound / all | windows bound | startup stall s in bound windows / all |
|---|---|---|---|---|
| A slow | 1.0 | 22 / 303 | 16 / 101 | 7.85 / 13.98 |
| A slow | 0.8 | 60 / 303 | 34 / 101 | 11.92 / 13.98 |
| B slow | 1.0 | 27 / 297 | 18 / 99 | 5.86 / 22.98 |
| B slow | 0.8 | 50 / 297 | 34 / 99 | 10.64 / 22.98 |
| A normal | 1.0 / 0.8 | 3 / 147, 5 / 147 | 2, 3 / 49 | 0 |
| B normal | both | 0 / 153 | 0 / 51 | 0 |

## UPDATE: stopped early, cells 13-14 withdrawn (LEDGER_C3 'stop_early')
The coordinator / R16-V note (half B is not clean; noise floor ~0.0011 in the ML-Thr rebuffer margin) led to a
ceiling check: removing ALL startup stall in the windows where the cap binds would gain 0.0006-0.0012 in slow
rebuffer ratio (sessions ~101 s), which is at or below the floor at its 100% bound. Not run. The code stays off by default.
