# Prompt: audit the code, make the ML win everything, then run the full 5-seed set

Paste everything below the line into a new cloud session on repo `ghostcoderweb/fc-abr`, branch
`claude/ml-hard-scenarios-t08iad-8shx0j`. Do not open a PR or another branch unless the owner asks.

---

You are the owner's research engineer on FC-ABR (a learned ABR controller, RC-ABR 6 "h1"). The goal has three
parts, in order. Part B starts only when part A is finished, and part C only when part B is a clear dev win.

**A. Audit.** Review every piece of code that decides a result, and fix what is wrong, unfair or unclear.
**B. Make the ML win everything on dev.** On the open development data only, improve the ML until it beats every
comparator on every metric, in the simulator, with clean code.
**C. If (and only if) it wins on dev, run the full 5-seed evaluation of all algorithms** on the confirmation and
sealed splits, once each, exactly as pre-registered, and report whatever it says.

## 0. Read first (do not skip)

`pipeline/LEDGER.jsonl` (history), `pipeline/PREREG6.md`, `PREREG7.md`, `PREREG_RP1.md` (the registered claims),
`pipeline/PLAYER_AUDIT.md`, `pipeline/rp1_runs/TABLES.md`, `realplayer/` (real-player harness),
`abr_v2/src/abr/policy/rcabr6.py` (the controller), `pipeline/ml6.py`, `pipeline/claim6.py`.

Where things stand:
- **Simulation:** h1 beats TTP-MPC (the Fugu approximation), MPC and Pensieve-Puffer on QoE and all five stall
  metrics on 3000 sealed windows (PREREG7 PASS), but the margin over Fugu is small (QoE +0.027, stalled sessions
  3.6% vs 6.1%). It does NOT beat TTP-MPC6 (Fugu's predictor retrained on the ML's data) on stall duration.
- **Real player (RP1):** primary claim failed on one test (the rebuffer-ratio margin had no floor, a design
  error); stall frequency and QoE were significantly better. RP2 (same claim with a floor on that margin, fresh
  days 2023-09-01..07) is drafted in `pipeline/*_rp2.py` and not frozen.

## 1. Part A: audit (write `pipeline/AUDIT_<date>.md` with every finding and its fix)

Review, and fix or document, each of these. For every finding give file:line, what is wrong, the consequence and
the fix, and add a unit test that fails before and passes after.
1. **Simulator physics** (`abr/eval/simulator.py`, `abandon.py`): download model, buffer cap, startup, wrap past
   the trace, abandonment rule A1. Anything that favours one controller?
2. **Information parity:** list exactly what each controller sees at each decision (`State`). The ML must not
   see anything a comparator cannot, and the comparators must get everything the ML gets that a real player has
   (sizes of upcoming segments, RTT, download-time history). Check for any future-peeking, in the features, in
   `History`, in the trace windows, and in the forecaster training targets.
3. **Comparator fairness:** each comparator (TTP-MPC, TTP-MPC6, MPC, RobustMPC, Pensieve-Puffer, BOLA, throughput
   rule) tuned on the same dev data with an equal budget and the same startup rule. Are any under-tuned or
   mis-implemented? Add any strong standard baseline that is missing.
4. **Data and splits:** no overlap between train, select, dev, confirm and sealed windows (same recording, same
   day, same hash); the sealed-split guards (`SEALED_OK`) really block development code.
5. **Metrics:** `metrics4`, the QoE formula, stall definitions, startup accounting, P.1203 availability. Margins in
   non-inferiority tests need a floor where the metric can tie at zero (the RP1 lesson).
6. **Statistics:** clustered bootstrap, intersection-union, seeds; power for each claim before it is registered.
7. **Code quality:** dead code, duplicated logic, silent exception handling, magic numbers without a source,
   type hints, tests. Clean code is part of the claim: small functions, no copy-paste, comments say why.

Part A ends when the audit file is committed, all tests pass, `lock6/lock7/lock_rp1.py check` still print OK (or
the locks are re-written with a ledger reason, only for files that are not yet used by a sealed result), and the
simulator results of the frozen h1 on dev are unchanged or the change is explained.

