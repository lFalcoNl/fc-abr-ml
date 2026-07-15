# v2 methodology figures — publication-grade redesigns

Redesigns of the two methodology figures that the supervisor flagged (comments
**№14** and **№15**). These are **new, standalone deliverables** in `_work/v2/figs/`;
the FINAL Scopus twins under `scopus/` and the canonical generators under
`_work/scripts/` are **not touched**. A read-only copy of the twin used to verify
component names / equation numbers lives in `twin_ro/` (unpacked `document.xml`
text in `twin_ro/doc_text.txt`).

Both figures are 300-dpi PNG **and** vector PDF, serif (Times New Roman, DejaVu
Serif fallback), grayscale + a single deep-blue accent (`#1f4e79`), Visio-style
rounded rectangles / decision diamonds / directed arrows.

## Files

| file | what it is |
|------|-----------|
| `fig_architecture_v2.png` / `.pdf` | closed-loop, role-lane architecture (answers **№15**) |
| `fig_flowchart_v2.png` / `.pdf` | detailed per-segment decision block-scheme (answers **№14**) |
| `generators/fig_architecture_v2.py` | self-contained generator for the architecture figure |
| `generators/fig_flowchart_v2.py` | self-contained generator for the flowchart |
| `twin_ro/` | read-only unpacked copy of the Scopus twin (provenance / cross-check only) |

Regenerate (native, no Docker):

```bash
.venv-ml/bin/python3 _work/v2/figs/generators/fig_architecture_v2.py
.venv-ml/bin/python3 _work/v2/figs/generators/fig_flowchart_v2.py
```

---

## 1. `fig_architecture_v2` — closed-loop, role-grouped architecture

**Answers supervisor comment №15**: *"погана структура рисунка: нема чіткого
відображення зворотного контуру керування, розмежування ролей компонентів.
бракує деталізації та більш чіткої послідовності дій."* Every part of the
criticism is addressed explicitly:

* **Role separation** — five labelled lanes: `PLAYER / BROWSER` ·
  `TELEMETRY & FEATURE BUILDER` · `LSTM VALUE MODEL (ONNX)` ·
  `POLICY: SAFETY-&-CAPTURE LAYER` · `CLOUD / CDN ORIGIN`. Each block sits in
  exactly one lane.
* **Feedback contour** — one **bold accent** arrow (step ⑥) closes the loop: the
  fetched segment's measured download updates buffer & throughput, which re-enter
  the feature builder on the next 1-s tick. It returns all the way to the
  telemetry input, so the loop is visibly closed to step ①.
* **Action sequence** — a numbered per-segment control cycle **①→⑥** threads the
  lanes left-to-right; intra-lane arrows show the ordered steps inside each lane
  (in particular the ordered safety-gate pipeline in the policy lane).
* **Detail** — the shared trunk (2-layer LSTM, hidden 128, dropout 0.18, additive
  attention), all five heads, the 44×10 `[1,10,44]` tensor with the 9-group feature
  breakdown, the congestion precursor, the 8-rung 4K ladder, and every governing
  equation (Eqs. 4–6, 9–12; Alg. 1 line 12) are named.

A legend distinguishes **data flow** (thin gray) vs **control flow** (medium dark)
vs the **feedback contour** (bold accent).

**Proposed caption (English, journal style):**

> **Figure 1. Closed-loop architecture of the proposed ML ABR controller.** The
> controller runs once per segment as a closed feedback loop across five
> role-separated stages. The HLS.js player exposes per-second cross-layer
> telemetry (①), which the feature builder assembles into a 44-feature, ten-step
> `[1,10,44]` causal tensor, normalises (Eq. 4) and augments with a congestion
> precursor (Eq. 6). A shared two-layer LSTM with additive attention (Eq. 5, ②)
> drives five heads — actor, critic, action-value, a throughput/RTT predictor and
> a calibrated per-rung stall-risk head. The causal safety-and-capture layer (③)
> forms the learned target (Eq. 9), applies the stall-risk veto (Eq. 10), the
> capacity clamp and reserve tiers, the volatility over-commit cap (Eq. 11), the
> measured-capacity capture climb (Eq. 12) and the danger clamp (Algorithm 1,
> line 12), and emits a rung `a*` that never exceeds the measured-capacity
> envelope. The selected rung is requested from the CDN (④) and the 4K segment is
> delivered into the playback buffer (⑤). The **bold feedback contour (⑥)** closes
> the loop: the fetched segment's measured download updates buffer and throughput,
> which re-enter the feature builder on the next decision tick. All inference is
> in-browser ONNX; the layer only ever adjusts the rung within what the link is
> estimated to deliver.

---

## 2. `fig_flowchart_v2` — detailed per-segment decision block-scheme

**Answers supervisor comment №14**: *"має бути детальна блок-схема алгоритму,
виконана у Visio."* A Visio-grade, phase-banded flowchart of the **runtime**
per-second decision, with a decision diamond for every real gate, explicit
yes/no branches, and the closed control loop drawn as a bold contour. It is
faithful to `paper_artifacts/isolated_image_snapshot/abr/advancedPolicy.js`
(`decide()`, `modelTarget()`, `capacityCappedRung()`) and to Algorithm 1 /
Eqs. 4–6, 9–12 of the twin. Nine phases:

1. **SENSE** — decision tick → read causal telemetry → build & normalise the
   44-feature / 10-step window (Eq. 4).
2. **INFER** — LSTM + attention → five heads (Eq. 5); congestion precursor
   `P_t` (Eq. 6); model-valid diamond with the causal-fallback branch.
