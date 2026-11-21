# Scopus Ф8 — retrained-model smoke: findings & GO/NO-GO

Date: 2026-07-21. Model under test: **`47c4876a0cc4d217`** (schema `abr_lstm_v8`,
54 features, `qoe_0_100_v9_survival`). Image: `adaptivemlstreaming-retrain-eval-runner`,
id `d22174021de2` (built FROM the frozen publication image `01fa487ab9ba`; see
`PROVENANCE.md`). Smoke = seed 8 only, 4 traces, both ML arms + an `ewma_throughput`
warmup absorber, run SERIALLY. Nothing committed; frozen campaign/paper evidence untouched.

## Verdict (one line)

**Infrastructure GO; retrained-model verdict SPLIT — and NOT along the "guard / no-guard"
axis the task assumed.** The eval image works and the 54-feat model loads and runs
cleanly in the frozen testbed. But the retrained model's behaviour depends entirely on
WHICH controller drives it: it is **good through the legacy-stack+guard controller
(`advanced_improved`)** and **broken through the model-foresight controller
(`advanced_full`)**. See the architecture finding below — it changes what a campaign
should run.

## 1. Image approach & testbed validity

**Approach C** (build FROM the frozen publication image, overlay only the v8 ML stack).
This IS the frozen good testbed, not the drifted current tree:
- `backend/experiments/qoe.js` (QoE scorer) and `frontend/.../abrController.js` (the
  loop that calls the policy) are **byte-identical** frozen-vs-current-tree → the metric
  and the `decide()` contract are unchanged;
- traces are regenerated in-container by the frozen deterministic generator
  (`SKIP_TRACE_GEN=0`) — smoke `trace_hash`es match the campaign's per (profile,seed);
- `player.js` was overlaid with the FROZEN version (advanced-only startup bootstrap +
  `advanced_improved` allowlist), NOT the current tree's symmetric "fairness-fix" player;
- the 10 new v8 features are derived INSIDE `advancedPolicy.js` from existing telemetry,
  so no new player field is needed.
Contract check inside the image: `OK: frontend model contract matches abr_lstm_v8,
window=10, features=54`. Approach A (rebuild from tree) was NOT needed.

## 2. Model loads & runs — YES

Both arms produced valid 120-tick sessions on all 4 traces. The baked contract validator
runs in the eval flow (entrypoint stage 7/8) and PASSES for abr_lstm_v8/54. No ONNX /
inference / feature-shape errors in any container log; no fatal browser errors.

## 3. Smoke results (seed 8, warm; both ML arms vs the frozen campaign advanced_full)

Warm = each measured arm ran AFTER an `ewma_throughput` absorber session (the campaign
runs `advanced_full` 5th, so its warmup is clean; an earlier batched attempt that ran
`advanced_full` 1st gave it a starved warmup — archived in `_smoke_coldstart_artifact/`).

| tier | trace | arm | BR Mb/s | stall | sw | QoE(v9) | vs frozen AF |
|---|---|---|---|---|---|---|---|
| easy | office_wifi_easy (thr 15.8, **no headroom**) | **advanced_improved** | 9.19 | 0 | 1 | **81.3** | = frozen (81.3) |
| easy | office_wifi_easy | advanced_full | 9.57 | 0 | 10 | 70.0 | −11 QoE (oscillates) |
| easy | stable_wifi_easy (thr 17.2, **headroom**) | **advanced_improved** | **13.57** | 0 | 4 | **88.5** | +39% BR, +3.5 QoE |
| easy | stable_wifi_easy | advanced_full | 10.55 | 0 | 13 | 74.6 | −10 QoE (oscillates) |
| cliff | lte_5g_handover | **advanced_improved** | 2.02 | **0.0s** | 13 | **37.9** | ≈ frozen (36.3), 0 stall |
| cliff | lte_5g_handover | advanced_full | 1.66 | **10.0s / 2** | 14 | 10.9 | STALLS (frozen 0) |
| cliff | starlink_obstruction_cluster | **advanced_improved** | 0.86 | **0.0s** | 10 | **32.0** | ≈ frozen (31.1), 0 stall |
| cliff | starlink_obstruction_cluster | advanced_full | 1.51 | **2.0s / 1** | 14 | 27.3 | STALLS (frozen 0) |

Frozen campaign `advanced_full` reference (seed 8): office 9.19/QoE81.3, stable 9.77/QoE85.0,
lte 1.94/QoE36.3, starlink 1.08/QoE31.1 — all 0 stall. (`ewma` absorber, for context:
office 6.29, stable 6.60, lte 0.57/6s-stall, starlink 0.82 — a naive classic stalls lte.)

## 4. What the numbers say

**(a) advanced_improved (retrained model + guard, legacy FIX-gate stack) — the good arm.**
- **Easy CLIMBS where it is safe:** stable_wifi (throughput 17.2 > 16 top) → 13.57 Mb/s,
  80.8% of ticks at the 16000 top rung, sw=4, 0 stall, QoE 88.5 (**> frozen 85.0**). This
  is the ~15-16 climb the task asked for, and it beats the frozen baseline on QoE, not just
  bitrate.
