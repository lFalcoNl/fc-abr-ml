# R15 pipeline: faster and repeatable

Most of the wall time goes to runner setup, reloading traces and manual hand-offs. Simulation, training and bootstrap are a small share. Every item in section A gives bit-identical results. Check each one with `cand15/runner_check.py` replay plus the W6 equivalence suite before relying on it.

## A. Do now (no result change)

| # | Change | Owner | Saved per run | Effort | Results |
|---|---|---|---|---|---|
| A1 | **Environment setup script.** CPU-only torch wheel with `--no-cache-dir`, from a sha-checked release asset or after allowing `download.pytorch.org`. Also vendored itu-p1203, a `train6_ext.npz` built once and sha-pinned (instead of the rebuild in `r15_shard_runner.sh:10-18`), and `git archive`/sparse checkouts instead of four full worktrees (about 18 GB today). | coordinator | 15–20 min p50 per runner (tail 40+ min), no more disk-full errors (`OSError 28`) | ½ day | Identical, but the torch version needs care: runners got 2.15.0 while `dev_runner_setup.sh:7` and the coordinator use 2.14.1. Pin the version that trained f100 and confirm with a retrain hash. If the hash differs, move the version switch to B. |
| A2 | **`puffer6.load` reads each split's arrays once per process.** Today it decompresses the whole file for every window: 510 ms per window against 0.46 s for the whole file (`puffer6.py:131-135`). Covers `lc_train`, `forecast8.build_bank` and `f1/dataset.py:149`. | W3 | ~3,300 s per f100 | tiny | identical |
| A3 | **Train only round-1 seed 0.** Only that seed feeds DAgger (`lc_train.py:75-76`, `forecast8.py:145`). | W3 | ~1,060 s | tiny | identical final nets |
| A4 | **Run single-seed screens on the coordinator.** This covers D300 and SEL cells under 1.5 core-h, such as the release audit (1.27 core-h spread over 5 sessions). Use runners only for multi-seed work or jobs over 2 core-h. | coordinator | 25–40 min per screen | low | identical |
| A5 | **`runner_boot.sh K N`.** Disk and import preflight, sha checks, run, push, `DONE` marker and stage markers for resume. The coordinator polls `git ls-remote` and resubmits any shard still missing after 1.5× its p95 runtime. A shard planner picks the shard count from the measured s/position and setup time, so about 4–8 shards rather than 16–32. | coordinator + W6 | tail 60+ min down to ~20 min, ~300 runner-min of setup per r150 build | medium | identical |
| A6 | **Spread the 5 final seeds over 5 runners and ship 12 log-mean targets instead of the 64-value future.** | W3 | ~1,000 s, 2.2x less bank transfer | small | identical once A8 pins the thread count |
| A7 | **Run manifests.** Each run writes a commit, `fcabr.frozen` tree sha, input/output sha256s, seeds, shard k/N, `TORCH_THREADS` and torch version. `candidate15` reads an fcabr config and refuses to start if any `R15_*` variable is set. Resume skips a window only when its manifest matches. This closes the silent f100-into-g8c row collision (`run_screen.py:65-68,107`). | W6 (model JSON: W3) | removes reruns and `env -u` bookkeeping | ~1 day | identical |
| A8 | **Pin `TORCH_THREADS=4`** (the f-series value) and record it. 1 thread and 4 threads give different weights. | W3 | — | tiny | identical for f-series |
| A9 | **Content-addressed row cache** keyed on list, levers, forecaster/rq sha, PLAN_K, seed rule and code sha. `rel_R14b_pick_f100` re-ran 1200 of 1200 rows that were already committed. | W6 | 1 runner session per audit | low–med | identical if the key is complete |
| A10 | **Inline scoring:** V4 plus the switch/rung-mix split inside `play_one_v2`, so one command runs screen and then `s1_score`. This replaces the rescore_main → rescore_v4 → add_split chain. | W6 | 5–10 min of manual steps per screen | medium | check bit-identical on D300 |
| A11 | **Single scorer:** `fcabr.analysis` is main's `analysis14` (19fbb188, `HASHES14.json`). Delete the `round13` copy and refresh the W6 copy. | W6 | prevents scoring against stale rules | 2 h | identical to main; re-check once any gate scored with the W6 or round13 copy |
| A12 | **Transport:** train runners use `git fetch --depth=1` plus `git show` instead of a checkout. Delete merged runner branches (~150 of 200 refs). | coordinator | 1–3 min per train runner | low | identical |

