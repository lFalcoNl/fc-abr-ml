# R16 C4: low-buffer refill rule (stopping low-rung starvation on slow links)

I registered this first: `LEDGER_C4.jsonl` at d1ddf3a8, before any implementation or run.

- **Data:** burned calib300 only (claude/r14-w1-calib-0..21, frozen R15 ML, dff65713 kit), slow stratum, 200 windows. Stall causes are W1's `realdash14/stall_diag.diagnose`.
- **Split:** W3 `r16/calib300_split.json`.
- **Not read:** no CONF, reserve_fresh, holdout500 or stageB500 rows.

## 1. What the starving windows look like (`CHARACTERISE.json`, `tools/characterise.py`)

**Starving windows** are those with ML cause-(f) ≥ 1 s. There are 14: 6 in half A and 8 in half B. They hold 128.6 s of the ML's 131.4 s of cause-(f) stall.

Two of them (3153, 1826, both ~100 kbit/s) are at rung 0 throughout for all three arms, and all three stall about equally there. That stall is unavoidable and outside this candidate's reach. The ML-specific excess is in the others: 4704, 4205, 5361, 2998, 2788, 4351, 523, 5105, …

**Per-window means over the starving windows** (playing, k ≥ 4):

| | ML | Thr | BOLA |
|---|---|---|---|
| stall s / window | 12.25 | 9.78 | 8.95 |
| cause-(f) s / window | 9.19 | 7.54 | 6.89 |
| share of segments at rung 0 | 0.32 | 0.69 | 0.74 |
| share at rung 1–2 | 0.59 | 0.24 | 0.19 |
| buffer at load, median (s) | 2.67 | 5.44 | 5.81 |
| loads with buffer < 1 s | 39% | 21% | 19% |

**Why the ML does not drop to rung 0 or build buffer.** I replayed the logged /decide inputs through the frozen R15 controller; 730/735 decisions are identical.

- The planner keeps rung 1 when about one segment is buffered. Its rollout predicts the 2 s segment arrives just in time. Rung 1 is worth ~77 VMAF-objective points more than rung 0, so a zero-margin plan wins.
- On A-slow decisions with buffer < 4 s on rung ≥ 1, the request's delivered throughput (bytes·8 / (end − start)) is below the forecast P20 capacity **48%** of the time (B: 50%).
  - **Correction (LEDGER_C4, 12:25Z, before any screen result; R16-V check):** this is **not** a browser effect. The throughput includes RTT and request overhead, and the P20 is pure capacity. The plain sim transport on the same requests is below P20 44% (A) / 46% (B). With the planner's transfer model (RTT included), exceedance is browser .19/.21 vs sim .17/.21, close to nominal. The premise "P20 behaves like a median in the browser" is withdrawn.
- So the buffer never refills, and every shortfall plus Chrome's ~0.1 s early trigger becomes a stall.
- Example, window 4704 (mean 376 kbit/s): for k = 17..40 the ML sits at buffer ≈ 2.1 s on rung 1 (365 kbit/s), delivering ~300 kbit/s while its P20 reads 330–470. Over the same stretch Thr and BOLA run rung 0 with ~5 s buffered.
- Of the decisions that requested the awaited segment of a cause-(f) stall, 97% had buffer < 4 s (median 2.11 s).

## 2. Mechanism (one rule, two parameter values)

While playing with buffer < **B**, a rung r ≥ 1 is admissible only if its segment would refill the buffer under a browser-debiased P20:

`size_kbit(k, r) · (1 + m) ≤ P20_2s(k) · 2 s`

- P20_2s(k) is the planner's own calibrated forecast at that decision: the 0.2-quantile of mean capacity over the 2 s grid horizon.
- Rung 0 is always admissible.
- Inadmissible rungs get value −1e12 in the risk model's `combine`. That happens before fastSwitch on/off and the switch cost, so the planner still chooses among the admissible rungs, and the controller's record (replacement chain, ABANDON_LOAD mirror, log) follows the rung actually chosen.
- The rule does nothing at startup (not playing) or with buffer ≥ B.

**Parameters**
- **B = 4.0 s** (two segments), fixed from the characterisation.
- **m = 0.20**, fitted on half A only by the registered rule `m = 1/Q20(delivered/P20) − 1`, rounded to 0.05. Q20 = 0.850 gives m_raw 0.176, so m = 0.20. Half B, for reference only: Q20 = 0.832. See `FIT_MARGIN.json`.
- **m = 0** is the registered ablation (raw P20).
- **After the correction:** m = 0.20 mainly stands in for the RTT and overhead that the rule's own comparison leaves out (size vs P20 × segment). It is not a browser debias, and m = 0 does not isolate a browser effect. The rule therefore acts in the plain sim too: it is a refill-margin rule, not a browser fix. Mechanism and values are unchanged as registered. W3 scores c15/c16 with and without the fidelity profile.

