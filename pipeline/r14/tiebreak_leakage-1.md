# Tiebreak: leakage-1 (amendment RP13-1 effective before push; no forced pull)

Verdict: the mechanism is real but the severity "high" is not supported. Holds as a LOW process/hardening finding. Not a bias.

## What I confirmed (commands run in /home/user/fc-abr, read only)
- pipeline/LEDGER.jsonl:397 amendment event utc 2026-11-02T18:44:18, "worker sessions K=0..59 (created 18:25-18:40Z)".
- pipeline/p13_runs/rp13_ops/coordinator.log:2 "18:44:34Z ... amendment pushed to origin/main (691ca83)".
- git diff ece3bff main -- pipeline/gate_r13.py = only MACHINES 10->60 and PUSH_EVERY 500->3000 (gate_r13.py:56-57).
- rp13_machine_keeper.sh start() (l.26-35) and rp13_machine_setup.sh have no git pull; keeper l.42 only fetches for the final() check.
- gate_r13.py:320-321 `if not 0 <= machine < MACHINES: raise SystemExit` ; :326-327 `_pull()` runs after module constants are loaded; :252-253 owner(i)= i % MACHINES. So a stale-constant process keeps playing i mod 10 even after its _pull updates the tree. merged_rows (l.335-343) refuses a foreign window. So the harm for a stale K<10 worker is real: its shard would make `final` refuse. It is loud (final refuses), not silent, and not a bias (all slots of a window stay on one machine).

## What refutes the "high" severity
1. pipeline/RP13_WORKER.md (both ece3bff and 691ca83) step 1: "`git clone` ... `git checkout main`, `git pull`" and step 5 "`git pull`, and start the keeper again". The pull is a mandated procedure step (not scripted, but not absent). Workers were told to pull before setup.
2. Direct evidence the amended gate is running on workers: LEDGER.jsonl:398 (R13-ops-1) says workers K=0..48 are playing since ~19:05-19:20Z with 8 rows each at ~19:50Z. 39 of them have K>=10; with MACHINES=10 gate_r13.py:320-321 would have exited for them, and the keeper would have stopped after 30 restarts. K>=10 playing is only possible with the 691ca83 gate. (Coordinator's statement; row counts not verified by me, sealed_rp13 is forbidden.)
3. Timing: the K=49..59 sessions were "pending since creation 18:36-18:40Z" (LEDGER:398), i.e. creation time is not start of work; sessions started when the platform allowed, and play began 19:05-19:20, after the 18:44:34 push. The "created before push" premise does not imply "cloned before push".
4. Self-heal: a restart (keeper restarts, container restart, step 5 pull) reloads constants.
5. No shard is on origin/main (STATE.json: 0/6000), so no refused shard exists to date.

## Residual (why not "none")
- No script enforces pull or checks HEAD vs origin; K<10 workers on a stale clone cannot be excluded from the repository (not verified; worker containers not accessible). Impact limited to a refused/blocked final, detectable and fixable by replaying that K (no row editing needed: shards are restored per K), plus the documentation deviation (PREREG_R13.md:74-75 amendment-before-effect; amendment commit precedes any window, 0 rows, so the substance is respected).
- Cheap hardening for R14 (keeper pulls before start, gate logs machines/push_every) is reasonable but is a low-severity improvement.
