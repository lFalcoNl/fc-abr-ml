# Ф4. Архітектурна абляція: внесок каузального шару безпеки

**Architecture ablation: isolating the contribution of the causal safety-and-capture layer**

Date: 2026-07-20. Scope: Scopus track, phase Ф4 of `_work/scopus_plan_20260716.md`.
Answers reviewer objection **W-E** ("No architecture ablation; single model, single run") and
quantifies **W-I** ("Hand-tuned safety gates are load-bearing") from
`_work/audit_full_20260715/F_significance_usefulness.md`.

Nothing here is committed. The frozen paper evidence (`backend/heldout_isolated`,
`backend/heldout_isolated_ext`), the Herald KhNU article and `paper_artifacts/` were not modified
(verified: `git status --porcelain` clean for all three, file mtimes unchanged).

---

## 1. TL;DR

Removing the hand-specified causal safety layer from the published controller, while keeping the
same trained model and the same learned stall-risk veto, multiplies rebuffering by roughly 65 times
(36.0 s to 2328.9 s over 80 sessions) and raises the share of sessions that stall from 17/80 to
69/80. The layer is decisively load-bearing for the paper's headline rebuffering claim.

It does **not**, however, produce a statistically significant net gain on the paper's primary QoE
metric (mean delta +0.49 Mb/s, p = 0.298, n = 80): the stalls it prevents on medium and hard links
are almost exactly cancelled by the quality it forfeits on easy links (-6.12 Mb/s on the easy tier,
q < 0.01). Under the mu = 4.3 sensitivity weighting the un-gated model scores **significantly
higher** (p = 1.4e-14), because that weighting under-penalises catastrophic rebuffering.

Both halves of this are reportable results. The safety layer earns its place on the metric it was
designed for (rebuffering) and costs quality on benign links, which is a real, previously
unquantified weakness of the published architecture.

---

## 2. Provenance

### 2.1 What was evaluated, and why not the working tree

| Artifact | Value |
|---|---|
| Base image | `adaptivemlstreaming-isolated-runner:latest`, id `01fa487ab9ba`, built 2026-06-23 20:57:44 UTC (the frozen publication image) |
| Ablation image | `adaptivemlstreaming-ablation-runner:latest`, id `965b3be79bc0`, built 2026-07-20 `FROM` the frozen image |
| Model | `advanced_lstm.onnx`, sha256 / model_version `968f1aa80453458eec7bfad4f3aff65e76346663ab268ae91f94970f71eae797` (the paper model), **byte-identical** in both images |
| QoE module | `backend/experiments/qoe.js`, sha256 `5ec47bb5263dea01badc0845ddbbd2c8880811ae68392c1cc43ee5b590c8a1af`, **byte-identical** |
| Policy (frozen) | `advancedPolicy.js`, 2398 lines, sha256 `e35300af31b16b69fcc303b01e693277263e7162d6985e165e01caf18e370d6c` |
| Policy (ablation) | same file + additive switch, sha256 `18750ee1bc1c0d2a101e4ac8db5c7aa4e74c276a8373b34ad0894e2652668052` |
| Scorer | committed `scripts/score_linear_qoe.py`, mu_primary = R_max = 16.0, mu_sens = 4.3 |

The working tree was **deliberately not used**. Its `advancedPolicy.js` has drifted to 3032 lines and
routes `advanced_full` through a model-foresight path (section 7p) that itself bypasses the
hand-tuned gate stack. Ablating the tree would therefore have ablated a *different architecture*
than the manuscript describes. Building `FROM` the frozen image guarantees the model, trace
generator, QoE module, classical baselines, `node_modules` and the headless browser are all
byte-identical to the paper testbed.

Verified mechanically: of **450** result-determining files in the two images (all `.js`, `.html`,
`.py`, `.onnx`, `.json` under `frontend/public` and `backend/experiments`), exactly **4 differ**, and
those are the 4 files the ablation patch touches. Manifests: `MANIFEST_frozen_image.sha256`,
`MANIFEST_ablation_image.sha256`.

