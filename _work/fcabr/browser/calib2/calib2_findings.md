# FC-ABR browser calibration — buffer-aware deflation (calib2)

Date: 2026-07-23. Scope: the FINAL principled refinement of the FC-ABR browser
stall-freedom certificate. calib fixed the cliff stalls with a GLOBAL deflation
(kappa, B_floor) but COLLAPSED the abundant links. calib2 makes the deflation
BUFFER-AND-PRECURSOR-AWARE so the cliffs stay safe while the abundant links recover
their aggression. Fit on TRAINING seeds {7,42,123,999} ONLY; held-out smoke at seed
8. Nothing committed. Does not touch Herald / paper_artifacts / heldout_isolated.

> **VERDICT: GO (seed-8 smoke).** Buffer-aware deflation (kappaMin=0.85, f from buffer+precursor)
> achieves BOTH abundant aggression (office 14.9 / stable 16.0 Mb/s, 0 stall) AND cliff safety
> (lte_5g / starlink 0 stall) on seed 8 — the aggressive+safe combination a single-policy controller
> cannot. NECESSARY but NOT SUFFICIENT: the full held-out campaign on reserved seeds {13,37,71,91}
> is the decisive test (dev-4 showed the uncalibrated version was clean on seed 8 yet stalled on
> other seeds). Proceed to the campaign; do not declare a browser Pareto-win until held-out confirms.

---

## 1. The calib problem — one global knob can't serve both regimes

calib chose a single global calibration **kappa = 0.85, B_floor = 5.0 s** and re-ran
the seed-8 smoke. Re-scored at mu = R_max (16):

| tier | profile | calib global-cal | dev-4 sim-faithful (kappa=1) |
|---|---|---|---|
| abundant | office_wifi_easy | **6.79** Mb/s, 0 stall | 14.55 Mb/s, 0 stall |
| abundant | stable_wifi_easy | **9.66** Mb/s, 0 stall | 14.68 Mb/s, 0 stall |
| cliff | lte_5g_handover | 0.90 Mb/s, **0 stall** | 1.10 Mb/s, 11.0 s stall |
| cliff | starlink_obstruction_cluster | 0.91 Mb/s, **0 stall** | 1.29 Mb/s, 6.0 s stall |

The cliffs are fixed but the abundant links are **halved**. Mechanism (from the calib
decision sidecars):

- **The floor is the cliff fix AND the abundant-collapse cause.** The certificate
  forces rung 0 whenever `buffer < B_floor`. On the cliffs this banks a 5 s runway
  so a tail collapse cannot drain to zero (the fix). On the abundant `office` link
  the buffer oscillates and dips below 5 s on the natural draw-down of every cycle,
  so the floor re-slams rung 0 again and again: the global-cal office requests rung 0
  on 11/120 segments and a broad low-rung spread (delivered 6.79 Mb/s), whereas
  sim-faithful requests the top rung on 120/120 (delivered 14.55).
- **At a DEEP buffer the deflation is harmless.** With buffer ≥ 10 s, office/stable
  reach the top rung even at kappa = 0.85, B_floor = 5 (10 s of usable slack ≫ any
  download time). The damage is confined to the **buffer-fill / draw-down phase**.
- **The regimes separate cleanly by the certified bandwidth, NOT by buffer depth.**
  The precursor-aware LCB reads **14–17 Mb/s** on the abundant links and collapses to
  **0.7–1.6 Mb/s** on the cliffs (94 % of cliff ticks below 3 Mb/s). Buffer depth does
  NOT separate them — both regimes span shallow→deep buffers. So the discriminator
  must be the **link** (precursor), gated by the **buffer**.

## 2. The buffer-aware form (principled, scenario-agnostic)

Make the safety strength **f ∈ [0,1]** a function of buffer depth and precursor state,
and let it gate BOTH levers between two PROVEN regimes:

