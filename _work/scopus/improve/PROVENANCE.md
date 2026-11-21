# Scopus Ф8 — policy-improvement image: provenance

Date: 2026-07-21. Scope: Scopus track, phase Ф8 (implement + gate the diagnosed
policy improvement). Nothing here is committed. The frozen paper evidence
(`backend/heldout_isolated*`), the Herald KhNU article, `paper_artifacts/` (copied
from, never edited), and the completed Ф2/Ф3 campaign in `_work/scopus/campaign/`
were not modified.

## 1. Images

| Artifact | Value |
|---|---|
| Base image | `adaptivemlstreaming-isolated-runner:latest`, id `01fa487ab9ba`, built 2026-06-23 20:57:44 UTC (the frozen publication image — same base as the Ф4 ablation and Ф2/Ф3 campaign) |
| Improved image | `adaptivemlstreaming-improved-runner:latest`, id `7b6df47de065`, built 2026-07-21 `FROM` the frozen image (4 additive `COPY` layers) |
| Scorer | committed `scripts/score_linear_qoe.py :: linear_qoe`, mu_primary = R_max = 16.0, mu_sens = 4.3 |

Built `FROM` the frozen publication image (not the drifted working tree) for the
same reason as the Ф4 ablation and the campaign: this guarantees the baked model,
the trace generator, the QoE module, the classical baselines, `node_modules` and
the headless browser are byte-identical to the paper testbed **and** to the
campaign that produced the `advanced_full` / `pensieve_trained` results this phase
compares against. The only addition is the `advanced_improved` variant.

## 2. What differs from the frozen image (mechanically verified)

`MANIFEST_improved_image.sha256` hashes all **410** result-determining files
(`.js`/`.html`/`.py`/`.onnx`/`.json` under `frontend/public` + `backend/experiments`,
excluding `node_modules`). Diffed against the Ф4 frozen manifest
(`_work/scopus/ablation/MANIFEST_frozen_image.sha256`): exactly **4 files changed,
0 added, 0 removed**, and they are exactly the 4 the patch touches. **406 files are
byte-identical**, including the paper model, all four classical baselines and the
QoE module.

| File | frozen sha256 (16) | improved sha256 (16) | status |
|---|---|---|---|
| `frontend/public/abr/advancedPolicy.js` | e35300af31b16b69 | b7f077810cc31b9e | patched (abundantSteadyTop release) |
| `frontend/public/abr/ml.js` | ee2df03cbdd9ee66 | f954f9fa046d11a5 | patched (dispatch + deadline) |
| `frontend/public/index.html` | a02f15af41465de2 | c4fbfff1a947584d | patched (roster option) |
| `frontend/public/js/player/player.js` | ae73454cff13aa63 | 80bd65281bce59dc | patched (startup allowlist) |
| `frontend/public/models/v1/advanced_lstm.onnx` | 968f1aa80453458e | 968f1aa80453458e | **IDENTICAL** (paper model, unchanged) |
| `frontend/public/abr/bolaPolicy.enhanced.js`, `mpcPolicy.js`, `enhanced/throughputPolicy.js`, `backend/experiments/qoe.js` | — | — | **IDENTICAL** (baselines + QoE) |

