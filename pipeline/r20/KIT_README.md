# R20 confirmatory kit (branch claude/r20-kit)

Built from `claude/r20-pilot-kit` 78932e52 by the kit builder session (brief: `origin/main:pipeline/r20/ops/KIT_BUILDER.md`, version 2). Nothing here has been drawn or run on R20 data. The never-read months were not opened. The only bucket access was the metadata LISTING of the pool months (`LISTING20.json`, object names, sizes and dates).

## 1. Arms (7 since pilot 3): `pipeline/r20/IDENTITY_R20.json`, tool `realdash14/r20_kit_identity.py`

Pilot 3 failed P7 in normal networks. By the rule fixed before it ran (DECISIONS 2026-11-13), R20b is dropped, and the confirmatory kit plays 7 arms. There is no candidate overlay: rows and the report provenance carry `candidate_overlay = null`. The identity tool still accepts a table with an `r20` slot, which the development pilots used (`pipeline/r20/pilot2`, `pilot3`, `r20p2_run.sh`, at their own commits).
| slot | arm | path in the browser |
|---|---|---|
| `ml` | R19n, unchanged (tree `4c6f982e…`) | `svc:ml_s<i%5>` (`RD14_FCABR_CONFIG=r19n`) |
| `r15` | frozen R15 N3c-B3 (tree `b92fedba…`), the same config and fcabr path as R18 | `svc:ml_r15_s<i%5>` |
| `dashjs_throughput`, `dashjs_bola` | dash.js 4.7.4 at defaults, native | unchanged from R19 |
| `robustmpc`, `fugu` | Puffer released code (pin 7694567) behind the C++ shim, released defaults | unchanged from R19 |
| `pensieve` | Pensieve: the released actor network and decision rule (hongzimao/pensieve@1120bb17), retrained once on our ladder (merged from `claude/r20-pensieve` 41da7bcd) | `svc:pensieve` (`decider14.PensieveSession`; no abandonment) |

**Pensieve.** Browser: `decider14.PensieveSession` with `pipeline/r14/pensieve20/pensieve20.py`. The actor is `pensieve_r19_actor.npz` (sha256 `8c4672d4…`, checked against `pensieve_r19_meta.json`). Decisions are sampled with a per-session RandomState(42), as the released server does. Before the clock it runs its own warm-up forward pass plus the generic R20 warm-up. `IDENTITY_R20.json` pins the adapter, model and meta sha256, and `r20_kit_identity.py --check-frozen` verifies them. Simulator: `pipeline/r20/pensieve/sim_adapter.py` (the `conf_r20.py` hook) runs `pipeline/r14/pensieve20/run_pensieve.py` over `cand15/run_screen2.py`, like the other comparator jobs. Its rows key is `pensieve` and `tree_sha256` is taken over the arm's files (`IDENTITY_R20_SIM.json`). The port, its training and the training-month disjointness are documented on the Pensieve branch (`PENSIEVE_PORT.md` in the coordinator's tree).

## 2. Harness warm-up for every arm (R19 audit major finding)
- `realdash14/decider14.py` with `RD14_WARMUP=1` (set by `r20_run.sh`): after the real session is built and before the handshake reply, a throwaway session of the same policy is built and makes one dummy decision (`WARMUP_BODY`). The session proxy waits for that reply before it starts Chromium, so all of this happens inside the 20 s unshaped warm-up of the link, before the player clock starts. For RobustMPC and Fugu, the throwaway's already started `puffer_adapter` process is handed to the real session. The real session still sends its own `new` command at its first decision (a fresh client, channel and algorithm), so its decisions are those of a cold session. The real session object is never called by the warm-up. Timings go into each row (`arms[slot].warmup`).
- `realdash14/session.py`: stores the handshake's warm-up timings as `harness_warmup`. When the reply is `{}`, nothing changes.
- **Offline proof** (`realdash14/tests/test_r20_warmup.py`; output `pipeline/r20/selfcheck/warmup_identity.txt`): the same synthetic closed-loop sessions are played cold and warm, each in a fresh process. Every reply is identical for ml, r20, r15, robustmpc, fugu and bba (the placeholder that the native arms open). First-decision latency, cold vs warm: robustmpc 167 → 2 ms, fugu 218 → 19 ms; ML arms about 9 ms either way.
- **Browser before/after** on 2 already-used R19 windows: `pipeline/r20/selfcheck/BROWSER_WARMUP.md`.
- `realdash14/r20_harness_check.py` → `pipeline/r20/HARNESS_R20.json`: of the 27 R19 harness files, only `decider14.py` and `session.py` differ, for the reasons listed there.

