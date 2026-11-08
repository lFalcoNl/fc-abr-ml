# Freeze-ready packages (DECISIONS 2026-11-08 10:55): R19f (selection rule) and R19m_c3 (override option)

Both are fcabr variants on the frozen R15 config (`srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`, tree b92fedba, unchanged: `R15_UNCHANGED.json` in each folder).
Per variant folder: `PACKAGE.json` (tree sha, overlay chain with sha256 of every overlay and family module, browser loading), `variant_config.json` (the exact overlay),
`R15_UNCHANGED.json`, `IDENTITY_<variant>.json` (slots ml = variant, ml_r15 = frozen R15; `python realdash14/r18_identity.py --check-frozen --file ...` prints FROZEN OK).

| | R19f | R19m_c3 |
|---|---|---|
| what | R15 + ramp: scenario weights (0.2,0.3,0.5) for k<=8 when the first-download goodput > 1.5 x top rung | R19f's levers (ramp weights + first-step switch cost waived while on the start rung) also triggered by the forecaster's capacity read > 3 x top, only if the first download >= 6000 kbps |
| module / overlay | `ramp_risk.py`, `configs/ramp/r19f.json` | `startup_capacity_guard.py`, `configs/startcapg/r19m_c3.json` |
| tree sha256 | see PACKAGE.json (`bbf0fb9ed954...`) | `413d46dde20e...` |
| abandonment | "never" (R15) | "never" (R15) |
| Fix A (segment 0 abandon) | none | none |