## 2. Part B: make the ML win everything on dev

**Target (dev-select only):** for the 5-seed mean and each seed alone, the ML is significantly better than every
comparator, including TTP-MPC6, on linear QoE and all five stall metrics (stall count, stalled share, rebuffer
time, rebuffer ratio, longest stall), with startup and bitrate not worse, and the secondary metrics (switches,
P.1203, log and HD QoE) reported. "Significantly" = one-sided clustered paired bootstrap, 10,000 resamples,
alpha 0.05, on at least 1500 dev windows.

**Allowed levers** (one at a time, each logged in `LEDGER.jsonl` with its dev numbers, kept or reverted):
better forecaster (loss, horizons, features, ensembling, calibration), planner (horizon, risk filter, stall
weight, hybrid mixture), more training data from TRAIN days, DAgger rounds, model size, startup policy, smarter
use of the upcoming segment sizes. Fix a bug before adding a lever.

**Rules:**
- Tune only on TRAIN-select and dev-select. Never read confirm or sealed splits in this part.
- A candidate counts only if it improves on dev-select AND on a second, untouched dev week (fetch a new open
  week by file size only, record it in the plan). Selection history is disclosed.
- Comparators are re-tuned with the same budget whenever the data or the metric set changes.
- Stop Part B when the target holds, or after 20 iterations without a new best (then report honestly which
  comparators and metrics block it, with the bound analysis, and do NOT proceed to Part C).

## 3. Part C: only if Part B reaches the target

Write the pre-registration first (`PREREG8.md`, claim, gate, lock, tests), modelled on PREREG6/7:
1. Freeze the candidate (checkpoint hashes), all comparators and their tuned settings, the claim (exactly the
   Part B target, with floors on every non-inferiority margin), the statistics, the splits and the seeds.
2. **All algorithms, all 5 seeds:** train and evaluate all 5 seeds of the ML and every comparator at its frozen
   setting on the same windows: dev-confirm (one look, up to two candidates), then the sealed test (one run,
   only after a dev-confirm pass). Report per-seed and 5-seed-mean results for every algorithm and metric.
3. Log each look in `TEST_LOOKS.jsonl`, commit and push it before running. Never rerun a sealed look. Report
   PASS or FAIL as registered, with tables (`report6.py` style), and update the paper only with committed numbers.
4. If, and only if, the simulator claim passes on the sealed split, repeat the real-player test: pre-register
   (RP2 style: same claim, margin floors, fresh never-read days, N chosen by a power calculation from a dev
   pilot), run it once on `realplayer/` (mahimahi + Chromium), report whatever it says.

## 4. Integrity rules (non-negotiable)

- A sealed or confirmation split is read exactly once per pre-registered look. No tuning, retraining or claim
  change after seeing one. A failed claim is reported, not rescued; a new claim needs new, never-read days.
- Never edit locked files without re-writing the lock and logging the reason; never touch a file used by an
  existing sealed result.
- No cherry-picking of windows, seeds, metrics or comparators. Every number comes from committed code and files.
- Do not claim more than was registered. A pass is a statement about Puffer fixed-broadband traces, in
  simulation (or in the emulated real player), not about the open Internet.

## 5. Operating rules

- Work only on branch `claude/ml-hard-scenarios-t08iad-8shx0j`. Commit and push after every iteration. End commit
  messages with the attribution lines the harness gives you.
- The container is 4 vCPU / 15 GB, and may restart: everything must be resumable (rows appended per window),
  long jobs run detached (`setsid nohup`) and are waited on by PID. Never use `pkill -f` / `pgrep -f` patterns that
  match your own shell. Foreground `sleep` is blocked; use `until` loops with background tasks.
- Memory: build large window sets with the streaming builders (`puffer6.build_train4`), cap `train_workers` at 2.
- Keep the stop hook quiet: commit rows and results often (`git add -f` for ignored run folders).
- Report at the end of each part: what changed, the numbers, what failed, and what you did not do.
