# R17 F1/F2 identity (before any run)

Code: `claude/r17-variants` 7a0b510a, `fcabr/variants/buffer_floor.py` + `configs/floor/r17_f{1,2}.json`.
Base: `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`, tree b92fedba,
`fcabr.frozen.verify(base) == []`.

| variant | b_f | g | threshold | named.tree_sha256 |
|---|---|---|---|---|
| `..._batch_bf0.15_g1.5` (F1) | 0.15 s | 1.5 | 547.5 kb/s | 423c7f6315ac77e396ed1fc51c0d3bc164a5781b0389141cb34a53f99edf5e2e |
| `..._batch_bf0.3_g2.0` (F2) | 0.30 s | 2.0 | 730 kb/s | a6d971d5ab82aafc4324598d692bd707b80e3f2a7518da4edd6feb02e87c2e98 |

## R17_PREREG Amendment 1 G5 -> fcabr (exact equivalents)

- **Low quantile = forecaster P20.** `Forecast.rates[TAUS == 0.2, j]`, j = the 2-s grid horizon (the mean capacity
  over the next segment): the calibrated P20 the planner itself uses at that decision.
- **Condition P20 < g x bitrate of ladder rung index 1 (0-based).** `ladder_kbps[1]` of `fcabr/data/media.json` =
  365 kb/s, so F1 fires when P20 < 547.5 kb/s and F2 when P20 < 730 kb/s. Evaluated once per decision
  (`FloorCondition.scenarios`).
- **Stall rule.** While the condition holds, every rollout request of the batch search counts buffer below b_f as
  stall: the stall terms (download and quality-change dead time) use `max(0, buf - b_f)` instead of `buf`. The
  predicted buffer itself and every other part of the player model are unchanged. When the condition is false the
  base batch search runs, so the decision is the base's bit for bit.
- **Drop: rung 0 in the action set, no downswitch limit or hold, every decision after segment 0.** This already holds
  in the base, so the variant changes nothing here:
  - the first step of the search values every rung 0..7 (`batch_search.values`: `first = np.tile(np.arange(n), ...)`);
    the jump limit applies only to continuations inside the rollout;
  - the pick is over all rungs (`planner.choose`), and the controller applies it unchanged;
  - the only refusal is dash.js ABANDON_LOAD, which refuses increases only (`rung > last`); `abandon.rule` is
    `never`, so it is never armed.
- **Segment 0.** It stays the base's fixed rung (`Controller.first_rung()` = `player.first_rung` = 2; the decider
  answers segment 0 without the planner).
