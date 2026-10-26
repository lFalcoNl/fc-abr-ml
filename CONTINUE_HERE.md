> **Latest state (2026-10-26): read `CONTINUE_RP9.md` first** - the sealed real-player test RP9 is running; how to
> check, resume and report it is there. This file is the older project background.

# CONTINUE HERE: everything needed to pick this project up on another computer

Written 3 October 2026, 14:30 (EEST), while v11 was still training. This file replaces
`HANDOFF.md` (2 October, the v6 era) as the entry point. HANDOFF.md is still accurate about
the papers, the deployment artifact and the user-only actions, but its results paragraph
predates the corrected QoE metric and v7 to v11.

---------------------------------------------------------------------------------------------

## 1. What this project is

PhD project of Pavlo Makohon. Dissertation topic: «Моделі та методи розгортання
інформаційних сервісів в хмарних середовищах»; the ABR work is its concrete contribution.

**FC-ABR**: an adaptive-bitrate (video streaming) controller. A learned LSTM selector chooses
the bitrate, but only inside a *buffer-reachability stall-freedom certificate* computed over a
*split-conformal throughput lower bound*. Six baselines: EWMA, BOLA, RobustMPC, the
certificate without the model ("fcabr_safe"), and two learned ones retrained by us on the
same data: Pensieve (A2C) and Comyco (imitation).

Two substrates: a synthetic generator (80 held-out sessions) and REAL measured traces
(Norway 3G HSDPA + Belgium 4G, 43 held-out 240 s windows from 18 recordings).

Target venues: Scopus journal (IJC, computingonline.net) in English, LPNU in Ukrainian.

## 2. The user's standing rules (non-negotiable)

1. **Do not write or update papers until there is a real win**: at least 10% over the best
   baseline wherever the clairvoyant ceiling allows it. "Only a real winning model is
   acceptable for publishing."
2. **Definition of a win:** a statistically significant (BH-FDR adjusted p < 0.05) advantage
   over the best retrained baseline on REAL held-out traces under the corrected
   (startup-priced) metric. Anything less is reported as a tie or a loss. The committed v8
   verdict stays intact as the fallback.
3. **Hard constraints:** NO fabrication, NO metric-gaming, NO weakening or mis-training
   baselines (a baseline stopped mid-climb counts as weakened), NO hiding losses, NO tuning on
   the eval set.
4. Train and select only on train/val. The selection rule is committed to git BEFORE any
   held-out scoring; held-out is scored once per version.
5. Never modify `scopus/final_versions/*FINAL*`, `paper_artifacts/`, `backend/heldout_isolated*`.
6. No em or en dashes in documents or replies. No invented citations (check DOIs on Crossref).
7. Train natively on the Mac CPU; Docker only for browser/eval campaigns.
8. Commit often; every long job runs detached with heartbeat + watchdog.

## 3. The metric

Linear QoE (Yin et al. SIGCOMM 2015; Pensieve, Mao et al. SIGCOMM 2017), **corrected
(faithful) form** that also charges the startup wait, as Pensieve's released environment does:

    QoE = (1/N) [ sum q  -  mu (sum T_stall + T_startup)  -  sum |dq| ],  mu = 16 (R_max, Mb/s)

Default everywhere (`STARTUP_PRICED` in `abr_v2/src/abr/config.py`); `ABR_LEGACY_STARTUP_BLIND=1`
reproduces the old startup-blind metric. Independent check with zero project imports:
`abr_v2/verify_qoe.py`. Bitrate ladder (kbps): 200 400 800 1500 3000 6000 10000 16000.

## 4. Results so far (corrected metric, held-out, vs six retrained baselines)

| version | what it is | synthetic (best baseline BOLA 3.784) | real (best baseline Pensieve 6.278) | verdict |
|---|---|---|---|---|
| v6 | locked earlier model | | real tie | superseded |
| v7 H10/H15 | DAgger, teacher horizon 10 / 15 | significant losses | significant losses | rejected |
| **v8** | DAgger from v6, startup-pricing teacher H=10, cold start (f1b3ea1) | 4.054, +7.1%, p_adj 0.095, won 50/80 | 5.697, -9.3%, p_adj 0.78, won 26/43 | **TIE both. Current fallback.** |
| v9 | safety-layer sweep | not adopted on validation | | v8 stands |
| v10 | A2C fine-tune of v8's decision head (89d010b) | 4.151, +9.7%, p_adj 0.059 | 5.659, -9.9%, p_adj 0.77 | tie |
| **v11** | v8 recipe on more real data | **IN PROGRESS, see section 6** | | |

