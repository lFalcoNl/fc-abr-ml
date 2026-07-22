# FC-ABR browser port — provenance

Date: 2026-07-22. Scope: faithfully port the FC-ABR controller (buffer-reachability
stall-freedom certificate + precursor-aware conformal LCB) from the validated sim
PoC-2 into the REAL browser testbed as a NEW algorithm `fcabr`, and smoke-test
whether the simulator's Pareto win at the paper's PRIMARY metric (mu = R_max = 16)
transfers. Nothing here is committed. Does not touch the Herald article,
paper_artifacts, backend/heldout_isolated*, or frozen campaign results.

---

## 1. What FC-ABR is (recap of the sim contribution being ported)

Two pieces, from `_work/fcabr/{certificate,precursor_lcb,precursor_certificate}.py`
(validated in `_work/fcabr/poc2_precursor_findings.md`):

1. **Buffer-reachability certificate** (`certified_safe_set_rtt`). Given buffer
   `b0`, an LCB on channel goodput `bw_lcb`, a conservative RTT upper bound
   `rtt_ub`, per-rung REAL chunk sizes and the segment duration, simulate the
   worst-case buffer trajectory over horizon `H`:
   `dl(r,n) = size_bits(r,n)/bw_lcb + rtt_ub`,
   `b_{n+1} = min(b_max, max(0, b_n − dl) + seg)`. Rung `r` is **certified-safe**
   iff `dl ≤ b_n` for every `n ∈ [0,H)`. The policy plays the **highest** certified
   rung (quality-max within the certificate) with a smoothness up-cap `max_up`;
   down-shifts are never capped (a shrinking certificate is obeyed immediately).
   Cold start (`bw_lcb` undefined) certifies only rung 0.

2. **Precursor-aware conformal LCB** (`PrecursorLCB`). A small quantile MLP
   (26 → 64 → 64 → 1, ReLU) over CAUSAL cross-layer features — throughput
   last/mean/min/max/std/velocity/accel/slope/dev (9) + RTT/queue/loss/cross/jitter
   levels, first-differences and slopes (17) — trained with the pinball loss at
   α = δ, then conformalized with a **one-sided CQR lower offset** (Romano et al.
   2019) for distribution-free coverage ≥ 1−δ. `lcb() = MLP(x) − Q`, floored.

Winning PoC frontier cell (held-out seed 999): **δ = 0.20, H = 1, max_up = 7** —
QoE 4.85, rebuffer 0.74 s at mu = R_max (Pensieve 4.30 / 2.26 s). This is the
browser default; δ (via a precomputed CQR offset), H and max_up are env knobs
(`window.__FCABR_DELTA__ / __FCABR_H__ / __FCABR_MAXUP__`).

---

## 2. Frozen weights — extraction and faithfulness

`extract_weights.py` LOADS the frozen `_work/fcabr/models/lcb_precursor.*`
(MLP state_dict + scaler) — it does **not** retrain. It only **re-targets** the
CQR offset to δ ∈ {0.10, 0.20, 0.30} with the SAME procedure
(`cqr_lower_offset`) on the SAME calibration seed **{123}** (a sim TRAIN seed).

* **Held-out discipline preserved.** The MLP was fit on sim seeds {7,42}, the CQR
  offset calibrated on {123}. The browser eval seeds {8, 13, 37, 71, 91} are
  NEVER loaded (sim loader leakage guard `FORBIDDEN_EVAL_SEEDS`). The LCB is
  therefore calibrated only on training data, never on eval data.
* **Faithfulness proof.** The re-derived δ = 0.10 offset reproduces the stored
  `lcb_precursor.json` value **−0.02337173190875208 to 0.0e0**. → the extraction
  pipeline is byte-faithful to the frozen predictor.

Frozen CQR offsets (calib seed 123): δ0.10 = −0.023372, **δ0.20 = −0.085975**,
δ0.30 = −0.146258 Mb/s. (Negative Q ⇒ the conformal step nudges the slightly
conservative quantile head up — faithful to the sim.)

Outputs (inlined, no fetch dependency):
* `stack/frontend/public/abr/fcabrWeights.js` — `FCABR_BUNDLE` = {MLP layers,
  scaler mu/sd, δ-keyed CQR offsets, real HLS per-rung/per-chunk sizes in bits}.
* `stack/frontend/public/models/fcabr/fcabr_lcb.json` — same bundle (artifact).

**Chunk sizes** are the REAL VBR HLS byte sizes (`_work/scopus/pensieve/video_sizes.json`),
verified **byte-identical** to the browser's `pensieve_chunk_sizes.json` and to the
`backend/hls/v0..v7` encodes the testbed actually downloads (8 rungs × 60 chunks;
rung 7 varies 7.82–8.66 MB, so real sizes matter — nominal CBR would mis-certify).

---

## 3. Browser feature mapping (the causal-correctness audit)

