# fcabr architecture (R15 codebase)

One `Controller` per session. At each new segment it observes, forecasts, turns the forecast into scenarios, searches
them on a model of the player, and returns a rung. Each stage is a module with a narrow typed interface, and the
configuration selects its implementation. An R15 lever is therefore a new class plus a registry entry plus a config
value; with the lever off, decisions are bit-identical to the R14 pick.

```
 Observation ──► state.History ──► forecaster ──► risk ──► planner (objective) ──► rung
 (buffer, last        (downloads)     Forecast     scenarios   Search on
  rung, download)                     (calibrated  + combine   player_model
                                       quantiles)              per scenario
                         │                                        │
                         └──► abandon (learned / never) ◄─────────┘ (the model fetches new segments under it)
 controller: wiring + session record (own rungs, ABANDON_LOAD mirror, fastSwitch bookkeeping)
 adapters:   SimPolicy (sim15), BrowserSession / DeciderSession (browser decider)
```

| module | role | interface | selected by |
|---|---|---|---|
| `config.py` | one frozen `Config` (player, forecast, abandon, risk, objective, planner), JSON with content sha256 and pinned file hashes; refuses mismatched forecaster/calibration pairings | `load_config`, `forecaster_tag` | the config file |
| `state.py` | what the player observes | `Observation`, `Download`, `History` | (none) |
| `forecaster.py` | session features, quantile network, calibration map | `Forecaster.forecast(History) -> Forecast`; `build_forecaster(cfg, seed)` | `forecast.model` (tagged weights), `forecast.calibration`, `forecast.calibration_mode` |
| `risk.py` | scenarios from the forecast and aggregation of their values | `RiskModel.scenarios(Forecast)`, `RiskModel.combine(values)`; `RISK_MODELS`, `build_risk` | `risk.model` (`quantile_paths`; R15 N1' `trajectory_paths`) |
| `player_model.py` | dash.js 4.7.4 on a capacity path (buffer targets, ABANDON_LOAD, fastSwitch, 0.36-s dead time, abandonment cost) | `PlayerModel.advance(ModelState, rung)`, `decision_state` | `player.*` |
| `objective.py` | the value of a rollout (shown VMAF, stall price, terminal value) | `Objective.path_value`, `Objective.score`; `OBJECTIVES`, `build_objective` | `objective.model` (`vmaf_stall`) |
| `batch_search.py` | the same search vectorised over paths x first rungs (bit-identical; beam 1, never-abandon, vmaf_stall) | `BatchSearch.values(paths, rtt, state)` | `planner.engine = batch` |
| `planner.py` | receding-horizon search (beam, jumps), pick; decision levers N3 (fastSwitch on/off per request) and N3c (switch cost per dB of \|dSSIM\|, `SwitchTable`) | `Search.values(state)`, `plan(models, state, cfg, objective, risk, switch_cost) -> Plan` (rung, fast_switch), `choose` | `planner.*` (`fast_switch_action`, `switch_cost_per_db`, `switch_table`: absent = off, so earlier configs keep their hash) |
| `abandon.py` | abandonment rule (trigger network + guards; or never) in whole-download and stepwise forms | `AbandonRule.fetch / start / check`; `build_abandon` | `abandon.rule` |
| `ttp.py` | transfer time along a capacity path | `CapacityPath`, `deliver`, `transfer_time` | (none) |
| `controller.py` | wiring and the per-session record | `Controller.reset / first_rung / decide(Observation)` | (none) |
| `adapters.py` | the simulator and browser-decider surfaces | `SimPolicy`, `BrowserSession`, `DeciderSession` | (none) |
| `frozen.py` | freeze manifests (code + config + data + models); refuses retired forecasters (g8c) | `write`, `verify` | (none) |

## Adding an R15 lever

1. Put the mechanism in the module that owns it. For example, a confidence-aware fallback is a `RiskModel` in
   `risk.py`, or a planner variant in `planner.py`. A retrained forecaster is new tagged weights plus its own map,
   exported with `tools/export_models.py --tag`.
2. Add the config fields it needs, with values that leave the R14 pick unchanged. Register the class in the
   module's registry.
3. Add a config in `tools/make_config.py`. Its base is `srch_abm_rqbins1_never_j2_k76_f100`, the R14 pick.
4. Write unit tests for the mechanism. Re-run the off-path checks:
   - `tests/equivalence/fast_sel.py --imod --rows <W3 f100k76 rows>`: the R14 pick, bit-identical;
   - `tests/equivalence/browser_parity.py`.
   W3 screens the lever on its own rows; once W3 accepts it, `run_sel.py`/`fast_sel.py` against W3's rows of the
   accepted variant proves the port.
5. Run `ruff check .`, `black --check .`, `mypy` (strict) and `pytest`.

## Invariants

- No globals, environment variables or evaluation definitions are read at decision time. Everything comes from the
  configuration and the observation.
- Weights and calibration maps carry the tag of the forecaster they belong to. A mismatched pairing is refused, and
  so is freezing a retired forecaster.
- The simulator and the browser call the same `Controller`. The adapters only translate inputs.

## Latency

`tests/equivalence/latency.py` measures one decision as sim15 does (`decide_s`). It uses W3's 20 held-out windows
(`eval_E`, train6), one core and one thread, with the CPU idle:

| config | engine | p99 | median | max |
|---|---|---|---|---|
| `srch_abm_rqbins1_never_j2_k76_f100` (R14 pick, 3 paths) | scalar | 14.9 ms | 7.6 ms | 20.4 ms |
| `..._traj16` (N1', 16 paths) | batch | 20.3 ms | 8.3 ms | 32.4 ms |
| `srch_abm_rqbins1_never_j2_k76_r150` (R15-0 pick) | scalar | 16.1 ms | 8.4 ms | 24.7 ms |
| `..._r150_fs_swk9.7_rdk0.000529_swr` (N8: fastSwitch on/off = two searches) | scalar | 40.8 ms | 23.8 ms | 45.9 ms |
| `..._r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126` (N3c-B3, R15 candidate) | scalar | 47.3 ms | 23.9 ms | 64.2 ms |
| `..._tbk0.000126_batch` (same decisions) | batch | 25.3 ms | 11.0 ms | 37.9 ms |

Under load (`latency_load.py 4`: four lanes in parallel, one per core, pooled): N3c-B3 scalar p99 41.9 ms (lanes
39.2-44.5), batch p99 29.5 ms (lanes 25.4-34.9).

W3's experimental `srch_traj` 16 on the same windows: p99 113 ms.