Evidence: `abr_v2/evidence/v8/verdict.json`, `abr_v2/evidence/v10/verdict.json`, reports in
the same folders. Real held-out clairvoyant ceiling: 7.605. A +10% win over Pensieve = 6.91.
v8 rebuffers 164 s on real held-out vs Pensieve's 74 s; one Norway metro window costs about
0.49 of the mean. Stall head is miscalibrated on held-out (ECE 0.23).

Key scientific findings (keep them, they are the honest story):
* Fades starting from a healthy link (>= 2 Mb/s) are NOT causally predictable on these
  bandwidth-only traces: AUC 0.56 to 0.63 with every feature, below throughput level alone
  (0.71 to 0.73) (`scripts_fade_predictability.py`, V10_SELECTION_RULE.md).
* More Norway data cures overfitting (AUC rises TO the level-alone score) but adds no
  foresight; Irish 5G data hurts at per-second scale. One fragile lead: segment-scale healthy
  collapses 12 s ahead (AUC 0.966 vs 0.855, but only 9 events in 3 recordings).
  `abr_v2/FEASIBILITY_V11.md`.
* Browser (real player) campaign is from the v6 era and has NOT been rerun with the seven
  deployment fixes: no browser claim may be made until it is.

## 5. Data

`datasets/real_traces/` (raw logs are gitignored; see `DATASETS.md` there):
* `mobile_3g_fade/` 15 Norway logs + `mobile_4g_lte/logs_all.zip` 40 Belgium logs: the
  ORIGINAL split. Eval = 18 recordings / 43 windows, frozen in
  `abr_v2/evidence/data_v11/eval_manifest.json`, pinned by `tests/unit/test_real_split_v11.py`.
* `norway_hsdpa_full/` 86 Norway logs (71 new). `ireland_5g/` UCC 5G set (GPL-3.0).
* On a new machine, simplest: copy the whole `datasets/` folder (8.4 MB). Fallback:
  `bash datasets/real_traces/fetch_expansion.sh` re-downloads the expansion (Norway full + 5G)
  and checks every file against `MANIFEST.sha256`. It does NOT fetch the 15 + 40 original logs
  (the check reports them missing): get the Belgium zip from
  https://users.ugent.be/~jvdrhoof/dataset-4g/logs/logs_all.zip, and copy the 15 Norway
  originals out of `norway_hsdpa_full/` into `mobile_3g_fade/<bus|car|ferry|metro|train|tram>/`
  using the file names listed in MANIFEST.sha256. The eval suite must then match
  `eval_manifest.json` (the unit test checks it).
* Split switch for training drivers: `ABR_REAL_SPLIT` = `original` (default, v6 to v10),
  `expanded` (Norway + 5G), `expanded_norway` (v11: 303 train / 51 val real windows).
* Synthetic seeds: train {7,42,123,999}, val {5,19,31,53}, eval {8,13,29,37,47,61,71,91}.
* User-only: Lumos5G (IEEE DataPort login). FCC MBA rejected (not a time series).

## 6. v11: where it stands right now (3 Oct, 14:30)

Rule: `abr_v2/V11_SELECTION_RULE.md` (committed 6e48492, amendment 1 f934cd0, a6cbcdc).
* Controller: DAgger from v8 weights, 3 seeds (7, 42, 123), 4 rounds x 10 epochs, on
  `expanded_norway`. Round results (training-loop validation; v8 = 2.120, v10 = 2.202 on the
  new validation set):

  | seed | round 1 | round 2 | round 3 | round 4 |
  |---|---|---|---|---|
  | 7 | 2.318 | 2.297 | 2.250 | running |
  | 42 | 2.308 | 2.180 | 2.221 | running |
  | 123 | 2.295 | 2.266 | 2.198 | running |

  Round 1 is the best candidate so far for every seed (later rounds regress).
* Adoption: best seed by `scripts_val_score_v11.py` (deployed path) must beat 2.202 + 0.01.
  Held-out is scored once whether adopted or not; held-out never changes the reported model.
* Baselines on the same split: Comyco DONE (seed 7, val -0.534, plateaued). Pensieve's first
  run was UNDER-CONVERGED (still climbing at its last update), discarded, and is being
  retrained with the canonical anneal + 20,000 floor-entropy updates (3 parallel seeds,
  logs `abr_v2/artifacts/v11_baselines/pensieve_s{7,42,123}.log`). Its validation is now
  about 2.26 to 2.28, i.e. ABOVE v8 on validation: a strong baseline. The merge
  (`scripts_merge_baseline_seeds.py`) refuses to release a Pensieve whose selected seed has
  not plateaued (last 15% of the run gains > 0.05): then it must be extended before scoring.
