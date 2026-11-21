# FC-ABR proof-of-concept in the fast chunk simulator — findings

Date: 2026-07-22. Scope: de-risk the novel FC-ABR mechanism (buffer-reachability
stall-freedom certificate + quality-within-the-certified-set) IN SIMULATION,
before any browser rebuild. Pure Python, reuses the Ф1 Pensieve simulator. Nothing
committed. Plan: `_work/FC_ABR_PLAN.md`.

---

## VERDICT: NO-GO for the browser rebuild as specified. (NEEDS-WORK on the LCB first.)

FC-ABR does **not** Pareto-dominate the trained Pensieve in simulation. On the
held-out set it wins **0 / 10** profiles on QoE. The GO bar — *~0 rebuffer
everywhere AND aggregate QoE ≥ Pensieve* — is never met by a single
configuration: you can buy ~0 rebuffer **or** competitive bitrate, never both.
Pensieve's operating point sits above and to the right of the **entire**
achievable FC-ABR QoE/rebuffer frontier.

The formal certificate core is **sound and works** (proven lemma, passing unit
test, and empirically 0 stalls once its input bound is valid). The mechanism
fails for one specific, located reason: **the throughput LCB.** A trailing-window
empirical quantile is not a valid lower confidence bound under the sharp
non-stationary fades that define the medium/hard profiles, so the certificate is
fed an optimistic bound and either stalls (bound too loose) or crushes bitrate
(bound shrunk enough to be safe). The whole viability of FC-ABR lives in that
predictor — exactly the risk flagged in the plan (§7: "LCB quality critical …
this is the heart"). Building it and showing it moves the frontier is a cheap
sim task; the browser rebuild is not justified until it does.

---

## 1. Test integrity

The evaluation reuses the identical Ф1 environment that gated Pensieve
(`_work/scopus/pensieve/sim.py`, buffer dynamics, 8-rung ladder 0.2–16 Mb/s,
4.004 s segments, 15 s cap, the 10 project profiles). FC-ABR, Pensieve, BOLA and
RobustMPC play **byte-identical** episodes (same `ChunkEnv(seed=4242)`, same
start offsets). Sanity check: the harness reproduces Pensieve's recorded gate
QoE to the digit — **reproduced 5.182200 vs recorded 5.182200 → MATCH**.

Seed discipline: the LCB risk level was calibrated on **training seeds {7,42,123}
only**; the head-to-head is on **seed 999 at the UNSEEN offsets [17,41,73,101]** —
the same phase alignments Pensieve's own final gate used as its headline and
never selected on. The 8 evaluation seeds stay untouched. FC-ABR has no trained
parameters, so there is nothing to overfit beyond the single frozen δ.

Information tier is held equal to Pensieve/BOLA/MPC: FC-ABR sees buffer level,
measured effective throughput history (`chunk_bits / total_delay`, RTT folded in
exactly as the agent observes it), the ladder and the chunk-size map. No RTT/loss
telemetry, no future trace. Any win would be a mechanism win, not an information
win.

---

## 2. Held-out headline (seed 999, unseen offsets, n = 40 / policy)

| policy | QoE/chunk | rebuffer s | Mb/s | switch | cert. violation | rebuf easy / med / hard | Pareto > Pensieve |
|---|---:|---:|---:|---:|---:|---:|:--:|
| **pensieve** | **5.182** | 2.26 | **6.54** | 7.7 | — | 0.28 / 1.22 / 4.29 | — |
| fcabr_default (δ0.1, H5, up-cap 1) | 3.138 | 6.77 | 4.66 | 9.1 | 0.041 | 0.09 / 9.21 / 7.68 | **False** |
| fcabr_quality (min-LCB, H5, no up-cap) | 3.586 | 2.41 | 4.43 | 6.6 | 0.021 | 0.09 / 3.76 / 2.20 | **False** |
| fcabr_safe (δ0.1, H5, LCB×0.6) | 2.600 | **0.80** | 2.99 | 5.8 | 0.004 | 0.09 / 0.97 / 0.99 | **False** |
| bola (buf_high 15) | 3.987 | 5.81 | 6.82 | 17.9 | — | 0.09 / 7.19 / 7.29 | — |
| robust_mpc (H5) | 3.653 | 4.76 | 4.98 | 8.6 | — | 0.09 / 8.01 / 3.85 | — |

Per-trace QoE, best FC-ABR variant (quality) vs Pensieve: **Pensieve wins all 10**
(easy office 13.20 vs 14.23, stable 13.73 vs 14.73; every medium/hard by a wide
margin). FC-ABR wins **0/10**.

Reading the three FC-ABR rows as a frontier:

* **fcabr_safe** keeps the certificate's promise — rebuffer 0.09 / 0.97 / 0.99 s
  across easy / medium / hard, **below Pensieve on every tier**, total 0.80 s vs
  2.26 s. The buffer-reachability guarantee is real. But bitrate is 2.99 Mb/s
  (< half of Pensieve) → QoE 2.60. Wins the stall axis, loses QoE decisively.
* **fcabr_quality** claws bitrate back to 4.43 Mb/s but reopens 2.20 s of
  hard-tier rebuffer and a 2.1 % violation rate; QoE 3.586, still ≈ 1.6 below
  Pensieve.
* **fcabr_default** is worst of both: 6.77 s rebuffer AND 4.66 Mb/s.

No row is a Pareto win. The frontier is strictly interior to Pensieve.

---

## 3. Why — the mechanism-level root cause (per-chunk evidence)

Chunk-level trace of `home_evening` (offset 17), FC-ABR default:

```
 k rung buf_after  rebuf  LCB Mb/s real Mb/s cert_top
 5    5    14.67    0.00     9.43     7.96      6      <- buffer full, LCB high
 6    6     4.00    1.75     8.26     2.52      6      <- bw COLLAPSED to 2.52,
 7    4     4.00    5.57     5.78     1.33      4         LCB STILL 8.26 -> stall
```

The LCB is the 0.1-quantile of the past 8 throughputs. When bandwidth drops off a
cliff (13 → 2.5 Mb/s in one sample), the past window stays high for K chunks, so
the LCB **lags the fade** and the certificate keeps admitting rungs the link can
no longer carry. The 15 s reservoir absorbs exactly one over-committed chunk;
a sustained fade blows straight through it → multi-second stalls.

The same lag hurts on the way up. On `starlink`, chunks 18–29 the link recovers
to ~20 Mb/s but FC-ABR sits at rung 4 (3 Mb/s) because the trailing LCB **lags
the recovery** — it needs K chunks to climb back — leaving bitrate on the table.

So a trailing empirical quantile is simultaneously **too loose on drops** (→
stalls) and **too tight on rises** (→ wasted bitrate). Calibration confirms this
is structural, not a δ-tuning miss: across the whole δ×H sweep the LCB **coverage
never exceeds ~0.80** (target 0.90 at δ=0.1) — the realised throughput falls below
the "lower bound" ~20 % of the time because the bound is estimated from a
non-stationary past.

The only way to force coverage up (≥0.92) and violations to 0 is to shrink the
LCB globally (margin ≤ 0.6, or window-min), which is what `fcabr_safe` does — and
that is precisely what caves the bitrate to ~3 Mb/s.

Calibration frontier (training seeds {7,42,123}, n=50), Pensieve ref QoE 5.190 /
rebuf 2.73 s / 6.58 Mb/s:

| config | QoE | rebuf s | Mb/s | violation | coverage |
|---|---:|---:|---:|---:|---:|
| default δ0.1 H5 | 3.155 | 6.93 | 4.72 | 0.041 | 0.786 |
| no up-cap | 3.564 | 7.73 | 5.27 | 0.045 | 0.769 |
| min-LCB | 3.622 | 2.61 | 4.52 | 0.026 | 0.814 |
| LCB×0.6 | 2.638 | 0.87 | 3.06 | 0.006 | 0.919 |
| LCB×0.4 | 1.812 | 0.53 | 2.09 | **0.000** | 0.964 |
| min-LCB×0.4 H8 | 1.338 | 0.53 | 1.56 | **0.000** | 0.991 |

Zero violations ⇒ 1.5–2.1 Mb/s. Competitive bitrate ⇒ 2.6–7.7 s rebuffer. There
is no crossover where FC-ABR reaches Pensieve's QoE.

---

## 4. What actually works, and what this means

* The **buffer-reachability certificate is correct.** On the stationary abundant
  link (`stable_wifi`, bw 16.9–17.5 Mb/s, barely moves) the reservoir argument
  admits the top rung with 0 rebuffer, exactly as the plan predicted. When the
  LCB is a valid bound, the guarantee holds and violations are 0. The formalism
  (lemma in `certificate.py`, unit test PASS) is a keeper.
* The **easy-link under-shoot is a fixable policy detail**, not a mechanism flaw:
  FC-ABR reaches rung 7 on office/stable but loses ~1.0–1.8 Mb/s to the +1-rung
  startup ramp (smoothness cap) and mild oscillation on the marginal office link
  (bw 15.9 vs 16 Mb/s top rung). Relaxing the up-cap recovers most of it.
* The **cliff failure is fundamental to a causal LCB.** The medium/hard profiles
  contain sharp, unforeseeable drops (home_evening 13→1.4 Mb/s in one sample;
  starlink obstruction). No causal function of past throughput can lower-bound the
  future across such a drop, and a 15 s buffer cannot span a multi-second fade at
  a high rung. A **hard** never-stall certificate on these traces is therefore
  only obtainable by pricing quality down to the trace minimum. Pensieve wins
  precisely because it does **not** demand a guarantee — it places small,
  well-timed rebuffers to hold high quality most of the time.

This reproduces the project's own prior ceiling (memory: "all-3-fail mechanism
ceiling", "stadium ⊥ fake_recovery", "multiseed +10% runtime-fix ceiling"): the
aggressive-on-easy ⊥ stall-free-on-cliffs tension. The plan hoped the certificate
would *dissolve* it. In simulation it does **not** — it re-encounters the same
ceiling repackaged as a certificate-conservatism dial, because the certificate
adds structure, not information. Without a better predictor, the dial lands
strictly inside Pensieve.

---

## 5. Recommendation

**Do not rebuild the browser controller around FC-ABR yet.** The cheap sim test
has done its job: the certificate mechanism, on its own, cannot Pareto-dominate
Pensieve. The entire remaining upside is concentrated in one component — a
throughput predictor that is genuinely calibrated **and fade-aware** (conformal
regression with a non-stationarity/change-point term, or a learned quantile head;
plan Ф1). That is the thing to prototype next, and it can be validated **in this
same simulator** in hours:

1. Replace `ThroughputLCB` with a fade-aware conformal/learned lower bound.
   Success bar, all measured here already: LCB **coverage ≥ 1−δ on the cliffs
   specifically** (not just aggregate), and the certificate frontier crossing
   Pensieve — i.e. some config with **rebuffer ≤ Pensieve AND QoE ≥ Pensieve** on
   seed-999 unseen. Only if that crossover appears in sim is the browser rebuild
   justified.
2. Honest ceiling to state regardless: with the 15 s buffer cap and truly
   unpredictable cliffs, a *hard* zero-stall guarantee is information-theoretically
   incompatible with Pensieve-level bitrate. The realistic framing is a
   **high-probability** certificate (the plan's own fallback, §7) whose δ trades
   the two — and whether that beats Pensieve is an open question the predictor
   must answer, not an assumption.

If the predictor does not move the frontier in sim, the online-certificate idea is
still a *publishable mechanism* (novel structure, honest ceiling), but not a
Pareto-dominance result, and the browser rebuild should be reconsidered against
option B/C in the plan rather than pursued for a dominance claim it cannot support.

---

## Artefacts (all under `_work/fcabr/`, nothing committed)

* `certificate.py` — LCB estimator, buffer-reachability certificate (+ lemma &
  unit test), FC-ABR policy. `python3 certificate.py` → self-test PASS.
* `evaluate_fcabr.py` — calibration (training seeds) + held-out headline + Pareto
  + soundness + δ×H sensitivity; reproduces Pensieve's gate (MATCH). → `poc_results.json`.
* `knobsweep.py` — the fixable-vs-fundamental knob frontier. → `knobsweep_results.json`.
* `final_headline.py` — both frontier ends on seed-999 unseen. → `final_headline_results.json`.
* `diagnose.py` — per-chunk traces showing the LCB-lag mechanism.