### 2.2 Finding: the `advanced_model_only` variant was never runnable

Project memory recorded this variant as already built and "wired in ml.js + index.html". That is
**incorrect**, and it matters, because it means this ablation had never actually been run:

- The frozen publication image does **not** contain the string `advanced_model_only` anywhere in
  `/app/frontend/public/`. It could not have run the ablation.
- In the **current working tree** the variant exists only as (a) an early-return block in
  `advancedPolicy.js` and (b) an `<option>` in `index.html`. `frontend/public/abr/ml.js` has **no**
  dispatch case for it, so selecting it falls through to `default:` and returns
  `console.error("Unknown policy:", type)`. `git log -S advanced_model_only -- frontend/public/abr/ml.js`
  returns **nothing across the entire history**: the wiring was never landed.
- The current tree's early return is additionally **confounded**: it returns before the section-10
  state persistence (line 1299 vs line 2748), so `prevThroughput`, `prevBuffer` and `prevRtt` stay at
  their init values forever. `tpTrend`, `bufferTrend` and `rttTrend` are then permanently 0, which
  changes `precursorRisk`, which is passed *into* `modelTarget()`. The arm would have been fed
  different model inputs than `advanced_full`, contradicting that block's own comment ("the model
  sees identical inputs"). This ablation does not inherit that bug (see 3.2).

### 2.3 Deviation from the paper stack (stated honestly)

The ablation image is **not** the frozen image; it is the frozen image plus a 4-file additive patch
(`ablation_patch.diff`: 98 lines added, 1 line extended, **0 lines of `advanced_full` logic
removed**). Every added branch is gated on the variant name, so `advanced_full`'s code path is
unreachable-by-construction from the new code.

This was verified empirically rather than assumed. Re-running `advanced_full` on all 80 cells and
comparing against the frozen 2026-06-23 evidence gives a mean difference of **+0.024 Mb/s** at
mu = R_max (max |delta| 1.809 Mb/s, mean stall difference +0.075 s). The residual is closed-loop
browser timing variance, not a policy change: the trace generator is deterministic and the replayed
**trace hash is identical in 80/80 cells** to the publication run.

---

## 3. Method

### 3.1 What the two arms are

| Arm | Definition |
|---|---|
| `advanced_full` | The published controller: model decision plus the full hand-specified causal safety-and-capture layer. |
| `advanced_model_only` | The **same baked model**, same features, same learned stall-risk veto; the model's chosen rung is taken as final and the hand-specified gate stack is bypassed. |

Mapped onto the manuscript's Algorithm 1:

- **Retained in both arms (lines 1-6):** feature normalisation (4), LSTM with attention (5),
  congestion precursor (6), the actor/action-value blend (9), and the **learned per-rung stall-risk
  veto (10)**. The veto is a *trained head*, not a hand-tuned heuristic, so it stays.
- **Removed in `advanced_model_only` (lines 7-13):** capacity-capped rung, the volatility
  over-commit cap (11), the capacity-gated capture climb (12), the danger clamp, and the final clamp
  to the capacity envelope. In code these are sections 7b, 7c, 7d, 8, 8a, 8b, 9 and 9z.

These are exactly the lines audit F called out: *"Algorithm 1 lines 8-12 are hand-specified
heuristics with magic constants (collapseRate>0.2, b<10, stallRisk>0.15, cap to L[5], 2x, 0.5*bufMax,
0.10)"*.

### 3.2 Keeping it a one-factor test

Three confounds were identified and closed before the run:

1. **Shared per-tick state.** The ablation branch replicates the section-10 persistence verbatim
   (`prevThroughput`, `prevBuffer`, `prevRtt`, `prevQueueDelay`, `prevTpTrend`, `prevRttTrend`,
   `prevPressure`, `prevQoe`, `lastDecision`, `_lastFinalTgt`, `_ticksSinceDown`, and the FIX-REB
   bookkeeping). Without this the model would silently receive different inputs (the bug described
   in 2.2). Confirmed: both arms produce an identical feature pipeline.
