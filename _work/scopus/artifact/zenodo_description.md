<!-- Scopus Ф7: ready-to-paste Zenodo / OSF record description. Prepared 2026-07-21.
No fabricated DOI. Author / ORCID / affiliation are USER-FILL placeholders.
Style: no em dashes. -->

# Zenodo / OSF record description (ready to paste)

> Paste the sections below into the Zenodo (or OSF) "New upload" form. Replace every `[USER-FILL: ...]` before publishing. Do not invent a DOI; Zenodo mints one on publish. Reserve the DOI first (Zenodo "Reserve DOI") so you can paste it into the manuscripts before final submission.

---

## Title

Reproducibility artifact for "A Feasibility-Certified, Reproducibly-Evaluated Learned ABR Controller for Client-Edge Cloud Video Delivery"

## Authors / Creators

- `[USER-FILL: Family name, Given name]` (`[USER-FILL: affiliation / institution / department]`), ORCID `[USER-FILL: 0000-0000-0000-0000]`

*(Add co-authors only if applicable. The default single author is Pavlo Makohon.)*

## Resource type

Dataset (with software components). If depositing on OSF, use a Project with a Data component and a Code component.

## Abstract / Description

This artifact accompanies a study of a learned adaptive-bitrate (ABR) controller for 4K HTTP video streaming, evaluated as the client-edge decision component of a cloud video-delivery pipeline. It contains everything needed to reproduce the paper's numbers from a byte-pinned, no-host-mount Docker testbed.

The artifact supports four results. (1) A feasibility-certification methodology: an exact clairvoyant dynamic-programming bound over the evaluation dynamics, delivered with a certified two-sided numerical bracket (all brackets at most 0.007 QoE units), and cross-validated for realizability by replaying the certified-optimal schedule inside the real HLS.js player. The two-sided outcome refuted a false heuristic ceiling on one scenario (a certified +24.9% of headroom, confirmed reachable in-browser) and exposed a second scenario's simulator optimum as unrealizable under real transport (a certified 4.68 collapsing to -0.38 with 37 to 53 s of rebuffering). (2) A trained learned baseline: a faithful, from-scratch re-implementation of the Pensieve policy class (not the released weights), trained only on training-seed traces, that clears a pre-declared convergence gate against self-tuned classical baselines in its own simulator (+30.0% over the strongest tuned classic). (3) An architecture ablation (10 scenarios x 8 seeds = 80 paired sessions) showing that removing the hand-specified safety envelope multiplies rebuffering by roughly 65 times while producing no significant net QoE gain at the primary weighting, which locates the headline rebuffering result in the safety envelope rather than the learned policy alone. (4) An empirical win-rule plus a controlled, acceptance-gated negative result on scenario-coverage retraining.

All evaluations run in a real Chromium/HLS.js player against an 8-rung 4K ladder over deterministic per-second network traces, scored by the standard linear QoE of Yin et al. (2015) and Mao et al. (2017) at rebuffering weights mu = R_max and mu = 4.3, using a committed deterministic scorer. The paper testbed is preserved as a Docker image so no host state can change a result.

**Honesty notes (please keep in any derived description):** the trained baseline is a re-implementation of the published Pensieve architecture, state, reward, and procedure, not Mao et al.'s released network; its convergence gate certifies competence on this project's held-out generator, not generalization to real networks. The novelty is a recombination of existing ideas (Fugu's probabilistic risk head; piStream/CQIC cross-layer precursors; safe-RL shielding) under an unusually honest evaluation protocol, not a new algorithmic mechanism.

## Methodology

- **Testbed:** Chromium + HLS.js, 8-rung ladder (200 to 16000 kbps), 4 s segments, 15 s buffer target, 120 s sessions, 1 telemetry tick/s, deterministic per-tick trace replay. Closed-loop and wall-clock-locked; the reported per-scenario figure is the central tendency across held-out seeds.
- **Isolation:** a Docker image bakes in every result-determining input (policy, model, classical baselines, QoE module, seeded trace generator) and mounts no host source; the ablation and campaign images are built FROM the frozen image and differ only in the files their patches touch (4 and 5 files respectively, verified by full per-file sha256 manifests).
- **Metric:** linear QoE (Yin/Pensieve), primary mu = R_max = 16, sensitivity mu = 4.3; log QoE for aggregates; a strict triple-win criterion with a 70% anti-farming bitrate floor.
- **Statistics:** paired two-sided Wilcoxon signed-rank, Benjamini-Hochberg FDR correction, 10k-resample bootstrap confidence intervals; a cluster-robust per-scenario check.
- **Feasibility bound:** exact DP over all rung sequences under the teacher-simulator dynamics, with floor/ceil buffer discretization bracketing the true continuous optimum (monotonicity proof), plus a diagnostic browser-replay policy (clairvoyant by design, excluded from all comparison rosters and training).
- **Learned baseline training:** synchronous A2C (16 in-process environments), separate actor/critic, RMSProp, discount 0.99, entropy anneal; trained on seeds {7, 42, 123} with seed 999 held out for gate selection; the eight evaluation seeds are forbidden at load time.

## File list (top level)

- `models/` : the paper model `advanced_lstm.onnx` (`968f1aa8`), the trained Pensieve actor `pensieve_actor.onnx` (`9459886b`) + PyTorch checkpoint, the regime-aware successor `advanced_lstm.onnx` (`5c1af347`), and their metadata / model card.
- `policy/` : the run-era `advancedPolicy.js` (2398 lines, `e35300af`) and the full run-era ABR runtime.
- `scorer/` : `score_linear_qoe.py` (committed deterministic metric) and `qoe.js`.
- `testbed/` : `docker-compose.isolated.yml`, `REPRODUCE.md`, and the frozen image tarball `isolated_runner_image_20260623.tar` (7.45 GB; `docker load` restores the exact paper testbed) hosted as a large-file asset.
- `evidence/` : `heldout_isolated/` (frozen 4-seed), `heldout_isolated_ext/` (reserved 4-seed), `eval_ext5_merged/` (8-seed union), each with a `PROVENANCE.md` and a `SHA256SUMS`.
- `feasibility/` : the exact-DP code + certified-bracket reports + the browser-replay policy and schedules.
- `scopus_evidence/` : the Ф1 Pensieve training package, the Ф4 ablation package (results + analyzer + patch + image manifests), and the Ф3 campaign package (provenance + analyzer + smoke cell; the five-controller results are added once the campaign completes).
- `MANIFEST.md` : the full artifact inventory with per-file sha256 (this record's companion).

A precise, hash-annotated inventory is in `MANIFEST.md`.

## License (suggested)

- **Data** (session JSONs, evidence directories, trace outputs, result tables): **CC-BY-4.0**.
- **Code** (scorer, policies, simulators, analyzers, training code): **MIT**.

State both in the record: "Data files are released under CC-BY-4.0; source code is released under the MIT License."

## How to reproduce

Follow `REPRODUCE.md` in the artifact. In brief: build or `docker load` the isolated image, run the held-out evaluation into a fresh output directory (the runner refuses to overwrite the frozen evidence), then score with `python3 scripts/score_linear_qoe.py <out_dir>`. The ablation and campaign each ship their own `analyze_*.py` and a one-command reproduction block in their findings document.

## Related identifiers

- Companion paper (this study): `[USER-FILL: DOI once assigned]`
- Herald KhNU article (prior work, [P1]): `[USER-FILL: DOI once assigned]`

## Keywords

adaptive bitrate streaming; quality of experience; cloud video delivery; feasibility bounds; dynamic programming; reinforcement learning; LSTM; reproducibility; HLS; Pensieve
