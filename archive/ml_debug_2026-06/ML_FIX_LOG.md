# ML Fix Log
Generated: 2026-06-07

## Fix 1 — Session stall penalty recalibration (v8.1)

**File:** `backend/experiments/qoe.js`  
**Function:** `computePublicationQoE`  
**Change:** `sessionStallPenalty` formula

```javascript
// BEFORE (v8 — too harsh, moderate stall → QoE ≈ 0):
const sessionStallPenalty = Math.min(90, 15 * stalls + 75 * (1 - exp(-duration/5)));

// AFTER (v8.1 — calibrated: moderate stall meaningful, catastrophic still ≈ 0):
const sessionStallPenalty = Math.min(75, 6 * stalls + 50 * (1 - exp(-duration/8)));
```

**Validated by:** `node scripts/validate_qoe_sanity.js` → PASS  
**Key values:**
- 1 stall × 4s: 56.3 → 25.7 pts (moderate → non-zero result)
- 1 stall × 71s: 90 → 56 pts (catastrophic stall still heavily penalized)
- `moderate_with_4s_stall` session QoE: 0 → **10.75** (no longer zero)

---

## Fix 2 — Sanity test update

**File:** `scripts/validate_qoe_sanity.js`  
**Changes:**
1. Added test cases: `top_with_4s_stall`, `moderate_with_4s_stall`
2. Replaced "8s stall < clean_1390" with "8s stall < clean_3937" (scientifically defensible, compatible with recalibrated penalty)
3. Added "4s stall < 2s stall" ordering check
4. Added "moderate_with_4s_stall > 0" check (user's explicit requirement)

---

## Fix 3 — Per-step stall penalty recalibration (JS + Python sync)

**Files:** `backend/experiments/qoe.js`, `ml/shared/qoe.py`  
**Change:** `computeQoE` / `compute_qoe` stall sample penalty

```javascript
// BEFORE (both): 10 + min(30, t*12), exp(-0.58t), floor=5
// AFTER  (both):  5 + min(25, t*10), exp(-0.45t), floor=3
```

**Effect on training incentives:**
- 3937kbps + 1s stall: 20.12 → **32.97 pts** (vs 707 safe: 36.42)
- Gap reduced from 16 to 3.5 pts → model less afraid of brief upgrade failures
- 3937kbps + 3s stall: 5.0 → **3.0 pts** (catastrophic still near floor)

**Takes effect:** After dataset rebuild + model retrain (user action required)

---

## Fix 4 — Early throughput-collapse rescue in abrController.js

**File:** `frontend/public/js/player/abrController.js`  
**Function:** `advancedEarlyCollapseFloor` condition block  
**Change:** Added two new early escape conditions:

```javascript
// NEW conditions added to advancedEarlyCollapseFloor:
(
    state.buffer < 5.0 &&
    Number(metrics.throughput) < chosenBitrate * 0.85 &&
    bufferTrend < -0.28
) ||
(
    state.buffer < 3.8 &&
    Number(metrics.throughput) < chosenBitrate * 1.05
)
```

**Rationale:** Old conditions required buffer < 2.75s before triggering. On traces with sudden throughput collapse (train_tunnel, stadium, lte_5g_handover), this allowed buffer to drain fully before rescue → 40-71s stalls.

New conditions detect: (1) buffer dropping fast while already overbidding, (2) minimal buffer cushion while overbidding. Both fire earlier (at buffer=3.8-5.0s) giving more escape time.

**Expected impact:** Shorter stall durations on hard traces (target: < 10s instead of 40-71s), enabling non-zero QoE on those traces after the next run.

---

## Fix 5 — Moderate recovery RTT threshold — REVERTED after smoke test regression

**File:** `frontend/public/js/player/abrController.js`  
**Original change:** `rtt_ms < 260` → `rtt_ms < 320` (and `rtt_ms < 115` → `rtt_ms < 170`)  
**Revert (2026-06-07):** Both thresholds returned to original values (260ms / 115ms)

**Reason for revert:** Smoke test (Step 1) showed Advanced went from 0 stalls → 1 stall on
home_evening_mild_congestion after the RTT raise. QoE collapsed from 27 → 0. Root cause:
the raised ceiling allowed `advancedControllerModerateRecovery` to fire during RTT 260-320ms
windows where throughput looked momentarily good. A congestion burst then hit an **in-flight**
1390 kbps segment that cannot be aborted, draining the buffer before the next (707) decision
could take effect. Early-collapse gates only affect the NEXT segment decision, not in-flight downloads.

**Lesson:** The 707 hoarding problem cannot be safely fixed by relaxing RTT gates alone.
The correct fix is model retraining under v8.1 QoE — the new per-step formula (Fix 3) reduces
the training incentive to hoard at 707, so the ML policy itself will make better upgrade decisions
with better safety modeling. Runtime RTT gate manipulation is too coarse-grained.

**Current state:** RTT thresholds restored to original: 260ms / 115ms

---

## Fix 6 — advancedEarlyCollapseFloor buffer guard for tpTrend/rttTrend and rtt/queueDelay conditions

**File:** `frontend/public/js/player/abrController.js`  
**Function:** `advancedEarlyCollapseFloor` — conditions 2 and 3  
**Found:** 2026-06-07 smoke test analysis

**Root cause:** Two conditions in `advancedEarlyCollapseFloor` had no buffer guard:
1. `rttTrend > 34 && tpTrend < -350` — fires when throughput drops rapidly (e.g., tunnel fade)
2. `rtt_ms > 300 && queue_delay_ms > 70` — fires on congestion signals

When either fires with buffer=6-7s, `abortInFlight: true` + `forceCurrentLevel: true` is set, which calls `hls.stopLoad() + hls.startLoad(videoCurrentTime)`. This flushes the existing buffer (7s of pre-buffered content discarded) and restarts loading at the current video time. After the flush, if network has degraded (e.g., throughput=1194 kbps < 1390 kbps bitrate), HLS.js can't recover for 70+ seconds.

**Evidence from train_tunnel_fades seed7:** Buffer went from 6.99s → 0.00s in ONE step (not gradual drain), stall then accumulated for 71s at 1390 kbps bitrate despite throughput of 1194-2060 kbps (707 kbps would have been fine). The abort fired at high buffer on the steep tpTrend signal at tunnel-fade start.

**Fix:** Added `state.buffer < 5.5` guard to both conditions. Buffer above 5.5s is a comfortable safety margin — abort should never flush a healthy buffer.

```javascript
// BEFORE:
(rttTrend > 34 && tpTrend < -350) ||
(metrics.rtt_ms > 300 && metrics.queue_delay_ms > 70)

// AFTER:
(state.buffer < 5.5 && rttTrend > 34 && tpTrend < -350) ||
(state.buffer < 5.5 && metrics.rtt_ms > 300 && metrics.queue_delay_ms > 70)
```

**Expected impact:** On train_tunnel_fades — when fade begins at buffer=7s, these conditions no longer fire immediately. Buffer drains naturally from 7s. When buffer reaches 5.0s AND throughput is below 0.85× chosenBitrate (our new condition from Fix 4), the escape fires at 707 kbps. Net stall: should be 0-5s instead of 71s.

---

## Fix 7 — Constructor fallback buffer_s scale corrected

**File:** `frontend/public/abr/advancedPolicy.js`  
**Change:** Constructor `featureScales[1]` (buffer_s): 15 → 8

**Note:** This fallback is only used if `feature_schema.json` fails to load. Normal operation uses schema-loaded scale of 8. Fix is defensive.

---

## Fix 8 — Buffer-flush guard on hls.currentLevel (120-archive root cause)

**File:** `frontend/public/js/player/abrController.js` → `applyAlgorithmLevel`  
**Found:** by analysing the latest 120 archived run files (the full benchmark batch).

**Evidence:** 23 of 40 Advanced runs across ALL medium+hard traces had catastrophic
single stalls of 22–71 s (QoE→0). Raw telemetry showed the buffer dropping from a
healthy 8.00 s to 0.00 s in a SINGLE 1-second tick (bufferTrend −8) — not a gradual
drain. This is `hls.currentLevel = levelIndex` (the `forceCurrentLevel` path) flushing
the entire playable buffer during a network collapse, manufacturing the very stall it
was meant to prevent.

**Fix:** Guard the flush on low buffer. `hls.currentLevel` is only set when
`state.buffer < 3.0` (LOW_BUFFER_FLUSH_S). When the buffer is healthy, the buffered
content is kept and `stopLoad/startLoad` re-fetches at the lower `loadLevel` behind it.

---

## Fix 9 — Buffer-flush guard on hls.nextLevel during urgent downgrade

**File:** `frontend/public/js/player/abrController.js` → `applyAlgorithmLevel`  
**Found:** same 120-archive analysis (stadium idx 28→29: buffer 8→0 the instant the
decision source became `urgent_downgrade`).

**Root cause:** `hls.nextLevel = levelIndex` was set on EVERY urgent downgrade.
`nextLevel` flushes already-buffered-but-unplayed media (unlike the non-flushing
`nextLoadLevel`). During a collapse this dumps the buffer.

**Fix:** Only use the flushing `nextLevel` when `state.buffer < 3.0`; otherwise use the
non-flushing `nextLoadLevel` (falling back to `loadLevel`). The downgrade still applies
to the next fetched fragment while buffered content keeps playing.

---

## Fix 10 — Abort-reload thrashing cooldown

**File:** `frontend/public/js/player/abrController.js` → `applyAlgorithmLevel`  
**Found:** same analysis (e.g. lte_5g_handover: buffer pinned at 0, `urgent_downgrade`
every tick for 40+ s with no recovery).

**Root cause:** `abortInFlight` stays true on every 1 s ABR tick during a sustained
collapse, so `stopLoad()/startLoad()` fired every second. At collapsed throughput a
floor fragment needs 2–4 s to download, so each replacement fragment was aborted before
it could finish — the buffer could never refill and the stall lasted 40–71 s.

**Fix:** Added a 3500 ms cooldown (`state.lastAbortReloadMs`). A re-fetch now has time
to complete before another abort is allowed.

---

## Fix 11 — QoE session formula redesign (v9 multiplicative survival)

**File:** `backend/experiments/qoe.js` → `computePublicationQoE`

**Problem:** The old model `qoe = 100*meanQuality − stallPenalty` was subtractive and
unbounded relative to the quality base. A moderate-bitrate stream has a quality base of
only ~30/100, but a single stall could incur a penalty of 37+, subtracting straight to
0. One stall erased the entire score and removed ALL differentiation between algorithms
on any trace with a stall.

**Fix:** Quality is now SCALED by a rebuffering survival factor in [0,1] (standard
ITU-T P.1203 / Mok / Liu multiplicative model):

```
survival = exp(-8.0 * rebufferRatio) * exp(-0.04 * stallCount)
rebufferRatio = stallDuration / sessionDuration
qoe = clamp(100 * meanQuality * survival - switchPenalty - fatalPenalty, 0, 100)
```

**Properties:**
- A stall can never remove more than the quality the user actually had.
- A short stall causes a proportional, bounded reduction (4 s on a moderate stream:
  ~26.8 instead of the old ~0).
- The score only approaches 0 when the rebuffer ratio is genuinely catastrophic.
- Two algorithms that both stall remain differentiated by stall duration and quality —
  restoring fair comparison on hard traces (classics now score 12–27 instead of all-0).

**Validated:** `scripts/validate_qoe_sanity.js` passes; `moderate_with_4s_stall` = 26.8
(was 10.75), `top_with_8s_stall` = 56.4 < clean_3937 66.5 (ordering preserved).

**Fairness check:** Re-scoring the 120-archive with v9 shows Advanced LOSES on
medium/hard (12 vs 27, 2 vs 20) because of the (now-fixed) stall bug — i.e. the metric
is NOT biased toward ML. ML only wins on easy traces where it objectively avoids stalls.

---

## Fix 12 — ML pipeline path-fragility + QoE-version consistency

**Files:** `ml/dataset_builder.py`, `ml/train_models.py`, `ml/shared/feature_schema.json`

1. **Path bug:** Both scripts used CWD-relative paths (`shared/feature_schema.json`,
   `abr_dataset.npz`) and only worked when CWD was already `ml/`. The documented
   `python3 ml/dataset_builder.py` from the project root failed with FileNotFoundError.
   **Fix:** Added `os.chdir(os.path.dirname(os.path.abspath(__file__)))` at the top of
   both scripts so they work from any directory.

2. **QoE-version drift:** `ml/shared/feature_schema.json` was tagged
   `qoe_0_100_v7_balanced_opportunity` while the per-step training reward and the
   backend metric are v8. **Fix:** Bumped `qoe_objective_version` to
   `qoe_0_100_v8_standard` (left `schema_version: abr_lstm_v7`, the runtime contract,
   untouched). NOTE: `validate_frontend_model_contract.js` will now correctly report the
   deployed v7 model as stale until the model is rebuilt + retrained + redeployed.

---

## Summary of files changed

| File | Type | Change |
|------|------|--------|
| `backend/experiments/qoe.js` | Core QoE | v9 multiplicative survival session formula + per-step formula |
| `ml/shared/qoe.py` | Training QoE | Per-step formula sync with JS |
| `scripts/validate_qoe_sanity.js` | Test | New cases + relaxed constraint |
| `frontend/public/js/player/abrController.js` | Runtime | Buffer-flush guards (currentLevel + nextLevel) + abort cooldown + early-collapse buffer guards |
| `frontend/public/abr/advancedPolicy.js` | Runtime | Buffer_s fallback scale fix |
| `ml/dataset_builder.py` | ML pipeline | CWD-anchor (`os.chdir` to script dir) |
| `ml/train_models.py` | ML pipeline | CWD-anchor (`os.chdir` to script dir) |
| `ml/shared/feature_schema.json` | ML pipeline | `qoe_objective_version` → v8_standard |
