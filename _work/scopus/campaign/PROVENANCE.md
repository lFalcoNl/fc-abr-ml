# Scopus Ф2 — pinned 5-controller campaign image: provenance

Date: 2026-07-21. Scope: Scopus track, phases Ф2 (image) + Ф3 (campaign) of
`_work/scopus_plan_20260716.md`. Nothing here is committed. The frozen paper
evidence (`backend/heldout_isolated`, `backend/heldout_isolated_ext`), the Herald
KhNU article and `paper_artifacts/` were not modified.

## 1. Images

| Artifact | Value |
|---|---|
| Base image | `adaptivemlstreaming-isolated-runner:latest`, id `01fa487ab9ba`, built 2026-06-23 20:57:44 UTC (the frozen publication image) |
| Campaign image | `adaptivemlstreaming-pensieve-runner:latest`, id `f6a24aa702ce`, full sha256 `f6a24aa702ce67946ccc656daedd137147541c2add547ff598dd0e4ab26f0cc0`, built 2026-07-21 `FROM` the frozen image (supersedes an earlier 420 ms-budget build `96e85ea05701`; the only change is Pensieve's inference budget 420 -> 2000 ms, see section 3) |
| Scorer | committed `scripts/score_linear_qoe.py`, mu_primary = R_max = 16.0, mu_sens = 4.3 |

Built `FROM` the frozen publication image (not the drifted working tree) for the
same reason as the Ф4 ablation: this guarantees the proposed controller, the
trace generator, the QoE module, the classical baselines, `node_modules` and the
headless browser are byte-identical to the paper testbed. The only additions are
the trained-Pensieve baseline and its wiring.

## 2. What differs from the frozen image (per-file, verified)

The Dockerfile is 6 `COPY` layers on the shared frozen base, so by construction
only the copied files can differ. Verified against the Ф4 frozen manifest
(`_work/scopus/ablation/MANIFEST_frozen_image.sha256`):

| File | frozen sha256 (16) | new sha256 (16) | status |
|---|---|---|---|
| `frontend/public/abr/advancedPolicy.js` | e35300af31b16b69 | e35300af31b16b69 | **IDENTICAL** (proposed controller unchanged) |
| `frontend/public/abr/bolaPolicy.enhanced.js` | c1096bbf486830f9 | c1096bbf486830f9 | **IDENTICAL** (BOLA+tel baseline) |
| `frontend/public/abr/mpcPolicy.js` | e3a68dc090a7e810 | e3a68dc090a7e810 | **IDENTICAL** (RobustMPC baseline) |
| `frontend/public/abr/enhanced/throughputPolicy.js` | d47c4d766ad08668 | d47c4d766ad08668 | **IDENTICAL** (EWMA baseline) |
| `backend/experiments/qoe.js` | 5ec47bb5263dea01 | 5ec47bb5263dea01 | **IDENTICAL** (QoE module) |
| `frontend/public/models/v1/advanced_lstm.onnx` | 968f1aa80453458e | 968f1aa80453458e | **IDENTICAL** (paper model) |
| `frontend/public/abr/ml.js` | ee2df03cbdd9ee66 | 8da7ec80c87a25bf | patched (dispatch + deadline) |
| `frontend/public/index.html` | a02f15af41465de2 | 554ffb17500644b9 | patched (roster options) |
| `frontend/public/abr/pensieveTrainedPolicy.js` | (absent) | 0c092da45eddc7b8 | **NEW** |
| `frontend/public/models/pensieve/pensieve_actor.onnx` | (absent) | 9459886b9beb40c4 | **NEW** (Ф1 actor) |
| `frontend/public/models/pensieve/pensieve_chunk_sizes.json` | (absent) | b95b8a11cd158cb6 | **NEW** (Ф1 sizes) |

The four existing controllers (EWMA `ewma_throughput`, RobustMPC `robust_mpc`,
BOLA+tel `bola_enhanced`, proposed `advanced_full`) and the QoE module are
therefore byte-identical to the paper stack; only Pensieve is added.

Pensieve actor sha256 (full): `9459886b9beb40c4b1382b313a0b6547111f8ecccaf864a51c5dfc2ef2b3d247`
(matches the Ф1 model card `onnx_sha256`).

**Mechanically verified across the whole image.** `MANIFEST_pensieve_image.sha256`
hashes all 412 result-determining files (`.js`/`.html`/`.py`/`.onnx`/`.json` under
`frontend/public` + `backend/experiments`, excluding `node_modules`). Diffed against
the frozen manifest: of 409 common files, exactly **2 changed** (`ml.js`,
`index.html`) and **3 added** (`pensieveTrainedPolicy.js`, `pensieve_actor.onnx`,
`pensieve_chunk_sizes.json`), **0 removed** — i.e. **5 files differ, and they are
exactly the 5 the patch touches**. Every other result-determining file, including the
proposed controller, all three classical baselines and the QoE module, is
byte-identical to the paper stack.

## 3. The two patched files (additive only)

### `ml.js`
1. `import { PensieveTrainedPolicy } from "./pensieveTrainedPolicy.js";`
2. `case "pensieve_trained":` -> `new PensieveTrainedPolicy()` (loads
   `/models/pensieve/pensieve_actor.onnx` + `pensieve_chunk_sizes.json`).
3. **Fairness fix (deadline).** `pensieve_trained` added to both `advancedRuntime`
   flags (non-blocking background ONNX/WASM init + a **sane `lastDecision` fallback**),
   and additionally given a **generous 2000 ms** inference budget, instead of the
   default **150 ms + `bitrates[0]` (floor)** fallback that would fabricate a
   floor-locked straw-man Pensieve on any slow tick. Smoke-measured decide latency is
   ~1.4 ms median / 285 ms worst-case over 120 ticks (0/120 over even the old 420 ms),
   so 2000 ms guarantees the deadline never trips across the campaign. A larger budget
   is strictly pro-baseline: it can only let the policy use its own decision, never
   inflate it. This flag governs ONLY init + deadline in `ml.js`; it does NOT grant
   `abrController`'s advanced-only single-owner / no-upward-promotion privilege (that
   keys off the `advanced_*` name prefix, and `pensieve_trained` deliberately does not
   match it — so Pensieve runs in the identical player environment as the
   EWMA/BOLA/RobustMPC baselines).