2. **Player-level startup bootstrap.** `getAdvancedStartupLevel()` in `player.js` picks the initial
   rung before the first fragment and was gated to `advanced`/`advanced_full` only. The ablation arm
   was added to that allowlist so both arms start identically; otherwise the test would have
   confounded "no gate stack" with "different startup rung". Verified in telemetry: both arms report
   the same bootstrap (`level 5, 6000 kbps, advanced_startup_clean_high`) on the sample cell.
3. **Model actually running.** Both arms report `lastAlgorithmDecisionSource = advanced_ml_target` on
   120/120 ticks, so neither arm silently fell back to the causal fallback path.

### 3.3 Campaign

10 scenarios x 8 evaluation seeds {8, 29, 47, 61, 13, 37, 71, 91} x 2 arms = **160 sessions,
80 paired cells**, complete (no reduction, no partial seed). Both arms of a cell run **inside the
same container invocation**, back to back, on the same host, against a trace regenerated in-container
from the seeded generator. Pairing is therefore exact: **trace hash identical in 80/80 cells across
both arms**, and identical to the frozen publication trace in 80/80.

Resource envelope identical to the publication run (2.0 CPUs, 2.5 GB, serial execution, no host
source mounted). Runtime 6 h 06 min (09:48 to 15:55), about 4.7 min per cell.

Scoring uses the **committed** `scripts/score_linear_qoe.py`. Its CLI cannot express this comparison
(it classifies `advanced_model_only` as an ML variant and excludes it from the baseline set), so
`analyze_ablation.py` imports `linear_qoe`, `MU_PRIMARY` and `MU_SENS` from it directly. The metric is
byte-identical to the one that produced the paper's numbers; only the pairing logic is new.

**Sign convention: delta = full - model_only.** Positive means the safety layer helps.

---

## 4. Per-scenario results (n = 8 seeds per cell)

QoE in Mb/s under the linear Yin/Mao metric. `q` is Benjamini-Hochberg adjusted across the 10
scenarios, from a paired Wilcoxon over the 8 seeds at mu = R_max.

| scenario | tier | full @Rmax | only @Rmax | Δ | full @4.3 | only @4.3 | Δ | full stall s | only stall s | full ev | only ev | full Mb/s | only Mb/s | q(BH) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| stable_wifi_easy | easy | 9.93 | 15.88 | -5.96 | 9.93 | 15.97 | -6.04 | 0.00 | 0.88 | 0.00 | 0.50 | 9.27 | 15.84 | 0.00977 |
| office_wifi_easy | easy | 9.70 | 15.98 | -6.28 | 9.70 | 16.00 | -6.30 | 0.00 | 0.12 | 0.00 | 0.12 | 8.70 | 15.74 | 0.00977 |
| home_evening_mild_congestion | medium | 6.46 | 7.33 | -0.87 | 6.46 | 9.05 | -2.59 | 0.00 | 17.67 | 0.00 | 4.62 | 5.46 | 9.21 | 0.148 |
| fake_recovery_mobile | medium | 2.04 | -0.99 | **+3.03** | 2.15 | 2.86 | -0.71 | 1.13 | 39.51 | 0.75 | 6.38 | 1.49 | 5.33 | 0.00977 |
| lte_5g_handover | medium | 2.02 | -0.21 | **+2.24** | 2.07 | 2.86 | -0.79 | 0.47 | 31.48 | 0.38 | 7.75 | 1.85 | 4.79 | 0.00977 |
| wifi_roam_congested_ap | medium | 1.81 | -3.00 | **+4.81** | 1.87 | 2.30 | -0.43 | 0.62 | 54.39 | 0.25 | 7.25 | 1.59 | 4.92 | 0.00977 |
| dsl_crosstalk_retrain | hard | 1.89 | -3.01 | **+4.90** | 1.93 | 2.53 | -0.60 | 0.38 | 56.77 | 0.12 | 5.88 | 1.46 | 5.52 | 0.00977 |
| stadium_congestion_collapse | hard | 3.80 | 5.67 | -1.87 | 3.80 | 7.16 | -3.36 | 0.00 | 15.27 | 0.00 | 3.38 | 3.93 | 9.55 | 0.00977 |
| starlink_obstruction_cluster | hard | 1.33 | -2.31 | **+3.64** | 1.50 | 2.44 | -0.94 | 1.75 | 48.71 | 0.50 | 6.00 | 1.50 | 5.19 | 0.00977 |
| train_tunnel_fades | hard | 2.81 | 1.53 | **+1.28** | 2.82 | 4.10 | -1.27 | 0.14 | 26.32 | 0.12 | 7.25 | 1.77 | 4.50 | 0.026 |
| **MEAN** | | **4.18** | **3.69** | **+0.49** | **4.22** | **6.53** | **-2.30** | **0.45** | **29.11** | **0.21** | **4.91** | **3.70** | **8.06** | |

