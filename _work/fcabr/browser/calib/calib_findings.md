# FC-ABR browser-timing calibration — findings

Date: 2026-07-23. Scope: recalibrate the FC-ABR stall-freedom certificate so it
HOLDS under real browser transport timing (not just in the simulator), using
TRAINING seeds {7,42,123,999} ONLY, then smoke-verify at held-out seed 8. Nothing
committed. Does not touch Herald / paper_artifacts / heldout_isolated.

> **VERDICT (see §5): _[injected after smoke completes]_**

---

## 1. Problem — the sim certificate stalls in the browser

FC-ABR's buffer-reachability certificate + precursor-conformal LCB Pareto-wins in
the *simulator*, but ported to the real browser testbed the dev-4 campaign showed it
**stalling on cliffs**: `score_dev4.json` aggregate fcabr **QoE@16 = 4.25 < Pensieve
4.96**, fcabr stalling on 8/10 profiles. Root cause: the browser transport/download
timing makes actual next-segment throughput **undershoot the sim-calibrated LCB**, so
a rung the certificate calls "safe" can still drain the buffer to zero.

## 2. Measurement — Round A (raw certificate, kappa=1, TRAINING seeds)

20 cells = 5 cliff profiles × 4 training seeds {7,42,123,999}, ewma warmup per cell,
run under the pinned fcabr-eval image with the certificate instrumented to log every
per-chunk decision (`.fcabr_dec.json` sidecars). Files:
`_work/fcabr/browser/calib/roundA/`.

**Baseline stall (raw certificate = sim knobs kappa=1, B_floor=0):**

| profile | mean stall_s (4 seeds) | per-seed {7,42,123,999} |
|---|---|---|
| lte_5g_handover | 9.52 | 8.0 / 9.0 / 13.0 / 8.1 |
| dsl_crosstalk_retrain | 6.78 | 2.1 / 5.0 / 11.0 / 9.0 |
| train_tunnel_fades | 6.25 | 5.0 / 7.0 / 7.0 / 6.0 |
| wifi_roam_congested_ap | 3.73 | 5.0 / 4.0 / 0.9 / 5.0 |
| starlink_obstruction_cluster | 2.98 | 4.0 / 5.9 / 0 / 2.0 |
| **ALL 20 cells** | **5.85 (total 117.1 s)** | **19/20 cells stall** |

**Browser undershoot of the LCB** (2500 paired per-chunk decisions; analyzer
`analyze_calib.py`, `roundA_undershoot.json`):

- **LCB coverage P(actual ≥ tp_LCB) = 0.717** vs the LCB's sim design 1−δ = **0.80**.
  The browser violates the conformal lower bound **~28 %** of the time — 8 points
  worse than designed. So the "certified" bandwidth floor is optimistic in-browser.
- The undershoot is **tail-driven, not a uniform bias**: the median realized
  download-time penalty vs the certified assumption is **−2.31 s** (the certificate
  is *usually* conservative), but the tail is brutal — **p99 penalty +2.94 s** and a
  **worst realized buffer slack of −6.46 s** (deep rebuffers when a link craters).
- **Mechanism** (per-tick logs): with horizon H=1 and no buffer floor, the
  certificate spends the buffer down to ~2.8 s on the approach to a fade because it
  only guarantees the *next* chunk. When throughput then collapses (e.g. lte handover:
  goodput → 0.39 Mb/s, RTT → 670 ms), even rung-0 can no longer be delivered before
  the ~2 s of buffer drains → stall. There is no cushion banked for the collapse.

## 3. Calibration — fit on TRAINING seeds

Two levers were added as env knobs (`FCABR_KAPPA`, `FCABR_BFLOOR`) in the certificate
(`calib/stack/abr/fcabrPolicy.js`); at kappa=1, B_floor=0 the policy is byte-for-byte
the frozen sim certificate.

- **kappa (multiplicative LCB deflation, `tp_LCB_browser = kappa·tp_LCB_sim`)** —
  restores the conformal LCB's coverage that the browser eroded. Measured coverage
  vs kappa (Round A, 2500 decisions):

  | kappa | 1.00 | 0.95 | 0.90 | 0.85 | 0.80 |
  |---|---|---|---|---|---|
  | P(actual ≥ kappa·LCB) | 0.717 | 0.799 | 0.870 | **0.922** | 0.947 |

  kappa≈0.95 re-attains the 0.80 design; kappa=0.85 over-covers to 0.922 (margin for
  the tail the LCB mis-predicts).

