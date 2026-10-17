# HANDOFF: FC-ABR PREREG5 (read this first, then paste the prompt at the bottom into the new Claude)

Repo: `ghostcoderweb/fc-abr`. Branch: `claude/ml-hard-scenarios-t08iad-8shx0j` (develop and push ONLY here; no PR unless the owner asks).
Owner: FalcoN / Makohon Pavlo. Goal: a clean learned ABR (adaptive bitrate) controller, **RC-ABR 5 "c2"**, that beats
three competitors (TTP-MPC = Fugu approximation, MPC, Pensieve-Puffer) under a pre-registered, 5-seed, publishable evaluation.

## Status at handoff (2026-10-17)

| Step (PREREG5 section 5) | State |
|---|---|
| PREREG5 locked (lock sha 47af1145838b), tests written | DONE, pushed |
| Comparators tuned on dev-select (TTP-MPC horizon 5, MPC horizon 3, Pensieve unchanged), frozen in `pipeline/p4_runs/p5/comparators.json` | DONE, pushed |
| dev-select score of frozen c2 (`candidates5/c2r.json`) | **PASS** (5-seed mean and each of ml_s0..4 vs all 3 comparators), pushed |
| dev-confirm-5 (fresh days 2022-04-01..07, 1500 windows, ONE look) | **PASS**, confirm bootstrap seed also PASS, pushed (commit da8b11a) |
| test-5 look logged and committed (a9ba9aa) | DONE |
| **test-5 (sealed, 2022-09-01..07, 3000 windows) run** | **IN PROGRESS at handoff**, started in the old container as `python ../pipeline/gate5.py run test5 c2r` (pid 10436), Sept windows built, rows being written to `pipeline/p4_runs/p5/test5_c2r/rows.jsonl`. NOT yet committed. May be lost if the container was reclaimed. |
| Paper, clean-code pass, REPRODUCE doc | NOT DONE |

dev-confirm-5 5-seed-mean differences (ML minus competitor, in the good direction; all one-sided p <= 1e-4):
- vs TTP-MPC: QoE -0.063 (registered as NON-INFERIORITY, not superiority), rebuffer_s +0.039, rebuffer_ratio +0.0002, stall_count +0.044, longest_stall_s +0.028, stalled +0.027, startup NI diff 0.0
- vs MPC: QoE +0.147 (superior), rebuffer_s +0.143, ratio +0.0007, count +0.197, longest +0.089, stalled +0.090
- vs Pensieve-Puffer: QoE +0.337 (superior), rebuffer_s +0.295, ratio +0.0014, count +0.366, longest +0.072, stalled +0.059, startup +0.109

## THE RULES (scientific integrity; do not break)

1. **The sealed test-5 may be run exactly once.** Its look is already logged+committed. Do NOT rerun it after a result row exists in `pipeline/TEST_LOOKS.jsonl` (`"prereg":"PREREG5","event":"result","kind":"test5"`). Do not tune anything after seeing it. Report whatever it says, PASS or FAIL.
2. If the run was interrupted (no test5 result row in `TEST_LOOKS.jsonl`), resuming is legitimate: the failure was infrastructural, the gate requires a logged unused look, and `run` is resumable from `rows.jsonl`. Same command, same frozen candidate.
3. Never edit locked files (see `pipeline/PREREG5.lock`, `python pipeline/lock5.py check` must print OK) or the frozen candidate `pipeline/candidates5/c2r.json`.
4. Only `pipeline/gate5.py` may read dev-confirm/test data. Never read September 2022 data any other way.
5. The registered claim is tiered: QoE **superior** vs MPC and Pensieve-Puffer, **non-inferior** vs TTP-MPC; all five stall metrics superior vs all three; startup non-inferior. Do NOT write "ML beats Fugu on QoE". Known finding: the QoE lead over MPC/TTP-MPC is largely a startup-rule effect (the ML starts at lowest rung; comparators were given the same rule via `StartupLowest`), and BOLA stalls less but is out of scope. State these honestly in the paper.
6. If test-5 FAILS, say so plainly. No retuning to rescue it. Report as a negative/partial result.
7. Do not create a PR unless the owner asks. Commit messages end with the two attribution lines the harness gives.