## B. Recipe changes (register before use)

| # | Change | Owner | Saved | Note |
|---|---|---|---|---|
| B1 | Sort bank rows canonically by (position, behaviour, decision) before the `bank_max` subsample | W3 | enables B2 and C1, and makes results independent of shard and worker count (`lc_shard.py:72`) | Changes which rows are subsampled, one time only. One-line registration plus a single f100 baseline retrain. |
| B2 | Simulate only enough positions to fill `bank_max` | W3 | up to ~7x less round-1 simulation for r150 (14% of rows are kept today) | needs B1 |
| B3 | 8 epochs instead of 16 | W3 | ~50% of training time | Validation pinball gets 0.0002–0.0004 worse and the best epoch is 11–16. Not recommended. |
| B4 | Interim futility look, kill-only: 99.9% clustered CI at n=100 (D300) or n=300 (SEL), never an early survival call | X1–X3 validate on all committed screens; coordinator registers | minutes now | 1 of 35 SEL replays killed a cell that survives at full n. Do this last. |

## C. Longer term

1. **Permanent round-1 store** keyed on position, behaviour, feature set and trace sha. Log the download-progress states so N4 can recompute its features. Round-1 simulation drops to about zero for variants with the same features and becomes about 3x cheaper for N4. Owners W3 and W6, needs B1.
2. **One CLI:** `python -m fcabr.pipeline {data,bank,train,calibrate,screen,gate,compare,collect} --plan`. `collect` checks manifests and makes one merge commit to `results/`. Saves 30–60 min of manual merging per stage. Owner W6, 1–2 days.
3. **Banks out of git** (about 2.1 GB per round), moved to release assets or a shared store, once A7 and C2 are in place. Owner coordinator.
4. **Generate variants from fcabr configs** (`make_config.py`) and retire the 12 `make_*_variants.py` scripts. Owner W6.
5. Vectorise the ml6 DP. Only 1.18x locally, so low priority. Owner X1–X3.

## Order of work

Day 1: A2, A3, A8 (W3) and A4, A12 (coordinator). A1 needs your approval for the environment change. Days 2–3: A5, A6, A7, A9–A11. Then register B1 and B2, then C1 and C2.

## Wall-clock of one R15 iteration (f100-scale train → D300 screen → SEL)

| Stage | Before | After A | After A + B1/B2 + C1 |
|---|---|---|---|
| Train (setup + bank r1 + DAgger + 5 seeds + collect) | 25 + 132 + 10 ≈ 2 h 50 m | 4 + ~40 (2,400 s) + 4 + 5 ≈ 55 m | ~30 m (round-1 simulation ≈ 0) |
| D300 screen | 25 setup + 10 + rescore/merge 15 ≈ 50 m | coordinator-local, scored inline ≈ 15 m | ~15 m (cached base rows) |
| SEL (~1.4 core-h) | 8 sessions: 25 setup + 10 + 20 stragglers + 30 rescore/collect ≈ 1 h 25 m | 4 runners or local, auto-collect ≈ 20 m | ~15 m |
| **Total** | **≈ 5 h (6 h+ with failures)** | **≈ 1 h 30 m** | **≈ 1 h** |

For the r150 sharded path, a 16-shard bank round goes from about 30 min p50 (60+ min tail) to about 12–20 min after A1 and A5. These figures assume 25 min setup now and 3–4 min after A1. The 25 min setup and 2.6 s/position come from the brief and transcripts, not from repo files.