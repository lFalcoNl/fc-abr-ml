# B — Reproducibility + Code-vs-Paper Methodology Audit (hostile referee)

Date: 2026-07-15. Auditor role: hostile reproducibility referee. Scope: paper_artifacts/,
REPRODUCE.md as-written, v2 build pipeline, code-vs-paper methodology claims, environment.
All evidence/artifacts treated READ-ONLY (every rerun redirected to scratch; byte-compares
against committed outputs; frozen dirs untouched).

---

## 1. ARTIFACTS (paper_artifacts/)

| # | Check | Result |
|---|-------|--------|
| 1.1 | `MANIFEST.sha256` verification (`shasum -a 256 -c`) | **PASS** — 28/28 OK, exit 0 |
| 1.2 | Manifest coverage | **PASS** — 28 entries = exactly the 28 files under `isolated_image_snapshot/` (22 abr incl. `enhanced/`, 5 models_v1, qoe.js); nothing untracked, nothing missing |
| 1.3 | Model version string | **PASS** — snapshot `model_metadata.json` → `model_version: 968f1aa80453458e`, `onnx_sha256: 968f1aa8…f797` = MANIFEST entry for `advanced_lstm.onnx` (version = sha prefix, self-consistent) |
| 1.4 | Policy snapshot line count | **PASS** — `advancedPolicy.js` = exactly **2398** lines (README/PROVENANCE claim "2398") |
| 1.5 | Image tarball | **PASS** — `_work/isolated_runner_image_20260623.tar` exists, **7,999,981,056 bytes** (= 7.45 GiB / 8.0 GB; PROVENANCE says "7.94 GB" — matches Docker's own size report, see 5.1); tar `manifest.json` config blob = **01fa487ab9ba…** tagged `adaptivemlstreaming-isolated-runner:latest` — exactly the documented image id |
| 1.6 | Tree ≠ paper model | **PASS** — `frontend/public/models/v1/advanced_lstm.onnx` sha = **5c1af347233f997b…** (metadata: model_version 5c1af347233f997b, trained 2026-06-26, git_commit 6d540abb). README + REPRODUCE.md both state this correctly |
| 1.7 | README accuracy | **PASS overall** — 4-algo roster claim matches frozen dir contents (see 2.4); restore paths correct; scorer/stats pointers correct. One caveat → finding B-M4 (scorer "must reproduce heldout_scores.json" holds semantically, not byte-wise) |
| 1.8 | **Live-image cross-check (strongest check run)** | **PASS** — extracted `advancedPolicy.js`, `advanced_lstm.onnx`, `qoe.js` from the *running daemon's* image 01fa487ab9ba via `docker create`/`cp`: all three sha256 **identical** to MANIFEST. The pinned-artifact chain (image → snapshot → MANIFEST) is verified end-to-end, not just documented |
| 1.9 | NOTE | Snapshot metadata `git_commit: null` — the paper model was trained *before* the repo's initial commit (5cffd30, 2026-06-25), so the model cannot be pinned to a source commit. Era training code survives only inside the image/tarball (verified, see 4.9) |

## 2. REPRODUCE.md AS-WRITTEN (no Docker runs executed; existence + dry checks + scorer reruns)

| # | Check | Result |
|---|-------|--------|
| 2.1 | Every referenced file exists | **PASS** — `docker-compose.isolated.yml`, `scripts/run_heldout_isolated.sh`, `scripts/score_linear_qoe.py`, `backend/experiments/traces/generate_traces.py`, `Dockerfile.ml`, `scopus/heldout_scores.json`, `_work/scripts/isolated_paper_stats.py`, `backend/heldout_isolated{,_ext}/PROVENANCE.md`, pre-registration commit **46c8ad2** (`_work/ext_seed_protocol.md`) — all present |
| 2.2 | `docker-compose.isolated.yml` mounts no host source | **PASS** — only volume is `${ISO_OUT:-./backend/heldout_isolated}:/app/backend/final_results` (output) + tmpfs `/tmp`. No code/model binds |
| 2.3 | Runner resumable | **PASS** — per-(profile,seed) completion check (`have >= N_ALGOS` → skip); seeds default `8 29 47 61` as documented |
| 2.4 | Frozen dir contents | **PASS** — 160 JSONs = 4 algos (ewma_throughput, robust_mpc, bola_enhanced, advanced_full) × 10 scenarios × 4 seeds; ext dir likewise 160 (seeds 13/37/71/91) |
| 2.5 | **Scorer determinism** | **PASS** — `score_linear_qoe.py backend/heldout_isolated` run twice → JSON **byte-identical**, stdout identical. No RNG, sorted glob |
| 2.6 | Scorer vs committed snapshot | **PASS w/ caveat (B-M4)** — fresh output vs `scopus/heldout_scores.json`: **semantically identical** (every per-trace value, every aggregate: 10/10 wins @ μ=R_max, 6/10 @ 4.3, rebuffering −97.6%, events −92.3%) but **not byte-identical**: the Jun-26 scorer rewrite (auto-detected baselines, commit f7354f9) added `classics`/`ml` fields and changed algo key order |
| 2.7 | **Ext-section numbers** | **PASS — all reproduced exactly**: ext dir alone → **9/10 @ μ=R_max, rebuffering −93.0%**, stall events −87.4%; merged 8-seed (fresh scratch merge of both frozen dirs) → **9/10 @ μ=R_max, 7/10 @ μ=4.3, rebuffering −95.3%, events −89.9%, home_evening −4%, fake_recovery +4%** — every figure in REPRODUCE.md §Ext and ext-PROVENANCE confirmed by independent rerun |
| 2.8 | **Roster drift — REPRODUCE §2 vs script** | **FAIL → B-M1** — REPRODUCE says "evaluates all four controllers"; the script's default roster is now **7** algorithms (adds bola, pensieve, robust_mpc_tel; fair-roster change f7354f9, post-run) |
| 2.9 | **Frozen-dir contamination hazard** | **FAIL → B-M1** — the script hard-codes `OUT=backend/heldout_isolated`; with the 7-algo roster the completion check (`have(4) < 7`) fires for *every* pair, and `cp "$TMP"/*.json "$OUT"/` would **overwrite the frozen paper evidence** (identical `R1_<algo>_<profile>_seed<n>.json` filenames) and add 3 foreign algos — after which the auto-detecting scorer computes best-of-6 baselines and the committed numbers no longer reproduce. `backend/heldout_isolated/PROVENANCE.md` itself says "Do NOT re-run evaluations into this directory". Following REPRODUCE.md §2 verbatim violates the project's own freeze rule (recoverable via git, since the dir is tracked) |
| 2.10 | §3 as-written side effect | **MINOR → B-m5** — the documented command writes `--json scopus/heldout_scores.json`, overwriting the committed 2026-06-23 snapshot with the new serialization (semantically equal, byte-different → dirty git file) |
| 2.11 | Prerequisites accuracy | **NOTE → B-n2** — "Python 3 with numpy for the scorer": scorer imports stdlib only (numpy needed for the *stats* scripts, not the scorer) |
| 2.12 | Fresh-clone gap | **MAJOR → B-M2** — REPRODUCE §1 claims `COPY . .` "bakes in … the trained model (frontend/public/models/v1/advanced_lstm.onnx)", but `frontend/public/models/**` is **gitignored**: a fresh clone has **no model at all** (and the local untracked one is the *newer* 5c1af347). The mandatory first step for a third party — restore `paper_artifacts/isolated_image_snapshot/*` (committed) or `docker load` the tarball (not committed) — appears only in the later "Determinism" section, not in the §1–§3 procedure |

## 3. V2 BUILD REPRODUCIBILITY (all reruns redirected to scratchpad; deployed docx untouched)

| # | Check | Result |
|---|-------|--------|
| 3.1 | `build_v2_journal.py` rerun (patched STAGE1/FINAL → scratch) | **PASS** — exit 0, "BUILD OK", 14 native OMML equations, 10 pictures, 18 tables, internal number-audit "required missing: NONE / forbidden present: NONE" |
| 3.2 | Rebuilt vs deployed docx | **EXPECTED DELTA → B-M3** — deployed `Makohon_ABR_HeraldKhNU_v2_20260715.docx` is **byte-identical to `_work/v2/fix_pass/v2_fix.docx`**, i.e. deployed = build output **+ `fix_pass/apply_fixes.py`** (assert-counted XML edits: Fig.8 caption, 3.8→3.75 s, 4.34→4.35, Mbps→Mb/s, 28 true subscripts/run splits, UA polish — matching commit 37772b0). Rerunning the build script alone reproduces the *pre-fix* stage (diff = exactly the fix-pass edits + run splitting). The docx→unpack→fix→**repack** step is not scripted (apply_fixes.py edits `unpacked/word/document.xml` only; no zip command committed) |
| 3.3 | `stats_8seed.py` rerun | **PASS — byte-identical** to committed `_work/v2/stats_8seed.txt` (incl. the 10k bootstrap CIs → RNG is seeded) |
| 3.4 | Stats input dir `_work/eval_ext5_merged` | **PASS w/ caveat (B-m6)** — not git-tracked, but verified **sha-identical, file-for-file (320/320)** to the union of the two committed frozen dirs; reconstruction recipe is in the script docstring |
| 3.5 | `build_paper_data_8seed.py` rerun (outputs → scratch) | **PASS — both JSONs byte-identical** to committed `paper_data_lin_8seed.json` + `paper_data_8seed.json`; prints the paper aggregate line (9/10, −95.3%, −89.9%, inference 4.6 ms, CPU 24.7%) |
| 3.6 | `build_paper_charts_8seed.py` rerun (OUT → scratch) | **PASS — all 12 PNGs byte-identical** to `_work/v2/charts_8seed/` (incl. fig_gap exact bars +36.47/+80.31/+67.50/+56.70/+60.02 = the fixed Fig.8 caption values) |
| 3.7 | Build inputs committed | **PASS** — `_work/v2/` is git-tracked (236 files: builder, omml/equations.xml, figs PNG+generators, charts, data JSONs, stats) |

## 4. CODE-VS-PAPER METHODOLOGY (v2 text extracted from the deployed docx; artifacts = frozen snapshot + live image)

| # | Paper claim | Verification |
|---|------------|--------------|
| 4.1 | 8-rung ladder 0.2/0.4/0.8/1.5/3/6/10/16 Mb/s | **PASS** — `feature_schema.json` `bitrates: [200,400,800,1500,3000,6000,10000,16000]`; same LADDER in scorer and data builder; μ=R_max=16.0 |
| 4.2 | 44 features, `[1,10,44]`, 9 groups | **PASS** — snapshot schema has exactly **44** features, `window: 10`; ONNX input = `['batch',10,44]`. Group counts (9+8+4+5+4+4+3+3+4=44) internally consistent; exact-match groups verified against schema names: latency 4 (rtt_ms/delta/accel/cv), congestion 5 (queue_delay, jitter, packet_loss, cross_traffic, queue_pressure), stall 4, switching/player 4, QoE 3 (qoe_sample/rolling_5s/trend); remaining groups assignable without remainder. Representative scales in the paper (18000 kb/s, 1200 ms, 15 s, 4 s, 6) all literal in the schema |
| 4.3 | 0.80/0.20 actor/Q blend (Eq. 9) | **PASS** — snapshot `advancedPolicy.js` line ~2205: `const score = av ? 0.80 * p + 0.20 * a : p;`. NOTE (B-n3): the file's *header comment* (line 13) still cites the superseded 0.35/0.65 weights; the P0-fix inline comment documents the change — code, paper and figs/README all agree on 0.80/0.20 |
| 4.4 | 5 heads (actor, critic, action-value, predictor, stall-risk) | **PASS** — ONNX outputs exactly `actor_probs[8]`, `value`, `future_prediction[6]`, `action_values[8]`, `stall_risk[8]` |
| 4.5 | LSTM hidden 128, 2 layers, additive attention, dropout 0.18 | **PASS** — ONNX contains two LSTM nodes, `hidden_size=128` each; era `train_models.py` (extracted from the frozen image AND at initial commit): `HIDDEN = 128` (hardcoded), `dropout=0.18`, attention = Linear(H,H)→Tanh→Linear(H,1)→softmax-over-time (additive/Bahdanau) |
| 4.6 | Loss coefficients 0.28/0.26/4.60/2.50; actor 2.55 supervised + 0.12 PPO; clip 0.16; BCE pos-weight 3.0; GAE 0.99/0.97 | **PASS** — era code: `CRITIC_COEF=0.28`, `PREDICTOR_COEF=0.26`, `ACTION_VALUE_COEF` default 4.60, `STALL_RISK_COEF` default 2.50, `STALL_RISK_POS_WEIGHT` default 3.0, `CLIP=0.16`, `GAMMA=0.99`, `LAMBDA=0.97`; run-recorded `training_config` in snapshot metadata: `clip 0.16, gamma 0.99, lambda 0.97, action_value_coef 4.6, ppo_actor_coef 0.12, supervised_actor_coef 2.55` |
| 4.7 | AdamW lr 8e-5, wd 2e-5, batch 1024, ≤70 epochs, early-stop 35 | **PASS** — `optim.AdamW(..., weight_decay=2e-5)`, LR default `8e-5`, `PATIENCE` default 35 in era code; run-recorded config: `lr 8e-05, epochs 70, minibatch 1024`; best checkpoint at epoch 66 (consistent with 70-cap + patience-35). Code *defaults* are EPOCHS=120/MINIBATCH=128 — the run values were env-set and are only pinned by the metadata record (B-n4) |
| 4.8 | Safety gates vs Fig.2 | **PASS** — `_work/v2/figs/README.md` documents the verified gate order and reconciliations; spot-verified in the 2398-line snapshot: `causalFallbackTarget` (l.1140), `capacityCappedRung` (l.1178), panic floor (l.1348-52), 9z block (l.1965+), danger clamp, volatility over-commit cap `recentCollapseRate>0.2 && buffer<10 && decision>ladder[5] && stallRisk>0.15` (l.2130-35) = **literally Algorithm 1 line 8**. Disclosed honestly in figs/README: paper's condensed Alg.1 lists Eq.11 before Eq.12 while code runs capture early / over-commit cap last (flowchart follows code order) |
| 4.9 | 4.56 ms inference, ~25% CPU | **PASS** — computed, not asserted: grand mean of the measured `mean_inference_latency` / `avgCpu` summary fields across the 80 frozen ML sessions = **4.558 ms** / **24.74 %** (in `paper_data_8seed.json` `grand.advanced_full.exact`, regenerated byte-identical). Source = in-browser measurement recorded per-session in the frozen result JSONs |
| 4.10 | AUC 0.9989 | **PASS** — snapshot metadata `best_metrics.stall_risk_auc = 0.998892409547813` (best-epoch *validation* metric of the paper model's training run); PROVENANCE states the same. (The 0.9995 figure appearing in an old code comment is a different, earlier model — not cited by v2) |
| 4.11 | Teacher/oracle description | **PASS** — metadata `label_definition`: counterfactual per-action scores from short-horizon QoE rollout over the recorded future window, stored action = argmax, "Browser inference receives only causal state history"; `training_protocol.oracle_used_at_browser_inference: false`; `dataset_builder.py` implements DP optimal teacher + lookahead-min "robust" variants that bank buffer before foreseeable drops = paper's "holds the highest sustainable rung and pre-buffers ahead of foreseeable drops". Stall-risk labels = graded expected-rebuffer fraction [0,1] = paper's calibrated-probability claim |
| 4.12 | Training seeds {7,42,123,999}, disjoint from eval | **PASS** — metadata `seeds: [7,42,123,999]`; **all 840** recorded training-input files re-hashed against the metadata ledger: **840/840 sha-exact** on local disk. `HELDOUT_GUARD` in dataset_builder.py hard-aborts (`sys.exit(1)`) if any of {8,29,47,61,5,19,31,53,13,37,71,91} appears in a training split |
| 4.13 | Headline numbers in text vs regenerated data | **PASS** — QoE 4.156→"4.16" vs 2.353/3.008/3.045; bitrate 3.706→"3.71 Mb/s"; stall 3.7514→"3.75 s" vs classic-mean 80.32→"80.3 s"; −95.3%/−89.9%; Wilcoxon +1.803 [1.620,1.994] p_adj 2.4e-14 80/80 (EWMA), +1.148 [0.898,1.402] 4.2e-11 70/80 (RobustMPC), +1.110 [0.853,1.362] 4.2e-11 70/80 (BOLA+tel); home_evening annex 6.510/6.188 +5.2% (orig), 5.552/6.528 −14.9% (ext), 6.031/6.280 −4.0% (pooled), ahead on 2/8 seeds, range −1.624…+1.596 — all match the docx text |
| 4.14 | home_evening p=0.38 / p=0.31 | **PASS w/ note (B-n5)** — independently recomputed from the 8 per-seed annex values: Wilcoxon vs RobustMPC p=0.3828→"0.38", vs per-seed best-of-3 p=0.3125→"0.31". Correct, but no committed script emits these two values (stats_8seed.txt stops at the annex table) |
| 4.15 | Baseline naming | **PASS w/ note (B-n6)** — evidence algo is `bola_enhanced`; §2 discloses honestly: "We evaluate a telemetry-augmented variant, BOLA+tel"; results sections use "BOLA+tel" (14×). Abstract/intro shorthand "BOLA" (6×) slightly understates the augmentation, but the disclosure exists in-text |

## 5. ENVIRONMENT

| # | Check | Result |
|---|-------|--------|
| 5.1 | Isolated image in Docker daemon | **PASS** — daemon was down; started and polled; `adaptivemlstreaming-isolated-runner:latest 01fa487ab9ba`, created 2026-06-23 23:57:44 +0300 (= 20:57:44 UTC, matches PROVENANCE), size **7.94 GB** (matches PROVENANCE wording). Also present: `adaptivemlstreaming-adaptive-ml-runner` (dev image) |
| 5.2 | Node/Python pinning | **PARTIAL** — eval image base `mcr.microsoft.com/devcontainers/javascript-node:1-20-bookworm` (Node 20 via *mutable* tag); backend + backend/experiments have committed `package-lock.json` (`npm ci` → deps incl. hls.js pinned; hls.js served from `backend/node_modules/hls.js/dist`, not vendored). ML: `python:3.11-slim-bookworm` (mutable minor), `requirements.txt` pins torch 2.2.2+cpu / onnx 1.16.2 / onnxruntime 1.18.1, `numpy<2` loose. Pinning is *irrelevant for the paper numbers* while image 01fa487ab9ba / the tarball survive; it matters only for from-scratch rebuilds (B-n7) |
| 5.3 | **Claims requiring artifacts NOT committed to git** (each exists only on this machine) | **B-M5** — (a) `_work/isolated_runner_image_20260623.tar` (7.45 GiB; gitignored `*.tar`; the only pinned *environment*); (b) `frontend/public/models/v1/` current model (gitignored — fresh clone has no model; paper model IS committed via paper_artifacts); (c) `ml/abr_dataset.npz` — **the paper's exact training dataset (sha 8c2804f4…) no longer exists anywhere**: local file has moved on (sha 637b5311…), gitignored, and `.dockerignore` excluded it from the image; (d) `backend/teacher_results/` 840 training-input JSONs — local-only (gitignored), though currently 840/840 sha-verified against the committed metadata ledger; (e) `_work/eval_ext5_merged` (reconstructable from committed dirs); (f) `_work/logs/heldout_isolated_frozen.sha256` integrity manifest cited by ext-PROVENANCE (gitignored; git itself provides the same guarantee for the tracked frozen dir) |
| 5.4 | Repository publication | **B-M6** — `git remote -v` is **empty**: no remote exists. Every "a third party can rerun" claim currently presupposes shipping this local repo + the 7.45 GiB tarball by hand. Single-disk risk for (a)+(c)+(d) of 5.3 |

---

## Severity-ranked findings

**BLOCKER** — none. (Nothing found that falsifies a paper number or breaks the evidence chain.)

**MAJOR**
- **B-M1 — REPRODUCE.md §2 is destructive and roster-drifted as written.** `run_heldout_isolated.sh` now defaults to a 7-algo roster (post-run fair-roster change) while REPRODUCE says "all four controllers"; its hard-coded `OUT=backend/heldout_isolated` + `have<7` resume check means a verbatim third-party run **overwrites the frozen paper evidence** and pollutes it with 3 foreign algos, changing what the auto-detecting scorer computes. PROVENANCE explicitly forbids this. Fix: point OUT at a fresh dir (or honor `ISO_OUT`), pin the 4-algo roster for paper reproduction, and update REPRODUCE §2 wording.
- **B-M2 — Fresh-clone cannot execute REPRODUCE §1 as described.** The model directory is gitignored; `COPY . .` on a clean clone bakes *no* model. The required restore-from-`paper_artifacts/` step is committed and documented, but only in the back half of REPRODUCE.md; the §1–§3 recipe silently assumes this machine's working tree.
- **B-M3 — Deployed v2 docx ≠ output of the committed build script alone.** Deployed docx = `build_v2_journal.py` output + `fix_pass/apply_fixes.py` (verified byte-identical to `fix_pass/v2_fix.docx`); the unpack/repack around apply_fixes.py is unscripted. Both scripts and all edits are committed and assert-counted, so the pipeline is auditable — but "rerun the builder" does not regenerate the deliverable bit-exactly. Fix: fold the fix-pass into the builder or commit a 3-line repack script.
- **B-M4 — "Byte-identical" scorer-snapshot claim no longer holds with the current scorer.** PROVENANCE (2026-07-02) says the committed score snapshot was "re-verified byte-identical"; the Jun-26 scorer rewrite changed the JSON serialization (fields/order), so today's rerun is semantically identical but byte-different. All *values* reproduce exactly (verified). Wording should say "value-identical" or the era scorer should be referenced.
- **B-M5 — The trained model is not reproducible from any committed artifact.** Exact training dataset (npz, sha 8c2804f4) is unrecoverable; training inputs (840 JSONs) and era `dataset_builder.py`/`train_models.py` survive (local dir — currently 840/840 sha-verified — and inside the image/tarball respectively), so *approximate* retraining is feasible on this machine only; byte-exact retraining is additionally barred by unrecorded dataset-builder env knobs and CPU-training nondeterminism. The *paper model itself* is committed (paper_artifacts), so evaluation reproducibility is unaffected.
- **B-M6 — No git remote / no published repository.** All third-party-reproducibility claims currently rest on artifacts that exist on one disk (repo is local-only; image tarball, teacher_results, current model are additionally untracked).

**MINOR**
- **B-m5** — REPRODUCE §3's literal command overwrites the committed `scopus/heldout_scores.json` (with a byte-different but value-identical file). Direct it to a scratch path.
- **B-m6** — `_work/eval_ext5_merged` (stats input) is untracked; verified reconstructable file-for-file from the two committed dirs, recipe only in a docstring.
- **B-m7** — REPRODUCE.md prerequisites: scorer needs no numpy (stats scripts do).

**NOTE**
- **B-n1** — Snapshot metadata `git_commit: null` (model pre-dates the repo); provenance rests on the sha-chain, which was verified live (1.8).
- **B-n2** — Frozen result JSONs (schema v4) carry no model_version/policy-hash; the binding to model 968f1aa8 is the documented forensic reconstruction (timestamps + image extraction) — corroborated here by the live-image sha match, but not cryptographically stamped in the JSONs themselves (already disclosed in PROVENANCE).
- **B-n3** — Stale header comment in the snapshot `advancedPolicy.js` (line 13: "0.35*actorProb + 0.65*actionValue") contradicts the executing code (0.80/0.20); already flagged in figs/README.
- **B-n4** — Paper's "batch 1024 / ≤70 epochs" were env overrides, not code defaults (code defaults 128/120); pinned solely by the run-recorded `training_config` in the committed metadata — adequate, but a rerun from bare code defaults would not match the paper.
- **B-n5** — home_evening p=0.38 / p=0.31: correct (independently recomputed) but produced by no committed script.
- **B-n6** — Abstract/intro shorthand "BOLA" for the telemetry-augmented `bola_enhanced`; honestly disclosed as "BOLA+tel, telemetry-augmented variant" in §2 and used consistently in results.
- **B-n7** — Docker base tags (`javascript-node:1-20-bookworm`, `python:3.11-slim-bookworm`) are mutable; `numpy<2` loose. Irrelevant while the frozen image/tarball survive; matters for from-scratch environment rebuilds only.

---

## Verdict — can a third party reproduce…

**(i) The v2 numbers — YES, from the committed repo alone, verified here by rerun.**
Chain: committed frozen dirs `backend/heldout_isolated` + `backend/heldout_isolated_ext` (320 JSONs)
→ merge (B-m6 recipe) → `_work/v2/stats_8seed.py` (**byte-identical** rerun) + `build_paper_data_8seed.py`
(**byte-identical** JSONs) + `build_paper_charts_8seed.py` (**byte-identical** 12 PNGs) → `build_v2_journal.py`
(+ `fix_pass/apply_fixes.py`, B-M3) → deployed docx. Every headline number (9/10, −95.3%, −89.9%, 4.16 vs
2.35/3.01/3.05, 4.56 ms, ~25% CPU, all Wilcoxon/CI values, home_evening annex incl. p=0.38/0.31) was
independently regenerated or recomputed in this audit and matched. Needs: this repo (B-M6) + python
with numpy/scipy/matplotlib/python-docx/PIL.

**(ii) The twins' (FINAL_20260617) numbers — YES from committed evidence; re-EXECUTION of the eval needs the local tarball or a careful restore.**
Scoring/stats: `score_linear_qoe.py` on the committed frozen dir reproduces `scopus/heldout_scores.json`
value-exactly (B-M4), and `_work/scripts/isolated_paper_stats.py` reruns **byte-identical**. Re-running the
*evaluation* itself requires the frozen environment: either `docker load` of `_work/isolated_runner_image_20260623.tar`
(local-only, 7.45 GiB — id verified = 01fa487ab9ba) or restoring the committed `paper_artifacts/isolated_image_snapshot/*`
over a checkout and rebuilding (mutable base images ⇒ same policy/model/traces but not a bit-exact environment;
closed-loop timing variance acknowledged in REPRODUCE.md §Determinism) — and must NOT follow REPRODUCE §2
verbatim (B-M1/B-m5).

**(iii) The trained model — NO (exactly), PARTIALLY (approximately), and only from this machine.**
The exact dataset npz is gone (B-M5); the 840 training-input JSONs (sha-verified against the committed
ledger) and the era `dataset_builder.py`/`train_models.py` (inside the frozen image/tarball) exist locally
only. With those + the metadata's recorded env config (hidden 128, lr 8e-5, epochs 70, batch 1024, seed 42…)
a *behaviorally similar* model could plausibly be retrained; a sha-identical one cannot. This does not
undermine the papers: both evaluate the committed, pinned model artifact, and REPRODUCE.md §Training states
retraining is not required — but "reproduce the science from scratch" currently ends at the committed ONNX.

**What a third party would need, concretely:** (1) this repo published or shipped (B-M6); (2) the image
tarball shipped, or the documented paper_artifacts-restore path promoted into REPRODUCE §1 (B-M2); (3) a
fixed runner script / REPRODUCE §2 that cannot touch the frozen dirs (B-M1); (4) for full from-scratch
training reproducibility: commit (or archive with hashes) the 840 teacher_results JSONs and regenerate +
hash-pin the dataset npz, or accept the committed-ONNX boundary and say so explicitly.

*Every check in sections 1–5 above lists its result; 34 checks run, 28 PASS (some with caveats), 2 FAIL
(same root cause, B-M1), 4 partial/informational.*