## 3. Draw: `pipeline/r20/draw/draw20.py` (NOT run)
- Pool = the R19 pool (2025-01 … 2026-10 without 2025-12) minus the R19 draw months, minus the R19 substitutes (none), minus 2025-08 (the R19 dry run), minus `EXCLUDED_MONTHS_R20.json`. That file holds 2025-03 and 2026-10, which the coordinator ruled used on 2026-11-13 because R19 preparation range-read 1 KB header prefixes of them (FRESH_DATA.md §7). This leaves **8 months, all of them drawn, with no reserve**. The month names appear only in the listing files.
- Parameters are in `DRAW20_PARAMS.json` (prereg V4): seed 20, 8 months, 0 reserves, simulator **4,000 slow + 4,000 normal**, browser **3,500 slow + 3,250 normal** (47,250 sessions, W = 44) (a subset: per month, the first windows of each stratum in hash order). Each month gets an equal quota; when a size does not divide by 8, the first months take one extra. KEEP_M is 60,000 (the natural slow share is still measured on the first 20,000).
- **Feasibility before the freeze** (`--feasibility` → `FEASIBILITY20.json`; file listings and R19 per-month counts only): all 8 months are expected to supply 500 slow + 500 normal windows within KEEP_M even at the lowest R19 slow share (estimate at least 1,836 slow per month). Verdict: FEASIBLE.
- Recording exclusion: the R18 draw (3,625 recordings) plus the R19 draw (5,139). Strata use `draw14.is_slow`, as in R19. The algorithm, reserve rule, restart rule and shortfall passes are R19's, imported from the sha-pinned `draw19.py`.
- Per month the draw takes the first quota of each stratum in hash order, which is R19's rule. The registered `draw14.enrich_select` cross-checks the selection (V4 strata are equal, 500 + 500 per month, so the cross-check covers the whole month quota).
- **Refuses** unless: `--go`; `pipeline/r20/REGISTERED` names a commit (`prereg_commit <sha>`, optional `tag <name>`) that exists, is an ancestor of HEAD and contains `pipeline/r20/R20_PREREG.md`, and `draw20.py` and `DRAW20_PARAMS.json` are byte-identical in that commit; the freeze manifest matches; `draw20.json` does not exist; the pinned `LISTING20.json` equals the live listing.
- Writes `DRAW20.json`, `draw20.json` (+ `.sha256`), `draw20_windows.npz` and `draw20_windows.sha256`.
- Test: `python3 -I pipeline/r20/draw/test_draw20.py` → `TEST_DRAW20_OK`. It is synthetic, uses seed 7 so the registered order is never computed, and runs the guard checks in a scratch clone.

## 4. Browser run: `pipeline/realdash14/r20_run.sh K W`
Blind (`RD14_BLIND=1`), resumable, with rows pushed fast-forward to `claude/r20-K`. Re-plays (`R20_BR=r20H R20_REPLAY_LIST=…`) go to `claude/r20H-K`, a reassigned slice (`R20_BR=r20R`) to `claude/r20R-K`. The launch-line shas `R20_DRAW20_JSON_SHA256` / `R20_DRAW20_NPZ_SHA256` are mandatory. The script also requires REGISTERED and a matching freeze manifest. Slices: `realdash14/r20_slices.py` splits the browser windows into W slices balanced by expected duration (deterministic greedy). The arm order per window is the seeded permutation of the sorted slots, seed sha256("20:" + list id). The player is `realdash14/play20.py` (one job = one window, all arms back to back on one lane; rows carry warm-up timings and per-decision logs of every decision-service arm). Self-test mode: `R20_LOCALTEST=1 R20_IDS=<R19 ids>` uses already-used R19 windows only.
- Completeness (blind, counts only): `realdash14/r20_complete.py --global --W 44 --arms <arms> --tier-json draw20.json --fetch [--replay-out pipeline/r20/ops/replay]`.
- Worker instructions: `pipeline/r20/ops/RUN_WORKER.md` (job line `R20 GO <kitsha> <jsonsha> <npzsha>`).

## 5. Simulator: `pipeline/r14/w3/r20/conf_r20.py`, 8 shards, rows only (blind)
See `pipeline/r20/ops/SIM_SHARD_R20.md` (job line `R20 SIM GO <kitsha> <jsonsha> <npzsha>`) and `pipeline/r20/IDENTITY_R20_SIM.json`.

## 6. Freeze manifest: `pipeline/r20/make_freeze_manifest.py`
Records the sha256 of every kit file: explicit groups plus every tracked file under fcabr, the puffer shim, dash.js, the R20 simulator directory and the Pensieve directory. `--status` lists what is still missing. The kit is final only when the R20 prereg is in the tree (`pipeline/r20/R20_PREREG.md`), pensieve is no longer pending, and `--check` prints `FREEZE_MANIFEST MATCH`.

## 7. Self-checks run by the builder: `pipeline/r20/selfcheck/`
See `SELFCHECK.md` there: ml identity vs R19n, the sealed guard, the draw test, warm-up identity, browser before/after, and the end-to-end blind local run of R19 windows to `claude/r20-kit-localtest`.

## 8. Coordinator steps (not done here)
Prereg section 13 sets the order. Independent review of the freeze candidate → the freeze commit (prereg + kit + FREEZE_MANIFEST.json in one tree, `--check` MATCH) → tag and push it → write `pipeline/r20/REGISTERED` naming that commit (`prereg_commit <sha>`, optional `tag <name>`) → `draw20.py --go` → commit the four draw outputs (data-only commit) → `R20 GO` / `R20 SIM GO`. `draw20.py` checks no FROZEN marker; it requires REGISTERED. That commit must hold draw20.py, DRAW20_PARAMS.json, FREEZE_MANIFEST.json, EXCLUDED_MONTHS_R20.json, LISTING20.json and R20_PREREG.md byte-identical to the tree that draws, plus a matching manifest and the live listing.