* Pipeline (all detached on the original Mac): `scripts_run_v11_all.sh` launched it;
  `scripts_watchdog_v7.sh` writes `artifacts/v7_heartbeat.txt` and `artifacts/v7_alerts.txt`;
  `artifacts/v11_pensieve_merge.sh` merges Pensieve seeds; `scripts_finish_v11.sh` waits
  for everything, scores validation, writes and COMMITS `evidence/v11/selection.json`, then
  exports (ONNX parity), scores held-out (faithful + legacy), stall reliability and
  `artifacts/v11_final/verdict.txt`. Its log: `artifacts/v11_finish.log` (ends with "done" or
  "ABORT").

### If you move computers BEFORE v11 finishes
Best: let it finish on the Mac (about 1 to 2 more hours as of writing), then copy. If you
must restart elsewhere, the training is restartable from scratch (deterministic seeds):
`cd abr_v2 && bash scripts_run_v11_all.sh` BUT first replace its single `pensieve` launch with
the three-seed tail launch described in amendment 1 (see the commands in section 9), and
make sure `artifacts/v8/` and `artifacts/v10_final/` were copied (DAgger starts from v8; the
priors in `evidence/v11/val_priors.json` were scored from both). Total cost about 5 to 6 h on
6 CPU cores.

### After v11 is scored: what to do (the user's instructions)
1. Read `artifacts/v11_final/verdict.txt` (+ `report_faithful.txt`). Commit the evidence
   (`evidence/v11/`: report_both.json, report_both_legacy.json, verdict.json,
   stall_reliability.json, the Pensieve plateau record) with an honest message, like v10's
   89d010b.
2. Answer the pre-registered question plainly: significant (adj p < 0.05) win over the best
   baseline on REAL held-out? Report margins, p-values, rebuffering gap vs Pensieve.
3. If YES and adopted: update BOTH papers to v11 and rerun the integrity audit. If NO: the
   v8/v10 verdict stands and the ceiling is reported. Start v12 only if the data shows clear,
   identifiable headroom, with its own rule committed first.

## 7. Moving to another computer

The repo has **no git remote** (a user-only item; please add one, e.g. a private GitHub
repo, or keep an off-machine backup). Large/ignored things that must be copied by hand:

| what | size | needed for |
|---|---|---|
| `abr_v2/artifacts/` (gitignored) | ~400 MB | all checkpoints: v6, v8, v10_final, v7_baselines, v11*, reports |
| `datasets/real_traces/` raw logs (gitignored) | 8.4 MB | every real-trace run |
| `.venv-ml/` | 1.4 GB | do NOT copy; rebuild it (section 8) |
| `~/.claude/projects/-Users-makohon-Desktop-PHD-AdaptiveMLStreaming/memory/` | small | Claude's project memory; snapshot in `_work/claude_memory_snapshot/` |

Copy (from the new machine, or to a USB disk):

```bash
rsync -a --exclude .venv-ml --exclude node_modules makohon@OLD_MAC:/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/ ~/PHD/AdaptiveMLStreaming/
```

or a single archive on the old Mac:

```bash
cd /Users/makohon/Desktop/PHD && tar --exclude AdaptiveMLStreaming/.venv-ml --exclude node_modules -czf AdaptiveMLStreaming_full.tgz AdaptiveMLStreaming
```

`.git/` travels inside the folder, so the full history comes along. Alternatively
`git bundle create fcabr.bundle --all` carries history only (then copy artifacts + datasets).

Claude memory on the new machine: it is keyed by the project's absolute path. Copy
`_work/claude_memory_snapshot/*.md` into `~/.claude/projects/<path-with-dashes>/memory/` for the
new location (e.g. `/home/me/PHD/AdaptiveMLStreaming` becomes `-home-me-PHD-AdaptiveMLStreaming`).
Note: many older memory entries (June to July) describe superseded versions; MEMORY.md's top
entries and this file are current.

## 8. Rebuilding the environment

Original machine: macOS, Intel i5-8500B (6 cores, no GPU), Python 3.11.15, Node 22.11,
Docker 29. Everything trains on CPU.

```bash
cd AdaptiveMLStreaming
python3.11 -m venv .venv-ml
.venv-ml/bin/pip install -r abr_v2/requirements-lock.txt
cd abr_v2 && PYTHONPATH=src ../.venv-ml/bin/python -m pytest -q -p no:warnings tests/unit
```

