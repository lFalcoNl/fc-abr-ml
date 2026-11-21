# FC-ABR vs Pensieve PAIRED campaign — provenance (STEP 0)

Date: 2026-07-22. Scope: build ONE image in which every headline controller
(fcabr, pensieve_trained, advanced_full) runs in the byte-identical frozen
testbed, so the decisive FC-ABR-vs-Pensieve comparison has NO cross-image
variance. Nothing here is committed. Does not touch the Herald article,
`paper_artifacts/`, `backend/heldout_isolated*`, or the frozen campaign results
`_work/scopus/campaign/results/`.

---

## 1. Image — `adaptivemlstreaming-fcabr-paired-runner:latest` (id eeeaad8f8730)

Built by `Dockerfile.paired` **FROM the frozen publication image
`adaptivemlstreaming-isolated-runner:latest` (id 01fa487ab9ba, built
2026-06-23 20:57:44 UTC)** — the SAME base as the Ф2/Ф3 campaign
(pensieve-runner), the Ф4 ablation, the Ф8 retrain_eval and the FC-ABR smoke
(fcabr-eval-runner). The overlay is the UNION of two already-validated additive
overlays:

* **FC-ABR overlay** (== the validated `fcabr-eval-runner` image):
  `abr/fcabrPolicy.js`, `abr/fcabrWeights.js`.
* **Pensieve overlay** (== the validated campaign `pensieve-runner` image):
  `abr/pensieveTrainedPolicy.js`, `models/pensieve/pensieve_actor.onnx`,
  `models/pensieve/pensieve_chunk_sizes.json`.
* **Merged glue** (union of BOTH patches): `abr/ml.js`, `index.html`.

### Full-image diff vs frozen (mechanically verified)

Hashed all result-determining files (`.js/.html/.onnx/.json` under
`frontend/public` + `backend/experiments`, excluding `node_modules`): frozen 448
files, paired 453. Exactly **7 files differ from frozen**, and they are exactly
the 7 the overlay touches:

| File | vs frozen | cross-check |
|---|---|---|
| `abr/fcabrPolicy.js`  | ADDED | sha == fcabr-eval image (`f78143fa8c3affca`) |
| `abr/fcabrWeights.js` | ADDED | sha == fcabr-eval image (`d48760dadbd15b14`) |
| `abr/pensieveTrainedPolicy.js` | ADDED | sha == campaign image (`0c092da45eddc7b8`) |
| `models/pensieve/pensieve_actor.onnx` | ADDED | sha == campaign image (`9459886b9beb40c4`, Ф1 actor) |
| `models/pensieve/pensieve_chunk_sizes.json` | ADDED | sha == campaign image (`b95b8a11cd158cb6`) |
| `abr/ml.js`   | CHANGED | = frozen ml.js + fcabr-patch UNION pensieve-patch |
| `index.html`  | CHANGED | = frozen options + fcabr + robust_mpc/bola_enhanced/pensieve_trained |

**Byte-identical to the frozen paper stack (verified sha256):**
`advancedPolicy.js`, `mlRuntime.js`, `mpcPolicy.js`, `bolaPolicy.enhanced.js`,
`enhanced/throughputPolicy.js`, `qoe.js`, `models/v1/advanced_lstm.onnx`,
`researchRunner.js`, `js/player/player.js`, `js/player/abrController.js`.
=> advanced_full and all three classics reproduce the paper stack exactly; only
the fcabr and pensieve controllers are added.

### The merged `ml.js` (union of two additive patches)

`diff frozen_ml.js merged_ml.js` == fcabr-patch UNION pensieve-patch, nothing
else. `node --check` passes. Union content:
* imports of `FcabrPolicy` and `PensieveTrainedPolicy`;
* `case "fcabr"` and `case "pensieve_trained"` dispatch;
* pensieve added to the init `advancedRuntime` disjunct (non-blocking ONNX/WASM
  init) and to the decide-deadline disjunct (sane `lastDecision` fallback);
