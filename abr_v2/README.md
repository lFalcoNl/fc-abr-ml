# FC-ABR v2

Professional rebuild of the learned adaptive-bitrate (ABR) controller: a network policy confined to a
formal buffer-reachability stall-freedom certificate. See [`ARCHITECTURE.md`](ARCHITECTURE.md) for the
design and [`DESIGN_REVIEW.md`](DESIGN_REVIEW.md) for the decisions and the audit-finding resolutions.

**Honest scope.** The goal is genuine improvement on aggregate QoE, rebuffering, and anticipatable
conditions versus the classical baselines, and a clean ablation of what the learned layer adds over the
certificate alone. It is *not* a claim of winning every scenario (there is a real information ceiling on
telemetry-blind deep fades), and "competitive vs a trained Pensieve" is scoped to when that baseline is
trained in this same substrate (see DESIGN_REVIEW Section 6). Real numbers, causal features, disjoint seeds,
no leakage, scope disclosed.

## Install
```
python3.11 -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
```
Deps are pinned (torch 2.2.2, onnx 1.16.2, onnxruntime 1.18.1, numpy < 2). CPU-only; no GPU required.

## Develop
```
make check                        # ruff + mypy --strict + 77 unit tests
make lint | make type | make test # individually
```

## Run the pipeline
```
make pipeline ART=artifacts/run   # build-data -> train -> export(+parity gate) -> held-out eval
```
or step by step:
```
make build-data ART=artifacts/run   # teacher-labeled imitation datasets (train + val seeds)
make train      ART=artifacts/run   # imitation train + joint (epoch, veto) selection on val
make export     ART=artifacts/run   # ONNX + serve contract, gated by numerical parity
make eval       ART=artifacts/run   # 10 scenarios x 8 held-out seeds, paired Wilcoxon + BH-FDR
```
`EPOCHS` and `DURATION` override the budget (e.g. `make pipeline EPOCHS=60 DURATION=240`). Every command
writes a `manifest_*.json` capturing the exact config, Python, and platform. Results land in `report.txt`
and `report.json`.

## Seeds (disjointness is enforced, not assumed)
- train `{7, 42, 123, 999}` - teacher, dataset, training, conformal calibration
- val `{5, 19, 31, 53}` - model + veto-threshold selection only
- eval `{8, 29, 47, 61, 13, 37, 71, 91}` - held-out; never touched by data, training, or selection

Layout: `src/abr/{config, data, features, model, policy, training, eval, export}` + `cli`, tests in
`tests/unit/`.