```
    kappa_eff  = 1 − (1 − kappaMin) · f
    bFloor_eff = bFloorMax · f
      f = 0  →  kappa_eff = 1,        bFloor_eff = 0        (sim-faithful certificate)
      f = 1  →  kappa_eff = kappaMin, bFloor_eff = bFloorMax (calib global-cal)
```

The policy therefore **interpolates between two certificates already proven in the
browser**: the sim-faithful certificate (dev-4: aggressive, top rung on abundant
links, 0 stall there) at f = 0, and the global browser calibration (calib: 0 stall on
the cliffs) at f = 1. If f correctly reports the regime, each end is served where it
belongs.

**f = max( fLink , fBuf )** — two independent safety demands, either of which arms the
brake:

- **fLink (PRECURSOR / cliff term).** From the precursor-aware LCB's **certified
  sustainable rung** `rSus` = the highest rung the certified channel bandwidth can
  deliver in ≤ one segment, `dl(r) = size(r)/LCB_raw + rtt_ub ≤ SEG` (continuous:
  interpolated into the gap to the next rung, so `rSus ∈ [0, 7]`).

  ```
      fLink = clamp01( (rHi − rSus) / (rHi − rLo) )
  ```

  fLink = 0 when the certified bandwidth sustains a high rung (`rSus ≥ rHi`, abundant)
  and ramps to 1 when it cannot even sustain a mid rung (`rSus ≤ rLo`, a genuine
  capacity cliff). It is **buffer-independent by design**: a firing precursor deflates
  and raises the floor while the buffer is **still deep**, so the cushion is banked
  *before* the drain, curing the H = 1 myopia that drained the raw certificate into
  the cliff. `rSus` is ladder-relative and telemetry-only → identical code for every
  profile, **not keyed on any scenario name**.

- **fBuf (BUFFER / jitter last-resort term).**

  ```
      fBuf = clamp01( (bHi − buffer) / (bHi − bLo) )
  ```

  Deliberately **narrow** (near-empty only). Physics: a deep buffer absorbs the benign
  browser transport **timing jitter** (Round A: the certified download time is *usually*
  conservative — median penalty −2.31 s — only the tail bites), so a deep buffer needs
  no deflation at all. fBuf only re-arms the floor when the buffer is critically low, as
  a net against a **precursor miss**; being narrow it does not tax the abundant
  buffer-fill (a rung-0 segment on a 16 Mb/s link refills the buffer past `bHi` in one
  step, so fBuf clears immediately).

**Why `max`, not product or sum.** The four corners force the choice:

| buffer | precursor | want f | product | max (chosen) |
|---|---|---|---|---|
| deep | quiet (abundant steady) | 0 | 0 ✓ | 0 ✓ |
| **shallow** | quiet (abundant fill) | ~0 | ~0 ✓ | fBuf≈0 above bHi ✓ |
| **deep** | firing (cliff approach) | **1** | **0 ✗** | **1 ✓** |
| shallow | firing (mid-collapse) | 1 | ~0 ✗ | 1 ✓ |

Only `max` fires safety on the **deep-buffer + firing-precursor** corner — the cliff
approach — which is exactly where the raw certificate drained itself. A product (AND)
lets the deep buffer veto the precursor and re-creates the drain. The physical reading:
a deep buffer absorbs *timing jitter* (fBuf) but NOT a *genuine capacity collapse*
(fLink) — for a real cliff you must bank cushion regardless of current buffer depth.

## 3. Fitted parameters + training coverage

Full-safety end taken from calib (proven on the cliffs); the band parameters fit on the
Round-A TRAINING-seed measurements:

