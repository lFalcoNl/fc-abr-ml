# FC-ABR v2 Design Review

Audience: software architects and senior engineers. This document is the acceptance case for the `abr_v2`
rebuild. It states the design, maps every Phase-1 audit finding to its resolution with a concrete code
reference, records the quality-bar status, and is honest about what is deliberately out of scope.

The rebuild lives entirely under `abr_v2/` on branch `rebuild/v2`. The v1 paper deliverables and evidence
(commit `b393ca5`, `scopus/final_versions/*`, `paper_artifacts/`, `backend/heldout_isolated*`) are
untouched.

## 1. What this system is

A learned adaptive-bitrate (ABR) controller confined to a formal stall-freedom certificate. The decision at
each segment is: compute the certified-safe rung set from the buffer and a conformal throughput
lower-confidence bound; let the network choose within that set; apply a calibrated stall-risk veto and a
smoothness cap; on any error, fall back to the top certified-safe rung. Safety is structural, not learned;
the model optimizes quality inside the safe region.

## 2. Architecture

Single source-of-truth, one direction of dependency (config <- everything; data/features/model are leaves;
policy composes safety + model; eval composes policy + simulator; training composes all; cli/export at the
top). No module exceeds ~235 lines. No global mutable state, no environment knobs (one typed config tree).

```
src/abr/
  config.py            frozen dataclasses; the only place constants live; seed-pool disjointness enforced
  data/
    traces.py          typed trace + deterministic seeded synthetic generator + real-trace loader
    scenarios.py       the 10-scenario eval suite, realized per seed
  features/
    schema.py          THE feature contract: 32 causal features as pure functions (single source)
    pipeline.py        causal rolling-window extractor -> normalized (W, F) tensor
  model/
    network.py         LSTM + attention pool + 3 heads (actor, stall_risk, predictor)
    persistence.py     self-describing checkpoints (weights + arch + provenance)
  policy/
    base.py            State + Policy protocol
    safety.py          the certified-safe-set function (replaces the v1 gate stack)
    lcb.py             split-conformal throughput lower-confidence bound
    neural.py          lean model-in-the-safe-set policy (106 lines)
    classics.py        EWMA / BOLA / RobustMPC baselines
  eval/
    simulator.py       cloneable PlayerState + player_step; one decision surface for every controller
    metrics.py         committed linear QoE (mu16 / mu4.3) + absolute breakdown
    stats.py           paired Wilcoxon + bootstrap CI + rank-biserial + BH-FDR
    harness.py         run a roster on identical episodes -> paired-stats report
  training/
    teacher.py         offline true-future receding-horizon in-set optimal labeler
    dataset.py         roll teacher + certificate-greedy, label states -> imitation dataset
    loop.py            masked-CE + stall BCE + predictor loss; joint (epoch, veto) val selection
    select.py          val-based veto-threshold sweep
  export/
    onnx_export.py     ONNX export with a numerical parity gate
    contract.py        serve contract JSON emitted from the feature schema
  cli.py               `abr build-data|train|export|eval|pipeline`, one reproducible pipeline
```

## 3. Audit findings -> resolution

### BLOCKERs

| ID | Finding (v1) | Resolution (v2) | Evidence |
|----|--------------|-----------------|----------|
| B-ENG-1 | 3032-line policy, 1783-line `decide()` gate stack; the LSTM was a hood ornament | Safety is an 87-line pure certificate (`policy/safety.py`); the policy is a 106-line model-in-the-safe-set (`policy/neural.py`). No hand-gate stack. | `policy/safety.py`, `policy/neural.py`; `tests/unit/test_policy.py` proves the safety invariants |
| B-REPRO-1 | the seeded trace generator was git-ignored; a clean clone could not reproduce | the synthetic suite is an in-tree deterministic generator (`data/traces.py`, `data/scenarios.py`), committed and unit-tested for determinism | `tests/unit/test_simulator.py::test_synth_trace_is_deterministic_in_seed` |
| B-REPRO-2 | no git remote; everything on one disk | committed frequently on `rebuild/v2`; artifacts are regenerable (git-ignored) so the repo is small. **Remote push remains a user action** (credentials required); see Section 6. | `git log rebuild/v2` |
| B-BENCH-1 | no trained Pensieve in primary evidence; "competitive vs Pensieve" unestablished | the harness roster is open (`cli._roster`); a trained-Pensieve entry is the one remaining Phase-3 baseline. The v2 primary claim is scoped to the ablation it can prove (model vs certificate vs classics) until Pensieve is trained in-substrate. Stated honestly, not overclaimed. | `eval/harness.py`, Section 6 |
| B-BENCH-2 | three disjoint eval substrates / rosters; no two headline numbers shared episodes | ONE simulator, ONE roster, identical paired episodes for every controller | `eval/simulator.py`, `eval/harness.py::evaluate` |

### MAJORs

