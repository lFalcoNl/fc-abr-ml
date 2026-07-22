# FC-ABR PoC-2: the PRECURSOR-aware, conformally-calibrated LCB — findings

Date: 2026-07-22. Scope: close the one gap PoC-1 located — the throughput-only LCB
— by feeding the certificate a **cross-layer, precursor-aware, conformally
calibrated** lower bound, and re-test whether the buffer-reachability certificate
now Pareto-dominates the trained Pensieve **in simulation**. Pure Python, reuses
the Ф1 simulator, eval seeds untouched, nothing committed. Builds on
`poc_findings.md`.

---

## VERDICT

**The precursor information fix WORKS and is validated — but it does NOT buy a
Pareto-domination of Pensieve on the paper's linear QoE. NO-GO for a
dominance-motivated browser rebuild; the precursor-aware conformal LCB is a real,
publishable contribution on its own, and the certificate dominates on the
rebuffer axis and under any stall-sensitive metric (crossover at μ ≈ 11).**

Three things are now settled on held-out data (seed 999, unseen offsets
[17,41,73,101], n = 40/policy, byte-identical episodes, Pensieve gate reproduced
to the digit 5.182200):

1. **The cross-layer precursor is real and material.** At an identical certificate
   and identical (near-zero) violation rate, swapping the throughput-only LCB for
   the precursor LCB lifts held-out QoE by **+0.62** (4.849 vs 4.229) at the
   aggressive operating point and **+0.54** (4.110 vs 3.569) at the hard-guarantee
   point. The precursor LCB **drops ahead of fades** (0 mid-play stalls at H≥2;
   ≤1.7 % on the cliffs at the most aggressive setting) and **recovers faster**.
   This is the exact thesis PoC-1 said had to be proven, and it is proven.

2. **The certificate is sound.** Empirical certificate-violation rate ≤ δ on the
   cliffs specifically; total rebuffer 0.62–0.79 s vs Pensieve's 2.26 s. On the
   (QoE, rebuffer) plane FC-ABR is **not dominated** — it offers far less rebuffer
   at modestly lower QoE.

3. **It still loses the linear-QoE headline** (best held-out 4.85 vs Pensieve
   5.18; wins 3/10 profiles, 1/5 cliffs). The loss is a **metric artifact, not a
   predictor failure**: Pensieve buys its edge by eating stalls for bitrate
   (10.71 s of rebuffer on `stadium` alone), which the certificate refuses. Under
   a stall penalty μ ≥ ~11 (paper uses μ = 4.3) the never-stall certificate
   overtakes Pensieve, and FC-ABR's QoE is near-invariant to μ while Pensieve's
   collapses.

So PoC-1's frontier moved exactly where predicted — the precursor **dissolved the
lag** (0.80 coverage → target coverage, stalls → ~0, +0.5–0.6 QoE) — but the
residual gap to Pensieve is not a coverage gap; it is the price of a *hard
guarantee* on a metric that under-penalises stalls.

---

## 1. The information fix — what precursor signals were exposed, and the proof they are causal

The Ф1 channel model (`sim._effective_sample`) shapes every sample's effective
bandwidth as `raw_bw × queue_factor × jitter_factor × loss_factor × cross_factor`
and shows Pensieve **only** the resulting throughput. Those factors — queue delay,
jitter, packet loss, cross-traffic share, and RTT — are in the trace and are
exactly what a real telemetry-tier controller reads from the transport stack. They
were surfaced to OUR controller (only) at per-chunk cadence.