Note the sign of `only @Rmax` on five scenarios: the un-gated model scores **negative** QoE, because
the rebuffering penalty at mu = R_max exceeds the bitrate utility it collected.

### 4.1 By difficulty tier

| tier | n sessions | full @Rmax | only @Rmax | Δ | full @4.3 | only @4.3 | Δ | full stall s (total) | only stall s (total) | full ev | only ev | p(QoE) | p(stall) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| easy | 16 | 9.81 | 15.93 | **-6.12** | 9.81 | 15.98 | -6.17 | 0.0 | 8.1 | 0 | 5 | 0.000419 | 0.0422 |
| medium | 32 | 3.08 | 0.78 | **+2.30** | 3.14 | 4.27 | -1.13 | 17.8 | 1144.4 | 11 | 208 | 9.9e-06 | 4.66e-10 |
| hard | 32 | 2.46 | 0.47 | **+1.99** | 2.51 | 4.06 | -1.54 | 18.2 | 1176.5 | 6 | 180 | 0.00114 | 4.66e-10 |

The layer's cost and its benefit load on **different tiers**, which is why the pooled mean is near
zero and why a pooled number alone would misrepresent the architecture.

---

## 5. Aggregates and statistics (n = 80 paired sessions)

### 5.1 Aggregates

| Quantity | advanced_full | advanced_model_only | Change |
|---|---:|---:|---|
| Total rebuffering | **35.99 s** | **2328.94 s** | **-98.5%** (about 65x) |
| Total stall events | **17** | **393** | **-95.7%** |
| Sessions with at least one stall | **17 / 80** | **69 / 80** | |
| Mean rebuffering per session | 0.45 s | 29.11 s | |
| Mean delivered bitrate | 3.70 Mb/s | 8.06 Mb/s | model_only 2.2x more aggressive |
| Mean level switches per session | 9.50 | 7.86 | model_only switches **fewer** |
| Scenario wins (mu = R_max) | 6 / 10 | 4 / 10 | |
| Scenario wins (mu = 4.3) | 0 / 10 | 10 / 10 | |
| Session wins (mu = R_max) | 48 / 80 | 32 / 80 | |
| Session wins (mu = 4.3) | 2 / 80 | 78 / 80 | |

### 5.2 Paired Wilcoxon, session level (n = 80)

| Metric | mean Δ (full - only) | 95% bootstrap CI | p |
|---|---:|---|---:|
| QoE @ mu = R_max | **+0.492** | [-0.432, +1.378] | **0.298 (n.s.)** |
| QoE @ mu = 4.3 | **-2.303** | [-2.802, -1.836] | 1.43e-14 |
| Rebuffering seconds | **-28.662** | [-33.294, -24.015] | 5.21e-13 |
| Stall events | **-4.700** | [-5.325, -4.062] | 4.44e-13 |
| Mean bitrate | -4.359 | [-4.715, -4.023] | 7.85e-15 |

### 5.3 Cluster-robust (per-scenario means, n = 10)

Guards the within-scenario clustering that audit A flagged as p-value inflation.