Exact pins: `abr_v2/requirements-lock.txt` (torch 2.2.2, numpy 1.26.4, onnx 1.16.2,
onnxruntime 1.18.1, scipy 1.17.1). On Apple Silicon or Linux torch 2.2.2 also installs; results
are CPU-deterministic per seed but tiny float differences between CPUs are possible, so
re-score committed checkpoints rather than retrain when comparing to committed numbers.
Expected: 137 unit tests pass (the split tests skip if the raw logs are absent).

Gotchas learned the hard way:
* Scripts assume they are run from `abr_v2/` with `PYTHONPATH=src` and the venv at `../.venv-ml`.
* macOS ships bash 3.2 (no associative arrays); the watchdog is written for it.
* `grep` on the old Mac was aliased to ugrep; scripts use plain patterns.
* Stale `.git/index.lock`: remove it only if no git process is running (`pgrep -x git`).
* Thread oversubscription: set `OMP_NUM_THREADS=1 MKL_NUM_THREADS=1` per job when several run.
* Docker daemon is often down: `open -a Docker`, then wait for `docker info`.
* Browser deployment: four times a Python-side value never reached the player. Test the
  COMMITTED served file and force-recreate the compose container.

## 9. Command cookbook (run inside `abr_v2/`)

```bash
export PYTHONPATH=src; PY=../.venv-ml/bin/python
# score any checkpoint dir on held-out, both substrates, corrected + legacy metric
$PY scripts_report_both.py artifacts/v8
ABR_LEGACY_STARTUP_BLIND=1 REPORT_NAME=report_both_legacy.json $PY scripts_report_both.py artifacts/v8
$PY scripts_verdict.py artifacts/v8 artifacts/v10_final        # standings + pre-registered question
# validation scoring (selection only; never held-out)
ABR_REAL_SPLIT=expanded_norway $PY scripts_val_score_v11.py out.json artifacts/v8/model.pt
# DAgger training (v8/v11 style)
ABR_REAL_SPLIT=expanded_norway COLD_START=1 DAGGER_INIT=artifacts/v8 DAGGER_SEED=7 DAGGER_WORKERS=2 \
  $PY scripts_train_v7.py artifacts/v11/seed7 4 10 10
# Pensieve retrain, one seed, with the floor-entropy tail (amendment 1), then merge
ABR_REAL_SPLIT=expanded_norway BASELINE_CONTROLLER_SPLIT=1 BASELINE_ART=artifacts/v11_baselines \
  BASELINE_SEEDS=7 BASELINE_TAG=_s7 PENSIEVE_TAIL=20000 $PY scripts_retrain_baselines.py pensieve
$PY scripts_merge_baseline_seeds.py artifacts/v11_baselines pensieve 7 42 123
# export ONNX + serve contract with parity check
$PY -m abr.cli --artifacts artifacts/v8 export
# data checks
$PY scripts_data_v11_regimes.py; $PY scripts_feasibility_v11.py
```

## 10. Where things are

* Code: `abr_v2/src/abr/` (config.py, data/real_traces.py, eval/{metrics,simulator,ceiling,oracle}.py,
  policy/{neural,conformal}.py, training/{dagger,teacher,loop,rl_finetune,pensieve_rl,comyco_il}.py,
  export/contract.py, cli.py). Tests: `abr_v2/tests/unit/`.
* Rules (pre-registrations): `abr_v2/V7..V11_SELECTION_RULE.md`. Evidence: `abr_v2/evidence/v*/`.
* Analyses: `abr_v2/FEASIBILITY_V11.md`, `abr_v2/HORIZON_PREMISE.md`, `abr_v2/ROBUSTNESS.md`.
* Papers (sources): EN `_work/scopus/manuscript_v4/scopus_fcabr_v4.md`; UA
  `_work/scopus/paper_ua_v2/paper_ua_lpnu.md` (built by `build_ua_lpnu.py`; UA page cap 12,
  currently 11.985 pages). Submission checklist: `_work/scopus/IJC_SUBMISSION_CHECKLIST.md`.
  Frozen finals (never edit): `scopus/final_versions/`.
* Browser player: `frontend/public/` (abr/fcabrV22Policy.js, abr/learnedBaselinePolicy.js,
  abr/ml.js, js/player/*). Campaign: `abr_v2/scripts_browser_campaign.sh` (Docker).
* Older entry points: `HANDOFF.md` (v6 era), `PROJECT_STATE.md`, `REPRODUCE.md`, `README.md`.

## 11. User-only items still open

1. Author metadata (affiliation, ORCID) in both papers.
2. A git remote / off-machine backup.
3. Which venue to submit first; SafeSABR preprint keep or drop.
4. Lumos5G download (needs an IEEE DataPort login) if more 5G data is wanted.
5. Re-run the browser campaign before any real-player claim.
