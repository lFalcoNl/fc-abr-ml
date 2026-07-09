# PRE-REGISTERED PROTOCOL — 4-reserved-seed evidence extension

Written and committed **2026-07-09, BEFORE any evaluation run**. This file declares the
full design of the extension run in advance; results will be reported **whatever they are**.

## Purpose

Extend the paper's frozen held-out evidence (`backend/heldout_isolated/`, 160 JSONs =
10 scenarios x seeds {8,29,47,61} x 4 algorithms) from 4 to 8 seeds per scenario
(author request: >= 5 seeds/scenario), by evaluating the 4 **reserved frozen-test seeds**
in the exact frozen Jun-23 environment.

## Seed selection — by rule, NOT by outcome

Seeds **{13, 37, 71, 91}**. These are the pre-existing FROZEN-TEST reserve declared in
`ml/dataset_builder.py` `HELDOUT_GUARD` (lines 661-672):

- `FROZEN-TEST = {13,37,71,91}` — reserved for exactly this use, never trained on;
  the dataset builder hard-fails if any of them ever appears in training data.
- Disjoint from the training seeds (42/7/123/999 family) and from the already-published
  held-out seeds {8,29,47,61}.
- No other seeds will be run or substituted. No seed, scenario, or algorithm result will
  be excluded after the fact. Failed/negative results are reported, not dropped.

## Environment — the EXACT frozen Jun-23 image, no rebuild

- Image: `adaptivemlstreaming-isolated-runner:latest`,
  id `sha256:01fa487ab9ba6f58745dacb58cf9113c0ba7daf5b0ea804b1e1266fdf5e5c9cb`,
  created `2026-06-23T20:57:44Z` — byte-identical to the image that produced the frozen
  paper evidence (see `backend/heldout_isolated/PROVENANCE.md`): model
  `968f1aa80453458e` + policy `advancedPolicy.js` sha256 `e35300af…` are BAKED IN.
- Fallback if the image is absent: `docker load -i _work/isolated_runner_image_20260623.tar`.
- The run must **NOT rebuild** the image: the runner never invokes `build` (no
  `--build` flag; `docker compose run` uses the existing image) and **guards the image id**
  (`sha256:01fa487ab9ba*`) before every container run, aborting on mismatch.
- Invocation path: `docker compose -f docker-compose.isolated.yml run --rm isolated-runner`
  with explicit `ISO_*` overrides — the same per-(profile,seed) one-off-container flow as
  the frozen run (`scripts/run_heldout_isolated.sh` mechanics). No host source mounts;
  traces are regenerated in-container by the committed seeded generator; the only bind
  mount is the results output directory (`ISO_OUT`).

## Evaluation matrix (fixed in advance)

- Scenarios (the paper's 10):
  `stable_wifi_easy, office_wifi_easy, fake_recovery_mobile, home_evening_mild_congestion,
  lte_5g_handover, wifi_roam_congested_ap, dsl_crosstalk_retrain,
  stadium_congestion_collapse, starlink_obstruction_cluster, train_tunnel_fades`
- Seeds: `13 37 71 91` (one container run per (scenario, seed))
- Roster (the paper's 4 algorithms, overriding the current 7-algo script default via
  `ISO_ALGORITHMS`): `ewma_throughput, robust_mpc, bola_enhanced, advanced_full`
- Rounds: 1; duration: 120 s per experiment (compose defaults, identical to frozen run)
- Expected output: **160 JSONs** = 10 x 4 x 4, named `R1_<algo>_<scenario>_seed<seed>.json`

## Output — new directory; frozen evidence untouched

- Results land in **`backend/heldout_isolated_ext/`** (NEW directory).
- `backend/heldout_isolated/` (frozen paper evidence) is **never written**:
  every container run sets `ISO_OUT` explicitly to a scratch dir
  (`backend/_iso_run_ext5`), then JSONs are copied to `backend/heldout_isolated_ext/`
  and mirrored to `_work/eval_ext5_acc/`.
- Before launch, a sha256 manifest of the frozen dir is snapshotted to
  `_work/logs/heldout_isolated_frozen.sha256`; the runner additionally aborts if the
  frozen dir's file count ever deviates from 160, and the manifest is re-verified after
  the run.

## Scoring

- Linear QoE: the committed `scripts/score_linear_qoe.py` (same scorer as the paper's
  `scopus/heldout_scores.json`), applied post-hoc to `backend/heldout_isolated_ext/`.
- v9 survival QoE is carried natively in each result's `summary`.

## Run mechanics

- Runner: `_work/scripts/run_ext5_eval.sh` — resumable/idempotent per (scenario, seed)
  (skips combos already holding 4 algo JSONs), detached via nohup.
- Watchdog: `_work/scripts/watchdog_ext5.sh` — every 3 min re-arms caffeinate, relaunches
  the runner if both the runner process and the isolated container are dead without the
  DONE marker.
- Logs: `_work/logs/eval_ext5_run.log` (runner), `_work/logs/eval_ext5_iso.log`
  (container output), `_work/logs/watchdog_ext5.log`.
- DONE marker: `_work/logs/eval_ext5.DONE` (created only when all 160 JSONs exist).

## Commitment

The authors commit to reporting the results of all 160 runs **regardless of outcome**
(including any scenario where the ML policy loses on the new seeds), with no post-hoc
seed selection, exclusion, or re-running-until-favorable. Any run that fails technically
will be re-run only to obtain *a* result for that cell, never to choose *among* results;
each cell's result is the first successfully completed run of that cell.
