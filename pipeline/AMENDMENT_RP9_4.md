# RP9 Amendment 4 (execution): ten machines for the windows from 2000 on

Written 2026-10-28 ~02:30 UTC, before any window at or above 2000 had been played. This amendment is an execution
change only. The claim, tests, levels, looks, windows, comparators, candidate, media, browser, harness and statistics
are unchanged.

## Decision

The project owner asked on 2026-10-28 to run on 10 machines instead of 5, to shorten the run.

The rule was changed so that no running machine has to stop or re-split work it has already started:
- **Below window 2000** (look 2's windows): unchanged. Window `i` is played by machine `i mod 5`, as in Amendment 3.
  At the time of this change machines 0-4 had played 436 of their 976 windows there.
- **From window 2000 on** (look 3's windows): window `i` is played by machine `i mod 10`. That is 100 windows for each
  of machines 0-9.

**Timing.** The new machines 5-9 start at once on look 3's windows. Machines 0-4 join those windows when their look-2
share is done.

**Look 2 is unaffected.** It is still scored by `gate_rp9.py look`, on exactly the windows below 2000, once all of them
are pushed.

**If look 2 is final** (PASS or FUTILITY), the windows from 2000 on that were already played are never scored. No one
inspects them before a look, as the protocol requires for every row.

## The code (`pipeline/gate_rp9.py`; RP9.lock rewritten to `584072c07478…`)

- **`assigned()`** takes the plan's `machines_below_2000` (5) and `machines` (10) and applies the rule above.
- **The callers** (`shard`, `look`, the merge, the shard files and the takeover restore) pass the plan's values on.
- **Without `machines_below_2000`,** every function behaves exactly as under Amendment 3.
- **Test:** `test_gate_rp9_shards.py` checks that:
  - every remaining window has exactly one machine;
  - below 2000 it is the same machine as under Amendment 3;
  - machines 5-9 own no window below 2000.

  The gate and shard tests pass: 16 of 16.

## Switching machines 0-4 to the new code

Machines 0-4 run Amendment 3's code in memory, and they must not reach window 2000 with it. Each one restarts its
keeper right after its next segment push, when its lanes are idle, and so picks up the new code. Any container restart
before that does the same.

## Operations

- Machines 5-9 are five new cloud sessions on the same environment, set up by `pipeline/rp9_machine_setup.sh`.
- Every machine runs the same pinned versions: Chromium 141.0.7390.37, mahimahi `f1346c3`, torch 2.14.1 and the rest.
- Each new machine logs to `rp9_ops/mK/interruptions.log` and pushes its windows to `sealed_rp9/shards/mK.*`.

## Added reporting (descriptive, not registered)

The per-machine checks of Amendment 3 extend to machines 5-9.