- **Easy HOLDS where climbing is unsafe:** office_wifi (throughput 15.8 < 16 top, no
  headroom) → flat 10000, sw=1, QoE 81.3, identical to the frozen advanced_full. The
  guard's headroom condition (smoothTp must clear the top rung by ≥ max(tpCoV, 3%))
  correctly refuses the no-slack office trap that would drain the buffer.
- **Cliffs PRESERVED:** lte_5g and starlink both 0 stall, QoE ≈ frozen. Robust.

**(b) advanced_full (retrained model + model-foresight path, no guard) — broken with this model.**
- **Easy OSCILLATES:** office sw=10 / QoE 70.0, stable sw=13 / QoE 74.6 — higher bitrate
  than frozen but LOWER QoE (the "easy = instability" failure mode). The retrained model,
  trained with CLEAN_HIGH_CAP_TOP labels, aggressively targets the 16000 top rung even when
  throughput sits at/near it, so the buffer drains and the policy churns down and back up.
- **Cliffs BREAK:** lte_5g 10.0s stall (2 events), starlink 2.0s stall — where the frozen
  advanced_full (same model-foresight path, paper 44-feat model) held 0 stall. The retrained
  model over-commits into the drops. (The lte stall has an early thin-start-buffer component
  plus a genuine mid-cliff stall at ~tick 73; the easy oscillation is warm and unambiguous,
  and the frozen baseline holding proves the regression is the model, not the testbed.)

## 5. The architecture finding that reframes everything (READ THIS)

The two arms are **NOT** "advanced_full" vs "advanced_full + guard". In the v8 controller,
`advanced_full` (and `advanced_predictive`) route through a **model-foresight anticipatory
path (advancedPolicy.js line ~1337) that early-`return`s at line 1674**, bypassing the
entire legacy FIX-gate stack (1690-2600). `advanced_improved` does NOT match that
`variantName === "advanced_full"` test, so it falls through to the **legacy FIX-gate stack**
(where the ported `abundantSteadyTop` guard lives). Therefore:
- `advanced_full` never executes the guard (genuinely unaffected — but because it returns
  first, not because the predicate is false);
- **`advanced_improved` = "legacy FIX-gate controller + retrained model + guard", NOT
  "advanced_full + guard".** The two arms differ in the BASE decision path AND the guard.

In v7 all variants shared one path, so the v7 guard genuinely was "advanced_full + release";
that identity does not hold in v8. This was discovered DURING the smoke (the two arms
diverged on office where the guard should have been inert), verified by reading the source.
Consequence for interpretation: `advanced_improved`'s win over the frozen `advanced_full`
is **confounded** — base controller, model, and guard all differ. It is a valid A/B only if
`advanced_improved` is treated as a distinct proposed system, not as "advanced_full + guard".

## 6. GO / NO-GO for the full paired campaign

**Do NOT launch the 7-hour campaign in the form the task assumed.** Specifically:

- **Infrastructure: GO.** The image runs the 54-feat model in the frozen testbed; reusable.
- **`advanced_full` (retrained) as a campaign arm / drop-in model upgrade: NO-GO.** It
  regresses the easy tier (oscillation, −10/−11 QoE) AND breaks both cliffs (10s / 2s stalls)
  vs the frozen paper model. Running it for 7h would produce a broken, headline-negative arm.
- **`advanced_improved` (retrained + guard, legacy stack): CONDITIONAL GO — promising but
  not yet campaign-ready.** It passes all three smoke gates (climbs stable materially, holds
  office, 0-stall on both cliffs, ≥ frozen everywhere at seed 8). BUT: (1) it is a different
  architecture than the campaign's `advanced_full`, so the comparison is confounded and the
  paper framing must own that (it is not "the guard's effect"); (2) this is **seed 8 only** —
  a single point estimate, no statistics; (3) it slightly trails frozen advanced_full on
  starlink bitrate (0.86 vs 1.08) while holding 0 stall.

**Recommended next step before any 7h run:** decide which controller is "the proposed
system". If `advanced_improved` (legacy+guard+retrained) is it, first (a) run it across the
8-seed × 10-trace matrix to get statistics, and (b) design the baseline comparison to
isolate factors (e.g., legacy-stack + retrained model WITHOUT the guard, to separate
"guard" from "base controller"), and (c) re-confirm the advanced_full-retrained regression
is not partly startup-timing on the cliffs by running each cliff arm warm in its own
container. Do not campaign `advanced_full`-retrained as the improved controller.

## 7. Reproduce
```bash
bash _work/scopus/improve/retrain_eval/run_smoke.sh            # 4 traces × {ewma,full,improved}, seed 8
python3 _work/scopus/improve/retrain_eval/summarize_smoke.py \
        _work/scopus/improve/retrain_eval/_smoke
```
Artifacts: `_smoke/` (12 result JSONs), `logs/` (per-cell container logs),
`_smoke_coldstart_artifact/` (the earlier cold-start advanced_full, kept as evidence of
the warmup sensitivity).
