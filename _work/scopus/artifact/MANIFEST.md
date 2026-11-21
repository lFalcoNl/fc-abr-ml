<!-- Scopus Ф7 artifact deposit: inventory. Prepared 2026-07-21. NOT uploaded.
Style: no em dashes. sha256 shown where cheaply computable on-disk; large image
tarballs and Docker-daemon images are marked for compute-at-deposit-time. -->

# Reproducibility Artifact: Inventory (MANIFEST)

**Project:** Feasibility-certified, reproducibly-evaluated learned ABR controller for client-edge cloud video delivery.
**Manuscripts served:** `_work/scopus/manuscript/scopus_draft_v1.md` (Scopus track) and the companion `_work/new_paper_draft.md`; also underpins the Herald KhNU article and the Scopus/IEEE twins.
**Prepared:** 2026-07-21. **Status:** deposit-ready description; nothing uploaded (no public repo exists yet). All paths are relative to the repository root `/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/`.

**How to read `sha256`:** values shown in full were computed from the on-disk file on 2026-07-21. Items marked `COMPUTE-AT-DEPOSIT` are either multi-GB tarballs (hashing deferred to avoid a long read) or live Docker-daemon images that must first be exported with `docker save` before they have a file hash. Docker images are additionally identified by their content-addressable image id.

---

## 1. Models

| Artifact | Path | sha256 | Description |
|---|---|---|---|
| Paper model (proposed controller) | `paper_artifacts/isolated_image_snapshot/models_v1/advanced_lstm.onnx` | `968f1aa80453458eec7bfad4f3aff65e76346663ab268ae91f94970f71eae797` | The frozen publication model (model_version `968f1aa8`); five-head LSTM used for the [P1] headline, the Section 7 ablation, and the `advanced_full` arm of the campaign. |
| Paper model metadata | `paper_artifacts/isolated_image_snapshot/models_v1/model_metadata.json` | `834cbfc87f30121054bde6fe74e1b6fbc50defd87114a672148a2cfd4a43bfe4` | Label definition, training protocol, normalization refs for the paper model. |
| Paper model normalization | `paper_artifacts/isolated_image_snapshot/models_v1/normalization.json` | `2915749a2e2230b746143dedf2fcea338b5353ef0aa281774dd1f75e93e843c3` | Feature normalization constants baked into the paper run. |
| Paper model feature schema | `paper_artifacts/isolated_image_snapshot/models_v1/feature_schema.json` | `015dc12eb1a7a6cbe5ef11fde98a7065087284ac23c27a17c7debf92b7b2e9d1` | 54-feature input schema for the paper model. |
| Trained Pensieve actor (ONNX) | `_work/scopus/pensieve/pensieve_actor.onnx` | `9459886b9beb40c4b1382b313a0b6547111f8ecccaf864a51c5dfc2ef2b3d247` | Ф1 learned baseline: faithful A2C Pensieve re-implementation (298,760-param actor), opset 14, state[1,6,8] to actor_probs[1,8]. Not the released Pensieve weights. |
| Trained Pensieve actor (PyTorch checkpoint) | `_work/scopus/pensieve/actor.pt` | `9aec8ebb6abd1ea2967ff6e1cff676c7ac10dd5d151cb6181af02a3e68992854` | Source checkpoint the ONNX was exported from; ONNX parity verified at max abs diff 2.98e-7. |
| Trained Pensieve model card | `_work/scopus/pensieve/pensieve_model_card.json` | `9441a483e33fef78bb42a7f175a44464c8a6a296e625a234970b46bab0310e80` | Machine-readable provenance: architecture, hyperparameters, seeds, convergence-gate verdict, hashes, honest `deviations_from_pensieve`. |
| Pensieve chunk-size table | `_work/scopus/pensieve/pensieve_chunk_sizes.json` | `COMPUTE-AT-DEPOSIT` (small JSON) | Real encoded segment byte sizes the Pensieve state row 4 uses. |
| Regime-aware successor model | `_work/model_7of10_regimeaware/advanced_lstm.onnx` | `5c1af347233f997b0b3cef5e2c06a23800a82f473ac1d88afa06c023b5b3cf13` | Successor controller (sha256 `5c1af347`); source of the n=70 win-rule (Section 6.4) and the generalization negative result (Section 8). Distinct from the paper model. |

## 2. Run-era policy and metric code