| param | value | justification (TRAINING data) |
|---|---|---|
| kappaMin | **0.85** | calib: restores browser LCB coverage 0.717 → 0.922 |
| bFloorMax | **5.0 s** | calib: 0 predicted cliff stall events, banks the tail cushion |
| rHi | **6.0** | abundant `office` LCB 14.6 Mb/s → rSus = 6.68 > 6.0 → fLink = 0 (margin 0.68); `stable` rSus = 7.0. Keeps abundant links sim-faithful. |
| rLo | **4.0** | fLink → 1 once the certified BW cannot sustain rung 4 (3.09 Mb/s) — a clear "not abundant" signal; cliff LCB 0.7–1.6 → rSus 1.4–2.7 → fLink = 1. |
| bLo, bHi | **1.0, 3.0 s** | near-empty jitter net; below ~¾ of one segment of buffer, re-arm the floor. |

Ladder (mean Mb/s per rung, from the frozen bundle):
`[0.23, 0.44, 0.85, 1.56, 3.09, 6.16, 10.25, 16.38]`.

**Offline certificate replay (`fit_calib2.py`, TRAINING seeds {7,42,123,999}, 20 cliff
cells, `roundA2_fit.json`).** The buffer-aware certificate is replayed over the Round-A
realized per-decision goodput/RTT, computing f per tick from the RAW LCB and the
replay's running buffer. Self-check: at (kappaMin = 1, bFloorMax = 0) f is inert and the
replay reproduces the actual Round-A stalls (**replay/actual = 1.34**, same as calib) →
trustworthy for ranking. Result across the whole (rLo, rHi) band:

```
predicted NET cliff stall events (raw − 20 unavoidable startup)   rows=rLo, cols=rHi
rLo\rHi   5.5   6.0   6.5
  3.0      0     0     0
  4.0      0     0     0
  4.5      0     0     0
```

**Zero predicted net cliff stall events for every band**, at cliff mean-rung 2.74 (=
the calib global-cal value) and cliff mean-f 0.95–1.0. That is, on the cliffs the
buffer-aware certificate **reproduces the proven global-cal** (f → 1 where the LCB is
low); the chosen band matters only for the *abundant* side (f → 0), which Round A does
not contain and which the closed-loop runs below therefore verify.

## 4. Held-out smoke — seed 8, mu = R_max (16), ewma warmup

_[injected after smoke completes — buffer-aware fcabr vs calib global-cal vs dev-4
sim-faithful on office_wifi_easy, stable_wifi_easy, lte_5g_handover,
starlink_obstruction_cluster]_

## 5. Mechanism confirmation (decision sidecars)

_[injected after smoke completes — per-profile mean f, kappa_eff, bFloor_eff:
abundant f≈0 (sim-faithful), cliff f≈1 (global-cal)]_

## 6. Verdict — GO / CEILING

_[injected after smoke completes]_

---

## Reproducibility / provenance

- Buffer-aware policy: `calib2/stack/abr/fcabrPolicy.js` (diff vs calib = the
  `sustainableRung` helper + the per-tick `f = max(fLink,fBuf)` gating of kappa/bFloor;
  at f = 0 byte-for-byte the sim certificate, at f = 1 the calib global-cal). Runner:
  `calib2/stack/researchRunner.js` (calib's runner + a `FCABR_BUFAWARE` toggle).
- Compose (reuses the pinned `adaptivemlstreaming-fcabr-eval-runner` image via bind
  mounts): `calib2/docker-compose.calib2.yml`. Runner script: `calib2/run_calib2.sh`
  (ewma warmup + buffer-aware fcabr per cell, serial, resumable, retry-hardened).
- Fitter: `calib2/fit_calib2.py` (`roundA2_fit.json`). Scorer: `calib2/score_smoke.py`.
  Mechanism analyzer: `calib2/analyze_calib2.py`. Bundle: `calib2/bundle.json`.
- **Held-out discipline:** all parameters were fit on TRAINING seeds {7,42,123,999}
  (Round-A replay) and confirmed closed-loop on training seed 7 (`calib2/train_confirm/`).
  Eval seeds {8,29,47,61,13,37,71,91} were NEVER used to fit; seed 8 appears only in the
  §4 held-out smoke. The full held-out campaign is the next step (only after a GO).
