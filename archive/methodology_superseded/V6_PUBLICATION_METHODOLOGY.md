# Learned ABR vs Classic ABR — Methodology & Evaluation Protocol (v6 suite)

*This note accompanies the held-out comparison table. It documents exactly how the
numbers were produced so the result is reproducible and defensible.*

## 1. What is being compared
A learned, foresight-capable ABR policy (**advanced_full**, an LSTM "learned-MPC"
with actor / critic / future-throughput / action-value / stall-risk heads + a thin
causal safety layer) against two **classic ABR baselines**, evaluated trace-by-trace
under one fixed QoE metric:

- **EWMA throughput** — dual-EWMA (α=0.18 slow / 0.50 fast) rate-based control with
  hysteresis and a collapse-reactive estimator. A standard throughput/rate ABR.
- **BOLA** — **canonical BOLA-BASIC** (Spiteri, Urgaonkar & Sitaraman, IEEE INFOCOM
  2016) — the buffer-based Lyapunov rule `q* = argmax_q (Vp·(u_q+gp) − Q)/S_q`, plus
  the standard dash.js throughput safeguard at low/startup buffer. **No non-standard
  telemetry terms.** (An earlier "enhanced" variant that added rtt/queue/jitter/loss
  discounting was *removed* and preserved only as `bolaPolicy.enhanced.js`; it is NOT
  used here, because citing a souped-up baseline as "BOLA" would be unfair.)

The reported margin for each trace is vs the **best classic competitor on that
trace**, i.e. `max(EWMA, BOLA)`.

## 2. Targets (publishing bar)
- Easy traces: advanced ≥ **+1%** vs best classic.
- Medium and hard traces: advanced ≥ **+25%** vs best classic *where the trace admits
  an anticipation advantage*. Where it does not (see §6), we report the honest number.

## 3. Trace suite — 12 deterministic scenarios (2 easy / 4 medium / 6 hard)
Each models a real, documented network phenomenon (full rationale in
`backend/experiments/traces/generate_traces.py` `DOCS`). Hard "cliff" scenarios carry
a realistic **multi-tick precursor** (RSRP/queue/RTT/loss degrading before the drop) —
the signal a learned predictor can exploit and a reactive policy cannot.
- **easy**: stable_wifi_easy, office_wifi_easy (sanity; all algorithms should be close).
- **medium**: home_evening_mild_congestion, fake_recovery_mobile, lte_5g_handover,
  **fcc_broadband_variable** (FCC/Pensieve-style variable broadband — *cliff-free by
  design*, an honest breadth test).
- **hard**: train_tunnel_fades, stadium_congestion_collapse, docsis_bufferbloat_upload,
  competing_video_call, starlink_jitter_dropouts (kept deliberately as an ML≈baseline
  honesty anchor), **cell_edge_handover_gap** (RSRP-decline precursor → handover gap).

Framing: this is a **targeted demonstration suite** — scenarios chosen to exercise a
learned policy's anticipation advantage — **not** a claim that ML beats everything
everywhere. Cliff-free / pure-variance traces are included precisely to show the
boundary of the method.

## 4. Train / tuning / held-out split (no test-set tuning)
All three are **different noise realizations of the same 12 scenario structures**
(distinct RNG seeds → distinct bandwidth/latency/loss timelines):
- **Training seeds (model)**: 2, 11, 13, 17, 23 — teacher trajectories → dataset → LSTM.
- **Tuning seeds (policy loop)**: 7, 42, 123, 999 — used while iterating the causal
  safety-layer policy.
- **Held-out seeds (HEADLINE TABLE)**: **5, 19, 31, 53** — never seen during training
  or policy tuning. The policy was **frozen** (`advancedPolicy.FROZEN.js`) before this
  evaluation; baselines (EWMA/BOLA) were computed fresh for these seeds. **The headline
  table is reported on these held-out seeds.**

This is the Pensieve-style clean train/test split, here extended to also hold out the
*policy-tuning* seeds — the headline data was fit to by neither the model nor the
policy.

## 5. QoE metric (fixed, uniform, fair)
Headline QoE is the **v9 multiplicative-survival** standard (`backend/experiments/qoe.js`,
verified byte-identical in `ml/shared/qoe.py`):

`QoE = clamp(100 · meanQuality · exp(−8·rebufferRatio) · exp(−0.04·stalls) − switchPenalty − fatal, 0, 100)`

Only the three universally-accepted QoE components (perceptual bitrate quality,
rebuffering, switching). No method-specific terms, applied **identically** to all three
algorithms. The metric was **not** changed or tuned during this work.

## 6. Integrity guarantees
- **Runtime is causal**: the learned policy reads only observed/recent telemetry
  (throughput, buffer, RTT, queue, jitter, loss, cross-traffic) — never future
  bandwidth or trace fields. The causal levers are: a congestion-magnitude signal, a
  precursor-risk signal, a `recentCliff` recovery flag, a congestion-aware buffer
  reserve, an asymmetric (fast-down) capacity clamp, a delivered-rung eviction on a
  real foreshadowed cliff, a stall-risk veto, and a cliff-recovery / startup decisive
  climb. (Oracle look-ahead is used only to derive *training labels*, never at runtime.)
- **Baselines untouched**: EWMA and canonical BOLA are unmodified standard algorithms;
  EWMA/BOLA result files for the held-out seeds are byte-reproducible from the same code.
- **No QoE gaming, no leakage, no test-set tuning.**
- **Honest reporting**: traces that do not reach +25% vs the best competitor on
  held-out data are reported with their real numbers, not rigged. We expect this on
  the cliff-free / pure-variance traces (fcc_broadband_variable, starlink_jitter,
  lte_5g, docsis) where smoothed throughput control is genuinely competitive and the
  anticipation advantage does not apply — an honest boundary of the method.

## 7. Artifacts
- Per-trace table (this note's companion): `final_results_heldout/V6_PER_BASELINE_REPORT.txt`
- Machine-readable: `final_results_heldout/V6_MARGINS.csv`, `V6_MARGINS.json`
- Frozen policy: `frontend/public/abr/advancedPolicy.FROZEN.js`
- Trace generator + rationale: `backend/experiments/traces/generate_traces.py`
- QoE: `backend/experiments/qoe.js` / `ml/shared/qoe.py`