| Metric | mean Δ | p |
|---|---:|---:|
| QoE @ mu = R_max | +0.491 | 0.695 (n.s.) |
| QoE @ mu = 4.3 | -2.303 | 0.00195 |
| Rebuffering seconds | -28.662 | 0.00195 |

The rebuffering result survives clustering. The QoE-at-R_max non-result also survives: it is a
genuine null, not an artefact of pooling.

---

## 6. Where the model alone fails, and why

**The failure mode is over-commitment, not oscillation.** This is worth stating precisely because
"the model without gates oscillates" would have been the intuitive guess and the data rejects it:

- `advanced_model_only` performs **fewer** level switches than `advanced_full` (7.86 vs 9.50 per
  session). It is not thrashing.
- It sustains **2.2x the bitrate** (8.06 vs 3.70 Mb/s). It picks a high rung and holds it.
- On easy links, where capacity genuinely supports the top rung, that is exactly right and it wins by
  about 6 Mb/s.
- On medium and hard links the held rung exceeds sustainable capacity, the buffer drains, and it
  rebuffers for 26 to 57 seconds of a 120-second session.

So the learned model, including its own trained stall-risk veto, is **not sufficient** to keep
playback continuous. The head that the manuscript reports at AUC 0.9989 is a *training-validation*
number (audit A:N-4); in closed loop, on held-out seeds, the veto alone does not prevent collapse.
What prevents collapse is the hand-specified capacity clamp and over-commit cap.

Scenario-level summary of where the model alone fails outright (negative QoE at mu = R_max, meaning
rebuffering cost exceeds all quality delivered): `wifi_roam_congested_ap`, `dsl_crosstalk_retrain`,
`starlink_obstruction_cluster`, `fake_recovery_mobile`, `lte_5g_handover`. These are precisely the
throughput-trap and fade archetypes the paper's anticipation claim is built on.

Two scenarios where the layer **costs** more than it saves, and the model alone is better even at
mu = R_max: `stadium_congestion_collapse` (-1.87) and `home_evening_mild_congestion` (-0.87, the only
scenario not significant at q < 0.05). Both are cases where the gate stack caps quality on a link that
could carry more. This is consistent with the project's own `stadium-fix-mutual-exclusion` and
`easy-tier-is-instability-not-underutilization` findings.

### 6.1 Context against the classical baselines (cross-run, indicative)

The classics exist only in the frozen run, so this mixes campaigns; the drift measured in 2.3
(+0.024 Mb/s mean) bounds the error.

| | beats best classical baseline at mu = R_max |
|---|---|
| `advanced_full` (fresh) | **9 / 10** |
| `advanced_model_only` | **5 / 10** |

The 5 scenarios the model alone still wins are the benign ones (both easy traces,
`home_evening_mild_congestion`, `stadium_congestion_collapse`, `train_tunnel_fades`). On every
throughput-trap scenario it loses to a classical heuristic. The learned model on its own is therefore
**not** a controller that beats the classics; the published controller's advantage over EWMA, BOLA and
RobustMPC is jointly produced by the model and the safety layer, with the layer supplying the part
that generalises to hard links.

---

## 7. Honest interpretation

**How much of the advantage comes from the model versus the safety layer?**

They contribute to *different* things, and the split is clean:

- **The model supplies quality selection.** Left alone it drives 8.06 Mb/s and is close to optimal on
  links with spare capacity. The layer only ever lowers the rung, so all quality-seeking behaviour is
  the model's.
- **The safety layer supplies continuity, and it supplies essentially all of it.** 98.5% of the
  observed rebuffering reduction is attributable to the layer. Without it, 69/80 sessions stall.
  The paper's single most robust, metric-independent claim, the rebuffering result, is therefore
  **primarily a property of the hand-specified gates, not of the learned policy**.

