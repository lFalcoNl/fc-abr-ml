# RC-ABR v2 development log (TRAIN for the allocation, VALIDATION for everything else)

Every run and variant tried is listed, including those that lost.

## Pool and replay (CI run 37489500972)

Pool (pool.md, written before any v2 controller ran): the unused candidate scenarios are belgium_4g
bicycle (4 windows), foot (9), train (6) and norway_3g tram (107). By the committed thresholds all four
are "medium". All four, 126 windows, form the external test. None shares a recording with v1.

Replay: the v1 test windows were replayed with the extended metrics. The primary QoE of every
controller on every window reproduced the committed v1 rows exactly (replay_v1/report.md).

## v2_d1 (CI run 37489500972), spec real10_specs/v2_d1.json: per-state risk allocation

**Allocation on TRAIN: nothing to allocate.**
* Every start-level vector stalls on about 11% of played segments of the train windows. The train
  split holds 61 windows of norway_3g:car, where 44% of seconds are outages. So the stall constraint
  (3%) is infeasible on train, and the search kept v1's levels.
* Ignoring the constraint, QoE is flat in every cell for levels 6 to 18 (within 0.001). Lower levels
  only lose QoE: the calm cell at -6 gives -10.82 vs -8.90.

**Certification on VALIDATION.**
* CRC is feasible everywhere: the bound is 0.026 at the top level, below alpha 0.03.
* QoE rises with the level up to 7 and is flat above. At 7 and above, the chance constraint never
  binds; the planner's expected-QoE term decides.

**Result.**
* v2 = v2_uniform = v1, identical on every validation window: 4.926 pooled, 8/10 scenarios.
* Under a 2x optimistic forecast, the cells add almost nothing per session (2.686 vs 2.659 with cells
  off) or on the stream (4.405 vs 4.403).
* The online control still holds the stream at 3.4% stalls vs 9.9% for a fixed level.

**Conclusion: a negative result, reported.**
* Allocating the stall budget across player states gives no QoE on real data, because the risk level
  is not the binding lever. The learned forecaster's whole distribution drives the expected-QoE
  planner, and the stall constraint only matters when that distribution is wrong.
* This points to the lever that matters: keep the forecast distribution itself calibrated online.

**Next (v2_d2).** Online recalibration of every forecast quantile level by quantile tracking (Gibbs
and Candes per level; MultiQT of Ding, Gibbs and Tibshirani for the multi-level case). It is tested in
three conditions:
* as trained;
* 2x optimistic;
* 0.5x pessimistic.
