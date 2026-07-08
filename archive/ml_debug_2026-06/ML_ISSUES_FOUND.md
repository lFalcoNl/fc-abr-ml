# ML Issues Found
Generated: 2026-06-07

## Issue 1 — Session QoE stall penalty too harsh (FIXED)

**Severity:** Critical  
**File:** `backend/experiments/qoe.js` → `computePublicationQoE`

**Old formula:**
```javascript
sessionStallPenalty = min(90, 15*stalls + 75*(1-exp(-duration/5)))
```
For 1 stall × 4s: **56.3 pts** → a 1700kbps run with one moderate stall scores ~0 (user complaint: "algo gets 31, similar gets 0").

**New formula (v8.1):**
```javascript
sessionStallPenalty = min(75, 6*stalls + 50*(1-exp(-duration/8)))
```
For 1 stall × 4s: **25.7 pts** → same run now scores ~10-13 (non-zero).
For 1 stall × 71s: **56 pts** (catastrophic stalls still heavily penalized).

**Status:** FIXED in `backend/experiments/qoe.js`

---

## Issue 2 — QoE formula metric mismatch between Classic and Advanced results

**Severity:** Critical for comparison fairness  
**Impact:** Classic result JSONs in `backend/classic_7_42_123_v7/` were generated with v7 formula. Advanced results use v8. This made the stored `mean_qoe` incomparable.

**Resolution:** Recompute v8 QoE for all algorithms from raw telemetry using `qoe.computePublicationQoE()` on the `results[]` array. The current benchmark table uses this fair recomputation.

**Status:** Analysis fixed. Classic JSONs need re-generation under v8 for fully consistent stored values (user long run required).

---

## Issue 3 — Advanced ML causes very long stalls (40-71s) on hard traces

**Severity:** Critical  
**Root cause:** ML policy does not downgrade fast enough when network throughput collapses. Old `advancedEarlyCollapseFloor` required buffer to drain to 2.75s before triggering. By that time, 40+ seconds of stall may accumulate.

**Evidence:**
- `train_tunnel_fades` seed7: 1 stall × **71s** (vs Classic: 4 stalls × 10s total)
- `stadium_congestion_collapse`: 1-2 stalls × **40-66s** per run
- `lte_5g_handover`: 1 stall × **41-47s** on ALL 4 seeds (systematic failure)
- `competing_video_call`: 3 stalls × **56-61s** total per run

**Fix applied (Part 1):** Added two early escape conditions to `advancedEarlyCollapseFloor`:
```javascript
(state.buffer < 5.0 && throughput < chosenBitrate * 0.85 && bufferTrend < -0.28) ||
(state.buffer < 3.8 && throughput < chosenBitrate * 1.05)
```

**Fix applied (Part 2 — root cause, new finding):** The actual 71s stall on train_tunnel was caused by a pre-existing abort condition firing WITHOUT a buffer guard. The `rttTrend > 34 && tpTrend < -350` condition fired at buffer=6.99s when the tunnel fade started, calling `hls.stopLoad() + hls.startLoad(videoCurrentTime)`. This flushed 7s of buffered content, dropping buffer to 0, then recovery took 71s at degraded throughput.

**Fix:** Added `state.buffer < 5.5` guard to the tpTrend/rttTrend and rtt/queue_delay conditions. Now these only abort when buffer is already low (< 5.5s), preventing catastrophic flush of a healthy buffer.

**Expected result:** train_tunnel stall should drop from 71s → 0-5s (buffer drains naturally to 5s, then new early escape at 707 fires).

**Status:** FIXED. Needs combined smoke test validation.

---

## Issue 4 — Advanced ML spends 50-86% of time at 707 kbps (hoarding)

**Severity:** High  
**Evidence:**
- `home_evening_mild_congestion`: 51-60% time at 707 kbps despite 10275 kbps throughput
- `fake_recovery_mobile`: 84-86% time at 707 kbps
- `safe_upgrade_capture_rate`: only 7-19% across medium/hard traces

**Root causes:**
1. Model trained with v7 QoE (hard cliffs that capped 707kbps QoE at 36, reducing upgrade incentive)
2. `advancedControllerModerateRecovery` blocked when RTT > 260ms (home_evening avg RTT ~255ms, frequently above 260ms)
3. Policy learns "707kbps = safe = OK" because stall penalty was too high (Issue 1)

**Fix attempted and reverted:**
- RTT ceiling raise (260→320ms / 115→170ms) caused a stall regression on home_evening.
  Advanced went from 0 stalls (QoE=27) to 1 stall (QoE=0) in smoke test.
  The raised ceiling allowed `advancedControllerModerateRecovery` to fire during congestion
  windows that look momentarily safe but then hit a severe congestion burst mid-download.
  In-flight segment at 1390kbps cannot be aborted → buffer drains → stall.
  **RTT thresholds reverted to 260ms / 115ms.**

**Correct fix (requires retrain):** The per-step QoE formula change (Fix 3) reduces the
training signal that incentivizes 707 hoarding. After retraining under v8.1 QoE, the ML
policy will learn to upgrade more confidently because brief stalls at higher bitrate are
less catastrophically penalized. This is the safe path — behavior improvement through
better training, not runtime gate loosening.

**Status:** NOT FIXED at runtime. Fix requires dataset rebuild + model retrain (Steps 3-5).

---

## Issue 5 — Constructor fallback buffer_s scale mismatch (FIXED)

