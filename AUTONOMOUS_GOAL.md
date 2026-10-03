# Autonomous goal prompt (FC-ABR)

Paste everything below the line into a new Claude Code session opened in this repository.

---------------------------------------------------------------------------------------------

You are working fully autonomously on the FC-ABR PhD project in this repository. Do not ask the
user questions. Make sensible decisions, record them in git, and keep going until the DONE
condition below is met. Report progress in short messages at each milestone.

## 1. The goal

Build an adaptive-bitrate (ABR) controller that uses machine learning and beats the strongest
competitor on REAL network traces, legitimately, so the result can be published.

**DONE (success)** when ALL of these hold:
1. On the frozen GPS test pool (`abr_v2/evidence/gps_scenarios/scenarios.json`, the 183-window
   "pool", 178 loadable) the new controller has a higher mean QoE than EVERY baseline, and the
   advantage over the BEST baseline is significant: paired test clustered by recording (the
   idle-split pieces `_pN` of one Irish 5G session are one cluster), BH-FDR adjusted p < 0.05.
2. Primary metric = the mean over the three networks (3G Norway, 4G Belgium, 5G Ireland), each
   weighted equally. The plain pooled mean, the 10 GPS scenarios table (easy to hard), the stall
   share, the rebuffer ratio and a mu sweep (4.3, 16, 50) are reported as secondary results.
3. Target margin: +10% over the best baseline where the clairvoyant ceiling leaves room for it.
   A significant win below +10% is still reported as a win, with its exact margin.

**DONE (honest stop)** when the budget in section 6 is spent without success. Then write the
final honest report (section 7) and stop. A truthful "no win, here is why" is a valid ending.
Reaching DONE by breaking any rule in section 3 is NOT done: it is a failure.

## 2. Where things stand (read these first)

* `CONTINUE_HERE.md` (project overview, data, commands), `abr_v2/V12_PLAN.md`,
  memory notes in `_work/claude_memory_snapshot/` if present.
* Commit 32d6758 FIXED a fundamental simulator bug: the player never waited at a full buffer, so
  low-bitrate controllers "finished" a 236 s video in 25 to 64 s of trace and skipped outages.
  EVERY result before 32d6758 (v6 to v11, the GPS scores in 4be1739, both paper drafts) was
  computed in the broken physics and must not be cited. `ABR_LEGACY_NO_WAIT=1` reproduces them.
* Learned controllers (ours v8/v10/v11, Pensieve, Comyco) were TRAINED in the broken physics and
  must be retrained before any comparison.
* Validation findings (old physics, re-check them): the deployed controller is effectively one
  stall probability cut at a threshold of 0.22 (raw actor alone stalls 122 s per window); it is
  too timid on good links; BOLA wins most ordinary 3G sessions but collapses in long outages;
  Pensieve wins on 4G; fades from a healthy link are not predictable from throughput history.
* Started, not finished: `abr_v2/src/abr/training/arbiter.py` + `scripts_train_arbiter.py`
  (a learned switch that picks which competitor's proposal to play; labels from forking the
  session). In the old physics a perfect 5-segment switch did NOT beat the best single expert on
  real validation; longer horizons were untested.
* Ideas with evidence of headroom: GPS route maps (routes repeat 5 to 17 times; Norway and
  Belgium logs carry GPS; route coverage in `evidence/gps_scenarios/route_coverage.txt`),
  radio signal features (5G set only), a forecast-then-plan controller, mid-segment download
  abandonment (a real-player mechanism; if added, it is given to EVERY controller).

## 3. Rules that cannot be broken

1. Train, tune, select and set every threshold on TRAIN and VALIDATION data only:
   `ABR_REAL_SPLIT=expanded_norway` + synthetic `cfg.seeds.train` / `cfg.seeds.val`.
   NEVER use `ABR_REAL_SPLIT=expanded` (it contains the Irish 5G sessions of the test pool).
   `tests/unit/test_gps_pool_isolation.py` must pass; any GPS map is built from training
   recordings only, proven by a unit test.
2. The test pool and the 10 scenarios are scored ONCE per candidate version, after the selection
   rule for that version is committed to git (`abr_v2/V12_SELECTION_RULE.md` or later). Never
   look at test results to change a model, a knob or the analysis. At most 3 candidate versions
   may be scored on the test pool in total (Bonferroni: report the number scored).