3. **CANDIDATE** — actor-dominant `π/Q` argmax (Eq. 9); stall-risk veto diamond
   (Eq. 10) with the early-downgrade action; start-up guard.
4. **CAPTURE & HOLD** — measured-capacity capture diamond (Eq. 12); deep-buffer /
   proven-window bridge hold.
5. **SAFETY GATES (may only lower)** — buffer-floor/panic diamond; capacity clamp;
   precursor-aware reserve tiers; up-move discipline diamond.
6. **ANTI-OSCILLATION** — voluntary-downswitch damper diamond; upgrade cooldown.
7. **RISK CAPS (final word)** — danger clamp diamond (Alg. 1 line 12); volatility
   over-commit cap diamond (Eq. 11).
8. **ACT** — clamp to the ladder / capacity envelope; fetch the next segment.
9. **FEEDBACK** — bold contour: playback drains the buffer and the fetched
   segment's measured download updates telemetry → next tick.

**Runtime only** — the flowchart does **not** show any training machinery.
Numeric thresholds appear only where Algorithm 1 states them (collapse-rate 0.2,
buffer 10 s, stall-risk 0.15, 2 consecutive ticks, 2× held capacity, ½ session
buffer); every other condition is qualitative, as in the paper text.

**Proposed caption (English, journal style):**

> **Figure 2. Per-second decision block-scheme of the proposed controller
> (Algorithm 1).** At each one-second segment boundary the controller senses
> causal telemetry, builds and normalises the 44-feature ten-step window (Eq. 4),
> and runs the LSTM value model (Eq. 5) together with the congestion precursor
> (Eq. 6). The learned candidate rung (Eq. 9) passes a per-rung stall-risk veto
> that steps it down before a cliff (Eq. 10), an optional measured-capacity
> capture climb (Eq. 12), and a stack of causal safety gates — panic buffer floor,
> capacity clamp, precursor-scaled reserve tiers, up-move discipline, an
> anti-oscillation damper, the volatility over-commit cap (Eq. 11) and a final
> danger clamp (Algorithm 1, line 12) — each of which can only lower the rung
> except the capacity-proven capture. The chosen rung is fetched and the
> resulting buffer and throughput close the control loop into the next tick. Every
> decision uses only information available at decision time.

---

## Real gate sequence (verified against the code)

The runtime order in `advancedPolicy.decide()` / `modelTarget()` is, exactly:

1. read causal telemetry; build/normalise the 44×10 window (Eq. 4);
2. run the LSTM → 5 heads (Eq. 5); compute congestion precursor `P_t` (Eq. 6);
3. `modelTarget`: candidate `â = argmax(0.80·π + 0.20·Q)` (Eq. 9) → switch
   hysteresis → **stall-risk veto** (Eq. 10) → start-up guard  (or
   `causalFallbackTarget` if the ONNX output is absent/invalid);
4. capture & hold: deep-buffer hold, measured-stretch capture, proven-window
   bridge (Eq. 12);
5. **panic buffer floor** → start-up seed → **capacity clamp** (`capacityCappedRung`)
   → entry-hold pin → target dwell → **buffer-reserve cap** (precursor-scaled) →
   precursor buffer-preserve → delivered-rung eviction → top-rung sustain gate →
   post-dip rebound → **up-move discipline** → HOL-survivability cap;
6. **clean-downswitch damper** (anti-oscillation) → **upgrade cooldown**;
7. V9 block: floor-oscillation climb → post-disruption re-climb → gentle bump →
   **danger clamp** (Alg. 1 line 12) → anti-over-commit top → **volatility
   over-commit cap** (Eq. 11, gated on the model's own stall-risk head);
8. final `clamp(a*, floor, capCap)` → fetch → telemetry feedback → next tick.

## Code ↔ paper reconciliation notes

* **The `0.80 / 0.20` blend is a *runtime* actor/action-value blend, not a
  training blend.** `modelTarget()` (line 2205) computes
  `score = 0.80·π + 0.20·Q`, and the twin's Algorithm 1 line 4 / Eq. 9 present the
  same runtime blend. The task brief called it a "training blend"; that premise is
  incorrect per both the code and the paper. The figure therefore names the step
  faithfully as the **actor-dominant blend of π and Q (Eq. 9)** without printing
  the literal weights — this is accurate *and* keeps any "0.80/0.20" number off the
  runtime figure as requested. (The file's top-of-class comment still cites the
  superseded `0.35/0.65` weights; the P0-fix inline comment at line 2196 documents
  the change to `0.80/0.20`, which is what actually executes.)
* **"Regime fallback"** in the brief maps to `causalFallbackTarget()` — the
  `no` branch of the "Model output valid?" diamond (fires only on ONNX warm-up /
  inference error); it is not an invented stage.
* **Algorithm 1 vs. code ordering.** The paper's condensed Algorithm 1 lists the
  over-commit cap (Eq. 11) *before* the capture (Eq. 12); the deployed code runs
  the capture early (step 7c) and the over-commit cap late (step 9z, the final
  word). The detailed flowchart follows the **code execution order** (a superset of
  Algorithm 1's 13 lines) so it is faithful to what actually runs; the equation
  labels are unchanged.
* **Moderate start-up rung = 480p.** `MODERATE_STARTUP_RUNG = 3` →
  `ladder[3] = 1500 kbps = 1.5 Mb/s = 480p` on the 8-rung 4K ladder — the flowchart's
  "480p" is correct.
* **Buffer ceiling.** The 15-s figure in the code is the *feature clamp* the model
  perceives; the player's real buffer can run deeper (deep-buffer bridge states).
  The architecture figure avoids the contested number and states only that the
  buffer drains at 1× and that an empty buffer means a stall.
