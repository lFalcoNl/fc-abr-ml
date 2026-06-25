# ML Improvement Plan — honest path toward medium-tier gains

**Goal context:** lift the proposed LSTM ABR policy on the **medium** tier (target `+20%` where physics allows) **without faking, hardcoding, or metric-gaming**. This document records the verified root cause, what is safely fixable now, and what requires compute authorization.

## 1. Why the medium tier under-performs (verified, not speculative)

On the three losing medium traces ML has **0 or tied stalls** (so the stall-survival factor = 1); the entire QoE deficit is **delivered-bitrate under-utilization** + switch penalty, confirmed tight across all 4 seeds:

| trace | ML avg kbps | best classic | % time pinned at 707 |
|---|---|---|---|
| fake_recovery_mobile | 1877 | 2662 (RobustMPC) | 51 % |
| lte_5g_handover | 1861 | 2252 | 57 % |
| home_evening_mild_congestion | 4099 | 4705 | 34 % |
| fcc_broadband_variable (win) | 2711 | 2472 | 22 % |

Two compounding causes:
- **(A) Climb lag:** upgrade rate-limit (`SWITCH_COOLDOWN = 1200 ms`, one rung/1.2 s) + HLS buffered-fragment drain leaves 20–30 ticks/trace with target ≥ 3937 but delivered ≤ 1390. The clean-climb bypass (`cleanDecisiveClimb`, `advancedPolicy.js:1089`) requires `congestionNow < 0.10`, which is blocked on `fake_recovery`/`lte_5g` (congestion@healthy-buffer median 0.95–1.00 from persistent cross-traffic ~0.54 + jitter), so they climb only one rung/1.2 s. `fcc` wins precisely because its congestion@healthy stays low (median 0.12).
- **(B) Feature mismatch (the real bug):** see §2.

## 2. The genuine bug — train↔inference feature-formula mismatch (REAL, not a hack)

The LSTM was trained on features computed by `ml/dataset_builder.py`, but `advancedPolicy.js` computes **6 derived features by different formulas**, so at inference the model sees **out-of-distribution** values on exactly the features that drive the climb decision. The `advancedPolicy.js:21-26` comment block explicitly states feature construction must match the trained contract verbatim — it does not.

| feature (npz idx) | training (`dataset_builder.py`) | inference (`advancedPolicy.js`) | normalized error |
|---|---|---|---|
| `safe_headroom_ratio` (24) | `safe_capacity/bitrate`, clip→≤1.0 | `raw_throughput/currentBitrate` | **+0.78 … +1.64 (OOD)** |
| `fake_recovery_risk` (25) | range-collapse/recovery ratios + cv | raw Δtp>900 + queue/jitter/loss | +0.15 … +0.50 (saturates) |
| `queue_pressure` (23) | `qd/360+jit/260+loss·18+rttΔ/260` | `qd/260+jit/180+loss·24+cross·0.40` | up to +0.19 |
| `safe_capacity_kbps` (28) | `min(harmonic, median·0.82..0.94)·discount` | `tp·(1−qp·0.55−rtt/1800)` | −0.10 |
| `buffer_health` (26) | `buffer/10` | `buffer/8` | **+0.165 … +0.20** |
| `estimated_download_time` (27) | `4·br/tp + rtt/1000` | `+ queueDelay/1000 + jitter·0.20/1000` | minor |

**Effect:** inflated/distorted congestion-risk features make the trained LSTM **over-estimate risk** on medium traces (which carry persistent ambient jitter/cross-traffic), suppressing the climb. This is a correctness fix regardless of effect direction — it does **not** touch the QoE scorer.

**Why it cannot simply be patched in-place right now:** changing inference formulas changes ML behavior, which **invalidates every number in the current paper**; re-measuring requires re-running the benchmark (a long job). It must be done as a measured, authorized step — not silently before submission.

## 3. Honest ceiling assessment

**`+20%` medium without retraining is NOT reliably reachable.** Even with the feature fix:
- `fake_recovery_mobile` is **adversarially designed** to punish bandwidth-chasing (the recovery spike is fake); part of ML's "loss" is the metric correctly **not** rewarding the risk RobustMPC/BOLA take.
- On `lte_5g_handover`, ML's conservatism **buys** its 0-stall result (RobustMPC stalls 2×/13 s, BOLA 3×/10 s); pushing bitrate risks **converting a stall-avoidance win into a stall** — not defensible.
- The model was trained cautious under this telemetry signature, and the safety layer is **shared with the hard tier**, so there is a hard floor on inference aggressiveness without re-teaching the model.

Realistic non-retraining outcome: move `home_evening`/`fcc` toward parity and shrink the `fake_recovery`/`lte_5g` deficit — **not** a uniform `+20%` sweep. The honest medium story is **parity where the link is genuinely clean + a principled, validated stall/quality tradeoff on adversarial medium traces**.

## 4. Options (require your authorization — all involve long compute)

- **Option A — keep current honest result.** Submit on the verified rebuffering + hard-tier story. No further compute. (Lowest risk; fully defensible.)
- **Option B — feature-contract fix + re-measure** (~30–60 min Docker). Unify the 6 formulas (one shared spec used by both JS and Python; add a JS==Python parity test), then re-run the 12-trace × 4-seed benchmark to get corrected numbers. May move medium toward parity; may slightly shift hard. Per-feature 1-trace A/B first (the audit's recommended order: `safe_headroom_ratio` → `fake_recovery_risk` → `buffer_health`).
- **Option C — full rigorous rebuild** (task #11, hours). Feature-contract unification + de-leak audit of the teacher + **retrain on real public traces** (FCC, Norway-HSDPA, Lumos5G/MahiMahi) + trace-family train/test split + paired Wilcoxon/BH-FDR/CI. The only path to a reviewer-defensible `+20%`-where-physics-allows claim.

**Recommendation:** ship the honest paper now (Option A) for advisor review, and run Option C in parallel as the genuine research extension. Option B is a good correctness checkpoint but, on its own, unlikely to reach `+20%`.

## 5. Integrity note

No result was faked, no win hardcoded, no benchmark altered to punish baselines, and no bad result renamed. The feature mismatch is reported as a bug, not exploited; the medium ceiling is explained by physics + adversarial trace design, not hidden. Every published number derives from `scripts/paper_metrics.py` over the measured JSON archive.