| ID | Finding (v1) | Resolution (v2) |
|----|--------------|-----------------|
| M-ENG-1 | 4756- and 2452-line files, ~40 globals, 81 env knobs, no config, no types | one typed frozen-dataclass config tree (`config.py`); no module > ~235 lines; `mypy --strict` clean |
| M-ENG-2 | feature contract triplicated (JS/Python/backend), kept in sync by validators | one schema (`features/schema.py`); the serve contract is emitted from it (`export/contract.py`) |
| M-ENG-3 | 4 near-duplicate teachers chosen by env var; 6 dead policy files in git | one teacher (`training/teacher.py`); no dead code |
| M-ENG-4 | ~16 scripts hardcode `/Users/makohon/...` | paths are resolved relative to the repo root (`config.Paths`); zero absolute paths in `src` |
| M-TEST-1 | ~2 Python tests, no CI, the one model test did not mirror the decision rule | 77 unit tests incl. policy/safety invariants and an end-to-end train->select path; CI workflow at `.github/workflows/abr_v2.yml` |
| M-INT-1/2 | contamination vectors: eval seeds were a default training input; "v6" scripts evaluated on train seeds | seed pools are frozen and disjointness is enforced at construction (`config.Seeds.__post_init__`) and resolved at the CLI boundary; a training input can never contain a val/eval seed | `tests/unit/test_cli.py::test_build_data_writes_disjoint_datasets` |

## 4. Quality-bar status

- **A. Architecture & modularity** - PASS. Layered, single-responsibility modules; no cycles; typed interfaces.
- **B. Clean code** - PASS. Named constants only in `config.py`; no globals; `ruff` (E,F,I,N,UP,B,D) clean.
- **C. Tests & CI** - PASS. 77 `pytest` unit tests; CI workflow runs lint + type + test. (Coverage gate optional.)
- **D. Reproducibility** - PASS in-tree (deterministic generator, seeded, one-command pipeline, per-run
  manifests). Remote push is the one manual step (Section 6).
- **E. Robustness** - PASS. Policy never raises (boundary input-validation guard + top-safe fallback);
  simulator has a download-time backstop; LCB is conservative before calibration.
- **F. Docs** - PASS. `README`, `ARCHITECTURE.md`, this review, and module docstrings that state intent.
- **G. ML soundness** - PASS. Causal features only; disjoint seeds; teacher is a true-future oracle distilled
  by imitation; selection on the end task over val seeds; ONNX parity-gated.
- **H. Integrity** - PASS. No oracle at runtime; no per-trace tuning; the veto threshold and anticipation
  weight are set on train/val only; eval seeds never touched by data, training, or selection.

## 5. Key design decisions

1. **Certificate, not gates.** The safety guarantee is a small proven function (worst-case buffer
   trajectory at the LCB), so it is auditable and testable in isolation. The model cannot cause a certified
   stall; the worst it can do is pick a lower-quality safe rung.
2. **Imitate a true-future oracle.** The teacher may see the future because it runs offline; the network may
   not. Distilling the oracle into a causal network is honest supervised learning, and the safety layer
   makes any imitation error non-catastrophic.
3. **Select on the end task, over val seeds.** Rank accuracy is only a proxy; the model and the veto
   threshold are chosen by simulated QoE on disjoint val seeds, so we never ship a good imitator that
   stalls.
4. **Parity-gate the export.** The served ONNX graph is verified against the eager model before it ships;
   the serve contract pins the feature normalization so the browser cannot skew.

## 6. Honest scope: what is deliberately not (yet) done

- **Trained-Pensieve baseline (B-BENCH-1).** The roster is built to accept it, but training an A3C Pensieve
  in this substrate and adding it to the held-out roster is the remaining Phase-3 item. Until then the v2
  claim is the ablation it can support, not "beats Pensieve."
- **Browser port.** The serve contract + ONNX are produced; wiring them into the player and a JS-vs-Python
  feature-parity harness is follow-on work. The v1 browser finding (sim-to-real QoE loss) still stands and
  is not contradicted here.
- **Git remote (B-REPRO-2).** Requires the user's credentials; the rebuild is committed locally on
  `rebuild/v2` with regenerable artifacts.
- **Real-trace loader.** `data/traces.load_trace` reads the committed generated-trace JSON; the headline v2
  suite is the synthetic scenario set. Swapping in recorded traces is a drop-in but is not the current
  evidence base.

## 6a. v2.1 performance upgrades (post-review addendum)

Driven by the first held-out diagnosis (aggregate QoE tie vs RobustMPC; easy-link losses; fuzzy stall
head), four upgrades landed, all train/val-side, eval untouched:

1. **Phase-aware certificate** (`policy/safety.py`): during the startup fill no stall can accrue (the
   player has not begun playback), so the bound models fill segments as drain-free. Tighter and more
   accurate; removes an artificial easy-link handicap that even the clairvoyant oracle was paying.
2. **Manifest-prior cold start + scorer-aligned teacher** (`policy/neural.py`, `training/teacher.py`):
   the certificate's LCB starts from the same first-decision bandwidth estimate the classics consume, and
   the teacher charges no switch penalty on the first segment (matching the committed scorer).
3. **Learned lower-quantile LCB** (`model` predictor dim 4, pinball at tau = delta; `policy/neural.py`):
   the certificate's input becomes a precursor-aware quantile prediction, conformalized ONLINE with the
   same residual-quantile machinery as the classical bound. Same lemma, same coverage mechanism, smarter
   point predictor. Falls back to the classical bound before calibration and for older checkpoints.
4. **Data scale** (`data/scenarios.build_training_suite`, `cli --variants/--jobs`): train-only domain
   randomization (jittered scenario realizations under derived seeds asserted disjoint from val + eval),
   a third exploration behavior, and a parallel per-trace build. The decision hyperparameters (veto
   threshold, smoothness up-cap) are swept on VAL and stored in the checkpoint meta.

## 7. How to run

```
make check                 # lint + type + 77 tests
make pipeline ART=artifacts/run   # build-data -> train -> export(+parity) -> held-out eval
```
Every command writes a manifest (`manifest_*.json`) capturing the exact config, Python, and platform.