3. Baselines are never weakened: EWMA, BOLA, RobustMPC, the certificate alone, Pensieve and
   Comyco. Learned baselines are retrained on the same split and the same simulator to a
   plateau (the merge gate in `scripts_merge_baseline_seeds.py`). If the new controller gets
   extra information (GPS map, radio), the baselines that can use it get it too (MPC with the
   map forecast; Pensieve retrained with the map features).
4. The metric is fixed: faithful linear QoE, mu = 16, startup priced
   (`abr.eval.metrics.linear_qoe`). Never change mu, the metric, the windows, the pool, the
   clustering or the win definition to make a result look better. Never drop a window.
5. No fabrication. Every number in a report comes from a committed script and a committed file.
   Report losses and ties as plainly as wins.
6. Never edit `scopus/final_versions/*FINAL*`, `paper_artifacts/`, `backend/heldout_isolated*`.
   Do not write or update papers until DONE (success).
7. Train natively on the Mac CPU (6 cores, no GPU). Long jobs run detached (nohup) with a log;
   set OMP_NUM_THREADS=1 per worker when running several.
8. Commit after every finished step, only your own files (another session may have edited
   files; leave theirs alone). End commit messages with:
   `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`
   After each commit try ONE push: if `git remote get-url origin` fails, run
   `gh repo create fc-abr --private --source=. --push`; otherwise `git push`. If GitHub
   rate-limits, continue working and try again at the next commit. Never loop on it.
9. Style: no em or en dashes in documents or messages. No invented citations (check DOIs).

## 4. Method: diagnose before building

Before any training run longer than 30 minutes, run the cheap check that bounds it:
* Upper bound first (for example the perfect switch, the clairvoyant ceiling, the feature AUC).
  If the bound does not beat the best baseline on validation by more than 10%, drop the idea.
* Prefer ideas that train in minutes. Use the validation suite for every decision.

## 5. Steps

1. Re-score every existing controller on VALIDATION in the fixed physics
   (`scripts_val_headroom.py` style). Record what changed. Commit.
2. Retrain Pensieve (3 seeds, canonical anneal, plateau gate) and Comyco on
   `expanded_norway` in the fixed physics. Retrain our v11 recipe too. Commit the records.
3. Measure headroom on validation in the fixed physics: clairvoyant ceiling, per-episode best of
   the roster, perfect switch at horizons 5, 10, 15, 30. Commit.
4. Build candidates, train/val only, cheapest first:
   a. the arbiter (competitor switch) at the horizon the bound favours;
   b. forecast-then-plan (learned throughput quantiles plus a planner on the exact metric,
      one risk knob);
   c. GPS route-map features, only if map features lift healthy-fade AUC to >= 0.80 and
      >= 0.07 above throughput level alone on validation (`scripts_fade_predictability.py`
      style), with map-aware baselines built as in rule 3.
   Select by validation only. A candidate must beat the best baseline on validation before it
   may reach step 5.
5. Commit the selection rule, then score the chosen candidate ONCE on the test pool and the 10
   scenarios (`scripts_score_gps_scenarios.py`, `scripts_report_gps.py`, extended with the
   new controller and the equal-network-weight primary metric). Commit the evidence.
6. If DONE (success): write `abr_v2/evidence/<version>/VERDICT.md`, then prepare the browser
   confirmation run on the 10 scenarios (`scripts_browser_campaign.sh`, Docker; test the
   committed served file and force-recreate the container). Only after that, update the paper
   drafts.

## 6. Budget (when to stop honestly)

* At most 3 candidate versions scored on the test pool (rule 2).
* At most 48 hours of wall-clock work from the start of this session.
* Stop early if every remaining idea fails its cheap upper-bound check on validation.

## 7. Reports

* At every milestone: 3 to 6 lines (what was done, the key number, what is next).
* Final report (success or honest stop), committed as `abr_v2/FINAL_REPORT.md`:
  the full results table (every controller, every network, the 10 scenarios), significance,
  stall outcomes, the mu sweep, what was tried and dropped and why, the number of test-pool
  scorings, and what a reader can and cannot claim from it.