This confirms reviewer concern **W-I** rather than refuting it, and it must be reported that way.
The manuscript's phrase "thin causal safety layer" understates the layer's role: on this evidence
the layer is thick, in the sense that it carries the headline result. The Conclusion's future-work
item 3 ("model-driven anticipation that would let the learned predictor subsume more of the
hand-specified safety gates") is not a nicety; it is the central open problem of the architecture.

**The counterweight, which must not be softened either:** the layer is **not** free and **not**
uniformly good. It costs 6.12 Mb/s on easy links (q < 0.01) and loses outright on two of ten
scenarios. Netted over the suite it produces **no significant QoE gain** at the paper's primary
weighting (p = 0.298). A reviewer is entitled to say that the ablation shows the layer trading
quality for safety rather than dominating, and that reading is correct.

**A metric observation that cuts against the paper's sensitivity analysis.** At mu = 4.3 the un-gated
model wins 10/10 scenarios and 78/80 sessions with p = 1.4e-14, despite rebuffering for a mean of
29 seconds per 120-second session. That is not a defence of the model-only arm; it is evidence that
mu = 4.3 combined with a 16 Mb/s ladder under-penalises rebuffering to the point where the metric
prefers a controller no user would tolerate. This *strengthens* the paper's choice of mu = R_max as
primary, and it should be said explicitly rather than left for a reviewer to notice that the
sensitivity metric ranks a 29-second-stall policy first.

### What this means for the paper's claims

The ablation closes the W-E gap and it does so without damaging the paper's core, but it does require
two edits to the framing. The rebuffering result stands and is now *better* evidenced than before,
because it is shown to be causal: remove the layer and rebuffering rises 65-fold on the same model,
same traces, same testbed. What no longer stands is the implicit reading that a *learned* policy
achieves that continuity. It does not; the learned stall-risk head, at the operating point actually
deployed, does not keep playback alive on the hard traces, and the hand-specified gates do. The paper
should therefore (i) describe the controller as a learned quality selector under a hand-specified
safety envelope, and say plainly that the envelope carries the rebuffering result, and (ii) report the
easy-tier cost of the envelope (-6.12 Mb/s, and two scenarios lost outright), which is currently
undisclosed and which a methods reviewer running this same ablation would find immediately. Both
changes make the contribution smaller and more precise, and both are more defensible than the current
wording. For the Scopus track specifically, this is a publishable ablation with a real negative
result in it, which is worth more than a clean sweep, but it also means the novelty claim should rest
on the anticipation *mechanism* and the evaluation protocol, not on end-to-end learnedness.

---

## 8. Reproducing

```bash
# 1. build the ablation image FROM the frozen publication image
cd _work/scopus/ablation && DOCKER_BUILDKIT=0 docker build \
    -f Dockerfile.ablation -t adaptivemlstreaming-ablation-runner:latest .

# 2. run the campaign (resumable per (profile, seed))
bash _work/scopus/ablation/run_ablation.sh

# 3. score + statistics
.venv-ml/bin/python3 _work/scopus/ablation/analyze_ablation.py \
    _work/scopus/ablation/results \
    --json _work/scopus/ablation/ablation_results.json \
    --md   _work/scopus/ablation/ablation_table.md

# 4. drift + classical-baseline context
.venv-ml/bin/python3 _work/scopus/ablation/context_vs_classics.py \
    _work/scopus/ablation/results \
    --json _work/scopus/ablation/context_vs_classics.json
```

### Files

| File | Contents |
|---|---|
| `Dockerfile.ablation` | ablation image, `FROM` the frozen publication image |
| `docker-compose.ablation.yml` | run config, mirrors `docker-compose.isolated.yml` |
| `run_ablation.sh` | campaign driver, resumable, refuses to write into frozen evidence |
| `stack/` | the 4 patched files |
| `ablation_patch.diff` | the complete patch (98 added, 1 extended, 0 removed) |
| `results/` | 160 session JSONs |
| `analyze_ablation.py` | pairing, scoring, Wilcoxon, BH-FDR, bootstrap CI, tiers |
| `context_vs_classics.py` | testbed drift + classical-baseline context |
| `ablation_results.json`, `ablation_table.md`, `context_vs_classics.json` | outputs |
| `MANIFEST_*.sha256` | per-file hashes of both images (450 files each) |
| `logs/campaign.log` | per-cell progress log |