## How to finish test-5 (step by step)

```bash
cd /home/user/fc-abr
git pull origin claude/ml-hard-scenarios-t08iad-8shx0j
tail -3 pipeline/TEST_LOOKS.jsonl            # is there a PREREG5 test5 "result" row?
```
- If a result row already exists and `pipeline/p4_runs/p5/test5_c2r/result.json` exists: just commit/push those (see below) and go to "After the result".
- If no result row: environment needs `torch` (the container loses it on reset: `pip install torch`; the PyTorch CPU index is blocked by the proxy, default PyPI works, torch 2.14.1 was used) plus numpy/pandas/scipy and the abr_v2 package deps. Then:
```bash
cd abr_v2 && nohup python ../pipeline/gate5.py run test5 c2r > /tmp/t5.log 2>&1 &
```
  It builds the Sept windows (needs network access to the public Puffer bucket, data through 2022-09-30), runs 3000 windows x (3 comparators + 5 ML seeds), writes `rows.jsonl`, `result.json`, and appends the result row to `TEST_LOOKS.jsonl`. Takes about 1 to 2 hours. Pitfalls learned: do NOT use `pgrep -f`/`pkill -f` with patterns that match your own shell (it kills the shell, exit 144/137); wait on the pid with `while kill -0 PID; do sleep 20; done` in a background command; `sleep N` foreground is blocked.
- Then commit and push (rows are git-ignored, force-add): `git add -f pipeline/p4_runs/p5/test5_c2r pipeline/TEST_LOOKS.jsonl pipeline/LEDGER.jsonl && git commit && git push -u origin claude/ml-hard-scenarios-t08iad-8shx0j`. Add a LEDGER.jsonl entry like the earlier "P5-devconfirm" one (copy its format).

## After the result (owner wants a publishable package)

