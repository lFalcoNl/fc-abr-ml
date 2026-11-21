# RP9 Amendment 3 (execution): the remaining windows are played on five identical machines

Written 2026-10-27, before any row past window 1023 existed. This amendment is an execution change only. The claim,
tests, levels, looks, windows, comparators, candidate, media, harness sessions and statistics are unchanged.

## Decision and timing

- **Decided by the project owner** on 2026-10-27, to shorten the run. One machine plays about 16 windows an hour, so
  look 2 would have come about 61 hours later and look 3 about 125 hours later.
- **The owner first chose three machines, then asked for as many as their plan sustains.** Five were chosen: this one
  and four new cloud sessions. The cloud documentation publishes no cap on concurrent sessions; the binding limit is
  the plan's shared usage. Five was fixed in the plan before any window past the switch-over was played.
- **Taken after look 1 had been seen** (CONTINUE, 36 of 48). No row of windows 1000-1023 and no other row past look 1
  has been inspected.
- Unlike Amendments 1 and 2, this change is not forced by a failure. It is a convenience, disclosed as such.

## What changes

### 1. The switch-over

- The single-machine run was stopped at 1024 rows (2026-10-27 18:35 UTC). Windows in flight were lost unseen and
  replay on their assigned machine.
- That machine's rows file was copied to `sealed_rp9/rows_switchover.jsonl`, which is committed. Every machine starts
  from it, and its sha256 is in `p9_runs/rp9_shards.json`.

### 2. The assignment

- **Rule:** every window not in the switch-over file is played by machine `i mod 5`. The rule is fixed in
  `p9_runs/rp9_shards.json` before any of those windows is played, and depends only on the window index.
- **Balance:** the index is the hash order of the week, so each machine gets an even fifth of the remaining windows:
  - below 2000: 195 each (196 on machine 4);
  - from 2000 to 2999: 200 each.
- **Machines are roles.** If a machine's container is lost for good, a new session takes over the same machine
  number and the same windows; the rule does not change.

### 3. The code (`pipeline/gate_rp9.py`, `realplayer9/play.py`; RP9.lock rewritten to `1435d113118b…`)

**`play()` gets an optional `only` filter.** When it is set, only the accepted windows are played, with their true
indices. The indices fix the ML's seed rotation (`i mod 5`) and each window's policy order (seed 9952). Without
`only`, the function is unchanged.

**`gate_rp9.py shard --machine K`** makes every check `run` makes:
- every lock;
- the logged look;
- no final result.

It also refuses unless:
- its rows start with the exact switch-over bytes;
- every row matches the week's window at its index.

A new container taking over machine K first gets back the rows K has already pushed (`restore_own`), so those windows
are not replayed.

The week is rebuilt on each machine by the gate, as before. The command then plays its windows with 8 lanes, in
segments that end at every multiple of 250 in the window index (so also at looks 2 and 3). After each segment it
pushes its rows, player logs and interruption log as `sealed_rp9/shards/mK.*`. The pushes exist so a lost container
loses at most one segment of work. No one inspects them before the look.

**`gate_rp9.py look`** runs on machine 0:
- It merges machine 0's rows with every pushed shard.
- It refuses a row that is not its machine's, and a row whose window does not match the week.
- When every window of the next look is present, it scores the look with the same function `run` uses
  (`score_look`, unchanged code: seeds 9950 and 9951, the same `claim_rp9.look`). Otherwise it scores nothing.
- The scored rows are written to `sealed_rp9/rows_look{k}.jsonl` and committed with the look.

**`run` is unchanged in behaviour.** Its scoring was moved into `score_look`, and its commit now pulls before pushing,
because other machines push to the same branch.

**Tests:**
- `pipeline/test_gate_rp9_shards.py` (new, 8 tests) covers:
  - the assignment partition (every remaining window belongs to exactly one machine);
  - the switch-over checks;
  - the merge refusals;
  - the identity check;
  - the shard files;
  - the takeover restore;
  - `play`'s filter.
- The full harness and gate suite was re-run on the idle machine: 66 of 66 pass. The gate tests were re-run after the
  takeover was added: 13 of 13 pass.

### 4. Operations (not locked)

- **`pipeline/rp9_machine_setup.sh`** sets up a machine with the same versions as machine 0:
  - mahimahi `f1346c3`;
  - user `rp`;
  - torch 2.14.1, numpy 2.5.3, scipy 1.18.1, pandas 3.0.5, itu-p1203 1.11.0;
  - the archived media.

  - the browser of machine 0: Playwright `chromium-1194` (Chromium 141.0.7390.37), restored from
    `realplayer/chromium_1194_archive/` and checked by sha256.

  The workers' newer cloud image ships Chrome for Testing 153 (`chromium-1243`), but every machine must play in the
  same browser, so that build is set aside. Their first start, with the newer browser, failed before any session
  played; no row came from it.

  It then runs every lock check, a headless browser smoke test and the full test suite.
- **`pipeline/rp9_machine_keeper.sh K`** keeps machine K's shard alive, like `rp9_resume.sh`. It stops once any look
  is final.
- **`pipeline/rp9_look_poller.sh`** runs `look` on machine 0 every 20 minutes.
- **Machine-level failures** are logged in `p9_runs/rp9_ops/mK/interruptions.log`.

## Why the results stay comparable

**Execution is identical on every machine:**
- the same 8 lanes;
- the same harness, media and versions;
- the same cloud environment image with 4 vCPUs;
- nothing else running.

**Every test is a paired, within-window comparison.** Each window plays all seven policies back to back on one lane of
one machine, so machine-level differences shift a window's sessions together.

**One known risk:** the hosts behind the machines may differ in CPU speed, and CPU load can shift real-time playback.

## Added reporting (descriptive, not registered; fixed now)

Next to Amendment 1's check (windows 0..999 against later ones), the report will give, by machine:
- each policy's mean Part B metrics;
- the ML-minus-comparator differences;
- the simulator's score of the same windows;
- browser hiccups and `cpu_busy`;
- restarts.

A machine whose real-minus-simulated gap differs from the others would show a machine effect.

## Correction (2026-10-27 22:00 UTC, before any machine had pushed a row)

**What happened.** Machine 0's first push crashed reading its player-log file:
- `gate_rp9.py` read it with Python's gzip reader;
- every run that was killed (container restarts, the OOM kills, hand stops) leaves an unfinished gzip member in that
  file;
- the reader cannot step past such a member.

**The fix.** `log_lines()` finds the members by Python's exact gzip header signature, reads each one on its own (also
when unfinished), and keeps every complete line. Both the shard push and the takeover restore use it.

**Checks.**
- On machine 0's file (9 members), it recovers the log of every played window: 1069 of 1069, none twice.
- Tests (`test_gate_rp9_shards.py`): unfinished, empty and cut-short members; 15 of 15 pass.

**Scope.** Only the player-log handling changed. Rows, scoring and the assignment did not. RP9.lock is rewritten to
`98704987009a…` (changed: `pipeline/gate_rp9.py` only).
