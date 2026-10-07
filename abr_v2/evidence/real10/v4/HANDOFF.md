# RC-ABR handoff: continue the v4 work in a new Claude session

State as of 2026-10-07 16:20 UTC. Paste the prompt below into the new session, then let it read this file.

## Prompt to paste

> You continue FalcoN's RC-ABR research on GitHub repo ghostCODERWEB/fc-abr, branch
> `claude/ml-hard-scenarios-t08iad` (PR #2). Read `abr_v2/evidence/real10/v4/HANDOFF.md` first and follow it.
> Goal: an ML adaptive-bitrate controller with NO weak spots that wins significantly over all 7
> real-world (non-learned) ABR algorithms, validated on a new unseen dataset, then a detailed Ukrainian
> paper. Work autonomously; never fabricate, never tune on a test set, report losses honestly.

## 1. Goal and standing rules (from FalcoN)

* "ML should have no weak spots. It must win." "Do not stop until weaknesses are fixed and wins are
  significant." Then a detailed Ukrainian publication that passes a strict supervisor.
* 10 real scenarios per test set: 2 easy, 3 medium, 5 hard, fixed from bandwidth only (v1 rule,
  `abr.data.real_scenarios`) BEFORE any controller runs on that data.
* Competitors (7, never learned, never weakened): dash.js ThroughputRule, BOLA, dash.js DYNAMIC, BBA-0,
  hls.js, FESTIVE, RobustMPC (parameters in `abr_v2/evidence/real10/BASELINES.md`).
* The ML must win significantly on development (every level, per session) BEFORE a long multi-seed test.
* A test set is scored ONCE, after a committed RULE.md and lock.json (sha256 of every file). Never rescore
  the v1, v2 or v3 tests. Never modify `scopus/final_versions/*FINAL*`, `paper_artifacts/`,
  `backend/heldout_isolated*`. v1 and v2 locked files must stay byte-identical (digests in
  `evidence/real10/lock.json`, `evidence/real10/v2/lock.json`; v3 in `v3/lock.json`).
* No fabrication, no metric gaming, no hidden losses, no invented citations, no em or en dashes in
  documents. A new paper goes to a NEW file under `scopus/final_versions/`.
* Commits end with the session's Co-Authored-By and Claude-Session trailers; no model ids in commits/PRs.

## 2. History in one table

| version | test set (scored once) | outcome |
|---|---|---|
| v1 (`riskctl.py`) | v1 test windows | beats all 7 pooled and per level; paper delivered |
| v2 (`riskctl2.py`, cell-wise risk) | v2 external | beats all 7 in the mean; BOLA wins more single sessions |
| v3 (`riskctl3.py`, recourse planner, recipe E) | fresh Irish 4G (Zenodo 1219679), 590 windows | wins pooled and per session; hard tie vs BOLA; **54% of sessions stall vs BOLA 27%** (H6 failed) |
| v4 (`riskctl4.py`) | not yet: new unseen dataset needed | in development, see below |

Verdicts: `evidence/real10/v3/VERDICTS.md`. Irish 4G is now development data.

## 3. v4 so far

**Code.** `abr_v2/src/abr/policy/riskctl4.py` (`SessionRiskMPC`, `SessionConfig`), unit tests
`abr_v2/tests/unit/test_riskctl4.py` (all pass; defaults reproduce v3 exactly). Controls:

* `clean_z`, `clean_z_cells`: risk-level cap until the session's first stall (global or per cell).
* `stall_z`: cap after the first stall. `fast_free`: caps lifted when the median of the last 5 rates is
  at least fast_free x 16 Mb/s. `low_sw_w`: switch weight in the low-level (3G) cell.
* `event_w`, `clean_event_w`: planning cost per stall onset. `recourse_min_buf`, `clean_open_loop`.

**Script.** `abr_v2/scripts_real10_v4.py` stages: `probe` (dataset metadata), `inspect` (download with
sha256 check and retries), `sessions` (bandwidth-only structure of the Malaysian set), `dev <spec>`
(development pool = v3 pool 289 windows + Irish 4G 590 = 879; reports per part, weak-spot checks and
secondary checks on all / irish4g / v3pool).

**Development log:** `abr_v2/evidence/real10/v4/DEVELOPMENT.md` (d1 to d3 plus the diagnosis). Reports in
`abr_v2/evidence/real10/v4/dev/<run>/summary.md`, specs in `abr_v2/real10_specs/v4_d*.json`.

Best so far, `cz1_tr1` (clean_z 1, terminal_rel 1): Irish stalled sessions 29.2% (BOLA 26.9%), Irish QoE
3.958 (v3 4.001), Irish hard 1.318 (v3 1.119). Still loses:

1. 3G: in stall-free sessions it switches 4 more times than BOLA at equal bitrate, losing 68% of them
   by about 0.03, so per-session medians are negative.
2. Fast stable links (5G, Belgian 4G): the cap lowers bitrate (-0.29 Mb/s vs dash.js Throughput).
3. After the first stall the cap lifts and it stalls longer than BOLA (19.7 s vs 17.3 s).

**Queued, not yet run:** `v4_d4` (cap levels, onset cost, cap lifted on low-level links) and `v4_d5`
(fixes for causes 1 to 3: `stall_z`, `fast_free`, `low_sw_w`). `real10_jobs/job.json` holds
`sessions`, `dev v4_d4`, `dev v4_d5`.

## 4. New unseen test dataset (candidate)

Mendeley Data 8vvn3k3hmz, "Multi-Operator Dataset for Throughput Prediction Across Diverse Mobility
Modes" (Sunway, Malaysia), CC BY 4.0, one CSV, sha256 6d5b4b03...374c (verified once in CI). 48,618 rows
at about 0.5 s; columns include Time_Seconds, Throughput_Mbps, Operator (A/B/C), Mobility_Mode
(BRT/Canopy/Shuttle), System (LTE/NR), Use_Case (Download 24,020 rows, YouTube, Upload). Use Download
rows only. Only 9 operator x mode groups: decide how to reach 10 scenarios from the `sessions` output
(bandwidth only) and commit the rule BEFORE any controller touches it. The second candidate
(dx5xyyfz2y, G-NetTrack) failed its hash check twice; the host sometimes returns a short error page.
No controller has ever run on either set.

## 5. How runs work and the current blocker

* Dataset hosts are blocked in the cloud sandbox, so every real-data stage runs in GitHub Actions
  (`.github/workflows/real10.yml`), triggered by a change under `abr_v2/real10_jobs/`. CI commits the
  outputs back as "CI real10 ...". A newer push replaces a pending run (one pending per branch).
* **Blocker since 2026-10-07 14:09 UTC:** every workflow on the repo fails within 3 s with no log
  (likely Actions minutes or spending limit; not confirmed). FalcoN must check Actions billing, or allow
  `zenodo.org`, `datasets.simula.no`, `users.ugent.be`, `data.mendeley.com` in the cloud environment so
  the stages can run locally (`PYTHONPATH=src python scripts_real10_v4.py <stage> <arg>` from `abr_v2`).

## 6. Next steps

1. When runs work: read `sessions` output and the d4/d5 reports; log them in DEVELOPMENT.md.
2. Iterate until one recipe passes, on all 879 windows and on each part: every mean and per-session
   check vs all 7 at every level, and no stall metric (sessions with a stall, stall events, rebuffer,
   longest stall) significantly worse than any competitor. Report switches honestly (FalcoN has not yet
   answered whether raw switch count may be a reported trade-off).
3. Train extra forecaster ensembles if needed for seeds (v3 had 5: `onpbig*` and `ensg*` models).
4. Fix the Malaysian scenarios (`fresh` stage, bandwidth only), write v4 RULE.md + lock.json, run the
   one-shot multi-seed test, write VERDICTS.md.
5. Only if the goal is met: the Ukrainian paper (new .docx under `scopus/final_versions/`, plus an audit
   file), delivered to `/mnt/project-files/hard-abr/`.
