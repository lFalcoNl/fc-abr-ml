# RC-ABR handoff: continue the v4 work in a new Claude session

State as of 2026-10-07 16:20 UTC. Paste the prompt below into the new session, then let it read this file.

## Prompt to paste

> You continue FalcoN's RC-ABR research on GitHub repo ghostCODERWEB/fc-abr, branch
> `claude/ml-hard-scenarios-t08iad` (PR #2). Read `abr_v2/evidence/real10/v4/HANDOFF.md` first and follow it.
> Goal: an ML adaptive-bitrate controller with NO weak spots that wins significantly over all 7
> real-world (non-learned) ABR algorithms, validated on a new unseen dataset, then a detailed Ukrainian
> paper. Work autonomously; never fabricate, never tune on a test set, report losses honestly.

## What has been achieved (all numbers from committed, scored-once test reports)

**Delivered.**
* Ukrainian paper on v1: `/mnt/project-files/hard-abr/Makohon_ABR_UA_RC-ABR_real10_20261006.docx`
  (also under `scopus/final_versions/`), with its audit `RC-ABR_paper_AUDIT.md`. Still waits on FalcoN
  for affiliation, ORCID and e-mail placeholders.
* A reproducible study pipeline: 10 real scenarios (2 easy, 3 medium, 5 hard) fixed from bandwidth only,
  7 real-world competitors, 30+ metrics (QoE variants, P.1203, stalls, switches, tails), BH-corrected
  t-tests and Wilcoxon, pre-registered RULE + sha256 lock + one-shot test for every version.

**Scientific results.**
* **v1** (learned capacity-quantile forecaster + chance-constrained MPC + online stall-budget control),
  test of 90 unseen windows: beats all 7 pooled and in every level; QoE 5.32 vs 4.02 (best competitor);
  8/10 scenarios; stall bound holds per stream and per regime; under a 2x over-optimistic forecast the
  online control keeps stalls at 3.3% vs 10.9% without it. Gain comes mainly from the learned forecaster.
* **v2** (per-state risk cells, gated online recalibration), 126 windows of 4 never-used scenarios:
  beats all 7 in the mean (BOLA 0.529 vs 0.893), all 5 seeds; but BOLA wins more single sessions
  (45/126 for v2); recalibration repairs a 2x optimistic forecast (+0.365). Ties v1 otherwise.
* **v3** (scenario-tree recourse planner, 5-net forecaster ensemble), 590 fresh Irish 4G windows:
  QoE 4.001 vs RobustMPC 3.159 and BOLA 3.132, better than all 7 pooled, on easy and medium, and per
  session at every level; but ties BOLA on hard and stalls in 54% of sessions vs BOLA 27% (not met).
* **v4** (session-level stall control), development only: stalled sessions on Irish 4G cut from 54% to
  29% (BOLA 27%) while keeping 4G QoE (3.958) and raising hard-level QoE (1.119 to 1.318). Causes of the
  remaining losses found and fixes built (section 3). Not yet tested on unseen data.

**Not achieved yet.** "No weak spots": v4 still loses some 3G per-session medians, some fast-link
scenarios, and longest stall vs BOLA/FESTIVE; raw switch count is higher than hls.js, FESTIVE and
RobustMPC in every version (FalcoN has not decided if that may be a reported trade-off).

## How to continue (for FalcoN, step by step)

1. **Unblock runs first.** GitHub Actions has failed every job instantly since 2026-10-07 14:09 UTC.
   Either check Billing (Actions minutes / spending limit) on the GitHub account that owns fc-abr, or
   give the new Claude a cloud environment whose Allowed domains include `zenodo.org`,
   `datasets.simula.no`, `users.ugent.be`, `data.mendeley.com` (Project settings, Cloud environment,
   Add cloud environment).
2. **Start a new Claude Code session** (web or desktop) on repo `ghostCODERWEB/fc-abr`, branch
   `claude/ml-hard-scenarios-t08iad`, and paste the prompt above.
3. **Let it work.** It reads this file, runs sweeps d4 and d5, iterates until the weak-spot checks
   pass, fixes the Malaysian test scenarios, locks, runs the one-shot multi-seed test, and only then
   writes the new Ukrainian paper.
4. **Decide when asked:** whether raw switch count may be reported as a trade-off; and fill the paper's
   affiliation, ORCID and e-mail.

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
