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

**Where they go:** in index order, in turn, to machines 0, 1, 2, 3, 4, 5, 6, 8, 9, 0.
- Machine 0 gets two shares (32), because it was idle first.
- Machines 1-6, 8 and 9 get 16 each.
- Machine 7 gets none, because it still has its own windows up to 2750.

**Every other window keeps its machine.** No window that any machine had pushed changes owner. This was checked on
the window indices of every pushed shard.

**The rule depends only on window indices and on how far each machine had got.** No row was inspected. The rows of
looks 1 and 2 are scored and unchanged.

## The code (`pipeline/gate_rp9.py`; RP9.lock rewritten)

- **`moved_windows(plan, before)`** builds the `{window: machine}` map from the plan's `moves`.
- **`owner()`** gives a moved window to the machine in that map. `shard`, `look`, the merge, the shard files and the
  takeover restore pass the map on.
- **A plan without `moves`** behaves exactly as under Amendment 4.
- **Test** (`test_gate_rp9_shards.py`):
  - every window from the switch-over on has exactly one machine;
  - only machine 6, 7 and 9's windows at or above their cuts move;
  - the shares are 32 for machine 0 and 16 for each of the other receivers.
- **Gate and shard tests:** 17 of 17 pass.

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

## Added reporting (descriptive, not registered)

The per-machine checks of Amendments 3 and 4 use the machine that actually played each window.