**Open-loop firing preview** (`PREVIEW.json`): logged inputs, decisions only, no outcomes. Share of decisions lowered:

| | A slow | B slow | starving | A normal | B normal |
|---|---|---|---|---|---|
| c15 (m 0.2) | 5.2% | 5.1% | 19.7% | 0.1% | 0.3% |
| c16 (m 0) | 3.1% | 3.3% | 12.0% | 0.0% | 0.3% |

The rule almost never touches normal windows, so any VMAF cost is confined to slow windows.

## 3. Kill rule (registered)

Each cell is run under W3's browser-proxy evaluator: sim15 + the R16 fitted fidelity profile, on the same members as c01. A cell is killed if **any** of these holds:

1. **No stall gain on the starving windows.** Summed ML stall seconds over the 14 starving calib300 windows are not lower than c01 R15's on half A, or not lower on half B. A gain is required on both halves.
2. **VMAF loss.** Pooled SEL vmaf_mean is more than 0.1 VMAF below c01's.
3. **Other tests lost.** Any of the other 9 primaries is not Holm-rejected on SEL, or the secondary is not ok.

Report the Thr-rebuffer z vs c01 as well (target ≥ 3). C4 makes no browser look.

## 4. Package and handoff

- **fcabr:** `pipeline/r14/fcabr/fcabr/variants/refill.py`.
  - Off by default: `buffer_s ≤ 0` returns the plain base controller.
  - It is a subpackage, which the frozen manifest does not hash, so frozen tree b92fedba is unchanged (`verify(BASE) == []` in the test).
  - Overlays: `variants/configs/c4_c15_rfB4_m0.2.json` and `c4_c16_rfB4_m0.json`.
- **Unit test:** `pipeline/r14/fcabr/tests/test_refill.py`, 6 passed. It checks:
  - off is bit-identical, both plain and wrapped with B = 0 (decisions and values);
  - on, only admissible rungs are chosen and the mask matches the rule;
  - the rule binds on a link around rung 1;
  - m = 0 is weaker than m = 0.2;
  - the shipped overlays load;
  - the frozen tree is unchanged.

  With the variant copied into the W6 tree (6aed3a6f), the full suite gave 105 passed, 27 skipped.
- **Config names:**
  - C15 = `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch_rfB4_m0.2`
  - C16 = `..._batch_rfB4_m0`
- **W3 sim port:** `port/c4_port.patch` applies cleanly (`git apply --check`) to claude/r14-w3 548ca373.
  - Files: cand15/candidate15.py (levers `srch_rf_B`, `srch_rf_m`, mask computed from the same `np.exp(table)*lvl` that `scenario_traces` receives, segment sizes from `self.sizes`), search15/srch15.py (`rf_ok` mask on comb and c_off before the fs merge, swk and hys, like fcabr), cand15/run15.py (run key `_rfB4_m0.2`).
  - The patch is inert when the levers are absent: every new path is guarded by `"srch_rf_B" in self.lv` or `rf_ok is None`.
  - Cells: `port/variants16_cells/c15_R15_rfB4_m0.2.json` and `c16_R15_rfB4_m0.json`, with `port/cells_c4.json` entries to append to `r16/cells16.json`.
- **Not run here:** W3's SEL bit-identity preflight (runner16.sh) and any SEL or calib outcome. The pinned main, fable and fcabr worktrees plus the SEL npz did not fit this session's disk allowance. runner16.sh's own preflight (c01 on 8 SEL windows = committed rows) covers the patched tree.

## Data hygiene
- My scratch extraction of W1's `realdash14` (git archive, for `stall_diag.py` / `score_rows.py`) contained `stagedata/{reserve_fresh,holdout500,stageB500}*` and `results/stage/reserve_fresh`. No C4 script opened them: the inputs are the calib logs dir, the split file and those two modules. I deleted them at 12:24Z.

## Caveats
- The open-loop preview cannot show the closed-loop effect: building buffer at rung 0 later frees rung 1. Only the evaluator can measure stalls and VMAF.
- The browser-faithful sim must reproduce the P20 shortfall for this to show up in simulation. If the fitted profile under-reproduces it, the sim gain will understate the browser gain, and kill rule (i) may fire for that reason.
- Half B's starving windows (8) include 4704. A and B were both characterised, but only m was fitted, and only on A.