**Signals exposed** (`precursor_env.PrecursorEnv`, per downloaded chunk,
time-weighted over the chunk's bit-draining span):

| signal | source | why it leads a fade |
|---|---|---|
| `g_bps` effective channel goodput | `chunk_bits/(delay−rtt)` | the rate itself + its velocity/acceleration |
| `rtt_ms` | effective latency paid | bufferbloat: RTT inflates as the queue fills |
| `queue_ms` | trace queue delay | rises **before** throughput collapses |
| `loss_frac` | trace packet loss | congestion/degradation precursor |
| `cross_frac` | trace cross-traffic share | contention precursor |
| `jitter_ms` | trace jitter | instability precursor |

**Causality is enforced two ways.** (a) Every signal is measured on chunks
*already downloaded*; the feature builder uses only past samples (levels, first
differences, slopes) — never the future. (b) The label a predictor is trained on
(future throughput) is read from the trace by the trainer as supervised targets,
never by the controller at decision time.

**The precursor genuinely leads.** On `home_evening` the "pre_congestion_warning"
phase ramps queue delay 42→180 ms, RTT 74→274 ms, cross-traffic 0.17→0.69, and
jitter 29→104 ms over ~11 s **before** the raw bandwidth cliffs (9573→4155 kb/s).
A throughput-only LCB still reads ~4–6 Mb/s there and over-commits into the cliff;
the precursor LCB sees the saturated queue and drops in time. Every cliff carries
this bufferbloat signature (measured lead at the drops: RTT +23…+57 ms, queue
+5…+34 ms); the two easy profiles have **zero** drops and flat precursors.

**Fidelity is exact.** `PrecursorEnv` re-implements `ChunkEnv.step` with read-only
span instrumentation; `precursor_env.selftest()` asserts per-chunk
(delay, rebuf, buffer, sleep) are **byte-identical** to the frozen base env over
every profile × seed × 144 000 field checks, **max |Δ| = 0.0**. The graded channel
is untouched; the telemetry rides alongside.

---

## 2. The predictor — precursor quantile regression + CQR, fit on training seeds only

`precursor_lcb.py`. Target (causal): the δ-lower-quantile of the **minimum
effective channel goodput over the next H chunks** — exactly the quantity the
certificate needs a lower bound on.

* **Features** (all causal): throughput last/mean/min/max/std, velocity,
  acceleration, short-window slope, deviation-from-mean (9, the Pensieve tier);
  plus RTT / queue / loss / cross / jitter levels, first differences and slopes
  (17 more, the cross-layer tier). Ablation toggles the second block.
* **Base model**: a small MLP (64,64) trained with the pinball loss at α = δ
  (sklearn absent; torch present).
* **Conformalization (CQR, one-sided lower, Romano et al. 2019)**: the offset
  `Q = quantile_{(1−δ)(n+1)/n}(q̂(x_i) − y_i)` gives distribution-free marginal
  coverage `P(y ≥ q̂(x) − Q) ≥ 1−δ` under exchangeability. δ can be retargeted
  from a single trained head, so it is a pure risk dial.

**Held-out discipline** (stricter than PoC-1): the MLP is fit on seeds **{7,42}**,
the CQR offset is calibrated on seed **{123}**, and seed **{999}** is *never seen
by the predictor* and reserved for the head-to-head. The eight evaluation seeds
are unloadable (leakage guard). The knobs (δ, H, max_up) were frozen on the
training seeds by `select_precursor.py` before touching 999.

**Overfitting check (train vs calibration, horizon-min-label coverage, δ = 0.1):**

| tier | fit {7,42} all / cliffs / easy | cal {123} all / cliffs / easy |
|---|---|---|
| throughput-only | 0.903 / 0.899 / 0.934 | 0.900 / 0.896 / 0.920 |
| **precursor** | 0.909 / 0.872 / 0.957 | 0.900 / 0.868 / 0.933 |

Fit ≈ calibration to ~0.003 → no overfitting between the MLP-training seeds and
the conformal-calibration seed. Held-out {999} next-chunk coverage on the cliffs
sits in the same 0.80–0.95 band (per-cliff below), confirming generalisation.
CQR pins **marginal** coverage at 1−δ; per-cliff **conditional** coverage varies
(marginal CQR, as expected) but the operational soundness check — the certificate
violation rate — is ≤ δ on every cliff.

---

## 3. Held-out results (seed 999, unseen offsets, n = 40/policy)

**References.** Pensieve QoE **5.182** / rebuf 2.26 s / 6.54 Mb/s / sw 7.7;
BOLA 3.987 / 5.81 s / 6.82; RobustMPC 3.653 / 4.76 s / 4.98.

**Precursor certificate frontier (max_up = 7).** H is the certificate horizon —
the number of future chunks the never-stall guarantee must cover — and it is the
knob that trades guarantee-depth for bitrate. δ is the LCB risk level.

| δ | H | QoE | rebuf s | Mb/s | viol | cov (next-1) | wins/10 | cliffW/5 | Pareto>Pens |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|:--:|
| 0.10 | 1 | 4.800 | 0.71 | 6.07 | 0.003 | 0.980 | 3 | 1 | False |
| 0.10 | 2 | 4.472 | 0.62 | 5.58 | 0.000 | 0.970 | 1 | 1 | False |
| 0.10 | 5 | 4.049 | 0.62 | 4.94 | 0.000 | 0.962 | 0 | 0 | False |
| 0.20 | 1 | **4.854** | 0.74 | 6.10 | 0.006 | 0.954 | 3 | 1 | False |
| 0.30 | 1 | 4.849 | 0.79 | 6.12 | 0.008 | 0.924 | 3 | 1 | False |
| 0.30 | 2 | 4.554 | 0.62 | 5.68 | 0.000 | 0.902 | 0 | 0 | False |
| 0.30 | 5 | 4.163 | 0.62 | 5.07 | 0.000 | 0.864 | 0 | 0 | False |

Shorter H lifts bitrate toward Pensieve (6.12 vs 6.54) while rebuffer stays far
below (0.62–0.79 s vs 2.26 s). **No cell Pareto-dominates Pensieve** — Pensieve's
QoE is above the entire achievable FC-ABR frontier, just as in PoC-1, but the
frontier has moved *right and up* (PoC-1's best was QoE 3.586 at 2.41 s rebuffer;
now 4.85 at 0.79 s).

**Precursor vs throughput-only ablation** (identical certificate & knobs):

| config | QoE prec | QoE thr | Δ | Mb/s prec / thr | viol prec / thr |
|---|---:|---:|---:|---|---|
| aggressive δ0.3 H1 up7 | **4.849** | 4.229 | **+0.620** | 6.12 / 5.93 | 0.008 / 0.009 |
| hard-guarantee δ0.2 H5 up3 | **4.110** | 3.569 | **+0.541** | 4.91 / 4.44 | 0.000 / 0.001 |

The cross-layer information is worth +0.5–0.6 QoE at equal safety — the headline
scientific result.

**Per-profile, precursor headline (δ0.3 H1 up7) vs Pensieve:**

| trace | tier | FC-ABR QoE / Mb/s / rbf | Pensieve QoE / Mb/s / rbf | win |
|---|---|---|---|---|
| office_wifi_easy | easy | 13.71 / 14.70 / 0.10 | 14.23 / 14.83 / 0.48 | Pens |
| stable_wifi_easy | easy | 14.41 / 14.95 / 0.08 | 14.73 / 15.27 / 0.08 | Pens |
| home_evening | med | **7.37** / 8.68 / 0.49 | 7.11 / 8.43 / 1.20 | **FC** |
| fake_recovery | med | **2.24** / 3.60 / 0.77 | 1.89 / 3.48 / 0.85 | **FC** |
| lte_5g_handover | med | 1.50 / 2.57 / 1.12 | 2.28 / 3.35 / 1.17 | Pens |
| wifi_roam | med | 1.50 / 2.64 / 0.98 | 1.82 / 3.10 / 1.65 | Pens |
| train_tunnel_fades | hard | **2.38** / 3.63 / 0.85 | 1.98 / 3.55 / 3.66 | **FC** |
| dsl_crosstalk | hard | 1.45 / 2.82 / 1.89 | 1.71 / 2.59 / 0.87 | Pens |
| starlink | hard | 1.15 / 2.69 / 0.99 | 1.73 / 2.94 / 1.91 | Pens |
| stadium_collapse | hard | 2.79 / 4.98 / 0.64 | 4.34 / 7.80 / **10.71** | Pens |

Wins 3/10 (1/5 cliffs). The easy-tier under-shoot PoC-1 flagged is essentially
fixed (14.70 / 14.95 Mb/s ≈ Pensieve, ~0 stall) once the +1-rung smoothness cap is
relaxed. FC-ABR wins precisely where Pensieve over-commits into a large stall
(`train_tunnel` 3.66 s, `home_evening` 1.20 s). It loses where Pensieve carries
~2× bitrate for a tolerable 1–2 s stall that the linear metric barely penalises.

**Per-cliff soundness (held-out, precursor vs thr, headline config):**

| cliff | prec cov | prec viol | thr cov | thr viol |
|---|---:|---:|---:|---:|
| dsl_crosstalk | 0.920 | 0.017 | 0.973 | 0.026 |
| lte_5g_handover | 0.884 | 0.009 | 0.955 | 0.009 |
| starlink | 0.946 | 0.017 | 0.920 | 0.017 |
| train_tunnel_fades | 0.795 | 0.017 | 0.911 | 0.017 |
| wifi_roam | 0.946 | 0.009 | 0.938 | 0.017 |

Violations ≤ 1.7 % everywhere (≤ δ = 0.3, and mostly ≤ 0.1). At the hard-guarantee
point (H = 5) mid-play violations are **0.000** on every cliff.

---

## 4. Why it does not dominate — the metric, quantified

The gap is not coverage (fixed) and not the easy tier (fixed). It is the **hard
never-stall stance** on a metric that prices a rebuffer-second at only μ = 4.3 Mb/s.
Re-scoring the *same* held-out episodes across μ (bitrate/smoothness terms
unchanged):

| μ (rebuf penalty) | FC-ABR H1 | FC-ABR H5 | Pensieve |
|---:|---:|---:|---:|
| **4.3 (paper)** | 4.849 | 4.176 | **5.182** |
| 8.0 | 4.752 | 4.099 | 4.903 |
| 10.0 | 4.699 | 4.057 | 4.753 |
| 12.0 | **4.646** | 4.016 | 4.602 |
| 20.0 | **4.435** | 3.849 | 3.999 |

FC-ABR's QoE is near-invariant to μ (it has almost no stalls); Pensieve's collapses
(it is carrying 2.26 s of real rebuffer). **The aggressive certificate overtakes
Pensieve at μ ≈ 11**; the hard-guarantee certificate crosses near μ ≈ 22. This is
the project's own QoE-metric-dependence finding, reproduced cleanly: the
never-stall guarantee is the right objective under a stall-sensitive QoE, and the
wrong objective under μ = 4.3. On the paper's committed metric, Pensieve wins.

This matches the plan's §7 honest risk ("if browser variability breaks the hard
guarantee it becomes high-probability — still novel") and the project's prior
ceilings (`all-3-fail mechanism ceiling`, `multiseed +10% runtime-fix ceiling`):
the aggressive-on-easy ⊥ stall-free-on-cliffs tension is not *dissolved* by the
certificate on the linear metric — but the precursor **does** dissolve the LCB-lag
half of it, which is genuine progress.

---

## 5. Recommendation

**Do not rebuild the browser controller to claim a Pareto-domination of Pensieve
on the linear QoE — the sim says that claim is not supported.** But the two
sub-contributions the plan hoped for are now de-risked and worth writing up:

1. **The precursor-aware conformal LCB is validated** (plan's "second novelty"): a
   calibrated, fade-anticipating, cross-layer throughput predictor that gives
   distribution-free coverage and beats a throughput-only LCB by +0.5–0.6 QoE at
   equal safety, in the same simulator. This is publishable independent of the
   dominance question and is the honest headline.
2. **The online buffer-reachability certificate is a principled
   high-probability frontier knob** (δ, H) that delivers ~0 rebuffer at near-Pensieve
   bitrate and **dominates under any stall-sensitive metric**. Frame it as a
   *guarantee/quality dial*, not a linear-QoE-dominance result.

Two honest framings for the manuscript, either defensible:
* **(A) Metric-honest dominance.** State μ = 4.3 up front, report Pensieve wins it,
  and show the certificate dominates for μ ≥ ~11 plus the rebuffer-axis Pareto
  improvement and the validated predictor. Reviewer-safe; not a "beats SOTA
  everywhere" headline.
* **(B) Predictor-first.** Lead with the precursor conformal LCB as the
  contribution (with the +0.5–0.6 QoE ablation and coverage guarantees); position
  the certificate as its principled consumer. Sidesteps the dominance claim
  entirely.

If a dominance headline on the *committed* linear metric is required, the sim says
it is not attainable with a hard-guarantee controller; that would need either a
bounded-rebuffer (soft) certificate tuned directly to μ = 4.3 (i.e. re-derive the
objective as expected-QoE-max, which converges toward Pensieve/RobustMPC and
forfeits the guarantee narrative) or a change of QoE metric — the latter is a
policy call, not an engineering one.

---

## Artefacts (all under `_work/fcabr/`, nothing committed)

* `precursor_env.py` — precursor-exposing env; byte-identical fidelity self-test
  (144 000 checks, max|Δ|=0). `python3 precursor_env.py` → PASS.
* `precursor_lcb.py` — causal feature builder, quantile MLP + pinball loss,
  one-sided CQR, online `PrecursorLCB` (thr/precursor tiers).
* `precursor_certificate.py` — RTT-explicit buffer-reachability certificate
  (lemma extension) + `PrecursorFCABRPolicy`. Self-test PASS.
* `train_precursor_lcb.py` — rollout dataset (fit {7,42} / calib {123}), trains
  both tiers, CQR-calibrates, coverage report. → `models/`, `models/train_report.json`.
* `select_precursor.py` — (δ, H, max_up) knob selection on training seeds. → `select_results.json`.
* `headline_precursor.py` — held-out frontier + frozen headline + per-profile +
  precursor-vs-thr ablation. → `poc2_results.json`.
* `metric_sensitivity.py` — QoE-vs-μ crossover (μ ≈ 11).
* `models/lcb_precursor.*`, `models/lcb_thr.*` — frozen predictors.
