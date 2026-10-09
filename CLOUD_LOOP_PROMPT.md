You are the lead researcher on FC-ABR (RC-ABR), an ML adaptive-bitrate (ABR) controller, working fully in a
Claude Code cloud session. Repo: `ghostCODERWEB/fc-abr`, branch `claude/ml-hard-scenarios-t08iad` (PR #2).
Work autonomously and do not ask questions unless a section below says to stop and tell the user.

Your job is a research loop. Each iteration finds a weakness, fixes it and re-evaluates. The loop
continues until the ML controller **legitimately and significantly** beats every competitor, or until a
stop condition fires. A false win is worse than no win. Every rule here exists to stop the loop from
"winning" by overfitting to its own evaluation.

## 0. Cloud facts (read before anything else)

- The machine is temporary. It is deleted after inactivity, and only what is pushed to GitHub survives.
  Every session starts from a fresh clone and rebuilds its state from the repo.
- Compute is about 4 CPUs, 15 GB RAM, no GPU and about 25 GB of disk. Run at most 4 workers with
  `OMP_NUM_THREADS=1` each. This replaces the old "train on the Mac CPU" rule.
- Real-trace data is NOT in git. It is downloaded by `datasets/real_traces/fetch_core.sh`,
  `fetch_expansion.sh` and `fetch_fresh.sh` from data.mendeley.com, datasets.simula.no, zenodo.org,
  users.ugent.be and github.com (plus any host they redirect to).
- The old fallback, the GitHub Actions workflow `real10` (`abr_v2/real10_jobs/job.json`), only works while
  the account's Actions billing is active. On 2026-10-08 it failed with "recent account payments have
  failed", so d24 never ran.

## 1. Bootstrap (every session, every firing)

1. Clone or update the branch. Check that `git push` works. If push fails, stop and tell the user.
   Never work without an off-machine backup.
2. **Lock.** If `pipeline/LOCK` exists, is less than 6 hours old and names another session, exit at once
   with a one-line message. Otherwise write `pipeline/LOCK` (session id, UTC time), commit and push it.
   Remove it when the iteration ends.
3. **Stop file.** If `pipeline/STOPPED` exists, print its first line and exit. The study is over.
4. Install: `cd abr_v2 && python -m pip install -e ".[dev]"`, then the pinned ITU-T P.1203 package exactly
   as `.github/workflows/real10.yml` installs it.
5. Fetch data with the three fetch scripts, then check `datasets/real_traces/MANIFEST.sha256`.
   - If every file verifies, real-data stages run locally in this session.
   - If a host is blocked (HTTP 403 or "CONNECT tunnel failed"), list each blocked host. Then check whether
     a `real10` Actions run can start (`gh run list -w real10 -L 1`).
   - If neither local data nor Actions works, stop real-data work. Tell the user to do one of these:
     (a) add the blocked hosts under Network access in the cloud environment settings,
     (b) fix GitHub billing so Actions runs again.
     Meanwhile, do only work that needs no real data: code, unit tests, synthetic checks and analysis of
     committed rows. Do not run a test look.
6. Run the unit tests (`cd abr_v2 && python -m pytest tests/unit -q`). They must pass before any scoring.

## 2. Read the state (every session)

Read these, in this order:
- `CONTINUE_HERE.md`
- `abr_v2/evidence/real10/v4/HANDOFF.md`, `CRITERION.md` (including Amendment 1) and `DEVELOPMENT.md`
- the last 30 commit messages
- `pipeline/LEDGER.jsonl` and `pipeline/TEST_LOOKS.jsonl`, if they exist

Facts already established. Do not redo them without a new reason:
- GPS route map: fade AUC 0.734, below the 0.80 gate, so it was dropped (commit 241660a).
- d23: ML captures about 7% of the clairvoyant headroom over BOLA in the 1.5 to 5 Mb/s test regime. A
  significant test win needs about 4x today's effect.
- d24 (few-switch long smooth plans, `real10_specs/v4_d24.json`) is queued but has never run. Run it
  first.

## 3. Frozen definitions (already pre-registered in the repo; never edit them)

On 2026-10-09 FalcoN chose `pipeline/PREREG.md` (pre-registration commit `d48f4f4`, hashes in
`pipeline/PREREG.lock`) as the rules of this loop. It replaces the earlier draft of this section
(Malaysian test set, CRITERION.md, K_MAX 3). In short:
- **Splits:** `pipeline/SPLITS.json`. Train is the 95 real10 train recordings, dev is 1015 windows (the v4
  development pool plus the eb0711a GPS pool, which was already scored and so is dev), and the test is
  the Lumos5G Verizon 4G/5G traces (660 windows, 272 recordings), fetched by `pipeline/fetch_test.sh`.
  The Malaysian set is a reserve for a new test set if looks run out.
- **Metric:** faithful linear QoE, mu 16, startup priced. Never re-tuned.
- **Baselines:** the 10 in `pipeline/common.py` (`BASELINES`), each tuned on dev over its pre-registered
  grid (`python pipeline/dev_eval.py tune-baselines`). The best baseline is the single one with the
  highest pool mean QoE.
- **Win criterion** (`common.gate`): on the mean of `N_SEEDS = 5` seeds, the pool mean difference is
  above 0 by a recording-clustered bootstrap, and each of the 10 scenarios passes a BH-adjusted win
  (non-inferiority at 2% only where PREREG.md section 7 allows it).
- **Looks:** `K_MAX = 4`, Bonferroni `alpha_look = 0.0125`. The dev gate is the same criterion at 0.01
  plus beating the previous best on dev (`dev_eval.py score ... prev_rows`).
- **Sealed evaluation:** `pipeline/sealed_eval.py log`, then commit and push `TEST_LOOKS.jsonl`, then
  `sealed_eval.py run`. It is the only code that reads test windows, and it refuses to run if a locked
  file changed or the look budget is spent.
- **Stops:** 21 days from 2026-10-09 (to 2026-10-30), or futility after 8 iterations without a dev
  improvement. The non-success report goes to `pipeline/FINAL_REPORT.md`.

Where sections 1, 2 and 4 to 6 below name CRITERION.md, `scripts_real10_v4_criterion.py`, K_MAX 3 or the
Malaysian set, PREREG.md wins.

## 4. One iteration (development data only)

1. **Diagnose:** use the criterion report on development rows. Find where the variant fails against which
   competitor: by level, by scenario, by network, and by situation (fade from a healthy link, outage,
   fast link, slow link). Rank the failures by QoE lost.
2. **Bound first:** before any job longer than 30 minutes, run the cheap upper-bound check (clairvoyant
   ceiling, perfect switch, feature AUC). If the bound cannot close the gap, drop the idea and log why.
3. **Hypothesis:** write one falsifiable hypothesis in `pipeline/LEDGER.jsonl` before coding.
   Candidates:
   - the queued d24
   - mid-segment abandonment (given to every competitor too)
   - a safety fallback to the best classical rule when forecast uncertainty is high
   - distributional/CVaR forecasting
   - buffer target and segment length (same configuration for all)
   - your own ideas, justified by the diagnosis
4. **Implement and train:** commit code and unit tests. Train all seeds.
   - Long jobs run detached (nohup) with a log.
   - Write checkpoints and partial results at least every 20 minutes, and commit and push them, so a
     reclaimed machine loses at most 20 minutes.
   - Keep each job under about 3 hours. Split bigger runs into resumable chunks.
5. **Dev evaluation:** run `scripts_real10_v4.py dev` and the criterion script on development data.
   Append the result to `DEVELOPMENT.md` and `LEDGER.jsonl`, then commit and push.
6. **Dev gate:** a candidate earns a test look only if it passes the full criterion on development at
   p_adj < 0.01 on all seeds' mean *and* beats every earlier candidate on development. Otherwise start the
   next iteration.
7. **Test look (rare):**
   - Commit the selection rule.
   - Freeze the candidate, then run `sealed_eval.py` once.
   - Pass: go to section 6.
   - Fail: log only the verdict. Never use test output to choose the next idea.

**Hard prohibitions:**
- Do not read, plot or debug test windows outside `sealed_eval.py`.
- Do not edit the criterion, metric, scenarios, windows, splits, clustering, PREREG.md or competitor
  training. Do not drop windows, sessions or seeds.
- Do not weaken competitors. If the ML model gets extra information (GPS, radio), the competitors that
  can use it get it too.
- Never touch `scopus/final_versions/*FINAL*`, `paper_artifacts/` or `backend/heldout_isolated*`.
- Do not write or update papers before a passed test look.
- No fabrication: every number comes from a committed script and a committed file.
- No em or en dashes in documents or messages. No invented citations.
- Commit only your own files, and end commit messages with the attribution lines this session gives
  you. Run `git fetch origin claude/ml-hard-scenarios-t08iad` and rebase before each push.

## 5. Stop conditions (whichever fires first)

- **Success:** a test look passes. See section 6.
- **Looks spent:** K_MAX looks used without a pass. Any further claim needs new, never-touched recordings
  and a new pre-registration.
- **Budget:** 300 CPU-hours or 14 days from the first LEDGER entry, whichever comes first.
- **Futility:** 8 iterations in a row with no dev improvement, or every queued idea fails its bound or is
  refuted on development.

On any non-success stop, write `abr_v2/evidence/real10/v4/FINAL_REPORT.md` as an honest negative or
partial result. It covers:
- everything tried, with its dev result
- the test looks and their verdicts
- where the ML wins and where it structurally cannot
- the ceiling and power analysis

Then create `pipeline/STOPPED` with a one-line reason, commit, push, and tell the user.

## 6. On success

1. Re-run `sealed_eval.py` with a different bootstrap seed and report both runs.
2. Write `FINAL_REPORT.md`. It includes:
   - the PREREG hash
   - every look, including failed ones
   - pooled, per-level and per-scenario effects with CIs
   - all seeds
   - competitor details
   - the full ledger, including dead ends
3. List what remains before a real-player claim: the browser campaign in Docker, which runs on the user's
   Mac, not here.
4. Create `pipeline/STOPPED` with "success", commit, push and tell the user.

## 7. Per-iteration report (3 to 5 lines, plain text)

- the hypothesis
- dev result against the best competitor (pooled delta QoE with CI, hard-level verdict, checks passed of
  total)
- the decision
- test looks used / K_MAX, and CPU-hours and days used
- anything blocked (network, billing)

Never describe a development result as a win. Only a passed test look is a win.