The improved image also verified equal, file-by-file, to the patched stack in
`_work/scopus/improve/stack/` after the build (the 4 `COPY`'d files match byte-for-byte).

## 3. The four patched files (additive; advanced_full byte-identical in behaviour)

The full unified diff is `_work/scopus/improve/improve_patch.diff` (+139 lines,
4 in-place condition extensions, 0 lines of advanced_full logic removed).

### `advancedPolicy.js` (+105 / 3 in-place)
Adds the variant-gated predicate `abundantSteadyTop` (init `false`; assigned only
inside `if (this.variantName === "advanced_improved")`), and extends three gate
conditions so the predicate releases the top rung:
1. **Predicate** (after the genuineCongestion re-clamp): the five conjunctive
   conditions from diagnosis §6 — (1) `capacityCap >= top`, (2) `buffer >= reqTop+2`,
   (3) `genuineCongestion === false`, (4) short-horizon throughput CoV < 0.10,
   (5) learned top-rung `stallRisk < 0.05` (defaults to 1.0 = suppress if inference
   failed).
2. **Gate ~1636** (top-rung sustained-capacity, `smoothTp < top*1.10 -> top2`):
   `... && !abundantSteadyTop`.
3. **Gate ~1836** (two-tick sustained-capacity proof in the up-move discipline
   block, `decision > sustainedCap -> prevFinalTgt`): the `sustainedCap` clause
   gated with `&& !abundantSteadyTop` (the `buffer < upMinBuf` floor stays active).
4. **cleanDecisiveClimb ~1948** (cooldown bypass): `... || abundantSteadyTop` so
   the released climb is decisive.

Why three gate sites (the diagnosis named only cleanDecisiveClimb): per-tick
inspection of the campaign's `advanced_full` on the easy tier showed `smoothTp`
never reaches `top*1.10 = 17600` (office max 16355 / stable max 17471), so gate
~1636 maps `top -> top2 (highRung=10000)` on every tick — the **proximate** cap that
pins the easy tier at 10000. Once ~1636 is released, `decision=top` reaches the
up-move block where the 1.0x two-tick proof (`sustainedCap ~= effNow ~= 15960 < top`)
re-clamps it on office_wifi. All three must be released together, only under the
five conditions. Every other gate — the `genuineCongestion` re-clamp, the
buffer-reserve cap, the anti-overcommit `buffer>=7 -> highRung` gate, and the learned
stall-risk eviction — **stays ACTIVE**, so the release is strictly safer than the
Ф4 `model_only` arm (which bypasses ALL of them).

For advanced_full and every other variant `abundantSteadyTop` is `false` by
construction, so `... && !false` / `... || false` reduce to the original
expressions -> **behaviourally byte-identical**.

### `ml.js` (+21 / 0)
`case "advanced_improved":` -> `new AdvancedPolicy("/models/v1/advanced_lstm.onnx",
"advanced_improved")` (SAME model path as advanced_full), plus `advanced_improved`
added to both `advancedRuntime` flags -> it gets the **same** non-blocking background
init and the **same 420 ms** inference deadline + sane `lastDecision`/target fallback
advanced_full gets (NOT Pensieve's special 2000 ms). Smoke-measured advanced decide
latency is ~1.3 ms median / <400 ms worst over 120 ticks, 0/120 over 420 ms.

### `index.html` (+1 / 0)
`<option value="advanced_improved">` so `page.select("#algorithmSelect", algo)`
resolves the new label.

### `js/player/player.js` (+12 / 1 in-place)
`advanced_improved` added to the startup-bootstrap allowlist, held CONSTANT with
advanced_full so the comparison is a one-factor test of the top-rung release (not a
startup-level delta) — mirrors the Ф4 ablation's handling of `advanced_model_only`.

## 4. Reproducing

```bash
# 1. build the improved image FROM the frozen publication image
cd _work/scopus/improve && DOCKER_BUILDKIT=0 docker build \
    -f Dockerfile.improve -t adaptivemlstreaming-improved-runner:latest .

# 2. run advanced_improved across 10 scenarios x 8 seeds (resumable per cell, SERIAL)
bash _work/scopus/improve/run_improve.sh

# 3. score all three algos on identical cells with the committed metric + apply gate
.venv-ml/bin/python3 _work/scopus/improve/analyze_improve.py \
    _work/scopus/improve/scoring \
    --json _work/scopus/improve/improve_scores.json \
    --md   _work/scopus/improve/improve_table.md
```

## 5. Evaluation-integrity note (CPU discipline)

The closed-loop browser testbed's warmup buffer build is sensitive to host CPU
contention: an initial spot-check run CONCURRENTLY with heavy image-hashing/`docker cp`
produced a starved warmup (start buffer 6.1 s vs the campaign's 13.7 s on an
IDENTICAL trace, `trace_hash` matching) and a spurious advanced_full oscillation.
All reported eval runs are therefore executed SERIALLY with no concurrent heavy work,
matching the campaign's conditions. The clean-run advanced_full reproduction check is
in `improvement_findings.md`.