The sim LCB consumes a per-chunk telemetry dict; the browser already emits every
signal in `abrController.js`'s `metrics` (built from `deterministicLoader` +
`telemetry.js`). The download model in `deterministicLoader.normalizeTraceSample`
sets `state.deliveryRate = effectiveBandwidth` (shaped goodput) and
`state.rtt = effectiveLatency` (base latency + queue + jitter·0.45 + loss·1400).
`metrics.throughput` is that effective goodput; `metrics.rtt_ms` is that effective
latency. Mapping (all measured on the just-downloaded fragment ⇒ causal):

| sim tel key | browser source | unit handling (matches sim `build_features`) |
|---|---|---|
| `g_bps` (effective channel goodput, RTT-excluded) | `metrics.throughput` (kbps, = effectiveBandwidth) | ×1000 → bits/s; feature ÷1e6 → Mb/s |
| `rtt_ms` | `metrics.rtt_ms` (= effectiveLatency) | feature ÷100 → units of 100 ms |
| `queue_ms` | `metrics.queue_delay_ms` | feature ÷100 |
| `loss_frac` | `metrics.packet_loss` | `>1 ? /100 : x` (identical to sim `_raw_precursors` and to the loader's own normalisation) |
| `cross_frac` | `metrics.cross_traffic` | clamp[0,1] (identical to sim) |
| `jitter_ms` | `metrics.jitter_ms` | feature ÷100 |

Both sides feed the frozen scaler identically-scaled inputs. The certificate reads
`b0 = metrics.buffer_s` (s) and the same seg = 4.004 s, b_max = 15.0 s constants.

**Semantic caveat carried into the smoke (a genuine sim→real question):** the
browser's shaping formula (`queueFactor/jitterFactor/lossFactor/crossFactor` in
`deterministicLoader`) is NOT the sim's `_effective_sample`, and the browser adds a
`deterministicLossDelay` to fragment completion that the certificate's `rtt_ub`
(recent-max RTT) does not explicitly model. The LCB's throughput margin is expected
to absorb this; whether it does in closed loop is exactly what the smoke tests.
Reported honestly either way.

---

## 4. Numeric cross-check (JS port == frozen Python sim)

`xcheck_gen.py` (frozen sim) → `xcheck_cases.json` → `xcheck_run.mjs` (JS port).
600 randomized states × H ∈ {1,2,5}, including cold start:

* CQR δ0.20 offset: JS vs Python **Δ = 0.0e0**
* LCB channel-goodput bound: max relative error **8.2e-6** (float32 vs float64 MLP)
* `rtt_ub`: max abs error **0.0e0**
* certified-safe-set element mismatches: **0 / 4800**
* top-rung mismatches: **0 / 1800**

→ **XCHECK PASS**: the browser numeric core is byte-faithful to the sim.

---

## 5. Testbed image — FROM the frozen publication image

`Dockerfile.fcabr` builds `adaptivemlstreaming-fcabr-eval-runner` **FROM
`adaptivemlstreaming-isolated-runner:latest` (id 01fa487ab9ba)** — the same frozen
testbed as the Ф2/Ф3 campaign, Ф4 ablation and Ф8 retrain_eval (reuses that
FROM-image overlay pattern). Overlay = ONLY the FC-ABR controller stack:

* `abr/fcabrPolicy.js` — NEW (certificate + LCB; test hook `__fcabrTest`).
* `abr/fcabrWeights.js` — NEW (frozen weights + offsets + chunk sizes).
* `abr/ml.js` — frozen ml.js + `case "fcabr"` dispatch + advanced-class 420 ms
  inference deadline (`deadlineRuntime`, not the 150 ms floor).
* `index.html` — frozen index.html + `<option value="fcabr">` (page.select needs it).

**NOT overlaid** (inherited byte-identical, so advanced_full / pensieve / the four
classics run exactly as in the campaign): `advancedPolicy.js`, `mlRuntime.js`,
`js/player/player.js`, `abrController.js`, `qoe.js`, the trace generator, the model
bundle, node_modules, the headless browser. player.js is deliberately not touched —
its advanced-only startup bootstrap returns the floor rung for fcabr, which is
exactly the certificate's cold-start (only rung 0 certified).

`docker-compose.fcabr.yml` = the campaign compose with only image/container names
changed; `SKIP_TRACE_GEN=0` so the in-container seeded generator reproduces the
SAME deterministic trace per (profile,seed) the campaign used ⇒ cell-identical
comparison. Same resource envelope (2 CPU / 2.5 G), serial discipline.

---

## 6. Smoke protocol

`run_smoke.sh` — seed 8, 4 profiles (office_wifi_easy, stable_wifi_easy [abundant];
lte_5g_handover, starlink_obstruction_cluster [cliffs]). Per container, `ewma_throughput`
runs FIRST as a **warmup absorber** (browser JIT + buffer-from-0 cold start) so
`fcabr` runs WARM — matching the campaign, where ML runs last after ewma/mpc/bola/
pensieve. Containers serial across profiles. Scored with `scripts/score_linear_qoe.py`
at mu = R_max (primary) and mu = 4.3 (sensitivity). Verdict in `smoke_findings.md`.
