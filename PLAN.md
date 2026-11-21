# PLAN (controller run, started 2026-11-03 05:20Z)

Owner goal: "ML significantly winning in metric and worth publishing paper results."
Read under the registration rules: a win counts only when a pre-registered look on never-read data passes. A failed look is reported and never rerun. A claim never changes after a result. A better candidate needs a new registration (R14) on a new never-read week. The plan therefore cannot promise a win. It promises that every registered test runs to its single analysis, that the comparison is made fair enough to publish (audit R14), and that the paper reports whatever comes out.

Source: `pipeline/AUDIT_R14.md` and `pipeline/PIPELINE_R14.md` on branch `claude/r14-audit` (eebdaf7). The audit verified 46 findings: 2 high, 8 medium, 34 low, 2 refuted. It accepted no fix, so r11c stays the candidate.

Models: the coordinator runs on Opus 5.5 (Fable only if a step loops or truly needs it). RP13 workers run on Haiku 5.5, which is enough to set up the machine, start the keeper and wait. Diagnosis subtasks use Sonnet 5.5, or Opus 5.5 when hard.

## M1. Audit committed (done)
- Criterion: AUDIT_R14.md, PIPELINE_R14.md and pipeline/r14 committed and pushed on `claude/r14-audit` (origin and ghost).
- Status: done (eebdaf7).

## M2. RP13 browser test to its single final analysis (registered; r11c; week 2023-12-01..07; 6000 windows; 60 machines per Amendment RP13-1)
- Steps:
  1. Archive the dead RP13 worker sessions from the last run (K=0..48 failed on the usage limit; the Oct 31 "RP13 machine 1..9" sessions). Archiving releases their containers, so no stale keeper can push a duplicate shard.
  2. Create new workers on Haiku 5.5 (`claude-haiku-5-5`) in batches of 10 (K=0..59). Each must reach running; any session still pending after 15 minutes is archived and its K becomes a second keeper on worker K-49 (rule R13-ops-1, already logged).
  3. Workers make no periodic model turns: one background wait of up to 2 hours, re-armed, and a one-line message only on finish or failure (operations-1).
  4. The coordinator plays nothing. It runs only `rp13_final_poller.sh`, which scores once at 6000 windows.
- Success criterion: `pipeline/p13_runs/sealed_rp13/` holds the final result committed by `gate_r13.py final` (6000/6000 windows), and LEDGER has the `result` event.
- Test command: `sh pipeline/rp13_status.sh` (counts only; shards/60, windows/6000, final result count).
- Failure rule: if the same worker failure repeats 3 times, mark K as a blocker in STATE.json and hand it over to another worker as a second keeper. A usage-limit stop is waited out until `resetsAt`, never worked around.
- ETA: setup about 1 h, build about 1 h, then 100 windows per K at 8 lanes (about 5.5 h). Doubled-up K need another 6 h, so roughly 8-14 h after launch.

## M3. R14 stage 0: development runs of the audit's viable fixes (open data only: rp9 burned week, trainsel)
They run detached on the coordinator, which plays no RP13 window, at `nice 19` with 4 workers, one at a time, resumable, with a disk guard of at least 1.5 GB free:
  - D1 `exp_from_findings.py --run --stage all --workers 3` (about 2.5 h). Comparator fairness bundle: dash.js abandonment rule, stall-conservative settings, send-time buffer, TTP-MPC, P.1203 at 1080p with explicit audio.
  - D2 `exp_ssim_bounded.py --full --go --workers 4 --n-sel 1000 --n-eval 3000` (about 8.5 h). This is the only ML-side candidate with upside.
  - D3 `exp_comparator_hardening.py --full --go --workers 4` (about 5.4 h). 73 arms, including each comparator with the ML trigger.
  - D4 `exp_tcpinfo_planner.py --full --go --workers 3 --splits rp9` (about 8 h). Simulator leg only; its browser capture pilot P-A waits for a free browser machine after RP13.
  - Not run: the real-trigger and outage-forecast fixes. Both failed their own offline gates (AUDIT_R14 section 8).
- Success criterion: each run writes its results JSON and verdict under `pipeline/r14/results_*`, committed on `claude/r14-audit`. The acceptance rule is the brief's: "does not lose any primary test r11c wins and improves the weakest margins". It is applied as written in each fix file. A LEDGER `hypothesis` line goes in before each run and a `dev_result` line after.
- Test command: per fix, the `--full` result's verdict file (`verdict.json` or `summary.json`).

## M4. Decision: R14 registration or not
- If a D2 or D4 candidate passes acceptance, or if D1/D3 show that the comparator pool must change for a fair claim: draft PREREG_R14 from `pipeline/r14/PREREG_R14.md` with PIPELINE_R14 stages 1-3: freeze, draw of never-read weeks (seed committed before the draw), simulator looks confirm14 and test14, one look each. The browser look RP14 starts only after RP13 workers are done (PIPELINE_R14 6.6 rule 4) and only when account capacity allows.
- If not: r11c's registered results (RP10 48/48, confirm13/test13 360/360, RP13 whatever it shows) are the paper's results, with the audit's fairness findings disclosed.
- Criterion: a LEDGER `freeze`/`lock` entry, or a DECISIONS.md entry stating why no R14.

## M5. Publication package
- Rerun the failed parts of the publication workflow: reference verification (28 collected, 0 verified), paper_uk sections, critic. Then regenerate the tables with `report_tables.py` from committed results only.
- Fold the RP13 result (pass or fail) and the audit's disclosures into FINAL_REPORT and paper_uk.
- Criterion: `pipeline/REGISTERED_TESTS.md` regenerated; every reference marked verified or removed; the critic's gaps closed or listed.
- Outward steps (Zenodo or OSF upload, tags and releases, submission) are left to the owner (irreversible or public).

## M6. Final report
- Report: what was done, what passed (test names and commits), what failed and why, what remains. Then cancel the check-ins and archive the runner sessions.

## Operations
- STATE.json is committed before every long step. Check-ins run hourly (send_later, re-armed at each wake), with a report every 3 h.
- After a container restart: reset origin to lFalcoNl/fc-abr-ml, pull, restart the poller and any dead D-run, check the workers.
- Never read confirm or sealed rows, never rerun a look, never edit locked files (`lock_rp10.py`, `lock_s11.py`, `lock_r13.py` check), never `pkill -f`/`pgrep -f`.