| Artifact | Path | sha256 | Description |
|---|---|---|---|
| Run-era proposed policy | `paper_artifacts/isolated_image_snapshot/abr/advancedPolicy.js` | `e35300af31b16b69fcc303b01e693277263e7162d6985e165e01caf18e370d6c` | The exact 2398-line `advancedPolicy.js` (model decision plus hand-specified safety envelope) baked into the publication image. The working-tree copy has since drifted; this is the paper version. |
| Full run-era abr runtime | `paper_artifacts/isolated_image_snapshot/abr/` | see `paper_artifacts/MANIFEST.sha256` | Complete ABR runtime of the run (ml.js, mlRuntime.js, classical baselines, BOLA+tel, MPC, EWMA). Per-file hashes in the folder MANIFEST. |
| Committed linear-QoE scorer | `scripts/score_linear_qoe.py` | `bb7cafe58aa0719692cfd4bb756c6bedbc0dcf29f2a35360e722c4cdca741f13` | Deterministic scorer; `linear_qoe()`, mu_primary = R_max = 16, mu_sens = 4.3. Imported directly by the ablation and campaign analyzers so the metric is byte-identical everywhere. (Current HEAD; extended after the score snapshot, so values match `scopus/heldout_scores.json` even though key ordering differs.) |
| QoE module (baked) | `backend/experiments/qoe.js` | `5ec47bb5263dea01badc0845ddbbd2c8880811ae68392c1cc43ee5b590c8a1af` | The in-image QoE module; byte-identical across the frozen, ablation, and campaign images. |
| Reproduction instructions | `REPRODUCE.md` | `COMPUTE-AT-DEPOSIT` | Step-by-step isolated reproduction procedure (build image, run held-out eval, score). |

## 3. Evaluation infrastructure (compose + images)

| Artifact | Path / id | sha256 | Description |
|---|---|---|---|
| Isolated compose | `docker-compose.isolated.yml` | `0aedf2e201798bd1caa7155cbaf85f9b436b2cd415590ccc96c1ca34a3974250` | No-host-mount compose that makes the baked image authoritative. |
| Frozen publication image (tarball) | `_work/isolated_runner_image_20260623.tar` | `COMPUTE-AT-DEPOSIT` (7.45 GB) | `docker save` of `adaptivemlstreaming-isolated-runner:latest`, image id `01fa487ab9ba`, built 2026-06-23 20:57:44 UTC. `docker load -i` restores the exact paper testbed. Compute sha256 at deposit time: `shasum -a 256 _work/isolated_runner_image_20260623.tar`. |
| Pinned campaign image | Docker daemon id `f6a24aa702ce` | `f6a24aa702ce67946ccc656daedd137147541c2add547ff598dd0e4ab26f0cc0` (image id, full) | `adaptivemlstreaming-pensieve-runner:latest`, built FROM the frozen image; adds the trained Pensieve baseline. 5 files differ from frozen (verified). Export with `docker save` before deposit to get a file tarball + hash. Provenance: `_work/scopus/campaign/PROVENANCE.md`. |
| Ablation image | Docker daemon id `965b3be79bc0` | `COMPUTE-AT-DEPOSIT` (export first) | `adaptivemlstreaming-ablation-runner:latest`, built FROM the frozen image; adds the `advanced_model_only` variant. 4 files differ from frozen (verified). Provenance: `_work/scopus/ablation/ablation_findings.md` section 2. |

## 4. Frozen evidence (the paper numbers)

| Artifact | Path | sha256 | Description |
|---|---|---|---|
| Frozen 4-seed evidence | `backend/heldout_isolated/` | per-file (dir; `PROVENANCE.md` inside) | 160 session JSONs, 4 controllers x 10 scenarios x seeds 8/29/47/61, from the paper model. Source of the [P1] 10/10 headline. Carries a `PROVENANCE.md`; the runner refuses to overwrite it. |
| Reserved 4-seed extension | `backend/heldout_isolated_ext/` | per-file (dir; `PROVENANCE.md` inside) | 160 session JSONs, pre-registered reserve seeds 13/37/71/91 through the identical frozen image. |
| 8-seed merged evidence | `_work/eval_ext5_merged/` | per-file (dir) | 320 JSONs = union of the two frozen dirs; the 8-seed view used for the Herald v2 scoring (9/10 wins at mu=R_max, -95.3% rebuffering). Score with `scripts/score_linear_qoe.py _work/eval_ext5_merged`. |
| Committed score snapshot | `scopus/heldout_scores.json` | `COMPUTE-AT-DEPOSIT` | Deterministic score snapshot the scorer must reproduce (values, not byte order). |
| Pinned-artifact folder + manifest | `paper_artifacts/` (`README.md`, `MANIFEST.sha256`) | `MANIFEST.sha256` lists 28 files | The rescued binary artifacts of the publication run with per-file sha256. |

