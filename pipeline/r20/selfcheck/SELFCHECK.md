# R20 kit self-checks (builder session, 2026-11-13). Already-used data only; no R20 draw exists; never-read months not opened.

| check | command | result | file |
|---|---|---|---|
| sealed guard + R20 sealed-name check | `realdash14/sealed_guard.py`, `realdash14/r20_sealed_check.py` | clean | identity_and_guards.txt |
| ml = R19n, frozen trees (browser tables) | `realdash14/r20_identity.py --check-frozen`, `realdash14/r20_kit_identity.py --check-frozen` | FROZEN OK: ml 4c6f982e, r20 2b414315, r15 b92fedba (pensieve pending) | identity_and_guards.txt |
| ml = R19n and R15 in the simulator, bit-identical to committed dev rows | `/home/user/r20venv/bin/python3 -I r20/conf_r20.py preflight` (after `sh pipeline/r20/ops/sim_env.sh`) | TREES_OK; R15 8/8 SEL rows identical; R19n 20/20 and R15 20/20 R18-draw rows identical; r20b dev-row check skipped (no committed r20b dev rows) | sim_preflight.txt |
| harness: only decider14.py and session.py differ from R19 | `realdash14/r20_harness_check.py --check` | HARNESS_R20 MATCH | ../HARNESS_R20.json |
| warm-up leaves decisions unchanged | `realdash14/tests/test_r20_warmup.py --sessions 20` | 7,200 decisions (ml, r20, r15, robustmpc, fugu, bba): 0 differ; WARMUP_IDENTITY_OK | warmup_identity.txt |
| warm-up in the browser, before/after | r20_run.sh self-test, R19 windows 0 and 1, R20_WARMUP=0 vs 1 | robustmpc/fugu first decision 214-243 ms -> 15-44 ms; start-up gap to the other arms about 0.2 s -> 0.01-0.03 s | BROWSER_WARMUP.md |
| draw tool (synthetic) | `pipeline/r20/draw/test_draw20.py` | TEST_DRAW20_OK (guards incl. REGISTERED in a scratch clone, quotas, browser subset, restart, shortfall, reserve) | test_draw20.txt |
| draw refuses without registration | `draw20.py --go` | "refuses: pipeline/r20/REGISTERED is absent" | - |
| feasibility of the 8-month pool | `draw20.py --feasibility` | FEASIBLE (listings + R19 counts only) | ../draw/FEASIBILITY20.json |
| end-to-end blind local run, 7 arms (pensieve pending) | `R20_LOCALTEST=1 R20_IDS=[1,0] R20_LANES=2 sh pipeline/realdash14/r20_run.sh 0 1` | R20_RUN_DONE, 2/2 windows, 0 arm errors; rows blind (no summary), with candidate_overlay, env_hardware, warm-up timings, decision logs; pushed fast-forward to claude/r20-kit-localtest (1103eaf3) | branch claude/r20-kit-localtest |
| simulator wiring (synthetic 10-window draw) | `pipeline/r14/w3/r20/test_conf_r20.py --e2e` | UNIT_OK, E2E_OK (7 row keys x 10) | - |
| freeze manifest status | `pipeline/r20/make_freeze_manifest.py --status` | 238 files; missing only R20_PREREG.md (coordinator) and the pending pensieve arm | - |
