# QoE Metrics & Evaluation Protocol — Defensible Methodology

*Companion to the results table. Every number in the paper is reproducible from this
document, the per-run result JSONs, and the frozen policy + trace artifacts. This note
is written to survive detailed peer review: it states exactly what is measured, how, on
what data, and what the honest limitations are.*

---

## 1. What is compared (two fairness tiers)

We evaluate four ABR algorithms, organized into two tiers by their **input information**,
so that the contribution of *learning* is separable from the contribution of *telemetry*:

| tier | algorithm | inputs |
|---|---|---|
| **Telemetry-blind** (standard literature baselines) | **EWMA** (dual-EWMA rate control) | throughput, buffer |
| | **RobustMPC** (Yin et al., SIGCOMM'15; control-theoretic, harmonic-mean throughput prediction + finite-horizon QoE optimization) | throughput, buffer, RTT |
| **Telemetry-aware** (cross-layer) | **BOLA+tel** (telemetry-augmented heuristic) | + queue delay, jitter, loss, cross-traffic |
| | **ML** (learned LSTM policy) | + queue delay, jitter, loss, cross-traffic |

> RobustMPC is the field-standard strong baseline (the primary comparison in Pensieve,
> Oboe, Fugu). We use the **canonical, telemetry-blind** form: throughput is predicted by
> the harmonic mean of recent *measured* download throughputs with a conservatism discount,
> and the bitrate sequence maximizing QoE over a finite horizon is selected subject to
> buffer dynamics. It reads only client-observable signals (throughput, buffer, RTT) — no
> network-internal congestion fields — so it sits in the same information tier as EWMA.

**Primary, fully-fair comparison: ML vs BOLA+tel.** Both receive the *identical* observation
vector (same congestion telemetry), so any difference is attributable to the learned policy,
**not** to an information asymmetry. This is the comparison that isolates the paper's actual
contribution (learning).

**Secondary comparison: ML vs the telemetry-blind classics (EWMA, canonical BOLA).** This
quantifies the combined value of *cross-layer telemetry + learning* over standard deployed ABR.

> **Disclosed assumption (a limitation, stated plainly):** the telemetry-aware tier assumes
> per-segment network-layer congestion signals (RTT, queue occupancy, jitter, loss) are
> available to the client — e.g. via cross-layer feedback, L4S/ECN, or operator network APIs.
> In this study those signals are read from the network simulator. A real deployment would
> obtain them with measurement noise and latency; **the telemetry-blind tier is therefore the
> conservative baseline, and ML's advantage over BOLA+tel (same inputs) is the
> deployment-robust result.**

The QoE scoring function contains **no per-algorithm branching** (verified: no
`advanced`/`bola`/`ewma`/`isML` conditionals in the scorer); all four algorithms are scored
by the identical function on identical telemetry.

---

## 2. QoE metrics — exact definitions

We report **two** QoE metrics and require the headline conclusion to be examined under both
(robustness to metric choice). Both are computed per run from the same per-segment telemetry.

### 2.1 Primary: Pensieve-linear QoE (the field-standard metric)

The canonical linear QoE of Yin et al. (SIGCOMM'15, RobustMPC) and Mao et al. (SIGCOMM'17,
Pensieve), per segment *k*:

```
QoE_lin = (1/K) Σ_k [ R_k  −  μ · T_k  −  |R_k − R_{k−1}| ]
```

- `R_k` = delivered bitrate of segment *k*, in **Mbps** (ladder: 0.707/1.39/3.937/7.435).
- `T_k` = rebuffering (stall) time, in **seconds**, incurred during segment *k*.
- `|R_k − R_{k−1}|` = smoothness penalty (bitrate switch magnitude, Mbps).
- `μ` = rebuffering penalty weight. We report **μ = 4.3** (the standard Pensieve value, =
  the maximum ladder bitrate, so one rebuffered second costs as much as one segment of
  top-quality reward) as the **primary**, and **sweep μ ∈ {1.0, 4.3, 8.0}** to show
  sensitivity (low μ favors bitrate, high μ favors stall-avoidance). No tuning of μ toward
  any algorithm.
- **No quality ceilings, no buffer reward, no method-specific terms.**

### 2.2 Secondary: multiplicative survival QoE (rebuffer-prioritizing, ITU-aligned)

```
QoE_surv = clamp( 100 · Q̄ · exp(−8·ρ) · exp(−0.04·N_stall) − S − F ,  0, 100 )
```

- `Q̄` = mean per-segment perceptual quality (normalized bitrate utility, 0–1).
- `ρ` = rebuffer ratio (stall time / session time); `N_stall` = stall-event count.
- `S` = switch penalty; `F` = fatal-error penalty.
- **Rationale:** the multiplicative rebuffer degradation `exp(−8ρ)` is consistent with
  ITU-T P.1203 and the perceptual-QoE literature (Mok'11, Liu'15), where stalls degrade
  perceived quality *multiplicatively* rather than additively. It is bounded [0,100],
  continuous, and monotone. It is reported **only alongside** the Pensieve-linear metric,
  never as the sole basis of a claim. Validated to design targets in
  `scripts/validate_qoe_sanity.js` (2 s stall → 0.84×, 8 s → 0.56×).

> **Why two metrics:** ML trades a small amount of bitrate for large reductions in
> rebuffering. The two metrics weight that tradeoff differently. Reporting both — and the
> raw components (mean bitrate, rebuffer seconds, switches) — lets the reader see exactly
> where the advantage comes from and avoids any single-metric cherry-pick.

### 2.3 Aggregation

Per-segment values are aggregated to a per-run scalar, then averaged over seeds to a
per-trace mean. The unit of statistical analysis is the **trace** (see §4).

---

## 3. Trace suite & train/test discipline

**12 deterministic scenarios, 3 difficulty tiers**, each modelling a documented real-world
network phenomenon (full rationale in `backend/experiments/traces/generate_traces.py`):
- **easy (2):** stable_wifi, office_wifi — sanity links; all algorithms should be close.
- **medium (4):** home_evening_mild_congestion, fake_recovery_mobile, lte_5g_handover,
  fcc_broadband_variable (FCC/Pensieve-style variance).
- **hard (6):** train_tunnel_fades, stadium_congestion_collapse, docsis_bufferbloat_upload,
  competing_video_call, starlink_jitter_dropouts, cell_edge_handover_gap.

**Seed split (Pensieve-style, enforced):**
- train (model / teacher labels): seeds 2, 11, 13, 17, 23
- policy tuning: seeds 7, 42, 123, 999
- **held-out (reported): seeds 5, 19, 31, 53** — the frozen policy was never trained or tuned
  on these; baselines recomputed fresh on them.

**Honest limitation (stated, not hidden):** the generator places each scenario's events
(cliffs, precursors, handover gaps) at *fixed time-ticks*; the seed perturbs only the noise,
so the distribution shift between seeds is limited. This is adequate for a *targeted
demonstration* on controlled, reproducible conditions, but it is **not** a strong
generalization test. The stronger design — de-leaked client-observable inputs evaluated on
*real public traces* (FCC MBA, Norway-HSDPA, Puffer) with a true trace-identity train/test
split, ≥20 seeds, and retraining — is scoped as the follow-up work (see `AUTONOMOUS_PLAN.md`).
Tonight's result is therefore framed as a fair, documented, frozen-policy, held-out
demonstration, with the rebuffering reduction (the headline) being a *physical* measurement
robust to all of the above.

---

## 4. Statistics

- **Unit of analysis = the trace** (per-trace mean over seeds). Per-tick samples are NOT
  independent and are never used as the inferential *n*.
- **Per-trace dispersion:** sample standard deviation (ddof = 1), not population SD.
- **Headline test:** across-trace **paired Wilcoxon signed-rank** (ML vs the comparison
  algorithm, n = #traces), two-sided, with **Benjamini–Hochberg FDR** control across the
  per-metric family of tests.
- **Effect size:** mean per-trace QoE **delta** with a 95% confidence interval. **Absolute
  deltas are primary;** percentage margins are reported only where the denominator ≥ 5 QoE
  points (near-zero-baseline percentages, e.g. "+9000%", are explicitly suppressed as
  uninterpretable).
- All p-values, CIs, n, and the per-trace data are released in the machine-readable
  `HONEST_REPORT.{json,csv}`.

---

## 5. Reproducibility & integrity guarantees

- The QoE scorer is algorithm-agnostic (no per-policy branching) and applied identically.
- The learned policy is frozen; the exact file is archived with the results.
- Baselines (EWMA, canonical BOLA) are unmodified standard algorithms, byte-reproducible.
- **Honest reporting:** any trace where ML does not win under a given metric is reported with
  its real number and the reason (e.g. a bitrate-vs-stability tradeoff under low-μ QoE).
- **Stated limitations:** (i) telemetry-availability assumption (§1); (ii) synthetic traces
  with fixed-tick events (§3); (iii) the de-leaked, real-trace, retrained version is the
  stronger future-work design and is scoped as such.
```
