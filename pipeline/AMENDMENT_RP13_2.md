# Amendment RP13-2: stop at the windows already pushed (owner's decision, before any result was seen)

Written 2026-11-03T14:16:10Z. The owner was asked at 2026-11-03 ~14:10Z whether to wait about 6 h for the registered 6000 windows or to stop now. They chose to stop. They saw only counts (4900 of 6000 windows on main) and the expected time to finish. No RP13 row, metric or result had been opened by the owner, the coordinator or any agent. Workers report counts only, and the final poller prints only "N of 6000 windows not yet played".

## What changes (execution and sample size only)
- The analysed sample is the 4900 windows of the 49 machines whose shards were complete (100 rows each) on origin/main: K = 0..6, 9..50.
- Machines 7, 8, 51..59 are stopped and excluded. Their sessions started 7 h late because the platform caps concurrent sessions (LEDGER R13-ops-1; coordinator.log). None of them had pushed a row, and their worker sessions were archived at 2026-11-03T14:16:10Z before this amendment, so no new row can arrive.
- `gate_r13.py`: `EXCLUDED_MACHINES = {7, 8, 51..59}`. `final` scores the 4900 expected windows once, and refuses if any row from an excluded machine exists. `claim13.py`: `RP_ANALYSED = 4900` replaces the 6000 check.
- R13.lock is rewritten with this note. The rest of the locked chain is unchanged.

## What does not change
The candidate (r11c, cand_r11c.json sha256 12e335a7...), the week (2023-12-01..07), the comparators, tests, margins, alpha 0.05, bootstrap seeds 13050/13051 and the decision rule (PASS only if every test passes). There is still one analysis, run once, with no interim look and no rerun.

## Known consequences (disclosed)
- 18% fewer windows than registered, so the closest tests have less power (P.1203 vs BBA was flagged near a coin flip by AUDIT_R14 rp13risk-1).
- ML seed balance among the analysed windows: seed 0: 1100, seeds 1 and 4: 1000 each, seeds 2 and 3: 900 each (registered: 1200 each).
- The excluded windows are those with i mod 60 in {7, 8, 51..59}. That is an index-based subset, chosen by session timing, not by any outcome.
