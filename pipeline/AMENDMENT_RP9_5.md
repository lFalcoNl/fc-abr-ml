# RP9 Amendment 5 (execution): the slowest machines' last windows move to the machines that finish first

Written 2026-10-28 ~11:00 UTC, after look 2 (CONTINUE, 46 of 48) and before any moved window had been pushed. This
amendment is an execution change only. The claim, tests, levels, looks, windows, comparators, candidate, media,
browser, harness and statistics are unchanged.

## Why

The project owner asked to get the results faster ("optimize to get faster results").

Under Amendment 4, look 3 waits for the slowest machine:
- Machine 0 finished its windows at 10:38 UTC. Machines 1-4 finish theirs by about 11:45 UTC.
- Machine 9 started at about 09:20 UTC, after its first session was replaced. With 160 windows at about 20 an hour,
  it would finish at about 16:00 UTC, so look 3 would come at about 16:30 UTC (18:30 UTC+2).
- Machines 6 and 7 would finish at about 13:30 and 14:50 UTC.

## The rule (fixed in `p9_runs/rp9_shards.json`, key `moves`)

**Which windows move:**
- machine 6's windows from 2750 on (40);
- machine 7's windows from 2750 on (40);
- machine 9's windows from 2500 on (80).

That is 160 windows. None of them had been played when the rule was fixed: every machine plays its windows in
segments that end at multiples of 250. When the rule was fixed, these three machines were in segments below its cut
(machine 6 in [2500, 2750), machine 7 in [2250, 2500), machine 9 in [2250, 2500)).

**Where they go:** in index order, in turn, to machines 0, 1, 2, 3, 4, 5, 6, 6, 0, 0 (revised before use; see
"Revision" below).
- Machine 0 gets 48 windows, because it was idle first.
- Machine 6 gets 32.
- Machines 1-5 get 16 each.
- Machines 7, 8 and 9 get none.

**Every other window keeps its machine.** No window that any machine had pushed changes owner. This was checked on
the window indices of every pushed shard.

**The rule depends only on window indices and on how far each machine had got.** No row was inspected. The rows of
looks 1 and 2 are scored and unchanged.

## The code (`pipeline/gate_rp9.py`; RP9.lock rewritten)

- **`moved_windows(plan, before)`** builds the `{window: machine}` map from the plan's `moves`.
- **`owner()`** gives a moved window to the machine in that map. `shard`, `look`, the merge, the shard files and the
  takeover restore pass the map on.
- **A plan without `moves`** behaves exactly as under Amendment 4.
- **`moved_away()`** marks a row of a moved window pushed by the machine that owned it before the move. The merge
  and the takeover restore set such a row aside: it is never merged, restored or scored, and its window is scored
  from its new machine's row. Every other row that is not its machine's is still refused.
- **Tests** (`test_gate_rp9_shards.py`):
  - every window from the switch-over on has exactly one machine;
  - only machine 6, 7 and 9's windows at or above their cuts move;
  - the shares are 48 for machine 0, 32 for machine 6 and 16 for each of machines 1-5;
  - a moved window's old-machine row is set aside, the new machine's row is merged, and a row that was never the
    machine's is still refused.

## Switching the machines (`pipeline/rp9_switch.sh K`, operational)

Each machine runs Amendment 4's code in memory, so it must restart on the new code. `rp9_switch.sh K` waits until
machine K's shard has just pushed a segment, when no window is in flight, or until its keeper has stopped because all
its old windows are played. It then:
1. stops the keeper and every RP9 process;
2. pulls the branch;
3. checks the locks and the plan;
4. starts the keeper again.

**The machines that give windows away switch at their next push,** which comes before they reach the windows they
give away:
- machine 6 at 2750;
- machine 7 at 2500 or 2750;
- machine 9 at 2500.

**Windows a machine plays twice.** If a machine's old code starts a moved window in the seconds before its switch
script stops it, that window's sessions are lost unseen. The window is played by its new machine. The same holds for
a machine that switches late. A row of a window that is not the machine's own under this rule is never pushed (the
shard file takes only the machine's own windows), and so is never scored. Every switch is logged in
`rp9_ops/mK/interruptions.log`.

## Expected effect

Look 3 at about 13:30-14:00 UTC (15:30-16:00 UTC+2) instead of about 16:30 UTC (18:30 UTC+2).

## What was known when this was decided (disclosure)

**Already known:**
- Look 2's result: CONTINUE, 46 of 48.
- Its descriptive per-machine table (`look2_descriptive.json`). There, the ML-minus-TTP-MPC QoE on windows below
  2000 was:

  | Machine | ML minus TTP-MPC QoE |
  |---|---|
  | 0 | -0.014 |
  | 1 | -0.037 |
  | 2 | +0.029 |
  | 3 | -0.001 |
  | 4 | -0.037 |

  Machines 5-9 had no scored windows.

**How the receivers were chosen:** only by when each machine would run out of work. Machine 0 gets the most because
it was idle first, not because of its numbers. Machines 1 and 4, which have the least favourable numbers for the ML,
get the same share as machines 2 and 3.

**Why this cannot favour the ML:** every test is a paired comparison inside a window. Each window plays all seven
policies back to back on one machine, so the machine does not change which policy a window favours.

**What the report adds:** look 3's tests are also given with the moved windows left out (descriptive only), so that
any effect of the move can be seen.

## Added reporting (descriptive, not registered)

The per-machine checks of Amendments 3 and 4 use the machine that actually played each window.

## Revision (2026-10-28 ~11:00 UTC, before any moved window had been played by its new machine)

**What happened.** Machines 7, 8 and 9 did not switch. Their sessions' instructions allow only setup, keeper and
health checks, and they would not run the switch script on a message from this session. Machines 0-6 switched or
are waiting for their next push.

**What would have gone wrong:**
- The windows the first rule gave to machines 8 and 9 (16 each) would never have been played.
- Machine 7's and 9's old code will play their moved windows anyway, and push them. The merge would then have
  refused those rows, and look 3 would have stopped.

**The revision, fixed before any of these windows had been played by a new machine:**
- **Receivers.** The receiver list becomes 0, 1, 2, 3, 4, 5, 6, 6, 0, 0. Only the 32 windows at the two places in
  the list that named machines 8 and 9 change owner: 16 go to machine 6 and 16 to machine 0. Every other moved window
  keeps the machine the first rule gave it.
- **Old-machine rows.** A row of a moved window pushed by its old machine is set aside (`moved_away()`, above). It is
  played twice, and only the new machine's row is scored; this choice was fixed before either row existed.
  The report gives the number of rows set aside. No set-aside row is inspected.
- **Restarts.** Machine 0 restarts once more at its next push, to pick up its 16 added windows. Machine 6 switches
  after this revision is pushed, so it picks the revision up directly.
- **Machines 7, 8 and 9** keep running Amendment 4's code to its end. If one of them restarts later, for example
  after a container restart, it runs the branch's code: it then owns none of the moved windows and plays only its
  own windows that were not moved.

**Checks.**
- No pushed window changes owner, checked on the window indices of every shard.
- RP9.lock rewritten; the gate and shard tests pass (see the ledger).