- **B_floor (positive certified buffer floor)** — the reachability check now requires
  the worst-case buffer to stay **≥ B_floor** (not just ≥ 0) over the horizon. This
  banks a cushion so tail collapses have runway, and absorbs the fixed per-segment
  timing overhead (deterministicLossDelay + RTT) the LCB/`rtt_ub` do not model. It is
  additive, so it complements the multiplicative kappa.

**Fit** — offline certificate replay + grid search (`fit_calib.py`, `roundA_fit.json`)
replays the certificate at each (kappa, B_floor) driving the buffer with Round A's
**realized** per-decision goodput/RTT. Self-check: replay at (1,0) reproduces the
actual Round A stalls (replay/actual = 1.34) → trustworthy for *ranking*; it
under-estimates absolute stall *duration* (~up to 10×), so the fit targets **zero
predicted real stall events with margin**, confirmed closed-loop below. Each cell
contributes exactly 1 unavoidable startup event (buffer starts at 0 during
pre-buffering); removing that, the **real** cliff-stall-event frontier is:

```
real stall events (replay events − 20 startup)   rows=kappa, cols=B_floor(s)
kappa\Bf   0    1    2    3    4    5    6
 1.00     190   25    7    5    5    0    0
 0.90      63   14    8    7    0    0    0
 0.85      43   11    6    4    0    0    0
 0.80      28    6    5    3    0    0    0
```

**CHOSEN CALIBRATION: kappa = 0.85, B_floor = 5.0 s.**
- kappa=0.85 → LCB coverage **0.922** (well above the 0.80 design; multiplicative
  margin for the tail undershoot the replay under-estimates).
- B_floor=5.0 s → **+1 s beyond** the kappa=0.85 zero-event frontier (4 s) for
  banking margin.
- **Predicted real cliff stall events: 0** across all 20 training cells (training-seed
  certificate-violation rate → ~0). Cliff mean chosen rung 3.21 → 2.74 (quality traded
  for stall-freedom on the physics-limited cliffs).
- **Abundant-preservation reasoning:** a 5 s floor ≪ the ~15 s buffer abundant links
  hold, and kappa=0.85 barely dents an abundant LCB of 10–40 Mb/s, so office/stable
  should keep reaching ~top rung. **Tested empirically in §4.**
- Baked as the policy defaults and rebuilt into image
  `adaptivemlstreaming-fcabr-calib-runner` (`Dockerfile.calib`); the sim certificate
  is still recoverable with `FCABR_KAPPA=1 FCABR_BFLOOR=0`.

## 4. Held-out smoke — seed 8, mu = R_max (16), ewma warmup

_[injected after smoke completes — calibrated fcabr on office_wifi_easy,
stable_wifi_easy, lte_5g_handover, starlink_obstruction_cluster vs dev-4 baseline]_

## 5. Verdict — GO / NO-GO

_[injected after smoke completes]_

---

## Reproducibility / provenance

- Calibrated policy + instrumented runner: `calib/stack/abr/fcabrPolicy.js`,
  `calib/stack/researchRunner.js` (diff vs frozen = only the kappa/B_floor knobs,
  env→window injection, and the decision-log sidecar).
- Compose (reuses pinned image via bind mounts + knobs): `calib/docker-compose.calib.yml`.
  Calibrated image: `calib/Dockerfile.calib` → `adaptivemlstreaming-fcabr-calib-runner`.
- Runner: `calib/run_calib.sh` (per-(profile,seed) container, ewma warmup + fcabr,
  serial, resumable). Round A: `calib/roundA/`. Smoke: `calib/smoke/`.
- Analysis: `calib/analyze_calib.py` (undershoot), `calib/fit_calib.py` (replay grid),
  `calib/score_smoke.py` (mu=R_max scoring). Artifacts: `roundA_undershoot.json`,
  `roundA_fit.json`.
- **Held-out discipline:** kappa/B_floor were fit on TRAINING seeds {7,42,123,999}
  ONLY. Eval seeds {8,29,47,61,13,37,71,91} were NEVER used for calibration; seed 8
  appears only in the §4 held-out smoke. The full held-out campaign is the *next* step
  (only after a GO), not run here.