## 5. New Scopus-track evidence (Ф1, Ф4, Ф3)

| Artifact | Path | sha256 | Description |
|---|---|---|---|
| Ф1 Pensieve training package | `_work/scopus/pensieve/` | mixed (see section 1 + dir) | `REPORT.md`, `sim.py` (segment-level simulator), `gate_final.json`, per-seed `final/s{0,1,2}_*`, training logs/CSVs, model card, ONNX + checkpoint. Full learned-baseline provenance. |
| Ф4 ablation package | `_work/scopus/ablation/` | see `MANIFEST_frozen_image.sha256` / `MANIFEST_ablation_image.sha256` | `ablation_findings.md`, `results/` (160 session JSONs), `analyze_ablation.py`, `ablation_patch.diff` (98 added, 0 removed), `stack/` (4 patched files), image manifests (450 files each). |
| Ф3 campaign package | `_work/scopus/campaign/` | see `MANIFEST_pensieve_image.sha256` (412 files) | `PROVENANCE.md`, `campaign_findings.md`, `analyze_campaign.py`, `run_campaign.sh`, `stack/` (5 patched/new files), `_smoke/` (5-controller validation cell). **`results/` is PENDING**: the campaign is still running; the five-controller n=80 table and the advanced-vs-Pensieve Wilcoxon are not yet on disk. |
| Feasibility bound + replay | `_work/feasibility/` | per-file (dir) | `exact_dp.py`, `exact_dp_report.json` / `exact_dp_report_h005.json` (certified brackets), `dp_trajectories/`; plus the browser-replay policy `frontend/public/abr/dpReplay.js` + `dp_schedules.json`. Underpins Section 5. |

## 6. Documents (manuscripts + analysis)

| Artifact | Path | sha256 | Description |
|---|---|---|---|
| Scopus manuscript draft v1 | `_work/scopus/manuscript/scopus_draft_v1.md` | `COMPUTE-AT-DEPOSIT` | This submission's draft (9,070 words); the object this deposit supports. |
| Companion draft | `_work/new_paper_draft.md` | `COMPUTE-AT-DEPOSIT` | Exact-DP + browser-replay companion; the feasibility-methodology source. |
| Scopus plan | `_work/scopus_plan_20260716.md` | `COMPUTE-AT-DEPOSIT` | Phase plan Ф1 to Ф7 (context for reviewers of the artifact). |
| Novelty / venue audit | `_work/audit_full_20260715/` (`E_novelty_priorart.md`, `MASTER_SCHOLARLY.md`) | per-file (dir) | Adversarial novelty + venue-fit audit driving the manuscript's honest framing and citation list. |

---

## Notes and what could not be sourced here

- **Campaign results are PENDING by design.** `_work/scopus/campaign/results/` is empty at preparation time (campaign running, about a 14 h full run; the four headline seeds finish first). Do not deposit an empty results dir; wait for `analyze_campaign.py` to emit `campaign_results.json` + `campaign_table.md`, then add both to the record and fill the manuscript's `[[PENDING]]` markers.
- **Docker images are not single files.** `f6a24aa702ce` (campaign) and `965b3be79bc0` (ablation) live only in the Docker daemon. To deposit them, run `docker save <image> | gzip > <name>.tar.gz` and hash the tarball. The frozen image is already a tarball (`_work/isolated_runner_image_20260623.tar`); its 7.45 GB sha256 was deferred to keep this prep fast.
- **Directory hashes.** For the evidence directories (`backend/heldout_isolated*`, `_work/eval_ext5_merged`, `results/`) deposit a `SHA256SUMS` file generated at deposit time: `find <dir> -type f -exec shasum -a 256 {} + > <dir>.SHA256SUMS`.
- **Repo size.** A full source deposit should exclude `node_modules/` and the 7.45 GB image tar from the code archive; host the image tar as a separate large-file asset on the record.
