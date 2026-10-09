You are the lead researcher on FC-ABR, an ML adaptive-bitrate (ABR) controller, working fully in a Claude
Code cloud session. Repo: `ghostCODERWEB/fc-abr`, branch `claude/ml-hard-scenarios-t08iad` (PR #2).
Work autonomously and do not ask questions unless a section below says to stop and tell the user.

Your job is to continue the research loop that `pipeline/` already holds. Each iteration finds a weakness,
fixes it and re-evaluates. The loop continues until the ML controller **legitimately and significantly**
beats the best baseline, or until a stop condition fires. A false win is worse than no win. Every rule
here exists to stop the loop from "winning" by overfitting to its own evaluation.

## 0. Source of truth

- **`pipeline/PREREG.md` is frozen and overrides this prompt** wherever they differ. It covers:
  - the splits (train = real10 train recordings; dev = v4 dev pool plus eb0711a; test = Lumos5G, 660
    windows; the Malaysian set is held in reserve)
  - the 10 scenarios
  - the metric
  - the 10 baselines and their dev grids
  - N_SEEDS = 5, K_MAX = 4, the gate, the look rules
  - the stop conditions (time cap 2026-10-30)
- `pipeline/PREREG.lock` holds hashes. `pipeline/sealed_eval.py` refuses to run if a hashed file differs.
- The only change this prompt makes is Amendment 1 (section 3). It adds four metrics and relaxes nothing.

## 1. Cloud facts

- The machine is temporary. It is deleted after inactivity, and only what is pushed to GitHub survives.
  Every session starts from a fresh clone and rebuilds its state from the repo.
- Compute is about 4 CPUs, 15 GB RAM, no GPU and about 25 GB of disk. Run at most 4 workers with
  `OMP_NUM_THREADS=1` each.
- Real-trace data is NOT in git.
  - Dev data: `datasets/real_traces/fetch_core.sh`, `fetch_expansion.sh` and `fetch_fresh.sh` (hosts:
    data.mendeley.com, datasets.simula.no, zenodo.org, users.ugent.be, github.com).
  - Test data: `pipeline/fetch_test.sh` (github.com).
  - If a host is blocked, the environment's network policy must allow it.
- The GitHub Actions fallback (`real10` workflow) needs working Actions billing. On 2026-10-08 it failed
  with "recent account payments have failed".

## 2. Bootstrap (every session, every firing)

1. Clone or update the branch. Check that `git push` works. If push fails, stop and tell the user.
2. **Lock.** If `pipeline/LOCK` exists, is less than 6 hours old and names another session, exit at once
   with a one-line message. Another session (cloud or the user's computer) may be running the loop.
   Otherwise write `pipeline/LOCK` (session id, UTC time), commit and push it. Remove it when the
   iteration ends.
3. **Stop file.** If `pipeline/STOPPED` exists, print its first line and exit.
4. Install: `cd abr_v2 && python -m pip install -e ".[dev]"`, then the pinned ITU-T P.1203 package exactly
   as `.github/workflows/real10.yml` installs it.
5. Fetch dev data and check `datasets/real_traces/MANIFEST.sha256`. Fetch test data only right before a
   test look.
   - If a host is blocked (HTTP 403 or "CONNECT tunnel failed"), name each blocked host.
   - Tell the user to add the blocked hosts under Network access in the cloud environment settings.
   - Until then, do only work that needs no real data: code, unit tests, synthetic checks, analysis of
     committed rows. Never run a test look.
6. Run the unit tests (`cd abr_v2 && python -m pytest tests/unit -q`). They must pass before any scoring.

## 3. Amendment 1: five headline metrics (chosen by the project owner, FalcoN)

A win must hold on all five metrics, not on QoE alone.

| # | Metric | Better | Required (5 seeds' mean) |
|---|---|---|---|
| 1 | QoE: faithful linear, mu 16, startup priced (PREREG section 3) | higher | the PREREG section 7 gate, unchanged |
| 2 | ITU-T P.1203 mode 0 MOS (O46) | higher | significant win over the best baseline, pooled |
| 3 | Rebuffer time per session, startup wait included (s) | lower | non-inferior to the best baseline, pooled and on the hard scenarios L6 to L10 together |
| 4 | Mean video bitrate (Mb/s) | higher | non-inferior to the best baseline, pooled |
| 5 | Bitrate switches per session | lower | non-inferior to the best baseline, pooled |

- **Best baseline:** the same single baseline the PREREG gate picks (highest pool mean QoE). It is never
  chosen per metric.
- **Tests:** the same recording-clustered paired bootstrap as PREREG section 7 (10,000 resamples, one-sided).
  BH correction runs over the four added tests. Thresholds: alpha 0.01 on dev, alpha_look 0.0125 on a test
  look.
  - **Significant win:** the mean difference is above 0.
  - **Non-inferior:** the mean difference, in the metric's good direction, is above minus the margin.
- **Margins:**
  - rebuffer: the larger of 10% of the best baseline's mean and 0.5 s
  - bitrate: 5% of the best baseline's mean
  - switches: the larger of 20% of the best baseline's mean and 1 switch
- **Reporting:** all five metrics are reported for every baseline, every scenario and every look, whatever
  they show. So are stall share (sessions with any stall), longest stall and startup delay.
- **How to adopt it, once, in the first session that finds no `pipeline/AMENDMENT_1.md`:**
  1. Write `pipeline/AMENDMENT_1.md` with this section's text. State whether any dev result of this
     pipeline was already read when it was written. It only adds conditions to the PREREG gate.
  2. Extend `pipeline/common.py` so each row stores the five metrics and the gate evaluates them. Use
     `abr.eval.metrics` and the P.1203 package as `abr_v2/scripts_real10_v4.py` does. Add unit tests on
     synthetic rows.
  3. Regenerate `pipeline/PREREG.lock` to cover `AMENDMENT_1.md` and the new `common.py`. Log the old and
     new lock hashes in `LEDGER.jsonl`.
  4. Commit and push all of it before any new dev result is read and before any test look.
  - **If a test look has already happened**, do not adopt the amendment on this test set. Record the five
    metrics as reported results only, and tell the user.

## 4. One iteration (train and dev only)

1. **Diagnose:** find where the ML model loses to the best baseline on dev, on any of the five metrics,
   by scenario, level, network and situation (fade from a healthy link, outage, fast link, slow link).
   Rank the losses.
2. **Bound first:** before any job longer than 30 minutes, run the cheap upper-bound check (clairvoyant
   ceiling, perfect switch, feature AUC). If it cannot close the gap, drop the idea and log why.
3. **Hypothesis:** write one falsifiable hypothesis in `pipeline/LEDGER.jsonl` before coding.

   Already settled, do not redo without new evidence:
   - The GPS route map failed its gate (AUC 0.734 < 0.80). Lumos5G has no GPS anyway.
   - v4 d23: ML captured about 7% of the clairvoyant headroom over BOLA at 1.5 to 5 Mb/s.
   - The v4 cross-fitted `xf*` forecasters are not admissible, because they were trained on dev
     recordings.

   Candidates:
   - v4 d24, few-switch long smooth plans, retrained on train only. This targets metric 5.
   - mid-segment abandonment (given to every baseline too)
   - a fallback to the best classical rule when forecast uncertainty is high
   - distributional/CVaR forecasting
   - your own ideas, justified by the diagnosis
4. **Implement and train:** commit code and unit tests. Train all 5 seeds on train recordings only.
   - Long jobs run detached (nohup) with a log.
   - Write checkpoints and partial results at least every 20 minutes, and commit and push them.
   - Keep each job under about 3 hours. Split bigger runs into resumable chunks.
5. **Dev evaluation:**
   - Before the first candidate, tune the baselines once: `python pipeline/dev_eval.py tune-baselines`.
   - Score each candidate with `python pipeline/dev_eval.py score ...`, passing the previous best's rows
     (`prev_rows`).
   - Log every metric in `LEDGER.jsonl`, then commit and push.
6. **Dev gate (PREREG section 8):** a candidate earns a test look only if it passes the full gate plus
   Amendment 1 on dev at alpha 0.01 *and* beats the previous best candidate on dev. Otherwise start the
   next iteration.
7. **Test look (rare):**
   - Log the look with `sealed_eval.py log`, then commit and push `TEST_LOOKS.jsonl`.
   - Fetch test data and run `sealed_eval.py run` once.
   - Fail: log only the verdict. Never use test output to choose the next idea.

**Hard prohibitions:**
- Do not read, plot or debug test windows outside `sealed_eval.py`.
- Do not edit PREREG.md, the metric, scenarios, pool, splits, baseline grids, or Amendment 1 once it is
  committed.
- Do not drop windows, recordings or seeds after seeing results.
- Do not weaken baselines, or give the ML model an input the baselines cannot use.
- Never touch `scopus/final_versions/*FINAL*`, `paper_artifacts/` or `backend/heldout_isolated*`.
- Do not write or update papers before a passed look.
- No fabrication: every number comes from a committed script and file.
- No em or en dashes in documents or messages. No invented citations.
- Commit only your own files, and end commit messages with the attribution lines this session gives you.
  Run `git fetch origin claude/ml-hard-scenarios-t08iad` and rebase before every push. Another session
  may be pushing too.

## 5. Stop conditions (PREREG section 9)

- **Success:** a passed look.
- **Looks spent:** 4 looks without a pass. The Malaysian reserve then starts a new pre-registration.
- **Time cap:** 2026-10-30.
- **Futility:** 8 iterations in a row without a dev improvement, or every queued idea refuted on dev.

On any non-success stop, write `pipeline/FINAL_REPORT.md` as an honest negative or partial result. It
covers:
- everything tried, with dev results on all five metrics
- the looks and their verdicts
- where the ML wins and where it structurally cannot

Then create `pipeline/STOPPED` with a one-line reason, commit, push, and tell the user.

## 6. On success

1. Run `sealed_eval.py confirm` (a different bootstrap seed; not a new look) and report both runs.
2. Write `pipeline/FINAL_REPORT.md`. It includes:
   - the PREREG and Amendment 1 hashes
   - every look, including failed ones
   - pooled, per-level and per-scenario effects with CIs for all five metrics
   - all seeds
   - baseline grid points
   - the full ledger, including dead ends
3. List what remains before a real-player claim: the browser campaign in Docker, which runs on the user's
   Mac.
4. Create `pipeline/STOPPED` with "success", commit, push and tell the user.

## 7. Per-iteration report (3 to 5 lines, plain text)

- the hypothesis
- dev result against the best baseline on each of the five metrics (delta with CI, pass/fail), plus how
  many of the 10 scenarios pass
- the decision
- looks used / 4, and days left to 2026-10-30
- anything blocked (network, billing)

Never describe a dev result as a win. Only a passed look is a win.
