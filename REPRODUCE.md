# Reproducing the evaluation

> This guide covers the earlier LSTM/HLS.js paper. Paths under `_work/` were moved out of `main` on
> 2026-12-10; they are on branch `archive/full-2026-12-10`.

This document gives the exact, isolated procedure to reproduce the results in the
paper *"Machine Learning-Based Adaptive Bitrate Control for QoE-Aware 4K Ultra-High-Definition Streaming in Cloud
Environments."* The evaluation runs entirely inside a
Docker image built from this repository; nothing on the host can change a result.

## What is being measured

Four adaptive-bitrate (ABR) controllers — EWMA-throughput, RobustMPC, BOLA+telemetry,
and the proposed LSTM policy (`advanced_full`) — are each driven through a real
HLS.js player over the same deterministic per-second network traces, under a
wall-clock real-time lock. Each session is scored by the **standard linear QoE** of
Yin et al. (SIGCOMM 2015) and Mao et al. / Pensieve (SIGCOMM 2017):

```
QoE = mean_n q(R_n)  -  mu * (1/N) * sum_n T_n  -  mean_n |q(R_{n+1}) - q(R_n)|
```

with `q(R) = R` in Mb/s (linear utility), `T_n` the rebuffering seconds on segment
`n`, and `mu = R_max` (the maximum ladder bitrate, Yin's principle). Results are also
reported at `mu = 4.3` (Pensieve) as a sensitivity check.

## Prerequisites

- Docker Desktop (or Docker Engine) with Compose v2, ~12 GB free disk.
- Python 3 with `numpy` for the scorer (a venv is fine).

## 1. Build the isolated image

```bash
docker compose -f docker-compose.isolated.yml build
```

The image (`Dockerfile`, `COPY . .` + `npm ci`) bakes in every input that determines
a result: the deployed ABR policy (`frontend/public/abr/`), the trained model
(`frontend/public/models/v1/advanced_lstm.onnx`), the classical baselines and QoE
code (`backend/experiments/`), and the seeded trace generator
(`backend/experiments/traces/generate_traces.py`). `docker-compose.isolated.yml`
mounts **no host source** — only an output directory — so the baked image is
authoritative.

## 2. Run the held-out evaluation

> **IMPORTANT (2026-07-15).** `backend/heldout_isolated/` and `backend/heldout_isolated_ext/`
> hold the **frozen paper evidence** (each carries a `PROVENANCE.md`). To reproduce the
> paper numbers you must first restore the pinned configuration — `paper_artifacts/`
> snapshot over the tree, or `docker load` the saved image `_work/isolated_runner_image_20260623.tar`
> — because tree HEAD carries a newer research model/policy that will produce *different*
> results. The runner now **refuses** to write into a directory containing a `PROVENANCE.md`;
> point it at a fresh output dir for any new run:

```bash
OUT_DIR=backend/heldout_rerun bash scripts/run_heldout_isolated.sh
```

This evaluates the roster on the 10-scenario suite across the four **held-out** trace
seeds `8, 29, 47, 61` (disjoint from the `42, 7, 123, 999` seeds used to generate the
training data), one container run per `(scenario, seed)`, writing result JSON to
`$OUT_DIR`. Each run regenerates its trace in-container from the seeded generator
(`SKIP_TRACE_GEN=0`) and uses the baked model with no retraining (`TRAIN_AFTER=0`).
The script is resumable: rerunning skips completed pairs. (To reproduce the frozen run
into the original path you would set `FORCE_OVERWRITE_FROZEN=1`, which destroys the
frozen evidence — not recommended.)

## 3. Score under linear QoE

```bash
python3 scripts/score_linear_qoe.py backend/heldout_isolated --json scopus/heldout_scores.json
```

> **Note (2026-07-15).** The scorer was extended after the score snapshot was committed,
> so its JSON now carries extra keys (`classics`/`ml`) and different key ordering; a byte
> diff against the committed `scopus/heldout_scores.json` is therefore expected. Every
> **value** is identical (verified). The v2 (Herald) 8-seed numbers come from scoring the
> merged evidence: `python3 scripts/score_linear_qoe.py _work/eval_ext5_merged`. The v2
> `.docx` is rebuilt with `_work/v2/build_v2_journal.py` followed by
> `_work/v2/fix_pass/apply_fixes.py` (the builder alone does not include the audit fixes).

The scorer is deterministic: the same result directory always yields the same numbers.
It prints the per-scenario linear-QoE table (at `mu = R_max` and `mu = 4.3`), the count
of scenarios won, and the suite rebuffering / stall-event reductions.

## Determinism and what "reproducible" means here

- **Inputs are bit-reproducible.** Regenerating a trace from the committed generator at
  a given seed yields a byte-identical bandwidth series (verified).
- **Which model/policy (IMPORTANT — 2026-07-02 provenance audit).** The paper numbers
  were produced by model **968f1aa80453458e** and the run-era `advancedPolicy.js`
  (2398 lines), both preserved with sha256s in **`paper_artifacts/`** (see its README)
  and in the saved image tarball `_work/isolated_runner_image_20260623.tar`. The
  CURRENT working tree carries a NEWER research model and an extended policy, so
  reproducing the paper requires first restoring the `paper_artifacts/` snapshot
  (or `docker load`-ing the tarball) — running the procedure on the raw tree HEAD
  evaluates the newer research configuration instead. Full run provenance:
  `backend/heldout_isolated/PROVENANCE.md`.
- **The eval is closed-loop and wall-clock-locked.** Because a real player, transport
  stack and browser are in the loop, the per-second buffer trajectory carries small
  timing variance, most visible as occasional stalls on the deceptive/volatile traces.
  The reported figure for each scenario is therefore the **central tendency across the
  four held-out seeds** (and any additional rounds), not a single-run constant, exactly
  as Section 5.6 of the paper states. Rebuilding the image and repeating the procedure
  reproduces the tables within that small variation.

## Optional: reproduce model training

Training is containerized via `Dockerfile.ml` (`docker compose run --rm ml-tools ...`).
The paper's evaluation model is the pinned artifact in
`paper_artifacts/isolated_image_snapshot/models_v1/advanced_lstm.onnx`
(model_version 968f1aa80453458e, sha256 in `paper_artifacts/MANIFEST.sha256`);
retraining is **not** required to reproduce the results, and the evaluation never
retrains. (`frontend/public/models/v1/` may hold a newer research model.)

## Evidence extension (2026-07-09, pre-registered)

A post-hoc robustness run evaluated the four reserved frozen-test seeds {13,37,71,91}
(rule-based, never trained on; protocol pre-registered in commit 46c8ad2) through the
identical frozen image. Results: `backend/heldout_isolated_ext/` (+ PROVENANCE.md).
Score with `python3 scripts/score_linear_qoe.py backend/heldout_isolated_ext` or merge
with the frozen 4-seed evidence for the 8-seed view (9/10 wins at mu=R_max; the
evening-congestion near-parity win reverses to -4%; fake-recovery widens to +4%;
rebuffering -95.3%). The paper's primary claims remain the pre-declared 4-seed protocol.