1. Report complete tables: QoE (linear, mu 16, startup priced), all five stall metrics (rebuffer_s, rebuffer_ratio, stall_count, longest_stall_s, stalled), startup, bitrate/switches; per seed ml_s0..4 and 5-seed mean; CI (recording-clustered paired bootstrap, 10,000 resamples), p-values, PASS/FAIL per test. `result.json` holds `claim` (units mean + ml_s0..4, per comparator, `tests`) and `confirm_PASS`. Note dev-select and dev-confirm used bootstrap seeds 7000/7001 and 5000/5001; test uses 6000/6001.
2. **Only if** test-5 PASS (and confirm seed PASS) write the paper: update `paper_prereg4/PAPER_DRAFT_EN_rev2.md` (corrected draft; `PAPER_DRAFT_EN.md` is the owner's untouched original) with PREREG5 results, honest tiered claim, limitations, threats (simulator physics v4, Puffer trace replay, startup effect, BOLA out of scope, selection history PREREG3 exploratory). Keep references flagged "to verify". If FAIL, write an honest negative-result report instead.
3. Clean-code pass (requested by owner: "clean ml code"): tidy `abr_v2/src/abr/policy/rcabr5.py`, `rcabr.py`, `pipeline/ml5.py` (module docstring is outdated), `claim5.py`, `gate5.py`; remove dead code/leftovers WITHOUT touching locked files (check `lock5.py check` stays OK; locked files may only be touched via a documented amendment that doesn't affect results, safer to leave them); add `pipeline/REPRODUCE_PREREG5.md` (commands, environment, hashes, expected outputs; model is `pipeline/p4_models/` + `pipeline/candidates5/c2r.json`, nets sha256-verified by `verify_candidate5`).
4. Run unit tests: `cd abr_v2 && python -m pytest tests/unit -q` and `python -m pytest ../pipeline/test_claim5.py ../pipeline/test_gate5.py -q`.

## Map of the repo (what matters)

- `pipeline/PREREG5.md` + `PREREG5.lock` + `lock5.py` + `LEDGER5.jsonl`: final locked protocol. `pipeline/TEST_LOOKS.jsonl`: look log (every look logged and committed BEFORE running).
- `pipeline/gate5.py`: the only runner for dev-confirm5/test5 (`log` then `run`). `claim5.py`: tiered statistics. `ml5.py`: policies, sweeps, `tune_comparators`, `score` (dev-select). `puffer5.py`: low-memory window builders for April/Sept days.
- `pipeline/candidates5/c2r.json`: frozen candidate (identical nets/settings to PREREG4's c2; z0 5.0; qoe_mode `{ttp_mpc: NI, mpc: superior, pensieve_puffer: superior}`).
- `abr_v2/src/abr/policy/rcabr.py`, `rcabr5.py`: the controller (quantile capacity forecaster MLP + chance-constrained MPC avoiding stalls on the 10% quantile curve, real segment sizes, startup at lowest rung). Comparators: `ttp_mpc.py`, `classics.py` (MPC, BOLA), `pensieve.py`. `pipeline/startup_fairness.py`: `StartupLowest` wrapper.
- Prior history for context (do not rerun, do not retune): PREREG4 sealed test already spent and passed (`pipeline/FINAL_RESULT.md`, `SEALED_AUDIT_c2.md`, `REVIEW_PREREG4.md`); PREREG3-era artifacts (P1..P20, etc.) are exploratory, selection-biased.
- Data: Puffer public traces cached under `datasets/puffer/` (git-ignored); dev5 windows already built there, test5 windows built by the running job. Train 2022-01-01..14; dev-select 2022-03; PREREG4 test 2022-06 (spent).

---

## PROMPT TO PASTE INTO THE NEW CLAUDE

You are continuing a pre-registered ML research project in the repo `ghostcoderweb/fc-abr`, branch `claude/ml-hard-scenarios-t08iad-8shx0j` (work and push only there; no PR unless asked). First read `HANDOFF.md` at the repo root completely and follow it; it contains the status, the integrity rules and exact commands. Summary: a learned ABR controller (RC-ABR 5, frozen candidate `pipeline/candidates5/c2r.json`) has passed the PREREG5 development gates (dev-select and dev-confirm-5, 5 seeds, vs TTP-MPC / MPC / Pensieve-Puffer). The single sealed test-5 (Sept 2022 Puffer days) was logged and started but may not have finished. Your tasks, in order: (1) `git pull`, check `pipeline/TEST_LOOKS.jsonl` for a PREREG5 `test5` result row; if absent, finish the sealed run with `cd abr_v2 && python ../pipeline/gate5.py run test5 c2r` (resumable; install torch via default PyPI first), run it ONCE only, never rerun after a result exists, never tune after seeing it; (2) commit and push the outputs (force-add the git-ignored `pipeline/p4_runs/p5/test5_c2r/*`) and add a ledger entry; (3) report full tables: QoE, all five stall metrics, startup, per-seed and 5-seed mean, confidence intervals, p-values, explicit PASS/FAIL, honestly stating the tiered claim (QoE superior vs MPC and Pensieve, only non-inferior vs TTP-MPC, stalls superior vs all, startup effect caveat); (4) only if test-5 and all pre-registered criteria PASS, revise `paper_prereg4/PAPER_DRAFT_EN_rev2.md` into the publishable paper with the PREREG5 results (references flagged to verify), otherwise write an honest negative-result report; (5) do a clean-code pass (rcabr5.py, ml5.py docstring, README, `pipeline/REPRODUCE_PREREG5.md`) without modifying locked files (`python pipeline/lock5.py check` must stay OK) and run the unit tests. Strict scientific integrity: no cherry-picking, no leakage, no post-test tuning, no unauthorized sealed reruns. Avoid `pkill -f`/`pgrep -f` patterns that match your own shell. Commit messages: end with the attribution lines the harness specifies.