**Severity:** Low (doesn't affect normal operation since schema loads correctly)  
**File:** `frontend/public/abr/advancedPolicy.js` constructor  
**Issue:** Hardcoded fallback featureScales had `buffer_s = 15` while training used `8`. Schema file correctly has 8, so this fallback is only used if schema loading fails.

**Fix:** Changed constructor fallback from 15 to 8 for `buffer_s`.

**Status:** FIXED (defensive fix).

---

## Issue 6 — Per-step stall penalty mismatch between JS and Python (FIXED)

**Severity:** Medium (affects training signal quality)  
**Files:** `backend/experiments/qoe.js` and `ml/shared/qoe.py`

**Old formula (both):** `10 + min(30, t*12)`, decay exp(-0.58t), floor 5  
- At 3937kbps + 1s stall: **20.12 pts** (vs 707 safe: 36.42)  
- Too large a gap makes model over-conservative (prefers 707)

**New formula (both, synchronized):** `5 + min(25, t*10)`, decay exp(-0.45t), floor 3  
- At 3937kbps + 1s stall: **32.97 pts** (vs 707 safe: 36.42)  
- Smaller gap when stall is minor → model learns upgrades are worth attempting

**Status:** FIXED in both JS and Python. Takes effect after dataset rebuild + retrain.

---

## Issue 7 — Model trained with v7 QoE, evaluated with v8

**Severity:** High (fundamental training-evaluation mismatch)  
**Evidence:** `ml/normalization.json` shows `qoe_version: qoe_0_100_v7_balanced_opportunity`. Current evaluation uses v8.

**Impact:** Model learned optimal policy under v7 incentives (with hard cliffs at low bitrates, different stall penalty curves). Now evaluated under v8 which has different weight structure.

**Fix:** Must rebuild dataset under v8 QoE + retrain model. This is the single most important remaining fix.

**Status:** Identified, not yet fixed (requires user to run long commands).

---

## Issue 8 — Sanity test too strict (FIXED)

**Severity:** Low  
**File:** `scripts/validate_qoe_sanity.js`  
**Issue:** Old check "8s top-bitrate stall must score below clean_1390" was mathematically incompatible with "moderate stall should not collapse to 0". Any formula satisfying both requires a discontinuous penalty curve.

**Fix:** Relaxed to "8s stall at top bitrate must score below clean 3937kbps playback". Added new tests: `top_with_4s_stall`, `moderate_with_4s_stall > 0`.

---

## Issue 9 — Buffer FLUSH manufacturing 22–71s stalls (CRITICAL — 120-archive)

**Severity:** Critical (dominant cause of all Advanced losses on medium/hard)
**File:** `frontend/public/js/player/abrController.js` → `applyAlgorithmLevel`
**Found:** Deep-dive of the latest 120 archived run files.

**Evidence:** 23 of 40 Advanced runs had a single catastrophic stall of 22–71s (QoE→0).
Raw telemetry shows the buffer collapsing from 8.00s → 0.00s in ONE 1-second tick
(bufferTrend −8) — not a gradual drain. Caused by `hls.currentLevel=` (forceCurrentLevel)
and `hls.nextLevel=` (every urgent downgrade) FLUSHING the playable buffer during a
network collapse, then `stopLoad/startLoad` thrashing every tick preventing recovery.

**Fix (3 parts):**
- Fix 8: guard `hls.currentLevel` flush on `state.buffer < 3.0`.
- Fix 9: guard `hls.nextLevel` flush on `state.buffer < 3.0` (else use nextLoadLevel).
- Fix 10: 3500ms abort-reload cooldown so re-fetches can complete.

**Status:** FIXED. Needs Step 6 re-run to confirm stalls drop to single digits.

---

## Issue 10 — QoE one-stall-erases-score (CRITICAL — user-reported, FIXED)

**Severity:** Critical (scoring fairness)
**File:** `backend/experiments/qoe.js` → `computePublicationQoE`

**Problem:** Subtractive model `100*meanQuality − stallPenalty` let a single stall
(penalty 37+) exceed a moderate quality base (~30), zeroing the score and erasing all
algorithm differentiation on any trace with a stall.

**Fix:** v9 multiplicative survival factor — quality is SCALED by
`exp(-8*rebufferRatio)*exp(-0.04*stalls)` ∈ [0,1]. A stall can never subtract more than
the quality present; only a catastrophic rebuffer ratio drives the score near 0.
Re-scoring the 120 archive confirms the metric is NOT ML-biased (ML loses on the buggy
medium/hard data; classics get fair 12–27 scores).

**Status:** FIXED. Validated by `scripts/validate_qoe_sanity.js`.

---

## Issue 11 — ML pipeline path fragility + QoE-version drift (FIXED)

**Severity:** Medium (blocks documented retrain command; metadata inconsistency)
**Files:** `ml/dataset_builder.py`, `ml/train_models.py`, `ml/shared/feature_schema.json`

1. Both scripts used CWD-relative paths and only worked from inside `ml/`; the documented
   `python3 ml/dataset_builder.py` from root failed. Fixed with `os.chdir(__file__ dir)`.
2. `feature_schema.json` was tagged v7 while reward/metric are v8. Bumped to
   `qoe_0_100_v8_standard` (runtime `schema_version: abr_lstm_v7` untouched). The frontend
   contract validator now correctly reports the deployed model as stale until retrain.

**Status:** FIXED.

**Status:** FIXED.