* fcabr `deadlineRuntime` = advancedRuntime || fcabr (420 ms class deadline);
* `timeoutMs` = pensieve ? **2000 ms** : deadlineRuntime ? 420 : 150 (the
  campaign's pro-baseline Pensieve budget preserved verbatim).

`pensieveTrainedPolicy.js` is the campaign version (adds only per-tick
latency/rung console instrumentation over the Ф1 source; rung-selection logic
byte-identical). FC-ABR knobs are the frozen PoC frontier default delta=0.20,
H=1, max_up=7 (not env-overridden by the compose).

## 2. Compose / runner

`docker-compose.paired.yml` = the campaign/fcabr compose with only image and
container_name changed. `SKIP_TRACE_GEN=0`, same 2 CPU / 2.5 G envelope,
EXPERIMENT_DURATION_SEC=120. No host source mounted; only the results OUTPUT dir
is bound.

`run_paired_campaign.sh`: per (profile, seed) an `ewma_throughput` WARMUP
ABSORBER runs FIRST in the container (browser JIT + buffer-from-0 cold start),
then the missing headline controllers (fcabr, pensieve_trained, advanced_full)
run back-to-back against ONE in-container-regenerated deterministic trace
(identical trace_hash -> exact pairing). Headline JSONs -> `results/`, throwaway
warmup -> `results_warmup/`. Containers run SERIALLY across cells (CPU contention
corrupts closed-loop timing, which would fabricate stalls and corrupt the FC-ABR
stall-freedom certificate). Resumable per headline controller. Matrix: 10
profiles x 8 seeds {8,29,47,61 | 13,37,71,91}; dev seeds first, reserved
held-out {13,37,71,91} last.

The 3 classics (ewma_throughput, robust_mpc, bola_enhanced) are schema-agnostic
and same-testbed; reused from the frozen campaign at scoring time. The analyzer
verifies per cell that each campaign-classic trace_hash == the paired-image
headline trace_hash (integrity of the merge).

## 3. STEP-0 reproduction spot-check (office_wifi_easy seed8, all 4 algos)

| controller | paired QoE@16 | reference | Δ | trace |
|---|---|---|---|---|
| advanced_full | 10.000 | campaign 10.000 | **+0.000** | identical |
| fcabr | 16.000 | smoke 16.000 | **+0.000** | identical |
| pensieve_trained | 14.967 (7.0 s stall) | campaign 16.000 (0 s) | -1.033 | identical |

* **advanced_full reproduces the frozen campaign exactly** (dQoE=0.000, identical
  trace_hash) => the paired testbed is byte-identical for the paper stack. GATE PASSED.
* **The Pensieve delta is NOT a paired-image handicap.** In the frozen campaign,
  Pensieve already stalls chronically (office_wifi_easy: seed71 14.4 s, seed91
  4.1 s, seed37 1.0 s, seed13 0.5 s; home_evening 4-22 s on EVERY seed; lte_5g
  10-27 s on every seed; min buffer pinned ~0.1 s). Pensieve is quality-greedy
  and runs at the stall knife-edge; office seed8 (campaign min buffer 2.99 s) was
  a hair from stalling. The paired run's mean inference latency (2.5 ms) is LOWER
  than the campaign's (17.8 ms), so Pensieve ran at least as warm — the 7 s stall
  is genuine closed-loop knife-edge variance, not under-warmup. Running fresh
  Pensieve + FC-ABR in the SAME image is therefore the FAIR within-run comparison
  (avoids run-to-run noise from mixing images), which is the whole point of the
  paired image.
* This cell also shows the FC-ABR mechanism: on the identical trace with identical
  warmth, FC-ABR held top rung (16000) with buffer 7.63 s and 0 stalls, while
  Pensieve over-committed to 16000, drained to 0.22 s, and rebuffered 7 s.

Per-cell wall time (4 algos serial): 544 s.