### `index.html`
Added selectable `<option>`s for `robust_mpc`, `bola_enhanced` and
`pensieve_trained`. `app.js` inits the policy from `algorithmSelect.value`, so
`page.select(algo)` needs a matching option or the wrong policy would run under the
right label. Note: the frozen image's index.html exposed only `mpc`/`bola` as
option values, so it could not, in fact, select the paper's own `robust_mpc` /
`bola_enhanced` roster names — the new image is the first that can run all five
controllers correctly by name.

## 4. Fairness-risk resolutions (Ф1 flagged two)

1. **Inference deadline** — resolved as in section 3; empirically verified in the
   smoke run (see `campaign_findings.md`): measured per-tick ONNX inference is a few
   ms, far under 420 ms, so the deadline never trips.
2. **Segment-cadence reconstruction** — validated in the smoke run before the full
   campaign: the per-tick browser log shows Pensieve advancing its chunk index on
   buffer rising/stale edges and varying its chosen rung with conditions. See
   `campaign_findings.md`.

## 5. Reproducing

```bash
# 1. build the campaign image FROM the frozen publication image
cd _work/scopus/campaign && DOCKER_BUILDKIT=0 docker build \
    -f Dockerfile.pensieve -t adaptivemlstreaming-pensieve-runner:latest .

# 2. run the 5-controller campaign (resumable per controller x profile x seed)
bash _work/scopus/campaign/run_campaign.sh          # all 8 seeds
# PEN_SEED_LIST="8 29 47 61" bash _work/scopus/campaign/run_campaign.sh   # headline subset

# 3. score + statistics (committed metric)
.venv-ml/bin/python3 _work/scopus/campaign/analyze_campaign.py \
    _work/scopus/campaign/results \
    --json _work/scopus/campaign/campaign_results.json \
    --md   _work/scopus/campaign/campaign_table.md
```
